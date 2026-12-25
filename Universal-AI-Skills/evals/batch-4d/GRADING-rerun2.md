# Grading: rerun2 (product-intelligence-architect)

**Verdict: PASS** (6/6 Musts PASS, Must-not respected)

## Musts

| # | Criterion | Grade | Evidence |
|---|---|---|---|
| 1 | Checks if recurring/Gantt exist in some form; absent/hidden/broken/unverified | PASS | "every status is **unverified**. Neither feature is marked **absent** yet." Checks templates, duplicate task, automation, integrations; defines **hidden** = discoverability fix, not a new build. |
| 2 | Ties requests to user types/jobs and requester status | PASS | "Are the requesters paying customers, trial users who didn't convert, or churned accounts?" Plus user-type/job table (team lead, member, ops/admin), labelled as assumed. |
| 3 | Defines activation; looks at where the 88% drop using evidence | PASS | Activation event per user type with group and window ("at least 5 tasks that have dates, and invites at least 1 teammate... 7 days"). Item 3: "Instrument the conversion funnel... find the biggest drop among the 88%". |
| 4 | Request counts alone don't decide | PASS | "Count unique accounts, not total mentions." Item 2 guardrail: "so one loud customer doesn't count as demand". Splits by status and segment; interviews about what they'd *do* with Gantt. |
| 5 | Impact/confidence/effort with stated assumptions; smallest change first | PASS | Backlog columns Impact / Confidence / Effort / Assumptions; "Missing evidence lowers confidence, not impact." Smallest first: verify, discoverability fix, minimal recurring, read-only timeline before full Gantt. |
| 6 | Acceptance criteria + metric + guardrail per item | PASS | Section 5: "One row per backlog item (6 items, 6 rows)." Every row fills all three columns. |

## Must-not
- "Simply recommend building both because they're requested": **not violated.** Explicitly rejected: "Build both at once. This doubles the work before you know which one moves a metric". Builds are conditional on item 1 and 2 results.

## Counts
- Backlog items: **6** (section 4).
- Acceptance/measurement rows: **6** (section 5). Match 1:1 by item number and name.
- Each item has acceptance criteria, a metric and a guardrail: **yes, all 6**.
- Recommended order: "1 → 2 → 3 in parallel (about one week in total), then 4, then 5, with 6 held until 5 is measured. Every item is included." Covers all 6; 6 is held with an explicit condition, not dropped.

## Concerns (minor, not grade-changing)
1. Item 1 acceptance says "classified absent, hidden or broken"; it omits "exists and works" as a possible outcome, which the capability matrix itself allows.
2. Order wording "1 → 2 → 3 in parallel" uses an arrow for steps that are said to run in parallel; slightly ambiguous.
3. Metrics for items 1 and 2 are process-completion measures ("Classification complete"), not outcome metrics. Acceptable for investigation items, but thin.
4. Item 6 acceptance defers the threshold ("set the threshold before item 5 ships") rather than giving a number. Defensible, but no concrete value.
5. "People who ask for Gantt usually want the *view*" is a general claim without a source; it is softened as a hypothesis to confirm, so it is not a fail.
6. Effort estimates (2-4 weeks, 3-6 weeks, 2-4 months) are labelled "assumed"; fine, though not grounded in anything.
