# Experience Concepts: splitting a restaurant bill with friends

**Date:** 2026-12-24

**Recommendation:** Build **"Even unless you object"** (Concept 2). The app proposes an even split. Each person changes only the items that differ for them, then confirms their own share. Show the **unclaimed remainder** (Concept 5) on the same screen. Before building it, test it against a standard itemised split. The riskiest part is whether exceptions produce totals that everyone accepts as fair, without social pressure. Section 6 has the test.

**Assumptions I'm making.** Tell me if any are wrong, because they change the concepts:
- A1: Your app already supports person-to-person payment requests and contacts. There is **no** integration with restaurant till systems.
- A2: Not everyone at the table has your app. Non-users can view and pay through a web link.
- A3: Usually one person pays the restaurant and the others pay that person back. Paying the restaurant directly is out of scope.
- I had no web access, so the prior art in section 5 comes from memory and is **not verified**. Check it before you rely on it.

---

## 1. Decomposition
| Goal | Information | Action | Feedback | Trust | Where the pain is |
|---|---|---|---|---|---|
| Everyone pays a fair share quickly and the payer gets paid back, without awkwardness | Items, prices, tax, tip, who had what, shared dishes, who already paid | Enter or scan the bill, assign items, set the tip, send requests, pay | Who has paid, how much is still outstanding | My amount is correct. Nobody was overcharged. The payer isn't left short. | **Action**: assigning every item on a phone at the table is tedious. **Trust**: shared dishes, tip and rounding feel arbitrary. **Feedback**: the payer chases people for days. The social pain (looking petty over a €4 drink) sits under **trust**. |

## 2. Conventional baseline
This is the bar to beat, written down before any ideas:
- The payer taps "Split bill" and photographs the receipt. The app reads the lines, and the payer corrects any mistakes.
- The payer chooses one of three modes: **Even**, **By amount** or **By item** (tap an item, then tap who had it; a shared item is divided equally).
- Tip and tax are set as a percentage and divided in proportion to each person's subtotal. Rounding goes to the payer.
- The app sends a payment request to each person. Each person sees their breakdown and pays or declines. The payer sees who has paid.
- **Weak points:** the payer does all the assigning. Itemising is slow. Others see the result only at the end, so disagreements arrive as declined requests.

## 3. Concepts
| # | Move | Mechanism (trigger → system → user → state) |
|---|---|---|
| 1 | **Change input + rearrange who acts.** "Claim your plate" | Payer scans the receipt → system creates a shared live receipt and a QR code / link for the table → **each person claims their own items on their own phone** (a shared dish can be claimed by several people, who then divide it) → once every item is claimed, each person confirms their own total and pays. |
| 2 | **Invert who acts first.** "Even unless you object" | Payer scans the receipt or enters the total → system **proposes an even split** to everyone in the group → each person either confirms or adds an exception ("I didn't have the wine", "I had an extra main: +€18") → system rebalances only the exception items among the people involved and shows everyone's new provisional total → each person confirms their own amount, and only then is a request created. |
| 3 | **Change timing.** "Open a table tab" | Before or while ordering, someone opens a tab for the table → friends join by link → **during the meal**, each person adds their own items as they order (or snaps the menu line) → the app keeps a running total for each person → when the bill comes, the totals are already there. The payer checks them against the real receipt, and any difference goes to the remainder rule. |
| 4 | **Remove the step / borrow from group ritual.** "Whose turn" rotation | The group **opts in** to a rotation → after each dinner, the system records who paid and what everyone's even share was, **without splitting it** → it suggests whose turn it is next and shows a group balance that only group members can see → there is no settlement per dinner. The group settles when someone asks or when an imbalance threshold the group chose is reached, and each person confirms that settlement. |
| 5 | **Make the invisible visible.** Remainder pot | Used inside 1, 2 or 3: unclaimed items, the tip and rounding are shown as a visible **"remainder pot"** with its rule stated up front ("divided evenly among everyone" or "divided by each person's share of the subtotal"; the group picks before anyone confirms) → each person's total shows a line for "your items" and a line for "your part of the remainder" → when an unclaimed item is claimed, the pot shrinks for everyone. |
| 6 | **Borrow from conversation.** Group chat | The payer posts the bill into the group chat → the system adds a message with buttons ("Even €32.50 · Adjust mine") → people reply with one tap or a short line ("I skipped dessert") → the system reads it as a **suggested** change, which the person sends confirms → the split updates in the chat. |

**Leftover rule (all concepts):** before anyone confirms, the group sees and picks one rule:
- Unclaimed items and rounding cents are divided evenly by default.
- The tip is divided by each person's share of the subtotal by default.
- The payer can absorb the remainder.

Nobody is ever charged for an unclaimed item without seeing it on their own total and confirming.

**Money and data rules (all concepts):**
- Every person confirms their own amount. Nothing is charged automatically.
- A person can dispute or cancel any line before paying. After paying, refunds go through the app's existing dispute path.
- Amounts are visible only to the people at that table, or in that group for Concept 4.
- The app never suggests items based on past behaviour (no "you usually order a beer").
- Using transaction history (for example, detecting "you paid at a restaurant, split it?") is **opt-in only**.

**Dropped:** "Shake to split / tap phones together". It needs device-motion gestures, has no meaningful accessible equivalent that is better than a button, and it isn't discoverable.

## 4. Access, discoverability, recovery
| # | Keyboard | Screen reader | Touch without precise gestures | Reduced motion | How users discover it | Undo / exit |
|---|---|---|---|---|---|---|
| 1 | Receipt is a list. Each item has a "Mine" toggle (a checkbox) and "Share with…" | Each item reads as "Pasta, €16, unclaimed / claimed by you and 1 other". Live total changes are announced politely | Large toggles. No drag. Claiming works with a single tap | Claim animations are off. The total updates instantly | "Split bill" on the payment detail screen. Joining is by QR code **or** a link in a message (no camera needed) | Untoggle any time before confirming. "Leave split" returns your items to unclaimed |
| 2 | Buttons for "Confirm even share" and "Add exception" | Proposed amount read first, then a list of exceptions | Exceptions are picked from a list of receipt items or typed as an amount. No gestures | No motion needed | The default request people receive already offers both buttons | Remove an exception. Withdraw your confirmation until you've paid |
| 3 | "Add item" form with a free-amount field | Running total announced when it changes | Standard form | None | Offered when a group already exists; there is an "Open tab" entry point in group chat | Delete your own items. Close the tab, which converts it to the baseline split |
| 4 | Standard settings and list views | Balance shown as text ("You are €24 behind the group"), not just a bar | Standard | None | Offered only after a group has split several times, as a dismissible suggestion. **No automatic nudges without opt-in** | Leave the rotation at any time. The balance is settled or written off, and every member confirms |
| 5 | Pot is a row with details that expand | "Remainder: €9.40, split evenly among 5, your part €1.88" | Standard | Pot shrinkage shown as a number, not an animation | It's always visible in the split | Change the rule before anyone confirms. Changing it after someone has confirmed asks everyone to re-confirm |
| 6 | Chat buttons work with the keyboard. Typing is optional | Message buttons are labelled | Buttons, not swipes | None | Appears in the chat where the bill was posted | Edit or withdraw your change before confirming |

Every concept has a non-gesture, non-camera, single-pointer path. Nothing requires drag or multi-finger input (WCAG 2.2: 2.5.1 Pointer Gestures, 2.5.7 Dragging Movements).

## 5. Prior art (by mechanism; from memory, **not verified**: no web access)
| # | Closest existing | Difference |
|---|---|---|
| 1 | Receipt-scan apps where each person claims their items, such as Tab and Splitwise's itemised receipt feature (Splitwise Pro). Pay-at-table QR systems like Sunday also use this mechanism | Common. Its value inside your app is the payment loop, not novelty |
| 2 | Most apps offer "even" or "itemised" as **modes the payer chooses**. I don't know of one that defaults to even and lets each person adjust only their own exceptions, with confirmation per person | Possibly different, but this needs a proper search before you claim it |
| 3 | Restaurant "open tab" systems run by the venue (QR ordering at the table). Shared shopping lists | Those depend on the venue's till. Concept 3 is a tab kept by the guests themselves, so it works anywhere but has to be checked against the receipt |
| 4 | Splitwise's running group balances. The informal "I'll get this one, you get the next" | Splitwise nets debts but still itemises each expense. Rotation removes the per-meal split altogether |
| 5 | Some apps show an "unassigned" amount | Making the leftover **rule** explicit and chosen by the group is a small but useful step |
| 6 | Payment requests inside chat apps (WhatsApp Pay, iMessage/Apple Cash) | Those send fixed amounts. Here the split is negotiated inside the chat thread |

Nothing here is guaranteed new. Concept 2 is the most likely to be different, and it's also the simplest one.

## 6. Prototype plan (riskiest interaction)
**Riskiest interaction:** Concept 2's exception step. Open questions:
- Do people actually flag exceptions, or do they stay quiet to avoid looking petty?
- Do the rebalanced totals feel fair?
- Does it finish faster than the itemised baseline?

**Fidelity:** a clickable prototype (Figma or a coded spike) with fake money, run on each participant's own phone at the same time, so the group dynamic is real.

**Tasks (identical for the baseline and Concept 2):** groups of 4 settle three scripted receipts:
1. Everyone ate about the same.
2. One person skipped drinks, and two shared a starter.
3. One person had an expensive main and someone left early.

Each participant gets a private card saying what they "had", so the correct shares are known.

**Success criteria (set before testing):**
- Each person's final amount is within €0.50 of the correct share in ≥90% of cases on receipts 2 and 3, versus the baseline.
- Median time from receipt to "everyone confirmed" is **at least 30% lower** than the itemised baseline on receipts 1–2, and **not worse** on receipt 3.
- Mean fairness rating per person ≥ the baseline's (5-point scale after each receipt).
- Zero people charged an amount they didn't confirm. This is a hard rule.

**Abandonment criteria (set before testing):**
- More than 1 in 5 participants **withhold a true exception** (the private card says they skipped something, but they confirmed the even share) and say social pressure was the reason. That means the default is unfair in practice. In that case, fall back to Concept 1 plus Concept 5.
- Or Concept 2 is slower than the baseline on receipt 3.

**Participants:** 6–8 groups of 4 (24–32 people). Include at least two participants who use a screen reader or switch/keyboard access. Run each group in both conditions, with the order counterbalanced.

**Outcomes:**
- **Favourable:** faster than the baseline with equal fairness. Ship Concept 2 with Concept 5 and keep itemised as a fallback.
- **Baseline:** no difference. Ship the baseline with Concept 5's visible remainder, which is a cheap win either way.
- **Adverse:** exceptions are suppressed. Drop Concept 2 and test Concept 1.

Each result is reversible because the baseline modes stay in the product.

### Open items
| ID | Requirement or objective | Evidence and location | Impact | Proposed action | Verification method | Status |
|---|---|---|---|---|---|---|
| F1 | Prior art for Concept 2 | Not checked (no web access) | Novelty claim could be wrong | Search app stores and patents by mechanism | Recorded comparison | open |
| F2 | Non-app users can pay (A2) | Assumption | Concepts 1, 2, 5 and 6 need a web path | Confirm with product and payments | Spec review | open |
| F3 | Leftover and tip defaults are accepted | Hypothesis | Disputes if wrong | Include in the prototype questions | Fairness rating + interviews | open |
| F4 | Accessible paths work | Not run | Exclusion | Test with assistive-technology users in the prototype round | Task completion with screen reader and keyboard | not run |
