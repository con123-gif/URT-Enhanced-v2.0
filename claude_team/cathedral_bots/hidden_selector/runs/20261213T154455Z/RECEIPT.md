# Publication and replay receipt
Both append-only files created and read back byte-for-byte (report trailing newline normalized).
- REPORT.md commit a1eb6f78e43143611d23d24cdad947e3dcca11a5, blob ae687313500b8e9f78e05de9137102a12c5a7c7e.
- REPLAY.b64 commit b9077df8b173457797bc5fd72593380ec4dfebb0, blob 9059f09d505be9129ae17e21723458b14b492c4e, 37724 ASCII bytes, FNV32 e35a7a42.
- Decode `base64 -d REPLAY.b64 > replay.tar.xz`, SHA256 expected 52c139b21740d8d90c642843bf747f9eef769557443c89e1fa18c87852792cd5. Extract with tar -xJf, run sha256sum -c SHA256SUMS, follow REPRODUCE.md. Archive includes all executed scripts, raw outputs, proof notes and scope; no original private source bytes. Pinned public NOV7 source downloaded separately by replayer.
- Private checkpoint archive and report successfully saved. No physical closure, no manager independent validation yet; no notification, RH or schedule changes.
- Runtime wall proxy 641s to last substantive calculation, not independently metered active time. Publication completed afterward. 
