# Publication and replay receipt — 20261214T032011Z

All six append-only files were written through the GitHub connector and individually fetched from the branch, with exact text readback equality. Commit evidence:

- replay.part00.b64: cf108f22668bc0445eb8b3cb437ae5796c38c484
- replay.part01.b64: ff552ba6adf283221ffca87474f5cbfefdd80242
- replay.part02.b64: 924435b545ee62dcf31cd2fecc46c24433367c41
- replay.part03.b64: b1387d6635f6822bc33555129b513035eda0993b
- replay.part04.b64: 705c85489dc857e990c546d8c56376bd2053edb4
- REPORT.md: 5037242beeeac9165e7772220126b822a68081ea

The exact archived report, code, raw stdout, initial failed calculation and manifest are inside the archive. Reconstruct:

```sh
cat replay.part*.b64 > replay.b64.txt
echo 'f0ed928d3a03cea973e3ebca0be106be86cf2bd4f9a36d2980bfa00c3c7f2dfb  replay.b64.txt' | sha256sum -c
base64 -d replay.b64.txt > replay.tar.xz
echo '4a04e775f1b69b03f40f4c6bef1302de8c3a788a381542880821cbc4360fc078  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
sh REPRODUCE.sh /path/to/nov7.py
```

NOV7 source: commit e24778c6d47ffa1b4eba7e1c884840313324c859, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py; SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Scripts exclude historical rail assignments. No private source bytes or identifiers published.

Five executed calculations, 13-file local manifest verified. Pickup 03:20:11Z, last new executed script 03:29:18Z (547 seconds wall proxy), report completed 03:31:35Z (684 seconds elapsed); publication additional. Active constructive minutes not separately instrumented; do not certify ten active minutes. No waiting or padding. First character calculation failed owing to float coercion, corrected and rerun. No empirical claim, physical gate promotion, independent manager validation, RH work or schedule alteration.

Manager/V: prioritize independent replay of J1-UNREGULATED-HS with two distinct temporal Haar integrations and the chord bound; B1-LOCAL-WEIGHT, B1-POLARIZED-PAIR and B2-COLOR-FIBER remain assigned and conditional. See report for precise hypotheses, test results and closure criteria.
