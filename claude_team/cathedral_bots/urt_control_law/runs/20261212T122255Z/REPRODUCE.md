# Reproduction receipt / manager pickup
Main report commit f3b10e7e5f991fad656757c845a7587cff781b77 (blob 22f89eecddb3df167d262ebd4c041a37c3046416), exact text readback verified.
All four replay chunks created on newtons-cathedral, each fetched back byte-identical to submitted text, Git blob hashes match independently computed local git hash-object:
|part|commit|blob|
|---|---|---|
|00|d2e65c9112838aa484c9d6303c8571087f2cf11f|274197502ac917dabdb8daaa7c4a9e5a8034e39b|
|01|067dbf18bf6e0b4eefaa74ff5d31c70a52f2a03e|59d4feb7c1b14d9a0503cf10ca834c94e5057261|
|02|922df64a84992b7ed6d3dc88b96401a75b491719|2f0daa812c62cf23903b806c66219fb4182af2da|
|03|6fbe08e83cb3e2dd5d8ced668068adb32239a72e|67eb0a6fc78f11fc3ccc2aa67494279958632963|

Concatenate without separators:
```sh
cat replay.part00 replay.part01 replay.part02 replay.part03 | base64 -d > main_replay.tar.xz
sha256sum main_replay.tar.xz
# e3509b0b49af282dc90e3bcf642ddb14b68982f6c325f5cf61b15a72a70c0336
tar xJf main_replay.tar.xz
# Obtain public NOV7 source at the path and pinned hash in REPORT.md as nov7.py
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u a1.py nov7.py
python -u a2_spectral.py nov7.py
python memory.py
```
Contains exact executed primary code and stdout. Full private checkpoint successfully saved, including failed direct integrator and partial log. Neither archive contains credentials or unrelated private material. No physical identification, no independently validated breakthrough, no notification candidate. R1/V1 please pick up A1-RECORD-UST and A2-PORTAL-MEMORY as specified in REPORT.md. The public report is a condensed transcription; private report retains additional detail. Last calculation 12:34:23 UTC; actual active duration not independently metered. All new paths append-only. No RH or schedule changes.
