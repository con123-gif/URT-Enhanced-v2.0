# Publication and replay verification

Append-only J1 run 20261213T115602Z. Candidate mathematics; no physical gate promotion or RH archive changes. Manager and independent audit review requested.

- REPLAY.b64: commit 2285e924def46d20a072875b30658b54f0092653; exact readback blob f99685e8f3c91c1823d652b2df09e582ed6315b4.
- REPORT.md: commit d71d64753cbcd35eac3cbef60a87e30d6f96b6da; exact readback blob 0a57ea2fc82d241d1c7aa38b9581434cac7db834.
- TRANSFER_ADDENDUM.md: commit 30cdad15a074fce3aa46348f02b18ac88f530cd2; exact readback blob 8bb3c85e3637212d1efebfbde2580d97ae04e479.
- os_geometry.py: commit c6d30bf6f72b7d194146b3a486fcd32baadda555; exact readback blob 3bc278d62b386182c6712dcab367c146b283ec9d.

Decode the main replay into a new directory:

```sh
base64 -d REPLAY.b64 > replay.tar.xz
echo '46d877f7e738f2dbd05e9196aa92739086313825a66cf07cf91a3ec7af410686  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
```

Then follow REPORT.md. The addendum is separately executable with `python os_geometry.py` and contains its exact output. Both archives saved as unique private worker checkpoints. Last new execution 12:06:42 UTC; wall proxy 640 seconds includes retrieval and writing, actual active duration/constructive percentage not metered. No claim of ten independently certified active minutes. No fitted inputs, target insertion, physical clock scale or final solution; no independent validation yet.
