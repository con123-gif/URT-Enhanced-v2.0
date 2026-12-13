# Publication and manager handoff

Append-only G1/G2 run 20261213T125645Z. All five replay parts and report were created and read back exactly as submitted through the GitHub connector. Archive SHA256 fae4a337d777e31b88e1172be778f7ced6c3f901e2ccaf775a6e8223e45f85a1; 29056 base64 characters. Local SHA256SUMS validated all 13 entries. Private ZIP, replay text and report backups uploaded successfully.

| File | Commit | Verified blob |
|---|---|---|
| REPLAY.part01.b64 | 51df2fcde38820fb9d9c3b75275f19970f467672 | 82e7d4d8dfd5a096cc83b0d1bb314df537e35f81 |
| REPLAY.part02.b64 | 5c8470c994049e49c89e4555871af3189108e74e | 78ed9b6c3b3c02a981e793ebe41e4c3dd16372c5 |
| REPLAY.part03.b64 | 8d4606092bdfe4387373e288cdc485523912771f | 146429607e86ff6893f38ab97fb18fcf836c78ea |
| REPLAY.part04.b64 | e06008a5b6c6f14803f9721513c794b805ef0f84 | ba4c73d3cea566122e8527b18b203fe9b394c81a |
| REPLAY.part05.b64 | a12b127e289160907ce5a34782d5571eca79001b | 760d1111c089997acfd345a28aadd5f4f816cc4c |
| REPORT.md | 078b72309c10e554205dffcc622e663d4dea0753 | 07fe342c5a109154d60a37ad130ba50d14ab187b |

Reconstruct:

```sh
cat REPLAY.part0{1,2,3,4,5}.b64 | base64 -d > replay.tar.xz
echo 'fae4a337d777e31b88e1172be778f7ced6c3f901e2ccaf775a6e8223e45f85a1  replay.tar.xz' | sha256sum -c -
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay && sha256sum -c SHA256SUMS
```

Follow REPORT.md for executable tests and independent reviewer assignments. The compensating polar intertwiner is exact, and both bands gauge equivalent for this connection; the competing flat rigid transports and nonrigid-source incompatibility prevent physical selection. Exact loop/return and Hamiltonian tests do not establish 120-degree phase selection or a physical clock. No independent manager validation. One GitHub concurrent branch-head 409 on part03 resolved append-only after verifying path; no overwrite. Initial report read visibility failure corrected using returned library ID. Last substantive execution 13:04:46.90 UTC, wall proxy 482s including retrieval/coding, shorter than 600 seconds; active duration and constructive share not independently metered. No RH archive or schedule changes. All original sources left unchanged.
