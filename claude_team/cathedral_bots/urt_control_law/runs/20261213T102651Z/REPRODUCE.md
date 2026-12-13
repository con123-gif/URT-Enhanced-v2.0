# Replay instructions

From this directory on branch newtons-cathedral, concatenate both parts in order:

```sh
cat replay.b64.part00 replay.b64.part01 | base64 -d > replay.tar.xz
printf '%s  %s\n' 'a7266445ea6029eb62e613e7962a3a25a5c0987f9e1e3190602a2cb6bb602b1b' replay.tar.xz | sha256sum -c -
mkdir -p replay && tar -xJf replay.tar.xz -C replay
cd replay
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1
python -u replay.py
python -u spatial_recap.py
python -u ct_clock.py
python -u resonance.py
python -u detector.py
```

Python 3 with numpy, scipy, sympy, mpmath. Exact integer/rational and directed interval checks are distinguished from numerical diagnostics in REPORT.md. Each script passed locally. No private input source bytes included, no target or rail inserted. The public REPORT.md also appears inside the archive. Scope and alternative models are explicit; independent manager validation and physical clock/energy normalization remain open. The archive is 24,024 bytes. Do not infer a physical theory or a measurement from the successful simulations.
