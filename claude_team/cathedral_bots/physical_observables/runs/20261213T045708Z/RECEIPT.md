# Publication and verification

Append-only publication on `newtons-cathedral`, verified by reading both files back from the branch and comparing decoded bytes against local FNV-1a64 fingerprints.

- REPORT.md: commit `0071e66ad54a8439727b43bbeeb9f8dfd1e09c4e`, blob `0846b75c37af049cf6f1576022fc723bd1f3c7b5`, decoded bytes 17010, FNV-1a64 `80cacbc940bd3a5a`.
- replay.tar.xz.b64: commit `3f841d5e952e51450146811267e5816eea63a872`, blob `6ed146872ff5277b8d68224ddb6d40be03658122`, decoded bytes 21588, FNV-1a64 `f9311738e3b62083`.

Replay: `base64 -d replay.tar.xz.b64 > replay.tar.xz`, SHA-256 `2b1c00d04d36b3414a0c4a2b6eb73691faaf492b063a24d35fcb0a0ba1b38822`; `tar -xJf replay.tar.xz`; `sha256sum -c SHA256SUMS`. Execute the three scripts per REPORT.md. Private checkpoint upload succeeded. Exact proof and simulation candidates await manager and independent reproduction; no empirical claim or physical gate promotion. No RH or schedule changes. Run wall proxy to last new executed calculation 501s; active duration not independently metered, ten-minute target not certified. No idle padding.
