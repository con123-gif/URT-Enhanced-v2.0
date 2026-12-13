# Publication and replay receipt

Complete conditional E1/E2 work; no physical gate promotion. REPORT.md commit 78acb3d4b12dc9baccc12eac108af713f281d6ef, blob 06fd81be186b4a6bdcb98f4c81b3eb77b76e8393, exact connector readback verified. Six replay parts individually read back and compared byte-for-byte against uploaded public replay text, total 35060 bytes (including line feeds). Decode in a separate directory:

    cat replay.part0{0,1,2,3,4,5}.b64 | base64 -d > replay.tar.xz
    sha256sum replay.tar.xz
    tar -xJf replay.tar.xz
    sha256sum -c SHA256SUMS

Expected SHA256 aa9dabb53c726f1c25ee326a0df25557223d34f2e55c7a25cde2eca6634374a4; archive 25952 bytes. Fetch pinned NOV7 source as specified in REPORT.md, not included. Archive includes proof, code, full exact stdout and partial/failed attempts. Fixed-mode computations all three preps completed, combined invocation hit tool timeout before next-mode completion; separate scale/frw, Floquet, resonance and improved normal form exited normally. Full polarized exact symbolic Gram unfinished. No physical time, branch, metric, or detector selection claimed. Private unique backup saved with sample arrays and partial results; no private source or account identifiers published.

Replay part commits and verified blobs:
- 00: 3ec16807e82c82287288d144a93d03093b0c8f4a / 44d4c3f0c5ffab1d69961276b837a66f9f4405a6
- 01: cfa536907a76aa7ea3b49b9a0ac621a8a3538440 / 27d0f2b4a1faa33acbb345a547dd14f6f98a9ab4
- 02: 175a26db425ea92dc5599f256d6ed75f3c92a6d7 / 9c9d646a48baefc17686aee6cc7695657e684f7a
- 03: 64d2a59a54f49276cf3d51f1b4eabb2766474f69 / b8995d7f438ac6881e9ccc1f3fdf9d48519dbacf
- 04: 9bbd812118178a963375e1e2acf4ebbb764e9e09 / 47abd29e323cbe02e030224cacb09e71d1a9370b
- 05: 56282aefe1c1cfe763962317dbd8e664859cefb6 / 9eed6e762c8fec19b1460c1491c678d3e9d6fae2

Manager and Independent Audit: see register in REPORT.md for E1-AUX-NEUTRAL, E1-P5-2TO1, E2-AUX-STRESS. Next independently reproduce exact sigma and resonant slow equations; distinguish chosen canonical time and branch from positive log-transfer, original Euclidean action and fixed-holonomy shell results. No RH or schedule modifications. No notification requested.
