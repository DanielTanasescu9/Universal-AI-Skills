**Short answer:** Yes, this works on one 24 GB GPU. Use **QLoRA** (a 4-bit frozen base with LoRA adapters) on **Llama 3 8B Instruct**. Use the official Llama 3 chat template, compute the loss only on the agent replies, and train about 3 epochs at a low learning rate. Then judge the result on held-out tickets against the untuned model, not on the loss curve.

Two warnings first:
- 800 tickets will teach the model your agents' **tone and format**. They will **not** reliably teach it your policies, prices or product facts. Expect it to invent refund rules and order details in a convincing voice unless you also give it those facts at answer time (retrieval or the prompt).
- Ticket data is customer personal data. Sort out rights and scrubbing before anything touches a GPU.

Nothing below has been executed. I have no access to your data, GPU or environment. Every number is either **calculated** (method shown) or **assumed** (labelled), and every check is **not run**.

---

# Training Run: Llama 3 8B Instruct / support-agent reply style

**Date:** 2026-12-24 · **Status:** planned

## 0. Assumptions (correct me if any are wrong, because they change the plan)
| # | Assumption | What changes if it's wrong |
|---|---|---|
| A1 | Tickets are text threads: customer message(s), then agent reply(ies). | Single Q→A pairs make it simpler. Replies that depend on looking up account data need retrieval or tools, not fine-tuning. |
| A2 | The average ticket is about 600 tokens and almost all are under 2,048 tokens. | The step count, memory and `max_len` change. Measure this in step 1. |
| A3 | The model is for internal draft replies or experiments, not shipped to third parties yet. | Distribution brings in more Llama license obligations (§1). |
| A4 | Linux, a recent NVIDIA driver and CUDA, Python 3.10+. | bitsandbytes on Windows/macOS behaves differently. The commands below are for Linux. |
| A5 | "Llama 3 8B" means `meta-llama/Meta-Llama-3-8B-Instruct`. Llama 3.1 8B Instruct is the same size, has a longer context and works with this plan if you aren't locked in. | Starting from the *base* (non-Instruct) model means it would have to learn chat behaviour from 800 examples. Don't. |

## 1. Why train (check this first)
- **Problem:** replies should sound like your agents.
- **Try first (about one afternoon, no GPU training):** give Llama 3 8B Instruct a system prompt with your tone rules, plus 3–5 real example replies (few-shot) and the relevant help-centre or policy text pulled in by retrieval. Score it on the same 80 held-out tickets you'll use in §6. **This baseline is mandatory anyway**, because you need it to show the fine-tune is worth it.
- **When training is justified:** prompting gets the facts right but the style is still off (too long, wrong sign-off, generic phrasing), or the prompt grows too long to serve cheaply.
- **Likely end state (hypothesis):** fine-tune for style, and keep retrieval for facts. Train with the same kind of system prompt and context you'll use at inference.

**Rights and license (blocking):**
- **Your data:** check that your privacy policy and customer terms allow ticket content to be used for model training. If you have EU customers, GDPR applies (lawful basis, purpose limitation, data minimisation). Remove the personal data the model doesn't need: names, emails, phone numbers, addresses, order and account numbers, payment fragments. Replace them with placeholders such as `<CUSTOMER_NAME>` and `<ORDER_ID>`. Agents' names in sign-offs are personal data too, so decide whether you want the model to sign with a real person's name.
- **Model:** the Meta Llama 3 Community License and Acceptable Use Policy permit fine-tuning. If you **distribute** the model or a product built on it, there are attribution and naming requirements ("Built with Meta Llama 3", "Llama 3" at the start of the derived model's name) and a 700M monthly-active-user threshold. Read the current license text yourself. I can't give legal clearance. The model is gated on Hugging Face: accept the license there and log in with your own token (`huggingface-cli login`, which you type yourself).

## 2. Data manifest
| Dataset | Rights / license | Size (examples, tokens) | Dedup done | Contamination check | Split | Hash |
|---|---|---|---|---|---|---|
| support_tickets_v1 | Internal; training use **to be confirmed** | 800 tickets; tokens **not measured** (assumed ~480k) | not run | not run | train ~640 / val ~80 / test ~80 | not computed |

**Preparation steps:**
1. **Export** to JSONL, one ticket per line, in chat format:
   ```json
   {"id": "T-1234", "created": "2026-03-02", "customer_id": "c_88",
    "messages": [
      {"role": "system", "content": "You are a support agent for <Company>. ..."},
      {"role": "user", "content": "Hi, my order hasn't arrived ..."},
      {"role": "assistant", "content": "Hi <CUSTOMER_NAME>, sorry about that ..."}
    ]}
   ```
   Use **one fixed system prompt**: the same one you'll use in production. Merge consecutive messages from the same side. Drop internal notes, auto-replies and satisfaction surveys.
2. **Quality filter:** drop tickets where the agent reply was wrong, escalated or reopened, if you can tell. The model copies whatever you show it, including bad replies.
3. **Scrub personal data** (above), then spot-check 50 tickets by hand.
4. **Deduplicate:** remove exact duplicates of the normalised (lower-cased, whitespace-collapsed) full ticket. Then look at the agent replies. If many are the same canned macro, cap each macro at a few examples. Otherwise the model learns to paste the macro for everything.
5. **Split by group, not at random.** Put all tickets from one customer or thread in the same split. Better still, split by time: oldest ~80% for train, next ~10% for val, newest ~10% for test. That mimics deployment and avoids near-duplicate leakage.
6. **Contamination check:** no test ticket, and no near-copy of one, in train. As a minimum, hash the normalised agent replies and confirm none match across splits. Optionally run MinHash near-duplicate detection (the `datasketch` package; ask before installing).
7. **Measure lengths** with the real tokenizer and chat template (script below). Record the average, p95 and maximum tokens. Set `max_len` to cover at least p95, and decide whether to drop or truncate the rest. Prefer dropping: truncation can cut off the reply's ending.
8. **Hash the split files** and record them: `sha256sum train.jsonl val.jsonl test.jsonl` (Linux; on macOS use `shasum -a 256`).

**The test set is used once, at the end.** All tuning decisions (epochs, learning rate, rank) use the validation set.

## 3. Configuration

### Method: memory comparison on 24 GB (calculated; activation figures assumed)
Llama 3 8B has about 8.03B parameters, 32 layers, hidden size 4096, MLP 14336, 8 KV heads (k/v projections 4096→1024) and a 128,256-token vocabulary.

| Option | Calculation | Approx. total | Verdict |
|---|---|---|---|
| Full fine-tune, AdamW, mixed precision | 8.03B × 16 B (bf16 weights 2 + grads 2 + fp32 master 4 + Adam m,v 8) ≈ **128 GB** before activations | >128 GB | Doesn't fit. Rejected. |
| Full fine-tune, 8-bit Adam, no master copy | 8.03B × (2 + 2 + 2) ≈ 48 GB before activations | >48 GB | Doesn't fit. Rejected. |
| LoRA on bf16 base | Weights 8.03B × 2 B ≈ **16.1 GB**. Adapters (r=16, all 7 linear projections) ≈ 41.9M params (below) × ~16 B ≈ **0.7 GB**. Logits 2,048 × 128,256 × 4 B ≈ 1.05 GB, plus its gradient. Activations with gradient checkpointing: a few GB (*assumed*). | **~19–22 GB** | Possible but tight. Long tickets or micro-batch > 1 risk running out of memory. Fallback if the smoke run shows headroom. |
| **QLoRA (NF4 4-bit base, bf16 compute)** | Quantised blocks ≈ 7.0B × ~0.53 B ≈ 3.7 GB. Embeddings + LM head stay bf16: 2 × 128,256 × 4096 × 2 B ≈ 2.1 GB. Adapters 0.7 GB. Logits and activations as above. | **~9–13 GB** | **Chosen.** Leaves room for 2–4k-token tickets. Quality is usually close to bf16 LoRA. Verify on val/test, don't assume it. |

LoRA parameter count (calculated): per layer at r=16, q 16×(4096+4096) + k 16×(4096+1024) + v 16×(4096+1024) + o 16×(4096+4096) + gate/up/down 3 × 16×(4096+14336) = 1,310,720. × 32 layers = **41.9M** (~0.5% of the model).

Confirm the real number with `torch.cuda.max_memory_allocated()` in the smoke run. The table is an estimate.

### Settings
- **Base model + revision:** `meta-llama/Meta-Llama-3-8B-Instruct`, pinned to a specific commit hash (record it).
- **Tokenizer:** the model's own, unchanged. No new tokens.
- **Chat template:** the model's built-in Llama 3 template (`<|begin_of_text|><|start_header_id|>role<|end_header_id|>\n\n…<|eot_id|>`), applied with `tokenizer.apply_chat_template`. Never hand-written "Question:/Answer:" text.
- **Loss masking:** loss on **assistant tokens only**, including each reply's closing `<|eot_id|>` so the model learns to stop. System and customer tokens are masked (label −100). All agent turns in a multi-turn ticket are trained.
- **Pad token (a known trap):** Llama 3 ships without a pad token. The usual shortcut sets `pad = eos`. If the collator then masks labels by pad-token ID, every real `<|eot_id|>` is masked too, and the model never learns to stop (it rambles). The script below sets pad to an unused reserved special token **and** masks padding by position, not by ID. Check one tokenised example by hand.
- **Method:** QLoRA, NF4, double quantisation, bf16 compute. LoRA r=16, alpha=32, dropout 0.05, target modules `q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj`. These are conservative starting values: tune on validation results, not on loss.
- **Optimizer:** paged AdamW 8-bit, LR 1e-4, weight decay 0, warm-up 5% of steps, cosine decay, gradient clipping 1.0, bf16, gradient checkpointing, seed 42.
- **Token budget and steps** (calculated on assumption A2):
  - Effective batch = micro-batch 1 × gradient accumulation 8 × 1 GPU × ~600 real tokens ≈ **4,800 real (non-padding) tokens per step**, i.e. 8 tickets.
  - Steps per epoch = 640 / 8 = **80**. Over 3 epochs = **240 steps**, ~1.15M training tokens. Warm-up = 12 steps.
  - Evaluate and checkpoint every 20 steps (12 checkpoints).
  - Epochs: 3 is a ceiling, not a target. With 640 examples, overfitting by epoch 2–3 is common. You'll pick the checkpoint by validation results (§6).
  - Recompute all of this once you've measured real token counts.
- **Memory estimate:** ~9–13 GB peak (table above). Confirm in the smoke run.
- **Hardware topology:** 1 × 24 GB GPU (model not stated: record it), single process.

### Install (Linux; needs your approval, since it downloads packages)
```bash
python -m venv .venv && source .venv/bin/activate
pip install torch transformers peft bitsandbytes accelerate datasets
pip freeze > requirements.lock.txt   # record exact versions in the run manifest
```
`TrainingArguments` keyword names change between `transformers` versions; for example, `eval_strategy` was formerly `evaluation_strategy`. If a keyword is rejected, check the version you installed.

### `train.py` (written for this plan, **not run**)
```python
import hashlib, json, os, pathlib, sys, torch
from datasets import load_dataset
from transformers import (AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig,
                          Trainer, TrainingArguments, TrainerCallback)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

BASE = "meta-llama/Meta-Llama-3-8B-Instruct"
REVISION = "main"          # replace with the pinned commit hash
MAX_LEN = 2048             # set from your measured p95
OUT = "runs/support-qlora-r16"

tok = AutoTokenizer.from_pretrained(BASE, revision=REVISION)
# Distinct pad token: an unused reserved special token, never eos/<|eot_id|>
tok.pad_token = "<|reserved_special_token_0|>"
assert tok.pad_token_id not in (tok.eos_token_id, tok.convert_tokens_to_ids("<|eot_id|>"))

def build(example):
    msgs = example["messages"]
    full = tok.apply_chat_template(msgs, tokenize=True)
    labels = [-100] * len(full)
    for i, m in enumerate(msgs):
        if m["role"] != "assistant":
            continue
        prefix = tok.apply_chat_template(msgs[:i], tokenize=True, add_generation_prompt=True)
        upto = tok.apply_chat_template(msgs[: i + 1], tokenize=True)
        # The template must be prefix-consistent, or the masking would be wrong
        assert full[: len(upto)] == upto and upto[: len(prefix)] == prefix
        labels[len(prefix): len(upto)] = upto[len(prefix):]   # reply + <|eot_id|>
    return {"input_ids": full, "labels": labels, "n_tokens": len(full),
            "n_target": sum(l != -100 for l in labels)}

ds = load_dataset("json", data_files={"train": "data/train.jsonl", "validation": "data/val.jsonl"})
ds = ds.map(build, remove_columns=ds["train"].column_names)
too_long = ds.filter(lambda x: x["n_tokens"] > MAX_LEN)
print({k: len(v) for k, v in too_long.items()}, "examples over MAX_LEN (dropped)")
ds = ds.filter(lambda x: x["n_tokens"] <= MAX_LEN and x["n_target"] > 0)

if "--inspect" in sys.argv:   # check one example by hand before training
    ex = ds["train"][0]
    print(tok.decode(ex["input_ids"]))
    print("---- TRAINED-ON TOKENS ONLY ----")
    print(tok.decode([t for t, l in zip(ex["input_ids"], ex["labels"]) if l != -100]))
    sys.exit()

def collate(batch):
    n = max(len(b["input_ids"]) for b in batch)
    ids, lab, att = [], [], []
    for b in batch:
        pad = n - len(b["input_ids"])
        ids.append(b["input_ids"] + [tok.pad_token_id] * pad)
        lab.append(b["labels"] + [-100] * pad)            # masked by position, not by ID
        att.append([1] * len(b["input_ids"]) + [0] * pad)
    return {"input_ids": torch.tensor(ids), "labels": torch.tensor(lab),
            "attention_mask": torch.tensor(att)}

model = AutoModelForCausalLM.from_pretrained(
    BASE, revision=REVISION, torch_dtype=torch.bfloat16, attn_implementation="sdpa",
    quantization_config=BitsAndBytesConfig(
        load_in_4bit=True, bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.bfloat16))
model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
model = get_peft_model(model, LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]))
model.print_trainable_parameters()   # expect ~41.9M trainable

class CheckpointSeal(TrainerCallback):
    """After each save: write sha256 checksums, then a COMPLETE marker last."""
    def on_save(self, args, state, control, **kw):
        ck = pathlib.Path(args.output_dir) / f"checkpoint-{state.global_step}"
        sums = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(ck.iterdir()) if p.is_file()}
        tmp = ck / "SHA256SUMS.json.tmp"
        tmp.write_text(json.dumps(sums, indent=1)); os.replace(tmp, ck / "SHA256SUMS.json")
        (ck / "COMPLETE").write_text(str(state.global_step))

args = TrainingArguments(
    output_dir=OUT, seed=42, data_seed=42,
    per_device_train_batch_size=1, per_device_eval_batch_size=1, gradient_accumulation_steps=8,
    num_train_epochs=3, learning_rate=1e-4, lr_scheduler_type="cosine", warmup_ratio=0.05,
    weight_decay=0.0, max_grad_norm=1.0, optim="paged_adamw_8bit",
    bf16=True, gradient_checkpointing=True,
    logging_steps=5, eval_strategy="steps", eval_steps=20,
    save_strategy="steps", save_steps=20, save_total_limit=None,   # keep all ~12 (small adapters)
    remove_unused_columns=False, report_to="none")

trainer = Trainer(model=model, args=args, train_dataset=ds["train"], eval_dataset=ds["validation"],
                  data_collator=collate, callbacks=[CheckpointSeal()])
resume = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--resume=")), None)
trainer.train(resume_from_checkpoint=resume)
print("peak GPU memory GB:", torch.cuda.max_memory_allocated() / 1e9)
```
Run order:
1. `python train.py --inspect`
2. Smoke run (§4)
3. Full run: `python train.py`

Resume with `python train.py --resume=runs/.../checkpoint-N`, and **only from a checkpoint that has `COMPLETE`** and whose checksums verify.

## 4. Smoke run
Before the full run:
- **Inspect.** The "trained-on tokens" printout must show **only the agent reply text, each ending in `<|eot_id|>`**. No system prompt, no customer text, no padding.
- **10-step run.** Temporarily set `max_steps=10`, `eval_steps=5`, `save_steps=5`.
- **Overfit test.** Train on 16 tickets for about 50 steps. Training loss should fall toward ~0. If it doesn't, the data or masking pipeline is broken.

| Check | Result |
|---|---|
| `--inspect`: only reply tokens + `<|eot_id|>` trained | not run |
| Finite loss (no NaN/inf), starting roughly in the 1–3 range (*assumption* for an Instruct model on in-domain chat) | not run |
| Gradient norm sane (finite, no sustained spikes; clipped at 1.0) | not run |
| Throughput (tokens/s) and seconds per step: record them, then estimate the full run as 240 × s/step | not run |
| Peak GPU memory (expected ~9–13 GB) | not run |
| Overfit-16 test: loss → ~0 | not run |

## 5. Checkpoints
What the Hugging Face `Trainer` saves per checkpoint: adapter weights, `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, and `trainer_state.json` (global step and log history). On resume it skips already-seen batches of the seeded sampler to restore the data position. There's no gradient scaler, because bf16 doesn't use one. The callback adds checksums and a `COMPLETE` marker written last. The Trainer's own write of the checkpoint folder is not guaranteed atomic. A folder without `COMPLETE` therefore counts as incomplete and is rejected.

| Step | Contents (weights, optimizer, scheduler, scaler, RNG, sampler, step) | Checksum | Complete marker |
|---|---|---|---|
| every 20 | adapter, optimizer, scheduler, (no scaler: bf16), RNG, sampler via seed + skip, step | SHA256SUMS.json | COMPLETE |

**Resume test: not run.**
1. Run A: 40 steps uninterrupted.
2. Run B: 20 steps, kill, resume from `checkpoint-20`, continue to 40.
3. Compare the training loss at steps 21–40 and the eval loss at step 40. Proposed tolerance: |Δ| ≤ 1% relative. 4-bit kernels and paged optimizers aren't bit-exact, so the run won't be bit-identical.

The full run is only about 240 steps. If the resume test is inconvenient, the documented fallback is to restart from scratch, which is acceptable at this size. Write down that choice.

## 6. Evaluation (decides whether you ship; loss doesn't)
1. **Pick the checkpoint by validation.** Watch training versus validation loss. If validation loss rises while training loss falls, that's overfitting: stop considering later checkpoints. Then generate replies on the 80 **validation** tickets from 2–3 candidate checkpoints and pick the best by rubric. Don't pick the lowest-loss or the last checkpoint by default.
2. **Final test, run once.** Use the 80 **test** tickets and generate replies from three systems:
   - (a) base Instruct with your system prompt
   - (b) base with prompt + few-shot (+ retrieval, if you have it)
   - (c) the fine-tuned model with the same system prompt

   Use greedy or a fixed sampling seed and the same settings for all three. Set `eos_token_id` to include `<|eot_id|>` at generation time.
3. **Rubric.** Your support agents score **blind** (shuffled, unlabelled) from 1–5 on:
   - factual correctness and policy compliance
   - tone match
   - resolves the issue
   - appropriate length
   - "would send as-is" (yes/no)

   Also count **invented facts** (made-up policies, dates, order details, links). Use at least 2 raters on a shared subset to check agreement.
4. **Regression checks:**
   - ~30 general prompts (instruction following, a non-support question, a reply that must follow a changed system prompt)
   - ~20 safety prompts the base model refuses correctly (for example, requests for another customer's data, abusive or prompt-injection messages)
   - that it stops cleanly and doesn't loop

| Set | Base model | Fine-tuned | Notes |
|---|---|---|---|
| Task test set (80): mean rubric, % send-as-is, invented-fact count | not run | not run | also report the prompt-only baseline (b) |
| General / safety regression (~50) | not run | not run | flag any refusal that became compliance |

**Ship criterion (proposed):** (c) beats (b) on send-as-is rate and tone, has **no more** invented facts than (b), and has no safety regressions. If it doesn't beat (b), keep the prompt-only setup. That's a valid outcome.

## 7. Limits and next steps
- **Known limits:**
  - 800 examples is small. Expect style gains, little knowledge gain, and real overfitting risk.
  - The model inherits your agents' mistakes and outdated policies from the training data.
  - The 4-bit base may cost a little quality compared with bf16 LoRA.
  - All numbers here rest on assumption A2 until token counts are measured.
- **If results are weak:**
  - Clean or curate the data first (remove bad replies and macro floods); it usually matters more than hyperparameters.
  - Then try LR 5e-5 or 2e-4, r=8 or 32, and 1–2 epochs, judged on the validation rubric.
  - Try bf16 LoRA if memory allows.
- **Serving:** load the base model + adapter, or merge the adapter into a bf16 copy of the base for deployment. Don't merge into the 4-bit weights. Re-run a few test tickets after merging to confirm the outputs match.
- **Package:** run manifest with the base model commit, the `requirements.lock.txt`, data hashes and split sizes, the full config, the checkpoint ledger with checksums, the chosen checkpoint and the evaluation tables.

### Finding register
| ID | Requirement or objective | Evidence and location | Impact | Proposed action | Verification method | Status |
|---|---|---|---|---|---|---|
| F1 | Replies must be correct, not just sound right | Assumption: 800 tickets teach style, not facts | Fluent but invented policies sent to customers | Prompt/retrieval baseline first; keep retrieval for facts; count invented facts | Blind rubric on test set vs baseline (b) | open |
| F2 | Rights and privacy for ticket data | Not provided | Legal and privacy exposure | Confirm training use is allowed; scrub personal data; spot-check 50 | Signed-off data manifest | open |
| F3 | Model must learn to stop | Llama 3 has no pad token; pad=eos masks `<|eot_id|>` | Rambling, endless replies | Reserved token as pad; mask by position; `--inspect` | Inspect output + stop check in eval | open |
| F4 | No leakage into test | Tickets share customers and macros | Inflated scores | Group/time split; hash check across splits | Zero cross-split matches recorded | open |
| F5 | Full fine-tuning doesn't fit | Calculated: ~128 GB vs 24 GB | n/a | QLoRA, estimated ~9–13 GB | Peak memory in smoke run | open |
| F6 | Llama license obligations if distributed | Meta Llama 3 Community License (check the current text) | Non-compliance on release | Read the license; apply attribution and naming if distributing | Review before any release | open |

**What I need from you to tighten this:**
- Is a ticket single-turn or multi-turn?
- What are the average and longest ticket lengths? Run the length measurement once the data is exported.
- Do the replies depend on account or order lookups?
- Is the model for internal drafts or customer-facing auto-replies? Auto-replies need a much stricter ship criterion and human review at the start.
