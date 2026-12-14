# Security Baseline

## Data classification
- Public: product marketing and public documentation.
- Internal: operational configuration and non-customer diagnostics.
- Confidential: customer identities, transaction records, inventory and business financial data.
- Restricted: credentials, signing keys, payment-provider secrets and recovery keys.

## Required controls
- Enforce tenant and branch authorization on every server-side request.
- Use parameterized queries and schema validation at all trust boundaries.
- Passwords handled by a vetted identity provider or Argon2id; never store plaintext.
- Encrypt network traffic and sensitive backups.
- Store device credentials in platform secure storage.
- Rotate refresh tokens; support session revocation and lost-device deactivation.
- Rate-limit authentication and sensitive endpoints.
- Protect against CSRF, XSS, injection, SSRF and insecure direct object references.
- Audit permission changes, exports, restores, voids and stock/cash adjustments.
- Redact PII and financial details from logs.
- Pin and scan dependencies; generate an SBOM for releases.
- Sign release artifacts; protect signing secrets with CI environments and approval rules.
- Test backup restoration and database migration rollback/recovery.

## Incident response
Maintain a private security contact, severity rubric, triage log, customer notification procedure, credential rotation checklist and post-incident review.

## Not allowed
- No secrets committed to Git.
- No real customer records in test fixtures or screenshots.
- No remote kill switch that blocks access to customer-owned local data.
- No silent cloud upload or analytics.
- No storing payment-card numbers or CVV.
