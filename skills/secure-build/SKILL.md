---
name: secure-build
description: Security rules for writing and reviewing web and API code. Use when a change touches login, permissions, user data, payments, file uploads, webhooks, secrets, CORS, or an AI feature. For auditing a whole codebase, use security-audit instead.
---

# Secure build

Start from the entry points this change adds or alters. For each, ask who can call it, with what input, and on whose data. Check only the sections that apply.

## Access
- Enforce authorization on the server. A hidden button protects nothing.
- For every record looked up by an id from the client, check that the caller may access that record.
- Allowlist the fields a client can write. Role, price, owner, and balance are set by the server.
- On Supabase or similar, turn on row level security for every exposed table, and test it as a second user.

## Input and output
- Validate type, range, and size on the server, including negative and huge numbers.
- Use parameterized queries. Never build SQL, shell commands, or file paths by joining strings, and never run user input as code.
- Escape on output, and add a content security policy as a second layer.
- Block requests to internal addresses when the server fetches a URL the user supplied.
- Uploads: require sign-in, cap the size, and allowlist types by reading the file's first bytes. Reject SVG unless you sanitize it. Give the file a random name.
- Re-encode uploaded images, which strips location data and most hidden content. Keep files in separate storage, private by default.
- Return only the fields the client needs.

## Secrets
- `NEXT_PUBLIC_` and `VITE_` variables ship to the browser. Search the built output for secret key prefixes, not only the source.
- When a secret leaks, rotating it is the fix. Create the new key, switch to it, then revoke the old one. Cleaning git history alone leaves the key live.
- Scan git history for secrets, not only the current files.
- Encrypt especially sensitive fields at rest, with the key stored apart from the data.
- Report where a secret is. Never print its value.

## Login
- Pick by need: server sessions for ordinary web apps, short-lived tokens where services must verify without a shared store, API keys for server to server, passkeys for passwordless. OAuth grants access, and OpenID Connect proves identity.
- A signed token stays valid until it expires, so plan for revocation.
- Hash passwords with argon2id or bcrypt. Set cookies to HttpOnly, Secure, and SameSite, and protect cookie-based writes against CSRF.
- Issue a new session id at login and on any change of privilege. End other sessions after a password change.
- Offer MFA, and require it for admin accounts.
- Rate limit by account and by client. Avoid hard account lockouts, because anyone can use them to lock out a real user. Slow down or challenge instead.
- Under credential stuffing, run a cheap risk check before the expensive password hash.

## Money and events
- Compute prices on the server.
- Verify webhook signatures on the raw body, and handle the same event arriving twice.
- Limit offers, codes, and free items per person as well as in total.
- Make payments, coupons, and stock changes idempotent. Check and write in one atomic statement:

```sql
UPDATE tickets SET remaining = remaining - 1
WHERE show_id = $1 AND remaining > 0;
```

  Zero rows changed means sold out.

## AI features
- Treat model output as untrusted input.
- Give the agent the fewest tools it needs, and require approval for anything irreversible.
- Assume any text the model reads may contain instructions.

## Deployment
- HTTPS everywhere, debug off, no public storage buckets.
- Request `/.env`, `/.git/config`, backups, and source maps on the deployed site. None should be served.
- Never combine a wildcard or reflected CORS origin with credentials.
- Set `frame-ancestors`, and scan dependencies.

## Report

For each finding give the location, who can exploit it and how, the impact, and the smallest fix. Separate what you confirmed from what you suspect.
