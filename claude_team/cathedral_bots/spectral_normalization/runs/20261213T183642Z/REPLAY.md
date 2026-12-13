# Replay and publication receipt
REPORT.md commit f51c415992fc9f6756e594bff0dabab8a567bbc6, verified blob a2b5e7943c0464bd0d7a0f29c678780169dcc2be. Append-only replay files replay.part00.b64 through replay.part06.b64 all read back and checked against uploaded byte sequences. Their Git blob hashes independently match local git hash-object (last part has an added terminating newline, harmless for base64).
```
00 e8fad6f93f782dd27039620aad8d3d390a387585
01 7fd57da3b0bd111b95b5a89361a5653aa503a74f
02 50467b2ae2efc23565aba0cbb313c875428d641d
03 c51c49e4d2da53c3c36828d772ca7ca30c5cea40
04 eff2bcde6bcef44c775f9cfd4f4c8dd91b403537
05 42c37416e26467e406a58369373cd4c149fad049
06 435d07a640832db6fdcd7bf8a58030870728b7d8
```
Replay: cat replay.part*.b64 | base64 -d > replay.tar.xz ; sha256sum replay.tar.xz
Expected 23264 bytes, SHA256 3e77790a6fcd7d39ca1d50468548d0a2956131e7a1679d1eb5b2d0b239573f95. Extract with tar -xJf replay.tar.xz, check sha256sum -c SHA256SUMS, follow README.md. Archive contains actual executed scripts, logs, failed attempt logs, geometry and Q161 regeneration instructions. Derived NPZs and raw chain arrays only in private checkpoint, not public. Code transfer was via the exact worker-produced base64 text; last part create was followed by tool-call cap and then a 422 on duplicate create; existing blob read back exactly, no overwrite. Reported block errors are approximate and do not include all systematic MC biases; trial caps of slice updates and diagnostic width are explicit implementation choices. Additional execution of match.py after both seed arrays existed: seed822 Wilson actual connected [2.0277855665e-9,1.8180498280e-8], q² variance [2.0013441351e-8,1.7943432584e-7], inverse covariance diagnostic [49966419.190591134,5573069.675115979]. These are not alpha. No physical gate promotion. RH/schedules unchanged.
