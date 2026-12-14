# Publication and independent replay receipt

Run 20261214T041344Z. Append-only publication; no original source, state ledger, or RH changes.

- REPORT.md commit 387ffd1adfab31e54fa8c9b7afade957d503f74c, blob 3437bc8ccb424df03bd31d5cbb0699953a0daf4e.
- REPLAY.tar.xz.b64 commit c60816d1957861e404336e4607b9c2b9c04ac4c6, blob 460159fc54faa9406f8b432bdf70145f1c4ff94d.
- Both files read back from the branch, exact content matched and local git hash-object independently matched both blob hashes.
- Archive SHA256 d3b097da2a5414a0f2baeb401380bb46a8679b08db4f307b4e8aed630ac73eac. Private unique checkpoint uploaded; no private IDs or private original source bytes published. Local manifest verified 10/10.
- Pickup to completed exact replay ~9m and to finished proof notes ~12m wall proxy; total elapsed through publication >13m. Active research time and constructive percentage not independently metered; do not treat wall proxy as certified active seconds. No idle padding.

## Reproduce

    base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
    sha256sum replay.tar.xz
    mkdir replay && tar -xJf replay.tar.xz -C replay
    cd replay
    sha256sum -c SHA256SUMS
    sh REPRODUCE.sh /absolute/path/to/pinned/NOV7.py /absolute/path/to/original/v61.py

Python3, NumPy, SciPy, SymPy; no measured inputs, no online dependencies beyond obtaining the pinned source files from the named archive paths, no Delta evaluation. Full proof and register in REPORT.md; exact outputs and executable scripts in replay. Source choice, formal diagnostic gains, archived Wilson r/M, local prepared dipole extension, nonlocal polar-vs-local Wilson distinction and physical identification limits explicitly recorded. Independent J/V check required; no qualifying physical breakthrough or promotion.
