# Verified append-only publication

- Report commit: 72e776bee4e405cc1d480a655b9431e81425b506; blob 4e3f841dc7d4a62cb38c60ee75288d3345cc6858.
- Replay commit: 00f25f23686e60e6628765d5543c2e52dc823df8; blob 879d1af3c1316d61afbdbfdaa365244b379cb987.
- Both files were read back and compared byte-for-byte to the local source text transferred through the private backup; matches verified. Replay encoded length 31498 bytes including newlines. Decode with `base64 -d REPLAY.tar.xz.b64 > replay.tar.xz`. Expected decoded SHA256: 4016fc130642a8ac7dd31d2316f05a0d13b629c1410e02b9120672bae974de80. Extract alongside REPORT.md; verify PUBLIC_SHA256SUMS. All five executable scripts and nine exact stdout logs are included.
- Full private checkpoint successfully saved separately, SHA256 fde25268c4cbb1837d3f66c789de4038e15072791cc8b2c4d54251b8da47f052. No private IDs or unrelated material published.
- Conditional results only, no manager-validated breakthrough. RH untouched. No schedule changes. No publication blocker.
