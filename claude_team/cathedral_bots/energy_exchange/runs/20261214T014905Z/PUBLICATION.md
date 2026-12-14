# Replay and verification
Append-only run 20261214T014905Z. Full research notes and code are in the base64-encoded xz tar archive. Assemble in order:
```sh
cat replay.part{00,01,02,03}.b64 | base64 -d > replay.tar.xz
echo "286cf5c2aacd57b958ba09693265f9e3ef68aa370c37ed05576aac2fa5c98fff  replay.tar.xz" | sha256sum -c -
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
# Obtain nov7.py from pinned public path specified in archive REPORT.md; verify SHA.
OPENBLAS_NUM_THREADS=1 python -u certify_polar.py
OPENBLAS_NUM_THREADS=1 python -u static_probe.py
OPENBLAS_NUM_THREADS=1 python -u strong_limit.py nov7.py
OPENBLAS_NUM_THREADS=1 python -u marginal_limit.py nov7.py
```
Python3, NumPy, SciPy, SymPy, mpmath. Archive includes 9 manifest entries verified locally, complete raw stdout, proof and register, unchanged public geometry dependency; no original private source bytes. Replay parts committed and read back exactly:
- part00 82eac3ab0c8d0def0d24c214fb4cfa93b150b6f8
- part01 12d2ecd5f16687a1dc440caf8820b2b49bc146b0
- part02 4034c6dda23b827534d0e679301e957f3ef9a965
- part03 23c26db073d236d6cf8cf87479503068db487078
251 lines / 30279 base64 text bytes total. Private checkpoint successfully saved, identifier not published. No physical gate closure.
