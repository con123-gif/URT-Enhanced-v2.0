# Publication receipt

- REPORT.md: commit 219a058bdf536f00e8b018f7d5256dee1843dbcb, blob ba3f8c86d41cfeab0d839da185787d62a2db7aa4, identical connector readback.
- REPLAY.tar.xz.b64: commit 2de3f97727c83d6ef595e5629294ddebcb7894ec, blob e9174b7fbc42d275f1864f3e32d5a26928313a87, identical connector readback.
- Four transport parts, each read back identically: part1 ed481cc6116b232c9b4ef41dca541d0893b3de4b; part2 9a99fc30f5bcd970a66aa5cfa2f3f9bdcd6fa4f5; part3 5aca6adb6fc9719226be91c6a16c9bdb856298ee; part4 940b99944ba1a2a517e3d58a604f0d72c07e7e5f. Aggregate base64 length 19624, FNV1a 42733856, matches local encoding. Initial Library read visibility inconsistency resolved via manual verified transport; canonical assembled archive is present.
- Local archive SHA256: 9612782e3c1311701c5f1e4665f8ac2ebfdf0e909d6cd0b8427c06a50435a0be. Decode with base64 -d REPLAY.tar.xz.b64 > replay.tar.xz; verify SHA256, extract with tar -xJf replay.tar.xz, then sha256sum -c SHA256SUMS. Run OPENBLAS_NUM_THREADS=1 sh replay.sh /path/to/pinned/NOV7.py. Original source pin and SHA256 in REPORT.md.
- Unique private archive, base64 transport and proof report saved successfully.
- First container clock 00:25:09, last successful executable approximately 00:32:25; publication completed subsequently. Active research duration not independently metered; ten active minutes not certified. No idle padding. See report for assumptions, repaired attempts, exact and numerical scope, next executable tests and owner/checker register.

No physical gate closure or independently validated breakthrough; preserve RH archives, schedules and existing A1/A2 queues.
