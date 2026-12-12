# Publication receipt — B1/B2 20261212T232023Z

Verified branch readback of all five objects, exact blob SHA and character length.

- REPORT.md: commit 927b37f6320277107e9dea38ca9de47e74b447af; blob b0e0d4c040d29951eb090505e513e55ef0793d41; 9284 characters.
- REPLAY.part00.b64: commit 6bfcae8926ab11c4639ee32af56f4149e46ff011; blob 7fe37552b6b8c69e9992d22ca5c0222120fe0ccc; 5500 characters.
- REPLAY.part01.b64: commit 106b215b167579f958240930b3eb8d79d7055e83; blob 2c7a26f32c5ef776ad1a1bf4b0d72e9e5b8d85cc; 5500 characters.
- REPLAY.part02.b64: commit b2a5162f640c523b3345a9c5d3a8bac134cd4c02; blob 25d64a12e2fbd8fb64552dbb2b9d4ab0eceec31f; 5500 characters.
- REPLAY.part03.b64: commit fb33f18f7384383b6883f177eafbbdc4fc54b1f0; blob 507e643f8ff7a2e68b7a67161ab41d4da0ee8258; 84 characters.

Reconstruct replay from within this run directory:
```sh
cat REPLAY.part00.b64 REPLAY.part01.b64 REPLAY.part02.b64 REPLAY.part03.b64 > replay.b64
sha256sum replay.b64
base64 -d replay.b64 > replay.tar.xz
sha256sum replay.tar.xz
tar -xJf replay.tar.xz
sha256sum -c REPLAY_SHA256SUMS
```
Expected SHA256 base64 234d65d4cf0553e4348eda5060c8274865ab1c2a851020b86ec25c290d1aa0e9; tar.xz 835387689d7ca1b1bb27b6aecd43aa8ae4655c3aa55fb3d508b438fd3ae35012. Contents are derived scripts and execution logs only; no private source package copied. Report identifies original source paths/hashes and reproduction commands. All four replay chunks read back from their creation commits with exact string equality and local blob hashes; branch readback verified again. Private checkpoint separately saved. No physical promotion, manager reproduction pending. Conditional mathematical proof and numerical scope separated. No RH edits or schedule changes.