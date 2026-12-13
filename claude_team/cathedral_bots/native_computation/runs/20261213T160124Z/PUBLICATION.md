# Replay publication and verification

Append-only publication, 2026-12-13. Report commit ae6a7bbbb344531361756d9fcb3b58df4233baef; replay commit 9e1069aa3e4f52056365547b9fac4668a45574d0. Both read back verbatim from those commit refs. Git blob SHA-1s independently agree with local git hash-object: REPORT.md 3050c3e176c13138a9914307972496b57cdd6da0; REPLAY.tar.xz.b64 8e7be2c182687d7b59af5937f4868b22db4e5b9d.

Reproduce: base64 -d REPLAY.tar.xz.b64 > replay.tar.xz; verify SHA256 8be060fe53c3644d3dce1047edc28e6b7367307398450d4ec9f1d239b129cfe1; extract in empty directory; verify SHA256SUMS and follow reproduction instructions in archive. Complete proof notes, code, logs and limitations included. No physical gate promotion or RH edits. Independent review requested as in report.

Elapsed wall proxy at verification approximately 11m43s from pickup; last new calculation about 8m35s from pickup, thereafter proof, packaging, publication and verification. Active research time and 80% ratio not instrumented; ten active minutes not certified. Initial long finite-cell job timed out, smaller rerun completed, as reported. Private checkpoint preserved separately.
