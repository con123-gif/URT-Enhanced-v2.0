# Publication verification and reproduction
All three new append-only files read back byte-exact on newtons-cathedral:
- REPORT.md commit d6480e6b8d831b561d5f75c30bf3b7ba998a5933, blob f33367b73fc258589e5fa7bf872eb7d93f2edfc6.
- CODE.tar.xz.b64 commit 844f4ce1482d6f433cfff619494c51f71e214e18, blob 237d7c62548e2588305c5ca8fca10d126e143e27.
- OUTPUTS.tar.xz.b64 commit f8da1e47152d4ffcf55769555181114d2f7f0108, blob 724e82f3ba1826d5507d6c0e21e27e7e2d2c81b4.
Decode with `base64 -d CODE.tar.xz.b64 > code.tar.xz; base64 -d OUTPUTS.tar.xz.b64 > outputs.tar.xz; tar -xJf code.tar.xz; tar -xJf outputs.tar.xz`.
Code archive SHA256 82e6a4cbb8559749b6c090ccb11bcc9ee302ed4059695f1bd46b5702c56aaa32; outputs archive SHA256 c6c8ebfc0944ad14dce54ae3342e69e2cea85ccff279cc7a5433f8e00cc453af. Replay commands and pinned NOV7 source in REPORT. Both private backup archive and transport text uploaded; no private source payload or private identifiers published. No RH or schedule changes. Candidate only, pending V1 and manager independent reproduction, not physical gate promotion. Final substantive calculation 01:48:45 UTC; proof, checkpoint and verified publication followed. Ten active minutes not independently metered or certified.
