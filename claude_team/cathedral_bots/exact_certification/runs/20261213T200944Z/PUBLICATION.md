# Publication and replay receipt

Run 20261213T200944Z, V1 exact certification. Conditional finite-volume results, not a physical gate promotion. Manager independent review pending.

All four code archive parts were read back and their Git blob hashes matched independently computed local blob hashes. The report was read back verbatim.

| File | Append-only commit | Verified blob SHA1 |
|---|---|---|
| REPORT.md | bd01d3b02af1ab6fb5035c5948f4a2e76f69eb58 | 013b177aaa89505784cb3b7b2924e3531b1c0bc0 |
| replay.part01.b64 | d1cae373e82c83910ffdbb6ed113727803644a1d | 09a191382c9e8c1f1f16d73ea2b35e1139151173 |
| replay.part02.b64 | 0fc8a38186f16923eebaf5359375121d8aeb8a48 | 0d2ac810269c2a13dcac3808835580d6b1f20d2a |
| replay.part03.b64 | 73727513e43479dc11901ab12142c8f42fcc9a4d | 0df0bfa940d5305f52960a8b520b5757d0b3d94a |
| replay.part04.b64 | 82785874f462331d9d8af16e3004f286c98ad583 | 817d1e762e3e7b2c52d9c7211c9911bf38d8265b |

Replay in a fresh scratch directory with Python3, SymPy, NumPy, SciPy:
```sh
cat replay.part01.b64 replay.part02.b64 replay.part03.b64 replay.part04.b64 | base64 -d > replay.tar.xz
echo '91807a31f2084db25add7f2b9617c90f22d1a95d2ec144973051b56d969ab2fd  replay.tar.xz' | sha256sum -c -
tar -xJf replay.tar.xz
sh replay.sh
```
Archive size 13524 bytes. Includes nine executed scripts and their exact captured stdout, including failed alternative Hellinger PSD test. IEEE interval verification assumes correctly rounded binary64 arithmetic, no fast-math. No private source bytes included. Private full checkpoint with proof and manifest saved successfully, SHA256 56eec6901713240b5cc8dd5502e56be7147a37f7754a03e98b13362511edda33.

Time proxy: substantive tests from 20:09:44 to approximately 20:18:55 UTC (551 seconds wall, including source retrieval; active time not independently metered); derivation notes and publication afterwards. Flag sub-600-second measured proxy, no idle padding. No physical theory closure; no changes to schedules or RH archives. Next tests and owners in REPORT.md.
