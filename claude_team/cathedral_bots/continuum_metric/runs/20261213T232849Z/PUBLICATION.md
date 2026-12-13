# Publication receipt — L1/L2 20261213T232849Z

Both append-only files were read back and compared with their submitted text, with exact equality.

| File | Commit | Blob |
|---|---|---|
| REPLAY.tar.xz.b64 | 4705a711d65c12de5f9ef7f762f1684cc355b735 | dc45cb9f7a017686575798600ba76cc6d7f554c1 |
| REPORT.md | 491e221552607777ce070070dac2eb98c514f9e1 | e002c4be3811be836126fba114d1dc8b79e01748 |

Decode replay with base64 -d and verify archive SHA256 b9dd4e1783e7cd77f64de3d4c4a1d832c3b38aaabd86e3e27eeb1120507f8fac.

Private checkpoint, report and replay backup saved. Report text from Library extraction is not asserted byte-identical to the local Markdown source; the GitHub readback matches the submitted extraction. Replay text matches expected length and line count.

Priority for manager: L-COMPACT-DTYPE-01. Prior L202955 and L212832 full compact calculations using the real-initialized Wilson matrix with complex in-place additions must not be treated as verified. Replay corrected complex dtype implementation. Independent audit pending. No physical gate closure or RH work.