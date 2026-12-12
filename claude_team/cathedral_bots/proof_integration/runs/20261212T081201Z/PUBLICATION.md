# J1 publication receipt and replay

Report commit: f6d190284a564ab40ff032bf349ff4d08995fb77 (exact readback; blob fc6fb110f9c958d31fde2fb66a87c4d2255566df).

Executed scripts and exact stdout are in four ordered base64 fragments, all read back exactly after separate append-only commits. Fragment commits:
- 01: 64e5d01a7e2b4b21a86e804d784ef1023d9eb718
- 02: 887141515dd563a6ef6b9da5bae5afb7d82c9a1e
- 03: c7601c77a7c0a613979dc35452f40d0bbfd4d8bf
- 04: b9d6e6b47b179a972653dcf6eedc417fe6db3eae

From this run directory:
```sh
cat REPLAY.0{1,2,3,4}.b64 | base64 -d > replay.tgz
echo 'f1335d416dc855d35d1e22d37a1bb3e450d17a1825eb985457108c31ddfd6eb3  replay.tgz' | sha256sum -c -
tar -xzf replay.tgz
```

See REPORT.md for pinned source and execution commands. Replay contains three original scripts and four stdout logs, not private source packages. Private checkpoint saved and confirmed by Library upload. Constructive elapsed wall window 08:12:01–08:23 UTC (over ten minutes, not independently metered active CPU time); publication followed. No idle padding. Numerical nonmixing, provisional gauge completion and unselected physical inertia remain limitations. No physical breakthrough or independent manager validation claimed. No schedule, RH archive or preexisting repository file modified.
