# Publication receipt — J1 20261214T045607Z

Both append-only files created via GitHub connector and read back with exact content equality.

- REPORT.md commit: 390551c4b6c2d38eaa98c3d384a6ae0203a99ddf; blob b927bbf5dcc0b41588ba71a1cb29a4cdcd26142e.
- REPLAY.tar.xz.b64 commit: 3fdb7926be5f40061ec955229e3edbcc1ee95fa2; blob c37addf7b72974fc51a7526824e6afdd345cd092.
- Decoded archive SHA256: ca8a45154684fbe8bc49031c57bcfb410ab856f3a81ad6108406a4b51bb14c78 (26024 bytes).
- Private checkpoint separately saved successfully. Exact original report and manifest are inside the archive; web-facing REPORT.md is the Library text representation.

Replay in a clean directory with the archive file:

```sh
base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
tar -xJf replay.tar.xz
```

Follow the included REPRODUCE instructions and SHA256SUMS. See report for assumptions, negative results, timing proxy and next tests. No physical gate promoted; independent manager and audit validation pending. RH and schedules unchanged.
