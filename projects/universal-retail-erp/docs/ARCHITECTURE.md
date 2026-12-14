# Architecture Decision Record — Universal Retail ERP

Status: Proposed baseline; validate with a working vertical slice before locking major dependencies.

## 1. Proposed monorepo

Use a TypeScript-first monorepo to keep one contributor workflow while shipping separate platform clients.

- `apps/web`: Next.js responsive web app / PWA.
- `apps/mobile`: React Native + Expo for Android and iOS.
- `apps/desktop`: Tauri shell for Windows, macOS and Linux, reusing web UI where safe.
- `apps/api`: NestJS API and background workers.
- `packages/domain`: framework-independent business rules, money, stock and sale invariants.
- `packages/contracts`: versioned API schemas and validation.
- `packages/ui`: shared design tokens and accessible components.
- `packages/sync`: outbox, idempotency and conflict resolution.
- `packages/db`: migrations and server persistence adapters.
- `infra`: local development, deployment and observability configuration.

## 2. Proposed technology choices

- TypeScript strict mode; pnpm workspaces + Turborepo.
- Next.js for web; Expo/React Native for mobile; Tauri for desktop.
- NestJS REST API with OpenAPI-generated contracts.
- PostgreSQL as authoritative server database; Prisma or Drizzle selected after a small migration/performance spike (do not mix ORMs).
- Local storage adapter: SQLite on mobile/desktop; IndexedDB on web.
- Background jobs and Redis only when a concrete workload requires them.
- Docker Compose for reproducible local development.
- GitHub Actions for lint, typecheck, unit/integration tests, dependency audit and signed release pipelines.

## 3. Domain boundaries

Organization / Identity, Catalog, Pricing, Inventory, Sales, Purchasing, Parties, Cashbook, Reporting, Audit, Licensing and Sync. Modules communicate through explicit application services and versioned contracts. Avoid direct cross-module table writes.

## 4. Data invariants

- Money is integer minor units plus ISO currency code. Currency precision is configured, never assumed globally.
- Every business record belongs to an organization; branch-scoped records carry branch IDs.
- Database constraints enforce tenant ownership and foreign keys.
- Sale completion, sale items, stock movements, cash movement and audit record commit atomically.
- Returns and voids are compensating transactions with references to originals.
- Every mutation has an idempotency key and stable operation ID.
- Use UTC instants for audit timestamps; business date is stored separately with the store timezone and optional local calendar label.
- Stock ledger is immutable; balances are projections rebuilt from ledger events.

## 5. Offline-first synchronization

1. Client writes a local transaction and an outbox command atomically.
2. Each command has UUID, organization/device identity, schema version, created time and idempotency key.
3. Server validates authorization and command invariants before applying it.
4. Server stores accepted command and returns canonical IDs/version.
5. Client marks the command acknowledged and updates projections.
6. Retry uses the same idempotency key.
7. Conflicts never overwrite silently: deterministic merge for safe metadata; explicit resolution for stock/cash/financial conflicts.
8. Device revocation and lost-device procedures are required for commercial deployment.

## 6. Security and privacy boundaries

- Server-side tenant isolation and object-level authorization.
- TLS in transit; encryption at rest with managed keys.
- Device secrets in OS secure storage; no embedded master keys.
- Password hashing with Argon2id or a vetted identity provider.
- Short-lived access tokens, rotating refresh tokens and revocation.
- Secrets only in CI secret store / managed secret vault.
- Structured logs must redact names, phone numbers, addresses and financial payloads.
- No telemetry by default for self-hosted/offline users; any optional analytics require explicit opt-in and data minimization.

## 7. Architecture gates

Before broad implementation, build one vertical slice: login/organization, one product, one local sale, stock decrement, offline outbox, server sync, audit record and restore test. Measure real build size, performance and platform limitations before adding modules.
