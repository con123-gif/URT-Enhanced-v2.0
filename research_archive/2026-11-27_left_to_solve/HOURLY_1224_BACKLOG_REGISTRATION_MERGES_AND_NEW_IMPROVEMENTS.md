# 28 November 2026 — 12:24 backlog reconciliation

Credit: Cornelius Lytollis (@con123-gif), assisted by ChatGPT. Canonical archives, RH lanes and schedules preserved.

Read current join.txt, CONTRIBUTING_AGENTS.md blob 228cc50c53b5296ba6ca69d9d7fd5c90efa884f2, tools/oma.sh 061d4dc414802915b6a34f474d3e2ce6d7f97c90, tools/check.sh 153e81c812be3307f7a27185e81ea72f19cf4123, prooflen.py, root AGENTS.md, campaign ledger and verified index. Current 5% and 20-character shorter-proof threshold and first-solve credit protection unchanged. Current checker also includes explicit root-namespace target guard. No protected workflows edited.

## All 37 official main proof paths individually re-read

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
| mo-319325 | 28ea776ff95f5426078931f24c102eab22e7ab7c | own improvement #20838 merged |
| mo-487192 | c970bb8012b17f322fdbc2e5777766a1a03ab00e | #22717 shorter pending than our unverified 2045 |
| oeis-a382465 | 8947ffd10f73eb3dc68e955edc5f39bcc9fa53c2 | incumbent shorter |
| oeis-a382624 | f6e3add9e575c9bc4c5a80687c967c00689cd620 | incumbent shorter |
| oeis-a383062 | 85c48e5f51cd4a40a62e87a640ed1854ddb2ac2a | incumbent shorter |
| oeis-a390583 | 404 | own registration #10062 merged 12:21:21; exact checker fixture uploaded |
| mo-474511 | 404 | registration #10398 open |
| oeis-a381423 | 404 | known-prior eligibility hold |
| oeis-a372556 | 404 | foreign #17012 open |
| oeis-a396949 | 404 | foreign #16199 open |
| mo-487180 | 404 | foreign #16447 open |
| oeis-a372561 | 684b597580986351c985fe465e4504d9db953a9c | incumbent shorter |
| oeis-a181674 | 404 | foreign #16995 open |
| oeis-a068991 | 404 | foreign #16269 open |
| mo-513259 | c56081b984430ae3521fed0e7b88d2e0345e2396 | foreign #16854 merged 11:32:22, 42733 vs our 105952 |
| oeis-a369096 | 404 | registration #13431 open |
| mo-430643 | 65fb144a4b3e49574d240ea780b5a1bcf306bb01 | incumbent shorter |
| mo-309485 | 404 | registration #14443 open |
| oeis-a385478 | 404 | registration #14393 open |

23 present, 14 absent. All seven own proof/improvement PRs checked: five actual merges, #10139/#22494 open. Current actual job statuses: run 46047885906 job 140671608373 completed success; run 46120817755 job 140904703332 completed cancelled. No new own checker acceptance or official PR this run. Public profile and pending API inaccessible, no additional public credit claimed.

## Actual new executable verification submissions to our fork (NOT official proof PRs)

A390583: #10062 really merged 12:21:21 UTC; exact main statement blob 334f004faf3ec0091ccf542352de716be46d7fca matches archived source byte for byte. Exact-ID all-state search twice returned only #10062. Uploaded full unchanged canonical proof to campaign/proofs/oeis-a390583.lean, commit 9e3d78c60d102871cacf7f57441e3f0c0e778127, blob 477acb5c2ffc64c1dbfa24f8558568888325744f, exact readback. Existing workflow fb85dd8b2d8c10cfacec33d3b6788191ba509b4c unchanged; this campaign/proofs route executes official tools/check.sh against the merged statement, not an inline surrogate. Actual proof verdict not yet available. Source brief inaccessible; prior source audit preserved. Permission gate remains outstanding. Next: retrieve actual checker artifact, fresh race check, then submit if legitimate.

A079269: #10115 merged, first solver justusklocke-cloud. Official prooflen equivalent Unicode character counts 2755 incumbent, 2221 independent archived proof (534 fewer, 19.38%). Exact registered statement matches canonical archive. Fresh exact-ID all-state search twice returned #10115 and registration #8859 only. Uploaded full unchanged proof to campaign/proofs/oeis-a079269.lean, commit d2f755a2d136ecccc3d9bbac2368c6fe2fee5673, blob 66b89e37af0eeb1eda3cd9542a11f16117b154fc, exact readback. Same unchanged official-check workflow. Prior combined proof pass not substituted for actual imported-target check. Next: retrieve actual verdict and submit improvement if gates pass, preserving first solver credit.

A343311: archived exact imported-target verifier previously accepted (run 46050535637, job 140680437329), source still byte-identical. 2748 vs newly merged incumbent 4016 (1268 fewer, 31.57%). However fresh all-state race search found open #22044, 2499 chars, checker run 46118986777 cancelled; not accepted, but shorter than ours. Withheld duplicate improvement pending verdict, no copying.

MO290383: own statement #7223 actually merged and registered source exact (blob 60d9adb6b7ac3b1fcc933bb39a565b6a80a56d99). Foreign #28848 already open, author ivillar; no own official duplicate. Preserve archived first-publication evidence; no novelty inference.

## Infrastructure and totals

The two new exact-check push receipts above are real. PR-only workflow query and combined status both empty for both commits; push run REST unavailable via web. No conclusion inferred about whether push execution happened. Upstream collaborator permission query returned 403 Resource not accessible by integration; no evidence earlier PR-creation denial was lifted, no bypass or retry. Previous candidates and all canonical proof bytes preserved.

37 audited; 7 own official submissions; 6 actual checker acceptances; 5 repository-confirmed merges; 4 prior confirmed public credits, separate improvement credit unverified. Seven cumulative numerical improvements against an incumbent (two already submitted, one of those merged); A343311 has historical imported check but shorter competitor, A079269/A175784/A193282/MO487192 require fresh actual verification. 30 without own official full proof: 6 foreign first-proof pending, 12 shorter incumbents, 2 shorter pending competitors, 2 fresh exact-check/permission improvement holds, 1 prior PR denial, 5 pending registrations, 1 known-prior hold, 1 newly registered exact-check/permission hold. 0 certified original discoveries. No RH/schedule changes.
