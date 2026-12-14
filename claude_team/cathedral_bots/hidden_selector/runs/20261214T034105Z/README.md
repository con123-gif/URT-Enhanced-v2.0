# Replay and publication receipt
- REPORT.md commit c29e1700daa3d312ba05f4ca54b5c969e0a13ced, verified byte-for-byte, blob 3b79423ed0ec3cd0deaae83bc18291e5a940301c.
- REPLAY.b64.txt commit 33c862e6499ce16495e41d6ba2e610773d43d369, verified byte-for-byte via connector readback; blob 05fa53d2c16c841f4112a0407c7d799e17574039.
- Encoded SHA256 48696e8386f84135b6b75993596d1570365fc77e813ea4e343d09341325f927d, decoded tar.xz SHA256 4f63ce20b231bd1a31390581be62f408da74eb89f558cd200fba754930c7f232. Full proof notes, executable sources, exact stdout and failed attempt in replay. Private backup saved independently. No private original source bytes included.

From this directory:
```sh
base64 -d REPLAY.b64.txt > replay.tar.xz
echo '4f63ce20b231bd1a31390581be62f408da74eb89f558cd200fba754930c7f232  replay.tar.xz' | sha256sum -c -
mkdir replay
tar -xJf replay.tar.xz -C replay
cd replay
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for f in common finite krylov closed response fullbath fock_exact; do python "$f.py"; done
# Obtain NOV7 from source pin independently:
curl -L 'https://raw.githubusercontent.com/con123-gif/URT-Enhanced-v2.0/e24778c6d47ffa1b4eba7e1c884840313324c859/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py' -o nov7.py
echo '5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd  nov7.py' | sha256sum -c -
python dressed.py nov7.py
python pole_residue.py nov7.py
```
Only conditional mathematical results; independent review requested via manager register in REPORT.md. Neither stochastic lift nor common reservoir nor canonical oscillator physical clock has been derived from the unified action. No physical gate promoted. RH untouched.
