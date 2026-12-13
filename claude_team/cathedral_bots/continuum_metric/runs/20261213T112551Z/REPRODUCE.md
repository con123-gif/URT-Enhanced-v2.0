# Replay and publication verification

Read REPORT.md first. Decode the **wrapped** base64 file and verify the archive:

```sh
base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
echo '36f072ab534167b099852937bd3deb7bbbf3048eebd570a4f19ba414548372dd  replay.tar.xz' | sha256sum -c -
mkdir replay
tar -xJf replay.tar.xz -C replay
cd replay
sha256sum -c PUBLIC_SHA256SUMS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python extract_masses.py PATH_TO_ORIGINAL_Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py
python gap.py
python coframe.py
python transfer.py
python scalar.py
python tracecheck.py
python poles_initial.py
python odd.py
python even.py
python directions.py
```

Q161 source is at research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py, with its original relative imports present in a checkout. Source SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366. No original source files, private input bytes, or private identifiers embedded in the replay; masses.npz is regenerated from the public source prefix. Python NumPy SciPy SymPy required. Longer continuation and odd scripts can exceed a single execution call; the logs record the completed results and partial attempts. The initial all-component symmetric routing is a retained failure; the corrected analytic continuation uses symmetric temporal routing only. Results are conditional and not independently validated physical breakthroughs.

Verified append-only publication:
- REPORT.md commit 2979444ee1ace41135cf56cf05f797e89cc4bf73, blob ac133b450c27e43df9645810eed30213a7f1b32e.
- REPLAY.tar.xz.b64 commit 0f7f1254e0cac44acdc011e724f8be12a5ce4821, blob dfa3a151f5fb71dfb8d13054a0a0615cfe447379.
- Both content readbacks exactly equal the local source strings, both blob SHAs match local git hash-object. Decoded archive 23016 bytes, SHA256 above. No original files or RH archives touched.
