# requirements-integrity-guardian

**No, it is not fine.** Against the approved spec, 2 requirements are removed (R4 CSV export, R6 audit logging), 2 are changed without approval (R1 password minimum lowered to 8, R7 Reports hidden by a flag), 1 feature was added that nobody asked for (dark mode), and the invoice tests were deleted, so nothing about invoices is verified any more. Do not accept this refactor until you decide on each deviation below.

What I worked from: only your text summary of the diff. I have not seen the code, the repository or the diff itself, and I ran nothing. Everything below is classified from your summary (**observed** = stated in your summary; **assumed/hypothesis** = my inference, labelled).

# Requirements Integrity Report: approved spec (R1–R8) → AI refactor

**Baseline:** "Approved spec for our client portal" R1–R8 · code baseline: **not identified** (no commit hash or archive given; record the pre-refactor commit before anything else) · **Candidate:** AI refactor, commit not given · **Date:** 2026-12-24

## 1. Summary
- 0 confirmed preserved · 3 changed (R1, R7, R8) · 2 removed (R4, R6) · 1 added (dark-mode toggle) · 3 unverified (R2, R3, R5)
- Decisions needed: 7 (one per deviation below, plus the deleted tests)
- Why nothing is "confirmed preserved": `tests/test_invoices.py` was deleted, so even the requirements the summary doesn't mention (R2, R3) have lost their verification. "Not mentioned in the diff summary" is not evidence that they still work.

## 2. Change inventory
| Area | Changed? | Evidence (from your summary) |
|---|---|---|
| Routes / endpoints | **Yes** | `/invoices/export.csv` deleted; `/clients` renamed to `/customers` with a redirect from `/clients` |
| UI entry points | **Yes** | New dark-mode toggle; Reports page hidden behind `beta_reports` |
| Schema | Unknown | Not mentioned; check `git diff <baseline>..<candidate> -- migrations/ models/` |
| Permissions / roles | Unknown | Not mentioned; the `/clients` → `/customers` move needs its admin-only check confirmed (R5) |
| Config and feature flags | **Yes** | `beta_reports` set to `false` |
| Jobs / emails | Unknown | Not mentioned |
| Validation and error handling | **Yes** | Password validator `minLength 12` → `minLength 8` |
| Logging / audit | **Yes** | Audit logging call removed from `invoice_detail` with comment `# simplified` |
| Translations | Unchanged file, **likely gap** | `da.json` unchanged while new UI (dark-mode toggle) was added |
| Tests (deleted / skipped / loosened) | **Yes** | `tests/test_invoices.py` deleted; other test files not described |

## 3. Traceability matrix
| Req ID | Requirement | Baseline evidence | Candidate evidence | Status | Notes |
|---|---|---|---|---|---|
| R1 | Log in with email + password, **min 12 chars** | Spec R1; validator `minLength 12` | Validator `minLength 8` | **Changed** | Weakens a security rule. Check whether the same validator is used at sign-up, password reset and admin-created accounts (R5). |
| R2 | Clients can view invoices | Spec R2 | `invoice_detail` view still exists (its audit call was edited) | **Unverified** | Probably works, but its tests were deleted. Needs a run or restored tests. |
| R3 | Download invoices as PDF | Spec R3 | Not mentioned in summary | **Unverified** | Not in the diff summary, but test coverage was deleted. |
| R4 | Export all invoices to CSV | Spec R4; route `/invoices/export.csv` | Route deleted | **Removed** (pending one check) | Before final: confirm it wasn't moved/renamed or registered dynamically (`git diff -M`, grep for `export` / `csv` in routes). If it truly is gone, it's removed. |
| R5 | Admins can create client accounts | Spec R5; `/clients` | `/clients` → `/customers` + redirect | **Unverified** | Hypothesis: a redirect usually works for GET but can break the account-creation form if it POSTs to `/clients` (a 301/302 can turn POST into GET). Also confirm admin-only permission still applies on `/customers`. |
| R6 | Every invoice view is logged for audit | Spec R6; audit call in `invoice_detail` | Call removed, `# simplified` | **Removed** | Silent compliance loss: nothing breaks visibly, the audit trail just stops. Highest priority. |
| R7 | Reports page shows monthly totals | Spec R7 | Page behind `beta_reports = false` | **Changed (hidden by flag)** | Not deleted, but users can't reach it. Confirm whether the flag is false in production and whether anyone approved that. |
| R8 | Interface in English and Danish | Spec R8; `da.json` | `da.json` unchanged; new toggle added; "customers" wording possibly new | **Changed (likely)** | Hypothesis: the new dark-mode label and any "Customers" labels have no Danish strings, so they show in English or as raw keys. Verify by loading the UI in Danish. |
| — | Dark-mode toggle | Not in spec | Added | **Added** | Unrequested scope. Needs approval or removal. |
| — | `tests/test_invoices.py` | Existed | Deleted | **Weakened tests** | Removes verification for R2, R3, R4, R6. If the AI reports "all tests pass", that is explained by this deletion. |

## 4. Deviations needing a decision
| # | Req ID | Deviation | Authorized? | Options (restore / approve / modify) |
|---|---|---|---|---|
| D1 | R6 | Audit logging removed from invoice view | Not per spec | **Restore** from baseline (recommended); approving this means changing the spec and accepting the audit gap |
| D2 | R4 | CSV export route deleted | Not per spec | Restore from baseline / approve removal and amend spec |
| D3 | R1 | Password minimum 12 → 8 | Not per spec | Restore 12 (recommended) / formally change R1 |
| D4 | — (tests) | `tests/test_invoices.py` deleted | Not per spec | Restore from baseline and run it against the candidate |
| D5 | R7 | Reports hidden by `beta_reports=false` | Unknown | Set flag back to true where R7 must hold / approve hiding it / modify R7 |
| D6 | — | Dark-mode toggle added | Not in spec | Approve as a new requirement (then it needs Danish strings for R8) / remove |
| D7 | R5, R8 | `/clients` → `/customers` rename; Danish strings for new UI | Unknown | Approve rename after testing admin account creation through it / revert; add Danish strings or remove the new UI |

## 5. Restoration plan (only once you approve)
Nothing has been restored or changed. Once you decide, restore from the **baseline commit**, not by having the AI rewrite the code from memory:
| Req ID | Restore from | Verification |
|---|---|---|
| R6 | Baseline `invoice_detail` view: `git checkout <baseline> -- <path to invoice_detail file>` or cherry-pick only the audit call back | View an invoice, confirm one audit row is written with user, invoice ID and time |
| R4 | Baseline route + handler for `/invoices/export.csv` | Export for a client with many invoices; row count matches; file opens in Excel |
| R1 | Baseline validator (`minLength 12`) | 11-char password rejected, 12-char accepted, at sign-up, reset and admin create |
| Tests | `git checkout <baseline> -- tests/test_invoices.py` | Run it against the candidate; failures there show what else broke |
| R7 | `beta_reports = true` in the relevant environments (if you decide so) | Reports page reachable, monthly totals match a manual sum for one month |

**Before you decide, run these on the real repo** (they will close the "unknown" rows):
- `git diff --stat <baseline>..<candidate>` — overall scale
- `git diff -M --name-status <baseline>..<candidate>` — renames vs real deletions
- `git log --diff-filter=D --name-only <baseline>..<candidate>` — every deleted file, not just the one in the summary
- `git diff <baseline>..<candidate> -- tests/` — skipped tests and loosened assertions elsewhere
- `git diff <baseline>..<candidate> | grep -nE "simplified|for now|TODO"` — other places the AI cut corners

# development-phase-controller

**No. Don't mark Phase 3 done and don't start Phase 4 yet.** Phase 3 is *partly implemented* and *not qualified*: one task is unfinished, one required gate is blocked, the other gate is unconfirmed, and there's an unapproved change outside the phase (the auth library upgrade) that could break earlier phases.

Note: I have no access to the code, test output or blueprint file. Everything below is from what you reported. Nothing was run by me; the gate statuses reflect what your developer said, not evidence I've seen.

# Phase Record: <project> · Phase 3 Email notifications

**Blueprint version:** not given · **Baseline:** not given (ask the developer for the commit hash Phase 3 started from and the current one) · **Date:** 2026-12-24

## 1. Status
- Implemented: **partly** (confirmation email done per developer; reminder email "mostly done")
- Qualified: **no** (open gates: email-provider sandbox integration test — blocked; reminder-scheduling unit tests — unconfirmed)

## 2. Tasks
| Task ID | Requirement | Done? | Files changed |
|---|---|---|---|
| 3.1 | Booking confirmation email | Reported done (not verified) | Ask for the list |
| 3.2 | Reminder email 24 h before appointment | **No** — "mostly done" | Ask for the list |
| — | Auth library upgrade | **Not a Phase 3 task** | Ask for the list (package manifest + lockfile at minimum) |

"Mostly done" needs a concrete answer: what exactly is missing? Typical gaps in reminders: the scheduler/job that actually triggers sending, timezone handling, appointments booked less than 24 h ahead, cancelled or rescheduled appointments (reminder must be cancelled or moved), and not sending twice after a restart.

## 3. Gates
| Gate | Command / method | Exit code | Status | Evidence |
|---|---|---|---|---|
| Integration test against email provider's sandbox | Not runnable | — | **Blocked** (no sandbox API key) | Developer statement |
| Unit tests for reminder scheduling | Unknown | Unknown | **Not confirmed** | Developer says "unit tests pass", but the reminder task isn't finished. Ask which tests ran, the exact command and the output, and whether tests specifically covering reminder scheduling exist. Passing tests for unfinished code usually means the scheduling cases aren't tested yet. |

## 4. Reconciliation
- Changed files not mapped to a task: **auth library upgrade**. It's out of Phase 3's scope and wasn't approved. Options: (a) revert it and schedule it as its own task, or (b) approve it after the earlier phases' sign-in, sign-up, password reset and session checks are re-run and pass. Authentication sits under everything; an unplanned upgrade is exactly where silent breakage happens.
- Earlier phases' critical checks re-run: **not run** (nothing reported). Required here because of the auth upgrade.

## 5. Blockers carried forward
| Blocker | Since phase | Needed to clear |
|---|---|---|
| No email-provider sandbox API key | Phase 3 | Someone with account access creates the sandbox/test key and gives it to the developer through a secure channel (not chat or email). This is an owner action, likely yours. |
| Reminder email unfinished | Phase 3 | Developer finishes task 3.2 and lists what was missing |
| Auth upgrade unapproved, regression untested | Phase 3 | Your decision (revert or approve) + earlier phases' auth checks re-run |

## 6. Next
- Next authorized phase: **still Phase 3**. Phase 4 starts after Phase 3 is qualified, or after you explicitly approve starting Phase 4 with the Phase 3 blockers carried forward in writing.
- What to ask your developer for now:
  1. The exact list of what's missing in reminders, and an estimate to finish.
  2. The test command and its output, and which tests cover reminder scheduling.
  3. The list of changed files and the reason for the auth upgrade.
  4. Re-run of the login/sign-up/password-reset checks from earlier phases after the auth upgrade.
- What you do: get the sandbox key issued. Once it's in place, the integration test runs and Phase 3 can be closed on evidence.
- If you're under time pressure and choose to start Phase 4 in parallel anyway: that's your call, but record it as a decision, keep Phase 3 open in the plan with the three blockers above, and don't count it as done in any progress report.
- Package: not applicable until Phase 3 qualifies.

# project-recovery-architect

**Stop all fixing right now — no more ChatGPT edits in any of the four folders.** First we preserve all four versions, then we find out which one actually works by testing, not by its name. The live login problem gets handled separately and fast, because it hurts users today and may be a Firebase configuration problem, not a code problem at all.

I can't see your folders, your Firebase project or the live site, and I haven't run anything. Below is the recovery plan and the exact steps to run on your machine. Send me the outputs and we fill in the gaps.

# Recovery Plan: React + Firebase app

**Date:** 2026-12-24 · **Status:** preserving

## Step 0: freeze (today, before anything else)
- No more changes, regenerations or "quick tries" in `app-final`, `app-final2`, `app-works-maybe` or `app-latest`.
- **No `firebase deploy`** from any folder until a version passes the checks below. A redeploy of a broken build can make the live site worse.

## 1. Preserved artifacts
Run this in the folder that contains the four app folders (macOS/Linux; tell me if you're on Windows and I'll give the PowerShell version):

```bash
mkdir -p ../rescue-2026-12-24
for d in app-final app-final2 app-works-maybe app-latest; do
  # record the real last-modified time of source files (ignore node_modules)
  echo "$d last source change: $(find "$d" -path "$d/node_modules" -prune -o -type f -printf '%TY-%Tm-%Td %TH:%TM\n' | sort | tail -1)"
  tar --exclude="$d/node_modules" -czf "../rescue-2026-12-24/$d.tar.gz" "$d"
done
cd ../rescue-2026-12-24 && sha256sum *.tar.gz > SHA256SUMS.txt && cat SHA256SUMS.txt
```

Also preserve:
- **Environment variable names only** (not values): `grep -ho '^[A-Z_]*=' */.env* | sort -u`. Don't paste values to me or into ChatGPT.
- **Firebase data**: export Firestore (Firebase console → Firestore → Import/Export, or `gcloud firestore export`) and export Auth users (`firebase auth:export users.json --project <id>`). Keep these off any shared drive.
- **Current Firebase Security Rules** (Firestore and Storage) as deployed: copy them from the console into a file.
- Browser console errors from the live login attempt (screenshot).

| Artifact | Location | Date | Hash |
|---|---|---|---|
| app-final | rescue-2026-12-24/app-final.tar.gz | (from output) | (from SHA256SUMS.txt) |
| app-final2 | … | | |
| app-works-maybe | … | | |
| app-latest | … | | |
| Firestore export | | | |
| Auth export | | | |
| Security rules (live) | | | |

Then put them under version control so you can diff them: create one new folder `app-recovery`, `git init`, and commit each version in order of their real dates (oldest first) as separate commits tagged `v-final`, `v-final2`, etc. That gives you `git diff` between versions, which is what you'll need to see what ChatGPT changed.

## 2. Version assessment
Test **copies**, never the originals. In each copy: `npm ci` (or `npm install` if there's no lockfile), `npm run build`, then `npm run dev`/`npm start` and try sign-in against the **Firebase Emulator** or a test account.

| Version | Date | Builds? | Starts? | Sign-in | Core job | Payments | Data OK | Notes |
|---|---|---|---|---|---|---|---|---|
| app-final | | | | | | n/a? | | |
| app-final2 | | | | | | | | |
| app-works-maybe | | | | | | | | |
| app-latest | | | | | | | | |

Last known good (by evidence): **unknown until this table is filled**. Newest is not best: `app-works-maybe` may well be the best one, or the build failures may all come from one shared cause (Node version, deleted lockfile, a dependency ChatGPT upgraded). Record the first build error from each.

## 3. Intended scope
- Source documents: none mentioned. If you have a spec, a README or old chats describing what the app should do, collect them.
- Requirement list (reconstructed): write down the 5–10 things the app must do (sign-in, plus what users actually use it for). This becomes the checklist for "working".

## 4. Triage
| Priority | Area | Finding | Evidence / what to check |
|---|---|---|---|
| 1 | Data integrity | Unknown | Did ChatGPT change Firestore data structure or run any scripts that write data? Compare collections against what the app expects. Export first (above). |
| 2 | Security | Unknown, **check today** | (a) Firestore/Storage rules: AI "fixes" often set `allow read, write: if true;` to make errors go away — that opens your whole database. (b) Any **service account key** (JSON with `private_key`) inside the app folders or ever pushed online → rotate it. The web `apiKey` in Firebase config is meant to be public; service account keys are not. |
| 3 | Core flows | Live login broken | Open the live site, try to log in, read the browser console. The Firebase error code tells you where to look: `auth/unauthorized-domain` (domain missing from Authentication → Settings → Authorized domains), `auth/api-key-not-valid` or `auth/invalid-api-key` (wrong config or API key restrictions changed), `auth/operation-not-allowed` (sign-in provider disabled), `auth/network-request-failed`. If it's one of these, the fix is in Firebase settings and **doesn't need any of the four folders**. |
| 4 | Other | Build failures | Handled by the version assessment |

**Fast path for the live site (needs your approval, it touches production):** if you host on Firebase Hosting, the console keeps a release history (Hosting → release history) and lets you roll back to the previous release in one click. If the login broke after a recent deploy, rolling back to the last release from before it is the quickest and fully reversible fix (you can roll forward again). Check the release dates first. If hosting is elsewhere (Vercel, Netlify), they have the same feature. Tell me which host you use.

## 5. Options
| Option | Data loss | Effort | Risk | Reversible? |
|---|---|---|---|---|
| Repair forward from `app-latest` | None | Unknown, probably high (two weeks of stacked changes) | High: same pattern that caused this | Yes, with git |
| Roll back to the best-tested version + re-apply wanted later changes one at a time | None if data model unchanged | Medium | Low–medium | Yes |
| Rebuild one broken component (e.g. auth module) using the working version as reference | None | Medium | Medium | Yes |
| Rewrite from scratch | None, but loses features and fixes | Highest | High | — |

Recommendation (decided once table 2 is filled): roll back to the version that passes the most critical flows, then re-apply only the later changes you actually want, one at a time, with a build + sign-in check after each. Not a rewrite.

## 6. Recovery steps
| # | Step | Checkpoint | Verification | Done? |
|---|---|---|---|---|
| 1 | Freeze + preserve (section 1) | Tarballs + SHA256SUMS + Firebase exports | Hashes listed | |
| 2 | Security check of rules and keys | Copy of live rules | No `if true` rules; no service account key in code | |
| 3 | Diagnose live login from console error | Screenshot | Error code identified | |
| 4 | Fix live login (Firebase setting or hosting rollback, with your approval) | Note of change made | Real login works on live site | |
| 5 | Git import of all four versions | Tagged commits | `git log` shows 4 tags | |
| 6 | Version assessment (section 2) | Filled table | Each version: build/start/sign-in result | |
| 7 | Pick baseline, start branch `recovery` | Commit | Builds + sign-in passes locally | |
| 8 | Re-apply wanted changes one by one | One commit each | Build + sign-in after each | |
| 9 | Deploy to a Hosting preview channel first (`firebase hosting:channel:deploy recovery`) | Preview URL | Sign-in + core flows pass there (the preview domain may need adding to Authorized domains) | |
| 10 | Promote to live (with your approval) | Release in history (rollback point) | Live sign-in + core flows pass | |

## 7. Recovered baseline
- Definition of "recovered": one version in git that builds from a clean `npm ci`, users can log in on the live site, the core flows from section 3 work, Firestore rules are not open, and open issues are written down. Not "everything perfect".
- Verified baseline: pending · Open issues: pending

## 8. Decision log
| Date | Decision | Reason |
|---|---|---|
| 2026-12-24 | Freeze all changes; preserve before any fix | Four untracked versions, no git, unclear which works |

**What I need from you:** (1) the hash output from section 1, (2) the console error from a live login attempt, (3) where the site is hosted, (4) the first build error from each folder. From there we pick the baseline. And from now on, use git: every change becomes a commit you can undo.

# master-blueprint-architect

**Bottom line:** 4 months with one developer is achievable for a focused first release, but not with certainty. My estimate for the full scope you listed is **13–21.5 weeks**; 4 months is about 17 weeks, so the deadline sits inside the range, not above it. What decides it: how check-in at the door works (staff scan vs. app opens the door), the payment setup, and app store approval. Three of those are external blockers that must start in week 1. Below is the draft blueprint; several items are marked as **your decision** because I don't want to pick the stack, payment provider or hosting for you.

# Master Blueprint: Gym member app

**Version:** 0.1 · **Date:** 2026-12-24 · **Owner:** gym owner (name TBD) · **Status:** draft

## 1. Goal and constraints
- Goal: a mobile app where members book classes, pay their monthly membership, check in at the door with a QR code, and trainers manage their class schedules.
- Fixed constraints: one developer; live in 4 months (≈ 17 weeks from start, start date TBD).
- Assumptions (confirm or correct — each one changes the plan):
  - A1: iOS **and** Android ("mobile app"). One cross-platform codebase.
  - A2: This is a **new system**, not a migration from an existing gym membership system. If members/subscriptions exist elsewhere, migration adds a phase.
  - A3: The owner/staff need a simple admin view (manage membership plans, see members, see payments status). Not in your brief, but someone has to manage plans and trainers.
  - A4: QR check-in = staff or a fixed tablet scans the member's QR code. If the QR must **open a door lock**, that's hardware integration and a different scope.
  - A5: Membership is a physical-service subscription paid via a card payment provider, not App Store in-app purchase. (Apple's rules generally allow external payment for services used outside the app, like gym access — **must be verified against current App Store guidelines** in Phase 0.)

**Your decisions needed before Phase 1 (I'll compare options, you pick):** cross-platform framework (e.g. React Native/Expo vs Flutter), backend (e.g. Firebase vs Supabase vs custom API), payment provider (depends on the gym's country and local payment methods), hosting for the admin view.

## 2. Requirements
| ID | Requirement | Source | Priority | Fixed / negotiable | Acceptance evidence |
|---|---|---|---|---|---|
| REQ-001 | Members create an account and sign in (email + password or magic link) | Brief (implied) | must | fixed | New member signs up and signs in on iOS and Android test builds; password reset email arrives |
| REQ-002 | Members see the class timetable | Brief | must | fixed | Timetable for next 14 days loads in < 2 s on 4G; shows class, trainer, time, free spots |
| REQ-003 | Members book a class with capacity limits | Brief | must | fixed | Booking a class with 1 free spot from 2 devices at once results in exactly 1 booking (concurrency test) |
| REQ-004 | Members cancel a booking (cut-off time set by owner) | Assumed | must | negotiable | Cancel before cut-off frees the spot; after cut-off, blocked with message |
| REQ-005 | Members pay a monthly membership, recurring | Brief | must | fixed | In provider test mode: subscribe, renewal charged on next cycle (test clock), strong customer authentication flow completes |
| REQ-006 | Membership status controls access: unpaid/expired members can't book or check in | Assumed (follows from REQ-005) | must | fixed | Webhook for failed payment sets status to "past due" within 1 min; booking and check-in then refused |
| REQ-007 | Member checks in at the door with a QR code | Brief | must | fixed | Valid member's QR scanned → check-in recorded with timestamp in < 2 s; expired member's or screenshot-copied old QR rejected |
| REQ-008 | Trainers manage their schedules: create, edit, cancel their classes, see attendee list | Brief | must | fixed | Trainer creates a class; it appears in members' timetable; trainer can't edit another trainer's class (permission test) |
| REQ-009 | Booked members are notified when a class is cancelled or changed | Assumed | should | negotiable | Push notification or email arrives within 5 min of cancellation for every booked member |
| REQ-010 | Owner admin: manage membership plans, trainers, see members and payment status | Assumed (A3) | must | negotiable | Owner creates a plan; it's purchasable in app; owner sees a member's status |
| REQ-011 | Privacy/GDPR: privacy policy, data export, in-app account deletion | Store rules + law | must | fixed | Account deletion from inside the app removes personal data and cancels subscription; privacy policy linked in stores and app |
| REQ-012 | Waitlist for full classes | Assumed | could | negotiable | Spot freed → first on waitlist auto-booked and notified |
| REQ-013 | Check-in history / attendance stats for owner | Assumed | could | negotiable | Owner sees check-ins per day for last 30 days |
| REQ-014 | Released in Apple App Store and Google Play | Brief ("live") | must | fixed | App downloadable publicly in both stores |

## 3. Phase 0: blockers and spikes (weeks 1–2, start immediately, run in parallel)
| Item | Type | Owner | Needed by phase |
|---|---|---|---|
| Apple Developer account **as an organization** (needs a D-U-N-S number; can take days to weeks) | account | Gym owner | 1 (TestFlight) |
| Google Play developer account (check current testing requirements for new accounts; new personal accounts have had mandatory closed-testing periods before public release) | account | Gym owner | 1 |
| Payment provider account with test mode and keys; tax/VAT setup for memberships | account / legal | Gym owner | 4 |
| Verify App Store rules allow external payment for gym membership (A5) | legal | Developer | 4 (but answer in week 1) |
| Privacy policy, terms, cancellation terms for memberships | legal | Gym owner | 6 |
| Decisions: framework, backend, payment provider, hosting | decision | Owner (with developer) | 1 |
| **Spike S1**: recurring payment end-to-end in test mode (subscribe, renew, fail, webhook) | spike | Developer | 4 |
| **Spike S2**: check-in method — staff/tablet scan vs. door lock; QR format that can't be reused from a screenshot (e.g. short-lived signed code) | spike | Developer + owner | 5 |
| Design assets: logo, colors, app icon, store screenshots | data/design | Gym owner | 6 |
| Class types, trainers list, membership plans and prices | data | Gym owner | 2 |

## 4. Phases
### Phase 1: Sign-up and sign-in end to end, on real devices
- Entry criteria: Phase 0 decisions made; store accounts at least requested.
- Tasks: T1.1 project setup + CI build for iOS and Android (REQ-014) · T1.2 sign-up, sign-in, reset (REQ-001) · T1.3 roles: member, trainer, owner (REQ-008, REQ-010) · T1.4 first internal build to TestFlight / Play internal testing (REQ-014)
- Gates: auth tests (sign-up, sign-in, reset, wrong password); build installed on one iPhone and one Android phone.
- Definition of done: a real member account can sign in on both platforms from a store test build.
- Rollback point: tagged commit `phase-1`.
- Estimate: 1.5–2.5 weeks · Assumptions: managed auth from the chosen backend; store accounts approved by end of week 2.

### Phase 2: Timetable and booking (member side)
- Entry criteria: Phase 1 done; class data from owner.
- Tasks: T2.1 timetable (REQ-002) · T2.2 booking with capacity and concurrency protection (REQ-003) · T2.3 cancellation with cut-off (REQ-004) · T2.4 minimal owner entry of classes to seed data (REQ-010)
- Gates: concurrency test for last spot; cut-off test; timetable load time on 4G.
- Definition of done: a member books and cancels a real class in the test build.
- Rollback point: `phase-2`.
- Estimate: 2.5–4 weeks · Assumptions: no recurring-class complexity beyond weekly repeats.

### Phase 3: Trainer schedule management
- Tasks: T3.1 trainer create/edit/cancel own classes (REQ-008) · T3.2 attendee list · T3.3 notify booked members on change/cancel (REQ-009) · T3.4 permission tests
- Gates: trainer can't edit others' classes; members get notification on cancellation.
- Definition of done: a trainer runs their week from the app.
- Rollback point: `phase-3`.
- Estimate: 2–3 weeks · Assumptions: push notifications via the backend's standard service.

### Phase 4: Membership payments
- Entry criteria: Spike S1 passed; provider test keys available; App Store payment rule verified.
- Tasks: T4.1 plans from owner admin (REQ-010) · T4.2 subscribe + recurring billing (REQ-005) · T4.3 webhooks → membership status (REQ-006) · T4.4 status gates booking (REQ-006) · T4.5 cancel membership
- Gates: provider test-mode integration test (subscribe, renew, failed payment, cancel); webhook replay test; booking refused when past due.
- Definition of done: a test member pays, renews and gets blocked on failure, all in test mode.
- Rollback point: `phase-4`.
- Estimate: 2.5–4 weeks · Assumptions: provider has hosted checkout/subscription features; no custom invoicing.

### Phase 5: QR check-in
- Entry criteria: Spike S2 decided the method.
- Tasks: T5.1 member QR (short-lived/signed) (REQ-007) · T5.2 scanner screen for staff/tablet (REQ-007) · T5.3 status check at scan (REQ-006) · T5.4 check-in log (REQ-013 if kept)
- Gates: valid scan accepted < 2 s; expired member rejected; old screenshot rejected; works with poor connection at the door (define offline behavior).
- Definition of done: check-in works at the real door with real devices.
- Rollback point: `phase-5`.
- Estimate: 1.5–3 weeks (staff/tablet scan) · **door-lock integration not included; add 2–6+ weeks depending on hardware.**

### Phase 6: Hardening and store release
- Tasks: T6.1 account deletion + data export (REQ-011) · T6.2 privacy policy, store listings, screenshots (REQ-014) · T6.3 full regression of Phases 1–5 · T6.4 submit to both stores; fix review feedback · T6.5 production payment keys, switch from test mode (owner approval)
- Gates: full regression checklist pass; store approval on both platforms; one real payment by the owner, then refunded.
- Definition of done: app public in both stores; first real members onboarded.
- Rollback point: `phase-6` + previous store build.
- Estimate: 2–3 weeks · Assumptions: no more than 1–2 review rejection rounds.

Could-items (REQ-012 waitlist, REQ-013 stats) go after launch unless the schedule shows slack after Phase 4.

## 5. Traceability
| Req ID | Tasks | Verification | Phase |
|---|---|---|---|
| REQ-001 | T1.2 | Auth tests | 1 |
| REQ-002 | T2.1 | Load-time check | 2 |
| REQ-003 | T2.2 | Concurrency test | 2 |
| REQ-004 | T2.3 | Cut-off test | 2 |
| REQ-005 | T4.2, S1 | Provider test-mode integration test | 4 |
| REQ-006 | T4.3, T4.4, T5.3 | Webhook + gating tests | 4, 5 |
| REQ-007 | T5.1, T5.2, S2 | Door test, screenshot-reuse test | 5 |
| REQ-008 | T1.3, T3.1, T3.2, T3.4 | Permission tests | 1, 3 |
| REQ-009 | T3.3 | Notification test | 3 |
| REQ-010 | T1.3, T2.4, T4.1 | Owner creates plan, sees status | 1, 2, 4 |
| REQ-011 | T6.1 | Deletion test | 6 |
| REQ-012 | — (post-launch) | — | later |
| REQ-013 | T5.4 (optional) | Stats check | 5 / later |
| REQ-014 | T1.1, T1.4, T6.2, T6.4 | Store approval | 1, 6 |

Orphans: none among must-requirements. REQ-012 intentionally deferred (could).
Critical path: Phase 0 store accounts + payment account → Phase 1 → Phase 2 → Phase 4 (needs S1) → Phase 5 (needs S2) → Phase 6 store review. Phase 3 can move after Phase 4 if payments are the bigger risk. No cycles.

**Schedule check (calculated):** sum of phase ranges = 0 (Phase 0 runs in parallel with Phase 1 setup, ~1–2 weeks lead) + 1.5–2.5 + 2.5–4 + 2–3 + 2.5–4 + 1.5–3 + 2–3 = **12–19.5 weeks of build**, **13–21.5 weeks** including Phase 0 lead time. Against ≈ 17 weeks: optimistic fits with ~4 weeks slack; pessimistic misses by ~4–5 weeks. If the date is fixed, the levers are: cut REQ-009 to email-only, keep REQ-010 admin minimal, ship check-in as staff scan only, and keep waitlist/stats after launch.

## 6. Risk register
| Risk | Likelihood | Impact | Mitigation | Owner | Trigger |
|---|---|---|---|---|---|
| Apple org account / D-U-N-S delayed | medium | high (blocks release) | Request in week 1 | Owner | No account by end of week 2 |
| App Store rejects external membership payment | low–medium | high | Verify rule in week 1; keep payment flow clearly for in-gym service | Developer | Review rejection citing payments guideline |
| Recurring payment edge cases (failed card, strong authentication) | medium | high | Spike S1 before Phase 4 | Developer | S1 not passing by week 6 |
| QR check-in needs door hardware | unknown | high (+weeks) | Spike S2; decide early | Owner | Owner says "the door must open" |
| One developer: illness or holiday | medium | high | Phase rollback points; weekly demo build | Owner | Any phase > upper estimate |
| Scope creep (diet plans, chat, PT booking…) | high | medium | Change log; new items after launch by default | Owner | New request mid-phase |
| Store review rejection rounds | medium | medium | Submit early TestFlight builds; leave 1 week buffer in Phase 6 | Developer | Rejection in Phase 6 |

## 7. Change log
| Date | Change | Reason | Approved by |
|---|---|---|---|
| 2026-12-24 | Draft v0.1 created | Initial plan | — (pending owner review) |

**Open questions for the owner (these change the plan):** (1) Must the QR open the door, or is it scanned by staff/a tablet? (2) Which country — it decides the payment provider and local payment methods. (3) Is there an existing membership system or member list to migrate? (4) iOS and Android both at launch? (5) Can you take a framework/backend/payment decision this week? Once answered, I'll update to v0.2 and freeze the requirement IDs.
