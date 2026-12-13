# S1 — exact nonflat cyclic determinant, all-link connected compact solver
13 December 2026. Conditional mathematics and executed simulations only; no physical gate closed. No RH changes, fitted targets, new Delta insertion, observed inputs or schedule changes. Manager 110820Z CROSSWALK, J1 115602Z, C1 111815Z and previous S1 110130Z consulted.

## Verified reproduction
All seven replay.part00.b64 through replay.part06.b64 read back, with exact matching local Git blob hashes and normalized contents. The full REPORT.md, proof, executable code, original-source provenance, numerical logs (including failed/partial runs), regenerated spectrum and SHA256SUMS are contained in the archive:
```sh
cat replay.part0*.b64 | base64 -d > replay.tar.xz
echo '21b808953cb41498cc9df9f097fd99156b3759686ad883ef1784da8993ce44e8  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python spectra.py
python slab.py 256
python jet.py 512
python full.py 96
python mass.py 96 4
python mass.py 96 6
python toron.py 4 256
python toron.py 6 128
```
Python 3, NumPy, SciPy. Archive size 30912 bytes. Source files not copied into public archive. No private IDs included. Exact part blob hashes: 5586e8bcb635afbaba58a554789d94fccf58950f, 929c78a6e7d8d0ea556c5d704130aa006238e0df, 5676888e2433da401fcde2f30032b905ed4ef6d2, 41561eeea386cd2ad60f55afc69843cb19eabf89, a18a952d5b929cbaee3327238a8b7b0a81ab5109, b5f75e52343ce8860ed41abc7651849cd6022246, 6d8e31ce7c5fa24012c3ba1e93bd288dc8783d5b.

## Constructive results
1. Exact L=1 full shared-temporal-triangle reduction at fixed uniform spatial holonomies. Gauge-only density product of twelve squared cube edge tents per slice, exact rejection sampling on seven tree differences, no omitted branches. For arbitrary nonflat temporal phases and any nonnegative squared mass m, gamma0 chirality gives det(X²+mI)=d^4, where d is scalar cyclic tridiagonal determinant with diagonal W²+s²+m+|T_t|² and offdiagonal -W T_t, T_t mean of eight charged temporal transporters. Matching recurrence evaluates it exactly as P(0,Nt)-e_last P(1,Nt-1)+2 W^Nt Re(exp(ij tau) product T_t), with e=W²|T|² and AP seam. Dense 4Nt logdet agrees <=3.553e-14. Adaptive quadrature vs grid cos3 discrepancy <=2.731e-11. At h=0 and common m=0, uniform temporal toron log-density range bound decays from 569.9723 (Nt4) to .002079961 (Nt12), 1.449968e-11 (Nt24), by |T|>=cos(9delta). Nonzero winding means vanish in this conditional limit, not a physical pole. Analytic current jets and Haar toron Ward identity; max numerical toron curvature residual 3.127e-11. Local relative-source curvature at h=0,m=0,Nt16 55904.9545, at h_i=pi/2 -1671.7554. This is not the full gauge Hessian.
2. Independently reconstruct original 444+444 pre-gain Q125/Q161 mass labels from icosahedral geometry and 444-word allowed states: 1032 edges, 720 nonzero currents, 112+84 zeros, squared spectral sums 54399.602480638016 each. Full original prefix timed out, shorter independent reconstruction succeeded. Explicit inherited diagnostic k=1/256 (not native-selected) gives 43 mass classes with 888 labels. No frozen KMS gain used.
3. Actual full v61 352/528-link screw-quotient tent support, all shared triangles, matter before averaging. Curl ranks 317/477; four torons retained in Hessian. At spatial holonomies pi/2 and temporal zero, conditional gain, min non-gradient full determinant Hessian 39.55669556/1.20272640 flat and 39.55654904/1.20272703 at sampled nonflat fields, zero negatives. Not a global minimum, interval proof or original coordinate-boundary result. Max normalized Ward residual 3.45e-17. Full spectral matrix, source-only divided differences and independent 43-class inverse traces agree <1e-7. Finite-difference subtraction of huge log weights loses digits, retained as negative numerical diagnostic. Connected static relative-source response with fixed torons, 96 samples: 44.03729170 and 43.06233885, including relaxation .00202771422/.00190515361, approximate block SE .00040924/.00033551. No claim of physical normalization.
4. Continuous temporal toron integrated with explicit importance correction from flat AP screw factor; spatial torons still fixed. Full nonflat charge action and all links. At 352 links N256, connected static 44.03225044 (block SE .00048348), temporal Ward residual -49.45119 (SE64.51357), cos3 .99233748. At 528 links N128, connected static43.05411964 (SE .00101485), temporal Ward residual .674503 (SE1.05741), cos3 .60751063. Exact Ward curvature zero by compact shift; sampling not certified. 528-link N256 timed out, two-source one-eigensolve retry completed. Neither local positive curvature nor connected relative-source susceptibility is a physical two-point photon pole. The chosen screw seam, tent width applied to minimal theta, diagnostic gain and fixed spatial holonomies remain explicit model premises. Actual 190/H64/24 dynamical join and clock unresolved; no replacement of original carriers.

## Manager register / next
S1-CYCLIC-TORON (S1/C1/J1/N1, V1 review): independently reproduce arbitrary-mass cyclic identity and integrate fluctuating spatial slices, prove transfer positivity for selected action. S1-FULL-CONNECTED (S1/C1/N1, V1/D2 review): all four torons, matched larger spatial L, error certification and positive physical residue; separate physical source normalization. S1-CLOCK-JOIN (B1/J1/L1/S1, V1 review): derive actual 190/H64/24 join, clock, charge and gain; no postulated boundary identification. S2-CTRL (S1/A2, D2 review): actual actuator law, oldest ready nonphase benchmark; prior S2 three-body result retained; S2 not retested this run in favor of S1 handoff. No independent manager validation.

Both state ledgers, programme, registry, Dec9 assignment and sibling handoffs consulted; long combined output partly truncated. All requested private archives materialized, principal reports, key original code and Dec9 report openings inspected, not exhaustive replay. Sources and scope in archive. Start12:06:17, last calculation12:16:21, wall proxy604s includes retrieval/coding, active time and 80% share not independently metered; ten active minutes not certified. No idle padding. Private checkpoint saved. No qualifying physical breakthrough.
