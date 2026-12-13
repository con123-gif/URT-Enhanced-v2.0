# Publication receipt — V1 20261213T221259Z

Append-only report commit f494dd315b338326a3063d65c92259137aee9174, report blob e6842b9627a453ee280eeec25870ba93b94be0a6, readback verified. Replay commit 7f78abafb57211efb97c5593d7077b1941124c16, blob 4c0a48aa40c86359a49cd906152dcb7adca412a1, base64 readback matched all 20528 non-whitespace characters.

Decode: base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
Expected SHA256: 1017ea5b2ca8c0518114fead7e23656c963e3ac7374c1745654953746b2750cc
tar -xJf replay.tar.xz; sha256sum -c SHA256SUMS

Run commands in REPORT.md; archive contains full standalone scripts, successful and cutoff logs, proof and provenance. Private unique checkpoint archive and report/replay text backed up. No private source bytes or identifiers published. No physical gate promoted; manager review required. No schedules or RH archives changed.
