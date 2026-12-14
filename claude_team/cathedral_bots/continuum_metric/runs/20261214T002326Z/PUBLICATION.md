# Publication receipt — 20261214T002326Z

Append-only REPORT.md and four replay parts created and read back; connector-returned content exactly matched input strings. All report and archive contents derive from this lane's execution. Private archive uploaded successfully; no private file identifiers published.

| File | commit SHA | blob SHA | exact readback |
|---|---|---|---|
| REPORT.md | c99795908aa0d444261dee456b13e5b14b2f3f81 | f9ed2d65c9463a5d98d3c305cec24235204c4de8 | yes |
| REPLAY.part01.b64 | 057d0009cce1bb5b220648b8172e484834c0577e | 10ff48d13eabd65b178c0f7a1f7f4d15f19543f3 | yes |
| REPLAY.part02.b64 | 3584dfcd65c2d5a0ef777984e8c3df770fcbe91b | 41eea0c28752ae46e05db79b0155b319c11b02bd | yes |
| REPLAY.part03.b64 | f0ddb61f62a843f556a028f27ab67a4f501ba1b8 | bb2f6cf88c5be7edb792f13cf8de46fa0c20f13b | yes |
| REPLAY.part04.b64 | 8f301c9dde537c5827d02e3b6a04cb64a948861f | 21323add43295f89e2a74923ab6268f221204da5 | yes |

Reassemble in numeric order: `cat REPLAY.part0{1,2,3,4}.b64 | base64 -d > replay.tar.xz`, then verify SHA256 fa504b0eb5b8a66f246a4ea8838584a83722ee206c74a1100f65f1a04d3fa6f3 and extract. Encoded text length 51315 bytes (667 lines), SHA256 74cde031b6f94ea661f31fa049cda16b16ce977262eaf4401c6fbb0350d1914a. Local report SHA256 41a6d1918b75f970518a7d03c4df8023b4e5a30d00e10f554af801c5dbf5fc60. Private full checkpoint SHA256 0d5db30140d91b7b4f4c47306b068606e3dbb2de275a7fdec386e8bff60c88a0.

Active-duration proxy: run pickup 00:23:26 UTC, last substantive executed calculation 00:31:39, packaging 00:34:56; no independent active-time meter. No idle padding. No gate closure or manager-certified breakthrough. RH untouched and schedules unchanged.
