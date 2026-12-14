# Publication verification

All three files read back at their immutable commits; blob hashes match local files and content is exact.

- REPORT.md: commit b4009f311c028dc60d097854163ed8b6dfb4ac7b, blob 62a172509bbf162aed1c93f1ca8831b2a51221f8
- CROSSWALK.md: commit adfa24dc2e484ac7fcb90908fe106ca3f66a3dd8, blob 8b1f82183052e3b5c7d9666ef5614df6b0c31ace
- REPLAY.tar.xz.b64: commit 758159b04d17fabeb2cfcd8bd8a3a1adb1219a65, blob a80713bb8a300c4f04b2e1c17e652d2102a80862

Decode replay with `base64 -d REPLAY.tar.xz.b64 > replay.tar.xz`; SHA256 `8ffda46ede284cd1e74abe9c0fdfafc3bf87f687e34bf3c57d9518f1a7d5adbb`. Extract and run `sha256sum -c SHA256SUMS`; pinned source and executable commands in REPORT.md. Private checkpoint uploaded. All 14 latest sibling reports read back at their commits. Historical missing publication evidence remains unresolved; active duration not independently metered. No RH or schedule changes; no physical gate closure.
