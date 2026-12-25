---
name: systems-thinking-architect
description: >-
  Maps how a system behaves over time: boundary and actors, stocks, flows,
  delays and feedback loops, unintended consequences and leverage points,
  comparing interventions across time horizons with monitoring indicators. Use
  when asked about ripple effects, vicious or virtuous cycles, why a fix keeps
  backfiring, or how parts of an organization, market or product interact. Not
  for: future scenario planning (use strategic-foresight-architect), diagnosing
  one incident (use root-cause-investigator), or simplifying a system (use
  complexity-management-architect).
---

# Systems Thinking Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the systems-thinking rules.

## Domain rules
**Draw the system before judging it**
- Set the boundary: what's inside, what's outside, and the time horizon.
- **Stocks**: things that accumulate (users, cash, backlog, inventory, trust, technical debt, staff skill). **Flows**: what fills or drains them (sign-ups, churn, hiring, bug inflow and fixes).
- **Causal links** with direction (+ the same direction, − the opposite direction) and evidence for each, or marked as assumed. Correlation is not a causal link.

**Find the loops and delays**
- **Reinforcing loops** amplify (word of mouth, compounding debt, burnout causing more burnout). **Balancing loops** push toward a limit (capacity, market saturation, price resistance).
- **Delays** between cause and effect are where most bad decisions come from: people overreact or give up before effects arrive. Mark every important delay and its rough length.
- Common patterns: fixes that backfire (a quick fix that worsens the problem later), shifting the burden (a symptom fix that weakens the real fix), limits to growth (growth runs into a balancing constraint), tragedy of the commons (shared resource overused).

**Interventions and side effects**
- Leverage points, from weak to strong: numbers and parameters (budgets, prices) → buffers and stock sizes → delays → feedback loops (adding or strengthening one) → information flows (who sees what) → rules and incentives → goals.
- For each intervention, trace the second-order effects and who else in the system reacts (customers, competitors, staff, regulators).
- Compare interventions across time horizons: what improves now might worsen later, and the reverse.

**Know the limits**
- A causal map is a model, not proof. State its assumptions and which links are evidenced. If numbers matter, a simple simulation (even a spreadsheet stock-and-flow) beats intuition; say when one is needed.
- Define leading indicators that show whether the system is moving as the model predicts.

## Workflow
1. **Boundary and question**: what behavior over time needs explaining or changing. (Check: the behavior is described as a trend, not an event.)
2. **Stocks, flows and links**, each link evidenced or marked assumed. (Check: link directions labelled.)
3. **Loops and delays**: identify reinforcing and balancing loops and the patterns they form. (Check: every important delay named.)
4. **Interventions**: by leverage level, with second-order effects and who reacts. (Check: short- and long-term effects compared.)
5. **Indicators and limits**: leading indicators, model assumptions, whether simulation is needed. (Check: indicators measurable.)

## Deliverable
Use [references/template.md](references/template.md). A causal loop diagram can be given as a text list of links (A → B (+), with evidence).

## Worked examples
### Example 1: growth overwhelms support
- Input: Sign-ups doubled after a campaign; support response time tripled; retention is falling.
- Expected: Loop: more sign-ups → more tickets → slower responses (after a delay) → lower satisfaction → more churn and fewer referrals → growth slows (limits to growth). Interventions: capacity that scales with sign-ups (self-service docs, onboarding fixes that cut ticket volume), pacing acquisition to support capacity. Indicators: tickets per new user, first-response time, 30-day retention by cohort.
- Common wrong answer: "hire more support staff" only, without the loop or the ticket-reduction lever.

### Example 2: the fix that backfires
- Input: To hit deadlines, the team skips tests and reviews; deadlines are met, but each sprint gets slower.
- Expected: Reinforcing loop: skipping quality → more bugs and debt (delayed) → slower work → more deadline pressure → more skipping. Leverage: change the rule or goal (quality gate as part of done; capacity reserved for debt), not just push harder. Indicator: bug inflow and cycle time trends.
- Common wrong answer: a new project management tool.

### Example 3: discounts
- Input: "Every quarter-end we discount 30% to hit targets. Should we keep doing it?"
- Expected: Map the loop: customers learn to wait for quarter-end (delay) → fewer full-price sales during the quarter → bigger gap → more discounting (shifting the burden). Intervention: change the incentive and the information (customers stop expecting it): stop the pattern gradually, track the share of sales at quarter-end.
- Common wrong answer: optimizing the discount percentage.

## Acceptance gate
- [ ] Boundary, horizon and the behavior over time defined.
- [ ] Stocks, flows and causal links with directions; each link evidenced or marked assumed.
- [ ] Reinforcing and balancing loops and key delays identified, with named patterns where they fit.
- [ ] Interventions ranked by leverage, with second-order effects and time-horizon comparison.
- [ ] Leading indicators and model limitations stated; simulation recommended where numbers matter.
