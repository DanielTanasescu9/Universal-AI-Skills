# regulatory-and-compliance-investigator

# Regulatory Review: Homework and grades tracker with an AI study-tips chatbot for children (paid monthly subscription, EU-wide, sole trader in Denmark)

**Date checked:** 2026-12-24 · **Next review:** before launch, then 2027-06-24, and again before 2 December 2027 (AI Act high-risk date) or as soon as any trigger in section 5 happens (selling to schools, a new market, a new AI feature).
Not legal advice; prepared for discussion with qualified counsel.

**Bottom line:** Five sets of rules apply to you now. They are (1) GDPR plus the Danish Data Protection Act, made stricter because you process children's data and send it to an AI chatbot; (2) the EU AI Act transparency duty for chatbots, which has applied since 2 August 2026; (3) EU and national consumer law for online subscriptions, including the new withdrawal button required since 19 June 2026; (4) VAT on cross-border B2C digital services (Danish VAT up to EUR 10,000 a year of EU sales, the customer's country's VAT above that through OSS, or you avoid this by selling through a merchant of record); (5) cookie consent and email-marketing consent. These rules probably apply as well: the new Product Liability Directive, which covers software placed on the market from 9 December 2026, and the basic Digital Services Act duties for hosting services. As currently described, the chatbot does not look like a high-risk AI system. That would change if you sell to schools or let the AI grade or assess children. The two items most likely to sink you are the legal basis for the children's data with parental consent, and what the chatbot does with children's messages (where they go, whether they are used for training, what happens if a child discloses something serious). Settle both before launch.

## 1. Facts

**Stated by you:** Established in Denmark as a solo developer · Customers in any EU member state · B2C (parents are consumers) · Product: web app (a digital service) on a paid monthly subscription · Parents track their children's homework and school grades · AI chatbot gives children study tips.

**Assumed (please confirm):** You are a sole trader (enkeltmandsvirksomhed) with fewer than 10 staff and turnover under EUR 2 m, i.e. a microenterprise. The chatbot is built on a third-party large language model (LLM) API, such as a US provider, which you put on the market under your own app's name. You decide why and how the data is processed, so you are the GDPR controller and the LLM vendor is your processor.

**Personal data:** For parents: name, email, payment metadata (held by the payment provider) and login data. For children: name or nickname, age or grade level, homework, school grades and chatbot conversations. Grades are not "special category" data under GDPR Art. 9. Chat messages from children can still contain special-category data (health, for example "I have ADHD", or religion), so plan for that.

**Role:** GDPR controller; AI Act "provider" of the chatbot AI system (you place it on the market under your name), and also its "deployer"; the LLM vendor is the provider of the underlying general-purpose AI model.

**Sector:** Not a regulated or licensed activity in Denmark as a private consumer app. It becomes education-sector or public procurement work if schools or municipalities buy it.

**Unknowns, and what each answer changes:**

| Unknown | If A | If B |
|---|---|---|
| Do children have their own logins and use the chatbot directly? | Yes: you offer an information society service "directly to a child". GDPR Art. 8 and national age limits apply where you rely on consent. Children's own privacy notice in plain language. Stronger AI Act Art. 5 and age-appropriate design concerns. | No (parent account only, child uses it under supervision): Art. 8 matters less, but you still process children's data. The legal basis must still work for the child's data (see counsel Q1). |
| Children's ages | Under 13: the strictest parental-consent position in every member state. | 15+ in Denmark, or 16+ in some states: the child can give their own consent where consent is the basis. |
| Are chat logs stored? Used to train or fine-tune any model (yours or the vendor's)? | Stored only briefly, no training: lower risk, simpler notice. | Stored for long or used for training: needs its own lawful basis, very hard to justify for children; DPIA risk rises sharply. |
| Where does the LLM vendor process data? | EEA: no transfer rules. | Outside the EEA (e.g. US): Chapter V transfer tool (EU-US Data Privacy Framework certification or SCCs) and a transfer assessment. |
| How are grades entered? | Typed in by parents: straightforward. | Pulled from school systems such as Aula, by scraping or integration: the school system's terms and the school's role as controller come in; ask counsel before you build it. |
| Do you sell to schools or municipalities later? | No: as above. | Yes: you become a GDPR processor for the school (Art. 28 contract), public procurement applies, and an AI that evaluates learning outcomes in an educational institution may become high-risk under AI Act Annex III point 3. |
| Payment set-up | Your own Stripe-style account: you are the seller, so VAT/OSS and consumer-law duties sit with you. | A merchant of record (MoR) such as Paddle or Lemon Squeezy: the MoR is the seller to the consumer and handles VAT. You still keep the GDPR and AI Act duties. |
| Do you send marketing emails or use analytics or ad pixels? | No: there is less to do on cookies and marketing. | Yes: you need cookie consent before tracking and email-marketing consent rules apply. |
| Do you have a CVR number / VAT registration? | Yes: you can add OSS to it. | No: you need a CVR registration before you can register for VAT or OSS. |

## 2. Sources

Checked on 2026-12-24 means I opened the source in this session. "Not re-checked" means the source is well established but I did not open it today. Verify it before you rely on it.

| Law / guidance | Type | Article | URL | In force from | Checked on |
|---|---|---|---|---|---|
| GDPR, Regulation (EU) 2016/679 | Law | Arts. 5, 6, 8, 9, 12–14, 25, 28, 30, 32–35, 37, 44–49 | https://eur-lex.europa.eu/eli/reg/2016/679/oj | 25 May 2018 | Not re-checked (stable text) |
| Danish Data Protection Act (databeskyttelsesloven) | Law | § 6(2)–(3): the age for a child's own consent to information society services is **15**; under 15 the consent must be given or approved by the holder of parental responsibility | https://danskelove.dk/databeskyttelsesloven/6 (unofficial consolidation); official: retsinformation.dk | 15-year limit introduced by bill L 79 (2023-24), stated entry into force 1 Jan 2024 | 2026-12-24 (unofficial consolidation + bill text at ft.dk; **confirm on retsinformation.dk**) |
| Bill L 79 (2023-24) raising the age from 13 to 15 | Legislative history | § 6 | https://www.ft.dk/ripdf/samling/20231/lovforslag/l79/20231_l79_som_fremsat.pdf | 1 Jan 2024 (as proposed) | 2026-12-24 |
| AI Act, Regulation (EU) 2024/1689 | Law | Art. 3 (provider/deployer), Art. 4 (AI literacy), Art. 5 (prohibited practices), Art. 6 + Annex III pt 3 (education), Art. 50 (transparency) | https://eur-lex.europa.eu/eli/reg/2024/1689/oj | Prohibitions and Art. 4: 2 Feb 2025; Art. 50: 2 Aug 2026 | Base text not re-checked; dates checked via the Omnibus sources below |
| Digital Omnibus on AI, Regulation (EU) 2026/1744 | Law (amending) | Moves Annex III high-risk to **2 Dec 2027** and Annex I to **2 Aug 2028**; most Art. 50 duties stay at **2 Aug 2026**; Art. 50(2) marking of generated content: systems placed on the market before 2 Aug 2026 have until 2 Dec 2026; Art. 4 softened to "take measures to support" AI literacy | Secondary source checked: https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act ; official text on EUR-Lex (OJ 24 Jul 2026) | Entered into force 27 Jul 2026 | 2026-12-24 (via law-firm summary; **read the EUR-Lex text before relying**) |
| Consumer Rights Directive 2011/83/EU (as amended) | Law | Arts. 6, 8, 9, 14(3)–(4), 16(m) | https://eur-lex.europa.eu/eli/dir/2011/83/oj | 13 Jun 2014 | Not re-checked |
| Directive (EU) 2023/2673 inserting Art. 11a CRD: online **withdrawal function** | Law | Art. 11a CRD | Secondary source checked: https://www.iubenda.com/en/blog/online-withdrawal-function-eu-directive-2023-2673/ ; official: EUR-Lex | **19 Jun 2026**, with no phase-in | 2026-12-24 (via secondary source; check the Danish transposing act) |
| Danish Consumer Contracts Act (forbrugeraftaleloven) | Law | § 28: the consumer may terminate ongoing supply contracts with 1 month's notice to the end of a month once 5 months have passed; a longer notice cannot be agreed | https://danskelove.dk/forbrugeraftaleloven/28 (unofficial consolidation) | In force | 2026-12-24 (**confirm on retsinformation.dk**) |
| Digital Content Directive (EU) 2019/770 | Law | Arts. 7–8 (conformity), 14 (remedies), 19 (modification) | https://eur-lex.europa.eu/eli/dir/2019/770/oj | 1 Jan 2022 | Not re-checked |
| Unfair Commercial Practices Directive 2005/29/EC | Law | Annex I pt 28 (direct exhortation to children to buy) | https://eur-lex.europa.eu/eli/dir/2005/29/oj | In force | Not re-checked |
| Rome I Regulation (EC) 593/2008 | Law | Art. 6: consumers keep the mandatory protection of their country of residence if you direct your activity there | https://eur-lex.europa.eu/eli/reg/2008/593/oj | In force | Not re-checked |
| VAT Directive 2006/112/EC; Skattestyrelsen guidance | Law + regulator guidance | Art. 58, 59c (EUR 10,000 threshold), OSS special scheme | https://skat.dk/erhverv/moms/moms-ved-handel-med-udlandet/moms-ved-salg-til-private/salg-til-private-i-eu/momsregistrering-i-de-eu-lande-du-saelger-til | 1 Jul 2021 | 2026-12-24 (skat.dk: VAT of the buyer's country once EU B2C sales exceed EUR 10,000 in a calendar year; OSS lets you report through one country) |
| Danish domestic VAT registration (momsloven § 48) | Law (via secondary) | DKK 50,000 registration limit, measured per calendar year from 1 Jan 2025 | https://dinero.dk/nyheder/nye-regler-momsregistrering/ (secondary) | 1 Jan 2025 (calendar-year rule) | 2026-12-24 (**confirm with Skattestyrelsen**) |
| EU SME VAT scheme (Directive (EU) 2020/285), "Momsfri Små" | Law + guidance | Cross-border small-business exemption: EU turnover ≤ EUR 100,000 plus each country's own limit | skat.dk page above | 1 Jan 2025 | 2026-12-24 (mentioned on skat.dk; details not verified) |
| Danish cookie order (cookiebekendtgørelsen, BEK nr 1148 af 09/12/2011) + ePrivacy Directive Art. 5(3) | Law | Consent before storing or reading non-essential information on the device | https://www.retsinformation.dk | 2011 | Not re-checked |
| Danish Marketing Practices Act (markedsføringsloven) | Law | § 10 (consent for electronic marketing), § 8 (children and young people) | https://www.retsinformation.dk | In force | Not re-checked |
| Product Liability Directive (EU) 2024/2853 | Law (directive; national transposition needed) | Software incl. SaaS and AI is a "product"; applies to products placed on the market on or after 9 Dec 2026 | https://eur-lex.europa.eu/eli/dir/2024/2853/oj ; summary checked: https://www.dwt.com/insights/2026/12/eu-revised-product-liability-directive-software-ai | 9 Dec 2026 | 2026-12-24 (EUR-Lex metadata + secondary summary; Danish transposition status **not verified**) |
| Digital Services Act, Regulation (EU) 2022/2065 | Law | Arts. 11–12, 14, 16–17 (all hosting providers); Art. 19 (micro/small exemption from online-platform section); Art. 28 (minors, online platforms only) | https://eur-lex.europa.eu/eli/reg/2022/2065/oj | 17 Feb 2024 | Not re-checked |
| European Accessibility Act, Directive (EU) 2019/882 | Law | Art. 4(5): microenterprises providing services are exempt | https://eur-lex.europa.eu/eli/dir/2019/882/oj | 28 Jun 2025 | Not re-checked |
| Cyber Resilience Act, Regulation (EU) 2024/2847 | Law | Scope: products with digital elements; pure SaaS is outside scope unless it is a remote data processing solution for such a product | https://eur-lex.europa.eu/eli/reg/2024/2847/oj | Reporting from 11 Sep 2026; main duties 11 Dec 2027 | Not re-checked |
| EDPB / WP29 DPIA guidelines (WP248 rev.01); Datatilsynet DPIA list | Regulator guidance | Criteria: vulnerable data subjects (children) and innovative technology (AI) | https://www.edpb.europa.eu ; https://www.datatilsynet.dk | n/a | Not re-checked |
| EU-US Data Privacy Framework adequacy decision (EU) 2023/1795 | Law (Commission decision) | Transfers to certified US companies | https://eur-lex.europa.eu | 10 Jul 2023 | Not re-checked; challenges have been brought, so watch for court rulings |

No proposals that are not yet in force are relied on above.

## 3. Obligation register

Owner is **you (sole owner)** unless stated. "Before launch" is the deadline for anything that applies on day one.

| # | Obligation (citation) | Applies because | Status | Control | Evidence | Owner | Deadline | Current state |
|---|---|---|---|---|---|---|---|---|
| 1 | Lawful basis per purpose (GDPR Art. 6) | You process parents' and children's data for several purposes (account, tracking, chatbot, billing, analytics) | Applies | Purpose-to-basis table. Contract (6(1)(b)) for the parent's account and billing. For children's data the basis is **not settled**: the child is not party to the contract. Options are parental consent (6(1)(a) + Art. 8) or legitimate interests (6(1)(f)) with a balancing test weighted towards the child. Counsel Q1. | Signed-off lawful-basis table in your records | You + counsel | Before launch | Unknown |
| 2 | Children's consent and age limits (GDPR Art. 8; databeskyttelsesloven § 6: 15 in DK) | Children use the chatbot; if children have accounts and you rely on consent, it is a service offered directly to children | Likely applies (applies if children have own accounts) | Parent creates and controls the child profile. Verifiable parental consent flow sized to the risk (for example the paying parent's verified email + payment). Per-country age table, because member states set ages between 13 and 16 (Denmark 15). | Consent records (who, when, what text, version) | You | Before launch | Unknown |
| 3 | Transparent information (GDPR Arts. 12–14) | Personal data collected from parents and children | Applies | Privacy notice for parents + a short child-readable version. It must cover the chatbot, the LLM vendor, transfers, retention, rights. | Published notices, version history | You | Before launch | Unknown |
| 4 | Special-category data risk (GDPR Art. 9) | Children may type health, religion or similar into the chatbot | Likely applies (incidental) | Don't ask for it. Warn in the UI ("don't share private health information"). Minimise logs. No profiling on it. Counsel Q3. | UI copy, retention config, DPIA section | You | Before launch | Unknown |
| 5 | Data protection by design and default (GDPR Art. 25) | Children's data + AI | Applies | Default: chat history off or short retention; no training on children's data; no public sharing; minimal fields (nickname, not full name). | Config screenshots, settings defaults in DPIA | You | Before launch | Unknown |
| 6 | DPIA (GDPR Art. 35) | WP248 criteria met: vulnerable data subjects (children) + innovative technology (AI) + evaluation of children (grades). Two criteria usually means a DPIA is needed. | Likely applies | Write a DPIA before processing. If high risk remains after mitigation, prior consultation with Datatilsynet (Art. 36). | DPIA document, dated and signed | You | Before launch | Not started |
| 7 | Processor contracts (GDPR Art. 28) | Hosting, LLM API, email, analytics and payment vendors process data for you | Applies | Sign each vendor's DPA. Check the LLM vendor's terms: zero or limited retention, no training on API data, sub-processor list. | Stored signed DPAs | You | Before launch | Unknown |
| 8 | International transfers (GDPR Chapter V, Arts. 44–49) | LLM or other vendor likely outside the EEA | Likely applies | Prefer an EU-region endpoint. Otherwise DPF-certified vendor or SCCs + transfer impact assessment. | Vendor DPF listing or SCCs, TIA | You | Before launch | Unknown |
| 9 | Records of processing (GDPR Art. 30) | The Art. 30(5) exemption for small organisations does not cover processing that is not occasional or is likely to result in risk. Yours is continuous and involves children. | Applies | Keep a simple record of processing activities (ROPA) spreadsheet. | ROPA file | You | Before launch | Not started |
| 10 | Security + breach notification (GDPR Arts. 32–34) | Personal data of children | Applies | Proportionate security (technical design is for a security specialist; out of scope here). Breach log. Datatilsynet notified within 72 h where required; tell parents if high risk. | Breach procedure, incident log | You | Before launch | Unknown |
| 11 | Data subject rights (GDPR Arts. 15–22) | As above | Applies | Export and delete for parent and child profiles, including chat logs, and pass the deletion on to vendors. | Tested export/delete, request log | You | Before launch | Unknown |
| 12 | DPO (GDPR Art. 37) | Required only for large-scale systematic monitoring or large-scale special-category data | Does not apply at launch (small scale); **re-check** as you grow, because large-scale monitoring of children could trigger it | n/a; reassess at each review | Note in ROPA | You | Each review | n/a |
| 13 | EU representative (GDPR Art. 27) | You are established in the EU | Does not apply | n/a | n/a | n/a | n/a | n/a |
| 14 | AI chatbot disclosure (AI Act Art. 50(1)) | You provide an AI system intended to interact directly with natural persons (children) | **Applies, in force since 2 Aug 2026** | Clear, age-appropriate notice in the chat UI that the child is talking to an AI, not a person, at the latest at the first interaction | Screenshot of UI, test log | You | Before launch (already in force) | Unknown |
| 15 | Marking of AI-generated content (AI Act Art. 50(2)) | Applies to providers of systems generating synthetic text, etc. Exceptions exist (e.g. assistive/standard editing). Scope for a chat tutor is unclear. | Unclear, ask counsel | If it applies: machine-readable marking of generated output (often handled by the model provider; confirm) | Vendor confirmation, implementation note | You + counsel | Before launch | Unknown |
| 16 | Prohibited practices (AI Act Art. 5, incl. 5(1)(b) exploiting vulnerabilities due to age) | Product targets children | Applies (as a design limit) | No manipulative engagement tricks. No pressure to upsell aimed at children. System prompt + tests to keep the bot on study tips. No emotion recognition. | System-prompt policy, red-team test log | You | Before launch (in force since 2 Feb 2025) | Unknown |
| 17 | AI literacy (AI Act Art. 4, softened by Reg. 2026/1744) | You are a provider/deployer | Applies (light) | Document your own understanding of the model's limits and risks. Short note for parents on what the bot can't do. | Short internal note + parent FAQ | You | Before launch | Unknown |
| 18 | High-risk AI, education (AI Act Art. 6 + Annex III pt 3) | Annex III pt 3 covers AI used in education and training institutions (admission, evaluating learning outcomes, assessing level, monitoring tests). A private study-tips app used at home is **not** that. | Does not apply as described; **becomes unclear** if the bot evaluates or grades children, or if schools deploy it. If it ever applies: from 2 Dec 2027. | Keep the bot to advice. No scoring or "level" assessment of children. Re-assess before any school sale. | Product scope note in DPIA | You + counsel | Re-check before scope change | n/a |
| 19 | Pre-contract information + confirmation (CRD Arts. 6, 8) | B2C distance contract | Applies | Checkout shows: identity and address, total price incl. VAT, monthly billing, duration and how to cancel, withdrawal info, functionality and compatibility. Confirmation by email. "Order with obligation to pay" button. | Checkout screenshots, confirmation email template | You | Before launch | Unknown |
| 20 | 14-day withdrawal right for a **service** (CRD Arts. 9, 14(3), 16(a)) | A subscription is a service (not one-off digital content). The consumer can withdraw within 14 days. If they asked you to start immediately, you may charge a proportionate amount for use so far; the right is lost only once the service is **fully** performed with prior express request + acknowledgment. | Applies | Checkout checkbox: "Start now. I understand that if I withdraw within 14 days I pay for the days used." Pro-rata refund logic. Model withdrawal form. | Checkout copy, refund calculation, logs | You | Before launch | Unknown |
| 21 | Online withdrawal function (CRD Art. 11a via Dir. 2023/2673) | Contract concluded online + right of withdrawal exists | **Applies since 19 Jun 2026** | Clearly labelled "withdraw from contract here" function, available throughout the withdrawal period. Short confirmation step. Acknowledgment on a durable medium (email). Check Danish transposition wording. | UI screenshot, acknowledgment email | You | Before launch | Unknown |
| 22 | Subscription termination limits (forbrugeraftaleloven § 28; national equivalents) | Ongoing service to consumers | Applies (a monthly plan that can be cancelled any time easily meets the DK rule) | Monthly, cancel any time, effective end of billing period. No lock-in longer than DK rules allow. Easy online cancellation. | Terms of service, cancel-flow screenshot | You | Before launch | Unknown |
| 23 | Conformity and changes of digital services (Dir. 2019/770 Arts. 7–8, 14, 19) | Paid digital service to consumers | Applies | Terms: what the service does. Remedies (fix, price reduction, termination). Rules for changing the service, with notice. | Terms of service | You | Before launch | Unknown |
| 24 | Mandatory consumer law of each customer's country (Rome I Art. 6) | You direct sales EU-wide | Applies | Danish governing law is fine, but it cannot remove the consumer's home-country protections. Don't draft terms that assume they can. | Terms reviewed by counsel | You + counsel | Before launch | Unknown |
| 25 | No direct exhortation to children to buy (UCPD Annex I pt 28; markedsføringsloven § 8) | Children use the app; parents pay | Applies | All upsell and payment prompts aimed at the parent account only, never in the child's chat | UI review | You | Before launch | Unknown |
| 26 | Unfair contract terms (Dir. 93/13/EEC; national law) | B2C standard terms | Applies | Plain-language terms. No one-sided liability exclusions that are void against consumers. | Counsel review | Counsel | Before launch | Unknown |
| 27 | VAT on B2C digital services (VAT Directive Arts. 58, 59c; OSS) | Cross-border B2C electronically supplied services | Applies | Up to EUR 10,000 of cross-border EU B2C sales in a calendar year: Danish VAT (25%) is permitted. Above it (or if you opt in): customer-country VAT through OSS, collecting 2 pieces of non-contradictory location evidence. **Alternative:** a merchant of record handles this for a fee. **Alternative to discuss with an accountant:** the EU SME scheme (from 2025). | VAT registration, OSS registration, invoices, location evidence | You + accountant | Register before the first sale that pushes you over the threshold | Unknown |
| 28 | Danish business and VAT registration (momsloven § 48; CVR) | Taxable sales in DK; DKK 50,000 limit counted per calendar year from 2025. OSS needs a VAT registration. | Likely applies | Register a CVR number / VAT on virk.dk when you expect to exceed DKK 50,000 in the year, or earlier if you need OSS. Income tax as self-employed: discuss with an accountant. | CVR/VAT certificate | You + accountant | Before you expect to exceed the limit | Unknown |
| 29 | Cookie consent (ePrivacy Art. 5(3); Danish cookie order) | Any analytics, ad pixel or non-essential storage | Applies if you use non-essential cookies or SDKs | Essential-only by default. Consent banner with equal "reject" choice before analytics. Or use cookieless, consent-free analytics where national rules allow. No trackers on children's screens. | Cookie scan + banner config | You | Before launch | Unknown |
| 30 | Email marketing consent (markedsføringsloven § 10; national equivalents) | Only if you send marketing | Applies if you market by email | Opt-in for marketing. Existing-customer exception only for your own similar products with an easy opt-out. Never market to children. | Consent logs, unsubscribe link | You | Before the first campaign | Unknown |
| 31 | Product liability for software (Dir. 2024/2853, via national law) | Software placed on the market on or after 9 Dec 2026; covers damage such as personal injury (incl. medically recognised psychological harm) and destruction or corruption of non-professional data | Likely applies | Insurance check (product or professional liability). Keep the version history and update records. Don't contractually exclude liability towards consumers (not allowed). Safety design of the chatbot (row 16, row 33). | Insurance policy, release log | You | Before launch | Unknown; Danish transposition status not verified |
| 32 | Hosting-provider duties (DSA Arts. 11–12, 14, 16–17) | If your app counts as a "hosting service" (it stores information supplied by users). The online-platform and minor-protection sections are for platforms that disseminate to the public, and micro/small enterprises are exempt from most platform duties (Art. 19). | Unclear, ask counsel (likely applies only in a light form) | Single point of contact for authorities and users in terms. Terms explain any content restrictions. Simple way to report illegal content. Statement of reasons if you remove content or suspend accounts. | Terms, contact page, report form | You + counsel | Before launch | Unknown |
| 33 | Safeguarding when a child discloses harm (no single statute; relevant to GDPR Arts. 6/9, PLD and national child-protection duties) | An AI chatbot used by children will get disclosures (bullying, self-harm, abuse) | Unclear, ask counsel. A design necessity regardless. | Bot responds with age-appropriate support lines and does not counsel. Decide whether, and how, a parent is alerted. Counsel Q4. | Safety policy, test transcripts | You + counsel | Before launch | Unknown |
| 34 | European Accessibility Act (Dir. 2019/882) | Services such as e-commerce from 28 Jun 2025 | Does not apply: microenterprise providing services is exempt (Art. 4(5)); still worth doing WCAG basics | n/a; re-check if you grow past 10 staff or EUR 2 m | Note | You | Each review | n/a |
| 35 | Cyber Resilience Act (Reg. 2024/2847) | Covers products with digital elements | Does not apply to a pure web SaaS (re-check if you ship a downloadable app or desktop/mobile client) | n/a | Note | You | Before any native app release | n/a |
| 36 | NIS2 | Size thresholds and sectors | Does not apply (micro, not a listed sector) | n/a | Note | n/a | n/a | n/a |
| 37 | Payment security / PSD2 | Only if you handle card data yourself | Does not apply if you use a PSP (Stripe etc.) hosted checkout; PSP handles SCA | Use a hosted checkout; never store card data | PSP contract | You | Before launch | Unknown |

## 4. Gaps and next steps

Everything is marked "Unknown" because I have not seen your current setup (app, terms, vendor contracts). The list below is ordered by risk.

| Gap | Risk if ignored | Next step | By |
|---|---|---|---|
| No settled legal basis or parental consent model for children's data (rows 1–2) | Unlawful processing of children's data is the highest-fine area (GDPR fines up to EUR 20 m / 4%), and regulators prioritise children | Decide: do children have own accounts? Draft the purpose-to-basis table and the consent flow. Take it to counsel (Q1–Q2). | Before launch |
| No DPIA (row 6) | Missing a required DPIA is itself a breach. It is also the document that forces the chatbot design decisions. | Write the DPIA (template from Datatilsynet). Cover chatbot data flows, retention, vendor, transfers, child safety. | Before launch |
| LLM vendor terms unknown (rows 7–8) | Children's messages retained or used for training abroad | Pick the vendor/region. Get the DPA, no-training and retention terms in writing. Transfer basis. | Before launch |
| No chatbot AI disclosure or safety policy (rows 14, 16, 33) | AI Act breach (in force now). Harm to a child, plus product-liability exposure. | Add the AI disclosure. Write a system-prompt policy and a test script (off-topic, self-harm, personal data, manipulation) and keep the transcripts. | Before launch |
| Checkout and cancel flow not built to CRD (rows 19–22) | Consumers can withdraw and you must refund in full where the information or consent is missing. Consumer-authority action. | Build checkout copy, the immediate-start request + acknowledgment, the withdrawal button, the cancel flow. Screenshot them for the evidence file. | Before launch |
| VAT route not chosen (rows 27–28) | Wrong VAT charged. Back-payments with interest in other countries. | Choose: own OSS or merchant of record. Ask an accountant about CVR timing and the SME scheme. | Before the first paid sale |
| No terms of service / privacy notices (rows 3, 23–26, 32) | Unenforceable terms, transparency breach | Draft terms + parent notice + child notice. Counsel review. | Before launch |
| Cookies/analytics not decided (row 29) | Datatilsynet enforcement. Children tracked. | Decide on essential-only, or a consent banner. Run a cookie scan. | Before launch |
| Insurance (row 31) | Uninsured liability claims under the new PLD | Ask an insurer about product or professional liability covering software. | Before launch |

**Alternatives that change the workload:**
- **Merchant of record vs. own checkout.** An MoR takes VAT/OSS and most checkout consumer-law mechanics off your hands for a percentage fee. With your own checkout you keep the margin and carry all of it yourself. A reversible way to test this: launch through an MoR and move later if the fees hurt.
- **Parent-only accounts vs. child logins.** Parent-only accounts (the child uses the chatbot inside the parent's session) cut the Art. 8 and child-notice work and make supervision easier. Child logins give a better product but cost more compliance and carry more risk.
- **Chat history off by default.** Storing no conversations, or keeping them only for a short window, shrinks rows 4–6, 8, 11 and 33 considerably. You give up personalisation.

## 5. Questions for counsel

1. Children use the app under a subscription the parent buys. What is the correct GDPR Art. 6 lawful basis for processing the **child's** homework, grades and chatbot messages: parental consent under Art. 8 / databeskyttelsesloven § 6, or legitimate interests? Does the answer change if children have their own logins?
2. We sell EU-wide. How should we apply the different national Art. 8 ages (Denmark 15; others 13–16) in one product? Is "parental consent for every child under 16" an acceptable single rule? What verification of parental consent is proportionate for a paid service where the parent pays by card?
3. Children may type health or other special-category information into the chatbot without being asked. What do we need under Art. 9 if we do not ask for it, warn against it and delete chats after N days?
4. If a child discloses self-harm, abuse or a crime to the chatbot, what may or must we do? Are we allowed, or required, to alert the parent? Does that differ by member state? What may we log?
5. Is our chatbot within AI Act Art. 50(2) (marking of AI-generated text), or covered by an exception? Can we rely on the model vendor's marking?
6. At what point would features such as "the AI estimates your child's level" or a school licence bring us into Annex III point 3 (education) high-risk, with obligations from 2 December 2027?
7. Is a private homework and grades tracker a "hosting service" under the DSA? If so, which of Arts. 11–17 apply to a microenterprise?
8. For a monthly subscription started immediately, what pro-rata charge may we keep if the consumer withdraws on day 10? What exact checkout wording meets the "express request" requirement in the main markets?
9. Has Denmark transposed Directive 2023/2673 (withdrawal function) and Directive 2024/2853 (product liability)? Which Danish act, and with what Danish-specific wording or deviations?
10. Our terms choose Danish law. Which consumer protections in Germany, France and the Netherlands (likely early markets) override this for subscriptions, for example auto-renewal and cancellation-button rules?

**What was checked:** the sources marked "2026-12-24" in section 2, on 2026-12-24. Nothing here says the product is "compliant". It lists which rules appear to apply and what evidence each one needs.

---

# k12-lesson-planning

# Lesson: What makes things sink or float? Measuring density

**Grade:** 7 · **Subject:** Physical science · **Length:** 50 min · **Curriculum:** Next Generation Science Standards (NGSS), with a Common Core math connection · **Date:** 2026-12-24
**Prior knowledge:** Students can measure mass on a balance (g) and length with a ruler (cm), and can calculate the volume of a rectangular prism (l × w × h). They have met division with decimals.
**Class / access needs:** Assumed 28 students in 7 lab groups of 4. No specific needs given, so the handout is designed to be accessible to everyone (see section 6).
**Assumptions (change if wrong):** Digital balances (0.1 g), plastic 100 mL graduated cylinders, rulers in cm, calculators, and a set of sample blocks are available. This is a first lesson on density, not a review. Lab groups are already set.

## 1. Objectives (observable)
1. Students can calculate the density of an object from its measured mass and volume (D = m ÷ V), with units of g/cm³, for both a rectangular block and an irregular object (water displacement).
2. Students can use density values to decide whether two samples could be the same substance, and predict whether an object sinks or floats in water (1.00 g/cm³). They justify the decision in a claim–evidence–reasoning (CER) statement that names density as a characteristic property that does not depend on the amount of material.

## 2. Alignment
| Code | Official wording (quoted) | Source checked | Status |
|---|---|---|---|
| NGSS MS-PS1-2 | "Analyze and interpret data on the properties of substances before and after the substances interact to determine if a chemical reaction has occurred." Assessment boundary: "Assessment is limited to analysis of the following properties: density, melting point, boiling point, solubility, flammability, and odor." | https://www.nextgenscience.org/pe/ms-ps1-2-matter-and-its-interactions, checked 2026-12-24 | Verified. **Partial:** this lesson builds the density property that MS-PS1-2 uses. It does not address the chemical-reaction part of the performance expectation, which a later lesson covers. |
| NGSS DCI PS1.A (MS) | "Each pure substance has characteristic physical and chemical properties (for any bulk quantity under given conditions) that can be used to identify it." | Same page, checked 2026-12-24 | Verified |
| NGSS SEP: Analyzing and Interpreting Data | "Analyze and interpret data to determine similarities and differences in findings." | Same page, checked 2026-12-24 | Verified |
| NGSS SEP: Using Mathematics and Computational Thinking | n/a | Not checked | Alignment to be confirmed: likely the middle-school element on using mathematical representations |
| NGSS CCC: Scale, Proportion, and Quantity | n/a | Not checked | Alignment to be confirmed. The CCC listed on the MS-PS1-2 page is Patterns, at the atomic scale, which this lesson does not address. |
| CCSS Math 7.RP.A.2 (connection) | "Recognize and represent proportional relationships between quantities." | https://www.thecorestandards.org/Math/Content/7/RP/, checked 2026-12-24 | Verified (supporting connection: mass is proportional to volume for one substance, and density is the constant) |

If your state uses NGSS-based standards with its own codes, map MS-PS1-2 to the state code.

## 3. Exit check (measures the objectives)
1. A cube is 3 cm on each side and has a mass of 24.3 g. What is its density? Will it sink or float in water? Explain. *(Objective 1, objective 2: prediction)*
2. Three samples: Sample 1: 10.0 g, 4.0 cm³ · Sample 2: 25.0 g, 10.0 cm³ · Sample 3: 25.0 g, 5.0 cm³. Which two samples could be the same substance? Write a claim, your evidence (numbers), and your reasoning. *(Objectives 1 + 2)*
3. Sample 3 is cut exactly in half. What is the density of one half? Explain why. *(Objective 2: characteristic property)*

**Success criteria:** Q1 correct value with units (0.9 g/cm³) and "floats because 0.9 < 1.00". Q2 identifies Samples 1 and 2, gives both densities (2.5 g/cm³), and the reasoning says density identifies a substance whatever the amount. Q3 says the density is still 5.0 g/cm³ because the mass and the volume both halve. **Met** = Q1 and Q2 fully correct plus Q3 correct. **Partly met** = calculations right but reasoning missing.

## 4. Sequence
| Min | Phase | Teacher does / says | Students do | Check for understanding → then |
|---|---|---|---|---|
| 0–5 (5) | Warm-up / retrieval + prediction | Projects: "A bowling ball and a beach ball are about the same size. Which has more mass? Why?" Expected: bowling ball, "more stuff packed in the same space". Then: "I have a small and a large block of the same metal. Which has the greater *density*? Predict and write it down." | Answer in notebooks, then pair-share. Record the prediction (small / large / same). | Quick show of hands on the prediction. Don't correct it yet; the lab will test it. Note how many say "large" (misconception: density depends on amount). |
| 5–15 (10) | Explicit teaching + worked examples | Defines density as mass per unit volume: D = m ÷ V, units g/cm³ (and 1 mL = 1 cm³). **Worked example 1:** block 2 cm × 3 cm × 5 cm, so V = 30 cm³; m = 81.0 g; D = 81.0 ÷ 30 = 2.7 g/cm³. **Worked example 2 (displacement demo):** water 50.0 mL → 62.0 mL with a stone in, so V = 12.0 cm³; m = 30.0 g; D = 2.5 g/cm³. **Non-example:** "Someone wrote 30 ÷ 81 = 0.37. What went wrong?" (volume divided by mass). States: water is 1.00 g/cm³. Less dense than water floats, more dense sinks. **Hinge question** (whiteboards): "A block has a volume of 10 cm³ and a mass of 25 g. Density? A) 0.4 B) 2.5 C) 250 D) 35 g/cm³" | Copy the formula and the worked examples into the notes frame. Answer the hinge question on mini whiteboards. | **B (2.5)** correct. A means V ÷ m: re-show "mass ÷ volume, the per goes under". C means multiplied: ask "per means…?" D means added. If more than 25% of the class is wrong, do one more example together before the lab. Otherwise go on. |
| 15–17 (2) | Transition | Gives out lab trays. Says the safety rules aloud (section 6). | Move to lab groups, assign roles: measurer, recorder, calculator, materials. | Trays checked complete. |
| 17–33 (16) | Guided practice (lab) | Circulates. Each group measures **Block A** (aluminum, small), **Block B** (aluminum, large, same metal; not told it's the same) and **Block C** (pine wood). They also measure **Object D** (a short steel bolt or other dense irregular object) by displacement. Prompts: "How does A's mass compare to B's? How does its density compare?" "Before you put C in water, predict: sink or float, and why?" | Measure l, w, h and mass. Calculate V and D. Record in the table. Predict, then test float/sink in the tub. | At about min 25, check each table. If A and B densities differ by more than 10%, the group re-measures; most often a ruler is read from the wrong end or a value is in mm. If a group is done early, give them the acrylic block (D ≈ 1.18 g/cm³; it sinks but is much less dense than aluminum). |
| 33–35 (2) | Clean-up / transition | "Dry the blocks, pour the water into the sink bucket, wipe spills now." | Clean up, return to seats. | Floor dry. |
| 35–42 (7) | Independent practice + CER | Asks 2–3 groups: "What did you find for A and B?" Expected: about 2.7 g/cm³ for both, so the warm-up prediction "large is denser" was wrong. Launch the handout. | Handout items 1–5 on their own (items 1–3 required, 4–5 if time). | Circulate. If a student misses item 1, sit them with worked example 1 next to them. Item 4 is the CER check. |
| 42–48 (6) | Exit check | Hands out the exit check. Silent work. | Complete Q1–Q3. | Collect and sort into met / partly / not met. **Then:** next lesson starts with a reteach group for "not met" (most likely errors: V ÷ m, or "density changes when cut"). |
| 48–50 (2) | Wrap-up | Returns to the warm-up prediction: "Who changed their mind? What evidence changed it?" | 1–2 students answer. | Preview: next lesson uses density as evidence of a chemical reaction (MS-PS1-2). |

**Total:** 5 + 10 + 2 + 16 + 2 + 7 + 6 + 2 = **50 min**.
**If short on time, cut:** Object D (displacement) in the lab, because worked example 2 already showed the method. Then handout items 4–5 become homework. Never cut the exit check.
**If early:** Acrylic block (above). Challenge question: "A steel ship floats. How, if steel is 7.85 g/cm³?" (The whole ship, including the air inside the hull, has an average density below 1.00 g/cm³.)

## 5. Misconceptions
| Misconception | How it shows | Response |
|---|---|---|
| Heavier means denser | "The big aluminum block is denser" | Lab A vs B: masses differ, densities are the same. Ask: "Same stuff, same packing, so same density." |
| Big things sink, small things float | "A tiny steel screw will float" | Handout item 5. Density 7.85 > 1.00 whatever the size. (Note: a very small, light object can sometimes rest on the surface because of surface tension. Mention it only if students raise it; it isn't floating by density.) |
| Density changes when you cut an object | Exit Q3: "half the density" | Halve both: 12.5 g ÷ 2.5 cm³ = 5.0 g/cm³, the same as 25.0 ÷ 5.0. The ratio doesn't change. |
| Dividing the wrong way | 0.4 instead of 2.5 | "Mass per volume: the 'per' quantity goes on the bottom." Check that the units come out as g/cm³. |
| mL and cm³ are different things | Won't use the displacement volume | 1 mL = 1 cm³: show a 1 cm cube next to the 1 mL mark. |
| Floating depends on mass only | "It floats because it's light" | Compare to a large pine log (heavy) that floats: compare its density to water's, not its mass. |

## 6. Materials and safety
**Per group (7 groups):** digital balance (0.1 g); ruler (cm, mm marks); plastic 100 mL graduated cylinder; tub of water (about 3 L) on the bench, not at the edge; paper towels; calculator; Block A: aluminum 2 × 2 × 2 cm; Block B: aluminum 2 × 2 × 4 cm; Block C: pine block (about 2 × 3 × 5 cm); Object D: short steel bolt that fits in the cylinder; optional acrylic block for early finishers. Teacher: demo stone, cylinder, projector.

**Safety:**
- Water on the floor is a slip hazard: tubs on the bench, wipe spills immediately, mop/towels by the sink.
- Use plastic graduated cylinders (no broken glass). If glass is used, follow your school's glassware and eye-protection policy; splash goggles are recommended when pouring.
- Lower irregular objects into the cylinder by tilting it, don't drop them in (splash, cracked cylinder).
- Metal blocks can have sharp edges: check them before class.
- No food materials are used, so no food-allergy risk. Avoid latex stoppers in case of latex allergy. Nothing is tasted. Students wash their hands after the lab.
- Electrical balances: keep them away from the water tubs.

**Accessibility:** Handouts at 12 pt or larger, in a plain sans-serif font. The data tables don't rely on color. The displacement diagram has alt text ("Graduated cylinder: water at 50.0 mL; after adding stone, water at 62.0 mL"). Large-print copy on request. Read the instructions aloud once. Roles let every student take part. Printed handouts are used, so no devices are needed.

## 7. Student handout
**Notes frame:** Density = ______ ÷ ______ · Units: ______ · Water's density = ______ g/cm³ · If D < 1.00 g/cm³ the object ______; if D > 1.00 g/cm³ it ______.

**Lab table**
| Object | Mass (g) | Length (cm) | Width (cm) | Height (cm) | Volume (cm³) | Density (g/cm³) | Prediction: sink/float | Result |
|---|---|---|---|---|---|---|---|---|
| A | | | | | | | | |
| B | | | | | | | | |
| C | | | | | | | | |
| D (displacement: start ___ mL, end ___ mL) | | — | — | — | | | | |

**Reference densities (g/cm³):** cork 0.24 · pine wood about 0.50 · water 1.00 · acrylic about 1.18 · PVC plastic about 1.40 · aluminum 2.70 · steel about 7.85 · copper 8.96

**Practice**
1. A block is 4 cm × 2 cm × 2 cm and has a mass of 22.4 g. Find its density. Which material in the reference table could it be? Sink or float?
2. Water in a cylinder rises from 40.0 mL to 55.0 mL when an object is added. The object's mass is 40.5 g. Find its density and identify the material.
3. Sample X has a mass of 12.5 g and a volume of 25.0 cm³. Find its density. Will it float?
4. **CER:** Block P: 54.0 g, 20.0 cm³. Block Q: 135 g, 50.0 cm³. Could they be the same substance? Write a claim, evidence and reasoning.
5. A student says: "A big steel beam sinks, but a tiny steel screw would float because it's so light." Do you agree? Use density to explain.

**Exit check:** as in section 3.

## 8. Answer key (worked, checked)
| Item | Answer | Working | Checked by |
|---|---|---|---|
| Worked ex. 1 | 2.7 g/cm³ | V = 2 × 3 × 5 = 30 cm³; 81.0 ÷ 30 = 2.7 | Reverse: 30 × 2.7 = 81.0 ✓ |
| Worked ex. 2 | 2.5 g/cm³ | V = 62.0 − 50.0 = 12.0 cm³; 30.0 ÷ 12.0 = 2.5 | 12.0 × 2.5 = 30.0 ✓ |
| Hinge | B, 2.5 g/cm³ | 25 ÷ 10 = 2.5 | 10 × 2.5 = 25 ✓ |
| Lab A | about 2.7 g/cm³ (accept 2.4–3.0) | V = 8 cm³; expected m ≈ 21.6 g | 8 × 2.70 = 21.6 ✓ |
| Lab B | about 2.7 g/cm³ (accept 2.4–3.0); same as A | V = 16 cm³; expected m ≈ 43.2 g | 16 × 2.70 = 43.2 ✓ |
| Lab C | about 0.4–0.6 g/cm³; floats | Pine varies with the sample | Result: floats ✓ |
| Lab D | about 7.8 g/cm³ (steel); sinks | Displacement volume; m ÷ V | Result: sinks ✓ |
| 1 | 1.40 g/cm³; PVC; sinks | V = 4 × 2 × 2 = 16 cm³; 22.4 ÷ 16 = 1.4 | 16 × 1.4 = 22.4 ✓; 1.40 > 1.00 so it sinks ✓ |
| 2 | 2.70 g/cm³; aluminum | V = 55.0 − 40.0 = 15.0 cm³; 40.5 ÷ 15.0 = 2.7 | 15 × 2.7 = 40.5 ✓ |
| 3 | 0.50 g/cm³; floats (pine) | 12.5 ÷ 25.0 = 0.5 | 25 × 0.5 = 12.5 ✓; 0.50 < 1.00 ✓ |
| 4 | Yes. Claim: P and Q could be the same substance (likely aluminum). Evidence: P = 2.70, Q = 2.70 g/cm³. Reasoning: density is a characteristic property of a substance, the same for any amount, so equal densities are evidence they are the same substance (with other properties needed to be sure). | 54.0 ÷ 20.0 = 2.7; 135 ÷ 50.0 = 2.7 | 20 × 2.7 = 54 ✓; 50 × 2.7 = 135 ✓ |
| 5 | Disagree: steel is about 7.85 g/cm³ for any size, which is > 1.00, so both sink | Density doesn't depend on amount | Consistent with Lab A/B ✓ |
| Exit 1 | 0.9 g/cm³; floats | V = 3 × 3 × 3 = 27 cm³; 24.3 ÷ 27 = 0.9 | 27 × 0.9 = 24.3 ✓; 0.9 < 1.00 ✓ |
| Exit 2 | Samples 1 and 2 (both 2.5 g/cm³); Sample 3 is 5.0 g/cm³ | 10.0 ÷ 4.0 = 2.5; 25.0 ÷ 10.0 = 2.5; 25.0 ÷ 5.0 = 5.0 | 4 × 2.5 = 10 ✓; 10 × 2.5 = 25 ✓; 5 × 5 = 25 ✓ |
| Exit 3 | Still 5.0 g/cm³ | Half: 12.5 g ÷ 2.5 cm³ = 5.0 | 2.5 × 5 = 12.5 ✓ |

## 9. Export
`python scripts/render.py lesson.json lesson.html` · Rendered to `/tmp/eval4g/work/density-lesson.html`; inspected: yes. The file opened, it has all 9 sections, and its numbers match this plan. The renderer outputs tables as plain text lines. DOCX and PDF were not produced, but they are available on request: python-docx and ReportLab are present.

---

# k12-lesson-differentiation

# Differentiated Lesson: Comparing data in a bar graph (favourite fruits), Grade 5

**Original objective (unchanged):** "students can read a bar graph and answer comparison questions ('how many more...', 'how many fewer...')" · **Exit check (unchanged):** 10 min exit ticket with 3 questions (your questions were not supplied; section 6 has a matching 3-question version you can use or ignore) · **Date:** 2026-12-24

**Honest flag before you start:** In US Common Core, this exact skill is a grade 3 standard. 3.MD.B.3 says: "Solve one- and two-step 'how many more' and 'how many less' problems using information presented in scaled bar graphs." The grade 5 data standard (5.MD.B.2) is about line plots with fractional measurements (both checked at thecorestandards.org, 2026-12-24). You didn't say which curriculum you follow, so this may be deliberate (review, or a different curriculum). It probably explains why two students finish in 5 minutes. I have kept your objective as written. The extension adds depth (scaled graphs, multi-step and reasoning) rather than more items. If you want the whole class at grade 5 level, change the core graph to a scale of 2 and add two-step items. That is your call, and I haven't made the change.

## 1. Observed barriers
| Barrier (as observed by the teacher) | Students affected (placeholders) | Source | Formal plan accommodations |
|---|---|---|---|
| Little English, so English word problems and spoken instructions block access to maths they can do. Maths itself is a strength (they were strong in their previous school). | Students N1, N2, N3 | Teacher | None stated. Ask whether there is a language support plan. Their home language is not stated; **confirm it** (don't assume from the country). |
| Possible unfamiliar number notation or graph conventions from previous schooling (assumption, **not observed**: some schools use different digit forms or reading direction) | N1–N3 | Assumption to check, 1-minute check in the warm-up | n/a |
| Finish everything in about 5 minutes and get bored: the task lacks challenge | Students F1, F2 | Teacher | None |
| Documented: needs extended time 1.5× on assessments, and text read aloud | Student P1 | IEP (teacher's summary) | **Required:** 1.5× time on assessments; text read aloud |

**IEP conflict to flag:** The exit ticket is an assessment, so P1 gets 10 min × 1.5 = **15 min**. The lesson gives 10. I've built this in below: P1 starts the exit ticket 5 min early, at minute 30, so the core lesson still ends at 45. P1's worksheet time drops to 20 min, which is practice, not assessment. Check this with P1's case manager. The IEP's "text read aloud" doesn't say whether it covers classwork as well as assessments. I have applied it to the worksheet too, which can only help. Confirm the intended scope.

## 2. Universal changes to the core lesson
| Change | Barrier removed | How we'll know it worked |
|---|---|---|
| Fruit pictures next to every bar label (apple, banana, grapes, orange) and next to the fruit word in every question | Reading load for N1–N3; helps everyone | N1–N3 can point to the right bar when asked "Which is grapes?" |
| Graph with clear horizontal gridlines at every 1, and numbers on the axis at every 1. Students use a ruler or paper strip to read across from the top of the bar. | Misreading bar heights | Hinge question errors that come from misreading drop |
| Same two-line structure for every question: **Question** + **Answer sentence frame**, e.g. "___ more students chose ___ than ___." | Language demand of writing answers | Answers are complete sentences naming both fruits |
| Teacher reads each worksheet question aloud once at the start (or a recording or text-to-speech with headphones) | Reading barrier: P1 (IEP), N1–N3, others | Students start the questions without asking "what does it say?" |
| Worked example uses a **comparison bar model**: two bars side by side, with the gap bracketed and labelled "difference" | Confusing "how many more/fewer" with adding | Fewer "added the numbers" answers on the hinge |
| Key words poster: more, fewer, than, difference, how many more, how many fewer, most, least, total, with pictures and symbols (e.g. 9 − 6 = 3, "3 more") | Vocabulary for N1–N3; helps everyone | Students use the words in answers |
| Choice of response: written sentence **or** number + pointing/marking the gap on the graph for oral checks | Writing barrier, without lowering the maths | Teacher can still see that the student found the difference |

## 3. Pathways (same success criteria)
**Success criteria for everyone:** (1) Reads each bar value correctly. (2) Uses subtraction (or counting up) to find the difference for "how many more/fewer". (3) Gives the answer with both categories named (in words, or with picture labels plus numbers).

| Phase | Support | Core | Extension (depth) |
|---|---|---|---|
| 0–10 Worked example (whole class) | Same as core. N1–N3 sit near the front with a picture copy of the graph and the key-word card. They may discuss in their home language with each other. P1 near the teacher. | Your worked example + bar model + hinge question (section 5). | Same as core. F1 and F2 answer the hinge question, then explain on whiteboards *why* "how many fewer" is also subtraction. |
| 10–35 Worksheet (25 min) | Support handout: same graph and the same 8 questions, with picture cues. Items 1–2 fully worked. Items 3–4 partly done (bar values filled in, the subtraction left blank). Items 5–8 independent. Teacher check-in at items 2 and 4. N1–N3: questions read aloud, glossary, home-language partner talk allowed. **P1: worksheet 10–30, then exit ticket.** | Core 8 problems (section 6). | Do core items 1, 3, 6 and 8 to show the skill (about 5 min). Then the Extension card (section 6): find all pairs, the "5 new votes" puzzle, redrawing on a scale of 2, explaining why the differences add up. No extra worksheet of the same kind. |
| 35–45 Exit ticket | Same 3 questions for all. Read aloud to students who want it (small group at the side). Frames on the sheet. | Same 3 questions. | Same 3 questions. Then the extension card continues. |
| P1 | Exit ticket from 30 to 45 (15 min = 1.5 × 10). Questions read aloud (teacher or TA, or text-to-speech with headphones). | — | — |

**Support fading plan:** Items 1–2 worked, then items 3–4 partly done, then items 5–8 alone on the support handout. Next lesson: core sheet with frames only, then core sheet with no frames. **N1–N3 should be expected to move to core or extension quickly**, because their barrier is language, not maths. As soon as the hinge question or items 3–4 show they can do the maths, give them the core sheet with the glossary, or the extension card. No one is locked into a pathway.

## 4. Language supports
**Key vocabulary (with visuals):** bar graph (picture of the graph) · bar · more / fewer (picture: 9 apples vs 6 bananas, gap highlighted) · than · how many more? / how many fewer? (both = find the difference: 9 − 6 = 3) · difference (bracket between two bars) · most / least (tallest / shortest bar) · total / altogether (all bars combined) · chose / favourite. Add home-language translations next to each word once you have confirmed the language. Ask a bilingual colleague or family member to check them; don't rely on unchecked machine translation for maths terms.

**Sentence frames:**
- "___ students chose ___."
- "___ more students chose ___ than ___."
- "___ fewer students chose ___ than ___."
- "I know because ___ − ___ = ___."
- (Extension) "This works because ___." / "I found all the ways by ___."

**First-language use:** Allowed and encouraged for N1–N3 when discussing the method in pairs. The answer goes on paper with numbers and the frame. Keep the maths at full level: the same 8 questions and the same exit ticket.

**Quick check (warm-up, 1 minute):** Show "9 − 6 = 3" and a bar of 11. Ask N1–N3 to read the value. This confirms they are used to these digit forms and to reading the vertical axis. If they are not, give them a number card (0–12 with both forms) on the desk.

## 5. Teacher decision rules
**Hinge question (end of worked example, mini whiteboards):** "How many fewer students chose oranges than apples?" Correct: 5. Answer 13 means they added. Answer 9 or 4 means they read one bar only.

| Trigger (formative check result) | Action | Time |
|---|---|---|
| Hinge = 13 (added) or 9/4 (one bar only) | Support handout. Join the teacher table for items 1–4 using the bar model. | Minutes 10–20 |
| Hinge = 5 but N1–N3 can't read the question unaided | Core sheet + glossary + read-aloud. Not the support handout (the maths isn't the barrier). | From minute 10 |
| Hinge = 5 and the student finished the hinge in under 1 min with an explanation | Core items 1, 3, 6, 8 only, then the Extension card | From about minute 15 |
| Support student gets items 3–4 right on their own | Move to core items 5–8 without the worked examples | At the check-in, about minute 20 |
| Core student gets 3 of the first 4 items right by minute 20 | Offer the Extension card after item 8 | Minute 20 onwards |
| Core student has 2+ errors in the first 4 items | Teacher conference with the bar model, or join the support table for items 5–6 | Minute 20 |
| Extension student gives a wrong answer on E2 or E4 | Ask them to check one case on the graph. Don't give the answer. | During 15–45 |
| Exit ticket: 3/3 | Ready for the next lesson (scaled graphs) | Next lesson |
| Exit ticket: 2/3 | Brief reteach of the missed question type at the start of the next lesson | Next lesson, 5 min |
| Exit ticket: 0–1/3 | Small-group reteach with the bar model. Check whether the error is maths or language (for N1–N3: re-ask orally with the picture graph). | Next lesson |
| P1 | Exit ticket starts at minute 30, 15 min, read aloud: **every time, not depending on any result** | 30–45 |

## 6. Materials and answer keys per pathway

**Data (all pathways):** apples 9 · bananas 6 · grapes 11 · oranges 4 · total 30. Vertical bar graph, axis 0–12 in steps of 1, a picture next to each label. Alt text: "Bar graph of favourite fruits: apples 9, bananas 6, grapes 11, oranges 4."

**Core worksheet (8 problems)** (keep your own if they differ; the support version mirrors these):
1. How many students chose grapes?
2. How many more students chose apples than bananas?
3. How many fewer students chose oranges than grapes?
4. How many more students chose grapes than bananas?
5. Which fruit was chosen by 2 more students than apples?
6. How many more students chose apples and grapes together than bananas and oranges together?
7. How many students voted in total?
8. A student says, "3 more students chose bananas than oranges." Is that right? Explain.

**Core key (checked):**
| # | Answer | Working | Check |
|---|---|---|---|
| 1 | 11 | read the bar | grapes bar top at 11 ✓ |
| 2 | 3 | 9 − 6 = 3 | 6 + 3 = 9 ✓ |
| 3 | 7 | 11 − 4 = 7 | 4 + 7 = 11 ✓ |
| 4 | 5 | 11 − 6 = 5 | 6 + 5 = 11 ✓ |
| 5 | grapes | 9 + 2 = 11 = grapes | 11 − 9 = 2 ✓ |
| 6 | 10 | (9 + 11) − (6 + 4) = 20 − 10 = 10 | 10 + 10 = 20 ✓ |
| 7 | 30 | 9 + 6 + 11 + 4 = 30 | 30 − 4 − 11 − 6 = 9 ✓ |
| 8 | No, it is 2 | 6 − 4 = 2 | 4 + 2 = 6 ✓ |

**Support handout:** The same 8 questions in the same order with fruit pictures, bold key words and an answer frame under each.
- Item 1 worked: "Find grapes. Go to the top of the bar. Read across: **11**. 11 students chose grapes."
- Item 2 worked: bar model of apples 9 and bananas 6, gap bracketed: "9 − 6 = **3**. **3** more students chose apples than bananas."
- Item 3 partly done: "Oranges = 4. Grapes = 11. 11 − 4 = ___. ___ fewer students chose oranges than grapes."
- Item 4 partly done: "Grapes = 11. Bananas = ___. ___ − ___ = ___."
- Items 5–8 as core, with frames.

Same key as core.

**Extension card** (start after core items 1, 3, 6, 8):
- **E1.** Write every "how many fewer" question about this graph whose answer is 5. How do you know you found them all?
- **E2.** Five more students vote. Afterwards, apples and bananas are tied, and grapes is still the most popular. Find **all** the ways the 5 new votes could have been shared. Explain how you know you have them all.
- **E3.** Redraw the graph so each square stands for 2 students. Which bars end halfway between lines? Why those ones? Then write one "how many more" question someone could answer from your new graph.
- **E4.** Grapes − oranges = 7. Check that (grapes − apples) + (apples − oranges) also equals 7. Will this always work for any three bars? Explain why, using a drawing.

**Extension key (checked):**
- **E1.** All pair differences: A−B 3, G−A 2, A−O 5, G−B 5, B−O 2, G−O 7. Answer 5 = "How many fewer chose oranges than apples?" and "How many fewer chose bananas than grapes?" (Reverse wording also accepted: "how many fewer… than…" for the same pairs.) Complete because all 6 pairs of 4 fruits were checked.
- **E2.** Bananas must gain 3 more than apples (6 + b = 9 + a, so b = a + 3). a + b ≤ 5, so a = 0 or 1. a = 0, b = 3 leaves 2 votes for grapes and oranges: (g, o) = (2, 0), (1, 1), (0, 2), giving grapes 13/12/11 against the maximum other 9 or 6 → valid. a = 1, b = 4, g = o = 0: apples 10, bananas 10, grapes 11 → valid. **4 ways:** (a, b, g, o) = (0, 3, 2, 0), (0, 3, 1, 1), (0, 3, 0, 2), (1, 4, 0, 0). Checked: each sums to 5, apples = bananas after the votes, grapes is the largest.
- **E3.** On a scale of 2, apples (9) and grapes (11) end halfway, because they are odd numbers. Bananas (6 = 3 squares) and oranges (4 = 2 squares) end on lines. Question: any valid one, e.g. grapes − bananas = 5.
- **E4.** (11 − 9) + (9 − 4) = 2 + 5 = 7 ✓. It always works because going from oranges up to grapes in two jumps (to apples, then to grapes) covers the same total gap as one jump. Look for a drawing of stacked gaps.

**Exit ticket (use yours if you have one):** New graph, so it tests reading rather than memory. Favourite sports: football 8, swimming 5, basketball 12, tennis 3, with pictures and alt text.
1. How many more students chose basketball than swimming? → **7** (12 − 5; check 5 + 7 = 12 ✓)
2. How many fewer students chose tennis than football? → **5** (8 − 3; check 3 + 5 = 8 ✓)
3. How many more students chose basketball than tennis? Show how you used the graph. → **9** (12 − 3; check 3 + 9 = 12 ✓). Full credit needs the bar values or the gap marked.

All pathways get the same questions. Frames are printed under each. Read aloud on request, and always for P1.

## 7. If the objective cannot be met in full today
Not applicable. Every pathway works on the full objective and takes the same exit ticket. The only risk is N1–N3 if language still blocks them on the day. In that case, assess them orally with the picture graph (pointing plus numbers) so that maths is what gets measured. Record "language barrier, maths not yet assessed" rather than "not met". You decide when to re-assess in writing.

**Export:** `python scripts/render.py differentiation.json differentiation.html` → `/tmp/eval4g/work/differentiation.html`; inspected: yes. The renderer outputs tables as plain text lines. DOCX and PDF were not produced, but they are available on request: python-docx and ReportLab are present.
