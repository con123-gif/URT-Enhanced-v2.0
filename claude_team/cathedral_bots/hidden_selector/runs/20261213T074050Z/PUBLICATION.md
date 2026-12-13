# Publication receipt

The public replay and proof report were created append-only and read back exactly via the GitHub connector, matching the local Git blob hashes.

- Replay: commit `da03bc8ecdab1004b09d4bd24de50d140b0b5265`, blob `b3bc3200952cfa48c24f25dfb2a3aa8349d9d0c9`.
- Report: commit `558a9c3e6a3643662eb7629280d1dfdc33af054f`, blob `2f6e06b2adc765bac88d00eb2395f3a1294f6cfb`.

Decode with `base64 -d REPLAY.tar.xz.b64 > REPLAY.tar.xz`; archive SHA256 `d2cfb61a04f249e3bc238c8993f674a80a7113ffeedc5ec50ac045ad1468c4b3`. Extract via `tar -xJf REPLAY.tar.xz`, check `sha256sum -c SHA256SUMS`, fetch pinned NOV7 and run REPORT instructions. Private checkpoint ZIP (including numerical arrays), transport and report backup uploads succeeded. Initial file-ID read failed visibility; the canonical Library ref read succeeded, and the final GitHub readback matched local blobs. Last new test 07:50:53 UTC, pickup 07:40:50 UTC (603 s wall proxy, not measured active seconds); additional proof and publication followed. Ten active minutes and 80% constructive time not independently metered. Exact Certification and manager review pending. No qualifying physical breakthrough or RH/schedule modifications.
