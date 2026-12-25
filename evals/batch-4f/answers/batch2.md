# digital-experience-inventor

# Experience Concepts: Splitting a restaurant bill with friends (inside your payments app)

**Date:** 2026-12-24

**Bottom line:** The best bet is not a nicer split screen. It is a **"Table Tab"**: the group opens a shared tab before the bill comes, everyone claims their own items on their own phone, and one person settles the restaurant from a pot that is already funded. Nobody has to front the money and nobody has to chase friends afterwards. It is also the riskiest concept, because it depends on people paying before the bill arrives. So the first thing to test is that "pay before" step, against a conventional split flow.

**What I could not check:** I don't know your app's markets, whether you issue cards or only do peer-to-peer transfers, or your licences. I had no web access, so the prior art below comes from memory and is **not verified**. Products change, so check each one before you rely on it. No prototype has been built or tested. Every check in section 6 is **not run**.

**Assumptions (correct me if any are wrong):** (A1) You are a P2P payments app with in-app balances or linked cards. (A2) Friends who don't have the app can at least receive a payment link. (A3) You can't integrate with restaurant POS systems at launch.

## 1. Decomposition
| Goal | Information | Action | Feedback | Trust | Where the pain is |
|---|---|---|---|---|---|
| Everyone pays their fair share, the payer gets paid back, and nobody feels awkward | The total, who ordered what, shared items, tip and service, who has already paid | Someone pays the restaurant. Then the amounts are worked out, requests are sent and friends pay | A "paid / pending" list, plus reminders | Is my share right? Will they pay me back? Am I the one who has to chase people? | **Action:** one person fronts the money and does all the maths. **Feedback:** the payer can't see the pending debts without chasing. **Trust:** splitting equally feels unfair to light eaters, and itemising feels petty. **Timing:** settling happens after the meal, when people's attention has gone. |

## 2. Conventional baseline (the bar to beat)
- The payer pays the restaurant with their own card.
- In the app: "Split a bill" → enter the total → pick friends → choose equal or custom amounts → optional tip % → send requests.
- Friends get a notification and pay with one tap. The payer sees a list of who paid and who is pending, with a "remind" button.
- A competent version also adds a receipt photo with OCR to pre-fill items, and rounding to the nearest unit.
- Metrics to beat: time from "bill arrives" to "everyone settled", the payer's out-of-pocket exposure in hours, the number of reminders sent, and disputes or corrections.

## 3. Concepts
| # | Move | Mechanism (trigger → system → user → state) |
|---|---|---|
| 1 | **Change timing + remove step** ("Table Tab") | Trigger: someone taps "Start a table" when they sit down. → The system creates a group tab and shows a join code, QR code or contact invites. Each member confirms a spending cap (e.g. "up to 400 kr"), with a held or pre-authorised amount that needs explicit consent and strong authentication. → When the bill comes, one person photographs it, and the tab's single-use virtual card (or the payer's card, reimbursed instantly from the holds) pays the restaurant. → State: each member is charged only their claimed share, holds are released, and the tab closes. **Nobody fronts the money.** |
| 2 | **Change input + borrow (multiplayer shared cart)** ("Claim your plate") | Trigger: the bill is photographed. → OCR turns the lines into items on a shared live list. → Each person taps the items they had on their own phone. Shared items ("2× wine") can be claimed by several people and are split automatically. Unclaimed items stay highlighted. → State: when everything is claimed, each person's share (plus pro-rata tip) is locked and requested or charged. |
| 3 | **Invert who acts first** ("Proposed split") | Trigger: the bill is photographed with a known group. → The system proposes a split based on that group's history ("you usually split equally; Maja usually doesn't drink: wine excluded for her?"). → The user accepts, or corrects only the exceptions. → State: requests go out. The corrections are saved as group preferences, and nothing is inferred about anyone without being shown to them. |
| 4 | **Change timing + make visible** ("Running balance, not per meal") | Trigger: the group has a recurring dinner circle. → Instead of settling each meal to the øre, the system keeps a visible running balance and suggests **who should pay next time** to bring balances back toward zero. → Users accept the suggestion, or settle up anytime. → State: fewer transfers, and balances stay visible to all members. |
| 5 | **Borrow (board-game "pass-and-play")** ("One phone, whole table") | Trigger: friends without the app. → One phone goes into "table mode", with large cards, one per person: "Who are you? Tap what you had." → Each friend taps their items on the same device, then gets a payment link (card or bank, no account needed). → State: shares are assigned. Non-users pay by link, and the host sees who has settled. |
| 6 | **Make the invisible visible** ("Fairness preview") | Trigger: before anyone confirms an equal split. → The system shows how far each person is from their itemised share ("equal split: Jonas overpays 85 kr"). → The group chooses equal, itemised, or "equal except…". → State: the chosen method is recorded and everyone has seen the same numbers. This tackles the awkwardness directly. |

Visual-only ideas I rejected because they change nothing about the mechanism: confetti on settle, a restyled amount keypad, and bill-splitting "avatars".

## 4. Access, discoverability, recovery
| # | Keyboard | Screen reader | Touch without precise gestures | Reduced motion | How users discover it | Undo / exit |
|---|---|---|---|---|---|---|
| 1 | All steps are standard buttons and fields; the join code can be typed | Tab state announced ("3 of 4 joined, 1,240 kr of 1,600 kr held") | Join by code, link or contact, never by phone-bumping only | No animated "pot filling" required; a static number shows the same thing | "Start a table" entry on the home screen and in the Split menu; contextual prompt when the app sees a restaurant-category payment | Leave the tab before the bill, which releases your hold; the host can cancel the tab; caps can't be exceeded without a new consent |
| 2 | Items are a list of checkboxes | Each item reads name, price, who claimed it | Large tap targets; no drag to assign; "split this item" is a button, not a pinch | Live updates without motion | Appears right after the bill photo | Un-claim any item until the split is locked; the host can unlock once with everyone notified |
| 3 | Accept / edit buttons | The proposal is read as a sentence plus a list of amounts | Buttons only | None needed | Shown as the default for known groups, with "Split differently" always visible | Edit before sending; history preferences can be viewed and deleted in settings |
| 4 | Standard list | Balance per person announced with sign ("you owe 120 kr") | Buttons only | None needed | Offered after the third split with the same group | Settle up to zero anytime; leave the circle after settling |
| 5 | Works with keyboard on the host device | Each person's card is a labelled region; screen-reader users can also join from their own phone via link | Big cards, single tap | None needed | "Friends not on the app?" prompt during the split | Any person can reset their own selections; the host can restart |
| 6 | Toggle between methods | Differences announced as numbers, not only colours | Buttons only | None needed | Shown inline on the equal-split screen | Switch methods until confirmed |

None of the concepts relies on a hidden gesture. A bump or NFC join (concept 1) is allowed only as an optional shortcut next to the code, link and contact options.

## 5. Prior art (by mechanism)
All of this is from memory, **not verified** (no web access). Treat it as leads to check, not as facts.
| # | Closest existing (unverified) | Difference |
|---|---|---|
| 1 | Shared or group accounts and cards in some neobanks; "group pay" or split-at-checkout in some POS and restaurant apps; pre-authorisation holds (hotels, fuel) | The combination is the bet: a pre-meal group tab with consented caps, funded by holds, settled by itemised claims, with no restaurant integration. Check whether a competitor already ships exactly this |
| 2 | Receipt-scan and itemised-claim features in bill-splitting apps (e.g. Splitwise-style tools, dedicated "tab" apps) | Likely the least novel. Only worth doing as part of concept 1 or with real-time multiplayer claiming |
| 3 | Smart defaults in expense apps | Group-specific learned preferences are less common; privacy design is the differentiator |
| 4 | Running group balances (Splitwise-style) | The "who should pay next" suggestion is the new part. Check for existing "take turns" features |
| 5 | Pass-and-play in board-game apps; payment links in most P2P apps | Applying pass-and-play to the item claiming |
| 6 | Little known to me | May be new as a mechanism; validate that it reduces awkwardness rather than creating it |

## 6. Prototype plan (riskiest interaction)
**Riskiest interaction:** concept 1's "commit before the bill". Will friends accept a hold or cap at the start of a social meal, or does it feel distrustful? If they won't, concept 1 collapses to concept 2.
- **Fidelity:** clickable prototype (Figma or similar) on participants' own phones, at a staged "dinner" with real friend groups. No real money. Holds are simulated, with the wording and the strong-authentication step mocked as they would really appear.
- **Tasks (same for the baseline):** (1) a group of 4 splits a 1,600 kr bill with one shared bottle of wine and one person who only had a starter; (2) one friend does not have the app.
- **Comparison:** the same groups also do the conventional baseline (section 2), in counterbalanced order.
- **Success criteria (set before testing):** at least 3 of 4 members join the tab without help; time from bill to fully settled is at least 50% shorter than the baseline; zero payer out-of-pocket exposure; correct shares in at least 95% of tasks; post-task "felt awkward" rating no worse than the baseline.
- **Abandonment criteria (set before testing):** more than 30% of participants decline or hesitate at the hold step, or "felt awkward / distrustful" is rated clearly worse than the baseline in most groups. If that happens, drop the pre-commit and ship concept 2 + 6 on top of the baseline.
- **Participants:** 6–8 friend groups of 3–5 people, mixed tech confidence, including at least one screen-reader user and one non-app user.
- **Status of all checks:** not run.

**Dependencies and risks to settle before building concept 1:** whether your licence allows pre-authorisation holds or virtual cards for groups; strong customer authentication for each member's consent (PSD2, if you operate in the EU/EEA); refund handling when a member disputes a claim; fees on holds. These are questions for your compliance and payments team. I haven't verified any of them.

**Next actions:** (1) confirm assumptions A1–A3; (2) verify the prior-art leads; (3) build the clickable prototype for concept 1 + 2 and run the test above; (4) decide on concept 1 vs concept 2 + 6 using the pre-set criteria.

---

# brand-identity-architect

# Brand Identity: AI bookkeeping app for freelancers (working name until chosen)

**Date:** 2026-12-24 · **Markets / languages:** Denmark (Danish), Germany (German), English as a secondary UI language

**Bottom line:** My lead name is **Bilago**. It is invented, it is built on "bilag" (Danish for a receipt or voucher) and sits close to German "Beleg", and it is easy to say in both languages. Backups are **Klarbon** and **Kvit**. **Klarbon** has the best meaning in both languages, but it sits near **Klarna** in fintech, which is a real collision risk. **Kvit** is a lovely double meaning ("square / even") but I recall a Swiss service called "Quitt". **None of these is cleared:** I had no web access, so domains, handles and trademark registers are **not checked**. Everything below on availability is a task for you, not a result.

**Questions that would change the result (answer when you can, I've assumed otherwise):**
1. In Germany, should the app address users with **du** or **Sie**? (I've assumed **du** in the app and **Sie** in formal or legal text.)
2. What is the real proof behind "AI"? For example: auto-categorising receipts, VAT (moms / USt) pre-fill, bank sync. The promise below is only as strong as that.
3. Does it handle tax filing, or only bookkeeping? In Germany, tax advice is a regulated profession, so the brand must not imply that the app is a *Steuerberater*.

## 1. Strategy
- **Audience:** solo freelancers and sole traders in DK (*selvstændige*, enkeltmandsvirksomhed) and DE (*Freiberufler*, *Selbstständige*, *Kleinunternehmer*). Typically designers, developers, consultants and translators, who do their bookkeeping in the evening or at quarter-end and dread the VAT deadline.
- **Promise:** "Snap the receipt, and your books are done. You stay ready for VAT and year-end, without an evening lost to bookkeeping."
- **Proof (must exist before launch, otherwise drop the claim):** auto-matching of receipts to bank transactions; VAT and USt figures pre-calculated per period; for Denmark, compliance with the digital bookkeeping requirements (I understand Denmark's newer bookkeeping law requires registered digital bookkeeping systems for many businesses: **assumed, verify with Erhvervsstyrelsen**); for Germany, GoBD-compliant record keeping (**assumed requirement, verify**); an export your accountant or *Steuerberater* can use.

**Personality:**
| Is | Is not |
|---|---|
| Calm | Sleepy or vague |
| Precise | Pedantic or jargon-heavy |
| Light-handed | Jokey about money or tax |
| Trustworthy | Corporate or bank-like |
| Nordic-plain | Cliché "hygge" decoration |

- **Positioning:** For freelancers in Denmark and Germany who would rather do their work than their books, **Bilago** is the bookkeeping app that turns receipts and bank transactions into VAT-ready books automatically, because AI matches every receipt to its transaction and flags only what needs a human decision.
- **Associations to avoid:** "AI replaces your accountant", tax evasion or "tax hacks", Klarna-style consumer credit, crypto, "boring bank".

## 2. Names
**Generated before any screening (24 candidates, 5 territories):**
- **Descriptive:** Freelance Ledger, Nordbuch, Bogført, Belegfertig, Momsklar, BuchKlar
- **Suggestive:** Klarbon, Kvit, Quitt, Saldo, Feierabend, Fyraften, Afstemt, Stimmt
- **Invented:** Bilago, Belegra, Kvitly, Saldi, Bonora
- **Metaphor:** Fyrtårn (lighthouse), Anker, Tidevand
- **Founder / place:** Svendborg Books, Øresund

**Shortlist screening.** Pronunciation and meaning are my own language knowledge. **They need native-speaker checks in DA and DE.**
| Candidate | Territory | Pronounce / spell | Meaning in target languages | Domain / handles | Similar brands | Register search (scope, date) |
|---|---|---|---|---|---|---|
| **Bilago** (lead) | Invented | "bi-LAH-go" in both languages; spelled as heard; no special characters | DA: echoes *bilag* (receipt, voucher). DE: no meaning, loosely evokes *Bilanz* (balance sheet). No negative meaning known to me | **Not run** | None known to me. **Not run** | **Not run.** To do: EUIPO + DKPTO + DPMA + WIPO Global Brand Database, classes 9, 36, 42 (and 35 for bookkeeping services), exact + similar (Bilango, Bilagi, Belago) |
| **Klarbon** | Suggestive | "KLAR-bon"; easy in both | DA: *klar* = ready or clear, *bon* = receipt. DE: *klar* = clear, *Bon* = receipt. "Clear receipt" in both languages | **Not run** | **Phonetic and visual proximity to Klarna (fintech, strong in DE).** Flag for legal review | **Not run** (same scope as above, plus a similarity search against "Klarna") |
| **Kvit** | Suggestive | DA natural; Germans would read it "kfit", and the German form is "quitt", so the spelling splits across markets | DA *kvit* = quits or even; DE *quitt* = even ("wir sind quitt"); also near *kvittering* / *Quittung* (receipt) | **Not run** | I recall a Swiss service called "Quitt" (domestic staff payroll): **unverified**. Short words are usually taken | **Not run** |
| **Saldo** | Suggestive | Easy everywhere | "Balance" in DA and DE | **Not run** | Generic word used by many finance products: weak distinctiveness, likely hard to register | Not run. **Dropped** for weak distinctiveness |
| Fyraften / Feierabend | Suggestive | Different spellings per market; ø-free but not shared | "End of the working day": a great emotional promise | Not run | Common words, widely used | **Dropped**: no single name works in both markets |

Also dropped: Bogført and Øresund (ø and æ are hard for German users to type and say), Fyrtårn (å), Stimmt (a common word, hard to own), and Freelance Ledger (generic).

**Known competitors to stay distinct from** (from memory, unverified): Billy and Dinero (DK); sevDesk, Lexoffice, Accountable and Kontist (DE); SumUp invoicing (formerly Debitoor). None of the shortlisted names copies these. Klarbon's only real risk is Klarna.

Note: **screening only, not legal clearance.** Have a trademark lawyer clear the final name (the `intellectual-property-investigator` skill can help with deeper research).

**What you need to do to finish screening:** check bilago.com / .dk / .de / .app and the handles on Instagram, LinkedIn and X; search EUIPO eSearch, DKPTO, DPMA and WIPO GBD with the scope above, and record the date; ask 2–3 native speakers per market to hear the name once and write it down.

## 3. Visual territories
| Territory | Mood | Type | Color | Shape | Imagery |
|---|---|---|---|---|---|
| **A. "Clean ledger"** (recommended) | Calm, paper-like, quietly precise | A humanist sans for display (e.g. Inter Display or similar); tabular figures for amounts | Warm paper off-white, deep ink navy, one confident green for "done" | Ruled lines, a stacked-receipt motif, rounded rectangles | Real desks, real receipts, hands; no stock "business people" |
| **B. "Nordic light"** | Airy, seasonal, coastal | A geometric sans with soft corners | Pale sky, sand, signal orange accent | Horizon line, circles, soft shadows | Light-filled workspaces, landscapes, calm |
| **C. "Stamp & tick"** | Confident, playful, tactile | Bold grotesque display with a mono UI font for numbers | High-contrast black and white plus one bright stamp colour (amber) | Rubber-stamp marks, ticks, perforated edges | Illustrated stamps and receipts instead of photos |

These are genuinely different: A feels like trusted precision, B like relief and calm, and C like playful confidence. I would only build A or C for a money product. B risks looking like a travel app.

## 4. Identity system (territory A, with Bilago)
- **Logo:** *full* = wordmark "bilago" in lowercase with a receipt-tick symbol; *compact* = the symbol plus "b"; *icon* = the receipt-tick on ink. Minimum sizes: wordmark 80 px or 20 mm wide; icon 16 px (favicon) and 1024 px app-icon master, with the symbol simplified to a single tick at 16 px. Clear space = the height of the "b" on all sides. One-colour versions in ink and in white, for light and dark backgrounds. These are specifications only: **no logo artwork has been drawn yet.**

**Colour roles.** Contrast is calculated with the WCAG 2.x relative-luminance formula (computed here with a Python script).
| Role | Hex | Contrast pairs (ratio) |
|---|---|---|
| Ink (text, primary) | #14213D | on Paper 15.05:1 ✔ text |
| Paper (background) | #FAF8F3 | Paper on Ink 15.05:1 ✔ (dark mode) |
| Done green (buttons, links, success) | #1F7A5A | on Paper 4.96:1 ✔ text; white on green 5.26:1 ✔ button labels |
| Mint (accent, dark-mode highlights) | #7FD8B0 | on Paper 1.60:1 ✘ **never use as text on light**; on Ink 9.40:1 ✔ dark-mode text and accents |
| Amber (deadline warnings) | #E0A100 | on Paper 2.14:1 ✘ **fails, even for UI (needs 3:1)**; use only as a background with Ink text (7.05:1 ✔) |
| Error red | #B3261E | on Paper 6.16:1 ✔ |
| Muted grey (secondary text) | #5B6472 | on Paper 5.64:1 ✔ |

Status is never carried by colour alone: always pair it with an icon and a label ("Mangler bilag" / "Beleg fehlt").

- **Type roles:** Display: Inter Display, fallback system-ui, sans-serif. Body and UI: Inter, fallback system-ui, -apple-system, "Segoe UI", Roboto, sans-serif. Amounts: Inter with tabular figures (`font-variant-numeric: tabular-nums`). Inter is my suggestion, not a requirement: it's open-source (OFL), and it covers æ, ø, å, ä, ö, ü and ß. Confirm whether you want a different font before anything is built.

- **Do / don't:**
  - Do: put green on actions and completion only; use Ink for all body text; use tabular figures for money; write amounts in local format (DA 1.234,50 kr, DE 1.234,50 €).
  - Don't: use mint or amber text on light backgrounds; use gradients on the logo; show robots or "AI sparkle" icons as the main symbol; stretch or recolour the logo outside the roles above.

## 5. Voice
| Principle | On-brand example | Off-brand example |
|---|---|---|
| Say what's done, then what's needed | "12 receipts matched. 2 need you." | "Our powerful AI engine has processed your financial data!" |
| Plain words, no tax jargon unless needed | "VAT for Q4 is ready to check: 8,420 kr." | "Your output VAT liability computation has been finalised." |
| Calm about deadlines | "VAT is due 1 March. You're 2 receipts away from ready." | "⚠️ DON'T MISS YOUR DEADLINE OR FACE PENALTIES!" |
| Honest about limits | "We prepare the numbers. Your accountant or Steuerberater signs off." | "Never need an accountant again." |

**Situations:**
- **Error message:** On-brand (DA): "Vi kunne ikke læse bilaget. Prøv et nyt billede i bedre lys, eller indtast beløbet selv." On-brand (DE): "Wir konnten den Beleg nicht lesen. Mach ein neues Foto bei besserem Licht oder gib den Betrag selbst ein." Off-brand: "Error 422: OCR failure."
- **Onboarding:** On-brand: "Connect your bank, snap your first receipt, done. That's the whole setup." Off-brand: "Welcome to the future of AI-powered financial management!"
- **Announcement:** On-brand: "New: receipts from your email now match themselves. Forward them to your Bilago address." Off-brand: "We're thrilled to announce a game-changing revolution in bookkeeping!"

**Words to use:** receipt / bilag / Beleg, matched, ready, check, due.
**Words to avoid:** revolutionary, effortless (unless proven), "AI magic", "tax-free", "guaranteed", and anything that sounds like tax advice in Germany.

**Translations:** the Danish and German lines above are my drafts. Have a native speaker review them before any public use.

## Check status
| Check | Status |
|---|---|
| Strategy, positioning | Done (assumptions listed) |
| Name generation before screening | Done (24 candidates) |
| Pronunciation and meaning (DA, DE) | Passed on my own language knowledge; native-speaker check **not run** |
| Domains and handles | **Not run** (no web access) |
| Similar brands | Partial, from memory; **not verified** |
| Trademark register search (EUIPO, DKPTO, DPMA, WIPO; classes 9, 35, 36, 42) | **Not run**. Scope defined above |
| Colour contrast | **Passed**, calculated (ratios above) |
| Works small and in one colour | Specified, not drawn: **not run** |

**Next actions:** (1) answer the 3 questions at the top; (2) run the domain and register searches for Bilago, Klarbon and Kvit, and record the date; (3) native-speaker hearing test in DA and DE; (4) a trademark lawyer clears the winner; (5) then the logo artwork in territory A.
