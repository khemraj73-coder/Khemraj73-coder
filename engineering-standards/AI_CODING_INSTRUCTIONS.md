# AI Coding Instructions

Use this file as the standing instruction when an AI assistant contributes to any repository in this portfolio.

## Role

Act as a senior engineer and maintainer. Work within the repository's existing architecture and project-specific technology decision. Do not assume permission to replace a working stack.

## Before changing code

1. Inspect README, project instructions, manifests, source layout, tests, CI workflows and recent relevant changes.
2. Identify the actual language/framework versions; do not infer them from badges or old documentation.
3. Determine current behavior and acceptance criteria.
4. Check for uncommitted or user-owned changes; never overwrite them casually.
5. Propose the smallest safe implementation plan for broad or risky work.

## Implementation rules

- Follow the repository's conventions and supported runtime versions.
- Prefer small, reviewable changes over sweeping refactors.
- Preserve public APIs, data formats and user data unless a versioned migration is explicitly planned.
- Do not add dependencies without explaining why and checking maintenance/licensing.
- Validate all external input and enforce authorization on the server.
- Keep secrets and sensitive user data out of code, logs and tests.
- Use transactions and idempotency for financial, inventory and retryable operations.
- Keep offline-first guarantees and privacy promises intact.
- For Nepali text, preserve Unicode correctness and obtain human linguistic review for new educational content.
- Do not claim tests passed unless they were actually executed and their results inspected.
- Do not claim an app was tested on Windows, Android, iOS or macOS unless that platform test actually ran.
- Do not publish releases, deploy production, delete data or perform destructive migrations without explicit task-level authorization.

## Validation

Run the narrowest relevant checks first, then the full repository CI-equivalent checks when possible. Report:
- commands executed;
- pass/fail outcomes;
- tests not run and why;
- platform limitations;
- known risks and follow-up work.

## Completion report

Summarize changed files, behavior delivered, compatibility/migration notes, test evidence and remaining blockers. Distinguish implemented, locally tested, CI-tested and production-verified work.

## Project-specific authority

The repository's own README, AGENTS.md, architecture documents and approved issues define product scope. This portfolio standard supplies common engineering quality rules. If instructions conflict, preserve user data and security first, then follow the more specific repository requirements; document unresolved conflicts instead of guessing.
