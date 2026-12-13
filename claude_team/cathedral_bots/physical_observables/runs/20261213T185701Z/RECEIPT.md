# Publication and replay receipt
Report commit 1557adc236af3f722000bc9c15e5de142a9c2e6d, report blob 7c6de0e3921046f3a4cd76b3159e2e041014d32c; exact text read-back matched.
Code commit d1f2f2cd05d6863147ce8f96856be9e177f82a9d, blob 51918e9b9233f79e5d5f06314711c57aa892acb8.
Outputs commit fcb40a053068195b69a8e11067242dd5834a1170, blob 73f3194fe32cc89418568ea861a4ea88b86e3afd.
Both base64 read-backs matched submitted text AND local git hash-object checks matched both blob IDs. Private checkpoint upload succeeded (unique worker ZIP). No private IDs or original bytes published.

Replay:
```sh
base64 -d code.tar.xz.b64 > code.tar.xz
base64 -d outputs.tar.xz.b64 > outputs.tar.xz
sha256sum code.tar.xz outputs.tar.xz
tar -xJf code.tar.xz
tar -xJf outputs.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1
for s in certify_a contact_cert cluster spatial domains gauss_flip gauss_cert; do python -u "$s.py" > "$s.replay.out"; done
```
Expected archive SHA256:
- code: e62af119845da515e93cf2af7c5fb44035c379a040948e33a84a1681c0b5fa78
- stdout and manifest: ab22c172b6f9ed6849413391ecf56733c1cc2cdbfa340d23010fbcdab22dd1e1

All seven final local scripts passed; independent reproduction and manager review pending. Floating eigensolver outputs may vary by library/version; rational/interval assertions are the certificate. No claim of measured physical prediction. Last substantial computation 19:04:53, elapsed proxy from pickup 472 s; publication/verification continued past 19:17. No active-time instrumentation, no claim ten active minutes. RH untouched. No schedule changes.