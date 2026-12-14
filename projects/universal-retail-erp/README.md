# Universal Retail ERP

**Working codename:** RetailFlow ERP  
**Owner:** Khemraj Bhattarai · [Khemraj73-coder](https://github.com/Khemraj73-coder)  
**Status:** Architecture and product definition started; implementation not yet production-ready.

Universal Retail ERP is a multi-platform, offline-capable retail operations system for independent shops and growing retailers across categories: grocery/kirana, wholesale, fashion, mobile/electronics, pharmacy (subject to jurisdiction-specific controls), hardware, stationery, and general retail.

## Product direction

- **Platforms:** Web, Windows, macOS, Linux, Android and iOS.
- **Business model:** Multi-tenant SaaS with optional self-hosted/on-premise deployments for eligible customers; subscription and perpetual/offline license options to validate.
- **Core promise:** Accurate stock, fast checkout, traceable cash movement, reliable reporting and safe recovery.
- **Localization:** English first with Nepali UI and Bikram Sambat support in the first market-ready release; architecture must support additional locales and currencies.
- **Connectivity:** Offline-first point-of-sale workflows with explicit, conflict-aware synchronization when connectivity returns.

## Product modules

1. Organization, branches, stores, registers and role-based access.
2. Product catalog, variants, units, barcode/SKU and price lists.
3. Inventory, stock movements, adjustments, transfers and reorder alerts.
4. POS checkout, discounts, returns, exchanges and receipts.
5. Purchases, suppliers, goods receiving and supplier balances.
6. Customers, loyalty-ready profiles and customer balances (optional).
7. Cashbook, expenses, cash drawer opening/closing and reconciliation.
8. Reports, audit trail, exports and scheduled summaries.
9. Backup, restore, data portability and disaster recovery.
10. Licensing, subscription entitlements and support tooling.

## Engineering principles

- Keep business rules in a shared, testable domain layer.
- Use integer minor currency units; never use floating-point arithmetic for money.
- Every stock or cash mutation must be transactional and auditable.
- Use idempotency keys for checkout and sync commands.
- No destructive sync conflict resolution; preserve history and require deterministic merge rules.
- Encrypt sensitive data in transit and at rest; keep secrets out of source and client bundles.
- Make backup/restore a release-blocking acceptance test.
- No payment-card data storage; integrate certified payment providers only through supported flows.
- Do not claim tax, pharmacy or fiscal-device compliance until each jurisdiction is independently reviewed and verified.

## Delivery phases

See [Product Requirements](docs/PRODUCT_REQUIREMENTS.md), [Architecture](docs/ARCHITECTURE.md), [Roadmap](docs/ROADMAP.md), and [Security](docs/SECURITY.md).

**Current gate:** Create a dedicated GitHub repository named `retailflow-erp` before placing application source code here. The current GitHub connection can read and write files/issues in existing repositories, but does not expose a repository-creation action. These planning documents are therefore temporarily stored in the profile repository; they are not a substitute for the dedicated repository.
