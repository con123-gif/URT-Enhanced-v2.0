# Publication verification — A1/A2 — 2026-12-14

All five files read back successfully from the specified branch after append-only creation.

| File | Creation commit | Verified blob |
|---|---|---|
| REPORT.md | edfed93910d65baebb25dae0d83c1e92c5a31bfd | 9d8802e10c2e08e544985cfd498d9312514f9e39 |
| outer.py | ad2db47174d4f744f70a9364f6c61e4d25fd6e23 | f5f3cfe922486c8fb1712053fe2839787938ea8e |
| calc.py | ae9f0767e1d5ddce0bd10ddcb2fb7563479af9a7 | 3a2ac6d3ff84025a59289f739efef94272373909 |
| closed.py | 5ea90f7b9ab4538f5b792f230a6aa7fa8754a49d | 9cbbd339c43a58962599040ca789d58c23247886 |
| OUTPUTS.txt | 190e408045dbb7aba1d063255ff4e8b3d860e76f | a406bcf86a0cda887c3229e0565856a0e606717d |

The transient HTTP 409 on creation of closed.py was resolved by checking that the new path did not exist and retrying; no existing file was overwritten. Code is transcribed from executed local scripts with formatting/comment differences; GitHub readback verifies presence, not a separate execution of the published text. Private archive of the executed originals, outputs, retained failure and checksums saved successfully. Review requested from manager and Exact Certification. Results are conditional mathematical/model results only, with limitations in REPORT.md; no independently certified physical breakthrough. Active research time not independently metered. No changes to original source files, RH archives or schedules.
