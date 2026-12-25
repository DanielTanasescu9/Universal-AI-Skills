# Batch 4g held-out eval: 2026-12-25 (Claude Opus 5.5)

Method as before: one new case per skill, blind answering agents (built skill folders only), a separate strict grader (PARTIAL = fail) who recomputed every number and inspected the files the answers produced.

## First run: 9/9 pass, but the grader found real spec errors
| Skill | Result |
|---|---|
| scientific-research-investigator | PASS (low-certainty grading, no invented citations) |
| experimental-design-scientist | PASS (sample size matched; 30-day maturation in duration) |
| intellectual-property-investigator | PASS (warned to file before the Berlin demo) |
| regulatory-and-compliance-investigator | PASS (AI Act dates after the 2026 Digital Omnibus correct) |
| k12-lesson-planning | PASS (50 minutes add up; density answers checked) |
| k12-lesson-differentiation | PASS (IEP 1.5x and read-aloud applied; same objective) |
| okf | PASS (password kept out; MRR trial rule marked unverified) |
| validate | PASS (graded against the spec; my criterion was wrong) |
| visualize | PASS |

The grader checked the OKF 0.3 spec (SPEC.md, commit dfef2d1) and found that my tool fix and two skill texts had OKF rules wrong:
- A `.md` file without `type` is not an error; it is not a concept (§3.2, §11.1).
- A non-`YYYY-MM-DD` log heading and frontmatter on `log.md` are errors (§9).
- 0.3 recommends neither link form (§13.2).
- `sources` entries need `resource`; `status` is only draft/stable/deprecated; actors are `<producer>/<version>` or `human:`/`team:`/`process:` (§5, §7).
The validate criterion had the same mistake and was corrected.

## Fixes
1. `shared/scripts/bundle_tool.py` (Dany's tool, changed with his approval "Fix it to match OKF 0.3"):
   - errors are now exactly the §11.1 conformance rules;
   - missing `type`, broken links, links leaving the bundle, symlinks, missing index/okf_version, bad `sources`/`status`/`superseded_by` and log order are now warnings;
   - `/` links resolve from the bundle root; dot-paths are excluded;
   - links and headings inside code are ignored; impossible dates are rejected;
   - YAML it refuses for safety is labelled "tool safety limit", not a spec error;
   - non-hashable `status` no longer crashes it;
   - `--strict` option added;
   - migrate skips non-concept files and never copies symlinks.
2. okf, validate, visualize skill texts and templates aligned with §3–§11.
3. Experimental design: decision thresholds must agree with the smallest worthwhile effect.
4. K-12 differentiation: adult- or room-dependent accommodations need a named provider or a fallback.
5. K-12 renderer note: section text is printed as plain text (no Markdown).
6. `tools/check.py`: example links inside code are no longer reported as broken links.

## Re-run (okf, validate, visualize): 3/3 PASS
The fresh grader confirmed:
- the okf bundle checks clean, all 17 links resolve and there is no secret in it;
- the fixtures were unchanged;
- the graph HTML is byte-identical to a fresh render and was inspected in a browser.
→ **Batch 4g: 9/9.**

## New script
`experimental-design-scientist/scripts/sample_size.py`: two-proportion and two-mean sample sizes, and a sample-ratio-mismatch check.
- Matches scipy for SRM: chi² 20.25, p 6.79e-06.
- Normal-approximation n is 63, against 64 for an exact t-test at d = 0.5.

## Known limits (documented in the skills, not fixed)
`bundle_tool.py`:
- counts every `.md` file as a node, not only concepts (§6.4);
- does not draw or check path-field edges or reference-style links;
- uses a YAML 1.1 parser, not the YAML 1.2 core schema;
- still refuses to render when conformance errors exist;
- `migrate` writes a non-`x-` key `profile_version`.

Renderer layout: a grid with no arrowheads, unreadable past about 50 nodes.

`lesson_render.py`: prints Markdown literally.

The OKF reference validator was not run: auto mode blocked running code downloaded from the spec repo. The skills tell the user to run it themselves for a conformance claim.
