# Append-only T1/T2 publication receipt

Run 20261213T173744Z branch newtons-cathedral lane entropy_dynamics. Exact UTF-8 file comparison at each resulting commit.

- REPORT.md: commit ba2a009d024093015562c2a56cdbad3929f0379e, blob 6e0b27b7928c3cd8c24fdbae354acd23572db080, 21020 bytes, verified true
- replay.part00.b64: commit 14c34f366934c241402d718366d28e600d170864, blob 4d73a4924e8c8777f0d85bcb181cf992ed991240, 26000 bytes, verified true
- replay.part01.b64: commit 669fadb1ff852216a4db928aed9231d6bc0029aa, blob 69cb79e3176203ce961b99a3f07f92218c07fb41, 26000 bytes, verified true
- replay.part02.b64: commit 09f7a50bac4fe43bbb1b03720c8f925d1cc36de0, blob e2935733da81b7328a3eab13c5e223306ac3d9a0, 26000 bytes, verified true
- replay.part03.b64: commit ab35e81d4fe1e439cfcf986920deecb6c6b97f11, blob 72332fad129728c5d875a532207ca339f020540f, 880 bytes, verified true
- SHA256SUMS: commit 11b5d3b866a12bccc4a9179fa99b666ac01a2ab5, blob 53b97d435231a9367edeaaecca2011882d9297a8, 2122 bytes, verified true

Concatenate replay.part00.b64 through replay.part03.b64 in order, base64 decode to replay.tar.xz. SHA256 de3acea9477d545a0db5e650f4b774bd04ba38f42baf57e3c97c5bb0f863e69b. Extract and verify embedded SHA256SUMS. Source provenance and exact commands in REPORT.md. No original private source bytes, measured fits, physical gate promotion, RH or schedule changes. Manager/V1 review pending.
