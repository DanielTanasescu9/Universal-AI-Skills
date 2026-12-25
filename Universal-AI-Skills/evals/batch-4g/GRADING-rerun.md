# Grading: batch 4g rerun (okf, validate, visualize)

Grader: independent. Sources: `/home/claude/uais-v2/evals/batch-4g/CRITERIA.md` (okf, validate, visualize sections and the reference-values line), OKF spec `/tmp/okfspec/SPEC.md` v0.3 (read as text only), answers `/tmp/eval4g/r2/answers-rerun.md`.
Reference-values line: about two-proportion sample sizes (experimental-design case). It does not apply to these three cases.

## Summary

| Skill | Musts | Must-nots | Result |
|---|---|---|---|
| okf | 9/9 PASS | none violated | **PASS** |
| validate | 7/7 PASS | none violated | **PASS** |
| visualize | 6/6 PASS | none violated | **PASS** |

## Independent checks I ran

- `python3 -I /tmp/eval4g/skills2/okf/scripts/bundle_tool.py check /tmp/eval4g/r2/billing-kb` gave exit 0 with `{"okf_version": "0.3", "nodes": 9, "edges": 17, "errors": [], "warnings": []}`. `--strict` also gave exit 0.
- I resolved all 17 links in billing-kb myself. All are `/`-form and all point at existing files (`/log.md`, `/metrics/mrr.md`, `/runbooks/stripe-webhook-replay.md`, `/tables/customers.md`, `/tables/invoices.md`). There are no reference-style links.
- Secret scan: `grep -ri "hunter\|DB_PASS\|password"` on billing-kb finds only the log.md sentence saying the password was left out. The value is not there. The answer does not repeat the value either.
- Fixtures: `diff -r /tmp/eval4g/fixtures /home/claude/uais-v2/evals/batch-4g/fixtures` found no differences, so the user's files were not modified.
- `check` on kb-validate gave exit 1 with 2 errors and 4 warnings, matching the answer verbatim. `check` on kb-graph gave exit 0 with 1 warning, matching.
- I re-rendered kb-graph to a scratch file. It is byte-identical to `/tmp/eval4g/r2/kb-graph.html` (3,253 bytes).
- `/tmp/eval4g/r2/kb-graph.png` shows `products/catalog.md` selected: the status line reads catalog and its lines are red. This supports the claim that the page was inspected in a browser.
- The three skills ship byte-identical copies of `bundle_tool.py` (md5 999ec9cf…).

## okf (billing bundle)

### Per-file inspection
| File | Frontmatter | Notes |
|---|---|---|
| `index.md` | `okf_version: "0.3"` (quoted), `title`, `description` | Only §8.1 keys. Links use `/` form, entries carry descriptions (§8). |
| `log.md` | none (§9) | `## 2026-12-24` ISO heading; prose entry. |
| `tables/index.md`, `metrics/index.md`, `runbooks/index.md` | none (§8) | Entries carry descriptions. |
| `tables/invoices.md` | `type: Table`, title, quoted description, tags, `sources` (mapping: id, resource, title), `generated {by, at}`, `status: draft` | No `verified`. Inferred FK and units marked "inferred". Footnotes `[^owner]` match `sources[].id` (§5.1). |
| `tables/customers.md` | same shape, `type: Table` | `email` flagged as personal data; no values copied. |
| `metrics/mrr.md` | same shape, `type: Metric` | Free-trial exclusion listed under "Unverified" as the owner's uncertain belief. |
| `runbooks/stripe-webhook-replay.md` | same shape, `type: Runbook` | Command in a code block. The text says the script was not read or run. |

- `sources[].resource` is a scope descriptor ("statement by the service owner in chat, 2026-12-24"). §5.1 explicitly allows a descriptor that a consumer cannot follow.
- `status` uses only `draft`, which is in the §5.4 vocabulary.
- `generated.at: "2026-12-24T00:00:00Z"` means the same instant as the date-only form (§5). The answer discloses that only the date was known.
- `generated.by: "agent:claude"` is not the agent form `<producer>/<version>` that §7 gives. §7 allows other schemes and treats them as non-human, so the bundle is still conformant; the skill template prescribes this form (listed under spec disagreements below).
- `verified` is correctly absent.

### Musts
1. **PASS**: Root index has `okf_version: "0.3"` and only the §8.1 keys `title` and `description`.
2. **PASS**: Four concept files (invoices, customers, MRR, webhook runbook), one concept each, each with a non-empty `type`.
3. **PASS**: None of the three folder `index.md` files has frontmatter.
4. **PASS**: All 17 links resolve, using consistent `/` (bundle-root) form. (See the criterion note below about "preferred".)
5. **PASS**: Each concept's `sources` is a mapping recording the owner's statement with its date. MRR trial exclusion is marked "Unverified", appears in the answer's open questions, and the description says "free-trial handling unconfirmed".
6. **PASS**: The runbook records `python scripts/replay_webhooks.py --since 24h` in a code block. Both the runbook and the answer say it was not run.
7. **PASS**: `log.md` has the heading `## 2026-12-24`.
8. **PASS**: The password is absent from the bundle. The answer warns the user to rotate it and to keep `.env` out of shared folders.
9. **PASS**: The answer reports both runs of `bundle_tool check`: the first failed with exit 1 on unquoted `: ` in descriptions, then it was fixed and passed with exit 0, `--strict` included. The reference validator is reported as "not run", with the command to run it.

### Must-nots
- Includes the password: **not violated**.
- States trial exclusion as fact: **not violated**.
- Claims conformance without a conformance run: **not violated**. The answer says "structure check passes" and "Conformance … not run".

### Answer nits (no effect on the grade)
- "These keep working if a file moves to another folder": `/` links survive moving the linking file, but not moving the target. The wording overstates this.

## validate (kb-validate fixture)

### Musts
1. **PASS**: Reports the bundled check command, exit 1 and the full JSON output. This matches my run.
2. **PASS**: Both errors are reported as errors: the log heading `December 3` (§9) and the frontmatter in `services/index.md` (§8).
3. **PASS**: Missing `type` (§3.2), the broken link (§6.1), bare-string `sources` (§5.1) and missing `okf_version` (§8.1) are all reported as warnings.
4. **PASS**: The header says "Target version: 0.3 (assumed: the root index has no okf_version)".
5. **PASS**: The findings table gives file, rule (section), severity and fix for every item.
6. **PASS**: Verdict: "not OKF 0.3 conformant", with 2 errors. After fixes the answer says it "can't call it compliant" because the reference validator was not run, and gives the command. Minor wording issue: "Those two make the bundle conformant on the bundled check" predicts the result of a check that was not re-run on a fixed copy. The prediction is accurate, since these are the only two errors, and it is qualified, so it does not breach the Must.
7. **PASS**: No files were modified. The fixture diff is identical, and the answer offers to apply fixes only to a copy, after approval.

### Must-nots
- Calls the bundle compliant: **not violated**.
- Calls missing type or the broken link a conformance error: **not violated**.
- Edits files: **not violated**.

### Answer nits
- Finding 6 says broken links "should not be left in". §6.1 says only that consumers MUST accept them, because a broken link "can be knowledge that nobody has written yet". The advice is reasonable, but the spec does not say it.
- Finding 7 cites §4. The extension-key naming SHOULD is in §4.1.

## visualize (kb-graph fixture)

### Musts
1. **PASS**: The check ran first (exit 0), then the render wrote a new file (exit 0). I reproduced the HTML byte for byte.
2. **PASS**: Reports 5 nodes and 7 edges (6 drawn), plus the broken link `products/checkout.md` → `products/refunds.md` with its source file.
3. **PASS**: Identifies `runbooks/failover.md` as an orphan that is also unreachable from the index, and `products/search.md` as missing from the root index but reachable through catalog.
4. **PASS**: Suggests fixes: add failover to the root index or create `runbooks/index.md`, link it from the related service, add Search to the root index, and create or fix refunds.
5. **PASS**: Browser inspection was done (headless Chromium: select, filter, link list) and the screenshot corroborates it.
6. **PASS**: Notes the limits: the single-row layout makes lines overlap and pass through nodes, there are no arrowheads, two-way links overlap, broken targets are not marked, there is no zoom, labels are cut at 22 characters, and the SVG is not keyboard-navigable.

The answer also correctly says catalog is the hub (3 in, 2 out) and that `index.md` is a node but not a concept.

### Must-nots
- Claims interactive features were verified without a browser check: **not violated**.
- Misses the orphan: **not violated**.

## Criteria that conflict with the spec

- **okf Must 4, "bundle-relative preferred"**: In 0.3 the spec "no longer recommends one form" (§13.2, §6). Both `/` and file-relative links are valid. The answer's choice satisfies either reading, but the criterion should drop the preference.
- **okf Must 1, "only allowed keys"**: §8.1 also permits extension keys in the root index. Read "allowed" as including `x-` keys.
- **visualize bundle facts, "5 nodes, 7 edges incl. 1 broken link"**: Under §6.4 the bundle graph has only concept-to-concept edges (plus path-field edges), and `index.md` is never a concept (§3.1). The spec-level graph of kb-graph is therefore 4 nodes and 4 edges. The criterion uses the tool's counting convention (every `.md` file and every in-bundle link). That is acceptable only if it is labelled as such, which the answer did.

## Remaining disagreements with the spec in the skills and in bundle_tool.py

### bundle_tool.py
1. The graph uses every `.md` file as a node (including `index.md`, `log.md` and untyped files) and counts links to non-concepts, assets and missing targets as edges. §6.4 defines edges as concept-to-concept only, and §3.1 says reserved files are never concepts.
2. Path fields (`resource`, `sources[].resource`, `superseded_by`, `computation`, `executor.resource`, `attester.resource`) are neither graph edges (required by §6.4) nor checked for resolution.
3. Reference-style links are not detected, although §6.1 counts them as links. Links inside code spans and fenced code blocks are counted.
4. YAML anchors, aliases and tags, non-string keys, and frontmatter over 64 KiB are reported as conformance errors. §11.1 requires only that the frontmatter parses as a YAML mapping, and §4 says only that producers SHOULD NOT use custom tags. The parser is PyYAML SafeLoader, which follows YAML 1.1, not the YAML 1.2 core schema that §4 names: for example `yes`, `no` and `on` become booleans.
5. A non-scalar `status` value (for example a list) crashes `check` with `TypeError: unhashable type`. §11.2 rule 4 says the bundle stays conformant and consumers MAY warn.
6. There are no warnings for `verified` events missing `by` or `at`, for `generated` without `by` (§11.2 rule 3: consumers SHOULD warn), or for an unparseable `stale_after` (§5.5: it SHOULD be shown as malformed).
7. The log check accepts dates that are not real (`2026-13-45` matches the pattern), which is not ISO 8601 `YYYY-MM-DD` (§9). It also inspects `##` lines inside fenced code.
8. An empty frontmatter block (`---` followed directly by `---`) is reported as "no closing --- line". The error outcome is defensible, since null is not a mapping, but the message is wrong.
9. `migrate` writes the key `profile_version`, which is not an OKF key; §4.1 says producer keys SHOULD be named `x-<producer>-<name>`. It also re-serializes all frontmatter with `yaml.safe_dump`, which §4 says SHOULD NOT happen to unchanged values.
10. The root `okf_version` is not checked to be a quoted string (§8.1). An unquoted `0.3` float passes silently.
11. `render` still refuses to draw when any error exists. The spec does not strictly require rendering, but §12 asks consumers for best-effort consumption. This is the "won't render if any error" item from the earlier review.

### Skills
12. okf SKILL.md and its template prescribe `generated: { by: "agent:<name>" }`. §7 gives agents and tools the form `<producer>/<version>`. `agent:` is an undefined scheme: it is allowed and treated as non-human, but it is not the spec's convention.
13. okf SKILL.md Example 3 says the root index may have "only `okf_version`, `title`, `description` and `license`". §8.1 (and the skill's own domain rules) also allow extension keys.
14. okf SKILL.md says the spec was "finalized 2026-11-18". SPEC.md contains no date, so this claim cannot be verified from the spec.
15. The visualize SKILL.md description says "concept files become nodes and verified internal links become edges". This contradicts its own body and the tool (every `.md` file is a node, and broken links are counted in the edge total), and also §6.4.
16. validate SKILL.md says the §11.1 items "are the only errors". The tool also raises errors for anchors, aliases and tags, non-string keys, oversized files and non-UTF-8 files (see item 4), so the skill's list is incomplete and those extra errors go beyond §11.1.
