# Publication receipt — geometric transfer 20261214T042659Z

Append-only publication on newtons-cathedral. Both artifacts matched the original Git blob hashes and were read back byte-for-byte at their immutable commits and verified on the branch.

- REPORT.md commit: 8e9b7550c45204ed939e15c8d6dff0671ebd42bb; blob a0fbd284e6125065d6397102590389419c600be9.
- REPLAY.txt commit: ef1615cea1551b95a845df7b40ab7467703bdb30; blob cd27f7353e54732fca1ce60f20bd114e3a59c6c0.
- Decode replay: base64 -d REPLAY.txt > replay.tar.xz; verify SHA256 029f69590f55eaf743d683974a1e2ea315662f20ff8e9325a9261c2f976d5466, extract, then sha256sum -c SHA256SUMS.
- Private archive, replay text and report backups uploaded successfully.
- Constructive execution wall-time proxy and limitations, initial errors, alternative mechanism, scope and manager handoff are recorded in REPORT.md. No independent active-time meter; ten active minutes not certified. No physical gate promotion or manager validation yet. RH and schedules unchanged.
