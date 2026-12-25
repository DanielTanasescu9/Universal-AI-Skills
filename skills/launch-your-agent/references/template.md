# Agent Launch: <agent name>

**Provider:** <...> (docs checked <YYYY-MM-DD>) · **Status:** spec only / sandbox tested / launched

## 1. Job definition
- Job (one sentence) · inputs · outputs
- Forbidden actions:
- Budget per run (tokens, money, time):
- Identity (account it acts as):
- Stop condition:

## 2. Capability matrix
| Tool | Read / write | Resources | Approval needed | Credential (least privilege) |
|---|---|---|---|---|

## 3. Manifest (no secrets)
```yaml
<provider-neutral config>
```

## 4. Provider translation
| Manifest item | Provider setting / API | Source (doc + date) |
|---|---|---|

## 5. Tests (sandbox, synthetic data)
| Case | Expected | Result |
|---|---|---|
| Success path | | |
| Connector missing / failing | | |
| Timeout | | |
| Duplicate request | | |
| Prompt injection in content | | |
| Budget exhausted | | |
| Ambiguous input | | |

## 6. Launch
- Authorization: <who, when>
- Remote IDs (read back): <...>
- Scope / audience at start:
- Kill switch · rollback version · monitoring
