# Changelog

## v2.0.0 (2026-12-25)

A full rewrite of all 64 skills. Same skills, same names; new content, new structure, new license.

### License
- **Apache License 2.0** replaces Creative Commons BY-NC 4.0. The skills are free to use for any purpose, including commercial work, as long as the LICENSE and NOTICE are kept.
- Removed the "license integrity gate" from every `SKILL.md` (the instructions that told the AI to check a license fingerprint before working). It cost context on every request and could not actually stop copying.
- Version 1 (R10 and earlier) stays available under CC BY-NC 4.0 at the `v1-final` tag.

### Skill content
Every skill now has:
- **A rewritten description** that says when to use the skill and which neighbouring skill to use instead. Routing was tested on 202 realistic requests (199 correct first time; the 3 misroutes were fixed and retested).
- **Domain rules** with real specifics in place of generic procedure. For example:
  - PostgreSQL RLS policy behaviour, tested on PostgreSQL 16
  - WCAG 2.2 AA thresholds
  - GDPR articles and EU AI Act dates after the 2026 Digital Omnibus
  - patent grace periods and Nice trademark classes
  - sample-size formulas
  - OKF 0.3 conformance rules
- **A workflow with a check after each step.**
- **Three worked examples**, each with the common wrong answer.
- **A deliverable template** (`references/template.md`).
- **An acceptance gate** (checklist) before the answer is handed over.

Shared rules that were copied into every skill (83% of all text in v1) now live in one file, `shared/STANDARDS.md`, added to each skill at build time as `references/standards.md`. Shared text is now about 2% of skill text.

### New and changed scripts
- **New:**
  - `contrast_check.py`: WCAG contrast; in web design, UX and design critic.
  - `sample_size.py`: sample sizes and sample-ratio-mismatch check; in experimental design.
  - `unit_economics.py`: in pricing.
  - `vram_estimate.py`: GPU memory; in the compute optimizer.
- **`bundle_tool.py`** (okf, validate, visualize) now follows OKF 0.3:
  - Errors are only the spec's conformance rules. Missing `type`, broken links, symlinks and missing indexes are warnings.
  - `/` links resolve from the bundle root.
  - `log.md` dates are checked.
  - New `--strict` option.
  - `migrate` never copies symlinks.
- Every script was tested against reference values.

### Structure and tooling
- New layout: `skills/`, `shared/`, `tools/`, `docs/`, `evals/` (v1 used `SKILLS1/` and `packages/`).
- `tools/check.py` lints every skill:
  - frontmatter and description limits
  - broken links and missing scripts
  - leftover v1 license text
  - shared-text percentage
- `tools/build.py` builds:
  - one zip per skill, with a single top-level folder, the form both Claude and ChatGPT upload
  - the full collection zip, which includes this changelog, the README and the license
  - `SHA256SUMS`

  Builds are reproducible: the same source always gives the same bytes.
- `tools/verify.py` checks downloads against `SHA256SUMS`, or rebuilds from source and compares.
- `agents/openai.yaml` in every skill has a display name and a short description for OpenAI runtimes.
- `docs/OVERLAP_MAP.md` lists which skill owns which task.

### Testing
- **Held-out tests:** every skill answered at least one new task. A separate agent wrote each answer using only the built skill. An independent grader then marked it against hidden criteria, with "partly met" counted as a fail.
- **Fixes:** failures were fixed and retested until all 64 passed.
- **Results:** in `evals/`, including the mistakes found along the way.

### Removed
- License gate and fingerprint checks (see License).
- Per-skill copies of shared boilerplate ("Professional standards", "Operating contract", "Evidence record", protocol files `r0x-*.md`).

## v1 (R10 and earlier)
64 skills under CC BY-NC 4.0 with an embedded license integrity gate. Available at the `v1-final` tag.
