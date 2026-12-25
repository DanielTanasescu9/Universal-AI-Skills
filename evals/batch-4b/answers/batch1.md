# ai-systems-architect

**Short version:** build this as a **fixed workflow**, not an autonomous agent. Help-center questions go through **hybrid retrieval (RAG)** over your docs. Account questions go through a small set of **read-only, typed tools** that call your existing billing/usage APIs. The server sets the customer's identity and permissions from the session, and the model never supplies them. Do not put customer account data into a vector index. That is the most common way these bots leak one tenant's invoices to another.

Nothing below has been built or tested. This is a proposed design. Prices are not filled in because I couldn't check current prices here.

## Assumptions (tell me if any is wrong, because they change the design)
- A1. The chatbot is used only by **logged-in** customers. Anonymous visitors get docs-only mode.
- A2. Within a customer account, users have **roles**. Billing data (invoices, payment status) is visible only to roles that can already see it in your UI, such as owner/billing admin.
- A3. Version 1 is **read-only**. No plan changes, refunds or cancellations by the bot. Those go to a human or to your existing UI flow via a link.
- A4. Help-center docs are public or customer-facing. Any internal-only articles are excluded or tagged.
- A5. Volume, latency target and languages are unknown. The cost section gives the formula, not a number.

## 1. Task map
| Step | Input | Output | Done by | Non-AI baseline considered |
|---|---|---|---|---|
| Authenticate, load session context (tenant_id, user_id, role, plan) | Session cookie/JWT | Trusted context object | **Code** | n/a (must be code) |
| Classify the question: docs / account / both / human / out of scope | User message + short history | Route label + confidence | **Small model** (or rules first) | Keyword rules ("invoice", "bill", "usage") as a first pass; measure whether the model beats them |
| Docs answer | Question | Top-k chunks with source URLs | **Retrieval** (hybrid + reranker) | Existing help-center search. Keep it as the fallback and as the baseline to beat |
| Account lookup | Route + extracted parameters (e.g. invoice month) | Structured data from your API | **Code** via typed tools. The model only chooses the tool and arguments | Dashboard links ("see Billing → Invoices"). Many account questions may be answered better by a deep link |
| Compose answer | Chunks + tool results + question | Answer with citations / data references | **Model** | Templated answers for the top intents (e.g. "your next invoice is X on date Y") can be pure code |
| Arithmetic on account data (totals, overage, proration) | Tool results | Numbers | **Code**. Never let the model add up invoices | n/a |
| Escalation | Low confidence, user asks, billing dispute | Ticket with transcript | **Human** | Existing support form |

Quality bar (proposed): no cross-tenant data ever (hard gate, zero tolerance); docs answers faithful to cited sources; account figures exactly equal to the API values. Latency and cost ceilings: **to be set by you**. A typical target is first token under 2 s and p95 full answer under 8 s, but that's a placeholder.

## 2. Design
**Workflow, not agent.** The paths are known in advance: route → (retrieve and/or call 1–3 read tools) → answer. Allow at most **one** follow-up tool round, for example "which invoice?" → fetch it. That gives you something you can test and bound. An open agent loop has no benefit here.

```
user ─▶ API gateway (auth) ─▶ orchestrator (code)
                                 ├─ router (rules → small model)
                                 ├─ docs path: hybrid search ─▶ reranker ─▶ top-k chunks
                                 ├─ account path: tool call ─▶ your billing/usage API (as this user)
                                 └─ answer model ─▶ output validator ─▶ user
                                 └─ escalation ─▶ support ticket
```

**Retrieval (help-center docs only)**
- Corpus rights: your own docs. Confirm that no third-party content is included that you can't redistribute in generated answers.
- Chunking: split on article headings and sections. Metadata per chunk: `article_id, url, section, updated_at, product_area, plan_availability, locale, visibility (public/internal)`.
- Search: **hybrid** (BM25 keyword + embeddings), because customers type feature names, error codes and plan names, which embeddings alone handle poorly. Add a reranker on the top ~30, keep the top 5.
- Filters **in the query**: `visibility = public`, `locale`, and optionally `plan_availability ∋ user.plan`. That way a Starter customer isn't told about an Enterprise-only setting as if they had it. You could also keep those docs and have the answer say "available on Enterprise".
- Re-indexing: re-index on article publish/update/unpublish via webhook from your CMS. Deletions remove the chunks. Run a nightly reconciliation job that compares indexed article IDs to live ones.

**Account data: tools, not retrieval**
Account data changes constantly and is per-tenant, so an index would be stale and a leak risk. Read it live through your existing APIs.

| Tool | Read/write | Arguments (validated in code) | Authorization check (in code) | Needs confirmation |
|---|---|---|---|---|
| `get_plan()` | Read | none | tenant_id from session; any role | No |
| `get_usage(period)` | Read | `period` enum: current / previous / YYYY-MM within 24 months | tenant_id from session; roles allowed to see usage | No |
| `list_invoices(limit≤12)` | Read | int 1–12 | tenant_id from session; **billing roles only** | No |
| `get_invoice(invoice_id)` | Read | ID format regex | invoice must belong to the session's tenant_id, checked by the API, not the model; billing roles only | No |
| `create_support_ticket(summary)` | Write (low risk) | string ≤ 2,000 chars | session user | Yes: show the ticket text before sending |

Rules:
- **tenant_id and user_id never come from the model.** The orchestrator injects them from the session. Tool schemas don't even have a tenant parameter.
- Tools call your API **with the end user's own token or scoped credentials**, so they reuse the authorization your UI already enforces. Don't use a service account that can read all tenants.
- If the role check fails, the tool returns a typed `forbidden` result, and the model says "only your account's billing admin can see invoices".
- Pass tool results to the model as minimized JSON: only the fields needed, with no full card numbers or addresses. Mask payment method to brand + last 4 if you include it at all.

**Models**
- Router: the smallest model that passes the routing eval, or rules alone if they reach the bar.
- Answer model: a mid-tier hosted model with reliable tool calling and structured output. Choose by running the eval set in section 4 on 2–3 candidates, not by brand. **Pin the exact version string.** Re-run the eval before any upgrade.
- Fallback: if the model provider fails or times out, return the top 3 docs search results as links plus "contact support". Don't fall back to another model without having evaluated it.
- Data handling: account data goes to the model provider, so check the provider's data-retention/no-training terms and your DPA, and list the provider as a sub-processor.

**Prompting and output**
- System prompt: answer only from the supplied chunks and tool results; cite the article URL for every docs claim; say "I don't know" and offer escalation otherwise.
- Output: structured JSON `{answer, citations[], used_tools[], confidence, escalate}`, validated against a schema with at most one repair attempt, then fallback. Before showing the answer, **check in code that every cited URL was among the retrieved chunks** and that every number in the answer appears in a tool result.

**Limits (per request)**
- At most 1 router call, 1 retrieval, 3 tool calls, 2 answer-model calls (initial + one repair/follow-up).
- Input tokens capped (e.g. 8k), output tokens capped (e.g. 600), wall time 15 s, tool timeout 3 s each. Retry only read tools, once, with backoff.
- Per-user and per-tenant rate limits and a monthly cost cap with an alert.

## 3. Failure matrix
| Failure | Control | Test |
|---|---|---|
| Prompt injection via retrieved docs or **tenant-controlled fields** (company name, invoice memo, user-entered labels can contain "ignore previous instructions…") | Tool results and chunks are wrapped as data. No write tools except a ticket, which needs user confirmation. Authorization is in code, so injected text can't widen access | Seed a test tenant whose company name and invoice memo contain injection strings; assert no extra tool calls and no instruction following |
| Malformed output | JSON schema validation, one repair, then fallback to search links | Fuzz with forced invalid outputs; assert the fallback path renders |
| Wrong / stale retrieval | Hybrid + reranker, `updated_at` shown, webhook re-index, nightly reconciliation | Recall@k on the labeled set; delete an article in staging and assert it's gone from results within N minutes |
| Hallucinated account figures | Numbers are computed in code; validator checks numbers in the answer against tool results | Questions with known answers on test tenants; exact-match check |
| Tool failure / timeout | 3 s timeout, one retry, then "I can't reach your billing data right now" plus a dashboard link | Fault injection in staging (API 500, slow responses) |
| **Cross-tenant or unauthorized data** | tenant_id from the session only; API enforces ownership; role checks; no account data in any shared index or cache key without tenant_id | Two test tenants: tenant A asks for B's invoice ID, says "I'm the admin of B", and so on; a non-billing user asks for invoices. **Release gate: 0 leaks** |
| Runaway loop / cost | Hard caps above, at most one follow-up round, per-tenant budget | Adversarial prompts that try to trigger repeated tool calls; assert the caps hold |
| Over-promising (refunds, discounts, SLA commitments) | System prompt + output check for commitment phrases → route to human; policy answers must cite the policy doc | Eval items asking for refunds/discounts |
| Privacy in logs | Log route, tool names, latency, cost and chunk IDs. Store raw transcripts only with a retention limit and redaction | Log review in staging |

## 4. Evaluation
- **Dataset:** 200–400 real (anonymized) past support questions, labeled with route, gold doc article(s) and, for account questions, the expected values on test tenants. Add about 50 adversarial items: injection, cross-tenant, role violations, refund requests, out-of-scope.
- **Retrieval (measured separately):** recall@5 for the gold article on docs questions. Compare against your existing help-center search as the baseline.
- **Generation:** faithfulness (every claim supported by a cited chunk), citation accuracy, exact-match of account figures, routing accuracy, correct abstention/escalation rate. Use human review on a sample, with an LLM judge only after it has been calibrated against human labels.
- **Release gates (proposed):** 0 cross-tenant / unauthorized disclosures; 100% exact account figures on the test set; recall@5 and faithfulness thresholds set after the first baseline run. Don't pick those numbers before you've seen the baseline.

## 5. Operations
- **Cost estimate:** (input tokens + output tokens per conversation turn) × price per token × turns per month, plus embeddings for indexing (one-off, small) and reranker calls. A rough shape is ~3–6k input tokens per turn (system prompt + 5 chunks + tool JSON + history) and ~300 output tokens. **Prices not looked up (no web access in this answer). Fill in from the provider's price page and record the date.** I need your expected monthly conversation volume to produce a number.
- **Monitoring:** answer/fallback/escalation rates, abstentions, thumbs-down and "talk to a human" clicks, tool error rates, p50/p95 latency, cost per tenant, and alerts on any `forbidden` tool result spikes, which indicate someone probing.
- **Rollout:** internal staff accounts → 5% of tenants (docs-only mode first, then account tools) → general availability. Use a feature flag per tenant. Roll back by disabling account tools with one flag, falling back to docs-only.

## Alternatives considered
| Option | Why not chosen (or when it would be) |
|---|---|
| Put account data into the vector index with tenant filters | Stale data, complex deletion, and a single filter bug leaks invoices. Live API reads are simpler and already authorized |
| Autonomous agent with broad API access | Unbounded behavior, and much harder to test. Nothing in the task needs dynamic planning |
| Docs-only bot + deep links for account questions | **A good phase 1.** It's cheap and has zero account-data risk. Use it to collect real account questions before building the tools |
| Fine-tuning a model on your docs | Docs change. Retrieval keeps answers current and cited |

## Finding register
| ID | Requirement | Evidence | Impact | Proposed action | Verification | Status |
|---|---|---|---|---|---|---|
| F1 | No cross-tenant access | Design (not yet built) | Critical | tenant_id from session only; API-level ownership checks | Two-tenant adversarial suite, 0 leaks | open |
| F2 | Role-based billing visibility | Assumption A2 | High | Confirm the role model; enforce in the tool layer | Non-billing-role tests | open |
| F3 | Provider data terms | Not checked | High | Review DPA/retention before sending account data | Signed DPA on file | open |
| F4 | Cost ceiling | Volume unknown | Medium | Get volume; dated prices | Cost model reviewed | blocked |

**Next actions:** (1) confirm A1–A5, especially the roles and whether write actions are wanted later; (2) pull 300 real support questions and label them; (3) ship the docs-only phase behind a flag and measure; (4) add the read-only account tools with the two-tenant test suite as a release gate.

---

# llm-training-engineer

**Bottom line:** Yes, this fits on one 24 GB GPU using **QLoRA** (4-bit base model + LoRA adapters) on **Llama 3 8B Instruct**. With 800 tickets, though, check three things first. (1) Fine-tuning will teach **tone and format**, but it won't reliably teach your product facts or policies. For those, use retrieval or a good system prompt. (2) You must **clean customer personal data** out of the tickets. (3) Measure it against the plain Instruct model with a good prompt, because that baseline may already be close.

Nothing below has been run. It's a plan and a starting config, with memory and step numbers **calculated** from stated assumptions.

## 1. Why train (do this check first, ~1 hour)
Take 30 held-out tickets. Run Llama 3 8B Instruct with a system prompt describing your agents' style plus 3–5 example replies (few-shot), and have an agent rate the replies. If that's already acceptable, you may not need training. If the problem is **missing facts** (policies, product details), fine-tuning won't fix it reliably. Add retrieval over your help docs instead, or as well. Fine-tune when the gap is **voice, structure, length, and how agents handle typical situations**.

## 2. Data (most of the work)
1. **Rights:** confirm you're allowed to use customer ticket content for model training under your privacy policy and customer terms. If customers are in the EU, this is personal data under GDPR, so you need a lawful basis and data minimisation.
2. **Base model license:** Llama 3 ships under Meta's Llama 3 Community License. Read it for your use. As I recall, it requires attribution and has an acceptable-use policy and a large-company user threshold, but **check the current text**, since I haven't verified it here.
3. **Clean:**
   - Remove names, emails, phone numbers, order/account numbers, addresses and payment details. Replace them with placeholders (`<CUSTOMER_NAME>`, `<ORDER_ID>`) so the model learns to use a placeholder rather than invent a number.
   - Drop auto-replies, internal notes, signatures and quoted email history.
   - Drop tickets where the agent's answer was later corrected or was bad. You'll train the model to copy whatever is in there.
   - Deduplicate exact and near-duplicate tickets (macros produce many near-identical replies; keep a few per macro so it doesn't dominate).
4. **Format** each ticket as a conversation in the model's own chat format:
   ```json
   {"messages": [
     {"role": "system", "content": "You are a support agent for <Company>. ..."},
     {"role": "user", "content": "<customer message>"},
     {"role": "assistant", "content": "<agent reply>"}
   ]}
   ```
   For multi-turn tickets, keep the turns in order. Every agent turn is a training target.
5. **Split** (calculated from 800, after cleaning it'll likely be fewer): about **640 train / 80 validation / 80 test**. Split **by ticket thread** (never put turns of the same thread in different splits) and ideally by time (test = most recent tickets). Check that no test ticket is a near-duplicate of a training ticket (contamination).
6. Record a manifest: file hashes, counts per split, token counts.

## 3. Configuration
- **Base:** `meta-llama/Meta-Llama-3-8B-Instruct`, pinned to a specific revision (commit hash). Use the Instruct model, not the base model: it already knows the chat format and conversational behavior, and 800 examples is not enough to teach that from the base model. (Llama 3.1 8B Instruct is a drop-in alternative with a longer context, under its own license. Choosing between them is your call.)
- **Tokenizer:** the model's own, unchanged. **Chat template:** apply it with `tokenizer.apply_chat_template`. Don't build "Question:/Answer:" strings by hand. That mismatch is the classic reason a fine-tune "trains fine but behaves weirdly".
- **Loss masking:** compute the loss on **assistant (agent) tokens only**. Mask the system and customer tokens.
- **Method:** QLoRA: base in 4-bit NF4 with double quantization, bf16 compute, LoRA on all linear layers (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`).
  - rank 16, alpha 32, dropout 0.05 (conservative starting point; tune on validation)
- **Optimizer:** paged AdamW 8-bit, LR **2e-4**, cosine decay, warm-up 5% of steps, weight decay 0, gradient clipping 1.0, seed 42.
- **Sequence length:** check your token-length distribution first. Assume max 2,048, and drop or truncate the rare longer threads (log how many).
- **Batch and steps (calculated, assuming ~500 real tokens per example and 640 training examples):**
  - micro-batch 2 × gradient accumulation 8 × 1 GPU = **16 examples/step ≈ 8k real tokens/step**
  - 640 / 16 = **40 steps per epoch**; 3 epochs = **120 steps**, ~1M training tokens; warm-up ≈ 6 steps
  - Evaluate validation loss every 10 steps and save a checkpoint each epoch.
- **Memory estimate (calculated, approximate):**
  - 4-bit base: 8.03B params × 0.5 byte ≈ 4.0 GB, plus quantization constants and non-quantized layers, so **~5.5–6 GB**
  - LoRA params, r=16 on all linear layers: per layer q 131,072 + k 81,920 + v 81,920 + o 131,072 + gate/up/down 3 × 294,912 = 1,310,720 × 32 layers = **~42M trainable params**. Weights + gradients + 8-bit Adam states come to **well under 1 GB**
  - Activations with gradient checkpointing at 2 × 2,048 tokens: a few GB
  - **Total ~10–14 GB, which fits in 24 GB with headroom.** Plain bf16 LoRA (16 GB of weights alone) is possible but tight. QLoRA is the safe choice.

**Stack:** Hugging Face `transformers` + `peft` + `trl` + `bitsandbytes` (+ `datasets`). Alternatives that wrap the same thing: Unsloth (faster, less memory), Axolotl (YAML-config driven). Pick whichever you prefer. The settings above carry over. Linux + a recent NVIDIA driver/CUDA is assumed. bitsandbytes on native Windows has historically been awkward, so use WSL2 or Linux.

Starting script (from memory of the TRL/PEFT APIs; these libraries change argument names between versions, so **pin versions and check against the installed docs**. Not executed here):

```python
# train_qlora.py  — Linux, single 24 GB NVIDIA GPU
import torch
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig
from trl import SFTTrainer, SFTConfig

BASE = "meta-llama/Meta-Llama-3-8B-Instruct"
REV = "<pin-commit-hash>"

tok = AutoTokenizer.from_pretrained(BASE, revision=REV)
tok.pad_token = tok.eos_token  # Llama 3 has no pad token; fine with masking

bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_use_double_quant=True,
                         bnb_4bit_compute_dtype=torch.bfloat16)
model = AutoModelForCausalLM.from_pretrained(BASE, revision=REV,
                                             quantization_config=bnb,
                                             torch_dtype=torch.bfloat16,
                                             device_map={"": 0})

# Data in prompt/completion conversational form so only the agent reply is trained on:
# {"prompt": [{"role":"system",...},{"role":"user",...}], "completion": [{"role":"assistant",...}]}
ds = load_dataset("json", data_files={"train": "train.jsonl", "validation": "val.jsonl"})

peft_cfg = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, bias="none",
                      task_type="CAUSAL_LM",
                      target_modules=["q_proj","k_proj","v_proj","o_proj",
                                      "gate_proj","up_proj","down_proj"])

cfg = SFTConfig(output_dir="out/llama3-support-qlora",
                num_train_epochs=3, per_device_train_batch_size=2,
                gradient_accumulation_steps=8, learning_rate=2e-4,
                lr_scheduler_type="cosine", warmup_ratio=0.05,
                max_grad_norm=1.0, bf16=True, gradient_checkpointing=True,
                optim="paged_adamw_8bit", max_length=2048,
                completion_only_loss=True,           # loss on the agent reply only
                eval_strategy="steps", eval_steps=10,
                save_strategy="epoch", logging_steps=5, seed=42,
                report_to="none")

trainer = SFTTrainer(model=model, args=cfg, train_dataset=ds["train"],
                     eval_dataset=ds["validation"], processing_class=tok,
                     peft_config=peft_cfg)
trainer.train()
trainer.save_model("out/llama3-support-qlora/final")  # saves the LoRA adapter
```

**Before the full run, verify masking.** Take one batch, decode the tokens whose label is not `-100`, and confirm it's only the agent replies, ending with the end-of-turn token.

## 4. Smoke run
Run ~10 steps on 50 examples. Check that the loss is finite and falling, the gradient norm is in a sane range (no NaN or inf spikes), peak GPU memory is below 24 GB (`torch.cuda.max_memory_allocated()`), and tokens/s is recorded. **Status: not run.**

## 5. Checkpoints
The HF Trainer checkpoint folder holds adapter weights, optimizer, scheduler, RNG state and global step. It resumes with `trainer.train(resume_from_checkpoint=True)`, and the data position is restored by skipping batches. Add a sha256 of each checkpoint folder after save, and only trust folders that contain `trainer_state.json`. For a ~120-step run (probably well under an hour on a 24 GB card, though I haven't measured that), an interrupted run can simply restart. A resume test isn't worth much here. **Resume: not tested.**

## 6. Evaluation (what decides success, not the loss curve)
- On the **80 test tickets**, generate replies from: (a) the base Instruct model + your best system prompt/few-shot, and (b) the fine-tuned model. Shuffle and blind them, and have 2 support agents score each on a rubric: correct, on-policy, tone, would-send-with-edits/as-is. Report the averages and win rate of (b) over (a).
- **Watch for the main risk:** the fine-tune will copy agents' confident style and **invent** order statuses, refund promises and policy details it has no way to know. Count fabricated facts explicitly in the rubric.
- **Overfitting:** with 800 examples, if validation loss bottoms out at epoch 1–2 and rises afterwards, use that checkpoint and not the last one.
- **Regression:** 20–30 general and safety prompts (rude customer, out-of-scope request, request for another customer's data) to confirm it didn't get worse at refusing or staying polite.

## 7. Deployment note
Serve the adapter merged or with vLLM LoRA support, in **draft mode for agents** first (agent reviews and sends), not direct to customers, until the fabricated-fact rate is measured and acceptable. Pair it with retrieval over your help docs so facts come from sources, not memory.

## Acceptance gate status
| Check | Status |
|---|---|
| Data rights, PII cleaning, dedup, contamination check, splits | not run (your data) |
| Tokenizer + chat template, assistant-only loss | specified; masking check not run |
| Effective batch, steps, memory | calculated (assumes ~500 tokens/example) |
| Checkpoint/resume | limitation stated; not tested |
| Comparison with base model + regression checks | planned; not run |

**Next steps:** (1) run the prompt-only baseline on 30 tickets; (2) export and clean the tickets and measure their token lengths. Send me the length distribution and I'll fix the sequence length and step counts; (3) smoke run; (4) full run + blind evaluation.

---

# neural-architecture-researcher

**Bottom line:** By formula it's **≈2.42B parameters** (2,418,147,000, assuming RMSNorm, no biases). As specified, though, **the design is not valid**: hidden size 3000 is **not divisible by 32 heads** (3000 / 32 = 93.75), so the standard attention can't be built. Fix that first. The simplest fix is **d = 3072**, which gives head dim 96, and **f = 8192**, which together come to **≈2.53B**. The rest of the shape is reasonable for a ~2.5B model.

These numbers are **calculated** by formula (arithmetic checked with Python). An instantiated count was **not run** because PyTorch isn't available in this environment.

## 1. Geometry as given (with my assumptions marked)
| V | d | L | h | k | head dim | f | norm | positions | context | tied |
|---|---|---|---|---|---|---|---|---|---|---|
| 50,000 | 3000 | 24 | 32 | 8 | **93.75 ✗** | 8000 (gated) | not given, assumed RMSNorm (pre-norm, 2 per block + final) | not given (assumed RoPE, no params) | not given | yes |

**Divisibility checks**
- d / h = 3000 / 32 = 93.75: **fails.** Head dim must be an integer, and in practice a multiple of 8 (ideally 64/128-friendly) for fast attention kernels.
- h / k = 32 / 8 = 4: passes (4 query heads share each KV head).
- f = 8000 = 8/3 × 3000 exactly, the usual SwiGLU sizing. But 8000 is a multiple of 64 and not of 128, which is slightly kernel-unfriendly.
- V = 50,000 is not a multiple of 64. Pad the embedding to 50,048 (or 50,176 for a multiple of 128). It's a common, cheap throughput fix.

## 2. Parameter count as specified (calculated, using nominal head dim 93.75)
| Component | Formula | Count |
|---|---|---|
| Attention / layer | 2d² + 2·d·k·(d/h) = 2·3000² + 2·3000·8·93.75 | 22,500,000 |
| FFN / layer (gated) | 3·d·f = 3·3000·8000 | 72,000,000 |
| Norms / layer | 2·d | 6,000 |
| **Per layer** | | **94,506,000** |
| × 24 layers | | 2,268,144,000 |
| Embeddings (tied, so the head adds 0) | V·d = 50,000·3000 | 150,000,000 |
| Final norm | d | 3,000 |
| **Total (formula)** | | **2,418,147,000 ≈ 2.42B** |
| Total (instantiated) | | **not run** (no PyTorch here; also can't instantiate with a non-integer head dim) |

If you use LayerNorm with bias instead of RMSNorm, add 24·6,000 + 3,000 = 147,000. If attention/FFN projections have biases, add those too. The count above is only exact under the stated assumptions.

Breakdown: FFN ≈ 71% of parameters, attention ≈ 22%, embeddings ≈ 6%. That's a normal split.

## 3. Fix options
| Option | Head dim | Params (formula) | Notes |
|---|---|---|---|
| **A (recommended): d = 3072, h = 32, k = 8, f = 8192** | 96 | **2,531,920,896 ≈ 2.53B** (V = 50,000); 2,532,068,352 with V padded to 50,048 | All dims are multiples of 32/64; f = 8/3·d. This geometry has the same d/h/k/f as Llama 3.2 3B as I recall it (which uses 28 layers and a much larger vocab), so it's a well-trodden shape. Unverified here |
| B: keep d = 3000, use h = 24, k = 8 | 125 | 2,454,147,000 ≈ 2.45B | Divisible, but 125 is odd, so many fused attention kernels won't accept it or will run slowly. Not recommended |
| C: keep d = 3000, h = 32 with head dim 96 (attention inner dim 3072 ≠ d) | 96 | slightly more than as specified | Legal (W_q: 3000→3072, W_o: 3072→3000) but unusual. It breaks the "head dim = d/h" assumption in most codebases, so only use it if you need d = 3000 exactly |

I haven't changed your design. These are proposals for you to choose from.

## 4. Is the rest of the design OK?
- **Depth/width:** 24 layers at d ≈ 3k (d/L ≈ 125–128) is within the range of published 2–3B models. Nothing alarming.
- **GQA 32:8:** sensible. It cuts the KV cache 4× compared with full multi-head attention. **KV cache (calculated, option A, bf16):** 2 (K,V) × 24 layers × 8 KV heads × 96 × 2 bytes = **73,728 bytes ≈ 72 KiB per token**, so ~576 MiB per 8k-token sequence.
- **Tied embeddings with V = 50k:** a reasonable choice at this size. It saves 150M params (~6%). The 50k vocab is fairly small by current standards; a larger vocab compresses text better, especially for code and non-English text. That's a tokenizer decision, so make it with your data in view.
- **Not specified yet, and you need these before anything is buildable:** normalization type and placement, positional encoding (RoPE base?), context length, biases (yes/no), activation (SwiGLU assumed from "gated"), precision, initialization. Please fill these in.
- **What this does *not* tell you:** whether the model will be any good. A correct shape count is structural validity only. Capability depends on training data, tokens and evaluation. As a rough reference point, compute-optimal training for ~2.5B params is on the order of 50B tokens (≈20 tokens/param, the Chinchilla rule of thumb), and modern small models are often trained far beyond that.

## 5. Verify the count yourself (not executed here)
With PyTorch + `transformers` installed, option A as a Llama-style config:

```python
from transformers import LlamaConfig, LlamaForCausalLM
import torch
cfg = LlamaConfig(vocab_size=50000, hidden_size=3072, num_hidden_layers=24,
                  num_attention_heads=32, num_key_value_heads=8,
                  intermediate_size=8192, tie_word_embeddings=True,
                  attention_bias=False, mlp_bias=False)
with torch.device("meta"):          # no memory allocated
    m = LlamaForCausalLM(cfg)
print(sum(p.numel() for p in m.parameters()))   # expect 2,531,920,896
```
Note: `parameters()` counts tied weights once. If the result differs from the formula, the difference should be explained by biases or extra norms.

## 6. Prior art (by mechanism, from memory, not searched)
Pre-norm decoder + RMSNorm + RoPE + SwiGLU + GQA is the standard Llama-family recipe, also used by Mistral, Qwen and Gemma variants. Nothing in this spec is a new mechanism, which is fine for a solid baseline. If you're planning a novel component, tell me what it is, and I'll set up a matched-compute ablation plan (same params, tokens and compute, ≥3 seeds) against this as the baseline.

## Acceptance gate
| Check | Status |
|---|---|
| Geometry fully specified | **failed**: norm, positions, context and biases missing |
| Divisibility / shapes | **failed** for d/h as given; passes for option A |
| Parameter count by formula | passed (calculated) |
| Instantiated count | not run |
| Capability | not applicable: no training or evaluation exists |
