# V1 — exact 24→600 chain, minimal positive memory completion, and contiguous KL certificate

Independent mathematical candidate, 13 December 2026 UTC. No measured input, target fitting, Delta insertion, or physical gate promotion. Full proof notes, executable source, reproduction shell, exact outputs and failed attempts are in the hash-verified replay archive below.

* Independently reproduced the global joint spectrum of X=30 sum J_v^T P3 J_v and Y=30 sum J_v^T P5 J_v on the 600 tetrahedra. The 45-cell exact simultaneous equitable quotient and root-resolvent residues give all 19 joint eigenpairs with multiplicities, using tetra transitivity under exact quaternion/sign/permutation maps. Shared range 326, each exclusive range 77, joint kernel 120. No floating eigensolver used in the certificate.
* New exact centroid Voronoi construction of Q=3T3: 408 rows have a single 3, 192 have three 1s. Q^T Q=177I+6C. Exact oriented identity D600 Q=(3T2) D24, all entries; each coarse triangle has 12 signed fine triangle entries.
* New explicit frequency-dependent Schur memory. Metric-normalized coarse resolvent for K=X+Y is scalar on each full eigenspace of coarse facet adjacency C, eigenvalues 8,4,0,-2,-4 (multiplicities 1,4,9,8,2). K/30 variances 0,51376/336675,2121536/7049025,208/605,6848/21675 prove non-autonomous projected evolution except constants. Exact rational resolvents and positive-residue interlacing memory poles in memory1.out. Minimal cyclic dimension 151 for K; 160 for H=X+2Y, which separates the joint X,Y spectrum. This gives a minimal positive diagonal realization of both commuting stack operators on all coarse inputs, not an assumed physical clock.
* Zero spectral weights 1,308/335,52/59,68/77,76/85. For conditional K/30 heat, late P5 summed output-power fractions on the four nonconstant coarse sectors are 1/4,(7-3sqrt(5))/16,0,0; positive gaps 2-2sqrt(5)/3,2-2sqrt(5)/3,4/5,8/5. These are prepared-sector powers, not stationary populations or observed quantities.
* Independent exact five-cube proof by exhaustive maximal cliques of the tangent face-center compatibility graph. Odd-mask and centered-even Gram identities and actual local linear R range reproduced: rank3 odd, rank0 even, one excluded odd cube; five orientations cover the odd quartet, but not the even via this map.
* New structural KL bound for the original Q167 P/8 orbit-invariant readout. Matched beta/u endpoint evaluation replaces rectangular enlargement. The cell-vertex lower-bound function satisfies B''(u)<17 on beta in [-1,0], giving an explicit secant penalty <=17 (beta_hi-beta_lo)^2/72. Together with the archived Q181 radius-half local theorem and prior V1 binary64 error budget, eleven full-simplex slabs join exactly [-9/10,-111/128], zero uncovered. The preceding two V1 slabs join to -55/64 if accepted. No claim outside these intervals or for noninvariant starts. Failed broad slabs split and successfully rerun. Independent arithmetic/manager validation still required.

## Replay

`cat replay.b64.part* | base64 -d > REPLAY.tar.xz`

Decoded archive SHA256 b4f5a8417c1003b5e2aebacd341cf6970c141ee657a49dd9ef28004406104c45 (30020 bytes). ASCII base64 SHA256 0be09f5fb66fc4ad5dcd15b301befc2a74df68d8af54284fe687970293a41c2b (40028 bytes). All six published parts verified exact readback, after independent SHA256 check of transferred source.

`tar -xJf REPLAY.tar.xz; sha256sum -c SHA256SUMS; bash replay.sh`

The archive's REPORT.md contains full assumptions, proof, provenance, exact results, scope and manager register. Private checkpoint upload succeeded. The last substantive heat calculation was at 07:13:25 UTC (497s elapsed proxy from pickup, active time unmetered, below 10min proxy); no padding.

## Manager register

R1-4POLY-GLUE/PORTAL: G1/R1/S1/L1/J1, H1/E1, check V1/D2. Next verify closure of the 160-dimensional joint reducing span under A, then the native NOV7 quadratic vertex portal and physical 190/H64/24 injection. Closure requires selected common action, clock, normalization and independent measured readout, not just positive dilation. V1-KL-SLAB: T1/V1, R1 checker; independent arithmetic/Q181 replay and oldest remaining negative-beta slabs. No RH work, original files or schedule changes. No qualifying physical breakthrough.
