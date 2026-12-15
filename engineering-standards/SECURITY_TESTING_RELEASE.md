# Security, Testing and Release Standard

## Security baseline

- Keep secrets in GitHub Actions secrets or an approved secret manager; commit only safe examples.
- Enable least-privilege tokens and permissions.
- Validate and normalize all untrusted input at system boundaries.
- Use parameterized database access.
- Use secure password hashing through maintained libraries (Argon2id or an appropriately configured modern alternative).
- Protect cookies with Secure, HttpOnly and appropriate SameSite settings.
- Apply CSRF protection where cookie-based authentication requires it.
- Rate-limit login, password reset, public APIs and expensive operations.
- Verify authorization server-side for every object and action.
- Avoid exposing stack traces, secrets, internal IDs or personal data in user-facing errors.
- Encrypt sensitive backups and verify restore; encryption without restore testing is insufficient.
- Maintain dependency updates and vulnerability review.
- Collect minimal telemetry; document any analytics or external data transfer.

## Privacy

- Do not add analytics, tracking, accounts or cloud sync to local-first products without a documented product decision.
- Child-facing products should avoid ads, behavioral tracking, chat and unnecessary external requests.
- Keyboard/IME products must clearly explain input privacy and avoid transmitting typed content.
- Never put real customer data, identity documents, access tokens or production database dumps in repositories or CI artifacts.

## Required test layers

1. Unit tests: business rules, calculations, parsers and state transitions.
2. Integration tests: database constraints, migrations, queues and provider adapters.
3. Contract tests: API schemas and shared language/data conformance.
4. E2E tests: critical sign-in, create/update, handover/sale/download and recovery journeys.
5. Platform smoke tests: clean install, launch, update and uninstall for desktop/mobile packages.
6. Accessibility tests: keyboard navigation, focus, labels, contrast and screen-reader basics.
7. Resilience tests: network loss, retries, duplicate requests, corrupted backup and restore.

Tests must be deterministic and must not call live paid providers by default. Use mocks or sandbox accounts for CI.

## CI requirements

A pull request should run the relevant subset of:
- format check;
- lint;
- type/static check;
- unit and integration tests;
- build/package check;
- secret and dependency scanning;
- browser E2E or platform smoke test where feasible.

Pin action versions to reviewed immutable references where practical. Use least-privilege workflow permissions. Protect release credentials with environment approvals when supported.

## Release checklist

Before a stable release:
- [ ] Version and changelog updated.
- [ ] Supported OS/runtime versions documented.
- [ ] CI passes on the exact release commit.
- [ ] Database migration and rollback/recovery reviewed.
- [ ] Clean installation and upgrade tested.
- [ ] Backup and restore tested where user data exists.
- [ ] Security and dependency alerts reviewed.
- [ ] Licensing and third-party notices checked.
- [ ] Accessibility and localization smoke tests completed.
- [ ] Signed artifacts provided where supported; unsigned status disclosed.
- [ ] Checksums and release notes published.
- [ ] Known limitations and support path documented.

A green CI badge alone does not establish production readiness. Production readiness also requires operational monitoring, backup recovery, access review, incident response and real-user acceptance.
