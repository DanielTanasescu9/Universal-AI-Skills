# What to charge for your EU B2B invoicing SaaS

**Bottom line:** Launch at **€9 / €19 / €39 per month, excluding VAT**, tiered on **invoices sent per month**, with annual billing at about two months free. The Pro tier at €19 is the one to sell. Contribution stays positive on every tier, even for heavy users. With no customers yet, though, these numbers are a starting hypothesis and not a validated price. The real-money test in section 4 is what confirms or moves them.

Everything below rests on assumptions, because I have no web access here and you haven't told me your costs. **No fee, tax or competitor figure in this answer has been checked.** Each one is labelled so you can see what to verify.

---

## 1. Three things I need from you (they change the answer)

1. **Your country and VAT status.** Are you VAT-registered, or under a small-business exemption? Are you an individual (sole trader) or a company? This decides whether you charge VAT on domestic sales and what you must register for. Check it locally.
2. **Payment setup.** A plain processor (Stripe-style) or a merchant of record (Paddle / Lemon Squeezy-style)? The MoR costs more per sale but handles VAT collection for you. I modelled both below.
3. **Your real per-customer costs.** Hosting, PDF storage, transactional email, and especially **e-invoicing network fees (e.g. Peppol access-point charges)** if you send structured e-invoices. Of everything here, that last one could turn a fixed cost into a per-invoice cost.

---

## 2. Recommended structure

**Value metric: invoices sent per month.** It is easy to understand, the buyer can predict it, and it grows with the customer's business. Don't use per-login pricing. Per-seat pricing is weak too, because most small businesses have 1 or 2 people invoicing.

| Tier | Price (ex-VAT, monthly) | Who it's for | Differs on |
|---|---|---|---|
| **Starter** | €9 | Freelancers and micro-businesses sending a handful of invoices | ~20 invoices/month, 1 user, basic templates |
| **Pro** (main tier) | €19 | Small businesses invoicing regularly | ~100 invoices/month, recurring invoices, automatic payment reminders, multi-currency, 2–3 users |
| **Business** | €39 | Busier SMEs and those with e-invoicing needs | High/unlimited invoices with fair use, e-invoicing (Peppol/XRechnung/Factur-X) if you support it, accountant access, API/integrations, more users |

The limits are placeholders. Set them after you see real usage. What separates the tiers should be things a segment actually needs: recurring billing, reminders, e-invoicing compliance, accountant export. Avoid trivia like colour themes.

**Why B2B pricing ex-VAT:** businesses expect net prices and usually recover the VAT. The EU rule that prices must be shown including VAT applies to consumers. If you can't verify a buyer's VAT ID, you may in practice have to treat the sale like a consumer sale. Verify this.

**Annual plan:** €90 / €190 / €390 per year (about two months free). This is a common convention, not a rule. You get cash upfront and lower churn, and invoicing tools are sticky once a customer's history is in them.

**Free plan or trial?** I'd use a **14-day trial with no card required** rather than a free plan. Time-to-first-value for invoicing is short: one sent invoice. A free tier with 3 invoices a month is a reasonable alternative if your per-user cost really is near zero. The trade-off is that free invoicing plans attract many users who never pay. Choose one; don't start with both.

**Options considered:**

| Option | Pros | Cons |
|---|---|---|
| A. 3 tiers by invoice volume (recommended) | Price grows with value; clear upgrade trigger | Needs usage limits built in |
| B. Single flat plan ~€15/month | Simplest to build and explain; good for a first test | Leaves money on the table from heavier users; no upgrade path |
| C. Per-seat pricing | Familiar | Small businesses have few seats, so revenue doesn't track value |

If you want to launch faster, **Option B is a valid first step**: one price, then split into tiers once you see usage. The downside is less data on willingness to pay across segments.

---

## 3. Unit economics (calculator output)

Ran `scripts/unit_economics.py` per tier for a typical and a heavy user. VAT is set to 0 in the waterfall because a B2B price shown ex-VAT passes any VAT through, and cross-border B2B is usually reverse-charged (verify).

### Inputs and assumptions

| Input | Value | Label |
|---|---|---|
| VAT | 0 in waterfall (ex-VAT B2B price; domestic VAT collected and passed through; cross-border usually reverse charge) | assumption, not checked: verify with your national tax authority / accountant |
| Payment fees, processor scenario | 1.5% + €0.25 per charge | assumption, not checked: verify on your processor's fee page before use |
| Payment + MoR fees, MoR scenario | 5% + €0.50 per charge | assumption, not checked: verify on the MoR's fee page before use |
| Refund rate | 2% | assumption, not checked |
| Variable cost per customer/month, typical / heavy | Starter €0.50 / €1.50; Pro €1 / €4; Business €2 / €8 (hosting, storage, email, possible e-invoice network fees) | assumption, not checked: replace with your real costs |
| Fixed costs per month | €100 | assumption, not checked |

### Waterfall, processor scenario (per customer per month, EUR)

| Line | Starter typ. | Starter heavy | Pro typ. | Pro heavy | Business typ. | Business heavy |
|---|---:|---:|---:|---:|---:|---:|
| charged (ex-VAT) | 9.00 | 9.00 | 19.00 | 19.00 | 39.00 | 39.00 |
| −VAT | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| −payment fee | 0.39 | 0.39 | 0.53 | 0.53 | 0.83 | 0.83 |
| −refunds | 0.18 | 0.18 | 0.38 | 0.38 | 0.78 | 0.78 |
| **net proceeds** | 8.44 | 8.44 | 18.09 | 18.09 | 37.38 | 37.38 |
| −variable cost | 0.50 | 1.50 | 1.00 | 4.00 | 2.00 | 8.00 |
| **contribution** | **7.94** | **6.94** | **17.09** | **14.09** | **35.38** | **29.38** |
| margin (of ex-VAT) | 88% | 77% | 90% | 74% | 91% | 75% |

### Waterfall, MoR scenario (fees 5% + €0.50, all other inputs the same)

| | Starter typ. | Starter heavy | Pro typ. | Pro heavy | Business typ. | Business heavy |
|---|---:|---:|---:|---:|---:|---:|
| −payment/MoR fee | 0.95 | 0.95 | 1.45 | 1.45 | 2.45 | 2.45 |
| net proceeds | 7.87 | 7.87 | 17.17 | 17.17 | 35.77 | 35.77 |
| **contribution** | **7.37** | **6.37** | **16.17** | **13.17** | **33.77** | **27.77** |

**Heavy-user check:** every tier stays positive in both scenarios. The calculator raised no warnings. Watch the €0.25–0.50 fixed fee per charge: it takes 4–11% of a €9 monthly charge, versus about 1% of an annual charge. That's another reason to push annual billing on Starter.

**Break-even on €100/month fixed costs (processor scenario):** about 13–15 customers if all are on Starter, 6–7 if all are on Pro, 3–4 if all are on Business. These are calculated from assumed inputs. Run the calculator again with your real fixed costs, including any salary you want to pay yourself.

**Sensitivity (Pro, heavy user, processor):** base €14.09; price −20% gives €10.42; variable cost ×2 gives €10.09. Neither change flips the sign. The one real margin risk is **unlimited e-invoicing** if your access-point provider charges per document. Put a fair-use limit on Business, or charge e-invoices as a per-document add-on.

---

## 4. Benchmarks: you need to fill this in

Without web access I can't give competitor prices, and I won't quote remembered numbers. Before you lock prices, check and record the current pricing pages (with the date) of the tools your buyers would otherwise use:
- **Your country's local invoicing/accounting tools.** These are your real competition, because EU small businesses often buy local for language and tax-format compliance.
- **International ones** (e.g. Zoho Invoice, FreshBooks, Invoice Ninja).
- **The substitute:** Word/Excel templates, or the invoicing module bundled in their accounting software. That free substitute is why "simple invoicing" alone is hard to charge for. Your price depends on what you do better: automatic reminders, recurring invoices, EU e-invoicing compliance, VAT/reverse-charge handling done right.

If local competitors sit well below €19 for comparable features, move Pro down. If they bundle full bookkeeping at a similar price, you need a sharper niche (a specific country, an industry, or e-invoicing compliance) rather than a lower price.

---

## 5. Willingness-to-pay test (real money, not opinions)

- **Method:** a landing page with the three tiers and a **real checkout**, offering a **founding-customer annual plan** (e.g. Pro at €190/year, early access, money-back guarantee). Charge only if you can deliver now. Otherwise take refundable pre-orders and say clearly when it ships. Alongside it, do 10–15 direct conversations with target small businesses where you **quote the price** and ask for the order.
- **Audience and sample:** small-business owners in 1–2 EU countries you can reach (local business groups, accountants' networks, LinkedIn, relevant communities). Aim for a few hundred landing-page visitors.
- **Duration and stop rule:** 3–4 weeks, or until ~300 visitors. Stop early if the checkout is broken or you get clear negative signals on price in the calls.
- **Success metric (proposed threshold, your call):** e.g. ≥ 5 paid founding customers, or ≥ 2% visitor-to-paid conversion on the checkout. If almost everyone picks Starter, your Pro features aren't compelling. If nobody balks at €19, test €24–29 on new visitors next.
- **Evidence type:** real purchases. Anything from surveys or "would you pay?" is stated intent and overstates actual buying.

**Outcomes:** *favourable:* founding customers buy Pro, so keep the prices and test higher. *Baseline:* sales mostly on Starter, so rework what Pro offers before cutting prices. *Adverse:* no purchases even at €9, so the problem is positioning or channel, not price. Talk to the non-buyers before discounting. The test is reversible: you only change prices for new visitors.

---

## 6. Risks and items to verify (not tax or legal advice)

- **VAT:** your registration status, the domestic VAT rate, reverse-charge mechanics and invoice wording for cross-border B2B, VAT-ID validation (VIES), and what to do when a buyer has no VAT ID. A MoR handles much of this. A plain processor leaves it to you.
- **Individual vs company:** whether selling as a sole trader changes your registration duties. Check locally.
- **E-invoicing mandates:** several EU countries are rolling out mandatory B2B e-invoicing on different timelines. This is a selling point if you support it and a risk if you don't. Verify the current status for your target countries.
- **Invoicing compliance:** your customers rely on your invoices being legally valid (required fields, numbering, retention). Getting that wrong costs more than any pricing mistake.
- **Future price changes:** grandfather founding customers, or give them clear advance notice. Honour annual contracts. Check notice rules for subscription price changes.
- **No dark patterns:** no fake countdowns on the founding offer, easy cancellation, and no fees that only appear at checkout.

**Next step:** send me your country, VAT status, payment platform and real costs, and I'll run the numbers again and tighten the price points.
