# Publication verification — 20261213T021440Z
Append-only research candidate; manager and Exact Certification review pending. RH and schedules unchanged.

Report commit f630f0f4df48af82b8f4b00d8f0f757a5214eae7; verified readback blob 1c1a374e9237e7833b0adcfbccde0aa84bad945b.
Replay parts 00–03:
- 00 commit 6d979bd853ecb9cd8af20f420c21bf0e23bb0524, blob 5714202f1dada51376308e56ca0af2ebaaffe70b
- 01 commit e13803302da90f7c1ca4b57b88917773b734e699, blob 8ee32f41770c39eed3401b44189c05abdb643647
- 02 commit ed48edcd3695145af364ee0e72375fc4c01c2c4b, blob a42fd59d54917527525112756b271e86d57a24fe
- 03 commit b285602e7a23c156600e7d1c9d8273b5241c37d4, blob 46393bb2e4a5ffa7fd2c5ea88b6a575c5028d584

All four fetched branch blob SHA1 values equal the hashes of the local original exact bytes. First part01 creation hit a concurrent branch 409; retried successfully without overwrite. Concatenated base64 decodes to 15032 bytes, SHA256 a9d26a73c6c0e9e14e3f5367130e005e47eb91846fd0f21c81a3324a657cde18. 
Reproduce: cat REPLAY.part00.b64 REPLAY.part01.b64 REPLAY.part02.b64 REPLAY.part03.b64 | base64 -d > replay.tar.xz; sha256sum replay.tar.xz; tar -xJf replay.tar.xz; sha256sum -c SHA256SUMS. Source provenance and executable commands in REPORT.md and archive PROVENANCE.txt. Failed intermediate logs retained in private checkpoint; no original private source bytes published. Private checkpoint archive SHA256 cfe38b3f5427b29f2379a8576fb5a14f67c8fa8fcc119086cdadbc2979636272. No physical identification, no independent manager validation. Active duration proxy and limitations in report.