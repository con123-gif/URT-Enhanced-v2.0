# Append-only T1 publication receipt

Run 20261213T163944Z, branch newtons-cathedral, lane entropy_dynamics. Exact UTF-8 readback at resulting commit verified for all three files.

- REPORT.md: commit a94747d1442c340ad066349c67afab7c23278dca, blob fbac258728b64b12e9bf6ffe03e702eea94aa348, 13966 bytes, verified true
- replay.part00.b64: commit 9de7e2946766c8a344ec38e751be4a0a7b3bffaa, blob 5794f77d934fba6c3844c25c0885ed95e17cbb03, 25644 bytes, verified true
- SHA256SUMS: commit f777847489e65495167840b31a825a5a060d5918, blob f559abb6bd964703202852a0a06ad0757db7d0cd, 1263 bytes, verified true

Decode replay.part00.b64 to replay.tar.xz; SHA256 6d6c7bb3172523d8b13199ed948b9561e667fc2cd71aaacc56ee636a7715f95e. Extract and verify embedded SHA256SUMS. Public artifacts contain derived code/output only; pinned sources acquired separately. Manager/V1 review pending; no physical gate promotion. RH/schedules unchanged.
