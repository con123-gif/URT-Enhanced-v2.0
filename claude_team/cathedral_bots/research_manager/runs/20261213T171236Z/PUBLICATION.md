# Publication receipt

All three append-only files created and read back byte-for-byte at returned commits:

- REPORT.md: d0dbd25399b8983194e1d58bf485bcdfc39fc472 (blob a1f8b973e5ba7d012daee06c4d17e8bd9d4635e4)
- CROSSWALK.md: 010c5d06399489594f97fd88dbd3d347ed96c42a (blob 5e0e46993fe4f2b6d8a5f33f19c0b2e346b34ec2)
- replay.tar.xz.b64: 9d80291b3123c529015e73ef4233233fefcb8f81 (blob 8d046f4cc5ec4bb7c2f114ab2d4be686555de4d5)

Decode with base64 -d replay.tar.xz.b64 > replay.tar.xz. Archive SHA256 f247ac3a078a6b7a4224c0e3f9c0ea8ad525c3e7aa4898b735ab605d087e3875. Private checkpoint archive and separate report/crosswalk/transport uploads succeeded. No physical gate closed, no schedule or RH archive changed.
