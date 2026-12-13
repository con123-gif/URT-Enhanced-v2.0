# Verified publication and reproduction receipt

Append-only report commit 0259f83e5d0a4d7f6c4ef439c5f3e84f71676166, blob febf0e4e376068f181409182df258c15fcd191e6. Report exact text readback verified.

Full executable archive, exact stdout, failure logs and reproduction instructions:
- REPLAY.part01.b64: commit 0d80eca8e62ac5c30200b0939ec8d95ad7873ac1, blob d697be1f77583101321cfa9cffeaec5380b4ad49, 11200 chars.
- REPLAY.part02.b64: commit 6923159fc484f411be91e62cf2ce2bb2c7dfcc04, blob fb7f5e2ddef53638ebe9e692d65e9055979b2ffc, 10908 chars.
Both connector readbacks equal submitted bytes; both blob hashes independently match git hash-object of the local original chunks. Reconstruction:
```sh
cat REPLAY.part01.b64 REPLAY.part02.b64 | base64 -d > replay.tar.xz
echo 'ee4d1e1bee3269b6208b83ca244b35fca9e141da4452589af2d9d75cd12b9aa9  replay.tar.xz' | sha256sum -c -
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
```
Local checksum verification passed all 14 members. Private checkpoint uploaded successfully. Scope and manager register in REPORT.md. No independent manager validation or physical breakthrough; no promotion, no target fit, no change to schedules or RH. Last substantive executable test 10:59:47 UTC (897 s elapsed from pickup, includes retrieval and coding; independently metered active time and constructive percentage unavailable). Publication and verification took additional time. No idle padding.
