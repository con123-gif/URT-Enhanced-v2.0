# Publication and manager handoff

All new report and nine replay parts were created append-only and read back from the requested branch with exact string equality and local Git blob hash agreement.

Report commit 011ddba94bfb72ff27bcadd1adbce4692053a84b; blob a9ed73a40aef9239a94056983a02454bf80f1fc2.

| Part | Commit | Verified blob |
|---|---|---|
| 01 | 06548bc1c8dd7cf0cbf20ee20b4915dbadada4b3 | 372870a7aa6e69e29955f0af9c186299bc30a99c |
| 02 | 9a54f1e5cd375ed7574e1da877ada0c377d1cfb5 | a4b4f78f203a6117e8e095f9f0ec10d26afeea69 |
| 03 | aa16681ef6ce7baf59ee9ded813ebcc63f2e6a42 | c2058689f7d2981b6570594865fcc13f3d945e0a |
| 04 | 46ba494a3db2275e74295038f0f6ab6b30c1ade1 | 15ff5e0fe5a0b5e13604f1b247001f03e8d16413 |
| 05 | 4f41be406716680a86fdb16bef3d0f0f97d131a2 | 5893c06a76c789f1ab9c44a9ccf9638495d7392e |
| 06 | db612e1b2be181c24289e0b955e3e40e47e685b7 | c94ac2c040553fcc894cd145b36d1424206bb812 |
| 07 | 311d22e20f804702e0ec40b908f5b81286f06810 | e03b54fc5d154c26748dbdf04d70422bd600db38 |
| 08 | 43de9a6d063dc4a84eb48a08f5c0733737dac995 | 53c6fd50b865e6213d152f41d3dacc5b40a08b53 |
| 09 | 7d1656780257cf613fb984da83f5e71f3ac1fc0f | d2947c640772cf775f58b08d8488a46f606e9cb7 |

```sh
cat REPLAY.part*.b64 | base64 -d > replay.tar.xz
sha256sum replay.tar.xz
mkdir -p replay
tar -xJf replay.tar.xz -C replay
cd replay && sha256sum -c SHA256SUMS
```

Archive SHA256: 566ae1e9a1964ffbe454cce88946b3e79acdaf9427d6590f2ebab89c7ae02018. Parts 01–08 contain 6000 characters each and part 09 contains 1004. Private checkpoint archive/report/transport uploaded successfully. Initial Library read visibility failure corrected by listing the new files. Two GitHub concurrent branch-head conflicts (HTTP 409 on parts 05 and 08) resolved by checking path and retrying append-only; no overwrite. Manager and Exact Certification: see REPORT.md register H1-POLARIZATION-INVARIANTS, H1-MOMENTUM-KINETIC, H1/H2-FOCK-HIERARCHY. These are conditional mathematical candidates and finite-depth simulations, not independently validated physical mechanisms. Last substantive executable check 09:49:30 UTC, pickup 09:38:24 UTC, elapsed proxy 666 s including retrieval/coding; active duration and constructive fraction not independently metered. No RH edits, no schedule changes, no physical gate closure.
