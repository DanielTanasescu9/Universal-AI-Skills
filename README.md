<div align="center">

# Universal AI Skills

### 64 specialist skills for AI assistants. Free and open source.

**Expert workflows, worked examples and templates for Claude, ChatGPT and other instruction-following AI.**

![Skills](https://img.shields.io/badge/Skills-64-2563EB?style=for-the-badge)
![Release](https://img.shields.io/badge/Release-v2.0.0-059669?style=for-the-badge)
![Runtime](https://img.shields.io/badge/Runtime-Claude%20%7C%20ChatGPT%20%7C%20others-7C3AED?style=for-the-badge)
![License](https://img.shields.io/badge/License-Apache%202.0-EA580C?style=for-the-badge)

[Explore skills](#skill-directory) · [Install](#getting-started) · [License](#license) · [Verify a copy](#release-integrity) · [Changelog](CHANGELOG.md)

Created by **[Daniel Tanasescu](https://github.com/DanielTanasescu9)**

</div>

---

## Overview

Universal AI Skills is a collection of 64 skills: packaged instructions that turn a general AI assistant into a specialist for one kind of job, such as auditing code, designing an experiment, pricing a product or planning a lesson. **The whole collection is free**, under the Apache License 2.0.

Each skill contains:

| Part | What it gives the AI |
| --- | --- |
| A precise description | When to use the skill, and which neighbouring skill to use instead (so the right one is picked) |
| Domain rules | The specifics an expert knows: standards, thresholds, common traps, what must be verified |
| A workflow with checks | Steps in order, each with a check before moving on |
| Three worked examples | Realistic inputs, the expected answer and the common wrong answer |
| A deliverable template | The structure of the finished output |
| An acceptance gate | The checklist the answer must pass before it is handed over |
| Scripts, where useful | Small tested tools, for example a WCAG contrast checker, a sample-size calculator, a GPU memory estimator, an OKF bundle checker |

These are instructions and resources for an AI, not trained models or services. The AI still does the work; the skill makes it do the work the way a careful specialist would.

## Skill directory

The [overlap map](docs/OVERLAP_MAP.md) says which skill to use when two could apply.

### Software engineering & quality (15)

| Skill | What it does |
| --- | --- |
| [Complexity Management Architect](skills/complexity-management-architect/SKILL.md) | Removes accidental complexity while keeping security, data integrity and behavior |
| [Database Architecture Expert](skills/database-architecture-expert/SKILL.md) | Schemas, constraints, RLS, concurrency-safe writes, indexes and zero-downtime migrations (PostgreSQL/Supabase) |
| [Development Phase Controller](skills/development-phase-controller/SKILL.md) | Runs one authorized phase at a time with gate evidence and an honest phase ledger |
| [Independent Code Auditor](skills/independent-code-auditor/SKILL.md) | Finds real defects across a codebase with file-and-line evidence and reproduction steps |
| [Independent QA Engineer](skills/independent-qa-engineer/SKILL.md) | Requirement-based test design and execution with mutation checks and an honest test record |
| [Master Blueprint Architect](skills/master-blueprint-architect/SKILL.md) | Phased blueprint with testable requirements, vertical slices, traceability and risks |
| [Performance Optimization Engineer](skills/performance-optimization-engineer/SKILL.md) | Measured latency and throughput work: percentiles, profiling and one change at a time |
| [Principal Software Architect](skills/principal-software-architect/SKILL.md) | Architecture decisions sized to the problem, with quality scenarios, contracts and ADRs |
| [Production Deployment Engineer](skills/production-deployment-engineer/SKILL.md) | Deployment runbooks: environments, secrets inventory, migrations, smoke tests and rollback |
| [Project Recovery Architect](skills/project-recovery-architect/SKILL.md) | Recovers broken or stalled projects: preserve, find last good, triage, recover in checkpoints |
| [Release Acceptance Authority](skills/release-acceptance-authority/SKILL.md) | Independent go/no-go on a frozen release candidate with gate evidence and blockers |
| [Requirements Integrity Guardian](skills/requirements-integrity-guardian/SKILL.md) | Catches dropped, stubbed or unapproved scope changes with a traceability matrix |
| [Root Cause Investigator](skills/root-cause-investigator/SKILL.md) | Evidence-based diagnosis: timeline, competing hypotheses, reproduction and proven fixes |
| [Software Security Architect](skills/software-security-architect/SKILL.md) | Defensive threat model, auth, tenant isolation, secrets and abuse controls with an access matrix and retest plan |
| [Technical Debt Investigator](skills/technical-debt-investigator/SKILL.md) | Debt register with hotspots, dependency status, proven reachability and safe refactor steps |

### AI engineering & agents (10)

| Skill | What it does |
| --- | --- |
| [AI Business Automation](skills/ai-business-automation/SKILL.md) | Business process automation with approval gates, idempotency, consent checks and real ROI |
| [AI Evaluation Scientist](skills/ai-evaluation-scientist/SKILL.md) | AI evaluations with frozen test sets, calibrated judges, paired stats and hard safety gates |
| [AI Systems Architect](skills/ai-systems-architect/SKILL.md) | Designs AI apps, RAG and agents with permission filtering, tool controls, limits and evals |
| [Computational Resource Optimizer](skills/computational-resource-optimizer/SKILL.md) | GPU and memory budgets for AI inference and training, with arithmetic and an estimator |
| [GitHub MCP](skills/github-mcp/SKILL.md) | GitHub MCP setup and repo operations with least privilege, approvals and verified results |
| [Launch Your Agent](skills/launch-your-agent/SKILL.md) | Builds and launches AI agents with a capability matrix, failure tests and a kill switch |
| [LLM Training Engineer](skills/llm-training-engineer/SKILL.md) | Fine-tuning and training runs: data rights, chat templates, budgets, full checkpoints, real evals |
| [Neural Architecture Researcher](skills/neural-architecture-researcher/SKILL.md) | Model geometry, parameter accounting and fair, matched-budget architecture experiments |
| [Prompt Engineering](skills/prompt-engineering/SKILL.md) | Prompts built from a contract and a test set, improved one change at a time |
| [Wrap Up](skills/wrap-up/SKILL.md) | Closes out an agent build: verified resources, acceptance matrix, cleanup list and handover |

### Business, marketing & growth (10)

| Skill | What it does |
| --- | --- |
| [Business Model Architect](skills/business-model-architect/SKILL.md) | How a business or free project creates and captures value, tested on real unit economics |
| [Competitive Intelligence Analyst](skills/competitive-intelligence-analyst/SKILL.md) | Dated competitor evidence: verified vs claimed features, normalized prices, real differentiation |
| [Customer Lifecycle Architect](skills/customer-lifecycle-architect/SKILL.md) | Behavior-triggered lifecycle messages with send-time consent checks and safe sending |
| [Customer Psychology Analyst](skills/customer-psychology-analyst/SKILL.md) | Why customers buy or hesitate, from honest research and truthful responses to objections |
| [Digital Marketing Strategist](skills/digital-marketing-strategist/SKILL.md) | Focused channel plans, useful content and honest measurement with spend limits |
| [Financial Viability Analyst](skills/financial-viability-analyst/SKILL.md) | Cash-flow models, break-even and runway with scenarios; cash kept separate from profit |
| [Growth Strategy Architect](skills/growth-strategy-architect/SKILL.md) | Funnel bottlenecks, retention-first growth and experiments with guardrails and stop rules |
| [Market Opportunity Investigator](skills/market-opportunity-investigator/SKILL.md) | Evidence of real demand ranked by strength, with bottom-up market sizing and a next test |
| [Monetization and Pricing Strategist](skills/monetization-and-pricing-strategist/SKILL.md) | Prices, tiers and subscription vs one-time, with a net-revenue waterfall, break-even and real willingness-to-pay tests |
| [Professional Conversion Copywriter](skills/professional-conversion-copywriter/SKILL.md) | Conversion copy built on a claim ledger, with no invented proof and clear terms |

### Product & invention (8)

| Skill | What it does |
| --- | --- |
| [Feature Invention Architect](skills/feature-invention-architect/SKILL.md) | Invents feature mechanisms from real friction, costs them fully and proves them small |
| [Global Invention and Innovation Engine](skills/global-invention-engine/SKILL.md) | Cross-domain inventions as mechanisms, with limits, prior art and a falsifiable test |
| [Micro-SaaS and Digital Product Inventor](skills/micro-saas-digital-product-inventor/SKILL.md) | Small, buildable product ideas for specific buyers, with safe light architectures |
| [Opportunity Discovery Engine](skills/opportunity-discovery-engine/SKILL.md) | Finds opportunities in what you already have, each with a payer, a path and a cheap test |
| [Product Ecosystem Architect](skills/product-ecosystem-architect/SKILL.md) | Connects several products safely: shared services with blast radius, consent and contracts |
| [Product Intelligence Architect](skills/product-intelligence-architect/SKILL.md) | Finds what's absent, hidden or broken in a product, by user job, with measured priorities |
| [Product Launch Architect](skills/product-launch-architect/SKILL.md) | Launch readiness gates, payment-to-fulfilment checks, channels and bad-scenario plans |
| [Rapid Product Validation Architect](skills/rapid-product-validation-architect/SKILL.md) | Tests real demand with pre-set thresholds and the strongest commitment you can afford |

### Thinking, strategy & decisions (7)

| Skill | What it does |
| --- | --- |
| [Cognitive Fog Cleaner](skills/cognitive-fog-cleaner/SKILL.md) | Gets you unstuck: names the block, maps what's known, gives three paths and one next step |
| [Decision Intelligence Architect](skills/decision-intelligence-architect/SKILL.md) | Chooses between options: constraints first, sensitivity, reversibility and a reversible first step |
| [Devil's Advocate](skills/devils-advocate/SKILL.md) | Steelman, load-bearing assumptions, premortem and a verdict with kill criteria and the cheapest test |
| [First Principles Architect](skills/first-principles-architect/SKILL.md) | Rebuilds problems from hard constraints, questions conventions safely, tests the cheapest assumption |
| [Knowledge Synthesis Architect](skills/knowledge-synthesis-architect/SKILL.md) | Synthesizes sources honestly: independent evidence, kept contradictions, labelled conclusions |
| [Strategic Foresight and Scenario Architect](skills/strategic-foresight-architect/SKILL.md) | Scenario paths as causal chains, robustness over upside, staged decisions with gates |
| [Systems Thinking Architect](skills/systems-thinking-architect/SKILL.md) | Maps stocks, flows, loops and delays to find leverage and side effects over time |

### Design & UX (5)

| Skill | What it does |
| --- | --- |
| [Advanced UX/UI Product Architect](skills/advanced-ux-ui-architect/SKILL.md) | Task flows with every screen state, recovery and WCAG 2.2 accessibility built in |
| [Brand Identity Architect](skills/brand-identity-architect/SKILL.md) | Brand strategy, screened names, a visual identity system and a voice guide |
| [Digital Experience Inventor](skills/digital-experience-inventor/SKILL.md) | New interaction mechanisms tested against a conventional baseline, with accessible fallbacks |
| [Elite Web Design Architect](skills/elite-web-design-architect/SKILL.md) | Original visual directions, tokens and responsive specs built on real content and checked contrast |
| [Professional Design Critic](skills/professional-design-critic/SKILL.md) | Evidence-based design reviews: severity, measured contrast, fixes and what stays unverified |

### Research, legal, education & knowledge bundles (9)

| Skill | What it does |
| --- | --- |
| [Experimental Design Scientist](skills/experimental-design-scientist/SKILL.md) | Falsifiable, pre-planned experiments with sample size, SRM checks and decision thresholds |
| [Intellectual Property Investigator](skills/intellectual-property-investigator/SKILL.md) | Logged prior-art and trademark searches with claim matrices and questions for counsel |
| [K-12 Lesson Differentiation](skills/k12-lesson-differentiation/SKILL.md) | Support, core and extension pathways for the same objective, tied to observed barriers |
| [K-12 Lesson Planner](skills/k12-lesson-planning/SKILL.md) | Timed, objective-led lessons with teacher script, checked answer key and verified standards |
| [OKF Bundle Author](skills/okf/SKILL.md) | One-concept-per-file OKF 0.3 bundles with sourced facts, indexes, change log and checks |
| [Regulatory and Compliance Investigator](skills/regulatory-and-compliance-investigator/SKILL.md) | Cited, dated obligation register with controls, evidence, owners and counsel questions |
| [Scientific Research Investigator](skills/scientific-research-investigator/SKILL.md) | Logged literature search, verified citations, study appraisal and graded certainty |
| [OKF Bundle Validator](skills/validate/SKILL.md) | OKF 0.3 structure and conformance checks with spec-correct severities and safe migration |
| [OKF Graph Visualizer](skills/visualize/SKILL.md) | Offline interactive graph of an OKF bundle with orphan, hub and broken-link analysis |

## Getting started

Download from the [latest release](https://github.com/DanielTanasescu9/Universal-AI-Skills/releases/latest):

| File | Use it for |
| --- | --- |
| `<skill-name>.zip` | One skill. The same file works for Claude, ChatGPT and other runtimes |
| `UNIVERSAL_AI_SKILLS-<version>.zip` | All 64 skills plus this README, the changelog and the license |
| `SHA256SUMS` | Checksums to [verify your download](#release-integrity) |

**Claude (claude.ai, desktop):** turn on Settings › Capabilities › "Code execution and file creation". Open **Plugins** (claude.ai/plugins), select **Add › Upload plugin** and upload a skill's zip. Upload each skill you want separately.

**Claude Code:** unzip a skill into `~/.claude/skills/` (for you) or `.claude/skills/` in a project, so that you have `.claude/skills/<skill-name>/SKILL.md`.

**ChatGPT (Business, Enterprise, Healthcare, Edu):** in the sidebar select **Plugins**, open the **Skills** tab, then **Add › Upload from your computer** and choose a skill's zip (one skill per upload). Your workspace admin may need to allow skill uploads.

**Other assistants and local models:** give the model the skill's `SKILL.md` plus the files it links (`references/standards.md`, `references/template.md` and any `scripts/`) as instructions or attached files. See `AI_RUNTIME_COMPATIBILITY.md` inside each skill.

Then just describe your task. The assistant picks the skill from its description, or you can name it:

> Use the Independent Code Auditor skill on this repository. Report only defects you can show with file and line, and say which checks you actually ran.

Install only skills you have read and trust, and give an assistant tools and access only when the task needs them.

## Repository structure

```text
README.md, CHANGELOG.md, LICENSE, NOTICE, SHA256SUMS, VERSION
skills/<skill-name>/        # each skill's own files: SKILL.md, agents/openai.yaml, references/, scripts/
shared/                     # files added to skills at build time: STANDARDS.md (→ references/standards.md),
                            #   LICENSE, NOTICE, AI_RUNTIME_COMPATIBILITY.md, shared scripts
tools/                      # check.py (lint), build.py (reproducible zips), verify.py (checksums)
docs/                       # OVERLAP_MAP.md (which skill to use when two could apply)
evals/                      # held-out test cases, hidden criteria, answers and grading for every skill
```

Shared files are added when the skills are built, so a few links inside `skills/<name>/SKILL.md` (such as `references/standards.md`) work in the zips, not when browsing this repository. To build yourself: `pip install pyyaml`, then `python tools/build.py`.

## License

![License](https://img.shields.io/badge/License-Apache%202.0-EA580C?style=flat-square)
![Price](https://img.shields.io/badge/Price-Free-059669?style=flat-square)

Version 2 is licensed under the [Apache License, Version 2.0](LICENSE). In short:

| You may | You must |
| --- | --- |
| Use the skills for any purpose, including at work | Keep the copyright notice, the [LICENSE](LICENSE) and the [NOTICE](NOTICE) file in copies you share |
| Copy, change and share them | State in changed files that you changed them |
| Include them in your own projects | Not use the author's name to endorse your version |

The license comes without warranty. Read the full [LICENSE](LICENSE) for the exact terms.

**Creator:** Daniel Tanasescu · [GitHub](https://github.com/DanielTanasescu9)

Version 1 (release R10 and earlier, tag `v1-final`) stays under its original license, Creative Commons BY-NC 4.0.

## Release integrity

The only official source is **[github.com/DanielTanasescu9/Universal-AI-Skills](https://github.com/DanielTanasescu9/Universal-AI-Skills)**. Universal AI Skills is free. If you paid for it, or got it from anywhere else, check it before use.

Every release publishes a `SHA256SUMS` file in this repository. It lists the SHA-256 checksum of every official zip: the full collection and each single skill.

| What you have | What a match proves |
| --- | --- |
| A zip whose checksum is listed in the official `SHA256SUMS` | It is byte-for-byte the file published here: nothing added, removed or changed |
| A zip whose checksum is not listed | It is not an official file. Do not use it; download it again from this repository |

> Always compare against the `SHA256SUMS` in this repository, not a copy that came with your download. Anyone who changes a zip can also change a checksum file shipped next to it.

### Check one file

Windows PowerShell:

```powershell
(Get-FileHash .\okf.zip -Algorithm SHA256).Hash
```

Linux:

```bash
sha256sum okf.zip
```

macOS:

```bash
shasum -a 256 okf.zip
```

Find the file name in the official `SHA256SUMS` and compare the two values. Upper and lower case do not matter.

### Check every file in a folder

Put the official `SHA256SUMS` in the folder with your downloads and run:

Windows PowerShell:

```powershell
Get-Content .\SHA256SUMS | ForEach-Object { $h, $f = $_ -split '  ', 2; if (Test-Path $f) { if ((Get-FileHash $f -Algorithm SHA256).Hash.ToLower() -eq $h) { "OK        $f" } else { "MISMATCH  $f" } } }
```

Linux:

```bash
sha256sum -c SHA256SUMS --ignore-missing
```

macOS:

```bash
shasum -a 256 -c SHA256SUMS --ignore-missing
```

Any platform with Python 3.9+, from a clone of this repository:

```bash
python tools/verify.py DOWNLOAD_FOLDER --sums SHA256SUMS
```

If your Mac's `shasum` does not know `--ignore-missing`, use the Python command.

Every line must say `OK` (or `match`). A `MISMATCH` means the file is not the official one.

### Rebuild from source (strongest check)

Builds are reproducible: the same source always produces the same zips, byte for byte. Anyone can rebuild the release and compare it with the published checksums:

```bash
git clone https://github.com/DanielTanasescu9/Universal-AI-Skills
cd Universal-AI-Skills
git checkout v2.0.0          # the release tag you want to check
pip install pyyaml
python tools/verify.py --rebuild --sums SHA256SUMS
```

A full match proves that the published zips contain exactly the source in this repository at that tag.

### Limits

- A checksum proves a file is identical to the published one. It does not prove the content is safe or correct for your use. Read a skill before you give it tools or access.
- GitHub's automatic "Source code (zip)" download is made by GitHub, not by the build, so its checksum is not in `SHA256SUMS`.
- Releases before v2 (R10 and earlier) used CC BY-NC 4.0 and a single published checksum. Their checksums are not in v2's `SHA256SUMS`.

## Quality and limitations

Every skill was rewritten for v2 and tested before release:

- **Held-out tests:** each of the 64 skills answered at least one new, realistic task it had never seen. A separate agent that saw only the built skill wrote the answer. An independent grader then marked it against hidden criteria, with "partly met" counted as a fail, and recomputed every number. Skills that failed were fixed and tested again until they passed. All cases, criteria, answers and grades are in [`evals/`](https://github.com/DanielTanasescu9/Universal-AI-Skills/tree/main/evals).
- **Routing test:** 202 realistic requests were run to check that the right skill gets picked; the 3 that went to the wrong skill were fixed and retested.
- **Facts and scripts:** time-sensitive facts (for example EU AI Act dates, OKF 0.3 rules, WCAG 2.2 thresholds) were checked against official sources in December 2026, and every bundled script was tested against reference values.

Limits you should know:

- Tests ran with Claude models. The skills follow the open Agent Skills format and are designed for other assistants, but results on other models were not tested here.
- One or two test cases per skill show the skill works on realistic tasks. They do not prove it is right for every task.
- Laws, prices, standards and tools change. Skills tell the assistant to check current sources, but review high-impact output yourself. Legal, compliance and IP skills prepare questions for a qualified professional; they are not legal advice.

## Feedback and contributions

Open an issue to report a defect, propose an improvement or describe a compatibility problem. Include the skill name, the assistant you used, what you asked and what you expected. Never include secrets or private data.

To change a skill: edit `skills/<name>/` (or `shared/` for rules used by all skills), run `python tools/check.py`, and keep the license and notice in what you share.

---

<div align="center">

**Universal AI Skills** · Created by [Daniel Tanasescu](https://github.com/DanielTanasescu9)

Specialist workflows for AI. Free for everyone.

</div>
