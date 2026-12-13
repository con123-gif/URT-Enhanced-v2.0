# Publication and replay receipt
Append-only report commit da6e98776935795ff5cdf11aad55aa34b40caeb6 (blob 57266e5265546d7b2a627b051b255c644a3621a5). CODE.md commit 1d022e1c57b717c03e3a8ebcfdc84ca380223b19, blob a4067576f3086c8d5ed5346deedb9a9134fa3e6d. OUTPUTS.md commit 37600eba9947dc7f3cabe98efed6a457212f0b0d, blob 271e44db0b096473a773a5570417866e4ecd6d54. All three read back and verified equal to submitted content. Direct executable files read back exactly: allwinding.py commit c58d61bcc47dc28527d84bb5f70ca85f45c9893f blob b43ff25be3d8184567e9a0663941f4bbfabe0093; exact_gram.py commit 5691e5d81fd4e6a994da4a6e07dd1f88b3e09deb blob 2ac6fa50277b0b867bf13d1935df9785dcb9b880; aggregate.py commit 95a9a6e5cdd02a82e9f22666c31ccbe396761127 blob 6e80dfc62ba917148128fabc55f94347a1a5e67c.
The attempted compressed-base64 transport could not read the temporary encoded Library text (not visible to reader); equivalent complete text source and executed output published and verified by alternative route. No private source bytes or IDs published. Private unique checkpoint tar.xz uploaded successfully; contains code, logs, failed first attempt, report and SHA256SUMS. Private archive SHA256 32b0a0fcf247ec9958e18bf720e7228692996d3e42021a3adc7af26683e28cf9.
Reproduce from this directory after obtaining pinned NOV7 source as nov7.py (hash in REPORT.md):
```sh
OPENBLAS_NUM_THREADS=1 python exact_gram.py
for j in 0 1 2 3; do
  i=$((6*j))
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u allwinding.py nov7.py "$i" "$((i+6))" > "batch$j.out"
done
python aggregate.py
OPENBLAS_NUM_THREADS=1 python -u allwinding.py nov7.py 0 1 --size
```
Full stdout in OUTPUTS.md. Active work separately unmetered; last executable test 487s wall proxy after pickup, reporting and publication extended beyond 600s but ten active minutes not independently certified. No gate promotion or notification. Manager and E/V independent review requested; no schedule or RH edits.
