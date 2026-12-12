# Reproduction and receipts
Public report commit b1eeca31293080f6f3d997d94e3b603f6294f0b9, report blob 740c88ddcd8d45ac41d3e66bd29100ab06f5989d. Executed code commit a0294afba704260a95fd3a5b843a180b177168dc, archive-text blob 025a40d6c1b008d4d505e7535ca78e867eec6f48. Raw stdout commit eb60fc85c1ebbb8b57759c8fb1684fd26df4e313, archive-text blob 67739735d63a6350a968755a6084ce6b306075f1. Both base64 texts read back exactly as transmitted; decoded hashes below are from local original tarballs (verify before execution).

```sh
base64 -d CODE.tar.xz.b64 > code.tar.xz
base64 -d OUTPUT.tar.xz.b64 > output.tar.xz
sha256sum code.tar.xz output.tar.xz
# 5ce46fc05a2dc3402ca84a7e34b839db11837b7af44cf243ceca5a358c8d9d1a code.tar.xz
# 7b4ab7c6bb4ab6ff44510902b5293f8b204043fa9ae09d2923c5ee77b12f2b22 output.tar.xz
tar xJf code.tar.xz
tar xJf output.tar.xz
# Obtain pinned public NOV7 file at repository path in REPORT.md as nov7.py.
sha256sum nov7.py
# 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u strain.py nov7.py
python -u ensemble.py nov7.py 12 1212 650 .025 20
python -u ensemble.py nov7.py 24 1412 500 .022 18
```

Dependencies Python, NumPy, SciPy, SymPy. Original failed cold chain used N12 seed1212 1000 .065 12 (0 accepted); partial timed out runs N12 seed1212 1200 .02 40 and N24 seed1412 1000 .017 50. HMC output is stochastic with deterministic seed in the stated implementation, but minor numerical differences across libraries possible. Full private checkpoint including exact original code, raw outputs and retained numerical chain arrays saved successfully; no private identifiers or data published. The conditional history elimination normalization has shape-independent factors omitted. The fixed-phase derivatives and HMC are not the original full entropy-feedback action, and the angular coordinate deformation is not a derived metric dynamics. No independent physical gate closure.
