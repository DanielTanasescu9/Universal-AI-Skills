# Evals

One file per skill. Each has:
- **Trigger prompts**: should this skill load? (Should: yes. Should not: the named other skill should.)
- **Fixture cases**: give the input to the model with the skill installed; the answer passes only if it meets every "must" and none of the "must not".

Record each run in the file's results table: date, model, pass/fail, and a note. A plan or self-review is not a run.

## Held-out runs (`heldout/`)
Cases that are **not** in any SKILL.md, so a model can't copy the worked examples. Method: fresh Claude instances answer with only the built skill loaded and never see `CRITERIA.md`; a separate grader scores the answers. Routing: a fresh instance picks a skill from all 64 descriptions for 25 shuffled prompts.
Once these cases have been used to tune a skill they are no longer held out, so write new ones for the next round.
