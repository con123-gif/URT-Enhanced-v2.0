# Publication and replay verification

Run 2026-12-13T10:19:40Z, G1/G2. Append-only publication complete. No physical gate closed; independent manager/audit reproduction requested. No RH work or schedule changes.

| File | Commit | Readback blob |
|---|---|---|
| REPORT.md | fd618c0719dcd45d1845651d34c32e7e48ae8d80 | db075c1c37a314909cd74e5159ec1556a452834c |
| REPLAY.part00.b64 | e7d2813de48ca8e857cc345ee5b4a36981f6ca61 | 6d1c5c850e011ff61c0f4be592deae326da2fe59 |
| REPLAY.part01.b64 | 368c979339c04bf33b6b919bed83dc9e13747ab8 | 5fb33bd1dfad3a6637c83281cca24491aa524088 |
| REPLAY.part02.b64 | 5d544bb97bc5aed76c49945718092f51e36ef7ea | 447a2b91a25c73b987591375e6390a3a24351d13 |
| REPLAY.part03.b64 | 8c4e7152a4282a07d7d97ff9d0f19dcaa4b8def3 | 76a4d2d7f31ad6c9e5655def0c44f13c594613a4 |
| REPLAY.part04.b64 | 5545062177d53483ad88964070224d806971c869 | 81c19cd711d9f976844666c83d7d006f585c98e6 |

All six files fetched successfully from branch. The five replay parts, concatenated and decoded from actual GitHub readback, yielded 16576 bytes with SHA256 70d0505d750212671fa6387f5c5ebb27dfb587725ffa6f1287c1c53fdd6e337f, identical to the locally generated archive. Reproduce with cat REPLAY.part*.b64 | base64 -d > replay.tar.xz, tar -xJf replay.tar.xz, then follow REPORT.md. Archive contains four executed scripts and four corresponding outputs. Native source separately retrieved at pinned commit as specified in report. Private full checkpoint saved. Public report condensed relative to private proof notes; no private source bytes published.

Execution proxy: pickup 10:19:40 UTC; final substantive calculations and report at approximately 10:31 UTC (over eleven minutes elapsed); publication verification after 10:37 UTC. Active research time cannot be independently metered here; elapsed wall time is not an active-duration measurement. Initial unrounded interval attempt timed out, corrected rational interval computation executed; conditional finite-amplitude optimization and 4D extension do not establish physical identification, unprepared live-charge attraction or a unique chirality. See report for precise limitations and next tests.