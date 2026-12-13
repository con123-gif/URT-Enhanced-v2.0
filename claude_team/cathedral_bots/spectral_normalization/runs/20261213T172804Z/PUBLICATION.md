# Publication and final replay addendum

REPORT.md commit b6882692c1b768a0343efa7648c73fc9cb3805d8; readback blob a4b24574c5c0aea07cf0ccb0ac21a96540ab9001. All six replay parts read back, with exact blob SHA matching local git hash-object:

| Part | Commit | Blob |
|---|---|---|
|00|2f82cbfdabcde193e4987f64cff1b1fe0ed9de88|2f40b73340a40cb6fbbec9d4ed85978bc017d0dd|
|01|7d84dec7144b03b4a3b05620c61c8438e5525c2c|0c1aab3e6905a8b129b38b2b72110bcb41ad9cca|
|02|02fc07268e3aae72685d96b7eef3c209636ac726|061346ab0b810429157e8854753e8a15f0e9cf69|
|03|51fd42b4044f81a1edf46eee2d26573cdff6d1a4|7a5a45e24de0a075bd040a260e4e700064b219d3|
|04|b30f62102d6d29afa8e1015c02c928cf75175579|3aaa7542792d9bcd1a1199c05e75507c47a17adb|
|05|861a551738503f9e5c9467e8e905751f3a1d042e|f794ca18fdccfaa9a5f14797e2cf7f83da7a168e|

Download six files to one directory, concatenate in order:
```sh
cat replay.part0[0-5].b64 | base64 -d > replay.tar.xz
sha256sum replay.tar.xz
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
```
Archive SHA256 3f6cd0b8774efb01cb552fe7fbe1e72672cbcc51f1d55c01b764310500ae95be. Local reconstructed archive and all 26 file checksums verified. README.md gives exact commands, required source paths, dependencies and seeds. Public archive excludes original source bytes and derived binary geometry; regenerate with build.py and extract_native.py from public originals. No private material included.

## Final executed larger comparison, after initial report
6x2 seed708, 1200 outer draws x100 paired portal draws, inherited width d=.0005609749687209334. Max common-root toron .000917246848; active free energy/d² range21.76808932..65.52649371; difference from H quadratic mean -.031360353 and RMS .032153132. Relative-source s=.1: finite active curvature/d² 1.6089035358 vs matched-sample quadratic 1.6107413280 (approx block SE .42748/.42753), spectator3.4327312287 (SE .0650). s=.2:1.6198801890 vs1.6217224576, spectator3.4332972327. Wilson spec .0038893222549, correction/d² -.0014244037842 +/- .0006974006, Wfull .0038893218066; ESS1200 in sampled common chart, not a bound for omitted sectors or tails. Direct and expansion agree on these paired draws, not independent estimates; consistent with full-chain feedback1.5757843 +/- .12509. Finite width scalar comparison still excludes Q161. Initial slow implementation replaced by equivalent batched matmul to permit larger run.

4x4 independent deterministic 200-draw subsample of the scalar chain, toron-only Q161 mixture factors: d/100 ESS199.9997391, d/10 ESS197.4454881, d ESS1.8907063, median logweight5.1890270 and max16.2111699. Full 1600-draw width loop was stopped after completed 4x4 d/100 test (ESS1599.9977620), then smaller subsample finished all three widths. Initial vectorization broadcasting failure was fixed. The importance proposal is demonstrably inadequate at inherited width; the corresponding weighted Wilson estimates are retained in logs but not reported as physical observables. Neither volume provides a controlled full joint response. Positive two-slab determinant does not by itself solve common scalar history/gauge action or identify primitive unit charge with observed electron charge.

Next calculation: use the exact finite-root conditional probabilities and direct root-conditioned toron proposals, integrate nonzero Fourier scalar fields and Q161 determinant without relying on small-d constant-root approximation. Test independent chains and relative response with stable common action. Require mixing and omitted-region control, physical clock/scale and independent audit before comparing to alpha. Route to C1/B1/J1/R1 and independent D2; N2 matching remains conditional.

Run pickup 17:28:04Z; last substantive computation 17:40:27Z, wall proxy 743 s including retrieval and coding; exact active seconds and 80% fraction not independently metered. No idle padding. Publication/checkpoint work subsequent. RH untouched. No physical gate promoted or manager-validated breakthrough.
