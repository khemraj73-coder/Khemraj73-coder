# Delivery Roadmap

This roadmap is ordered by risk reduction, not by the number of screens.

## Phase 0 — Foundation
- Dedicated repository, branch protections, CODEOWNERS and security policy.
- Monorepo, lint/format/typecheck, unit tests and CI.
- Domain glossary, data classification, threat model and ADRs.
- Database migration and seed strategy.
- Design system and responsive navigation shell.

## Phase 1 — Retail MVP vertical slice
- Organization, store, register and roles.
- Catalog CRUD, SKU/barcode validation and CSV import.
- Inventory ledger and receiving.
- POS sale with cash tender, receipt and atomic stock movement.
- Offline local persistence and outbox.
- Server sync with idempotency and conflict handling.
- Audit log and encrypted backup/restore.

## Phase 2 — Operational completeness
- Returns/refunds, discounts, supplier balances and purchase orders.
- Cashbook, opening/closing and variance.
- Reports and exports.
- Multi-branch transfers and permissions.
- Desktop installers and mobile store-ready builds.

## Phase 3 — Commercial readiness
- Subscription/license entitlements and offline grace policy.
- Tenant onboarding, demo data and guided setup.
- Privacy policy, terms, support SLA and refund process.
- Payment-provider integration only after country/merchant eligibility is verified.
- Load/security testing, backup restore drills and release signing.
- Pilot with a small, diverse group of retailers.

## Phase 4 — Scale and vertical packs
- Retail templates (grocery, fashion, electronics, wholesale, general).
- Advanced analytics, integrations and optional cloud sync.
- Self-hosted package and managed SaaS operations.
- Additional localizations and jurisdiction-specific integrations after review.

## Release gates
No milestone is complete based only on code being present. Each phase requires passing automated tests, manual acceptance on target devices, documented known limitations and a tagged build.
