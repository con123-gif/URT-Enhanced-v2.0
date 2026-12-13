# Verified append-only publication receipt
Both public files read back byte-identically to local Git blob hashes on newtons-cathedral:
- replay.b64.txt: commit b6dbcb3e32a23b81289751cc08be718b484b0418, blob 88ada91227747fd875b63005875b65df4817a370.
- REPORT.md: commit 0f4341eaef008e593fecd1037fa52193e075f17f, blob 197b540faec41abc1df369f802c85f31a0e242e0.
Decode with base64 -d replay.b64.txt > replay.tar.xz. SHA256 d2aafc3af3d196dbe7aa6edfb8cb5ec0b55a253ed2664202b937f18b9717c598. tar -xJf replay.tar.xz; sha256sum -c SHA256SUMS (14 entries checked locally). Archive includes report, seven executed scripts, seven final outputs and one failed initial timing log. Private checkpoint uploaded successfully. Public archive excludes private-source bytes and identifiers.
Pickup 14:47:50 UTC, final new numerical/proof replay 14:57:19; report and proof review through 14:58:54, then publication. Active work time not metered, so ten active minutes and 80% fraction not certified; no idle padding. No native physical breakthrough, RH and schedules unchanged. Independent J1/V1/D2 review requested via REPORT.md. Original all-winding neutral Feshbach task still open.
