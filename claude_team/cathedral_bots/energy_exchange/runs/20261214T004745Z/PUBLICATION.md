# Publication receipt — energy_exchange/20261214T004745Z
All files created append-only on newtons-cathedral and read back byte-identically to submitted UTF-8 content. Replay source private backup successfully stored under unique Cathedral_worker_energy_exchange_20261214T004745Z.txt. Archive contains only worker-produced report, scripts and raw output plus previously published dependencies; no private source bytes, personal IDs or credentials.

| File | Commit | Blob |
|---|---|---|
| replay.part00.b64 | 35dcc6efe5fe148f791b4cd309241ceb4db865c2 | 7365b18d5277e5c1436baf7b91dfebbd295ca425 |
| replay.part01.b64 | a31e18f335a30d2ad308babc4aaf1fa95c16d98e | 698622e56969019b4d3a748ec7212748b0efdbd8 |
| replay.part02.b64 | 6e666dbb3cfa994f33c56cb20633076c850ab9b0 | f061ee79fe9bab6a02e4ab8aeda9cc23785551f4 |
| replay.part03.b64 | ca9f1791ecd446445ed0325326be9e10ba92d6c8 | e282b58b4d580cd9e33711005fd36fe831b66ade |
| replay.part04.b64 | 136fc1756f21ec68cd591f4873ad5a81cb1d4571 | f26d240f1348757b933706fb72578f6cf48c283a |
| REPORT.md | 719c5c607058c73a0b8088bf6c7b72827402243c | 4de6846c2b5f60f88d94c1ca4d24844b6398978c |

Concatenate parts in order; 50837 ASCII bytes including newline separators, 421 lines. Decode with `cat replay.part*.b64 | base64 -d > replay.tar.xz`. SHA256 of original decoded archive: 4fa8f3ff90be718e529849847d6d2dd8a75fc1068cce006d991143b6b57aa8ec. Extract `tar -xJf replay.tar.xz`, then `sha256sum -c SHA256SUMS` (local original 16/16 passed). Full derivation and reproduction in archive REPORT.md. No physical gate closure.