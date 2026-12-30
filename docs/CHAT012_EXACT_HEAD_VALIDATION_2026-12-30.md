# CHAT-012 exact-head validation evidence — 2026-12-30

## Source revision

- Repository: `HVA09/ai-chat-app`
- Pull request: [#868](https://github.com/HVA09/ai-chat-app/pull/868)
- Branch: `security/chat012-postgres-storage-resource-guards-20261229`
- Exact HEAD: `2fdd66633a668934b0ce5ac6ffa6afc5a1cbe177`
- Scope at this HEAD: source-audit/design-gate documentation only; no guard model, migration, runtime wiring, or PostgreSQL guard concurrency tests.

## Exact-head GitHub Actions

- CI run [52655716579](https://github.com/HVA09/ai-chat-app/actions/runs/52655716579): **success**.
  - preview-builder: success (including pytest and Docker build)
  - backend: success (Ruff, pip-audit, compileall, Alembic upgrade, ORM/schema parity, downgrade/re-upgrade, backend tests)
  - frontend: success (tests and build)
  - SDK: success (Python and JavaScript tests)
  - production-compose: success (configuration validation and backend image build)
- CodeQL run [52655716825](https://github.com/HVA09/ai-chat-app/actions/runs/52655716825): **success**.
  - JavaScript/TypeScript: success
  - Python: success

## Interpretation and limits

These results establish that the repository's configured CI and CodeQL workflows passed on the exact documented PR head. They do **not** establish that CHAT-012's PostgreSQL storage-resource guards have been implemented, that a global lock order is acyclic, or that external provider I/O is serialized against concurrent admissions and deletes.

The current PR remains Open/Draft/Unmerged. Do not mark CHAT-012 Done or merge #868 on the basis of documentation-only CI. Required next evidence remains implementation plus independent-session PostgreSQL concurrency tests covering upload admission, reader renewal/release, parser source-open/hold finalization, preview publish/read/cleanup, direct compensation, stale cleanup-worker reclaim, sorted multi-key acquisition, and deadlock behavior.

## Safety boundary

No production migration, deployment, secret, customer-data operation, or manually triggered paid CI was performed for this validation.
