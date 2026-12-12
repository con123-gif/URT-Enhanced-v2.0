# E1/E2 — Resolved chemical invariants, constrained composite memory and quantum stress
12 December 2026, Energy Exchange. Candidate to R1/J1/L2/T1/H1 and Independent Audit. No physical gate promotion. RH archives and schedules unchanged. No experiment, target insertion, or fitted input.

## Provenance and handoff
Read Claude STATE, docs/RESEARCH_STATE, PROGRAMME, A–F registry and Dec9 allocation (combined retrieval truncated); own 085147Z and latest 124748Z REPORT/GOLDEN_DIRECT; manager 130712Z REPORT/CROSSWALK (commits cc6c76163bd124e42e2ef8e19780f3810472ff37, 66fa12374e8e14bbbf94961e27101a38c9ea766b); T1 123305Z, H1 113932Z. Materialized all seven Dec8 and both Dec9 artifacts; inspected report openings, final_two exchange and Dec9 collision README, replayed native geometry; not exhaustive reread or laboratory replication. Pinned NOV7 public source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Prefix excludes Delta and eta. All five solids' vertex portal, hidden P3/P5 in H64, 24 clocks retained where specified. T1's actual edge-null correction leaves the vertex restriction unchanged. No physical gauge quotient or native real-time identification asserted. Three independent model extensions below are not a single ensemble.

## E1-A: Mode-resolved chemical invariants without a prescribed bath
Extend 085147Z R1 dual-shell Born collision model (unit spring, specified 3+1 Lorentzian dispersion, stripped equal gains). Retain individually all 24 windings of eight ordinary bands and eight hidden hybrid bands, both charge signs: 768 mode-number variables; ordinary band multiplicities 5,3,3,5,3,3,3,3, with each band's portal-null directions projected out by SVD (28 bright directions, not 31 prior full eigenspace count). Hidden each quartet. One scalar per band/winding/sign; polarization closure not derived. Build native cubic T_sij=Q_s^T[(R U_i) times (R U_j)], with R=C Plinear. Parent hybrid stiffnesses from e=18,16 and the previous dual-shell Dirichlet attachments. Cubic channels H_{b,k} -> v_{i,a}+v_{j,k-a}; reject below threshold or zero numerical tensor norm. Count unordered daughters once. Sign conjugate likewise. Rank the integer stoichiometric rows by elimination over prime 1000003: rank 664, nullity 104, 7272 open channels per sign, eight closed parent labels (b=0,k=3..10). The numerical support/threshold classification is not interval certified.

For reciprocal neutral H_{b,k}+antiH_{c,k'} -> v_{i,m}+antiv_{j,m'} use W=k-k' mod24, m'=m-W. At common test COM energy 11.315708928736806 (twice maximum hybrid mass plus minimum ordinary mass), full coherent t-channel tensor at cos(angle)=0, with virtual winding k-m and sum over all eight ordinary bands before squaring: amplitude (8/N)sqrt(overlap_b overlap_c) sum_l B_l/[M_b+A_i-2E_b E_i-A_l(k-m)], B_l contracted products of actual T. Require strictly negative maximal denominator across angle interval and nonzero norm; continuity implies positive angular integral and its reciprocal inverse. Add a seed-0 uniformly sampled spanning subset, no target selection. Integer rank reaches 767 with 103 independent neutral reactions; min accepted amplitude norm 1.0826806909001363e-7, max accepted pole endpoint -2.2982668323459734. Real rank at least modular rank; upper bound 767 because exact signed charge (+1,+2,-1,-2) annihilates every row. Thus the selected nonzero-rate subnetwork has precisely one continuous linear number invariant, signed charge, within this mode-scalar closure. This does not rule out discrete total winding, energy/momentum invariants, disconnected polarization or dark directions in the native full lattice. Neutral scattering removes even the low-branch cubic isolation in this conditional kinetic network. Initial lexicographic scan timed out after cubic rank, replaced with seed-0 sampling and reduction before amplitude evaluation; actual output included. A modular rank is rigorous for the listed integer rows, but nonzero physical support is only floating-tested.

With Boltzmann detailed balance and positive mode fugacities z_i, net reaction rate J_r=g_r(T)(prod z_reactant - prod z_product), same g_r on either side from invariant phase-space integral (previous 085147Z), and dot n=S^T J (rows product minus reactant). At fixed total energy with common rapid momentum redistribution, Tdot=-epsilon·dot n/C_V, C_V>0; entropy production sum_r g_r (u_r-v_r) log(u_r/v_r)>=0. At interior equilibrium S log z=0, so log z=c q; for charge-neutral conjugate-symmetric spectra this forces c=0. Temperature is then a function of conserved energy, not prescribed; mode-scalar equilibrium is locally attracting under strict entropy concavity and full stoichiometric span on fixed charge, as previous family model, now no extra band/winding scalar chemical potentials. No claim that fast redistribution, quantum correlations, physical normalization, or finite-energy density are selected. No new full 768-mode trajectory or residence time; previous 085147Z three-state energy trajectories and event shares remain conditional on family closure. Need interval certify pivots and lift A4 irreps/coherences before extending equilibrium claim.

## E1-B: Constraint-preserving nonlinear composite pullback (R1-PAIR-MEMORY)
Independent route to manager's 1275-pair tangency problem. Do NOT assign independent canonical pair coordinates p_ij. On all 50 actual vertex eigenvectors, fixed golden winding k=9, hidden winding 18, define canonical classical complex a,b (50 and 8), omega=sqrt(lambda+clock1), Omega=sqrt((18,16)+clock2), B=R V diag(omega^-1/2), F=Q^T[(Ba)^2]/sqrt(N). This one-winding submanifold is closed under charge-conserving cubic/contact products. It is a declared positive-frequency classical truncation, not full NOV7 quantum or spatial gauge action. H=a*omega a+b*Omega b-Re[(b/sqrt(Omega))*F]+||F||²/4. Complete square in b gives positive lower bound because Omega>=4. Canonical equations i adot=omega a+J* (F/4-b/(2sqrt(Omega))), i bdot=Omega b-F/(2sqrt(Omega)), J=F'(a)=2 Q^T diag(Ba) B/sqrt(N). Exact derivative of p=a a^T is adot a^T+a adot^T, hence preserves every rank-one minor. This is true tangency, not free pair propagation. Eliminating b gives b(t)=exp(-i Omega t)b0+(i/2)Omega^-1/2 integral exp[-i Omega(t-u)]F(a(u))du; substitute in adot to obtain explicit nonlinear oscillatory retarded memory, initial b0 forcing retained. Energy and Q=||a||²+2||b||² exactly conserved by Hamiltonian symmetry. Hidden currents J_s=-Im sum_s conj(b)F/sqrt(Omega), ordinary count changes -2sum J_s. These currents are continuous amplitudes, not collision events.

Three preparations with identical E=1.9200923832358894 and Q=1, same ordinary pullback of first face and hidden P3 norm .25; phases +i,-i and real vector orthogonal to source. Integrate DOP853 to 300 model units. Final P3/P5: (.238299333,.00152083375),(.257877999,.00144038783),(.248881273,.00136396845); last-half means (.24404993,.00101428),(.24452412,.0009762),(.2521207,.00088193). Max energy/charge drift 2.65e-8/1.25e-8. Integrated abs currents differ substantially, P3 1.81314729,1.80865764,.25754189; P5 .00477715,.00519336,.00359574. Analytic directional-gradient check 2.67e-10; sampled current integral max error 8.13e-6. Pure parent a=0 is an exactly invariant classical manifold: J=F=0, b rotates with constant sector norm and no spontaneous creation. Fourth preparation confirms it. Therefore constraint-preserving classical mean field is not a universal spontaneous-decay mechanism; quantum vacuum/measurement/continuum must be independently derived. This preserves manager's pair composite constraint and gives actual nonlinear memory, but not the physical time or local gauge constraint. The finite trajectory is not a proof of absence of every attractor at infinite time, although the invariant pure-parent states explicitly rule out universal mixing across all energies and charges. No input temperature/flux.

## E2: Quantum weighted-dilation stress theorem and direct neutral Fock replay
For the explicit previous 085147Z full cochain canonical scale assignment, write H(a)=K_z+K_y+U+D_z+D_y+R with K_z,K_y=(canonical real momentum squares)/(2a³); U=a³ times hidden quadratic+cubic/contact quartic; D_z,D_y proportional to a times positive covariant gradient forms; R=a^-1 times nonnegative electric and compact Wilson terms. U is nonnegative by completing square in positive Hbits subspace. Under weighted amplitude scaling z->lambda z, y->lambda² y, U is degree4, D_z degree2, D_y degree4. The previous classical virial extended to canonical quantization: symmetrize W=(z·p_z+p_z·z)/2+2(y·p_y+p_y·y)/2, real coordinates. [W,H] via canonical relations yields Heisenberg derivative Wdot=2K_z+4K_y-4U-2D_z-4D_y, no polynomial ordering ambiguity. Local phase rotations and electric Gauss generators commute with dilation since each field charge generator is bilinear coordinate/momentum and gauge phases fixed. Thus in any stationary quantum state with the required operator domains and finite moments, VP=K_z+K_y-U-(D_z+D_y)/3+R/3 in expectation equals K_z/2+D_z/6+2D_y/3+R/3>=0. The same result follows without relying on unbounded W: exact unitary pullback z=a^-3/4 z0,y=a^-3/2 y0 and inverse momentum scaling maps H(a) on the common constraint domain to a^-3/2 K_z0+K_y0+U0+a^-1/2 D_z0+a^-2 D_y0+a^-1 R0. This family decreases in quadratic-form order with a. Therefore min-max discrete eigenvalues nonincreasing; at differentiable eigenbranches Hellmann–Feynman gives same positive pressure. For fixed positive density adiabatic stationary E would have to increase as a³, impossible. For arbitrary expanding states energy-work identity holds under unitary evolution, not necessarily stationary pressure inequality. Does not establish physical pressure: metric scale choice remains a postulate, actual null sectors and vacuum subtraction need independent handling; subtracted energies need not retain sign. No cosmological constant or quantum-gravity prediction.

Numerical replay of the quantum assertion on a small invariant-charge Galerkin model: one ordinary direction v=R[0]/||R[0]||, both source-aligned hidden directions, k=9/18. Native stiffness Lz=3.0973280265979852, Ly=.01022872513785791, source c=(.23899271,.04205189). Canonical complex three-coordinate Hamiltonian with the same weighted scaling, no dynamical gauge fields. Circular Fock occupation basis with charge n_z+−n_z−+2(n_3+−n_3−+n_5+−n_5−)=0. Build exact projected polynomial quadratic forms via raising/lowering into untruncated one/two-step target rows before compression, not products of prematurely truncated matrices. Four total-number cutoffs 8,12,16,20, dimensions 193,842,2633,6674; lowest three eigenstates at a=.7,1,1.4,2. At cutoff20 a=1 energies 10.01387806,13.58415685,17.19667502; w=P/rho .05905065,.13115160,.17282390. At a=2 energies 9.12755504,10.91253344,12.72118648; w=.03234322,.08158299,.11736666. Direct pressure and virial form agree max 2.03e-8 at cutoff20, finite difference derivative against dilation pressure max 4.25e-9. All 48 eigenstate/scale/cutoff observations printed. This is a reduced test, not full cochain ground-state solution; quantum Galerkin convergence is numerical, not certified error bounds. R1/L2 next derive metric scaling from actual common action, not from the unitary proof's chosen exponents. Earlier 124748Z homogeneous scaling bound remains separate.

## Register / next tests
E1-MODE-RANK, E1 owner D2/V1 checker, H1/J1 dependencies: interval certify every pivot amplitude, include A4 polarization and coherent dark blocks; compare exact quantum kinetic with same energy and detector. Closure: genuine native time/event/residence and independently reproduced occupancy without reset/thermal assumptions. R1-PAIR-MEMORY/J1 E1: run full 24 winding constrained pullback with rotor and pair tangent quantum correction, derive physical covariant canonical action and detector; closure common conserved-energy action with actual pair-memory and preparation dependence. E2-QUANTUM-STRESS owner E2 checker D2/L2/T1: derive scale variation from common metric and null treatment, independently verify weighted dilation on constrained common action; closure physical normalized stress, not an assumed a³. No qualifying independently reviewed breakthrough. Prior reports' inconsistent golden addendum blob not treated as verified; direct transcript consulted.

## Replay
REPLAY.b64 decodes to tar.gz, SHA256 4cce0caf018f3f81c45ef4b2f9be9ffa3da54e3db5a4e2ce4dd379bebeca80ca (7241 bytes). Extract; obtain pinned NOV7 as nov7.py from public Git; Python NumPy SciPy. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u quantum_virial.py nov7.py; python -u mode_rank.py nov7.py; python -u pullback.py nov7.py. Exact output text files included. mode_rank regenerates rank_witness.txt. Numerical basis rotations may affect individual sample states but not aggregate support tests; seed fixed. Run began 13:47:27 UTC; last new simulation finished ~13:54:19 UTC, about 6m52 wall including retrieval/coding, subsequent mathematical proof and checkpoint writing; active seconds/80% not independently metered, ten-minute active target not certified. Earlier streaming attempt did not execute; corrected; lexicographic rank run timed out and alternative completed. No idle padding.

BEGIN_PAYLOAD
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
AAA=
END_PAYLOAD
