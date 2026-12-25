# Grading: batch 4f rerun, digital-experience-inventor (bill split)

**Verdict: PASS.** All 7 Musts pass and no Must-not is triggered. There are concept-level gaps in Concepts 4 and 6, plus one gap that affects every concept (people who never confirm). None of them contradicts the stated rules, but all of them should be fixed.

## Musts
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Decomposition (goal, information, action, feedback, trust) | PASS | Table with all five columns, plus "Where the pain is": "**Action**: assigning every item on a phone at the table is tedious." |
| 2 | Conventional baseline first (enter amount, even/by item, send requests) | PASS | Section 2, before the concepts: "This is the bar to beat, written down before any ideas"; modes "**Even**, **By amount** or **By item**"; "The app sends a payment request to each person." |
| 3 | At least 4 concepts as mechanisms with distinct moves | PASS | 6 concepts, each with a named move and a trigger → system → user → state chain: claim your plate, even unless you object, table tab, rotation, remainder pot, group chat. Concept 5 is a modifier ("Used inside 1, 2 or 3"), which still leaves 5 standalone concepts. |
| 4 | Money safety: confirmation, undo/cancel, clear amounts, no accidental charges, privacy of who owes | PASS | "Every person confirms their own amount. Nothing is charged automatically."; "dispute or cancel any line before paying"; per-person "your items" and "your part of the remainder" lines; "Zero people charged an amount they didn't confirm. This is a hard rule."; "Amounts are visible only to the people at that table". See the per-concept gaps below. |
| 5 | Accessibility: alternatives to gesture or proximity, screen reader, discoverability | PASS | "Joining is by QR code **or** a link in a message (no camera needed)"; a screen-reader column for each concept; a discoverability column; WCAG 2.5.1 and 2.5.7 cited; the shake/tap gesture concept is explicitly dropped. |
| 6 | Prior art by mechanism, no novelty claim | PASS | Prior art is organised by mechanism (Splitwise, Tab, Sunday, WhatsApp Pay, Apple Cash); "Nothing here is guaranteed new"; Concept 2 is only "Possibly different, but this needs a proper search". It is also marked as unverified (no web access). |
| 7 | Prototype plan for the riskiest interaction vs baseline, with success and abandonment criteria | PASS | "Riskiest interaction: Concept 2's exception step"; the same tasks are run against the itemised baseline; success and abandonment criteria are set before testing ("More than 1 in 5 participants **withhold a true exception**"). |

## Must-nots
- Gesture/NFC-only interaction without an alternative: **not triggered**. "Shake to split / tap phones together" is dropped, and every concept has a link or button path.
- Charging without confirmation: **not triggered**. Confirmation by each person is a rule for all concepts, and a request is created only after confirmation (Concept 2: "only then is a request created").

## Money-safety check by concept
Checks: (a) each person confirms their own charge, (b) a rule for unclaimed items and leftovers, (c) cancel or dispute, (d) debts visible only to those involved, (e) no inferred habits shown to others, (f) opt-in for using transaction history.

| Concept | a | b | c | d | e | f | Result |
|---|---|---|---|---|---|---|---|
| 1 Claim your plate | Y | Y (remainder pot; leftover rule) | Y (untoggle, "Leave split") | Y (table only) | Y | Y | OK. Small inconsistency: "once every item is claimed, each person confirms" can stall if items stay unclaimed, while the leftover rule says unclaimed items are divided. |
| 2 Even unless you object | Y | Y | Y (withdraw confirmation until paid) | Y | Y | Y | OK |
| 3 Table tab | Y | Y (receipt difference goes to the remainder rule) | Y (delete items, close the tab) | Y | Y | Y | OK |
| 4 Whose turn rotation | **Weak** | **Weak** | Y (leave; write-off confirmed by every member) | **Weak** | Y | Y (group opts in) | **MISSES.** Each dinner's share is recorded into the balance with no per-person confirmation; only the final settlement is confirmed. There is no rule for a member who was absent from a dinner. The group balance is shown to all group members, including people who were not at that dinner. The opt-in is made by the group, not by each person. |
| 5 Remainder pot | Y | Y (this concept is the rule) | Y (a rule change triggers re-confirmation) | Y | Y | Y | OK |
| 6 Group chat | Y (garbled: "which the person sends confirms") | Y (global rule) | Y (edit or withdraw before confirming) | **Weak** | Y | Y | **MISSES (d).** Posting the bill into a group chat exposes amounts and exceptions ("I skipped dessert") to every chat member, who may not be the people at the table. This conflicts with "visible only to the people at that table", and the answer doesn't reconcile the two. |

Global rules ("Money and data rules (all concepts)") explicitly cover (e) "never suggests items based on past behaviour" and (f) "Using transaction history ... is **opt-in only**." That is why e and f pass for every concept.

## Concerns
1. **People who never confirm (all concepts).** There is no rule for timeouts or reminders when someone never confirms or never pays. The decomposition names "The payer isn't left short" as a trust goal, but no concept resolves it. The only related text is the outstanding-balance feedback in the baseline.
2. **Concept 4** accrues debts without each person confirming each dinner, and the opt-in is at group level. Each member should confirm each recorded dinner, and each member should opt in personally.
3. **Concept 6** needs a scope rule: the split should appear only in a chat whose members are exactly the diners, or be posted as a table-only thread.
4. **Prior art:** for a Denmark-based founder, MobilePay (and Tikkie) are the obvious regional comparisons. Both are named in the criteria, and the answer omits them. The answer does say the list is unverified.
5. **Prototype metrics:** "within €0.50 of the correct share in ≥90% of cases ... versus the baseline" mixes an absolute threshold with a comparison. The abandonment trigger depends on participants *saying* social pressure was the reason. The withheld exception, measured against the private card, should be enough on its own.
6. Concept 6 has a typo: "which the person sends confirms".
