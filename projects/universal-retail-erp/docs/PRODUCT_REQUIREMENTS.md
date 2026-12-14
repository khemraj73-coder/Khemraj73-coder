# Product Requirements — Universal Retail ERP

## 1. Vision and users

Serve single-store retailers first, while designing a safe path to multi-branch operations. Primary users: owner/admin, cashier, inventory operator, purchasing staff, accountant and auditor/support operator.

## 2. MVP scope (release 0.1)

### Organization and access
- Create organization, first store and register.
- Roles: Owner, Manager, Cashier, Inventory, Purchasing, Read-only Auditor.
- Enforce authorization on the server and locally; hiding UI controls is not authorization.
- Record actor, timestamp, device and reason for sensitive operations.

### Catalog
- Product name, code/SKU, barcode, category, unit, cost, selling price, tax profile and active status.
- Variants for size/color/model; configurable units and conversion rules.
- Duplicate SKU/barcode prevention within an organization.
- CSV import with dry-run, validation report and rollback-safe commit.

### Inventory
- Stock ledger as source of truth; current quantity is a derived/materialized balance.
- Goods receipt, sale, customer return, supplier return, adjustment and inter-store transfer.
- Negative stock disabled by default; configurable only by an authorized owner.
- Every adjustment requires a reason and audit record.
- Reorder threshold and low-stock report.

### POS
- Fast product search and barcode scan.
- Cart, quantity, line discount and authorized order discount.
- Cash and manual external-payment recording for MVP; no card data capture.
- Complete, park/resume and cancel sale with explicit confirmation.
- Receipt preview, print-friendly receipt and PDF export.
- Return/refund references original sale and restores inventory through a compensating movement; never silently edit historical sales.

### Purchasing and suppliers
- Supplier directory, purchase order (basic), goods receipt and purchase cost.
- Supplier invoice reference and due balance.
- Receiving updates inventory and supplier ledger in one transaction.

### Cashbook
- Opening float, cash-in, cash-out, expense category, cash close and variance.
- Cash movements linked to sales/refunds where applicable.
- Daily cash summary and export.

### Reporting
- Daily sales, gross margin estimate, best-selling products, low stock, stock valuation, purchases, expenses and cash reconciliation.
- Date range and branch filters.
- CSV export; PDF report only after font/localization verification.

### Data safety
- Encrypted export/backup, verified restore, retention guidance and documented recovery test.
- Audit log for create/update/void/restore/permission changes.
- No hard delete of posted financial or stock transactions; use reversals.

## 3. Explicitly out of MVP
- Payroll, HR, manufacturing, advanced accounting, e-commerce marketplace, automatic bank feeds, complex loyalty, AI forecasting and country-specific tax/fiscal integrations.
- Pharmacy prescription/controlled-drug workflows until a separate compliance design and legal review.
- Any claim of certified accounting, tax or fiscal compliance.

## 4. Cross-platform requirements

- Web: responsive browser application; installable PWA where supported.
- Windows/macOS/Linux: desktop shell with offline local database and secure OS credential storage.
- Android/iOS: native app shell with local encrypted database and camera barcode scanning.
- Shared domain rules and API contracts across clients.
- Accessibility: keyboard navigation, screen-reader labels, contrast and scalable text.
- Localization: locale-aware dates, numbers, currency and translated labels; preserve canonical UTC timestamps and ISO dates internally.

## 5. Non-functional targets

- POS local interaction target: p95 under 150 ms for local catalog/cart operations on supported reference hardware.
- No duplicate sale under retry or intermittent network.
- Transactional stock/cash updates.
- Sync retries are idempotent and observable without exposing customer data.
- 99.9% service availability is a later operational objective, not an MVP claim.
- Automated tests for domain rules, API authorization, migrations, sync conflicts and backup recovery.
- Release builds reproducible from tagged source and signed through protected CI secrets.

## 6. Acceptance gates

A release cannot be called production-ready until:
1. All critical/high defects are closed or explicitly accepted with mitigation.
2. Core POS, return, receiving, transfer and cash-close tests pass.
3. Concurrent checkout and retry tests show no duplicate sales or stock corruption.
4. Backup restore is tested on a clean installation.
5. Role/tenant isolation tests pass.
6. Offline queue and sync-conflict tests pass.
7. Platform installers are tested on real supported devices.
8. Privacy policy, terms, support, data export and incident response are published.
