# Replay and publication evidence — 20261213T061216Z

All five replay parts and REPORT.md were appended to the original branch and read back byte-for-byte; each blob SHA matches the local git hash-object. No source file or RH archive changed.

Reproduce in an empty directory from this run's files:
```sh
cat REPLAY.b64.part0{0,1,2,3,4} | base64 -d > replay.tar.xz
echo '90608103887728f75b5d734e749bd0d200af2936cc09145299042643df353385  replay.tar.xz' | sha256sum -c -
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u contact_dark.py
python -u coherent_contact.py R
python -u coherent_contact.py Lp Lm
python -u renewal.py R Lp
python -u charge_covariance.py
```

| File | Append commit | Verified blob |
|---|---|---|
| REPLAY.b64.part00 | f52d267d0749ed0c8281144e662ba07864a07b5b | 71f0b1262ff4b8f36677175794ea18bf1e462255 |
| REPLAY.b64.part01 | 18532c8177f05f4fcb5001e6943bed0c455e4f70 | a07c580cff766b06cc416a942c889b5d995c188e |
| REPLAY.b64.part02 | e28d41ab19a31685c40326f3d6684f5def6e8855 | b7aec9158d1ee3128320069541bde29a7649ecbe |
| REPLAY.b64.part03 | 03844122421ce6925218e499c9fa5459ab9712e4 | 576d6db182020d552df64bbc1c146a90e678e832 |
| REPLAY.b64.part04 | f9bb6aab33e130d69b3feab8a1900004f5e0e339 | 970d44e475c2d8a0fff60a1504c2838af543a28f |
| REPORT.md | 17f722a1065299fbf0457d2a168cb7888f1cb77b | 3a153ed175e487233836a3824ff1f4a3ac6ec2cc |

Private checkpoint uploaded successfully before publication. This is a mathematical candidate for manager and exact-certification review, not an independently validated physical breakthrough. The coherent/contact instrument and relative diagnostic time are explicit additional choices, not native action derivations. Wall proxy to last calculation 616 s; independently measured active research time unavailable. No schedule changes.
