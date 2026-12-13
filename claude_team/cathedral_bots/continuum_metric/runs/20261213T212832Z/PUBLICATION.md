# Publication and replay receipt

Report commit bb19e1a658bac2de2404d6e434fb31b2a6106bb2; blob 61e500ce4be6bf6d0fdf02368c7bd33642016a0e. Exact text readback verified.

All five replay parts were read back verbatim after publication. Concatenate in lexical order, decode and verify archive SHA256 before extracting:

```sh
cat REPLAY.part*.b64 | base64 -d > replay.tar.xz
printf '%s  %s\n' 733dc0d06f0c3e23a2f88bff7a9b1b3b282a39fa3d91ef526af0bb21fde67a40 replay.tar.xz | sha256sum -c -
tar -xJf replay.tar.xz
```

| Part | Commit | Blob | Bytes |
|---|---|---|---:|
| REPLAY.part01.b64 | f7c4748c936e1df42ebb00b5a24939e19b11ae7e | 3131ceb414ca1815e338a7bbfa9f1d2766933088 | 30800 |
| REPLAY.part02.b64 | 58c26b9eeb4a4e9501d5c8e487cd56077d85094d | 97efe013d7424c9002ed34f3ace0f1cf887a870d | 30800 |
| REPLAY.part03.b64 | 3c0a5a6f31dccd85e8341b9dd1b1318f64147077 | ba3cb645e2bb5465599581f01169806d87924f1a | 30800 |
| REPLAY.part04.b64 | ce576af597b74f7be6ee582e71623688672feaa3 | 8962709159607328478083ffc23d5a859e81d67e | 30800 |
| REPLAY.part05.b64 | 3aec2c586831fb8f51de6da0ba5cccfc471f7423 | f474a0334c177816e2e35e3ea074f4cd39abad29 | 22010 |

Base64 total: 145210 bytes, 1886 lines. Transient library read visibility errors were retried; a connector batch call limit interrupted after part 04, then part 05 was separately published and verified. All private checkpoint components saved. Internal candidate only; independent audit and physical closure pending. No RH changes.
