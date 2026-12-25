# OKF Bundle: <name>

**OKF version:** 0.3 · **Date:** <YYYY-MM-DD> · **Sources read:** <list>

## 1. Concept inventory
| Concept file | type | Source(s) | Verified? |
|---|---|---|---|

## 2. Root index.md
```markdown
---
okf_version: "0.3"
title: <bundle title>
description: <one line>
---
# <title>
## <domain>
- [<Concept>](<folder>/<concept>.md) - <description>
```

## 3. Concept file pattern
```markdown
---
type: <Type>
title: <Title>
description: <one line>
sources:
  - id: <short-id>
    resource: <URL, bundle path, or "statement by <who>">
    title: <label>
generated: { by: "<tool>/<version>", at: "<YYYY-MM-DDThh:mm:ssZ>" }
status: <draft | stable | deprecated>
# superseded_by: <path>.md   (only with status: deprecated)
---
# <Title>
<What it is. How it is used. Caveats.> A sourced claim.[^<short-id>]
Unverified: <anything not confirmed, with where it was inferred from>
## Related
- [<Other>](<path>.md)

[^<short-id>]: <source label>
```

## 4. log.md entry
```markdown
## <YYYY-MM-DD>
- <what changed and why>
```

## 5. Checks
| Check | Command | Result (passed / failed / not run) |
|---|---|---|
| Structure | `python scripts/bundle_tool.py check <bundle>` | |
| Conformance | OKF reference validator `validate.py <bundle>` | |

## 6. Open questions
