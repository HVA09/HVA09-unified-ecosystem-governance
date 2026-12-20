# Unified Developer Control Plane — Architecture Baseline

- Status: Proposed architecture baseline; implementation is staged and non-production by default.
- Owner authorization: The repository owner authorized starting the unified-platform work on 2026-12-20.
- Scope authority: DEC-018/DEC-019 and `docs/UNIFIED_SCOPE_3_WORKSTREAMS_2026-12-05.md`.
- This document does not authorize production deployment, shared identity, database changes, paid services, or live provider traffic.

## 1. Goal

Provide one developer-facing place to understand, test, and troubleshoot the active A ecosystem while preserving product autonomy.

The platform should make it possible to:
- See service and repository health in one dashboard.
- Inspect API/contract versions and integration dependencies.
- Run isolated local integration tests and contract checks.
- Correlate failures across services using request/correlation IDs.
- View CI, PR, security-scan, and test evidence against exact commit SHAs.
- Identify which service, contract, or change caused a regression.

"Unified" means coordinated developer workflows and explicit APIs. It does not mean a monolith, shared database, shared login session, or mandatory central runtime.

## 2. Active scope and source baselines

The active governance scope is limited to AI Chat App, AI Core, and Unified Ecosystem.

| Component | Repository | Verified main SHA (2026-12-20) | Current role |
|---|---|---|---|
| Product application | `HVA09/ai-chat-app` | `a32c5bc05d9f619af785380124896607b78b5d29` | Owns user-facing chat, agents, tools, workspaces, files, product identity and product data. |
| Shared AI capability layer | `HVA09/a-core` | `ac20aed052229c9e2cd56cd4882c405af619dfd3` | Mock-only gateway foundations and architecture/security baselines; not production-ready. |
| Evaluation support | `HVA09/a-ai-evaluation` | `17de7e68b623e4e0f0477c626e77cb27d2ff7680` | Standalone evaluation CLI, datasets, reports and local read-only dashboard; no production integration by default. Treat as a supporting component pending scope mapping, not a fourth governance workstream. |
| Containment evidence | `HVA09/ai-chat-app-containment-lab` | `349a6b19ff51f0a017994b5a7ddc8c9b689d8f86` | Disposable, manually triggered security/containment experiments only; never a production control plane. |
| Governance | `HVA09/HVA09-unified-ecosystem-governance` | `ba8d09d288594965040ab62665ee5270eec2dece` | Shared architecture decisions, interface standards, risk and integration coordination. |

Lumen and ERP are cancelled under DEC-018 and DEC-019. Their repositories and historical data must remain untouched; they are not platform targets.

## 3. Architecture decision

Adopt a **Control Plane + Independent Product Services** architecture.

### Control plane responsibilities

The first control-plane release is a local-first, read-only developer dashboard. It may:
- Read repository metadata, PR state, CI and CodeQL evidence through narrowly scoped GitHub access.
- Read service health/readiness endpoints from explicitly configured non-production targets.
- Validate OpenAPI documents and provider/consumer contract compatibility.
- Orchestrate tests only in disposable local or CI environments.
- Display service topology, dependency state, correlation IDs and sanitized diagnostics.

It must not:
- Proxy ordinary product traffic or become a mandatory runtime dependency.
- Read product databases directly.
- store user conversations, file contents, access tokens, provider keys or production secrets.
- issue user sessions or replace product authorization.
- deploy, migrate, restart, or mutate production resources in the initial phases.

### Product data plane

Each product continues to own its:
- User identity, sessions, memberships and authorization.
- Database, files, memory, retention and deletion.
- API implementation and release lifecycle.
- Service credentials and product-specific policies.

Service-to-service calls are direct and contract-based. The control plane is not an API gateway for user or model traffic.

## 4. Logical components

1. **Service Registry** — a version-controlled manifest of service name, owner, environment, base URL, health endpoint, OpenAPI location, contract version and data classification. No automatic network discovery in phase 1.
2. **Health Collector** — bounded-timeout checks of explicitly configured non-production health/readiness endpoints. Health is evidence, not authorization.
3. **Contract Registry** — versioned OpenAPI/JSON Schema artifacts, compatibility checks and provider/consumer test links. Contract source remains in the owning product repository.
4. **Test Orchestrator** — invokes allowlisted, disposable test commands/workflows; records commit SHA, environment, result and artifacts. No production targets.
5. **CI & Security Evidence Adapter** — read-only GitHub PR, Actions, CodeQL and dependency evidence, always keyed by exact repository + SHA.
6. **Observability View** — sanitized logs/metrics/traces and correlation IDs. Never centralize conversation bodies, uploaded file contents, credentials or raw sensitive payloads.
7. **Developer Dashboard** — unified view of service state, contracts, tests, PRs, security findings and recent failures.

An event bus is not required for the first release. Add asynchronous events only when a measured workflow needs them; do not introduce a broker merely for architectural symmetry.

## 5. Integration boundaries

### AI Chat App

- Remains the product runtime and source of truth for product users, conversations, projects, files, workspaces, tools and permissions.
- Its existing `/health` and `/ready` endpoints are candidate health signals; verify their exact semantics and avoid exposing dependency detail publicly.
- Existing developer API versioning and OpenAPI output should be inventoried before proposing any new public endpoint.
- No change to auth/session behavior or product database is part of the initial control-plane work.

### AI Core

- Remains an optional shared capability service; AI Chat App must continue functioning if AI Core is unavailable.
- Current gateway foundations are mock-only. Do not send real user context or provider traffic.
- Before any product integration, complete authenticated service ingress and cryptographic delegated-grant verification, including issuer/audience/subject binding, expiry, revocation, replay controls, resource/capability scope and fail-closed behavior.
- Select OIDC workload identity, mTLS, or a justified layered approach only after evaluating the actual deployment topology and operational ownership.
- Runtime/platform selection and production deployment remain separate decisions.

### A AI Evaluation

- Initially runs as a local/CI evaluation tool against synthetic or explicitly approved fixtures.
- It must not receive production credentials or unredacted user data by default.
- Reports should include dataset/model/adapter versions, run identity, commit SHA and reproducibility metadata.

### Containment Lab

- Supplies disposable evidence for containment and lifecycle properties only.
- Its manual POC workflows are not global required checks and do not authorize runtime activation, worker integration, migrations or production changes.

## 6. Security and reliability requirements

- Product identities and sessions remain separate; no shared cookies or token reuse.
- Every service call must authenticate the workload and independently authorize the requested capability/resource.
- Product-owned authorization remains authoritative; caller-supplied user/workspace/project IDs are not proof of access.
- Use least-privilege service credentials, explicit audiences/scopes, bounded lifetimes, rotation and tested revocation.
- Enforce deadlines, payload limits, concurrency limits, bounded retries with jitter, idempotency where required, and circuit breakers where appropriate.
- Propagate opaque request/correlation IDs; redact secrets and sensitive payloads from telemetry.
- Treat health checks as availability signals only, never as trust or permission signals.
- Keep the control plane read-only and non-critical to product availability.
- Do not weaken repository rulesets or security gates to accelerate delivery.

## 7. Delivery sequence

### Phase 0 — Inventory and contract baseline
- Record current repository SHAs, APIs, health/readiness semantics, workflows, data ownership and security boundaries.
- Identify existing OpenAPI generation and test commands.
- Build a dependency map without changing product runtime or production.

### Phase 1 — Local control-plane skeleton
- Add a local-only dashboard and static service registry.
- Display repository/CI evidence and non-production health results.
- Add strict configuration validation, safe defaults and a mock-data mode.
- No network listeners exposed publicly; no secrets or database connections.

### Phase 2 — Contract and test automation
- Add OpenAPI linting and consumer/provider contract tests.
- Run integration tests in disposable Compose/CI environments.
- Capture exact SHAs, run links and sanitized failure summaries.

### Phase 3 — AI Core non-production integration
- Only after service authentication and delegated authorization are implemented and verified.
- Use synthetic fixtures first, then explicitly approved non-production context.
- Test deny paths, revocation, replay, tenant/resource isolation, timeouts, provider outage and usage accounting.

### Phase 4 — Operational readiness
- Establish measurable service-level objectives, alert thresholds, incident runbooks, backup/recovery and rollback.
- Evaluate deployment options and costs with evidence.
- Production is a separate owner decision and is not authorized by this architecture baseline.

## 8. Acceptance criteria

- A developer can see the status of every active component from one local dashboard.
- Every displayed CI/security result is tied to the exact repository and commit SHA.
- A missing/unreachable service is reported as unavailable without breaking other services.
- Invalid registry entries, malformed contracts, incompatible schemas and failed contract tests produce actionable failures.
- The control plane has no direct product database access and stores no product secrets or user content.
- AI Chat App remains operational when the control plane or AI Core is offline.
- AI Core integration is blocked until workload authentication and delegated-grant verification pass negative security tests.
- Local/CI integration tests use disposable data and never target production.
- No production deployment, database migration, shared SSO, paid service or secret rotation occurs without a separate explicit decision.

## 9. Owner decisions recorded for this phase

The owner has authorized starting architecture and non-production platform work. The following are implementation choices, not blockers for Phase 0/1:
- Keep product repositories and databases independent.
- Use a local-first control plane rather than a mandatory API gateway.
- Start with AI Chat App inventory, then map AI Core, Evaluation and Containment evidence.
- Keep production, live provider credentials and data-plane activation out of scope until their security and operational gates are met.

## 10. Evidence and change control

This document is an architecture baseline, not evidence that the platform has been implemented. Update status only when code, tests and exact-head CI evidence exist.

Existing governance PRs #7, #14 and #15 retain their own scopes and states; this work must not modify or repurpose them. Use one focused PR for this architecture phase. Later implementation phases should use separate, non-overlapping PRs in the owning repositories.
