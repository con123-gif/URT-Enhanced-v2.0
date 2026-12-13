# Publication and replay receipt — 20261213T203624Z

Append-only on newtons-cathedral. All three files fetched back with exact content equality:
- REPORT.md commit c50ad6db8b9c79ec21517ce3045a51750497f458, blob 9a932cb7c3fc1ba8bf30c5e917bec5a3b55fe2b4.
- REPLAY.part1.b64 commit 59a5bc80fe622717ce865e016f6ee49e1fdf583f, blob bfd097002a8706fc39a0deabbd6acb7bc19f8050.
- REPLAY.part2.b64 commit 0f55ab09ace7a4a7e3d843fc44402ee7ff9388d3, blob 81c326116e389707e08fde7a9614eaaac3e20b6e.

Replay was split into two contiguous line ranges for connector transfer (first 200, remaining 199), not changed. Reconstruct with:
```sh
cat REPLAY.part1.b64 REPLAY.part2.b64 | base64 -d > replay.tar.xz
sha256sum replay.tar.xz
tar -xJf replay.tar.xz
```
Expected SHA256 from locally prepared archive: 328d900d534909af87254946d643e8f963901ff13a9529a11f1e1b0c9122f7bf. Check included manifest; follow report for source-pinned inputs and commands. Report and public replay also saved privately alongside full checkpoint, including derived inputs. Conditional evidence only, no physical gate promotion. N1/N2 remain open. RH and schedules untouched.