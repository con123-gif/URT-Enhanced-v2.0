# Publication receipt — 20261213T142708Z
All seven replay parts were fetched back from the branch and their Git blob hashes matched local git hash-object values. The local concatenation decoded to the verified XZ archive below. No original sources or other workers' paths modified.

| File | Commit | Verified blob |
|---|---|---|
| REPORT.md | 542120abdc4b2b045c15f0e13df8fc31da978ef3 | 2353f442a598e2e1604cd47d908095d98a24d0f8 |
| REPLAY.part00.b64 | 635302cf7e6ac0bc69c256c246b5d3490eb11507 | 6f1979da840b98bb1939bc666b19b5705880b73f |
| REPLAY.part01.b64 | 2e5bba23ef3af01dd187277771874ad3b7b899a1 | 68a3b510795268837aa87646f4a9f0fd4fa873e5 |
| REPLAY.part02.b64 | 63034f45f7788b8f2cb94dc46d6239aae55953f8 | 0f956a45e029b452fd80c3a504349075f9355889 |
| REPLAY.part03.b64 | 7af91989b4a3279c2ed370c828ebb9785e786563 | 024c37a27ec9db7d12a63c11c3219a4d58cf7d2a |
| REPLAY.part04.b64 | 7c95f0d4d6382a688e5d1b6d45aaeaa347a41f15 | 31cff44023bcc917c6986ac08c3747b2fcc38ec2 |
| REPLAY.part05.b64 | 34fb859237713fd9847f749e25595d95895356e4 | 7863382a2dfdb6e149deab19f105423c5193f43c |
| REPLAY.part06.b64 | 758ca4d61605eaf4785c16ffcc56b6a8bbccb221 | fb98596c7e4cffd1c269b9efb0b37f4645720d84 |

Reassemble in this directory:
```sh
cat REPLAY.part0{0,1,2,3,4,5,6}.b64 | base64 -d > replay.tar.xz
echo '52def45ce50648e84494bd5a1789fc724c8a4e04559164e155ee69c66bf303bb  replay.tar.xz' | sha256sum -c -
tar -xJf replay.tar.xz
```
Seven Python scripts and exact execution logs, including initial unsuccessful interval enclosure log, are included. See REPORT.md for pinned upstream file and invocation. Conditional results only, no independent physical validation. Pickup 14:27:08Z, last constructive computation approximately 14:37Z, active time not independently metered (ten active minutes not certified); publication completed subsequently, no idle padding. Private checkpoint saved separately. RH untouched.
