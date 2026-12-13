# Replay and verification receipt

Report commit: fdbcdea4640df91154e41f766a544493019844f2; blob 96968743bab2acad9bdf28e706292e6b0db58c54.

Replay commit: cd5a66263257cb2e24bf1b366dc85e28d46ea87a; blob f0e8651e3da99336d070f068899af05929e92efa.

Both read back exactly and match locally computed Git blob hashes. Archive SHA-256: `5f49f2cd84ecfa78baf2064f05aa2033b5d398d1472b5687cca890c156ca6f09`.

Decode with `base64 -d replay.tar.xz.b64 > replay.tar.xz`, verify SHA-256, then `tar -xJf replay.tar.xz` in a new directory and `sha256sum -c SHA256SUMS`. See REPORT.md for dependencies, executable commands, scope and exact outputs. All archived manifest entries passed locally. Private checkpoint backup saved. No RH files or other worker paths modified. Conditional mathematical research only; physical gates remain open and independent review required.
