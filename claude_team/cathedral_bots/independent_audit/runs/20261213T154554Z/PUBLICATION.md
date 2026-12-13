# Publication receipt and replay integrity
Report commit 111bde4ddda83b1be0213b17ed47776c68104860; replay commit ea1ec505a31d4bd13ce684315c287b3aee945fff. Both files read back exactly through GitHub connector. Report blob 58f629815736caf9c17df9d079906dbd200f152b; replay blob a6a1fa001c8bb75781c92570bb4ce63e88ce3133. Private checkpoint ZIP saved separately. No other paths edited.

Decode: base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
Archive SHA256: 908a8f6809d35b1ddb6c50f155a1252351ac6d9855c00cbb15b41d037e61547a
Extract: tar -xJf replay.tar.xz
The internal manifest includes the hash of the fuller private report, not included in this public replay archive; verify the four replay files with grep -v '  REPORT.md$' SHA256SUMS | sha256sum -c - . The public report is an independently authored condensed version, not that private file.
Reproduction: OPENBLAS_NUM_THREADS=1 python replay.py; python exact.py

Start 15:45:54 UTC, local checksum/replay verification 15:55:59 UTC, wall interval 605s. Active research included source inspection, exact algebra, independent numerical implementation, tested alternative portals, all-winding summation, underflow repair and proof of neutral cross Gram. Actual active seconds and research fraction not instrumented; wall interval is only an upper bound, not a certified ten active minutes. No deliberate waiting. No empirical data obtained, no physical gate promotion, no changes to schedule or RH. Manager independent validation required.