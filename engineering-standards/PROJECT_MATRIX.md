# Project Technology Matrix

**Reviewed:** 2026-12-15  
**Scope:** Repositories visible in the connected GitHub account at review time.

This matrix is a strategic target based on repository README files and project descriptions. It is not a complete source-code audit. Confirm manifests, workflows, runtime versions and dependency health before changing implementation.

| Repository | Product fit / approved stack | Data strategy | Migration policy |
|---|---|---|---|
| [OPSFLOW](https://github.com/khemraj73-coder/OPSFLOW) | TypeScript; existing Next.js + NestJS + pnpm/Turborepo | PostgreSQL + Prisma | Keep existing foundation; finish usable core UI, auth and production gates |
| [retailflow-erp](https://github.com/khemraj73-coder/retailflow-erp) | TypeScript; React/Next.js + Node/NestJS as current architecture supports | PostgreSQL; transactional stock and money ledgers | Preserve existing MVP; implement durable persistence and tenant/branch authorization |
| [Recondition-House](https://github.com/khemraj73-coder/Recondition-House) | Preserve existing API/runtime; TypeScript preferred for new web UI if aligned with current source | PostgreSQL + RLS; transactional inventory and audit events | No blanket rewrite; audit actual backend language before introducing new layers |
| [shuvam-recondition-house](https://github.com/khemraj73-coder/shuvam-recondition-house) | Python stdlib + Tkinter existing Windows app; retain Capacitor/PWA mobile path | SQLite local; verified encrypted backup | Keep stable offline app; extract modules gradually only when maintainability requires |
| [KRB-DOWNLOADER](https://github.com/khemraj73-coder/KRB-DOWNLOADER) | Rust target for high-throughput core; Tauri UI is an option after platform validation | SQLite for settings/history/resume metadata | Preserve Python implementation; port protocol-by-protocol with parity tests and safe release gates |
| [Type-Mala](https://github.com/khemraj73-coder/Type-Mala) | Keep existing desktop implementation and WebView2 packaging | SQLite local profiles/progress | No language migration; complete Windows, keyboard, accessibility and language QA |
| [pasal-khata](https://github.com/khemraj73-coder/pasal-khata) | Kotlin + Compose Multiplatform | SQLite local-first; encrypted export/backup | Keep Kotlin; validate Android and Windows installers and Devanagari PDF output |
| [himal-video-player](https://github.com/khemraj73-coder/himal-video-player) | Dart + Flutter | Local preferences/history; platform media libraries | Keep Flutter; validate each claimed codec/platform independently |
| [TRENDORA-AI](https://github.com/khemraj73-coder/TRENDORA-AI) | Python + FastAPI backend; TypeScript frontend | PostgreSQL; Redis/queue only for durable background jobs | Keep current split; harden provider verification, worker retries and publishing safeguards |
| [barnamala-sikai](https://github.com/khemraj73-coder/barnamala-sikai) | Existing static JavaScript PWA; TypeScript only if future complexity justifies build tooling | IndexedDB/local browser storage | Do not migrate now; preserve no-account/no-tracking/offline-first design |
| [nepali-translit](https://github.com/khemraj73-coder/nepali-translit) | Python package/CLI; browser UI remains web-native | Versioned linguistic data files; no server DB required | Keep Python API stable; maintain browser/Python conformance vectors |
| [krb-nepali-patro](https://github.com/khemraj73-coder/krb-nepali-patro) | Python library/CLI + existing PWA | Local storage/SQLite only where needed | Keep current approach; expand year data only with verified provenance |
| [nepali-translit-keyboard](https://github.com/khemraj73-coder/nepali-translit-keyboard) | Kotlin + Android SDK IME | Local settings and learned data only if explicitly implemented | Keep native Kotlin; maintain conformance with canonical transliteration data |
| [Khemraj73-coder](https://github.com/khemraj73-coder/Khemraj73-coder) | Markdown, HTML and GitHub profile content | None | Host this standards directory until a dedicated standards repository can be created |

## Priority order

1. KRB-DOWNLOADER: Rust migration with feature parity, threat review and Windows release verification.
2. OPSFLOW: usable handover/task/incident workflows and production authentication.
3. Recondition-House: tenant/branch isolation, transactional correctness, E2E and backup/restore.
4. RetailFlow ERP: persistence, accounting/inventory invariants and production authorization.
5. Type-Mala and Pasal Khata: platform/device QA and trustworthy installers.
6. TRENDORA AI and HIMAL: external provider/platform verification and release readiness.
7. Nepali education and utility projects: linguistic review, accessibility, offline behavior and provenance.

Priorities are sequencing recommendations, not claims that work has started or is complete.
