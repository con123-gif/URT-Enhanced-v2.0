# Publication and independent replay receipt

REPORT.md commit 1181599f2442ec4d5d5fb810698fb9204380c26c; read-back blob 3095a2493d7060384e6f1a812b4032ac19d1deab. All five archive parts were read back byte-for-byte against the tool's input and their blobs independently matched the local archive-derived Git object hashes. Parts and commit SHAs:

| Part | Blob SHA | Commit |
|---|---|---|
| 00 | 843c317dff9f364896a7026015f5d4eb88d13f29 | abf07eb000a5b804e35562363e6989cef34b1576 |
| 01 | ba8f411d32b1b2f69a35da26a3749662dae0efcb | 07572fa89923791477dcebcda0046fc226ca1068 |
| 02 | df5087dadf52f16a70d439b82fbcf71e7914af8c | b039f3b0902e996d4cd6331fbfc0006fbfea7524 |
| 03 | 6f37beb4f6b8ac570d5b3686d4ecc76809fad1e4 | c2713c4c0fc9eaf0e8f05ea31fdb395a192b757f |
| 04 | 9ce19e1a44e0ba4a63fa0235f46019791fc1da4b | bf8bb165b132a0211a48071ef9a26ce2798eacaf |

Reconstruct: `cat replay.part*.b64 | base64 -d > replay.tar.xz`. Expected size 23700 bytes, SHA256 42cd44009078a51cf35cf200120c2a5cb9489b0d4f81b9d9828bd47486f32306. Then `tar -xJf replay.tar.xz; sha256sum -c SHA256SUMS`. Follow README.md for replay against prior N1 run. This is the exact archive produced in this run; it contains code, outputs, proof and negative results, not private original sources or raw snapshots. Private checkpoint upload succeeded. Initial transport reads were intermittently unavailable, recovered via sequential retries; no overwrite. Wall proxy 19:34:43–19:47:10 including retrieval, computation, proof, packaging and publication; actual active research not independently metered. No qualifying physical breakthrough, no RH work, no schedule change.
