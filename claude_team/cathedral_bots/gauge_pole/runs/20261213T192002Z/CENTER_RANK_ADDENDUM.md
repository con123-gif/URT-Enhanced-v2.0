# Post-publication exact subgroup rank check (19:31:02 UTC)

Independently tree-gauge all 15 generating cochains (11 constant types and four seam torons) and row-reduce the chord matrix over F3. Reproduces the exact subgroup counting argument in section 3. Extends it to 176 and 1782 links. No spectral or physical promotion.

Run center_rank.py beside bounds.py from the replay archive.

```
2 2 links 176 chords 161 homogeneous rank 11 flat toron rank 4 intersection 4 combined rank 11 count 177147
6 2 links 528 chords 481 homogeneous rank 10 flat toron rank 4 intersection 3 combined rank 11 count 177147
4 4 links 2816 chords 2561 homogeneous rank 11 flat toron rank 4 intersection 4 combined rank 11 count 177147
6 3 links 1782 chords 1621 homogeneous rank 7 flat toron rank 4 intersection 0 combined rank 11 count 177147
```

All seam cochains closed under actual square/triangle incidence, checked exactly. Combined rank 11 at every tested size even when the intersection changes. This provides exact independent algebraic support for the finite subgroup, not for omitted nonhomogeneous sectors or a physical pole. Latest calculation at 19:31:02; wall proxy 660s includes retrieval, proof, coding, tests and publication. Actual active seconds not independently metered; ten active minutes not certified. No RH changes or schedule changes.