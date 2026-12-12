# Publication and replay receipt — R1 20261212T191251Z

Append-only commits to newtons-cathedral, each read back exactly at its commit SHA:

| Artifact | Commit | Blob |
|---|---|---|
| REPLAY.tar.xz.part00.b64 | a59aa24d06638bcbffe511651e74dd6c73d6a139 | cb47b11daf970ee2a8e5cc7ecbe9906d846be984 |
| REPLAY.tar.xz.part01.b64 | de9a12f11ea20df1a2976f6ba4bb3f39a309e76d | e3900f36091b12dc1e276c0ffe7c4d35987b321a |
| REPORT.md | e51cafb5b6090dc579122385b09e4237459717b1 | 2a13955639a9c394396f6f063b4b2af4328c1777 |
| CROSSWALK.md | fa78eff414f9c8911f773757bce9ea70ab4040b1 | 4db54c89456e57845ee60d4cf9c1ac70755d2383 |

Reassemble: `cat REPLAY.tar.xz.part00.b64 REPLAY.tar.xz.part01.b64 | base64 -d > REPLAY.tar.xz`. Archive length 31648 bytes; SHA256 4d47bd51298e9e152636314e854894b073c9bc2fdd1bb9f7e404f36dd9cc8da9. Extract with `tar -xJf REPLAY.tar.xz`; check `sha256sum -c SHA256SUMS`; follow REPORT.md section 4. Archive contains exact report and crosswalk, executable checks, raw outputs including initial failures, and actual C1 worker code/report/log backfill, not historical private sources. Obtain NOV7 source from its pinned public provenance separately.

Private backup was uploaded successfully. All 15 lanes audited in CROSSWALK. No RH files or prior worker files modified; no schedules changed. No physical gate promoted; independent review required. Timing proxy not certified active time. Initial receipt write encountered a concurrent branch-head 409 conflict; this is the retry. No user-facing notification under the gate.
