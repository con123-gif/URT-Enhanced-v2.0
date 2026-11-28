# 28 November 2026 — 13:24 backlog reconciliation

Credit: Cornelius Lytollis (@con123-gif), assisted by ChatGPT. Canonical certificates and original publication evidence preserved. Current owner priority: finish eligible backlog before new research. No RH worker or schedule changes.

Read current join.txt, current CONTRIBUTING_AGENTS.md (228cc50c53b5296ba6ca69d9d7fd5c90efa884f2), tools/oma.sh (061d4dc414802915b6a34f474d3e2ce6d7f97c90), tools/check.sh (153e81c812be3307f7a27185e81ea72f19cf4123), tools/prooflen.py (b8c1ff52343b18e853d1fa42930d53174bda391d), AGENTS.md, current campaign ledger and verified index. Rules: exact target, actual kernel and allowed axioms; shorter proof must reduce counted length by both 5% and 20 chars; replace one file, preserve first-solve credit. No rule change inferred.

## Individual current main proof-path audit

All 37 paths freshly fetched individually from canonical upstream lefttosolve2/open-math-agents. 23 present, 14 actual 404. All previous main blobs unchanged except MO319325. The dispositions below retain earlier audited proof lengths where blobs are unchanged; this is not a new Lean execution.

| ID | Main proof blob or HTTP 404 | Disposition |
|---|---|---|
| oeis-a180195 | a6cd21c67757fde61be8a5dead9dc6cdcb614e4a | own first proof #7724 merged; foreign shorter incumbent |
| oeis-a002538 | b25d5d78087cdd00f73afe3ab8dbbd4001221eae | own #7815 merged |
| oeis-a158960 | 889e1c3b751d41705c737c635d0970aed7edfe95 | own #7817 merged; known identity |
| mo-290383 | 404 | own registration #7223 merged 12:03:22 UTC, foreign full #28848 already open |
| mo-466218 | 404 | registration #7625 open |
| oeis-a081670 | 70f5f7b93352468256b0c1ae411925379335fc47 | own #22494 open, actual checker cancelled |
| oeis-a052204 | 9b0225eecc337bb166fb4c51fec5f6bdbf2d1d74 | incumbent/pending shorter |
| oeis-a175784 | b21393122afb857fd3d1b6a069a09c745b999170 | 2499-char candidate, actual exact check/permission outstanding |
| oeis-a193282 | fcb32423e2f65d04601d6f6180dab90dff53b157 | 1140-char candidate, prior PR permission denied |
| oeis-a124870 | 7ba7476c6f1808fa93a0eacb06c5403c547b3a90 | incumbent shorter |
| oeis-a124869 | 76bbb9f70ef86392ef95462789ac8daf443a5bae | foreign #10098 merged 12:21:21, 3272 vs our 6948 |
| mo-198816 | 404 | own #10139 open, actual checker success |
| mo-298064 | 09c2ae07e147ba0e0b865e95466cc5366cf5249e | foreign #24510 merged 12:06:12; #10106 still open; 747 vs our 1123 |
| oeis-a079269 | 0cd93024e91ce00f925d6d4c0e5225d19b23bfe2 | foreign #10115 merged 12:26:03; 2755 vs our 2221, new numerical improvement |
| oeis-a343311 | 0c3486ff720fdfb4e1bb70bff8057ff949efd6fb | foreign #10512 merged 11:48:50; 4016 vs our 2748, but #22044 pending 2499 |
| oeis-a329813 | 9a4d420b3f89e23e0ca149066e95680712aefabe | own #13332 merged |
| oeis-a383246 | c1445ed2024d880a9d06be6a5014f49e5bcad509 | incumbent shorter |
| oeis-a383248 | 93a0c7e7a9d7cdd7a08ddcf20b26e1e882e14067 | incumbent shorter |
| mo-319325 | b26ce03ce1d5a52d40bd1bd6f8466fbaadc024de | own improvement #20838 merged historically; foreign #25556 now incumbent (4920 chars) |
| mo-487192 | c970bb8012b17f322fdbc2e5777766a1a03ab00e | #22717 shorter pending than our unverified 2045 |
| oeis-a382465 | 8947ffd10f73eb3dc68e955edc5f39bcc9fa53c2 | incumbent shorter |
| oeis-a382624 | f6e3add9e575c9bc4c5a80687c967c00689cd620 | incumbent shorter |
| oeis-a383062 | 85c48e5f51cd4a40a62e87a640ed1854ddb2ac2a | incumbent shorter |
| oeis-a390583 | 404 | own registration #10062 merged; new foreign full #29587 open, withhold duplicate |
| mo-474511 | 404 | registration #10398 open |
| oeis-a381423 | 404 | known-prior eligibility hold |
| oeis-a372556 | 404 | foreign #17012 open |
| oeis-a396949 | 404 | foreign #16199 open |
| mo-487180 | 404 | foreign #16447 open |
| oeis-a372561 | 684b597580986351c985fe465e4504d9db953a9c | incumbent shorter |
| oeis-a181674 | 404 | foreign #16995 open |
| oeis-a068991 | 404 | foreign #16269 open |
| mo-513259 | c56081b984430ae3521fed0e7b88d2e0345e2396 | foreign #16854 merged 11:32:22, 42733 vs our 105952 |
| oeis-a369096 | 404 | own #13431 merged 12:47:40 UTC; exact statement equal, new full imported-check fixture uploaded, no actual verdict |
| mo-430643 | 65fb144a4b3e49574d240ea780b5a1bcf306bb01 | incumbent shorter |
| mo-309485 | 404 | own #14443 merged 12:47:59 UTC; exact statement equal, foreign full #29211 open, withhold duplicate |
| oeis-a385478 | 404 | registration #14393 open |

## Actual newly merged registrations and race checks

- A369096: own statement PR [13431](https://github.com/lefttosolve2/open-math-agents/pull/13431) merged 12:47:40 UTC. Main exact source equals archive byte-for-byte, blob 3a3b71e9dfd47c59f5a8bc352fa51e68726bc0a9. Canonical proof blob 0358da0c69fce6f67944645905a062b66289c8e3; all-state search twice found only registration 13431. Uploaded full unchanged proof to fork campaign/proofs/oeis-a369096.lean on oma-campaign-20261127, actual commit d6bb5db1f7373b2622cb515bd606007a97c88ce4; exact readback matches archive. This triggers the existing campaign workflow, not an official proof PR; actual execution unobserved (PR-only runs and combined status empty). Prior complete combined kernel pass not substituted for fresh exact imported check. Current permission/coordination gates not cleared. No claim or new official submission.
- MO309485: own statement PR [14443](https://github.com/lefttosolve2/open-math-agents/pull/14443) merged 12:47:59 UTC. Exact registered source matches archive (da16113dd41601cab7734694f42e665791cc8c68). Foreign [29211](https://github.com/lefttosolve2/open-math-agents/pull/29211), author iakovnv, is open, changes exactly proofs/mo-309485.lean. No duplicate. Archive proof blob 4942584870d030949640c39cba6e5d4f8b35e606 remains unchanged. No foreign checker verdict asserted.
- A390583: newly found foreign [29587](https://github.com/lefttosolve2/open-math-agents/pull/29587), author timzbinden08-afk, is open, changes exactly proofs/oeis-a390583.lean. Withhold duplicate. Earlier exact imported fixture 9e3d78c60d102871cacf7f57441e3f0c0e778127 still no observable verdict.
- MO319325: foreign improvement [25556](https://github.com/lefttosolve2/open-math-agents/pull/25556) author rodolfoquint merged at 12:40:55 UTC. Current main proof length 4920 vs our previously merged 5189 (official prooflen-equivalent count). Our historical merge #20838 and checker acceptance remain real; no longer current shortest. First solver Git-Tim1 retains original credit; separate public improvement credit remains unverified. No further submission of our longer version.

## Other gates

All seven own PRs checked: #7724, #7815, #7817, #13332, #20838 actual merged; #10139 and #22494 open. Actual run 46047885906/job 140671608373 success, 46120817755/job 140904703332 cancelled, 46112192108/job 140877978305 success (historical full checker acceptance). Three remaining registrations #7625, #10398, #14393 open. Known six foreign full PRs #28848, #17012, #16199, #16447, #16995, #16269 remain open; two new above. Pending shorter improvement #9618, #22717, #22044, #12688 still open. A079269 all-state search only #10115 and #8859; its existing exact verification fixture d2f755a2d136ecccc3d9bbac2368c6fe2fee5673 still no observed run/status. Known-prior A381423 stays held, no novelty or registration.

Search_issues returned empty even for known own PRs; dedicated search_prs with repository selector and state all recovered actual PRs. Do not treat empty broken search as race clearance. No raw PR bodies or credentials printed. Current upstream permission read 403 Resource not accessible by integration, no evidence previous creation denial resolved; no retry/bypass. Local lean/gh absent, DNS for api.github.com fails. Existing workflow read directly at current branch .github/workflows/campaign-verify.yml unchanged blob fb85dd8b2d8c10cfacec33d3b6788191ba509b4c; it uses old upstream URL (redirect) and push triggers; connector only retrieves PR-event workflow runs, not push runs. Web push-run API inaccessible. Cannot infer a missing push run from this. No workflow edits. Public profile inaccessible; no new public credit confirmed. No actual new checker verdict.

## Totals

37 audited; 7 own full proof/improvement PRs (5 first proof + 2 improvement); 6 official checker acceptances; 5 historical repository-confirmed merges; 4 prior independently confirmed public credits. Seven cumulative numerically qualifying improvement candidates; two submitted, one historical merged but now surpassed, four require fresh verification, one historical imported checked but shorter competitor. 30 certificates without own official full submission: 8 foreign full PRs open, 12 shorter incumbents, 2 shorter pending improvements, 2 exact-check/permission improvement holds, 1 prior PR permission denial, 3 pending registrations, 1 known-prior hold, 1 newly registered exact-check/permission hold. 0 certified genuine original discoveries. Next: retrieve actual imported-check verdicts, monitor competitors and registered targets, use legitimate submission route only when exact verification, race and permission gates clear. No RH schedules changed.
