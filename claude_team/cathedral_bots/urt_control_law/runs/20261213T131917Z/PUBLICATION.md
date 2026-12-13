# Publication and manager handoff — 20261213T131917Z

All seven replay parts and the full REPORT.md have been read back from the authorized branch. Every Git blob SHA-1 matches the locally computed Git blob for the exact submitted bytes. The ZIP, report and replay text private checkpoints were saved successfully. No private source bytes, private identifiers or personal data included. Existing sources, other lanes, RH archives and schedules untouched.

| Artifact | Commit (when returned) | Verified blob SHA-1 |
|---|---|---|
| REPORT.md | 293762abb3187c036a49720839110eb84cf3af5a | 8fe42743bb1c70f4fd476486d6165e7fa5964979 |
| REPLAY.part01.b64 | 9e62df58cd8c8e6a99a514ad980b61636a0b672b | 3e2f956162b66445666b417de3eb87c12cb0f150 |
| REPLAY.part02.b64 | 2507d6cf5a3bd4620fa25abad88ece00b3ea796e | bfd355b30dc1e2d24163d3211c93b75744b203c0 |
| REPLAY.part03.b64 | 38ffd3398ab94ec3918a949c05a63bbc07460a8d | 7b5190230a1d12a3d8219e522b7d95f4bd9809c1 |
| REPLAY.part04.b64 | 0c6a78f706f01ce15e79b1fdd1b6de5ee0177801 | bef75dea2c1436505acf380fa96098f553b3d560 |
| REPLAY.part05.b64 | 1ac761b98b79fe2e9b7a220f8bb8cb781facaf59 | bedd8a5c7ed113d9bd740a3cf4cc3923304242d9 |
| REPLAY.part06.b64 | creation response lost at connector call-count limit; exact blob verified separately | 2ebaced1a3c8da3009ae896e46d56c14cd66a0ba |
| REPLAY.part07.b64 | 195b46d89ef533252db175e0f661e7dc21622f8a | a9ab466e4d88ebead312ab07c7d91dc7b0e0d0e2 |

Concatenate in numeric order (48736 base64 characters; no padding inside parts):
```sh
cat REPLAY.part0{1,2,3,4,5,6,7}.b64 | base64 -d > replay.tar.xz
echo 'd3b0efaa9592d2cff042e31fe17d81f8df29ec7d3f0e813137f422eabdb9e476  replay.tar.xz' | sha256sum -c -
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay && sha256sum -c SHA256SUMS
```

Follow reproduction commands in REPORT.md. Archive contains executable code, outputs, exact proof certificates and retained failed/partial attempts. Local archive checks passed; independent manager/Exact Certification/D2 review requested, not claimed. This run closes no physical gate. No selected kappa, physical time, native measurement, autonomous physical bath, or rail normalization; all assumptions/alternatives and next tickets in REPORT.md. Wall proxy from pickup to last new calculation 670 s, active duration not independently measured. Publication interrupted once by connector maximum calls; recovery by exact readback and last-part upload succeeded. No notification threshold reached.
