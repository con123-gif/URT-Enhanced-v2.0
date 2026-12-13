# Verified append-only publication receipt
Report commit 2563152ac7528939be3acdd584b49d3d4b95f6eb, blob 8ffd262bca25cf396b6272ba04f9d0ceeac50262. Readback exact.
Replay chunks, each branch readback identical and blob hash matching the actual executed local archive:
- 00: commit 079c6351e8e2445b9111b76f0ad922f4a50055ef, blob e6e44e53bb0428a71dc3a03f77bfc5dd3e0b8a50
- 01: commit 95842014f64635c171388ed587cbfdd383e59bb2, blob 037b2fde35ac6277ddef8ceb4c15649d49272a9c
- 02: commit c7bb7e653bd81b7288026f1dda405a919f2ec94f, blob 28d9a9232d9ebaddfc3fe6330d884f857f1de24c
- 03: commit b86827b2371799ef9a4030bfef1faca022d100c6, blob 7082f4717a664cc7eb2e47a8fe03448b652d22b8
Decode in this directory: cat code.b64.00 code.b64.01 code.b64.02 code.b64.03 | base64 -d > code.tar.xz
SHA256 19f3c8e85de2ef73fa757d12913f133e9ca289f60c4f3e55fcb2f4b33c8255ee (11268 bytes). tar -xJf code.tar.xz; sha256sum -c CODE_SHA256SUMS. Run Python scripts and compare captured .out. Local exact source hashes and scope in REPORT.md. All changes under unique run directory; no original source/RH/archive changes. Manager/Exact Certification independent physical closure not achieved.
