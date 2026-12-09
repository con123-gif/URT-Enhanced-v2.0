# H1-R4 — Crossed vacuum production and a stable polarized reset semigroup
9 December 2026, 18:38 UTC. Conditional new construction for Exact Certification and Research Manager review. No physical gate closure.

## Provenance and scope
Native NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd, both verified locally. Geometry prefix only, removing Delta/eta definitions. Consulted STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f, registry relevant opening, allocation 684fe61c3156e679f01bcf4f026477f2d08875a2, latest manager 181751Z 76becf5adf48eeb9f25c97cca2bc205cee425472, H1 163917Z and H2 173644Z 885df17d9c64671b808c8bcf0c2683efee0a3e9e, V1 180520Z. Read prior public checkpoints, rematerialized and read principal report openings of all seven Dec8 packages, hidden exchange report and Dec9 excitation/clock baseline and collisions README. Full historical reconciliation incomplete; private title search missed prior lane ZIPs.

Conditional canonical real-time quantization with unit mass/hbar, equal stripped weak gain g, bosonic particles/antiparticles and explicit new repeated vacuum bath interface. Not the literal positive Euclidean finite-step transfer, original Delta-weighted action, physical clock, or a self-powered reservoir. All 24 windings, eight hidden coordinates and A4 multiplicities retained. Native vertex K and R=C Plinear determine tensors. Eight active-band full dimensions sum to 31; portal-active ranks sum to **28**, not 31 as earlier H1/H2 text stated (5,3,3,5,3,3,3,3). 22 of 50 total directions dark. Prior exact Gram identity reproduced numerically, so no implication that earlier weighted-Gram calculations are invalid; checker should audit metadata. No measured or target input.

## 1. Crossed connected channel
Let z_i=(a_i+b_i^dagger)/sqrt(w_i), y_a=(c_a+d_a^dagger)/sqrt(h_a), opposite-charge momenta conjugate. V=-g/2 sum[y_a^* T_aij z_i z_j + conjugate], with Fourier vertex 1/sqrt(24), T_aij=sum_f Q_fa (R U_i)_f (R U_j)_f. Positive parent can decay to two positive daughters. Also c^dagger b^dagger b^dagger creates a parent and two negative daughters; an existing parent gives Bose stimulation. Other vacuum creation d^dagger a^dagger a^dagger leaves the external parent a spectator. All terms conserve charge; vacuum subtraction cancels disconnected spectator creation.

For each ordered group define B_j=G_ij/(2*24*h_s*w_i*w_j), G_ij=T_ij T_ij^T restricted to quartet s, d_j=w_i+w_j (daughter windings k,t-k), h_s^2=mu_s+2r^2(1-cos(2theta-2pi*t/24)), mu=(18,16), w_i^2=lambda_i+2r^2(1-cos(theta-2pi*k/24)). Factor 1/2 is ordered-pair Bose normalization. For normalized polarization v the connected order-g^2 signed hidden count change (parent minus vacuum minus initial count) is

    sum_j v^T B_j v [F_tau(d_j+h_s)-F_tau(d_j-h_s)], 
    F_tau(x)=4 sin^2(x tau/2)/x^2, continuous at zero.

Connected diagonal energy correction off resonance is -g^2 sum_j v^T B_j v [1/(d_j-h_s)+1/(d_j+h_s)]. No resonant denominator treated as eigenvalue shift. Six-mode Fock enumeration independently verifies signs, normalization and cancellation. A 167-state independent finite cubic unitary verifies time coefficient, error quartering on gain halving at tau=.7. This is a count/energy perturbation, not an eight-state stochastic map. Vertex-only quartic contact commutes with hidden count and cannot contribute to its change at this order from a product number state. No claim that finite-g contact, pair annihilation, higher particle sectors or further counterrotating corrections vanish. P5 pair annihilation not included in reset semigroup, requires two-parent states and an additional collision kernel.

## 2. Conditional CPTP construction and attraction
Fresh daughter vacuum per collision, duration T exponentially distributed at externally specified kappa>0, then discard/export daughters. E F_T(x)/E T=2 kappa/(kappa^2+x^2). Secularize between distinct signed parent frequencies retaining A4 degenerate quartet coherences. Define

    L=sum_j B_j 2kappa/(kappa^2+(d_j-h)^2)
    U=sum_j B_j 2kappa/(kappa^2+(d_j+h)^2)
    D=L-U

Both PSD; every term in D has positive scalar weight for d,h,kappa>0. V1's exact full Gram identity (eigenvalues 1 for P5 and 3+6sqrt(5)/5 for P3, four each), independently numerically reconstructed here, gives D>0 at every positive kappa and every winding. Each real A4 quartet is 1+3; the invariant symmetric matrices are scalar on these multiplicity-one blocks, simultaneously diagonalizable without artificial polarization remixing. Dispersive shift -sum B_j [(d-h)/(kappa^2+(d-h)^2)+(d+h)/(kappa^2+(d+h)^2)] commutes with rates. Secular and refresh assumptions explicit.

Construct phase-covariant Lindblad generator with jumps sqrt(g^2 l_i)c_i and sqrt(g^2 u_i)c_i^dagger, independent conjugate antiparticle copy. l_i>u_i>0. Exact unique normal stationary state per mode is geometric p_m=(1-u_i/l_i)(u_i/l_i)^m. Thermal-attenuator Weyl characteristic solution chi_t(x)=chi_0(exp(-g^2 D t/2)x) exp[-(1/2+u_i/(l_i-u_i))(1-exp(-g^2 D t))|x|^2] up to commuting phase rotation. Thus convergence of characteristic functions independent of initial state. Finite covariance satisfies dn/d(g^2 t)=-(Dn+nD)/2+U with exact exponential relaxation to Dn+nD=2U. Product over winding/sector/multiplicity. Conditional CPTP oscillator channel, not derived eight-state selector. No rigorous unbounded collision weak-limit convergence or finite-g continuum claim.

At stationarity loss/gain event rates equal but both export daughter energy. Switching work per canonical unit time must equal g^2 sum_j d_j [ell_j tr(B_j n)+u_j tr(B_j(n+I))] at this order because mean free hidden energy stationary; antiparticle copy doubles power. Here ell_j and u_j are the scalar duration kernels in L,U. Vacuum refresh is not an energy source absent switching work; total charge including exported particles conserved but hidden number is not. Energy-conserving long-collision vacuum limit at fixed d,h>0 has no crossed d+h resonant gain. Do not claim self-power.

## 3. Results
Seven exponential rates 1/24,1/8,1/2,1,2,8,24, 48 quartet blocks each; 10 fixed-duration controls .25 to 96. All positive gaps in these runs. Sensitivity controls in canonical units, not fitted.

At kappa=1/24: N3=.0355684967768, N5=.0374673726694; tagged positive-parent time constituent share .5129996117454, event fraction .1387124026646, exported energy share .1394369730687, gap/g^2 .0273683470502, switching power/g^2 .1256852715048 (positive-parent branch). Across seven rates, P5 time shares .49750–.53482, event shares .13857–.13910, power shares .13944–.14638. Deterministic-duration time shares .47609–.54814. Positive-branch mean particle counts span .073 to 1341, high rates need very small g and omitted multiparticle interactions become important. Lyapunov residuals <5e-17, commutators <2e-15; three distinct PSD covariance starts at each rate converge within the derived exponential bound. Time occupancy of a uniformly tagged positive hidden quantum in stationary number measure, not conditional single-particle-state probability. Event count/power distinct. Reference 6.196027670655383e-6 computed only after predictions; none matches it. No fitted gain or clock rate.

Initial portal-rank assertion failed owing to inherited metadata conflation; corrected to actual 28. Initial finite-Fock asymptotic test at tau=1 near-cancellation (error ratio 3.04 then ~3.76 then ~4); changed independent time to .7, unchanged convergence threshold, all final assertions passed; failed stdout retained in private checkpoint. No independent CI or manager replay. Canonical quantization, equal stripped gains, reset, weak/secular approximations and missing full nonlinear pair channel limit scope.

## 4. Manager register
H1-R5 owner Hidden Selector, checker Exact Certification; coordinate E1/J1. Inputs actual crossed Gram, H1 pair-annihilation certificate, E1 neutral microcanonical counting, J1/R1 positive finite-step gap. Next executable test: derive energy-conserving emission/recapture in finite dynamically evolving reservoir with positive and negative pairs, replace vacuum refresh by unitary energy-bearing interface and test exact energy balance without external switching. Keep crossed virtual channel in Hamiltonian, not as gain from zero-temperature reservoir. Closure: independently justified reservoir and physical clock, exact charge/energy budget, stationary or stable full-state population from varied preparations and blind time/event prediction. H2 next ready: J1/G1 two-site finite-step interface and V1 dense-graph coherent gap; audit rank metadata for both. No gate closure, RH work, original-source or schedule changes.

## Replay
REPLAY.b64 commit 168472fb06d9b093e937b2e99a24f601a03e8584, blob d9c4a4f732c30acdf8f037f7b05ef96ec744f9a5; exact readback verified, 9112 characters, FNV-1a64 30908fef95e226d9.
    base64 -d REPLAY.b64 > replay.tgz
    echo '2d1ece06254767e7ceb63246690de78eb5c36007dbcac7b14cccc33144f70413  replay.tgz' | sha256sum -c -
    tar xzf replay.tgz
    sha256sum -c SHA256SUMS
    git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
    OPENBLAS_NUM_THREADS=1 python selector.py nov7.py > rerun.txt

Python NumPy/SciPy/mpmath. Exact executed selector.py SHA256 16524bbc78532f7a3da260abbcf1a30882887d0d4ae7728ec89229f705d828bf; results.txt cf7e609045c600c4a3560c7289c4faa8382905bd48b3a1f341beb5f0d024f368. Last digits may vary. Private checkpoint saved; no private inputs or metadata in public replay.
