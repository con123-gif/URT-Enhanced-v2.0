# Publication and scope receipt

Both append-only files were read back byte-for-byte.
- REPORT.md commit eece3b58b4d206bf7bfed9a0c9355763a3a315af, blob cb28dae512509b45a10819250f7db54cc614bef7, 15365 UTF-8 bytes, FNV32 e8c12e5a.
- REPLAY.b64 commit 40b3acab38eb360bd4a1715a0cbd71f78a66269a, blob c678fa7a4a38a96883a899190e87bf0a839a8738, 40920 ASCII bytes, FNV32 988595c2.
- Decode with `base64 -d REPLAY.b64 > replay.tar.xz`. SHA256 f85eb429d79c663f7b7c92ff888b26400afc897387d4487b1f2090024b30df32; extract, run `sha256sum -c SHA256SUMS`, follow REPRODUCE.md. All executed source scripts and outputs included, no private source bytes.
- Unique private checkpoint ZIP, report, and text replay saved successfully. Private checkpoint also includes the generated covariance and chain arrays.
- Clarification to section 5: the neighbor class itself does **not** contain identity. Its group walk is irreducible because the conjugacy class generates the nontrivial normal subgroup A5 itself (A5 simple); return paths of lengths two (inverse included) and five (order-five rotations) imply aperiodicity. Therefore full group Haar convergence follows without a holding probability. This does not establish physical selection of shared or independent rotations.
- No gate promotion or manager validation; RH and schedules unchanged. Substantive calculation wall proxy approximately 510 seconds, active time not metered; ten-minute standard not demonstrated. Publication and report writing followed. No padding.

