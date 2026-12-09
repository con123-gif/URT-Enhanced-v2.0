# Conditional native clock alignment and all-five vacuum lifting
20261209T105833Z. Physical-observables lane. Manager reproduction requested. No physical gate closure.

## Provenance
Original claude_team/STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading docs/RESEARCH_STATE.md blob 3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven requested 8 December packages materialized and principal reports inspected. Q101 research_archive/2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py SHA256 cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831. NOV7 cathedral_constructed_joint_dynamics_2026_11_07.py SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd from Cathedral_original_action_selective_transfer_2026-12-08.zip. Q101 definitions reconstructed independently in check.py; second script executes original NOV7 geometry prefix unchanged. Private checkpoint search returned unrelated image results; prior two mounted checkpoints inspected, preceding report gave A5 averaging. Read sibling continuum_metric c55c80072c0b83448820fe08254e8072381a367e and urt_control_law 18e72d535e16ae2fd2d9bc0b4ea91db14362368d; different conditional Hamiltonians, no imported numerical parameters. Hidden selector b166bc3210f6f721a9ea63f20caf1e8f535c50eb title inspected, bundle not decoded. Full history/CI not replayed.

## Mechanism and proof
Declare fixed-amplitude discrete Q101 ground manifold (30 words with M=4, opposite global signs equivalent for quadratic source). This is a new restricted model premise, not an assertion that NOV7 prepares these words. Put x_j=exp(i psi_j) Pl s_j using the isometric NOV7 all-five lift Eglobal Iico^T s_j, and h_j=P3(C x_j)^2. Couple to actual H64 via Uh. Norm squares constant on orbit. The native Gaussian elimination yields
E_clock = (r²/2) <x,L1 x> - (1/2)<h,(18 I+r² L2)^(-1)h>
plus phase-independent terms. r=pi/e, theta=2pi/phi², L_q covariant cycle Laplacian with eigenvalues l_q(k)=2-2cos(k-q theta), k=2pi m/24. Rayleigh lower bounds for both terms simultaneously saturated by m1=9, m2=18=2m1 mod 24. For each constant s choose psi_j=2pi m1 j/24+psi0. First term saturates only when x is a lowest plane wave times a single vector; exact Q(sqrt5) calculation shows all 30 Pl s have distinct rays, all norms squared 20/3-8sqrt5/5. Hence every restricted minimum is constant orientation. Second term simultaneously minimized. Isolated isotropic shell has 30 exact equal orientations times global phase, A5 orbit (60 rotations verified independently). P3-only has 15 rays; parent term resolves this ambiguity. Adding P5 with ANY nonnegative squared amplitude leaves alignment unchanged: 16 replaces 18, same unique lowest m2. No Delta or numerical target chosen. Norm-only local costs are constant. This is a conditional orientation-selection energy, not a physical transfer or proof of spontaneous symmetry breaking in the unrestricted action.

For a single-site defect c=|<x0,x1>|/||x0||². Lowest-mode projection norm squared is bounded above by n_x[(N-1)^2+1+2(N-1)c]/N. Thus for ALL phases the parent penalty is >= r²(l_second-l_min)(N-1)n_x(1-c)/N>0. History term nonnegative relative to aligned bound. Phase Hessian eigenvalues r² n_x cos(k_m1-theta)(2-2cos k_j)+4 n_h[b_m2-(b_(m2+j)+b_(m2-j))/2], b=(18+r² l2)^(-1); positive except global phase. Independent finite difference checks this. Full 64 history quadratic checked, not only projected operator. BFGS defect costs local numerical estimates; starting at zero phase misses some phase-compensable opposite P3 rays, so positive values do NOT prove uniqueness of P3 alone. Initial FD used energy(z) rather than energy(0); corrected baseline, assertion retained, full replay byte-identical. No relaxation of tolerance.

## Full native all-five geometry and next repair
Original NOV7 static Hodge+bridge geometry on the lifted shell is NOT invariant under all A5 directions. Direct computation gives 12 lowest, 6 middle, 12 highest; spread 6.248562132695724 in 24-clock energy. On the restricted manifold local geometric energy minimum is simultaneously attainable with both clock bounds by constant plane waves. Quartic and entropy terms depend only on invariant source norms, cannot split the orbit. Thus original all-five geometry supplies explicit selection among shell directions without inserting amplitudes or measured parameters. 12/6/12 class counts numerical, not exact algebraic degeneracy of full geometry. Lowest 12 still have isotropic mean generation residues I/3. A pure branch has rank-one residues, but neither thermal selection of a unique branch nor spontaneous breaking of full A5 is established. Unconstrained original positive potential does not imply the prepared manifold. Next: replace rigid word constraint by dynamically justified nonzero conserved-amplitude sector or independently derived negative quadratic instability; repeat full 190-coordinate minimization and check lowest eigenspace group action/ordering. Do not fit a negative mass.

## Local residues and charge-sensitive probe
Declared Q161 Y=P3v diag(C^T(C Pl s)^2) P3'v in orthonormal triplet frames has three distinct singulars. Local resolvent (z I-YY†)^(-1) has rank-one residues, all 30 states tested. A5 average I/3. Separate NEW diagnostic probe K_q=r² L_(q/3) tensor I3+I24 tensor YY† for integer primitive charges 0,1,2,3 from Q96. Common native clock theta/3 and unit probe coupling are declared model identifications, not original NOV7 charge-one/two fields or Q161 Dirac dynamics. Covariant squared difference positive; charge shifts poles in dimensionless model units, leaves generation frames unchanged; no mixing or physical mass identification. Need noncommuting charge-generation dynamics and canonical kinetic map. No EM normalization or hidden amplitude derived. No measured inputs, fitting, RH work or original archive changes.

## Reproduction and review
Python 3, numpy, scipy, sympy. OPENBLAS_NUM_THREADS=1 python check.py; stdout below, replay identical. Extract original Cathedral_original_action_selective_transfer_2026-12-08.zip, run OPENBLAS_NUM_THREADS=1 python full_geometry_check.py path/to/cathedral_constructed_joint_dynamics_2026_11_07.py. Source defines frozen constants but only geometry/clock evaluated; no Delta-dependent quantity calculated. Local computation only. Investigator selected ground-manifold restriction, probe operator and numerical seed; not fits. Independent manager/CI reproduction outstanding. Private checkpoint includes proof, exact outputs, failed initial partial stdout and corrected code. No promotion requested.

## Exact captured stdout: check.py
```
ground orbit 30 norm squares 6.400000000000003 2.1333333333333333
P3 vector/ray classes (Counter({np.int64(1): 30}), 0.7500000000000003) (Counter({np.int64(2): 30}), 0.7500000000000003)
joint ray classes (Counter({np.int64(1): 30}), 0.6250000000000003)
clock winding, lowest/second eigenvalues, max Q 18 18.010228725137857 18.040459117955002 8.528486913973069
one-site optimized domain cost min/max 0.007145591691643638 0.0423248128228888 zero count 0
full history elimination residual 1.7763568394002505e-15
singulars [1.1627553483 0.8813776741 0.2813776741]
selected residues in left eigenbasis [1. 1. 1.]
A5 average residue error 2.905083581102493e-16
probe primitive q 0 winding 0 pole candidates [1.1627553483 0.8813776741 0.2813776741] ratios 0.31924756254045455 0.7580078435576674
probe primitive q 1 winding 3 pole candidates [1.1628775979 0.8815389454 0.281882428 ] ratios 0.3197617411022043 0.7580668395000092
probe primitive q 2 winding 6 pole candidates [1.1632442436 0.8820225478 0.2833911888] ratios 0.3212969889015349 0.7582436385428685
probe primitive q 3 winding 9 pole candidates [1.1638549765 0.8828278489 0.2858877435] ratios 0.3238318136952429 0.7585376758698934
PASS
parent vector/ray classes (Counter({np.int64(1): 30}), 0.7265801287639884) (Counter({np.int64(1): 30}), 0.7265801287639884) norm square 3.088957902667004
parent winding/min/gap 9 0.0019153967537672845 0.04543394823299818
parent clock energy min 0.09483371509389832
exact parent ray distinctness 30 norm square 20/3 - 8*sqrt(5)/5
all-phase domain energy lower bound parent min/max 0.04911904549845232 0.1607441632623757
joint phase Hessian min positive/max 0.28801151298450184 16.812186047104298
phase FD / analytic 10.304913802272608 10.304914017053767 abs error 2.1478115819206778e-07
JOINT PASS
```
## Exact captured stdout: full_geometry_check.py
```
NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
all-five lifted orbit geometric energies min/max/spread 145.48805568173216 151.7366178144279 6.248562132695724
sorted energies [145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 145.4880556817, 150.1483044286, 150.1483044286, 150.1483044286, 150.1483044286, 150.1483044286, 150.1483044286, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144, 151.7366178144]
no hidden entropy, Delta or mass targets evaluated
lowest lifted configurations 12 mean residue eigenvalues [[0.33333333 0.33333333 0.33333333]
 [0.33333333 0.33333333 0.33333333]
 [0.33333333 0.33333333 0.33333333]]
selected singulars [1.16275535 0.88137767 0.28137767]
lowest residue distinctness max deviation from I/3 1.482455111096367e-15
```
