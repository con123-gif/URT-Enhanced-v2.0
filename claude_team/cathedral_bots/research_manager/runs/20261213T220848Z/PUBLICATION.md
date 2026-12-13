# Publication and replay verification — R1 20261213T220848Z

Append-only publication, branch newtons-cathedral. All five files fetched back and exact content compared; remote Git blob SHA matched independently computed local git hash-object.

| File | Commit | Blob |
|---|---|---|
| REPORT.md | 4986b47d267e8dcc5b468995c48cc588e0a63344 | df0ce0f61175c24e3fb69776bad7f4f8f8025988 |
| CROSSWALK.md | d9ff22e96eb738a8cf422743737306296e19be22 | b93ff52cd69a067c3423d055c305955af47a65d0 |
| REPLAY.tar.xz.b64 | 6c130cc1b89aa494b65c107cbc3d7a74b414f8c9 | 5c807e2643569232ac8161fc5104aba36db00b88 |
| SUPPLEMENT.md | cead13f07e79665079cd3c0b9d7a6900882bf317 | 3ed829de1e524d190a25827b8a33aed458c7ba3c |
| SUPPLEMENT.tar.xz.b64 | 887478a34d8f08610c115e0ef5db00d468d8c514 | 3864774be4a1d20598bdb92a6001b669aee3d331 |

Decode the two replay files with base64 -d, then extract with tar -xJf. Main archive SHA256 be9ed7b755dbe6a05273eb7402ea294d8ce1ad42dd3ea28a0e375dcb5b876289; supplement aec62b4e6bd981667f2e995be248068d07b498b6644a2e2c34c840f714ed5910. Main manifest 12/12 verified. Supplement carries its own manifest. Reproduction details in reports. Private checkpoint uploads for main and supplement and text mirrors succeeded; private IDs not published.

All 15 initial worker reports verified. Supplement records newer E report and missing duration G, plus all 15 initial private checkpoint manifest checks. Older missing research outputs not fabricated. Current E private replay still requires independent retrieval/check. Physical claims remain open; no RH archive or schedule modification. No qualifying notification.
