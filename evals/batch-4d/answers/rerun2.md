**Bottom line:** Don't commit to building either feature yet. First spend about a week checking two things: (1) whether something like recurring tasks or a timeline view already exists and people just can't find it, and (2) who is asking. Are the requesters paying customers, trial users who didn't convert, or churned accounts? If the checks show both features really are missing, build **recurring tasks first**. It is a small, contained feature for a repeated weekly job. Treat "Gantt charts" as a request for a **read-only timeline view** first. Build full Gantt (dependencies, drag-to-reschedule, critical path) only if the timeline doesn't satisfy the people asking.

Also: your bigger lever may not be either feature. 88% of sign-ups (about 1,760 a month) don't pay. Feature requests mostly come from people who already use the product, so they tell you little about why the 88% leave.

I haven't seen your product, analytics, tickets or churn notes. Everything below is built only from the three facts you gave me. Each statement is labelled observed, calculated, assumed or hypothesis.

---

# Product Assessment: Project-management SaaS

**Date:** 2026-12-24 · **Version assessed:** not available (no product access; this assessment is based on your message only)

## Input baseline
- **Observed (from your message):** about 2,000 sign-ups a month; 12% become paying customers; users repeatedly request "recurring tasks" and "Gantt charts".
- **Calculated:** 2,000 × 12% ≈ **240 new paying customers a month**, so about **1,760 sign-ups a month don't convert**.
- **Unknown, and it changes the answer:**
  - The time window for the 12%: within the trial, within 30 days, or ever?
  - How many people make each request, and whether they are paying, trialling or churned.
  - Whether either capability exists in any form today.
  - Your user segments (solo users, small teams, agencies, and so on).
  - Your retention and churn reasons.

## 1. Users and jobs
User types are **assumed**. Replace them with your real segments.

| User type | Job (assumed wording) | Activation event (definition, group, window) | Repeat-value event |
|---|---|---|---|
| Team lead / project manager | "Plan a project and see if we'll hit the deadline" | Creates a project with at least 5 tasks that have dates, and invites at least 1 teammate. Group: new workspaces. Window: 7 days from sign-up. | Updates or reviews the project plan in at least 3 of the next 4 weeks |
| Team member | "Know what I have to do this week and mark it done" | Completes at least 1 assigned task. Group: invited users. Window: 7 days from invite. | Completes tasks in at least 3 of the next 4 weeks |
| Operations / admin user | "Make sure routine work (weekly reports, monthly invoicing, checks) never gets forgotten" | Creates a task for a routine job and completes it on schedule. Group: new workspaces. Window: 14 days. | The routine task is done on schedule for at least 2 consecutive periods |

The repeated requests suggest two specific jobs:
- **Recurring tasks** map to "routine work never gets forgotten". This is a hypothesis.
- **Gantt charts** map to "see if we'll hit the deadline" or "show the plan to my boss or client". This is also a hypothesis. People who ask for Gantt usually want the *view*, not the dependency engine, but you need to confirm that by asking them.

## 2. Capability matrix
For each requested capability I ask three questions in order: does anything like it exist (even partly, or as a workaround)? Can users find it? Does it work for their case? I can't answer any of them without access, so every status is **unverified**. Neither feature is marked **absent** yet.

| Job | Capability | Status | Evidence (screen, ticket, metric) | What to check |
|---|---|---|---|---|
| Routine work never forgotten | Recurring tasks | **Unverified** | Your report of repeated requests. Ticket count and source not provided. | Exists? Look for task templates, "duplicate task", automation rules, or an integration (Zapier, calendar) that creates repeating tasks. Findable? If yes, where does it live and how many clicks away is it? Works? Does it cover the frequencies users need (daily, weekly, monthly, "last business day")? |
| Plan and check the deadline | Gantt / timeline view | **Unverified** | Your report of repeated requests. Ticket count and source not provided. | Exists? Look for any calendar, timeline or board view with dates, or an export to a Gantt tool. Findable? Is it a view toggle users miss? Works? Does it show start and end dates, and do users need dependencies or only the visual? |
| Plan and check the deadline | Task start dates (needed for any timeline) | **Unverified** | None | If tasks have only due dates, a timeline view needs start dates first. This is a dependency. |
| (All jobs) Get from sign-up to paying | Onboarding / first-project setup | **Unverified** | 12% conversion (observed). No data on where the other 88% stop. | Walk the sign-up journey yourself. Pull funnel data from sign-up to first project, first invite, first completed task, and paid. |

If any check finds the capability exists but is hard to find, it is **hidden**. The fix is discoverability, such as a visible button, a name that matches what users ask for, or a link from the place they look, not a new build. Building a duplicate of a hidden feature is the most common waste here.

## 3. Metrics by segment
Almost everything here is missing. That is itself a finding.

| Segment | Activation rate | Time to value (median / p90) | 30-day retention | Support tickets per active user |
|---|---|---|---|---|
| All sign-ups | Not measured (activation event not yet defined) | Not measured | Not provided | Not provided |
| All sign-ups → paid | **12%** (observed; window unknown), about 240 of 2,000 a month (calculated) | Not measured | n/a | n/a |
| Per segment (team size, role, use case) | Not provided | Not provided | Not provided | Not provided |

What to add:
- A defined activation event (see section 1).
- Conversion and retention by segment. An average of 12% can hide one segment converting at 25% and another at 3%.
- **Request counts by requester status:** number of unique accounts asking for each feature, split by paying, trial, and churned or lost deals. Count unique accounts, not total mentions.

## 4. Backlog
Ordered by impact × confidence ÷ effort. Ratings are high, medium or low judgements, not measured values. Missing evidence lowers confidence, not impact.

| # | Item | Fixes job | Type | Impact | Confidence | Effort | Assumptions |
|---|---|---|---|---|---|---|---|
| 1 | **Verify existence and findability** of recurring tasks and timeline. Walk the product, search docs and settings, check integrations. | Both requested jobs | Investigation (may become a discoverability fix) | High | High | Low (1–2 days) | A partial version or workaround may exist. If one does, items 4 and 5 shrink or disappear. |
| 2 | **Size and source the demand.** Tag tickets, sales notes and churn notes. Count unique requesting accounts by status and segment. Ask 5–8 requesters what they would *do* with a Gantt chart. | Both requested jobs | Investigation | High | High | Low (2–3 days) | Requests from churned or lost accounts point to conversion and retention. Requests from paying accounts point to retention and expansion. The answer decides which metric to target. |
| 3 | **Instrument the conversion funnel** (sign-up → first project → first invite → first completed task → paid) and find the biggest drop among the 88%. | Get from sign-up to paying | Investigation (likely leads to copy, default, sample-data or guided-setup fixes) | High (it covers 1,760 people a month, versus an unknown number of feature requesters) | Medium (where they drop is unknown) | Low to medium | The funnel isn't already tracked. Small onboarding fixes may move conversion more than either feature. This is a hypothesis to test, not a revenue promise. |
| 4 | **Recurring tasks, minimal version** (only if item 1 shows it is absent or broken). Repeat a task daily, weekly or monthly. The next instance is created when the current one is completed or due. Users can edit or stop the series. | Routine work never forgotten | New feature (small) | Medium to high | Medium (depends on item 2) | Medium (about 2–4 weeks, assumed) | The job is common across segments. Simple frequencies cover most needs. Complex rules ("2nd Tuesday", "skip holidays") can come later. |
| 5 | **Timeline view, read-only** (only if item 1 shows it is absent). Tasks shown as bars from start to due date, grouped by project, with no dependencies and no drag-to-reschedule. | Plan and check the deadline | New feature (medium) | Medium | Low to medium (item 2 interviews will tell whether the view is enough) | Medium (about 3–6 weeks, assumed; more if start dates must be added first) | Most requesters want visibility and a shareable picture of the plan, not dependency scheduling. If interviews say otherwise, see item 6. |
| 6 | **Full Gantt** (dependencies, drag-to-reschedule, critical path, baselines). **Later.** Only if item 5 is shipped and measured and it shows a real gap. | Plan and check the deadline | New feature (large) | Unknown until item 5 is measured | Low | High (about 2–4 months, assumed) | It pulls the product toward heavy project-planning users. That may or may not be your segment, and it adds ongoing complexity. |

**Recommended order:** 1 → 2 → 3 in parallel (about one week in total), then 4, then 5, with 6 held until 5 is measured. Every item is included. Items 4–6 depend on what 1 and 2 find.

**Alternatives considered:**
- **Build Gantt now because it's requested.** This is the largest build with the lowest confidence. It risks duplicating something that already exists, or serving a small or churned segment.
- **Build both at once.** This doubles the work before you know which one moves a metric, and it makes it harder to tell which one caused any change.
- **Ignore requests and fix onboarding only.** This risks losing paying customers who need these features. Items 1–2 tell you whether that risk is real.

**Outcomes for the recommended path:**
- *Favorable:* item 1 finds a hidden workaround, a discoverability fix ships in days, and conversion work (item 3) finds a big drop to fix.
- *Baseline:* recurring tasks ships, and churn tagged "missing recurring" falls.
- *Adverse:* both features are truly absent, demand comes from your core paying segment, and you lose some accounts during the investigation week.

Everything stays reversible because items 4 and 5 can ship behind a feature flag to a cohort.

## 5. Acceptance and measurement
One row per backlog item (6 items, 6 rows).

| Item | Acceptance criteria | Metric | Guardrail |
|---|---|---|---|
| 1. Verify existence and findability | Each capability is classified absent, hidden or broken, with a screen path or screenshot as evidence. Every partial workaround is documented. | Classification complete for both capabilities | No build work starts on a capability still marked unverified |
| 2. Size and source demand | At least 90 days of tickets, sales notes and churn notes are tagged. Unique requesting accounts are counted by status and segment. At least 5 requester interviews are summarized, saying "view only" or "needs dependencies". | Unique requesting accounts per feature, by status | Decision is based on unique accounts, not mention count, so one loud customer doesn't count as demand |
| 3. Conversion funnel | Funnel events are tracked with definitions and a 14-day window (adjust to your trial length). The biggest drop step is identified per segment. One small fix is proposed as an A/B test. | Sign-up → paid rate (baseline 12%), activation rate per segment | Trial-to-paid quality: 60-day paid retention of new converters must not fall |
| 4. Recurring tasks (minimal) | User can set daily, weekly or monthly repeat. The next instance appears when the current one is completed or due. Users can edit or stop the series. No duplicates are created. Release goes to a feature-flagged cohort first. | Share of active workspaces using recurrence within 30 days. Tickets and churn reasons tagged "recurring". | Task-creation errors or duplicate tasks do not rise. Page load on task lists does not get slower. |
| 5. Timeline view (read-only) | Tasks with dates show as bars on a timeline per project. Tasks without dates are listed separately. The view is reachable from the project's view switcher, can be shared or exported as an image or PDF, and is released to a cohort first. | Weekly users of timeline view per active project. Gantt-tagged requests from users who have the view. | Existing list and board view usage does not drop. Project page performance does not get slower. |
| 6. Full Gantt (later) | Only started if item 5 shows that at least a defined share of timeline users ask for dependencies or rescheduling (set the threshold before item 5 ships). Scope is written then. | Retention or expansion of accounts using dependencies versus those not using them | Onboarding completion for new users does not drop as complexity grows. Support tickets per active user do not rise. |

## Finding register
| ID | Requirement or objective | Evidence and location | Impact | Proposed action | Verification method | Status |
|---|---|---|---|---|---|---|
| F1 | Decide what to build next | Your message: repeated requests, no counts or requester status | Risk of building for the wrong segment | Backlog items 1–2 | Tagged request counts plus classification | open |
| F2 | Requested capabilities may already exist | Not checkable without product access | Risk of duplicate build | Backlog item 1 | Product walk-through with screen paths | open |
| F3 | 88% of sign-ups don't pay; where they stop is unknown | 12% conversion (observed); funnel not provided | Largest population affected | Backlog item 3 | Funnel by segment | open |

## Next actions (this week)
1. Walk your own product looking for anything that repeats tasks or shows tasks on a timeline. Write down the screen path of anything you find.
2. Export the last 90 days of tickets and feedback mentioning "recurring", "repeat", "Gantt" or "timeline". Count unique accounts, split by paying, trial and churned.
3. Send me those numbers, plus your 30-day retention and the window for the 12%. I'll turn the unverified rows into real classifications and re-rank the backlog.
