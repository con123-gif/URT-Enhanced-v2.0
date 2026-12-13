# Replay and verification

Both files were read back byte-for-byte after append-only publication. Report commit `edd82a084bbd6d0c68c18155babaf28230783af1`; replay commit `e14782459d9f3486356b835035ef21e717d6a7f7`. Archive SHA256 `deac48d3231e00b1b2f9d38240bf73f15092ada16a13536ff2ff0b5878e82f8a`.

```sh
base64 -d replay.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python -u dark_locus.py
OPENBLAS_NUM_THREADS=1 python -u large_charge.py
OPENBLAS_NUM_THREADS=1 python -u phase_cycle.py
```

Private checkpoint was saved; no private inputs were included in the public archive. Mathematical candidate only, pending independent audit and manager verification. No physical gate closed, no notification warranted. Wall proxy to last calculation about 507 s, active duration not independently metered; publication complete approximately 22:08 UTC. No idle padding or schedule/RH change.
