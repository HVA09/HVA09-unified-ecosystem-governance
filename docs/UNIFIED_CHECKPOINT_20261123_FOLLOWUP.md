# Coordinated checkpoint — 23 Nov 2026 (follow-up)

## Lumen findings
- PR #168 is CLOSED but not merged. It was based on historical main `5774c857...`; do not assume Policy B implementation is present on current main. Rebuild/reconcile the change against current main before considering it.
- PR #177 is open Draft on current main `7240b77...`. It binds AGS grade events to exact resource-link launch context, but CI and Moodle/Canvas sandbox acceptance remain required.
- Issue #134 (learner-controlled Python lab running in application origin) is a high-priority security isolation investigation. Pyodide/WASM is not itself a browser-origin security boundary; verify API/CORS/CSRF/CSP and design isolated origin or sandbox iframe, restrictive CSP, validated messages, cancellation/time/resource controls, regression tests. No student-facing broad enablement until evidence.
- Issue #150 has a concrete grade-passback target-binding defect and requires explicit resource-link context. #177 claims to address it, subject to review/testing.
- Open Lumen PRs include #177, #176, #166, and legacy stacked #154/#16–#23; avoid merging stale stack. #166 documents historical baseline and is not current-state evidence.
- LUM-011 backup gap remains open; restore drill is still missing.

## AI Chat App findings
- #733: snapshot/retention locking superset of #725, still open and mergeable; body documents waived independent review and branch 50 ahead/16 behind. CI on current candidate was still in progress at last check; must reconcile main, obtain completed checks, and review risks.
- #738: open and non-draft, stacked on #733; 5 CI jobs and CodeQL passed; backend 687 passed. Automated Codex review hit usage limit and no formal approval. Synchronous cleanup still lacks durable outbox for failure of external delete.
- #739/#740 webhook/storage cleanup work continues as a dependency chain.
- #756: storage profile foundation CI/CodeQL passed; not full storage-profile acceptance.
- #757: transactional delete CI passed; two warnings and duplicate scheduled-task-run uniqueness error logged; review required.
- #758: reader lease protection is Draft; last race test corrected but latest CI/CodeQL not yet visible.
- #743 queued webhook recovery passes prior CI, but rebased current checks in progress and SSRF DNS pinning remains incomplete. #751 DNS pinning is a separate Draft.
- #741 defines Stage operational acceptance; runtime Worker/Beat, replay, metrics, and lease sizing still need a disposable Stage environment.
- #745/#746 isolated E2E test infrastructure and #748–#750 concurrency/cleanup recovery tests are open drafts.
- The AI Chat stack has many dependent PRs; avoid independent merges and require chain order, exact-head checks and review.

## ERP
- Only open PR #15 (Draft docs checkpoint) observed. No code or database change.
- Tenant scoping/cutover gate remains blocked; `TENANT_DATA_SCOPING_ENABLED=False`.

## Actions in this checkpoint
Read-only review only; no product changes, database migration, merge, deployment, secrets, or production actions.
## Priority recommendation
1. Lumen issue #134 security isolation review before broad learner-facing Python lab availability.
2. Reconcile Lumen Policy B implementation against current main (closed #168 is not merged).
3. Review LTI #177 exact-resource grade target binding and sandbox acceptance.
4. AI Chat stack reconciliation and independent review for #733/#738, then sequential review of cleanup/storage stacks; stage-only acceptance for #741.
5. Continue ERP gates and AI Core/Unified Ecosystem design/inventory.
