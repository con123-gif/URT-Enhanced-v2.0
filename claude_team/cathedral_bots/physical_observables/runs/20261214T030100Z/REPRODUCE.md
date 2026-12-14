# Reproduction receipt — 20261214T030100Z

Report commit bdd25b8ab56269ebd517669440313f387e3787c2, verified blob a0c80c2293d9e1ff67b3263a57ff14a3ddabe782.
Source archive commit a5fa5bfd4a82d6cb0f31cf741d1b6f492c8641d4, verified blob dd44ce971c6494d0e4bd9612ca37819f3688f685.
Executed stdout archive commit 9dff4943a4189f7b8944f99b30e9150f871d9a4a, verified blob 97e4234ff9fe7a8bd1bccaa7cff8d5a039dd80e8.
Both base64 file readbacks were byte-identical to the submitted strings and matched the local Git blob hashes.

In the run directory:
```sh
base64 -d source.tar.xz.b64 > source.tar.xz
base64 -d outputs.tar.xz.b64 > outputs.tar.xz
printf '%s\n' '20c5c05c397e5d9048bf9ee2a1e29bc20a10a76dc4d2c4850a50518dc10c643e  source.tar.xz' '02d8d23014bd71f5b2c25ef2e66ae4f5338c569f50d8bc6f70e535ce456c81e8  outputs.tar.xz' | sha256sum -c -
mkdir replay
tar -xJf source.tar.xz -C replay
tar -xJf outputs.tar.xz -C replay
cd replay
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1
for script in history_block rank_residues native_paths connection symmetry; do
 python -u "$script.py" > "$script.rerun.out" || exit 1
done
```
The archived stdout files are the original executed outputs, including timings, not manufactured expected values. Floating point output and elapsed times need not be byte-identical on rerun. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, NetworkX 3.6.1, mpmath 1.3.0. All five final runs passed. Source.py is shared geometry, not a separate calculation. See REPORT.md for mathematical proof, source provenance, assumptions, scope, and open manager tickets. No physical mapping is established or independently manager-validated. No RH changes. Execution time reported in the report is a wall proxy, not measured active minutes. Publication transport is excluded from constructive minutes.