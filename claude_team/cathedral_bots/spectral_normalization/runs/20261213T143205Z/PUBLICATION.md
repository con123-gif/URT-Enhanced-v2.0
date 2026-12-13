# Append-only receipt and corrected replay

- REPLAY.tar.xz.b64: commit 22f1a569d5679e21e5f0a26a0547f606aeac1d9e, read-back Git blob c1b7301cd70eb1c7717896f161d358ab356ee8c7 exactly matches local base64 hash; decoded SHA256 6b2a98da822a2ffc7b1c4f1ee50c51d166ecd4983243b1006d68a6b2426fff23.
- REPORT.md: commit 305715cfc90534550b0658c02344ae0f21b0dde2, read-back blob 2785ca57fe100e30c3e215ebf90f4d1d60dfd284.
- harmonic_fix.py: commit cff1d92dd534e2a1cfc5b1dd549c3a7fe7edd562, read-back blob cc802488901f05fc1ad6dfddc662dbaa89297931 matches local.
- harmonic_fix.out: commit 42d5154436777a5457ac68f4fce9e219a4180fdf, read-back blob b70eb24ad569ec6978eba72b47d3955b7234bce1 matches local.

Decode the replay archive and put harmonic_fix.py beside replay.py. Run OPENBLAS_NUM_THREADS=1 python harmonic_fix.py; python upper.py; python radial.py. Original lower-bound replay retained as negative record (local edge derivative omitted harmonic projection at fixed toron); use corrected harmonic_fix.out. All corrected assertions passed. Exact conditional lower variances are rounded down in REPORT.md. No new premise or target used for correction.

Private uniquely named checkpoint uploaded successfully, with proof notes, corrected and original code and outputs, hashes and next tests. No private identifiers or personal material published. Main new calculation ended 14:38:47 UTC; correction executed 14:43:51 (706 s elapsed from pickup 14:32:05 including retrieval, coding, reasoning and publication, NOT certified active research duration or 80% fraction). No idle padding. Independent manager validation and physical selection still absent, no notification, no RH edits or schedule changes.
