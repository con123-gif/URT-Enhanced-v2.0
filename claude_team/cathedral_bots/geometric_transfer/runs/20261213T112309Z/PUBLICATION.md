# Publication and replay receipt

All five artifacts were appended to the specified branch and read back byte-for-byte as submitted through the GitHub connector. Private checkpoint ZIP, replay text and report saved successfully in Library. Local SHA256SUMS verified all fourteen entries. Archive SHA256: dd5401d91ca8ff84707a2045a94b6d603f10dfcd19bb49c55543f84bc07d4247. Base64 data length: 24156 characters excluding whitespace. Reassemble and verify:

```sh
cat REPLAY.part0{1,2,3,4}.b64 | base64 -d > replay.tar.xz
echo 'dd5401d91ca8ff84707a2045a94b6d603f10dfcd19bb49c55543f84bc07d4247  replay.tar.xz' | sha256sum -c -
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay && sha256sum -c SHA256SUMS
for f in star overlap cosets instrument closure dynamics; do OPENBLAS_NUM_THREADS=1 python -u "$f.py"; done
```

| File | Commit | Verified blob |
|---|---|---|
| REPORT.md | f2133022e8e58bc9324dd125100010f2c5c16c8b | a6de478b669cec6c150c67dc218718998258db19 |
| REPLAY.part01.b64 | f1d1b4820d0b262588ad765fc3fd74856939e182 | e06746345edef3d7d84d55280bd04f03bdf6f172 |
| REPLAY.part02.b64 | 3c24bea8dd3b959136ec60ed859bd0cb3749bd20 | cf120d55c61adbd2cf2945e879457dbaccdb4735 |
| REPLAY.part03.b64 | dfbadabaf4bc4bc2341a56332e2fd6f1cb3f85dd | 5656f27b2102451fa1a1df9f90222494d97041c0 |
| REPLAY.part04.b64 | e723f5504d101ed1ba52954e483de5e9b493e72c | 220f427223bb481a6debc6f1e459b153ebf0ade5 |

Manager register items and checker assignments are in REPORT section 4. Scope: candidate local Hodge bridge and constructed CP instrument, not full-action physical identification; E5/E6 both retained. No independent manager validation of a physical breakthrough, no gate promotion. Wall interval to final new execution approximately 620s; no separate active metering. Initial rational rank attempt was stopped, corrected modular replay completed; private backup succeeded. No RH changes or schedule changes.
