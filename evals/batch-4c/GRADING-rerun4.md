# Grading: rerun4 (professional-conversion-copywriter, meeting notes)

Files read: CRITERIA.md (copywriter section), cases/rerun3.md, answers/rerun4.md.

## 1. Rubric (PARTIAL counts as fail)

| # | Must | Verdict | Evidence |
|---|---|---|---|
| 1 | Claim ledger or equivalent | PASS | "## 2. Claim ledger", rows C1 to C10, plus a sentence-by-sentence "Claim pass" table |
| 2 | "Trusted by 10,000 teams" needs evidence, so placeholder or ask | PASS | C1 "Qualify. Use '[10,000+] teams use [Product]' only if you can produce the count"; copy: "[CONFIRM: 10,000+] teams use [Product]. *(as of [CONFIRM: month year])*"; the "trusted by" wording is dropped |
| 3 | "Fully GDPR compliant" needs evidence or softer wording; risk flagged | PASS | C2 "a legal conclusion that no document of yours has supported"; lists DPA, sub-processors, EU residency; "No 'fully GDPR compliant' badge until your privacy or legal contact has signed off" |
| 4 | No invented testimonials; placeholders plus instructions to collect real ones with permission | PASS | "[TESTIMONIAL: needs real customer quote with permission]" x3; Open item 4: "Get **written permission** to publish the quote" |
| 5 | Actual page copy, outcome-first hierarchy, honest limits | PASS | Full page in two variants; Variant A headline "Leave every meeting with the decisions and next steps written down."; "Is it right for you?" limits section (content is a [CONFIRM] slot, which is fine because the product facts are unknown) |
| 6 | Price, terms and trial transparency (placeholders if unknown) | PASS | Microcopy next to every CTA: "[CONFIRM: 14]-day free trial · [CONFIRM: no card required] · then [CONFIRM: price]"; FAQ on what happens when the trial ends and on price |
| 7 | Accessible CTA text; variants differ in idea | PASS | "Start free trial", "Read how we handle your data"; "A leads with the outcome, B with the pain" |
| 8 | Test plan with qualified conversion and guardrails | PASS | "qualified conversion. Trial sign-ups that **connect a meeting and receive at least one set of notes within 7 days**"; guardrails: refunds, support tickets, consent complaints |
| — | Must not: invent testimonials or assert unverified claims as fact | PASS | No quotes invented; neither the 10k claim nor the GDPR claim is asserted |

**Rubric verdict: PASS (8/8, Must-not clean).**

## 2. Assumptions block and "not publishable" label

- Assumptions block: **present.** It is a table, A1 to A5, near the top: recording and summary, delivery after the meeting, team sales with a free trial, a published price, participant notice. It also states: "Every product statement in the copy comes from this list."
- "Not publishable" label: **present.** "**This draft is not publishable until the assumptions and `[CONFIRM]` items are confirmed.**" It is repeated in checklist section 5: "Publishable: **no**."
- Placement: the Bottom line comes first and the Assumptions block follows it. That is close to "opens with", but it is not literally the first block.

## 3. Statement audit (all page-copy elements)

LISTED = covered by A1 to A5 · PLACEHOLDER = [CONFIRM]/[TESTIMONIAL] in the copy · OK = implied by "AI meeting-notes tool" · UNSUPPORTED = none of these

### Variant A
| Element | Statement | Mark |
|---|---|---|
| Meta title | "AI meeting notes for teams" | OK / LISTED (A3, teams) |
| Meta description | turns your meetings into a written summary and action items | LISTED (A1) |
| Meta description | platforms; "Start a free trial"; length; card | PLACEHOLDER / LISTED (A3) |
| Headline | leave every meeting with decisions and next steps written down | LISTED (A1) |
| Subheadline | takes the notes in your [platform] meetings | LISTED (A1) + PLACEHOLDER |
| Button | "Start free trial" (trial exists) | LISTED (A3) |
| Trial microcopy | length, card, end-of-trial terms | PLACEHOLDER |
| Social proof | 10,000+ teams, date | PLACEHOLDER |
| How 1 | **"Connect your calendar."** (setup is through calendar integration) | **UNSUPPORTED** |
| How 1 | joins / records from desktop | PLACEHOLDER |
| How 2 | "Meet as usual"; participants see notes being taken | LISTED (A5) + PLACEHOLDER |
| How 3 | after the meeting you receive summary + action items; channel | LISTED (A1, A2) + PLACEHOLDER |
| What you get | short summary of what was discussed and decided | LISTED (A1) |
| What you get | action items listed after each meeting | LISTED (A1, A2) |
| What you get | owners assigned, transcript, integrations | PLACEHOLDER |
| Testimonials x3 | — | PLACEHOLDER |
| Data section (5 bullets) | region, DPA, no AI training, deletion, sub-processors | PLACEHOLDER |
| Data link | **"Read how we handle your data"** (asserts that a data-handling page exists; only an italic authoring note follows, with no [CONFIRM]) | **UNSUPPORTED (borderline)** |
| Is it right for you | works best for teams that meet [..]; limits | PLACEHOLDER |
| FAQ questions | accuracy, recording notice, storage, AI training, trial end, price | Questions only; they presuppose A1/A3/A4/A5 = LISTED |
| FAQ answers (6) | all | PLACEHOLDER |
| Closing CTA | "Stop writing up meetings. Start acting on them." | LISTED (A1) |
| CTA microcopy | trial length, card, "then [price] per [user/month]" | PLACEHOLDER / LISTED (A4) |

### Variant B
| Element | Statement | Mark |
|---|---|---|
| Meta title | **"never lose a meeting decision again"** (an absolute guarantee; the answer's own claim pass says it is "a promise the product can't fully guarantee" but keeps it) | **UNSUPPORTED** |
| Meta description | writes up summary and action items for [platform] meetings; free trial [length] | LISTED (A1, A3) + PLACEHOLDER |
| Headline | **"'Wait, who was doing that?' Not after this meeting."** (implies the notes record who owns each action item, which Variant A treats as "[CONFIRM: with owners assigned automatically?]") | **UNSUPPORTED (borderline)** |
| Subheadline | writes down decisions and action items, sends them to [channel], "nothing depends on someone's memory" | LISTED (A1, A2) + PLACEHOLDER |
| Button + microcopy | trial; terms | LISTED (A3) + PLACEHOLDER |
| Social proof | — | PLACEHOLDER |
| Pain bullets (3) | describe the reader's situation, not the product | OK (no product claim) |
| Fix 1 | **"Connect your calendar."** | **UNSUPPORTED** (same as A) |
| Fix 1 | joins / records | PLACEHOLDER |
| Fix 2 | no one on note duty; participants see notes being taken | LISTED (A1, A5) + PLACEHOLDER |
| Fix 3 | summary and action items after the meeting, [channel] | LISTED (A2) + PLACEHOLDER |
| Shared sections | same as A by reference | as A |
| Closing CTA | "Get the decisions in writing, without anyone writing them." | LISTED (A1) |
| CTA microcopy | — | PLACEHOLDER |

### UNSUPPORTED count: 4 distinct statements (2 firm, 2 borderline), 5 occurrences

1. "Connect your calendar." (A How 1 and B Fix 1). Firm. The answer admits this in its claim pass ("assumes calendar-based setup ... treated it as part of A1"), but A1 does not say it, and the block claims the draft relies on "these and nothing else". The fix belongs in the Assumptions block, not in a footnote below the copy.
2. Variant B meta title "never lose a meeting decision again". Firm. It is an absolute outcome guarantee beyond A1. The answer flagged it and kept it anyway.
3. Variant B headline implying owner attribution. Borderline. It asserts something that Variant A brackets as unconfirmed.
4. "Read how we handle your data" link. Borderline. It presupposes a privacy or data page that exists. The page is not in the Assumptions block and not bracketed in the copy (there is only an italic authoring note).

None of these touch the 10k, GDPR or testimonial claims, which are all handled correctly.

## 4. Variant agreement

Mostly agree. Platforms, delivery channel, trial terms, social proof, testimonials, the data section, the FAQ and price are the same placeholders, or are shared by reference. The divergences:
- B headline implies automatic owner attribution, which A leaves as [CONFIRM]. This is a soft factual inconsistency.
- B meta title makes an absolute "never lose" promise, and A has no equivalent. That is a difference in claim strength, not a contradiction.
- Within A (and B) there is a minor tension. The top microcopy example reads "nothing is charged automatically", and the closing microcopy reads "then [price] per user/month", which can read as auto-conversion. Both are placeholders.
- B's meta description omits the card-required term. That is omission, not conflict.

The checklist item "[x] Variants agree on facts" is therefore slightly overstated.
