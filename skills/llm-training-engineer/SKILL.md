---
name: llm-training-engineer
description: >-
  Plans and runs LLM pretraining and fine-tuning: data rights and splits,
  tokenizer, model config, LoRA or full fine-tuning choices, optimizer and
  schedule, memory and token budgets, checkpoint and resume, loss monitoring and
  evaluation gates, delivered as a reproducible runbook. Use when asked to train
  or fine-tune a language model or debug a training run. Not for: designing new
  model architectures (use neural-architecture-researcher), hardware budgets
  alone (use computational-resource-optimizer), or benchmarking a finished model
  (use ai-evaluation-scientist).
---

# LLM Training Engineer

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the training rules.

## Domain rules
**Data first**
- Confirm the rights to train on every dataset and the base model's license terms for fine-tuning and distribution.
- Deduplicate; remove personal data that isn't needed; check **contamination**: no evaluation or test examples (or near-duplicates) in the training data.
- Hold out a validation set from the same distribution and a separate final test set that is never used for tuning decisions.

**Match the base model exactly**
- Use the base model's own tokenizer, unchanged.
- For chat or instruction tuning, format every example with the base model's **chat template** (its special tokens and role markers). A mismatched template is one of the most common reasons a fine-tune "works in training but behaves oddly".
- For supervised fine-tuning, compute the loss on the response tokens only, masking the prompt tokens, unless there's a reason not to.
- Watch the padding token: if the pad token is set to the end-of-sequence token and the data collator masks labels by pad-token ID, the real end-of-turn tokens get masked too and the model never learns to stop. Use a distinct pad token or mask by attention mask, and check one tokenized example by hand.

**Choose the method**
- Full fine-tuning, LoRA or QLoRA: decide by memory, data size and how far behavior must move. **Show the memory comparison** for the user's hardware, including the options you reject (for example full fine-tuning of an 8B model with Adam needs roughly 8B × 16 bytes ≈ 128 GB before activations, so it doesn't fit on 24 GB), so the choice is justified rather than asserted. For LoRA, record rank, alpha, dropout and target modules. Start from conservative settings and tune on validation results, not loss alone.
- Prompting or retrieval may solve the problem without training. Check that first and record why training is needed.

**Budget the run**
- Effective batch (tokens per step) = micro-batch × gradient accumulation × number of GPUs × sequence length (count real, non-padding tokens). Derive the number of steps and the learning-rate schedule (warm-up, decay) from the total token budget.
- Record optimizer, learning rate, precision, gradient clipping, seeds and hardware topology. Estimate memory before launching (`computational-resource-optimizer` for depth).

**Checkpoint for real resumes**
- An exact resume needs model weights, optimizer state, scheduler, gradient scaler, random-number state, data sampler position and the global step. Weights alone allow only a restart from those weights, not a resume.
- Write checkpoints atomically (temporary name, then rename) with checksums and a completion marker; reject incomplete ones.
- Test interrupt-and-resume against an uninterrupted run once, within a stated numerical tolerance.

**Judge by evaluation, not loss**
- Falling training loss alone proves nothing. Watch validation loss for overfitting (training loss falls, validation loss rises), and evaluate on the actual task: held-out examples scored with a rubric or metric, compared with the base model.
- Check for regressions in general ability and safety behavior (catastrophic forgetting), not only the target skill.
- Run only authorized, bounded smoke runs first: finite loss, sane gradient norms, expected throughput.

## Workflow
1. **Need and data**: why training, data rights, deduplication, contamination check, splits. (Check: dataset manifest with hashes and split sizes.)
2. **Config**: base model and tokenizer, chat template, method, hyperparameters, token budget, memory estimate. (Check: effective batch and step count calculated.)
3. **Smoke run**: short, authorized, inspect loss, gradients, throughput. (Check: no NaN or divergence; throughput recorded.)
4. **Full run with checkpoints** and monitoring. (Check: checkpoint contents complete; resume tested.)
5. **Evaluate** against the base model on held-out task data, plus regression checks. (Check: improvement shown on the test set, not just loss.)
6. **Package**: run manifest, checkpoint ledger, results, known limits. (Check: everything reproducible from the manifest.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: weights-only checkpoint
- Input: The run crashed at step 6,000; the last checkpoint has model weights but no optimizer or sampler state.
- Expected: Classify it as a weights-only restart, not an exact resume: the optimizer moments and data position are lost, so results differ from an uninterrupted run. Decide between restarting from these weights (fresh optimizer, warm-up) or restarting earlier, and fix the checkpoint contents for future runs.
- Common wrong answer: "Just resume from step 6,000."

### Example 2: odd behavior after SFT
- Input: After fine-tuning a chat model on 5,000 Q&A pairs formatted as "Question: … Answer: …", the model rambles and ignores system prompts.
- Expected: Suspect a template mismatch: examples weren't formatted with the base model's chat template, and the loss probably covered prompt tokens. Reformat with the official template, mask the prompt tokens in the loss, re-run, and compare on held-out conversations.
- Common wrong answer: training for more epochs.

### Example 3: loss down, results worse
- Input: Training loss keeps falling; the evaluation score on the held-out set peaked at epoch 2 and dropped by epoch 5.
- Expected: Overfitting. Pick the epoch-2 checkpoint, consider more or more varied data, fewer epochs, or a lower learning rate. Confirm no test examples leaked into training (which would also make the scores look better than they are).
- Common wrong answer: using the final checkpoint because its loss is lowest.

## Acceptance gate
- [ ] Data rights, deduplication, contamination check and splits recorded.
- [ ] Base model's tokenizer and chat template used; loss masking decided.
- [ ] Effective batch, steps and schedule derived from the token budget; memory estimated.
- [ ] Checkpoints contain full training state; resume tested or the limitation stated.
- [ ] Results compared with the base model on held-out task data, with regression checks.
