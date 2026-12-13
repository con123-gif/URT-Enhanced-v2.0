# Publication receipt — C1 20261213T131739Z

The report and all four executable-replay archive parts were read back from the branch. Each part matched the locally computed Git blob SHA and had 3760 characters.

| File | Commit | Git blob |
|---|---|---|
| REPORT.md | 581f18b9f66757948779a8fff3fc11bd22d5f7f1 | 56646bd30029a3998ec409ee0fd7c506887d46f2 |
| replay.part00.b64 | 42ad02abd6e75ac051a17cf64943d143fd6c71a4 | 8d945dfcab7782e0151e2171acb81db7ff48f3d2 |
| replay.part01.b64 | 701beff1646fce7ffbede8a3d2da029629dea031 | 7f7ee06dd234b16cd912e8a43c55574e8cb20aab |
| replay.part02.b64 | fdc5e12ae28e77c344a01d7e073ac351c573bd4c | 19ee6aeb3d4ae7a3c5203b65d06be0c627275157 |
| replay.part03.b64 | 15fac5a7a8f3a4f0b98d99ad06f59efa1985a71d | 1eb46e44c3f26c841189c5aaeb0f12c996d3d0a8 |

Reassemble in this directory:
```sh
cat replay.part0*.b64 | base64 -d > replay_code.tar.xz
echo '5a89ca92581073a88d61b669aa215862184a7f5478a7aa338a6e3d6bf58dc0a6  replay_code.tar.xz' | sha256sum -c
tar -xJf replay_code.tar.xz
```
Expected archive length: 11280 bytes. Read REPRODUCE.txt for dependencies and execution instructions. Private unique checkpoint ZIP uploaded successfully. Independent mathematical and physical review remains pending; no breakthrough or gate promotion. Wall proxy to last constructive test approximately 601 seconds; active minutes and constructive share not independently measured. RH and schedules unchanged.
