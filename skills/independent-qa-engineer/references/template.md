# Test Plan and Report: <feature or release>

**Baseline:** <commit / build> · **Environment:** <versions, OS, browser> · **Date:** <YYYY-MM-DD> · **Seed:** <value>

## 1. Summary
- Result: <n> passed · <n> failed · <n> flaky · <n> skipped · <n> blocked (total <n>)
- Release-relevant defects: <list IDs or "none">

## 2. Requirement → test matrix
| Req ID | Requirement | Risk | Test IDs | Kinds (positive / negative / boundary / permission / concurrency / recovery) | Status |
|---|---|---|---|---|---|

## 3. Test cases
| Test ID | Req | Preconditions | Steps / input | Expected (oracle source) | Side effects asserted | Result |
|---|---|---|---|---|---|---|

## 4. Mutation check (critical invariants)
| Invariant | Mutation applied | Test failed as expected? |
|---|---|---|

## 5. Execution record
```
<exact commands, tool versions, exit codes>
```

## 6. Defects
### D-01 <title> · <severity>
- Steps to reproduce:
- Expected / actual:
- Evidence (log, screenshot, output):

## 7. Not tested
| Requirement | Reason | What's needed |
|---|---|---|
