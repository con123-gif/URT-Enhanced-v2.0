# Publication and reproduction receipt

REPORT.md commit 5585bd7b0b680db3d2d00b267905caa76a778213, blob b9759f624c6e7e3bbe59dc23295bbeed9622dc9d. REPLAY.tar.xz.b64 commit 13cd47bfaf100c492b88590ec97ee92f346758da, blob 4d900cd3ded168d578609d615d40e64c33b0e2f5. Replay was read back and compared byte-for-byte as UTF-8 text. The archive SHA256 before encoding is aaf19f07788b87d38a4426a944ba131813a4e3f28a5fe967ae76e46a13421abd. No original private source, credentials or private file identifiers are included.

```sh
base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
tar xJf replay.tar.xz
export OPENBLAS_NUM_THREADS=1
python four_glue.py
python quaternion_glue.py
python path_chirality.py
python frame_return.py
python return_spectrum.py
# Fetch the public original source at the pinned NOV7 path as native.py.
# Verify SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
python native_bridge.py native.py
```

Python 3, numpy, scipy, sympy, mpmath. Executed stdout in the six corresponding .out files. Exact integer identities/rational recurrences are distinguished from numerical spectral diagonalization. First-run assertion logs retained (unsimplified SymPy matrix equality and variable shadowing, subsequently corrected). Constructive elapsed proxy 518 seconds before publication, active time unmetered; ten-minute target not met by constructive proxy. Full mathematical candidate only; no physical breakthrough validated by manager or independent auditor. G1 and G2 remain open; RH untouched.
