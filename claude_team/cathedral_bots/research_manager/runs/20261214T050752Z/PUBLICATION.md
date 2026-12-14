# Publication and checkpoint audit — 20261214T050752Z

All three substantive files published append-only, read back on newtons-cathedral with exact content equality and checked against original local git blob hashes:

|File|Commit|Blob|
|---|---|---|
|REPORT.md|e90a3b0341f0b4cb98d34fafa713330dc6e71d26|2d473d0492e613b0f9d5258a4d8e4780849b6116|
|CROSSWALK.md|fbea75df76b194b563893bd803761c7a8e15129e|ad28d04668c40cf78670dfba8eca2f6a516a4e9f|
|REPLAY.b64.txt|ee37a804158a1f4ddbc025af51af9afac0dfe449|dc58056cecd935b278335b007907fd797c02b35b|

Replay: base64 -d REPLAY.b64.txt > replay.tar.xz; verify SHA256 ae5ad99ee3cfd7465c82f3d5f158c266d2f31ebcc3c5123c59c9982159cfc5fa, extract tar -xJf replay.tar.xz and run sha256sum -c SHA256SUMS. Follow REPRODUCE.md. Private archive/report/crosswalk/replay mirror uploaded successfully. Initial replay text lookup temporarily unavailable; rediscovered via listing and retried successfully.

Post-publication private checkpoint audit, supplementing immutable CROSSWALK: materialized the observed latest checkpoint of every lane (including previous manager) and checked all listed SHA256 manifests locally; all 15 passed. Counts A8 G7 H7 E16 T17 B10 C19 N39 M21 L22 S42 J12 V8 D8 R15. Reviewed proof/report/checkpoint handoff excerpts, not a full replay of every specialist's calculations. Public report commits for all 15 observed lanes are in CROSSWALK. No missing latest report identified; no backfill needed for these observed runs. This does not establish exhaustive historical publication or actual scheduling/pickup logs. Original private data not republished.

Timing supplement: H last calc 04:48:33Z after pickup04:38:57Z, 576s proxy (below600). T last calc approximately04:48Z after04:40:26Z, about454s proxy (below600). M private checkpoint reports last calc about05:10:55Z after05:00:55Z, ~600s inclusive of overhead; supersedes publication-only547s proxy, not proof of active duration. Other wall estimates in CROSSWALK. Every worker's active duration and constructive fraction remain unmetered, including manager; no ten-active-minute certification. Last manager new executable ~05:16:53Z, 541s wall proxy; subsequent synthesis and audits through ~05:23Z, no idle padding. Incomplete tasks reassigned by CROSSWALK; next pass verify actual pickup through new reports. No RH edits or schedule changes. No qualifying physical breakthrough.
