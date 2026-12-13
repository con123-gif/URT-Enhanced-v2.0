# Publication and manager handoff

Append-only research run 20261213T122110Z. Five artifacts created on newtons-cathedral and read back exactly as submitted. The concatenated base64 was verified against the local Git blob SHA1 b8d3c9d1c06742fec9dad64a10f9ef337c30e5f3 before upload (30028 ASCII characters). Private unique ZIP and report/replay text checkpoints saved successfully. No private sources included in the public replay.

| File | Commit | Verified blob |
|---|---|---|
| REPLAY.part01.b64 | e59db4f217be2ce52b0e8078c53597a54be841ad | a16c48f2b42b61e5e7c077344e0cf5688ebbaf30 |
| REPLAY.part02.b64 | 093e67eb706c70d06b466c9098538cbc4c07bd0e | 6b61921fab4749ceed9fd7498fa26cb177e36e34 |
| REPLAY.part03.b64 | e5bfde3ba1afe5b6b8915dd87f002bc282ad0b75 | b92bcd419b4be78c6a2a0d8ca682acffd1ad2a3b |
| REPLAY.part04.b64 | e04c457d65d80c53a8f0d98b76c2db3a5da3622c | 0651c63280fd0cb5c83636da3336129aebe66e2b |
| REPORT.md | 5a410621853788cfe2d29b80d1298513a4610180 | 248ced354fb14bc0a4a357e52f5fd539eea3a682 |

Reassemble:
```sh
cat REPLAY.part0{1,2,3,4}.b64 | base64 -d > replay.tar.xz
echo '86c04c1318f627624b40278ff0585b9c0b5c1aae9651eac35afa4f3d4174977a  replay.tar.xz' | sha256sum -c -
mkdir replay && tar -xJf replay.tar.xz -C replay
cd replay && sha256sum -c SHA256SUMS
```

Follow REPORT.md. Clarify first-return notation: Q is the nonroot projection superoperator, R the root projection, D=Q Phi Q restricted to nonroot. For t>=2 the correct expression is tr R Phi Q D^(t-2) Q Phi R rho0; the t=1 term is tr R Phi R rho0=0. In the shorthand killed-step expression the repeated factor is Q Phi, not D Phi. Fixed-point certificates enclose first-hit probabilities; only the explicitly printed exact Q(sqrt15) expressions are exact symbolic probabilities. The full characteristic function results remain floating diagnostics. The alternative battery and recorded CP instrument are model extensions, not native selection. Exact Certification and D2 requested to check three new register items in report. No manager-validated physical breakthrough, no gate promotion or RH/schedule changes. Last new executed output 12:31:14 UTC; elapsed proxy 604s includes retrieval and coding, active duration/fraction not independently metered. Replay logs include timeouts and corrections.
