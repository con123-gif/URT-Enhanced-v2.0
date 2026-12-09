# Publication receipt and authoritative replay

The exact executed deterministic certificate and stdout are deterministic_q1_executed.py and EXECUTED_STDOUT.txt, published in commits 5888aa30ab049a25428c9d51264186ff3a2b9135 and c3d016fa27f71a0c9a83bc98f6629368e79c59af respectively. Their Git blob hashes match the actual executed local files: e3c800f7c2da0f12f8e5d0ccf07534cfd484b0a2 and 5f4899e8291e2165497bcb04852422633f7fe474. The manually transcribed RESULTS.txt and RESULTS_exact.txt have transcription differences; preserve them as append-only historical records but use EXECUTED_STDOUT.txt as authoritative. Reproduce with the pinned NOV7 source and exact worker certificate.py specified in REPORT.md, then OPENBLAS_NUM_THREADS=1 python -u deterministic_q1_executed.py nov7.py.

Exploratory diagnostics, also byte-verified against local originals: charge1_bound.py at 81668d17d084a4a99aacc380683e4ba639dfd823, charge1_results.txt at 7a88fcb9a698a67450aeec1d55200b0a1031b0d2; holder.py at 07fc8769590f330bdda48618321e9749d0220f61, holder_results.txt at 1c6c05f633fa0e10d98ef57a8ad7116c29cac037. Run each from the same directory with nov7.py argument. These floating/stochastic diagnostics are not used for the deterministic interval proof.

All artifacts read back after creation. Private ZIP backup saved. Conditional global gap only; no physical gate closure or notification candidate.
