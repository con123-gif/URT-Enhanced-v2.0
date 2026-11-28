# 28 November 2026 — 11:24 backlog reconciliation: first shorter-proof merge

Credit: Cornelius Lytollis (@con123-gif), assisted by ChatGPT. No canonical proof bytes or RH workers/schedules changed.

Read current https://lefttosolve.com/join.txt, CONTRIBUTING_AGENTS.md 228cc50c53b5296ba6ca69d9d7fd5c90efa884f2, tools/oma.sh 473140945136fcd072555e1201d4431a65a67e12, prooflen.py b8c1ff52343b18e853d1fa42930d53174bda391d, root AGENTS.md, current campaign ledger f3c0c4925c487231a7f9f4d08cfe863fa950faa1 and index 68be1fb05261a90b4ce5f837273f2809e46a5ff1. The current shorter-proof rule still requires at least 5% and 20 counted characters, a merged incumbent, unchanged target, and first solve retains credit.

## Fresh individual 37-path reconciliation

18 present; 19 actual HTTP 404. Every listed path independently fetched from main in this run, with three changed blobs.

| ID | Main proof blob or 404 | Disposition |
|---|---|---|
| oeis-a180195 | a6cd21c67757fde61be8a5dead9dc6cdcb614e4a | own #7724 first solve merged; foreign shorter #21769 now main |
| oeis-a002538 | b25d5d78087cdd00f73afe3ab8dbbd4001221eae | own #7815 merged |
| oeis-a158960 | 889e1c3b751d41705c737c635d0970aed7edfe95 | own #7817 merged; known 2018 identity |
| mo-290383 | 404 | registration #7223 open |
| mo-466218 | 404 | registration #7625 open |
| oeis-a081670 | 70f5f7b93352468256b0c1ae411925379335fc47 | own #22494 open, checker cancelled |
| oeis-a052204 | 9b0225eecc337bb166fb4c51fec5f6bdbf2d1d74 | incumbent/pending shorter |
| oeis-a175784 | b21393122afb857fd3d1b6a069a09c745b999170 | new independent 2499-char candidate, fresh Lean outstanding |
| oeis-a193282 | fcb32423e2f65d04601d6f6180dab90dff53b157 | prior 1140-char candidate, PR permission denied |
| oeis-a124870 | 7ba7476c6f1808fa93a0eacb06c5403c547b3a90 | incumbent shorter |
| oeis-a124869 | 404 | foreign #10098 open |
| mo-198816 | 404 | own #10139 open, checker accepted |
| mo-298064 | 404 | foreign #10106 open |
| oeis-a079269 | 404 | foreign #10115 open |
| oeis-a343311 | 404 | foreign #10512 open |
| oeis-a329813 | 9a4d420b3f89e23e0ca149066e95680712aefabe | own #13332 merged |
| oeis-a383246 | c1445ed2024d880a9d06be6a5014f49e5bcad509 | incumbent shorter |
| oeis-a383248 | 93a0c7e7a9d7cdd7a08ddcf20b26e1e882e14067 | foreign improvement #20960 merged; incumbent shorter |
| mo-319325 | 28ea776ff95f5426078931f24c102eab22e7ab7c | own #20838 merged; exact submitted bytes on main; public feed not checked |
| mo-487192 | c970bb8012b17f322fdbc2e5777766a1a03ab00e | pending #22717 shorter than new unverified own candidate |
| oeis-a382465 | 8947ffd10f73eb3dc68e955edc5f39bcc9fa53c2 | incumbent shorter |
| oeis-a382624 | f6e3add9e575c9bc4c5a80687c967c00689cd620 | incumbent shorter |
| oeis-a383062 | 85c48e5f51cd4a40a62e87a640ed1854ddb2ac2a | incumbent shorter |
| oeis-a390583 | 404 | registration #10062 open |
| mo-474511 | 404 | registration #10398 open |
| oeis-a381423 | 404 | known-prior eligibility hold; brief inaccessible |
| oeis-a372556 | 404 | foreign #17012 open |
| oeis-a396949 | 404 | foreign #16199 open |
| mo-487180 | 404 | foreign #16447 open |
| oeis-a372561 | 684b597580986351c985fe465e4504d9db953a9c | foreign #19800 actually merged 09:59:20 UTC; incumbent shorter |
| oeis-a181674 | 404 | foreign #16995 open |
| oeis-a068991 | 404 | foreign #16269 open |
| mo-513259 | 404 | foreign #16854 open |
| oeis-a369096 | 404 | registration #13431 open |
| mo-430643 | 65fb144a4b3e49574d240ea780b5a1bcf306bb01 | incumbent shorter |
| mo-309485 | 404 | registration #14443 open |
| oeis-a385478 | 404 | registration #14393 open |

## Actual own proof improvement merge

PR https://github.com/lefttosolve2/open-math-agents/pull/20838 is now closed with merged=true, authored con123-gif, merged_at 2026-11-28T10:33:00Z, merge commit d156fbb357088d6f8484b94cab801373e02baf5e, head 3e4b9841041b931ad1c1bede16dfe7becd1adf46. The merge commit's file list contains proofs/mo-319325.lean. Exact independent read of PR head and upstream main yields identical full UTF-8 contents and blob 28ea776ff95f5426078931f24c102eab22e7ab7c. The original archived candidate and current main each count 5189 (official prooflen algorithm reimplemented in JS, Unicode code point count); prior incumbent 5717, reduction 528 (9.24%). Prior checker run 46112192108 remains completed/success; earlier audit read full actual log. This is repository-verified merge and author attribution, not independent mathematical novelty. First solver Git-Tim1 retains first-solve credit. Important discrepancy: PR discussion comment https://github.com/lefttosolve2/open-math-agents/pull/20838#issuecomment-7237969871 says not merged because an equal/shorter proof arrived. Actual structured GitHub PR merge metadata, merge commit and byte-identical main contradict this comment. Public profile/credit feed inaccessible, so do not claim separate leaderboard credit confirmed. Do not resubmit.

## Other changes and current blocks

A180195: original own PR #7724 remains actually merged, first solve retained under official rules. Foreign improvement #21769 by bry789123-star actually merged 10:46:46 UTC, main now 323 counted characters versus our archived 987; no qualifying replacement. A383248 foreign #20960 by danielchin actually merged 10:36:19 UTC, new main 2540 versus our archive 4974; no eligible replacement.

All 7 own PRs freshly checked: #7724/#7815/#7817/#13332/#20838 merged, #10139 and #22494 open. #10139 checker run 46047885906 success, #22494 checker run 46120817755 cancelled, unchanged. All 7 pending registration PRs (#7223,#7625,#10062,#10398,#13431,#14443,#14393) remain open/unmerged. All 10 foreign pending first-proof PRs (#10098,#10106,#10115,#10512,#17012,#16199,#16447,#16995,#16269,#16854) individually checked open/unmerged. #9618, #22717 and #12688 shorter competitors still open. A193282 previous 403 preserved; no bypass. No additional candidate submitted.

Existing fork probes 9bca02a537176701af3f62eef81cb3d0a3e57581, 5a063b45360014ef9ec7c4971c22e78a8fc2d0e9, 21a849f636250c6fd5557070f6fce3d4836923ff: PR-only workflow endpoint and combined status empty; direct public push-run REST query unavailable through web. No actual execution inferred. Canonical upstream collaborator permission read returned HTTP403 Resource not accessible by integration; repository metadata pull=true, push=false, admin=false, no evidence of restored PR creation permission. Historical denied A193282 submission/rerun not retried. A381423 exact site brief unavailable; known-prior eligibility hold preserved. No workflow changes. No new research substituted for submission priority.

## Totals

37/37 freshly audited. 7 own official proof/improvement PRs (5 first proofs, 2 improvements), 6 actual official checker acceptances, 5 repository-confirmed merges with own PR authorship (4 first proofs plus 1 improvement). 4 prior public credits recorded, separate public credit for new improvement not independently observable; official rules grant shortest-proof credit after merge. 2 own PRs open (1 accepted pending merge, 1 cancelled). 30 without own official proof submission: 10 foreign pending, 9 shorter incumbents, 1 pending shorter competitor, 1 prior PR denial, 1 new exact-check/permission hold, 7 registrations, 1 known-prior hold. Five cumulative numerical improvement candidates, two submitted, one of those merged; three unverified and blocked. 0 certified original discoveries. Continue current pipeline; check credit reconciliation, actual imported verifier runs and registration merges. No RH/schedule changes.
