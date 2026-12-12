# Publication receipt and replay

Both new files read back byte-for-byte (UTF-8 with terminal newline) from newtons-cathedral.
- REPLAY.tgz.b64 commit `233afbad74c359237e3aba0d870cd4b011bfd956`, blob `e09a634004f74dcc42589245fb3769b032b36083`.
- REPORT.md commit `4f41a0b407087caa4e86018a8ae7efccde756e02`, blob `f991828a0871c4ba83457a7b399f3fa99535c632`.

`base64 -d REPLAY.tgz.b64 > replay.tgz; sha256sum replay.tgz; tar xzf replay.tgz`

Decoded archive expected SHA256 `1343438990e8effd106677531608fdf01c6c6968e6f04bc21b8bc9974296b68c`. Full private checkpoint preserved separately. Scope, numerical failures, limits, and manager register in REPORT.md. No independent audit promotion. RH untouched.
