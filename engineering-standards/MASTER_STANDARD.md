# Master Engineering Standard

**Version:** 1.0.0  
**Effective:** 2026-12-15  
**Maintainer:** Khemraj Bhattarai (@khemraj73-coder)

## 1. Mission

Build reliable, secure, maintainable and useful software that can be operated by real users. Optimize for the best technology fit per product, not for using one language everywhere.

## 2. Non-negotiable principles

1. **No unnecessary rewrites.** Preserve a working stack unless measurable product, security, maintenance or platform requirements justify migration.
2. **Best-fit technology.** Choose the language and framework for the product's constraints and team capability.
3. **Incremental modernization.** Prefer vertical slices and compatibility layers over big-bang replacement.
4. **Security by design.** Enforce authorization on the server, validate inputs, protect secrets and minimize collected data.
5. **Data integrity first.** Financial and inventory mutations must be transactional, auditable and idempotent where retries are possible.
6. **Test what matters.** Cover critical business rules, API contracts, migrations and user journeys.
7. **Reproducible delivery.** Pin or constrain dependencies, automate builds and publish versioned release artifacts.
8. **Accessible and localized UX.** Support keyboard access, readable contrast, assistive technologies and Nepali/English localization where relevant.
9. **Document operational reality.** Never claim a feature, test, release or security property is complete without evidence.
10. **Privacy by default.** Avoid unnecessary telemetry, cloud sync and third-party calls, especially in child-facing and offline-first apps.

## 3. Approved technology families

- Web product UI: TypeScript, React and Next.js where SSR/routing/product needs justify it.
- Node backend: TypeScript with NestJS for structured enterprise APIs; lighter frameworks are acceptable for small services.
- Python backend and automation: Python with FastAPI for APIs; Django when a full batteries-included web platform is useful.
- Performance/system components: Rust where profiling or system-level requirements justify it.
- Android/native input methods: Kotlin and Android SDK.
- Cross-platform media/UI: Flutter and Dart for the existing HIMAL product.
- Desktop: retain a proven native stack; use Tauri for new web-technology desktop apps when native integration and bundle size are suitable.
- Server database: PostgreSQL for transactional multi-user systems.
- Embedded/local database: SQLite for local-first desktop/mobile tools.
- Browser persistence: IndexedDB for offline web applications.

## 4. Architecture defaults

Start with a **modular monolith**. Separate modules by business capability and enforce clear boundaries. Introduce microservices only when independent scaling, deployment, isolation or team ownership provides a demonstrated benefit.

Recommended layers:
- Presentation: UI, accessibility, localization and client-side state.
- Application: use cases, orchestration and transaction boundaries.
- Domain: business rules, entities and invariants.
- Infrastructure: database, filesystem, external providers, queues and telemetry.

Keep domain rules independent from UI and framework code. Avoid duplicating business rules across clients.

## 5. Data and business rules

- Store money as integer minor units plus explicit ISO currency; never use binary floating point for financial totals.
- Use database constraints and transactions for stock, payments, invoices and ledger changes.
- Record inventory and financial changes as traceable movements/ledger entries; do not silently overwrite history.
- Use UTC timestamps in storage and convert to user locale for display.
- Store dates separately from instants when the domain represents a calendar date.
- Use explicit, versioned migrations; never rely on production auto-sync schema mutation.
- Design retryable write endpoints with idempotency keys or equivalent deduplication.
- Use tenant/branch scope derived from authenticated server context, never trust client-supplied tenant IDs.

## 6. API and integration rules

- Version public APIs when compatibility needs require it; document contracts with OpenAPI where applicable.
- Validate request schemas at boundaries and return stable, non-sensitive error shapes.
- Apply timeouts, bounded retries with jitter, rate limits and circuit-breaking where appropriate.
- Keep secrets out of source, logs, screenshots, test fixtures and client bundles.
- External provider integrations must handle revoked credentials, quota limits, outages and webhook verification.

## 7. Quality gates

Every actively maintained repository should have:
- documented setup and supported platforms;
- formatter and linter;
- static/type checks appropriate to the language;
- unit tests for domain logic;
- integration tests for persistence and external boundaries;
- end-to-end smoke tests for critical user flows where a UI exists;
- CI that runs on pull requests;
- dependency and secret scanning where supported;
- release notes and a rollback/recovery plan for production services.

## 8. Change and migration policy

Before adopting a new framework or rewriting a module, record:
- current pain and evidence;
- user-visible benefit;
- migration and rollback plan;
- data compatibility plan;
- security and maintenance impact;
- performance baseline and acceptance criteria.

Migrate incrementally. Keep old data readable and preserve export/backup paths. Do not remove a legacy implementation until the replacement passes feature-parity tests and has a verified recovery route.

## 9. Definition of done

A change is complete only when:
- acceptance criteria are met;
- tests and CI pass (or a known failure is explicitly recorded);
- security/privacy implications are reviewed;
- migrations and rollback are addressed;
- documentation is updated;
- supported-platform smoke tests are recorded;
- no unsupported completion claims remain.

## 10. Exceptions

A repository may deviate where its platform, ecosystem, offline/privacy needs or existing stable implementation requires it. Record the reason in that repository's architecture decision record (ADR). This standard is guidance with enforceable quality gates, not a mandate to homogenize every project.
