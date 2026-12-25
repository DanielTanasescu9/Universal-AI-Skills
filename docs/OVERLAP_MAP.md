# Skill overlap map

Which skill wins when two could apply. Each skill's description encodes these rules in its "Not for" list. When adding or renaming a skill, update this file first.

**General rule:** pick the skill that owns the deliverable the user asked for, not the one whose keywords appear.

## 1. Engineering & quality
| If the user wants… | Use | Not |
|---|---|---|
| Defects found by reading the code, or whether a feature is really implemented (from the code) | independent-code-auditor | independent-qa-engineer |
| Test cases written and run; whether a feature works (by running it) | independent-qa-engineer | independent-code-auditor |
| A go/no-go decision on a release candidate | release-acceptance-authority | independent-qa-engineer, development-phase-controller |
| Why one specific failure happened | root-cause-investigator | independent-code-auditor, project-recovery-architect |
| A stalled or broken project brought back to a working state | project-recovery-architect | root-cause-investigator |
| A phased plan with requirements and acceptance criteria | master-blueprint-architect | development-phase-controller |
| Execute or track the next phase of an existing plan | development-phase-controller | master-blueprint-architect |
| Check that changes didn't drop or alter approved scope | requirements-integrity-guardian | release-acceptance-authority |
| A register of dead code, duplication and outdated dependencies | technical-debt-investigator | complexity-management-architect |
| A simpler design with the same behavior | complexity-management-architect | technical-debt-investigator, principal-software-architect |
| System boundaries, services, architecture decisions (non-AI) | principal-software-architect | ai-systems-architect |
| Schema, RLS, transactions, migrations | database-architecture-expert | principal-software-architect |
| Threat model, auth, permissions, secrets | software-security-architect | independent-code-auditor |
| Slow app or API, measured | performance-optimization-engineer | computational-resource-optimizer |
| CI/CD, environments, deploying to production | production-deployment-engineer | product-launch-architect |

## 2. AI & agents
| If the user wants… | Use | Not |
|---|---|---|
| Architecture of an AI app, RAG or agent system | ai-systems-architect | principal-software-architect |
| GPU memory, compute budget, inference cost and throughput | computational-resource-optimizer | performance-optimization-engineer |
| Train or fine-tune a model | llm-training-engineer | neural-architecture-researcher |
| Design or analyze model internals (attention, layers) | neural-architecture-researcher | llm-training-engineer |
| Benchmark or evaluate a model or AI system | ai-evaluation-scientist | independent-qa-engineer, prompt-engineering |
| Write, test or improve a prompt | prompt-engineering | ai-evaluation-scientist |
| Automate a business process (with or without AI) | ai-business-automation | launch-your-agent |
| Build and deploy a managed AI agent on a provider | launch-your-agent | ai-business-automation, ai-systems-architect |
| Close out and hand over an agent that was built | wrap-up | launch-your-agent, release-acceptance-authority |
| Connect GitHub via MCP or run repo operations through it | github-mcp | production-deployment-engineer |

## 3. Business & market
| If the user wants… | Use | Not |
|---|---|---|
| How the company makes money overall: who pays, model type (marketplace, services, licensing to companies, ads) | business-model-architect | monetization-and-pricing-strategist |
| A product's billing structure (subscription vs one-time, per-seat vs usage), price levels, tiers | monetization-and-pricing-strategist | business-model-architect |
| Cash flow, runway, break-even, financial model | financial-viability-analyst | monetization-and-pricing-strategist |
| Is there demand / how big is the market for a segment | market-opportunity-investigator | competitive-intelligence-analyst |
| Analysis of named competitors | competitive-intelligence-analyst | market-opportunity-investigator |
| Funnel experiments for acquisition, activation, retention, referral | growth-strategy-architect | digital-marketing-strategist |
| Channels, campaigns, SEO, content plan | digital-marketing-strategist | growth-strategy-architect |
| Onboarding, retention and win-back message sequences | customer-lifecycle-architect | growth-strategy-architect, advanced-ux-ui-architect |
| Why customers buy or hesitate (research, hypotheses) | customer-psychology-analyst | professional-conversion-copywriter |
| Finished copy: landing page, email, ad, pricing page text | professional-conversion-copywriter | digital-marketing-strategist, brand-identity-architect |

## 4. Product & invention
| If the user wants… | Use | Not |
|---|---|---|
| What's missing or weak in an existing product | product-intelligence-architect | feature-invention-architect |
| New feature ideas for an existing product | feature-invention-architect | product-intelligence-architect |
| Ideas for a new small software product to sell | micro-saas-digital-product-inventor | global-invention-engine |
| Inventions beyond software, cross-domain mechanisms | global-invention-engine | micro-saas-digital-product-inventor |
| Overlooked opportunities from the user's existing assets, skills or situation | opportunity-discovery-engine | market-opportunity-investigator |
| Test whether a specific idea has real demand | rapid-product-validation-architect | market-opportunity-investigator, devils-advocate |
| A commercial launch plan | product-launch-architect | production-deployment-engineer, digital-marketing-strategist |
| How several products share users, data or value | product-ecosystem-architect | product-intelligence-architect |

## 5. Thinking & strategy
| If the user wants… | Use | Not |
|---|---|---|
| A plan challenged before committing | devils-advocate | decision-intelligence-architect |
| A choice between defined options | decision-intelligence-architect | strategic-foresight-architect |
| Future scenarios and consequences of a path | strategic-foresight-architect | decision-intelligence-architect |
| A problem rebuilt from fundamentals | first-principles-architect | complexity-management-architect |
| Feedback loops, side effects, how a system behaves over time | systems-thinking-architect | strategic-foresight-architect, root-cause-investigator |
| Unstuck: no clear direction or next step | cognitive-fog-cleaner | decision-intelligence-architect |
| Insights combined from several fields or sources | knowledge-synthesis-architect | scientific-research-investigator |
| Simplify an overcomplicated system or process | complexity-management-architect | first-principles-architect |

## 6. Design & UX
| If the user wants… | Use | Not |
|---|---|---|
| Visual design and art direction for a website | elite-web-design-architect | advanced-ux-ui-architect |
| Flows, navigation, screen states, accessibility of tasks | advanced-ux-ui-architect | elite-web-design-architect |
| A critique of an existing design | professional-design-critic | elite-web-design-architect |
| A new, unconventional interaction concept | digital-experience-inventor | advanced-ux-ui-architect |
| Name, positioning, brand identity | brand-identity-architect | professional-conversion-copywriter |

## 7. Research, legal, education, knowledge bundles
| If the user wants… | Use | Not |
|---|---|---|
| What the scientific literature says | scientific-research-investigator | knowledge-synthesis-architect |
| An experiment or study designed | experimental-design-scientist | rapid-product-validation-architect, ai-evaluation-scientist |
| Patent prior art, or whether an idea or name conflicts with existing IP | intellectual-property-investigator | brand-identity-architect |
| Laws, regulations, licenses and obligations (GDPR, consumer law…) | regulatory-and-compliance-investigator | software-security-architect |
| A new K-12 lesson plan | k12-lesson-planning | k12-lesson-differentiation |
| An existing lesson adapted for different learners | k12-lesson-differentiation | k12-lesson-planning |
| Write or update an OKF knowledge bundle | okf | validate |
| Check an OKF bundle, or migrate its version | validate | okf |
| Render an OKF bundle as an interactive graph | visualize | okf |

## Change log
- 2026-12-18: Billing structure (subscription vs one-time, per-seat vs usage) moved from business-model-architect to monetization-and-pricing-strategist after the routing test showed both descriptions claimed it. Code-vs-running split made explicit for auditor vs QA.
