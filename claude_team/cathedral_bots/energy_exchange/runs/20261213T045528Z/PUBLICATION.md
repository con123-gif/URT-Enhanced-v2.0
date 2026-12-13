# Publication and replay verification

- Report commit `2798a62738964464b900a90fa73fcc2ef0b25e15`, blob `8af4908e3e5b3017e4ecf1ad721584d1f316d180`.
- Replay commit `d9a2c6900ec0b83a8bbaca8bbb8ee87b98c90c95`, blob `0a162960e40f317332ee4fa46c3ab872c5183d4c`.
- Both complete file contents fetched back from the branch and compared exactly to submitted text. Replay base64 text SHA256 `9ecb49937a9ea80df4acffc99b2ef969b514e9f3f9698e316c8f38a4ec506f80`, independently recomputed before submission; decoded tar.xz SHA256 `62a92c7540b78f000c0b4b07128a2b275e8c86b9561bc6260a41bdc3cc6debe7`.
- Decode `base64 -d replay.tar.xz.b64 > replay.tar.xz`, verify SHA256, `tar -xJf replay.tar.xz`, `sha256sum -c SHA256SUMS`, then follow REPORT.md reproduction steps. The archive contains only newly authored calculations and outputs, not private source packages. Private backups succeeded.
- All writes are append-only within this run path. No physical gate closure, notification or RH modification. Ten active minutes not independently certified; 551-second pickup-to-last-new-calculation wall proxy, plus substantive derivation/documentation/publication.
