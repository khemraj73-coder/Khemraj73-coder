# Language and Framework Policy

## TypeScript

Use for:
- web frontends and complex browser applications;
- Node.js APIs and enterprise workflow products;
- shared typed contracts across web clients and services.

Preferred tools:
- React / Next.js for product interfaces;
- NestJS for modular enterprise APIs;
- Zod or equivalent runtime schema validation;
- Vitest/Jest and Playwright for tests.

Avoid adding a second backend language to a product unless it solves a concrete need. TypeScript types do not replace runtime validation.

## Python

Use for:
- AI/ML integrations, data processing and automation;
- APIs where Python ecosystem is a product advantage;
- scripts, CLI tools and existing desktop applications.

Preferred tools:
- FastAPI + Pydantic for APIs;
- Django for full-featured server-rendered/business applications;
- Pytest for tests;
- Ruff for lint/format;
- SQLAlchemy or existing ORM with explicit migrations.

Use type hints and clear package boundaries. For CPU-bound hot paths, profile first; consider native libraries or a Rust component only when benchmarks justify it.

## Rust

Use for:
- performance-critical download/transfer engines;
- systems utilities and native components;
- memory-safe concurrent processing where low-level control matters.

Preferred tools:
- Tokio for async runtime;
- Reqwest for HTTP;
- Axum for Rust-native APIs;
- Serde for serialization;
- Cargo test, Clippy and rustfmt.

Do not choose Rust only because it is fast. Measure performance, account for development complexity, and keep interfaces stable. Never weaken TLS verification or silently bypass platform security.

## Kotlin

Use for Android-native experiences, IMEs, JVM desktop components and projects already based on Kotlin/Compose. Prefer platform APIs for keyboard/input-method behavior.

## Dart / Flutter

Use for the existing HIMAL cross-platform UI. Validate platform-specific media capabilities rather than assuming a Flutter plugin guarantees identical codecs everywhere.

## JavaScript

Keep small static/offline-first applications in vanilla JavaScript when the codebase is simple and dependency-free. Introduce TypeScript and a build system only when scale, team size or maintainability benefits outweigh added complexity.

## SQL and data stores

SQL is a core skill, not a replacement for the application language. Use PostgreSQL for multi-user transactional systems, SQLite for local-first apps, and IndexedDB for browser offline data. Redis is optional infrastructure, not a default dependency.

## Selection checklist

Choose the simplest stack that satisfies:
1. target platforms and distribution;
2. offline/privacy requirements;
3. data integrity and concurrency;
4. performance measured against a baseline;
5. ecosystem maturity and maintainability;
6. testing and packaging support;
7. realistic operational cost.
