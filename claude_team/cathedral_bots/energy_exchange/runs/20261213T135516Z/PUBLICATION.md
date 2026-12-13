# Verified append-only publication receipt

Both public files read back byte-identically to local Git blob hashes on newtons-cathedral:
- replay.b64.txt: commit 43ed42b7d92d9ab30888918573674048aeea2ee4, blob 44f9fd5705a34af7af106eac7e92cb0fbdcad097.
- REPORT.md: commit 2dea938d059643b347e12027661bc011dfe47185, blob ff2a58839d1bafded5faa85a1e56c9ba03ce3ca7.

Decode with `base64 -d replay.b64.txt > replay.tar.xz`. SHA256 of decoded archive: a8ca0e6ee24fc5db44c2dd42eef9b7b1b75d80c6bdb24de4177cf84faa32b064. `tar -xJf replay.tar.xz; sha256sum -c SHA256SUMS`: all 16 entries checked locally. Full report, six executable scripts, actual outputs and failed-attempt logs included. No original private-source bytes or private identifiers published. Private checkpoint independently saved. Further replay of recoil.py prefix at 14:07:58 confirmed W²+15Ph numerical residual 3.77e-15, zero odd entries in the tensor product of commutators (integer division exact), trace X4=0.

Pickup 13:55:16, substantive calculation and proof through 14:06:24 and additional check 14:07:58 UTC; active work fraction and duration not independently instrumented, so no claim of certified ten active minutes. No deliberate waiting. No physical gate promotion, no RH or schedule changes. Manager and independent audit review requested via REPORT.md.
