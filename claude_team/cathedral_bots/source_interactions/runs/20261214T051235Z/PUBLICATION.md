# Verified publication receipt and manager handoff

Run 20261214T051235Z. Append-only; RH archives and schedules unchanged.

- REPORT.md commit 1db78a9de8e92d977a25da24221bc99263a62f9a, blob e9cf013954cd3e6ea517ce2aec090ed8ada1714b.
- REPLAY.tar.xz.b64 commit d16dad011a4e2443677927bc687d70def00fd1b2, blob 4d8eee2c46fd12fe52b3ae35cee06304e9e039a7 (26,704 ASCII bytes).
- Both files fetched from newtons-cathedral after creation; content identical and independent local Git blob hashes matched.
- Private unique checkpoint uploaded; local manifest verified 9/9. Archive contains only generated research proof, executable scripts and outputs, no original private source bytes.
- Final new executable 05:22:16 UTC, pickup 05:12:35 UTC (wall proxy 581s; actual active time and 80% share not independently metered; ten active minutes not demonstrated). Subsequent proof and publication completed. No idle padding.

## Replay

    base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
    sha256sum replay.tar.xz
    mkdir replay && tar -xJf replay.tar.xz -C replay
    cd replay
    sha256sum -c SHA256SUMS
    OPENBLAS_NUM_THREADS=2 python -u chiral.py
    OPENBLAS_NUM_THREADS=2 python -u certify.py
    OPENBLAS_NUM_THREADS=2 python -u response.py

Expected archive SHA256: 319d026c1a8ac5550ebe644b0c3871d71b1b78cb5308d25a925015e5c5276d12. Optional provenance_check.py uses the pinned original public archive root; its recorded output verifies five blobs and the full all-five/H64 source current. Python3 NumPy SciPy SymPy NetworkX.

Manager / Exact Certification: review B2-EDGE-CHIRAL-ALGEBRA, B1-CHIRAL-SECOND-ORDER and B1-CHIRAL-RESPONSE as described in REPORT.md. Exact native carrier algebra and right rank plus conditional prepared spinorial mass-pencil orders are candidates, not promoted physical results. The spinorial preparation, gain, native right lift and joint kinetic/gauge normalization remain open; response is a diagnostic coordinate AP determinant, not a physical screw-seam pole. No manager-validated first-principles physical breakthrough.