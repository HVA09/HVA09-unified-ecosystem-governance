# Unified execution checkpoint — 23 November 2026

This is a fresh read-only coordination checkpoint; it does not imply product changes, production execution, or acceptance.

## Current verified repository heads
- Lumen main: `7240b77f706adc6706b14b0163809e244d46a965`
- AI Chat App main: `26976f74b73b3f3f4ab3dd7001e945ff85d85b78`
- ERP Global Pro main: `577c105d81bd7b7c926965c0ed7c94379c1cb695`

## Lumen
- PR #172 changes were incorporated into main, including leaderboard privacy/UI handling and analytics privacy-related documentation.
- PR #168 (Policy B content ownership) is open, non-draft; head `84cd430f00078a4bbfab091386049168969b42d0`. CI 4/4 passed: backend, frontend/build, browser E2E, secret scan. Its migration/tests still need review; CI success is not migration acceptance.
- PR #177 is a Draft integrated AGS/LTI branch. Sandbox acceptance and targeted review of endpoint/lease/transaction details remain gates.
- PR #154 is stale and not mergeable; avoid treating its historical checks as current.
- PR #176 is a checkpoint docs Draft and may overlap this coordination work.
- LUM-011 upload-volume backup/restore gap remains unaddressed by an actual restore drill.

## AI Chat App
- PR #733 is non-draft, mergeable but 50 ahead / 16 behind main per body; its recorded independent review gate was explicitly waived. CI/CodeQL 8/8 passed on its head, but stale-base reconciliation and the risk of security-critical concurrency changes mean it is not merged here.
- PR #738 is stacked on #733; CI/CodeQL 8/8 passed. Do not merge out of stack order.
- PR #739 is Draft stacked on #738; CI/CodeQL 8/8 passed, still awaiting integration/review.
- PR #725 remains Draft and is superseded in this retention stack; avoid duplicate effort.
- Additional open PRs include #740–#758 across storage, cleanup leases, webhook reliability, quotas, and E2E. They form dependency chains and should be triaged as a stack, not merged independently.

## ERP Global Pro
- PR #15 docs checkpoint is Draft; its four CI checks passed.
- ERP-002 remains blocked on an actual user-authorized SQLite v8 copy restore/preflight.
- `TENANT_DATA_SCOPING_ENABLED=False`; no tenant activation or cutover.

## AI Core / Unified Ecosystem
- Continue inventory/design/contracts only. No open-weight runtime, shared identity/SSO, or policy engine deployed.
- Governance PR #2 remains open; checkpoint is read-only.

## Cycle decisions
- No merges or production/database changes in this cycle.
- Do not merge security-sensitive stacked AI Chat PRs solely because CI passes; stale-base reconciliation, independent review/explicit risk handling and order of stack matter.
- Next: triage stacks and compare heads to current main; inspect Lumen #168 migration and PR #177 in detail; maintain ERP gates; update governance only with evidence.
