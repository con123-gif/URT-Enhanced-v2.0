# C1 publication verification — 20261213T171858Z

All eight research artifacts were added append-only to the requested branch and independently read back. The seven-part replay transport was verified against the original container output (50950 ASCII bytes, FNV-1a c467b0b1); each part had already been compared exactly to the Library transport. Decoded archive SHA256: 9fcd92b06c3127ec78c9dd0f72476e66d46334e2c6bfe94f19d70ce49f652b60. Local archive is 37688 bytes. Private checkpoint upload succeeded. Initial publishing batch reached connector call-count limit after part 05; remaining parts were published and verified in a second batch. No outstanding publication failure.

| File | Commit | Readback blob |
|---|---|---|
| REPORT.md | ab9a4fcd4c77b45c5cab9d975c43a31668d6af80 | febd9362964389433833d088979af06b4e474ef1 |
| replay.part01.b64 | 27798796c85696e6d9e7427dfb4143f921434501 | 00fba93685502df8edc6dde9bd811163b773ed6a |
| replay.part02.b64 | e8a8744c4ee085ef7c928b29661929a1e39f53ac | f1ec9b8932c8b4f564f73ab5ccf9a3d7b38a6aff |
| replay.part03.b64 | 076be2ed858876dd7f3e8043ee496580e322d3d5 | d134edce6b30d21997da671339c5e0812f29835d |
| replay.part04.b64 | 80f2219295d7d1b6668a2ebb9f8e59bf5ed25f0e | 11bd916992ef5799f4fed76833742511a2eb6657 |
| replay.part05.b64 | bea0ed2bef50b949973767eef28480f0a6d7ee5d | 3194808468b432c9a9a30945e8b840d22f6d5027 |
| replay.part06.b64 | cfd55428251ca4e556eb0011d93c55a6e1bc98e2 | d8ed3257b2c0247eb3a52fb57ec504e516761e03 |
| replay.part07.b64 | 01bd8f2608d3efc8b116c3a40117ea4956c76cd6 | 164fef5650a46ae495fec1e5e10014d1695dd13b |

Research scope remains conditional; no independent physical gate closure. Last substantive test 17:29:47 UTC, elapsed wall proxy 649 seconds; actual active minutes and constructive percentage not independently metered. No schedules, RH archives, prior workers' files, or original sources changed. Manager/Exact Certification should use the three tickets in REPORT.md. Notification gate remains closed.
