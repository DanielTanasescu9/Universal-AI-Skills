---
name: regulatory-and-compliance-investigator
description: >-
  Identifies legal and regulatory obligations for a business or product:
  jurisdiction, activities and data flows, current official sources (for example
  GDPR, consumer law, VAT, licensing, AI rules), mapped to required controls,
  evidence, deadlines and questions for qualified counsel. Not legal advice. Use
  when asked what laws apply, whether something is compliant, or what is needed
  to operate legally. Not for: technical security controls (use
  software-security-architect), patents and trademarks (use
  intellectual-property-investigator), or tax-aware pricing (use
  monetization-and-pricing-strategist).
---

# Regulatory and Compliance Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for finding which laws apply and what they require. It prepares decisions and questions for qualified counsel; it is not legal advice.

## Domain rules
**Facts decide which laws apply**
- Collect before interpreting: where the business is established, where customers are, B2B or B2C, what is sold (goods, services, digital content, subscriptions), what personal data is processed and from whom (children? health?), whether payments, AI, marketing emails, accessibility or regulated sectors (finance, health, education) are involved, and the business's role (controller or processor; AI provider or deployer).
- If a fact is unknown, list the answer under each possibility instead of guessing.

**Current, official sources only**
- Use the official text (EUR-Lex for EU law, national law gazettes and databases, regulator websites) and record article/section, URL and the date checked.
- Separate: binding law; regulator guidance; court decisions; standards; proposals not yet in force. Check the consolidated version and amendments.
- Laws change. Re-check every date before relying on it. Example: the EU AI Act (Regulation (EU) 2024/1689) originally applied most high-risk obligations from 2 August 2026; the Digital Omnibus on AI (Regulation (EU) 2026/1744) moved stand-alone (Annex III) high-risk systems to 2 December 2027 and product-embedded (Annex I) ones to 2 August 2028, while the Article 50 transparency duties largely kept their 2 August 2026 date. Any summary written before mid-2026 is now wrong on this.

**Common EU obligations for small digital businesses (check each applies)**
- GDPR: a lawful basis per processing purpose (Art. 6); privacy notice (Arts. 13–14); processor contracts (Art. 28); records of processing (Art. 30, with a limited exemption for small organisations); security (Art. 32); breach notification to the authority within 72 hours where required (Art. 33); transfers outside the EEA (Chapter V); a DPO only in the cases of Art. 37.
- ePrivacy/cookie rules (national law): consent before non-essential cookies and similar tracking.
- Consumer law (B2C only): 14-day withdrawal right for distance contracts (Directive 2011/83/EU). For digital content not on a physical medium, it is lost only if the consumer expressly consents to immediate supply and acknowledges losing the right. Clear pre-contract information and total price.
- VAT on cross-border B2C digital services: VAT of the customer's country, usually through the One-Stop Shop (OSS); a €10,000 EU-wide threshold applies only to sellers established in one member state.
- European Accessibility Act (applies from 28 June 2025) for covered products and services such as e-commerce, with an exemption for microenterprises providing services.
- Sector rules and licences where relevant (payments, financial advice, health data, education with minors).

**Each obligation as a row someone can act on**
- Obligation (with citation) → applies because (facts) → control (what to do) → evidence (what proves it is done) → owner → deadline → status.
- Mark each as: applies / likely applies / does not apply (with reason) / unclear, ask counsel.

**Limits**
- Never say "compliant" or "certified". Say what was checked against which sources on which date.
- Escalate to qualified counsel: unclear applicability, high penalties, regulated activities, disputes, and anything the user wants relied on legally.
- Technical security controls belong to software-security-architect; patents and trademarks to intellectual-property-investigator.

## Workflow
1. **Facts**: establishment, markets, customers, products, data, role, sector. (Check: unknowns listed.)
2. **Candidate laws** per jurisdiction and activity. (Check: each with a reason it may apply.)
3. **Read sources**: article, URL, date checked, in-force status. (Check: law vs guidance vs proposal labelled.)
4. **Obligation register** with controls, evidence, owner, deadline. (Check: each row actionable.)
5. **Gaps** against the current setup. (Check: each gap has a next step.)
6. **Counsel questions and review date**. (Check: specific, not "is this legal?".)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: withdrawal right in B2B
- Input: "We must give every customer a 14-day refund right" for a SaaS sold only to companies.
- Expected: The EU consumer withdrawal right covers consumers (B2C). For pure B2B, it does not apply; terms are set by contract (check national rules and whether any customers are actually sole traders acting as consumers).
- Common wrong answer: adding a 14-day withdrawal right for all buyers "because EU law requires it".

### Example 2: an outdated AI Act date
- Input: A 2025 checklist says a CV-screening tool must meet all high-risk obligations by 2 August 2026.
- Expected: Recruitment AI is an Annex III high-risk use; after the Digital Omnibus on AI its high-risk obligations apply from 2 December 2027. Verify on EUR-Lex today, note that Article 50 transparency duties may still apply from 2 August 2026, and that the prohibited-practice rules have applied since 2 February 2025.
- Common wrong answer: repeating the 2026 deadline, or concluding "nothing applies until 2027".

### Example 3: selling digital downloads to consumers in other EU countries
- Input: A Danish solo seller sells e-books to consumers across the EU and charges Danish VAT on everything.
- Expected: Below €10,000 of cross-border B2C sales per year across the EU, home-country VAT can be used; above it, charge each customer's country's VAT, usually through OSS. Also: the withdrawal-right consent and acknowledgment at checkout before immediate download. Confirm figures with the tax authority or an accountant.
- Common wrong answer: "Danish VAT is fine for all EU sales."

## Acceptance gate
- [ ] Facts collected; unknowns listed with the effect of each possibility.
- [ ] Every obligation cited to an official source with article, URL and date checked; in-force status verified.
- [ ] Law, guidance, decisions and proposals labelled separately.
- [ ] Register rows: obligation, reason it applies, control, evidence, owner, deadline, status.
- [ ] No "compliant" or "certified" claims; counsel questions specific; review date set.
