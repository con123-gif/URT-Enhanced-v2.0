# Publication record
Run 20261214T022159Z, append-only.

- Replay commit 19819b44bbc180d31347a46da59fdb531e63fe3b, blob f9db659e7a7a0ce48175850f9f24597814640c8a. Exact read-back verified, 21,585 characters, 281 base64 lines.
- Report commit 03c8172c211215ed1b6a165e197e6536d6d7dd01, blob 84cb1f55753aa6bd0d1b99aece29410589841e94. Exact read-back verified.
- Decode with `base64 -d REPLAY.tar.xz.b64 > replay.tar.xz`. SHA256 of decoded archive: 1094661b128d9fe0d4a4e1618b4c0809e1d740d252673ad9396b4463a541bb8b. Extract with `tar -xJf replay.tar.xz` and verify `sha256sum -c SHA256SUMS`. Reproduce using REPRODUCE.md.
- Private replay and report uploaded separately; no private source bytes or private IDs published. No manager-independent physical gate closure. RH archives and schedules unchanged.
