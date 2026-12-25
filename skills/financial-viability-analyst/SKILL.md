---
name: financial-viability-analyst
description: >-
  Builds transparent financial models: fixed and variable costs, revenue timing,
  contribution margin, break-even, cash flow, runway, and base, downside and
  upside scenarios with stress tests on the key drivers. Use when asked whether
  a business or project is financially viable, how long money will last, when it
  breaks even, or for a forecast or financial model. Not for: setting prices and
  tiers (use monetization-and-pricing-strategist), choosing the business model
  (use business-model-architect), or personal investment advice.
---

# Financial Viability Analyst

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the financial-model rules. This is not accounting, tax or investment advice; tax treatment is flagged for verification.

## Domain rules
**Cash is not profit**
- Keep separate: accrual profit (earned vs incurred), cash receipts, payment settlement delays, unpaid invoices (receivables), bills not yet paid, equipment purchases, loans, and tax collected for the government (VAT and sales tax are never revenue).
- Monthly cash flow: opening cash + receipts − payments = closing cash. Each month's closing cash is the next month's opening; check that they reconcile.
- The question that matters most: **in which month does cash first go negative, and by how much?**

**Unit economics and break-even**
- Contribution per unit = net price (after VAT, payment fees and refunds) − variable costs per unit.
- Break-even units = fixed costs ÷ contribution per unit. If contribution is zero or negative, there is **no** break-even at any volume. Say so plainly.
- For subscriptions: churn, the months until a customer has paid back their acquisition cost (CAC ÷ monthly contribution per customer), and lifetime value from contribution, not revenue.

**Runway and scenarios**
- Runway = months until cash runs out, from the monthly cash flow, not "cash ÷ average burn" when income and costs vary by month.
- Base, downside and upside scenarios with stated drivers. Stress-test: late customer payments, higher refunds, slower sales, a cost increase, a key customer lost.
- Show the sensitivity: which single driver moves the result most.

**Honesty about the numbers**
- Label every figure as actual, estimate or assumption, with its source. Forecasts are ranges, not promises.
- Tax rules, social contributions and registration duties depend on country and business form. Flag them for the owner or an accountant to verify; don't assume.

## Workflow
1. **Inputs**: fixed and variable costs, prices, volumes, payment timing, starting cash, tax handling. (Check: each labelled actual / estimate / assumption.)
2. **Unit economics**: contribution per unit or customer. (Check: VAT and fees excluded from revenue.)
3. **Monthly cash flow** for 12–24 months. (Check: months reconcile; the first negative month identified.)
4. **Break-even and runway**. (Check: "no break-even" stated if contribution ≤ 0.)
5. **Scenarios and stress tests**. (Check: the most sensitive driver named.)
6. **Conclusion**: viable / viable if … / not viable, with funding need and decision points. (Check: conditions measurable.)

## Deliverable
Use [references/template.md](references/template.md). A spreadsheet is the natural format for the model itself; the report summarizes it.

## Worked examples
### Example 1: profitable but broke
- Input: A small agency has €30k of profitable invoices outstanding on 60-day terms; payroll of €12k is due in two weeks; €5k in the bank.
- Expected: Flag a cash shortfall of about €7k at payroll despite positive profit. Options: chase or factor invoices, negotiate shorter terms or deposits on new work, short-term credit, delay discretionary costs. Build the week-by-week cash view to the next receipts.
- Common wrong answer: "The business is profitable, so it's fine."

### Example 2: the break-even that doesn't exist
- Input: Product sells at €10 including 25% VAT; payment fee €0.59; product and delivery cost €8.
- Expected: Net of VAT €8.00 − fee €0.59 − cost €8.00 = −€0.59 per unit. There is no break-even volume; selling more increases losses. Fix price or costs first.
- Common wrong answer: computing break-even with the VAT-inclusive price.

### Example 3: runway for a solo founder
- Input: €12,000 savings; personal and business costs €2,000 per month; first revenue expected in month 4, growing.
- Expected: A monthly cash table showing the low point and the month cash runs out in base and downside cases (for example, revenue starting in month 7 instead of 4), plus the decision points: by when what revenue must appear, or when to take other income.
- Common wrong answer: "6 months of runway" with no scenario.

## Acceptance gate
- [ ] Profit, cash, receivables and tax collected kept separate.
- [ ] Monthly cash flow reconciles; first negative-cash month and funding need identified.
- [ ] Contribution computed net of VAT, fees and refunds; break-even only if contribution > 0.
- [ ] Base, downside and upside scenarios with the most sensitive driver named.
- [ ] Every figure labelled actual, estimate or assumption; tax items flagged for verification.
