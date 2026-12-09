# E1/E2 — coherent dark reservoir, A4-resolved recapture and autonomous conformal expansion
9 December 2026, 14:56 UTC. Conditional mathematics and local numerical tests; **not independently audited or a physical gate closure**. No RH work. No measured values, Delta, target insertion or fit used in calculations.

## Provenance and coordination
Original NOV7 blob `7f21bb5e0dc44ab0ba6a7b84106e344f8c092348` checked by git hash; recovered verbatim from the Dec9 excitation replay. Prior lane `20261209T125053Z/CHECKPOINT.md` blob `97d2c2f910ba6f1457777a19b95eb1d8358d5f71`, prior probe blob `5585dd1ec21712ff45a69098f1acf56d5ce98a7a`. Read manager assignment `133500Z/OPEN_PROBLEMS.md` blob `684fe61c3156e679f01bcf4f026477f2d08875a2`, manager `141134Z/REPORT.md` blob `a74f877dce6d9161d84ade62f80751c803f25d34`, entropy dynamics `143814Z/REPORT.md` blob `3151f25cb6fa6004f6a8a64b032840b9249bf625`. Sibling hidden selector latest compressed report identified but not decoded in this run. Read AGENTS `a45bff80c17a9ffcfe344ffd61366806e726226d`, openings of STATE `dd68baf057d534da9f1b36a4f01bb2ca747f2c00`, RESEARCH_STATE `3e308e61b16e9b270f3ad036d564d14143ebaafd`, PROGRAMME `fdc9292ae1d6697ffff10ac0149c028e0335814f` and relevant registry sections. Library search returned no relevant title match; recent Library listing yielded exact prior energy ZIP and Dec9 PDF/replay, materialized and inspected principal replay and collisions notes and PDF text. Seven Dec8 packages were inspected in prior checkpoint; not reread this cycle. Historical reconciliation, complete log/CI refresh, independent audit and physical normalization remain incomplete. E2 uses native NOV22 open-cube phase pattern from `research_archive/2026-11-22_urt_zpe_native_scale_phase/cert.py` blob `04264f9749aa2996fa8ab5bb297b85a190852d71`. Do not conflate sibling finite onsite Fock curvature with bulk stress. The Dec9 report's ion detector statistics do not identify hidden-sector channels; no empirical data used here.

## E1: actual symmetry conservation and coherent reservoir dark states
Use previous conditional Born two-body neutral parent/atom network with external 3+1 canonical kinetics, internal 24 windings, common unit cubic gains, unit box and fixed COM energy. Parent pair x=(s,t,k), atom pair y=(i,j,m), parent masses squared mu_s+2r²(1−cos(2theta−2pi k/24)), mu=(18,16); atom masses squared lambda_i+2r²(1−cos(theta−2pi m/24)). The native tensor T_s(i,c) = Q_s^T[(RU_i)(RU_c)] pointwise, R=C Plinear. The scattering map B_xy from atom to parent polarizations is (8/24) times the sum over c and intermediate polarizations of T_s(i,c)T_t(j,c)/(t−A_c(k−m)), with t the recoil invariant; coherent sum before square, real denominator on sampled quadrature. No claim complete multiparticle collision kernel.

The common proper tetrahedral group A4 acts on all five vertex sets by cyclic coordinate permutations and diagonal sign flips with determinant +1. It acts by face permutations on the icosahedron. The vertex Laplacians and bridges commute with these permutations: local constant/dipole projectors are equivariant, and identical rotation on each solid commutes with the L5 bridge. The shared whitened harmonic map is equivariant because whitening is functional calculus of the invariant Gram matrix. Face incidence and hidden projectors commute with face permutations; pointwise face multiplication is equivariant. Thus every internal-band contraction and scattering map intertwines the pair representations, independent of the scalar propagator and clock. This is a permutation argument, not an A5 assumption on the five-solid carrier. For irreps 1,1',1'',3 use D2 projector P0=(I+g1+g2+g3)/4, cyclic rotation c, ζ=e^(2pi i/3), P_j=P0(I+ζ^(−j)c+ζ^(−2j)c²)/3, P_3=I−P0. Hidden quartet restricts as 1+3 (character 4,0,1 on identity, double transpositions, 3-cycles). Hence every hidden pair has ranks (2,1,1,12), same across sector and winding. Numerical native permutation and intertwining check: residual 1.113e−14. Complex Gram imaginary part is antisymmetric and cancels against real propagator products; first attempt incorrectly required all imaginary entries zero, corrected without changing real squared amplitudes.

**Exact dark-subspace construction:** Native vertex K=D²+Cbridge has eigenvalue-6 eigenspace E6 consisting of cube xyz (dimension 1), octahedron diagonal trace-free quadratics (2), and icosahedron quadrupoles (5). This follows from each local graph spectrum and the constant/dipole-only bridge. The constants have bridge spectrum 0,5. The dipole bridge is diag(4,2,4,3−sqrt5,5−sqrt5)+L5, determinant at 6 = −132+54sqrt5 ≠0. The other local nondipole eigenspaces have no 6 except those listed. Cube xyz is orthogonal to all degree 1 and 2 harmonics by coordinate signs; the octa/ico even vectors are orthogonal to dipoles. Eglobal whitening is invertible on the eight harmonic coordinates, and the Iico and C maps are injective there. On the seven quadrupole coordinates the image is contained in the five degree-2 coordinates, and the five icosahedron quadrupoles have full rank (evaluate trace-free quadratics on the vertices, or use their positive Gram matrix). Thus rank(R|E6)=5 and ker(R|E6) has dimension exactly 3. Direct native SVD [1.31278492348 twice, .83777510426 thrice, <1.25e−15 thrice]; max dark cubic residual 1.77e−15. This null space is invariant under free clock propagation (scalar clock mass per band), under A4, and annihilates either argument of every T. An ordinary pair with either constituent in this kernel is dark to every retained two-vertex scattering channel, at all winds and angles. In all atom bands 31 polarizations reduce to 28 bright, so at each winding there are 31²−28²=177 dark pair directions, 4248 across 24 winds when all open. These are exact structurally dark states of this *restricted collision model*, not full interacting matter including other vertices, dispersion corrections and crossed channels. Uniform within-band remixing in the previous calculation silently includes an unproved mechanism that transfers dark to bright. No energy-conserving preparation of a unique distribution can be inferred from these vertices alone.

### Quantum jump maps and fixed algebra
At fixed E, radial shell density per polarization w_x=p_x E_x1 E_x2/E and w_y=p_y E_y1 E_y2/E. Differential phase-space rate constants f_yx=p_y/(16pi E E_x1 E_x2), r_xy=p_x/(16pi E E_y1 E_y2); f_yx w_x=r_xy w_y. At quadrature angle z, take jump J=B_xy^dagger (maps x→y) and its adjoint, rates f and r times angular measure. The block master equation has gain f J ρ_x J† into y and loss −f{J†J,ρ_x}/2 from x (and reciprocal gain/loss). Trace conserved, energy E times trace conserved, no imposed temperature/flux. This is a derived *conditional Markov closure*, not derived from original closed unitary time. Stationary density σ_x=w_x I_x/Z; termwise cancellation follows reciprocity. For block Hermitian X, the weighted negative generator form is sum over unordered channel pairs and angles of f w_x/Z tr[(X_y J−J X_x)†(X_y J−J X_x)] (expand and cycle traces). Thus the fixed observable algebra is exactly the intersection of the intertwiners for forward/adjoint jumps on the block-diagonal model (almost-everywhere angles). It contains all common symmetry actions and all dark subspace operators. A dark pure atom state is stationary; bright states cannot populate it, so no global unique attractor. A4 irreducible-sector weights are separately conserved, including representation coherences permitted by this algebra. No proof of full bright multiplicity algebra/relaxation; this is the next calculation.

### Executed A4-resolved elapsed-time and event kernel
Project B onto irrep BEFORE squaring, angular mean Q_j=tr(P_H,j B P_V,j B†). With uniform remix **only within irrep** (still a separate assumption), F_yx=f_yx Q_j/rank(P_H,j), inverse R_xy=r_xy Q_j/rank(P_V,j), detailed balance against D_x=w_x rank(P_H,j), D_y=w_y rank(P_V,j). Evolve h'=-a h+Rv, v'=Fh-bv; a=colsum F,b=colsum R. Probability, sector and shell energy conserved. Parent conditional time occupancy uses D_H, collision occupancy uses D_H a; reservoir fraction=sum v and parent residence=1/a. Native bright restriction drops exact E6 null and recalculates degeneracy, propagators unchanged. Parent ranks independent of s,t,k; hence p5(time)>1/2 in each A4 microcanonical mixture, by prior DOS mass ordering inequality (not a new proof of that inequality). Each of 4 irreps at 2 energies, full and bright restricted, has one numerical communicating population component after relative 1e−20 noise cut. 3 starts per component (33,55,ordinary reservoir) converge after 25 gap-times, TV under 3e−9. Full and bright calculations 32/64 Gauss-Legendre quadratures, maximum normalized discrepancy 3.245e−12; 16/32 higher-energy control had failed 1e−7 tolerance, refined without loosening. Reversibility max residual 2.542e−21. First E=9.903332390751846, p5 conditional time .52857225843, collision fractions in irreps 1,1',1'',3 = .07854023649,.07506716096,.07506716096,.18018220507. Second E=11.318450197287852, time .51025157063, event .06840488607,.06727974506,.06727974506,.16540016290. Bright restriction leaves event fractions unchanged (parent rates unchanged); changes parent vs reservoir residence fraction. For first E, trivial irrep parent time fraction .04884539528 full → .05594914564 bright; for 3 irrep .03432318387→.04243630046. Absolute times conditional on assumed normalization; graph connectivity and numerical eigenvalues not interval certified. Correlation-sensitive fully quantum maps written above but not numerically evolved across all polarizations. No derived preparation energy, remixing, clock or transfer amplitude.

## E2: closed canonical dynamical scale and phase source
Rotate to oldest ready problem per manager. Entropy Dynamics already derived the conditional closed conformal budget and prescribed scale steps. This run constructs an explicit Hamiltonian with internal phase and scale **both dynamical** rather than prescribing phase or scale, as a conditional conformal gauge+scalar extension of the native NOV22 link pattern. On open cube oriented links e=(i,j), incidence B (source+, target−), plaquette curl C with CB^T=0, link phases A, electric E, complex scalar q and canonical p (two real pairs per site). Let U_e=e^(i A_e), H_c=1/2 sum E_e²+sum_f(1−cos(CA)_f)+1/2 sum |p|²+1/2 sum |q_i−U_e q_j|². All positive. Set H=P_a²/(2I_a)+H_c/a, a>0. Unit scale inertia and stripped link/scalar coefficients are explicit modeling assumptions, not native physical constants. Phase A initially the actual native pattern f*(z,x,y) in x,y,z directions, f=π s−theta; afterward every link evolves, no prescribed phase increment. Hamilton equations a'=P_a/I_a, P_a'=H_c/a², A'=E/a, E'=−[C^T sin CA+Im(q_i* U_e q_j)]/a, q'=p/a, p'=−L(A)q/a. Gauge transformation q,p→exp(iλ)q,p, A→A+B^T λ is exact; G=Im(q* p)+B E conserved (current cancellation). {H_c,H}=0 exactly even while field and phase exchange energy; H conserved. With initially P_a=0 and H_c>0 the scale accelerates; P_a²/(2I_a)=H_c(1/a0−1/a). No claim GR scale kinetic term; this is a reciprocal mechanical scale candidate. Under a→isotropic metric with V=V0 a³, field energy H_c/a, rho=H_c/(V0 a⁴), field pressure −∂(H_c/a)/∂V=rho/3, exact d(H_c/a)/dt=−p dV/dt, transferred to the scale coordinate. Constant density instead requires H_c'=4 (a'/a)H_c and field injection power Q=4 (a'/a) rho per physical volume; positive closed phase conversion cannot supply it. Need distinct nonconformal energy storage or external work, not carrier count by fiat.

Anisotropic instantaneous Hamiltonian extension with axes a_i, V=a_x a_y a_z, a=V^(1/3): electric energy each link ∝a_i²/V; magnetic plaquette energy ∝a_normal²/V; scalar kinetic ∝1/a; directional scalar gradient ∝a/a_i². Write E_e,i,E_b,i,K_s,G_s,i for energy totals along corresponding direction (magnetic normal). Then p_i V=E_e+E_b−2(E_e,i+E_b,i)+K_s/3−G_s/3+2G_s,i. Hence sum_i p_i=H_field/V=rho even when instantaneous pressures anisotropic. No isotropy assumption needed for trace; full cosmological stress identification requires a native metric variation and curvature/improvement for a conformal scalar. Numerical anisotropic directional finite differences verify this Hamiltonian derivative, not a measured stress tensor. This construction differs from discrete oscillator vacuum energy Tr sqrt L; it does not derive that state's occupation or scale inertia.

18 DOP853 integrations at n=2,3,4, three inequivalent starts (uniform real q, localized q and p, complex phase q plus divergence-free electric field) and 2 tolerances. Initial scale 1, scale momentum 0, unit inertia; unit fields selected for diagnostics, no physical calibration. Gauge covariance and anisotropic pressure derivatives checked for each, exact CB^T=0. Fine-tolerance maxima total energy rel ~1.59e−10, conformal energy rel ~1.21e−10, Gauss abs ~2.32e−12. Density law verified against actual evolving A,q,E,a; final scales range 11.97–95.15. Initial attempt failed due to abs(tuple) diagnostic, fixed to np.abs. No empirical data or lab claim. Coordinate with Entropy Dynamics: closed conformal radiation candidate has rho∝a^-4, agrees at shared scaling; not evidence for physical dark energy, birth law or GR dynamics. A source must be obtained from the native joint action, including physical stress and scale inertia.

## Manager register and next tests
E1-DARK (owner Energy Exchange, checker Independent Audit): exact E6 rank proof above plus SVD replay; test full native charged/spatial crossed interactions on ker R and the bright multiplicity algebra. Need common NOV7 finite-coupling/clock/polarization convention and all open production/annihilation vertices. Closure: demonstrate dark/bright interconversion from named native vertex with conserved charges and quantify fixed algebra, occupation/time/event differences across three initial coherent preparations; do not assume mixing. E1 parent problem remains open. E2-SCALE (owner Energy Exchange, checker Independent Audit, coordinate Entropy Dynamics and Continuum Metric): derive scale kinetic/coframe and field stress from the same native action; test nonconformal energy source with full conservation, initial-state-independent pressure/density prediction. Closure: conserved physically identified stress tensor and independently normalized expansion/abundance output. Current construction has no physical gate closure, independent audit or fresh CI; no user notification warranted. No original files, RH archives, shared workflow or schedules changed.

## Reproduce
Bundle contains `probe.py` (prior exact probe), `symmetry.py`, `symmetry_results.txt`, `bright_results.txt`, `scale.py`, `scale_results.txt`. Fetch original NOV7 model via `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`. Requires Python, NumPy, SciPy, mpmath, git. Run `OPENBLAS_NUM_THREADS=1 python -u symmetry.py nov7.py probe.py`, same with trailing `bright`, and `OPENBLAS_NUM_THREADS=1 python -u scale.py`. All final programmed assertions locally passed. Floating last digits may vary by BLAS. Exact local stdout included. Original prior probe is reused, only geometry/kinematics prefix executed. No target terms evaluated by that prefix.

Payload gzip SHA256 ae2121c21714f67c5ca2f6c7b8e5c3f50b75775469adfce76cde88f0af5d66d7. Extract between BEGIN_PAYLOAD and END_PAYLOAD and base64 -d > code.tgz; tar xzf code.tgz.
BEGIN_PAYLOAD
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
nAJ3Y9C0iveMS9CR0WYdLkPaa2qUa2GTVYJM3nxDEQocwgKFR+RYRTMbnNDloGC4K5HOqDFZgEI4ssgmkBTg5EA3sbH++vFp2urd
g/BChBrIOhespn0RDT3EGMhSktv9Kf24Ewe8r+E16hBqTa6BMRj20No0dLJDxPRyZo9Du8EI18bU+h0SQUXNTYkwdlKe/SI6DZ6E
3wh/F86qgBu7iC/FUqaCs4kh4Uh0zH4qQU1Z4rjxDPN2v/gkfUJ+rcEnLSFu3G3w6VMNY1ipCZ8QvHCcki8KczFWCh7mAc1EONPO
sfpswhslKmQzZTSrMciONvpakdlS7nCRNJw5wO5Ys8caaN1Cw5X0CSoLJxTsXVhaMVAsgSYU3EabWN0Ca95AOgqW7bU6VktMwL9m
DmZa/gh5X5IbsbJptJql2VgWoaOI0OJ/2zujFAZhIIhepSeQmGyi3v9inYkpii1+lX6U974KxVJGs7sTsquuUp0vwe0MLjseZSpa
4+7X1j2SOY17x6kY9GM5+x5Tu5VTN9lzhA45pYeyTq0jchZl/XB96n3e0tooPsOnNcNOPzlXv4y9YrNK/pSqvP3WWyLrfwh6SuwO
nlua9D/cteNjv/r42Oo0h52Q/7U7SX3WNCWPnrKhizxsUJ70VMpXujaXIdonOa/jDLZWniqa6rnNXdCmMiD6IPisMNBtfb4u9/Br
L5rPssc2X/TMuiPNaay0HG5zXN70dKdw6GrnIhe6v9XTca7e6yldZs+tPwTV8tdDu2+C9grKoa74dQYyNG10Pioa17I4APdBFMue
xvUba3FVufgLtzp/Skffl5TxXAAAAAAAAAAAAAAAAAAAAAAAAHDmCSiNSx0AyAAA
END_PAYLOAD
