# Architecture Policy

## Default: modular monolith

Begin with one deployable application organized into explicit business modules. Do not introduce microservices, Kubernetes, event streaming or distributed caches without a demonstrated operational need.

## Suggested module boundaries

For business systems:
- Identity and access
- Organization, tenant and branch
- Catalog and configuration
- Inventory and stock movements
- Sales, purchases and payments
- Accounting and reporting
- Tasks, handovers and incidents (operations products)
- Notifications and audit
- Integrations

Each module owns its business rules and persistence interfaces. Cross-module changes should use explicit application services or domain events, not arbitrary database writes into another module's tables.

## Frontend

- Keep presentation components separate from data access and business rules.
- Use accessible semantic controls and keyboard navigation.
- Validate forms both client-side for usability and server-side for security.
- Treat client state as untrusted.
- Support responsive layouts and clear loading, empty, error and offline states.
- Keep localization strings out of hard-coded UI where bilingual support is required.

## Backend

- Organize by business capability, not only by technical file type.
- Keep controllers/routes thin.
- Put authorization checks at every protected server operation.
- Use explicit request/response schemas.
- Apply transaction boundaries around related business changes.
- Use background workers for long-running work; make jobs retry-safe and observable.

## Multi-tenancy and branches

- Derive tenant, user and branch context from the authenticated session.
- Enforce tenant/branch scoping in service layer and database policies where supported.
- Never rely only on a hidden UI field or client-supplied tenant identifier.
- Test cross-tenant and cross-branch access denial.
- Add audit records for privileged actions and sensitive business mutations.

## Financial and inventory architecture

- Store currency amounts as integer minor units with ISO currency code.
- Use immutable or append-only ledger/movement records for money and stock changes.
- Use transactions to update balances and record corresponding movements.
- Enforce unique invoice/sequence constraints in the database.
- Support idempotency for retried payment/sale requests.
- Define reversal/void workflows; do not erase posted financial history.
- Reconcile derived balances against ledger entries.

## Offline-first applications

- Define which operations are available offline.
- Store only the minimum personal data locally.
- Queue mutations with stable IDs and idempotency keys.
- Specify conflict policy per entity; never silently use last-write-wins for money or inventory.
- Display sync status and actionable failures.
- Test interrupted sync, duplicate delivery, clock differences and restore.
- Keep an export path that does not depend on cloud availability.

## Desktop applications

- Keep UI and domain logic separated.
- Use OS credential stores for secrets where possible.
- Store user data in OS-appropriate application data directories.
- Package per-user where feasible and test clean-machine installation/uninstall.
- Sign production installers when certificates are available; clearly label unsigned builds.
- Verify update, rollback, backup and restore behavior.

## Integrations and AI

- Wrap external providers behind adapters.
- Apply quotas, timeouts, bounded retries and circuit breakers.
- Validate webhook signatures and deduplicate events.
- Require explicit user authorization for publishing or other consequential external actions.
- Treat model output as untrusted input; validate structured output and apply policy gates before execution.
- Log provider status without logging credentials or sensitive payloads.

## Architecture Decision Records

For material decisions, add `docs/adr/NNNN-short-title.md` with:
- context and constraints;
- considered options;
- decision and rationale;
- consequences and risks;
- migration and rollback plan;
- date and status.
