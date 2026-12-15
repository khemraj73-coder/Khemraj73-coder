# Universal Performance and UI Standard for Khemraj73-coder Projects

Scope: All owned application repositories except shuvam-recondition-house. This is a cross-project engineering policy, not a mandate to rewrite every application in one language.

## Non-negotiable product goals
- Fast startup and responsive interactions.
- Polished, consistent, accessible visual design appropriate to each product.
- Low idle and peak RAM/CPU usage, measured on representative devices.
- Preserve existing features, user data, offline behavior, and platform support.
- No performance claims without repeatable measurements.
- Avoid unnecessary rewrites. Improve the current stack first unless profiling proves it is a bottleneck.

## Choose technology by product type
- Desktop utilities/media apps: prefer native or lightweight cross-platform UI; Rust is appropriate for performance-critical engines, not automatically every UI.
- Web dashboards and ERP: keep the existing web architecture when sound; optimize bundles, route loading, rendering, queries, and caching. Avoid shipping desktop/browser shells unless the product needs them.
- Learning and typing apps: prioritize instant input response, accessibility, offline assets, and efficient audio/image loading.
- AI products: keep model inference optional/configurable, avoid loading models at startup, stream responses, and bound memory/cache usage.
- Calendars and transliteration tools: favor lightweight interfaces, fast search/indexing, local-first behavior where suitable, and small assets.
- Video playback: use platform-native decoding/hardware acceleration where available; keep playback pipeline separate from UI and bound frame/audio buffers.

## Engineering standards
1. Profile before optimizing; record baseline startup time, idle/peak RAM, CPU, bundle/binary size, and interaction latency.
2. Keep blocking disk, network, database, media decode, and model inference off the UI thread.
3. Bound task concurrency, queues, caches, event channels, logs, and retained history.
4. Stream large files and responses; never buffer entire large payloads without a product requirement.
5. Coalesce UI progress/state updates; redraw only when visible state changes.
6. Lazy-load routes, images, fonts, media, and optional features.
7. Prefer optimized vector icons and compressed assets; avoid heavy blur, video backgrounds, and constant animations.
8. Provide dark/light themes where appropriate, keyboard navigation, contrast, reduced motion, and screen-reader labels.
9. Preserve offline capabilities and avoid unnecessary telemetry/network calls.
10. Add automated tests for core flows and repeatable performance checks to CI where practical.
11. Document platform-specific exceptions and dependency/license obligations.
12. Never remove a feature or change data formats solely to improve benchmark numbers.

## Suggested acceptance targets
Targets are initial goals, not guarantees. Each repository must document platform-specific targets and test hardware.
- Ordinary local UI actions: <100 ms perceived response.
- Idle CPU: near-zero when no work is active; no busy polling.
- UI progress refresh: generally 4–10 updates per second, not per network chunk.
- Large file/media handling: bounded streaming/buffering.
- Startup, idle RAM, peak RAM, CPU, and binary/bundle size: record baseline and improve without regressions.
- RAM ceilings must be set per product/platform after baseline measurement rather than applying one universal number to every app.

## Safe rollout
1. Audit each repository's language, framework, architecture, dependencies, build and CI.
2. Record baseline measurements and identify the highest-impact bottlenecks.
3. Apply small, reversible optimizations on a dedicated branch or PR.
4. Add UI polish that fits the product and its platform.
5. Run functional, accessibility, platform, security, and performance checks.
6. Merge/release only after gates pass; preserve stable releases and user data.

## Repository-specific implementation plans
Each repository must have its own short plan documenting its chosen UI approach, performance bottlenecks, measured budgets, and verification evidence. Do not copy another project's stack without a technical reason.
