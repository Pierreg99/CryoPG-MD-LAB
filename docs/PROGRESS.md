# Evidence / Nachweise

## Wave 01 — observed remote baseline

- PR [#1](https://github.com/Pierreg99/CryoPG-MD-LAB/pull/1), head `adc480c52acbfe66f627c65165abf6272326a051`.
- [CI run 49435053448](https://github.com/Pierreg99/CryoPG-MD-LAB/actions/runs/49435053448): completed, success.
- Job 152169708503 logs: Python unittest ran 4 tests, OK; node --check apps/studio/studio.js succeeded. PR merge-test commit fd251205e78832c8b8cf376978b0b5092fc6794d.
- Existing studio is heading/paragraph-only; no browser E2E or standards compliance verified.
- Checkout action reported Node 20 deprecation warning. Review action upgrade/pinning in a separate wave.

## Wave 02 — incremental CLI

Adds a local UTF-8 CLI, 1 MB input limit, four subprocess tests and bilingual quick start. Existing Python renderer and browser implementation retained. New tests are NOT_RUN until a new CI result is available. The 100-phase roadmap remains open pending individual acceptance. No automatic merge.

A parallel JS prototype passed 25 isolated function checks, but its commit was not applied: the branch advanced concurrently. It is not part of PR #1 and is not accepted evidence for this repository.

## Next

Verify new CI; prioritize common fixtures shared by Python and browser, browser E2E, actual CommonMark/GFM integration, secure rendering and visual README expansion. No paid providers or external publishing.
