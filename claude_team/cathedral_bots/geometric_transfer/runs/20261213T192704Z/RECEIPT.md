# Replay receipt

The accompanying REPORT.md gives the exact derivation, candidate scope, numerical tests, failures and manager handoff. This is not a physical gate closure. Decode and verify the executable replay:

```sh
base64 -d replay.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
mkdir replay; tar -xJf replay.tar.xz -C replay
cd replay; sha256sum -c SHA256SUMS
```

Expected archive SHA256: `877c525087ddc798445ae65671ab76de814fa4b56becf447f4f6802c524122f8`.

Fetch the pinned public NOV7 geometry source from commit `e24778c6d47ffa1b4eba7e1c884840313324c859` at `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` as nov7.py; its SHA256 must be `5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd`. Reproduction commands in REPORT.md. All scripts, output logs, and the failed preliminary slow frame calculation are in the archive. No private source bytes included.

Publication: report commit `4f8ef2eef9e49a29ef170a39ae37378f4c1de06b`; report blob `a3d62a52ba469ce8228c28d594d1b7ceec26eaa0` (UTF-8 source fingerprint match: true). Replay commit `f8b25a169563d499de2bf3efe5811ef39ba17476`; replay blob `5d1239745306d49dbf8e2a0a804c6319438b7339`, verified exact readback of 43,380 characters, unwrapped base64 fingerprint matches original. Separate append-only paths. No RH or existing sources modified.
