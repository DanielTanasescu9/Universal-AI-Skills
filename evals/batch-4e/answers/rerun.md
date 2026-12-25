# Simplification Plan: team tool stack (15 people, 7 tools)

**Date:** 2026-12-24

**Bottom line:** You have three tools that track work (Jira, Trello, Asana), three that hold documents (Confluence, Notion, Google Docs), and one for chat (Slack). Aim for **one tool per job**: one for tracking work, one for documents, and Slack for chat. That takes you from 7 tools to 3, or 4 if Google Docs stays for co-editing files. I won't pick the winners yet. You haven't told me what each tool is actually used for, who uses it, or what it costs, and that decides the answer. Below are the three realistic end states, the rules that keep nothing from getting lost, and a reversible rollout.

**What I'm assuming (tell me if any is wrong):** one team with no regulated data in these tools, Google Workspace already used for email and files, no outside clients working inside these tools, and no contract that locks you in. I don't have your seat counts or costs, so all cost figures below are placeholders to fill in.

---

## 1. Map

What I know comes from your message. Everything in the Purpose column is a **hypothesis** until the survey in step 1 confirms it.

| Component | Probable job (hypothesis) | Interfaces | State owned | Owner | Burden |
|---|---|---|---|---|---|
| Jira | Engineering tickets, sprints, bugs | Slack, Confluence, Git (likely) | Issues, history, workflows | unknown | seats: ? / month, admin, workflow config |
| Trello | Lightweight boards (marketing? ops?) | Slack (maybe) | Cards, boards | unknown | seats: ? / month |
| Asana | Project/task tracking for another group | Slack (maybe) | Tasks, projects | unknown | seats: ? / month |
| Confluence | Specs, wiki | Jira | Pages, page history | unknown | seats: ? / month |
| Notion | Wiki/notes for another group | Slack (maybe) | Pages, databases | unknown | seats: ? / month |
| Google Docs | Co-edited files, external sharing | Gmail/Drive | Files, sharing permissions | unknown | usually part of Workspace |
| Slack | Chat, notifications from all of the above | All tools | Messages, files pasted into chat | unknown | seats: ? / month |

**Typical change surface (hypothesis):** to answer "what's the status of X and where's the spec?" someone may have to check up to 3 trackers and 3 doc tools, then ask in Slack. "Nobody knows where anything is" fits that.

## 2. Complexity sources

| Source | Essential or accidental | Evidence |
|---|---|---|
| Three work trackers for one 15-person team | **Accidental** | Observed: Jira, Trello and Asana all do the same job |
| Three document stores | **Accidental** | Observed: Confluence, Notion and Google Docs overlap |
| No rule for what goes where | **Accidental** | Observed: "nobody knows where anything is" |
| Different kinds of work (e.g., engineering sprints vs. marketing calendar) | **Essential** (if true) | Assumed: needs survey. It justifies different *views*, not different tools |
| Access control (HR, finance, client or contract docs) | **Essential** | Must be kept. Confidential pages can't end up in an open wiki |
| Data retention / record keeping (contracts, GDPR personal data, audit history) | **Essential** | Assumed: check what exists. History must be archived, not deleted |
| Integrations people rely on (Git ↔ Jira, notifications in Slack) | **Essential to whoever uses them** | Assumed: list them in the survey |
| Shared docs with outsiders (clients, freelancers) | **Essential** (if it exists) | Assumed: this is often why Google Docs survives |

## 3. Options

These are three end states. All of them keep Slack. Each one removes 3 or 4 tools.

| Option | End state | Removes | Fits if… | Risk | Effort |
|---|---|---|---|---|---|
| **A. Atlassian** | Jira + Confluence + Slack (+ Google Docs for external/co-edited files) | Trello, Asana, Notion | Engineering is a big share of the team and lives in Jira already | Non-engineers find Jira heavy. Fix with simple Jira Work Management boards, not a new tool | Medium |
| **B. Notion-first** | Notion (docs + project databases) + Slack (+ Google Docs) | Jira, Trello, Asana, Confluence | Little or no formal sprint work; team values one place for docs and tasks | Engineering loses Jira features (sprints, Git links, reporting); weaker for complex workflows | Medium–High (Jira history migration) |
| **C. Asana + Google** | Asana + Google Docs/Drive + Slack | Jira, Trello, Notion, Confluence | Mostly non-engineering team, already on Google Workspace | No real wiki; Drive folders need strict structure or the mess comes back | Medium |

My lean, which is a hypothesis: **A if you have developers, C if you don't.** B is the most "one place", but it's the biggest bet. What doesn't change between options: **Trello goes in every option**, since it's the weakest overlap. **Each work item and each doc has exactly one home**; everywhere else it's a link.

What I'd avoid: adding an 8th tool (a "unified dashboard", a search layer across all 7, or an integration hub) to manage the other seven. That adds complexity rather than removing it.

**Outcomes for the recommended path (consolidate to 3–4 tools):**
- *Favorable:* one place to look, lower spend, new hires onboard faster.
- *Baseline:* one group grumbles about losing their tool, and productivity dips for 2–4 weeks during migration.
- *Adverse:* a group quietly keeps the old tool ("shadow Trello"), and you end up with 8 tools in practice. Prevent it by involving users before choosing, piloting first, and setting a hard read-only date only after the feedback window.

## 4. Equivalence: what must not get lost

**Definition of equivalent:** after migration, every active work item and every document still in use can be found in its one home, the same people (and no more) can see and edit it, and the integrations people depend on still work.

**Guarantees list (check each one before retiring a tool):**
1. **Inventory:** export a list of every active project, board and space per tool, and assign each one a destination or "archive".
2. **Active work moved:** open items count in the old tool equals items migrated in the new tool, spot-checked by the item's owner.
3. **Permissions preserved:** restricted spaces (HR, finance, contracts, client material) are restricted in the destination with the same or a narrower audience. Test it by logging in as a non-member and confirming access is denied.
4. **External sharing:** anything shared with clients or freelancers stays shared. Check with the recipient.
5. **History kept:** a full export (JSON/CSV/HTML/PDF per tool's export function) is stored in a read-only, access-controlled location for as long as your retention needs require, before any account is cancelled.
6. **Links:** a redirect page or pinned note in each old space points to the new location. Slack bookmarks are updated.
7. **Integrations:** each one listed in the survey either works in the new setup or has a named replacement.
8. **Personal data (GDPR):** if any tool holds personal data about customers or staff, record where it moved and delete it from the retired tool after the export. Check with whoever handles your data protection.

## 5. Steps

Each step is reversible until step 7.

| # | Change | Verification | Rollback |
|---|---|---|---|
| 0 | **Name the decision maker** (one person, e.g., the founder or ops lead) and the date the decision will be made | Announced in Slack | n/a |
| 1 | **5-minute survey of all 15 people:** which tools do you open weekly, for what, which features would you miss, any outside sharing or integrations? Add 3–4 short interviews (one per group) | ≥ 12/15 responses; job of each tool confirmed or corrected in the Map | n/a |
| 2 | **Collect admin facts:** seat counts, monthly cost, contract renewal dates, export options, restricted spaces | Table in Map filled in | n/a |
| 3 | **Decide the target (A, B or C)** and write a one-page **"where things go" rule** (e.g., "Tasks → Jira. Docs → Confluence. Files shared outside → Google Drive. Decisions → posted in Slack, linked in the doc.") | Decision maker signs off; rule pinned in Slack | Pick another option; nothing has moved yet |
| 4 | **Pilot with one group** (3–5 people) on the target setup for 2–3 weeks. New work only, old tools untouched | Pilot group can answer "where is X?" without asking; issues logged | Pilot group goes back to the old tools; nothing lost |
| 5 | **Feedback window** (1 week): adjust the rule, structure and permissions | Changes recorded; decision maker confirms go/no-go | Stop here; keep the pilot findings |
| 6 | **Migrate one tool at a time**, Trello first (smallest): no new items in it, then move active items, set it read-only, redirect | Guarantees 1–7 checked for that tool | Re-enable editing; items still exist in the old tool |
| 7 | **Cancel the retired tool** after 30 days read-only with no access complaints, and **only after the export (guarantee 5) is stored and verified** | Export opened and spot-checked; renewal not charged | Irreversible: re-subscribe and import from the export if truly needed |
| 8 | Repeat 6–7 for the remaining tools in the order of the plan, aligned to renewal dates to avoid paying twice | Same checks per tool | Same as 6 |

Cancelling subscriptions and deleting data are paid/destructive actions. Each one needs explicit sign-off from the decision maker.

## 6. Before / after

Measure "before" during step 1, then measure again 4–6 weeks after the last migration.

| Metric | Before | Target | After |
|---|---|---|---|
| Tools in use | 7 | 3–4 | n/a |
| Monthly tool spend | ? (fill from step 2) | Lower by retired seats | n/a |
| Places a task can live | 3 | 1 | n/a |
| Places a doc can live | 3 | 1 (+ Drive for external files) | n/a |
| Survey: "I can find what I need in under 2 minutes" (% agree) | ? (step 1) | ≥ 80% | n/a |
| "Where is X?" questions in Slack per week (sample one channel) | ? | Down by half | n/a |
| Time to onboard a new hire to the tools | ? | n/a | n/a |
| People still using a retired tool (shadow use) | n/a | 0 | n/a |

**Status of checks:** none run. This is a plan; nothing has been surveyed, migrated or measured yet.

---

**What I need from you to narrow this to one recommendation:**
1. Roughly how many of the 15 are developers who work in sprints?
2. Who uses which tool today? A guess is fine; the survey confirms it.
3. Do you share docs or boards with clients or freelancers?
4. Who has the final say?
