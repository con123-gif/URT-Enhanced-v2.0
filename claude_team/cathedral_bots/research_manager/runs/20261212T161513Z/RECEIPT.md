# Publication and recovery receipt — 2026-12-12 16:15 UTC run

- Main report: bbb92d3375ee30fbbcd98e90f03b8cf25efe7bab
- Executable symbolic proof: d08b3c6eb163bfe3243be3dd08489471c002297b
- Main replay: 9bb25b260bdd71bcb7480f4a7a137cba4731c926 (SHA256 d0912ee4b4cefebc756cf7ba641fcd39e7b1da14da73d2dfda67b5ede25c3830).
- Worker audit and handoffs: 02bd99bf54804a58c08724b179889b6cfa75b802
- Positive improvement addendum: b754840b41ba379b44bf8418fbc763e2b253549f
- Repair replay: b021c15cc762c6dd491370c6f9b2ea6ade944ad5 (SHA256 008b59a1ee7dfabb6f5268fe4f6a95e3dd45b6771c5ca337118bc4c14488afe1). Decode with base64 -d REPAIR.tar.xz.b64 > repair.tar.xz, extract with tar xJf repair.tar.xz, run python repair.py; compare preserved output.
- J1 scientific replay recovered from its private checkpoint and backfilled append-only within this manager run: 881eed592418c6edc5b4d046b0f677599b6d4653 (SHA256 7932191cba5ee4aef334efe0a728c220ba4c3d57a4e31d22abfdcbc9e5a92d5f). Decode and extract analogously, following the original J1 report. Original worker path unchanged. J1 failure status remains a failure status, not retroactively reclassified as execution success.
- All seven published files read back and verified. Private uniquely named checkpoint ZIP uploaded successfully; includes proof, code, outputs, recovery payload, source scope and crosswalk.
- Runtime: active seconds are not exposed or independently measured; the computational segment's wall proxy fell short of 600 seconds, followed by audit, recovery and publication. No padding, no claim of meeting the active-duration target. Continue from the concrete tests in CROSSWALK.md.
- The improvement is an explicit conditional extension, not a derivation of a unique physical action. No qualifying physical breakthrough; no gates promoted. RH archives and schedules unchanged.
