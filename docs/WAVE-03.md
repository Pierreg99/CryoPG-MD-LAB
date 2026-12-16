# Master Wave 03 — CI repair and boundary regression

## Verified input
PR #2 HEAD a7881acdd9f8b327190b1fd7b53834cde27c772e; run [49721096481](https://github.com/Pierreg99/MD-Omega/actions/runs/49721096481), job 153164592750.
Actual log: 20 Python tests ran in 0.158s, OK. JS syntax and dependency installation passed. Playwright package installation passed. Chromium installation failed: "Playwright does not support chromium on ubuntu26.04-x64". Browser E2E skipped. No push run returned for this HEAD.

## Changes
- Pin Ubuntu 24.04 for the existing Playwright version; extend bounded job timeout to 15 minutes. Keep CI concurrency and read-only permissions. Do not remove browser tests or bypass failures.
- Add nine HTTP contract tests covering assets/CSP, path allowlist, host and origin rejection, malformed payloads, preview escaping, size and media rejection.
- Add four CLI subprocess tests for CommonMark, GFM tables and lint exit codes.
- Expected total: 33 unit/integration tests; actual new run pending. Browser E2E not accepted.
- No new dependencies, providers, paid API calls, releases or merges.

## Acceptance
Wave 02's 20 tests confirmed for its pinned input only. All 100 roadmap phases remain not individually accepted. New tests and pinned runner require fresh CI evidence. Full standards corpus, task lists/autolinks, dependency hashes, mobile and keyboard E2E, diagram/publishing/knowledge modules remain open.
