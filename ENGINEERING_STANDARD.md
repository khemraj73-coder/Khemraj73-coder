# Khemraj73-coder — Master Engineering Standard

**Version:** 1.0.0  
**Effective date:** 2026-12-15  
**Owner:** Khemraj Bhattarai  
**Scope:** All active product repositories owned by `khemraj73-coder`, excluding the private SHUVAM PRO / `shuvam-recondition-house` project.

This standard establishes project-specific technology choices and shared quality gates. It does not authorize unnecessary rewrites. Existing working implementations remain the source of truth until a measured migration is approved and validated.

## 1. Engineering principles

1. Choose the best-fit language and framework for each product; do not force one stack across unrelated products.
2. Preserve working code and user data. Prefer incremental refactoring and compatibility layers over rewrites.
3. Do not claim a feature, platform, test, security property, or release is complete unless it has been verified.
4. Keep product boundaries clear. RetailFlow ERP and Recondition House are separate products; neither is SHUVAM PRO.
5. Make offline and privacy behavior explicit. Do not add analytics, cloud sync, accounts, or network permissions without a product requirement and clear disclosure.
6. Keep business rules in tested domain/application layers, not duplicated across UI screens.
7. Use stable, documented interfaces between components and services.
8. Make releases reproducible, traceable, and recoverable.

## 2. Repository technology matrix

| Repository | Product role | Approved primary stack | Data/storage | Architecture direction |
|---|---|---|---|---|
| OPSFLOW | Operations, tasks, handovers, incidents | TypeScript, Next.js, NestJS | PostgreSQL, Prisma | Modular monolith; tenant-aware domain modules |
| retailflow-erp | Universal retail ERP/POS | TypeScript, React/Next.js, Node/NestJS where aligned with existing code | PostgreSQL; SQLite/IndexedDB for local/offline needs | Modular ERP with transactional stock and money ledgers |
| Recondition-House | Commercial motorcycle/scooter dealer platform | Preserve existing TypeScript/Node stack; React/Next.js UI | PostgreSQL with row-level security | Multi-tenant, branch-scoped modular application |
| KRB-DOWNLOADER | Cross-platform download manager | Rust for the new engine; retain Python implementation during migration | SQLite for settings/history/queue metadata | Rust core library + thin desktop shell; bounded async workers |
| TRENDORA-AI | AI content research and publishing workflows | Python/FastAPI backend, TypeScript frontend | PostgreSQL; Redis only for durable queue/cache needs | Modular workflow platform with policy-checked provider adapters |
| Type-Mala | Offline typing tutor | Preserve current desktop/WebView2 implementation and language stack | SQLite/local files | Offline-first desktop app with isolated profiles |
| barnamala-sikai | Nepali-first children's learning PWA | Preserve vanilla JS/static PWA; TypeScript only when a real maintenance benefit is demonstrated | IndexedDB/local browser storage | Static, offline-first, privacy-first PWA |
| himal-video-player | Cross-platform media player | Dart + Flutter | Local preferences/history; SQLite only when structured persistence is needed | Flutter presentation layer with platform media adapters |
| pasal-khata | Offline shop ledger | Kotlin + Compose Multiplatform | SQLite | Local-first desktop/mobile ledger |
| nepali-translit | Reusable transliteration library and CLI | Python | No database required for core conversion; versioned local dictionary/data | Small deterministic library with stable API and CLI |
| nepali-translit-keyboard | Android Nepali transliteration IME | Kotlin + Android SDK | Local preferences/files; no server database | Native Android IME with shared, tested transliteration vectors |
| krb-nepali-patro | Bikram Sambat calendar | Python library/CLI + PWA | Bundled versioned calendar data; local storage for personal events | Local-first date/calendar engine with explicit data provenance |

**Important:** This matrix is a target and maintenance policy, not a claim that every listed framework is already implemented. Inspect the repository before adding or changing dependencies. Do not introduce Next.js, NestJS, Rust, PostgreSQL, Redis, or any other technology merely to match this document.

## 3. Shared technology choices

### Web and APIs
- TypeScript is the default for new browser interfaces and Node.js services.
- React/Next.js is preferred for substantial web applications; small static tools should remain static when that is simpler and more reliable.
- NestJS is suitable for larger modular Node APIs. FastAPI is preferred for Python APIs and AI/data workflows.
- Use OpenAPI or an equivalent documented contract for public/internal APIs.
- Validate all external input at system boundaries.

### Native and desktop
- Keep Kotlin for Android-native capabilities such as the Nepali keyboard IME.
- Keep Flutter/Dart for HIMAL's cross-platform UI and use platform adapters for media functionality.
- Keep existing desktop stacks when they meet product requirements. Tauri + Rust is the preferred option for new lightweight cross-platform desktop shells where appropriate.
- Do not replace a working desktop application solely to adopt a fashionable framework.

### Rust adoption
Rust is approved for performance-sensitive components, especially the KRB-DOWNLOADER engine. Migrations must be incremental:
1. Define behavior and compatibility tests against the existing implementation.
2. Port one bounded component at a time.
3. Keep the existing implementation available until parity is demonstrated.
4. Benchmark representative workloads and record hardware, inputs, and results.
5. Verify cancellation, retries, timeouts, resource limits, and error handling.
6. Remove legacy paths only after an explicit release decision and migration plan.

### Data
- PostgreSQL is the default server database for multi-user business systems.
- SQLite is the default embedded database for desktop and local-first apps.
- IndexedDB is appropriate for browser-local structured data.
- Redis is optional and only justified by concrete caching, coordination, or background-job requirements.
- Financial values must use integer minor units (paisa/cents) and an explicit currency code; never binary floating-point for money.
- Stock and financial changes must be transactional, auditable, and idempotent where retries are possible.
- Use migrations, constraints, indexes, and tested backup/restore procedures.
- Enforce tenant and branch scope server-side; never trust tenant IDs supplied only by a client.

## 4. Security and privacy baseline

- Never commit secrets, API keys, tokens, private certificates, real customer records, or identity documents.
- Provide a safe `.env.example`; validate required configuration at startup.
- Hash passwords using a modern password-hashing algorithm; never store plaintext passwords.
- Use least-privilege authorization and server-side permission checks for every protected operation.
- Protect sessions, cookies, CSRF-sensitive flows, uploads, and external callbacks.
- Apply rate limits to authentication and sensitive endpoints.
- Minimize personal data and document retention/deletion behavior.
- Keep offline-only products offline unless a documented feature requires network access.
- Run dependency and secret scanning in CI.
- Publish a security contact and responsible disclosure instructions where the project is public.

## 5. Quality and testing gates

Every repository must document the commands that apply to it. The goal is relevant checks, not a one-size-fits-all script.

- Formatting and linting.
- Static/type checks where supported.
- Unit tests for domain logic and edge cases.
- Integration tests for database, filesystem, network, and provider boundaries.
- End-to-end tests for critical user journeys on supported platforms.
- Regression tests for every fixed defect.
- Accessibility checks for keyboard navigation, focus, labels, contrast, and screen-reader semantics.
- Localization tests for Nepali Unicode, English, date/number formats, and text expansion where relevant.
- Build/package smoke tests on the target operating system.
- Dependency, secret, and basic static security scans.

A green CI run is evidence only for the checks actually executed. Manual device, clean-machine, provider approval, signing, and production acceptance checks must be reported separately.

## 6. Git and release policy

- Use short-lived feature branches and focused pull requests.
- Keep commits scoped and descriptive.
- Require CI to pass before merging when branch protection permits.
- Prefer squash or rebase merges for focused history.
- Use Semantic Versioning where a stable public API/product release exists.
- Maintain a changelog and release notes for user-visible changes.
- Tag releases from the verified commit.
- Attach platform-specific artifacts and publish checksums where practical.
- Code signing is required for trusted public Windows/macOS releases when supported; unsigned builds must be clearly labelled.
- Never label a preview or debug artifact as a stable production release.

## 7. Documentation required per repository

Each active repository should maintain, as applicable:
- `README.md`: purpose, current truthful status, supported platforms, install/run instructions.
- `docs/ARCHITECTURE.md`: component boundaries and data flow.
- `docs/DEVELOPMENT.md`: prerequisites and reproducible local setup.
- `docs/TESTING.md`: exact test commands and coverage boundaries.
- `docs/SECURITY.md`: threat-sensitive behavior and disclosure process.
- `CHANGELOG.md`: user-visible changes.
- `docs/RELEASE_CHECKLIST.md`: platform-specific release gates.
- `.env.example`: placeholders only, when environment configuration is needed.

Do not create empty documents merely to satisfy this list. Add documentation when it can contain accurate, useful project-specific information.

## 8. Project-specific completion priorities

| Project | Next engineering priorities |
|---|---|
| OPSFLOW | Finish usable task/handover/incident screens against existing APIs; verify production authentication, tenant authorization, backups, deployment, and pilot acceptance |
| retailflow-erp | Establish persistent production data, complete authorization and tenant/branch isolation, offline synchronization, transactional ledgers, backup/restore, and real-user acceptance |
| Recondition-House | Complete browser workflows, branch permission tests, backup/restore, monitoring, security review, and real-shop acceptance |
| KRB-DOWNLOADER | Rust engine parity, robust cancellation/resume/retry, protocol and copyright-policy checks, Windows clean-VM tests, accessibility, signing, and release verification |
| TRENDORA-AI | Verify authorized provider integrations, task recovery/idempotency, publishing policy gates, privacy controls, observability, and end-to-end provider tests |
| Type-Mala | Verify Windows WebView2 and physical Nepali keyboard layouts, review learning content, accessibility, profiles/progress, and signed installer |
| barnamala-sikai | Preserve privacy-first PWA; verify offline/audio behavior across target devices, accessibility, and human review of new learning content |
| himal-video-player | Verify actual codec/platform support rather than overclaiming; test playback, subtitles, audio, hardware acceleration, packaging, and signing per platform |
| pasal-khata | Validate ledger correctness, Devanagari PDF output, backup/restore, Android/Windows install flows, and signed releases |
| nepali-translit | Publish verified package/release, test API/CLI/browser parity, document dictionary provenance, and protect regression vectors |
| nepali-translit-keyboard | Test real-device IME behavior, privacy/password-field handling, shared-engine conformance, and release signing |
| krb-nepali-patro | Validate BS/AD conversion boundaries, calendar-data provenance and supported-year limits, offline behavior, and export correctness |

## 9. Definition of Done

A project or feature is complete only when:
- Acceptance criteria are documented and met.
- The implementation is integrated without regressions.
- Relevant automated tests pass on the target commit.
- Critical manual/platform checks are recorded.
- Security and privacy implications are reviewed.
- User-facing documentation and release notes are updated.
- Backup/migration/rollback behavior is tested when data changes.
- The released artifact is reproducible and its source commit is identifiable.

## 10. Explicit exclusions and non-goals

- SHUVAM PRO / `shuvam-recondition-house` is excluded from this standard's implementation scope by owner instruction.
- No mass rewrite or mass framework migration.
- No microservices unless independently justified by scale, deployment, or team boundaries.
- No mandatory cloud account, analytics, telemetry, or paid provider.
- No unsupported claims of production readiness, complete platform support, or benchmark superiority.

---

**Maintainer rule:** Preserve what works, verify what changes, document what is true, and release only what has passed its gates.
