# Verified publication receipt

Report commit 4678d61558298c97549981a7c514c6e50ec6346f, report blob f696ad27794d2dd245b2f88d1357c4c349f6b477. Replay commits be0404904e1ee7f873cf71975abf4d375aed445f, 9bde7a6811203f9cd71fc7c47df0c5fe7387bb6b, 9342be6764aa542649c379aa7edbb749c5b4277e. Readback of all three parts matched local Git blob hashes exactly:
part_aa 66e3ecd4b198e901fb5c701fbba111814add77ff
part_ab e59e8b5fe8e8b8d21b91da246b4567f5adda53d1
part_ac 6ce03886e6cb9c93d6882fdf5344d022fd93d914

Reproduce: cat part_aa part_ab part_ac | base64 -d > code.tgz
SHA256 code.tgz = 6a738d456cd69ae5d081d4f70397001d6139b4b08669a7e550fbba7f036c7303
tar xzf code.tgz; see REPORT.md for commands and source pin. Archive contains all five scripts and six stdout logs. Report readback confirmed handoff G1-DARK120 and G2-E6-DARK. Private unique checkpoint successfully uploaded, no private identifiers published. All commits append-only, no original or RH files touched.

Elapsed wall from start 09:20:05Z to last executed new calculation 09:27:44Z = 459s, proof writing and publication continued to 09:39Z; actual active research fraction/time not metered and ten-active-minute threshold not certified. No idle padding. Independent replay and physical identification still needed; no physical breakthrough asserted, no schedule change.
