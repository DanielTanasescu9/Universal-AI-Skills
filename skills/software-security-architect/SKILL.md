---
name: software-security-architect
description: >-
  Defensive security review and design for web apps, APIs and SaaS: threat model,
  authentication and session handling, object-level authorization, tenant
  isolation, secrets exposure, injection, SSRF, uploads, webhooks and abuse
  limits, with an access matrix, findings and a retest plan. Use when asked to
  secure an app, review auth or permissions, check for data leaks between users,
  or threat-model a feature before building it. Only for systems the user owns
  or is authorized to test. Not for: general bug hunting (use
  independent-code-auditor), table-level schema and RLS design (use
  database-architecture-expert), or GDPR and other legal compliance (use
  regulatory-and-compliance-investigator).
---

# Software Security Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the security rules.

## Domain rules
Check current guidance (OWASP Top 10, OWASP API Security Top 10, OWASP ASVS, and the framework's own security docs) when a research tool is available, and record the version you used.

**Authorization: the highest-yield area**
- Enforce on the server for **every** request and **every object**: "is this user allowed this action on this specific record?" Broken object-level authorization (IDOR/BOLA) tops the OWASP API list for a reason.
- Deny by default. Build an actor × action × resource matrix covering at least: anonymous, normal user, the owner, a user in **another tenant**, a disabled or deleted user, an admin, and service/background identities.
- Hidden UI is not access control. Every API route is reachable directly.
- Never take `role`, `tenant_id`, `user_id`, `price` or `is_admin` from the request body; derive them from the session and server-side data (mass assignment).
- Return 404 rather than 403 for other tenants' objects when existence itself is sensitive.
- Name failure behavior precisely. **Fail closed** = an error denies access (a crash that returns 500 is fail-closed, but still a reliability bug). **Fail open** = an error grants access (e.g. `catch { return next() }` in an auth check). Only fail-open is a security finding in itself.

**Authentication and sessions**
- Passwords: argon2id, scrypt or bcrypt with a work factor. Never MD5, SHA-1 or plain SHA-256.
- Rate-limit login, sign-up, password reset and OTP endpoints. Give the same response for "no such user" and "wrong password" (no account enumeration).
- Reset and magic-link tokens: random, single-use, short expiry, stored hashed.
- JWTs: `decode` only parses; only `verify` checks the signature. Verify with an algorithm fixed on the server (reject `alg: none` and algorithm switching), and check `aud` and `iss`. **Require `exp`**: libraries such as jsonwebtoken only enforce expiry when the claim is present, so a token signed without `exp` never expires (set `maxAge` or reject tokens without `exp`). Keep access tokens short-lived, and have a revocation strategy (refresh-token rotation or a server-side denylist). Don't put secrets or PII in a JWT; it is only encoded, not encrypted.
- Cookies: `HttpOnly`, `Secure`, `SameSite=Lax` or `Strict`. With cookie auth, protect state-changing requests against CSRF.
- Log out and password change invalidate existing sessions.

**Secrets**
- Anything in a client bundle is public. In Next.js every `NEXT_PUBLIC_*` variable and in Vite every `VITE_*` variable ends up in the browser.
- Supabase: the anon key is public by design (RLS protects data); the **service_role key bypasses RLS** and must exist only server-side.
- A secret committed to git is compromised even after deletion: **rotate it**, then clean the history.
- Never log tokens, passwords, full card data or session IDs.

**Input and output**
- Parameterized queries everywhere, including ORM "raw" calls and string-built `ORDER BY` / column names (use allowlists for identifiers).
- Encode output for its context (HTML, attribute, URL, JS). Flag `innerHTML`, `dangerouslySetInnerHTML` and `v-html` on user data.
- **SSRF**: any feature that fetches a user-supplied URL (link previews, image import, webhooks to user URLs). Allowlist schemes and hosts, block private, loopback and link-local ranges (including the cloud metadata address `169.254.169.254`), and re-check after redirects and DNS resolution.
- **Uploads**: size limits, type checked by content not extension, random storage names, serve from a separate domain or with `Content-Disposition: attachment`. SVG and HTML served inline from your origin are XSS.
- **CORS is not authorization.** Reflecting any `Origin` together with `Access-Control-Allow-Credentials: true` lets other sites act as the user.

**Webhooks and integrations**
- Verify the provider's signature against the **raw** request body, enforce the timestamp tolerance, and process each event ID once.

**Abuse and cost**
- Rate limits and quotas on auth, sign-up, invitations, email/SMS sending, exports and **AI/LLM endpoints**. An unprotected AI endpoint is a direct path to someone else running up your bill.

**Supply chain**
- Lockfile committed, versions pinned, few dependencies. Review packages with install scripts, check advisories (`npm audit`, `pip-audit`) when available and approved.

**Scope and conduct**
- Never attack systems the user doesn't own or isn't authorized to test, and never produce working exploits beyond a minimal proof in an isolated environment.
- Test only authorized, isolated targets with synthetic data. Never probe live third-party systems. Proofs are minimal: show the unauthorized read or write, nothing more. Redact secrets in reports.
- A static review cannot certify an app as "secure". Report what was checked and the residual risk.

## Workflow
1. **Scope**: what is in scope, who authorized it, environment (local, staging), and the data classification. (Check: written down.)
2. **Model**: assets, actors, trust boundaries, entry points (routes, webhooks, jobs, uploads, admin). (Check: every entry point listed.)
3. **Access matrix**: actor × action × resource, then verify each "deny" cell on the server (and database, where relevant). (Check: other-tenant and anonymous rows tested for read **and** write.)
4. **Control review**: walk through the domain rules above, marking each in place / missing / partial / n/a with evidence. (Check: no rule left unmarked.)
5. **Reproduce** confirmed issues with a minimal synthetic proof. (Check: proof shows denial expected vs access actual, and no real data touched.)
6. **Prioritize** by impact × exploitability × exposure; give remediation and a retest step. (Check: every finding has a retest.)

## Deliverable
Use [references/template.md](references/template.md). For a narrow question ("is this JWT setup ok?") answer directly with the relevant checks.

## Worked examples
### Example 1: cross-tenant access
- Input: Tenant A user, with a valid session, calls `GET /api/projects/987`, which belongs to tenant B.
- Expected: A finding if the response is anything but 404 (or 403). Test read, update and delete; confirm B's data is unchanged after a denied write. Fix at the query level (scope by the session's tenant) plus a database backstop (RLS or composite keys). Severity High, or Critical if IDs are guessable.
- Common wrong answer: checking only that the UI hides other tenants' projects.

### Example 2: key in the bundle
- Input: Next.js + Supabase app; `.env` has `NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY`.
- Expected: Critical. The key ships to every visitor and bypasses all RLS. Actions: rotate the key now, move privileged calls to server routes or functions, search git history and deployed bundles for other secrets.
- Common wrong answer: "Supabase keys are meant to be public." That's true only for the anon key.

### Example 3: link preview feature
- Input: Users paste a URL; the server fetches it to build a preview.
- Expected: SSRF risk. Allow only http/https, resolve DNS and block private, loopback and link-local ranges (including 169.254.169.254), re-validate on every redirect, set timeouts and response size limits, never return raw fetched content.
- Common wrong answer: validating only that the string "looks like a URL".

## Acceptance gate
- [ ] Scope and authorization stated; only isolated targets and synthetic data used.
- [ ] Access matrix covers anonymous, other tenant, disabled user and admin for read and write.
- [ ] Every domain-rule area marked in place / missing / partial / n/a with evidence.
- [ ] No secret values appear in the report.
- [ ] Each finding has severity, remediation and a retest; residual risk is stated, with no "secure" certification.
