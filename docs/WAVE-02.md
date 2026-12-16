# Master Wave 02 — evidence and scope

Repository renamed to MD-Omega, stable ID 1496903843. PR #1 was merged before this mission. New branch based on main 838c0d9f759fa024f498e61895e2df84900ff85a.

## Verified baseline (remote job logs inspected)
| Run | Job | Result |
| --- | --- | --- |
| 49435045488 | 152169685379 | 4 tests OK, checkout deprecation warning |
| 49435053448 | 152169708503 | 4 tests OK, checkout deprecation warning |
| 49435274930 | 152170460922 | 8 tests OK, JS syntax OK |
| 49435280558 | 152170480075 | 8 tests OK, JS syntax OK |
| 49435693935 | 152171926383 | 8 tests OK, checkout deprecation warning |

No confirmed failing test. Checkout upgraded to v5 to address Node 20 warning; new CI verification pending.

## Implementation
- Preserve legacy renderer and CLI regression contract.
- Integrate markdown-it-py 4.2.0 with HTML disabled, CommonMark preset and selected GFM table/strike rules. Version pinned for reproducibility, not latest-version claim.
- Local HTTP server serves only three assets, validates Host and Origin; sandboxed preview disables link destinations/images. Not hardened for public deployment.
- README template (confirmation), export, advisory heading validator, safe mode selector and responsive split layout.
- 12 new unit tests plus browser smoke script. New tests: NOT_RUN when this document was authored. No full CommonMark/GFM conformance or accessibility audit.
- DE/EN lessons 1–3. Existing 100-phase list remains the source of truth; no phase marked accepted without new evidence.
- CI PR and main pushes only; bounded timeout, no merge or release.

## Next bounded wave
Review actual CI logs, fix proven failures, add HTTP rejection and CLI integration fixtures, actual CommonMark spec corpus, GFM task lists/autolinks, dependency hashes, browser mobile and keyboard coverage, README link checker. Then diagram, publishing, knowledge and remaining modules. No external paid services.
