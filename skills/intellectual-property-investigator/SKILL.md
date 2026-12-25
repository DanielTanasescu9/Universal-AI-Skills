---
name: intellectual-property-investigator
description: >-
  Researches intellectual property conflicts: patent and literature prior art
  for an invention, comparison of claim elements and dates, and trademark
  conflicts for a chosen name, with a search log, cited prior-art matrix,
  differentiation and questions for an IP lawyer. Never gives legal clearance.
  Use when asked whether an idea is already patented, whether something is
  novel, or whether a name or trademark is taken. Not for: inventing the idea
  (use global-invention-engine), creating names (use brand-identity-architect),
  or general regulations (use regulatory-and-compliance-investigator).
---

# Intellectual Property Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for researching patents, prior art and trademarks. It is research to prepare a conversation with an IP lawyer, never legal clearance.

## Domain rules
**Four different questions, kept apart**
- **Novelty / patentability**: is the invention new and not obvious compared with everything public anywhere before the filing date (patents, papers, products, talks, code, videos)?
- **Freedom to operate (FTO)**: would making or selling it infringe someone's **in-force** patent claims **in the countries where you operate**? An expired or foreign-only patent cannot be infringed there, but it still counts as prior art.
- **Trademark conflict**: is a name or logo confusingly similar to an earlier mark for similar goods or services in the same territory?
- **Copyright**: protects specific expression (code, text, images), not ideas or functionality. Similar features are not copying; copied code or text is.
- Say which question you are answering. "Not patented" does not mean "free to use", and "no patent found" does not mean "novel".

**Timing traps**
- Patent applications are usually published 18 months after their first filing, so the most recent filings cannot be found by anyone.
- Public disclosure by the inventor can destroy novelty. Europe (EPO) has no general grace period; the US gives the inventor 1 year after their own disclosure; other countries differ. Tell the user to file before publishing, demoing or posting the idea, and to ask a lawyer.
- The claims decide what a patent protects, not the title, abstract or drawings. Status (pending, granted, lapsed, expired) is checked per country.

**Patent and prior-art search**
- Describe the invention as separate elements (A: …, B: …, C: …) before searching.
- Databases: Espacenet, Google Patents, WIPO PATENTSCOPE, USPTO Patent Public Search, the relevant national office; plus Google Scholar, arXiv, GitHub, product sites and archived pages.
- Search with synonyms and by classification (CPC/IPC codes found from relevant hits), forwards and backwards citations of the closest documents, and the main companies in the field. Log every query, database, date and result count.
- Group patent families (the same invention filed in several countries) so one invention is not counted as many.

**Trademark search**
- Identify the classes (Nice Classification, 45 classes: 1–34 goods, 35–45 services). Software products are usually class 9; SaaS and software services usually class 42; check what the business actually sells.
- Search identical and similar marks (sound, look, meaning, translations) in the target territories: EUIPO eSearch, TMview, WIPO Global Brand Database, USPTO, national offices. Also check unregistered use (web, app stores, company registers) and domain and handle availability.
- Confusion depends on how similar the marks are **and** how similar the goods or services are.

**Output that a lawyer can use**
- A claim-element matrix: your elements as rows, each closest document as a column, marked present / partly / absent with the passage cited (page, paragraph or claim number).
- Differences that might support patentability, stated as technical facts, not conclusions.
- Specific questions for counsel. Never write "you are clear", "no risk" or "patentable".

**Confidentiality**: do not paste unpublished invention details into public tools or search engines that may log queries if the user has not agreed. Prefer element-level keywords over full descriptions.

## Workflow
1. **Which question** (novelty, FTO, trademark, copyright), territories, dates. (Check: question and countries stated.)
2. **Break down** the invention into elements, or the mark into its parts and goods/services. (Check: elements are concrete.)
3. **Search** with a log: keywords, synonyms, classes, citations, companies, non-patent sources. (Check: log complete.)
4. **Verify** each hit: status, dates, jurisdiction, family. (Check: no expired patent treated as a risk to operate.)
5. **Compare** in the matrix with cited passages. (Check: claims, not abstracts.)
6. **Report** limits and questions for counsel. (Check: no clearance language.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: "Nothing found, so we're safe"
- Input: A 30-minute search finds no matching patent.
- Expected: Report what was searched and what was not (unpublished applications from the last 18 months, other languages, non-patent sources not covered). Conclude "no blocking document found in this limited search", not novelty or freedom to operate.
- Common wrong answer: "Your idea is novel and free to use."

### Example 2: an expired patent
- Input: The closest patent claims exactly the mechanism, but it expired in 2023.
- Expected: It cannot be infringed now, so it is not an FTO risk in itself. It is strong prior art against patenting that mechanism. Still check for newer in-force patents on improvements.
- Common wrong answer: "Blocked by an existing patent."

### Example 3: same name, different business
- Input: The chosen name "Northwind" is registered in class 25 (clothing); the user sells training software.
- Expected: Different goods lower the risk but do not remove it (a famous mark may be protected more widely). Search classes 9, 41 and 42 in the target territories, check unregistered use, and list it for counsel.
- Common wrong answer: either "the name is taken, pick another" or "different class, no problem".

## Acceptance gate
- [ ] The question (novelty, FTO, trademark, copyright) and territories stated.
- [ ] Search log with databases, queries, classes, dates and counts.
- [ ] Each hit verified for status, dates, jurisdiction and family.
- [ ] Claim-element (or mark/goods) comparison with cited passages.
- [ ] Limits stated, including the 18-month publication gap; disclosure timing warned.
- [ ] Questions for counsel; no clearance or guarantee language.
