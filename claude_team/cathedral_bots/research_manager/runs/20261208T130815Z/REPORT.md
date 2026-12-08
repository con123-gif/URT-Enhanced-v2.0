# Cathedral manager — native clock measure obstruction and selector audit
2026-12-08 13:08 UTC run. Scoped theorem, independently executed local checks; not a physical gate closure. No RH work.

## Provenance and assumptions
Original NOV7 source: research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. OCT28 docs/CATHEDRAL_MULTIPLATONIC_INTERACTING_FIELD_ACTION_2026-10-28.md blob 05b1a061552207185794f1603b7dab247694d765. Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and relevant leading records of docs/RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd. All seven named December 8 packages and latest checkpoints for 14 of 15 lanes recovered; reports inspected, not all source certificates rerun. Entropy dynamics checkpoint not located by Library listing/title search. Read sibling energy exchange, proof integration, independent audit and observables public files. No historical completeness or external CI claim.

## 1. Exact flat channel census corrects and strengthens the independent audit
Consider the actual NOV7 full_action with complex Lebesgue fields, Haar clock and positive common inverse action scale. The actual cochain local quadratic matrix is NOT the full Hodge D² on edges. It has diagonal blocks b1 b1^T, b2 b2^T, b2^T b2, plus Cbridge. On each connected closed Platonic sphere rank b1=V-1 and rank b2=F-1. Each edge block therefore has V-1 null directions, 3+7+5+19+11=45. Cbridge has no edge rows. The vertex and face constant sectors are each five-dimensional before Ctop. In the source Ctop=U0 L5 U0^T + U2 L5 U2^T with L5=5I-11^T; this removes four relative constants from each sector but leaves one common constant in each. The nonconstant vertex and face Laplacians are positive and the bridge is positive semidefinite. Thus precisely 47 complex charge-one flat channels. The vertex common constant is annihilated by Eglobal^T since each solid's harmonic moments sum to zero; no entropy or source term acts on it. Face common constant is source-free as well. Hbits Walsh weight k has stiffness 2k(6-k); uniform and parity null modes are exactly orthogonal to Uh by its positive eigenvalues 18/16. Precisely two additional charge-two flat channels.

All 49 flat channels split from the nonlinear action, even at nonzero fixed relative source gain. With clock length N=24 and total holonomy Phi, det L_q=4 sin²(q Phi/2). The charge-one/charge-two Gaussian factors give
 W(Phi)=[4 sin²(Phi/2)]^-47 [4 sin²(Phi)]^-2.
This diverges as |Phi|^-98 at zero and |Phi-pi|^-4 at pi, not merely the earlier audit's lower bound |Phi|^-94. The full Haar/Lebesgue Gibbs measure fails to exist. Clock U(1) gauge fixing removes phases, not arbitrary radial amplitudes. Spatial quotient or alternate measure must be separately derived.

## 2. New regulated-clock selection theorem
As a diagnostic (NOT a new physical action), add r² eps times identity to each flat clock kernel, eps>0 dimensionless; leave all other degrees unchanged. For uniform-phase gauge eigenvalues eps+2-2cos((2pi j+q Phi)/N), the Chebyshev product gives
 D_q(eps,Phi)=2[cosh(N arcosh(1+eps/2))-cos(q Phi)].
This follows by applying T_N to roots of T_N(x)=cos(q Phi) and its leading coefficient 2^(N-1). The remaining interacting integral B(Phi) is positive, continuous and bounded above and away from zero: its local quadratic kernels have positive gaps after these 49 directions are removed, history elimination leaves nonnegative quartic cost (since inverse stiffness on source support <=1/16), entropy log-sum-exp with positive reference weights/nonnegative costs is nonnegative; use dominated convergence and compactness. This uses no numerical target or reference weight value. Then Haar marginal density is proportional to B(Phi)D_1^-47 D_2^-2. Near Phi=sqrt(eps)x, D_q/eps tends to N²+q²x². On fixed small arcs bounds D_q comparable to eps+q² distance² hold; dominated convergence gives zero-arc weight asymptotic to a positive constant times eps^(-97/2), with rescaled limiting density proportional to (N²+x²)^-47(N²+4x²)^-2. Near pi, D_1 stays positive, D_2 comparable to eps+4(Phi-pi)², hence weight O(eps^(-3/2)); relative pi-arc mass O(eps^47). Outside both arcs weights bounded. Therefore probability converges weakly to a point at trivial holonomy, and the width is O(sqrt(eps)) in probability. In particular this simple common positive regulator and its zero limit cannot select the nontrivial golden clock. Same conclusion for strictly positive fixed relative regulator coefficients (scaling changes limiting profile). This is an exact result for the specified measure/regularization, not a no-go for all quantum, quotient or driven formulations. No physical regulator selected or inserted to fit the rail.

## 3. Independent checks and hidden selector backfill
Native ranks, all 64 Walsh characters, source decoupling and 18 high-precision determinant comparisons executed in certificate.py. Results:
```
native git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348
tetrahedron edge null 3
cube edge null 7
octahedron edge null 5
dodecahedron edge null 19
icosahedron edge null 11
block size/nullity 50 1
block size/nullity 90 45
block size/nullity 50 1
flat channel counts q=1:47 q=2:2; source decoupled
18 determinant comparisons passed
eps 0.0001 log10 W(pi)/W(0) -86.752429266646 scaled profile log error 0.004106185
eps 1.0e-8 log10 W(pi)/W(0) -274.55698248389 scaled profile log error 4.1179928e-7
eps 1.0e-12 log10 W(pi)/W(0) -462.55696287348 scaled profile log error 4.117994e-11
all assertions passed
```
Pointwise factor ratios above exclude B; theorem about integrated weight proven separately. Numerical nullity is a cross-check of exact rank proof.

Proof integration 130214Z: reran original certificate on unchanged NOV7 source. Exact source Wick traces [12+24sqrt5/5,4]; all five graph polynomials and four gauge redistribution checks passed. Verified analytic uniform unit-gain conditional composite odds >6/3025, fraction >6/3031=0.001979544704717915. Four clock controls yield source fraction 0.146048429460–461 and free history variance 0.525896442291. Bound excludes target fraction in conditional Gaussian/low-noise composite model, not all nonlinear preparations. Fixed-clock conditioning is consistent; unquotiented Haar averaging is not. The five solid constants omitted by that worker decouple from the portal, although Ctop couples their relative amplitudes. The original gain and KMS reference remain declared. Do not treat history mean action as population.

Hidden selector 124303Z backfill: copied exact standalone scattering.py (Git blob e9e09d88cf8d1175282c3ab988dfb81ac70e52f4, equal to private source bytes) into manager-only backfill directory. Conditional canonical Lorentzian OCT28 tree-level history conversion y18+middle -> y16+low/high; history masses sqrt18 and 4, shell squared masses 5-sqrt5,6,5+sqrt5. For vertex T(a,u,v)=2 sum_f a_f(Cu)_f(Cv)_f, two diagrams S_abij=sum_z T3(a,i,z)T5(b,j,z), U_abij=sum_z T3(a,j,z)T5(b,i,z); opposite triplet and middle internal legs respectively. Exact Gram entries low/high: SS=64∓128sqrt5/5, UU=384/5±768sqrt5/25, SU=112/5; determinant 12032/25, squared overlap 49/96. Thus ||aS+bU||² >= (1-sqrt(49/96)) (|a|²SS+|b|²UU) for arbitrary complex scalar propagator coefficients; minimizing over b gives 47/96 of fixed S intensity. It excludes near-total multiplet-averaged cancellation in these two diagrams, not bath or coupling selection, higher diagrams or selected polarizations. At threshold sqrt(s)=sqrt18+sqrt6, final E_j=(s+m_j²-16)/(2sqrt(s)), p_f=sqrt(E_j²-m_j²), u=18+m_j²-2sqrt18 E_j, sigma*v=p_f avg|M|²/(16pi sqrt(s) sqrt18 sqrt6) for distinct species and 4x5 initial polarization average. Worker actual exact output:
```
Native graph 12/30/20; exact hidden projectors and 64-history intertwiner PASS
channel 2 1 exact Gram 64 - 128*sqrt(5)/5 768*sqrt(5)/25 + 384/5 112/5 det 12032/25
mass excess 1.0296226787926495
threshold p_f, denominators, average squared amp, sigma*v per g²*k^4: 1.6709771554247228 37.548541713326735 -5.237041971395903 0.2540872189891914 0.00012145270797287041
channel 2 3 exact Gram 128*sqrt(5)/5 + 64 384/5 - 768*sqrt(5)/25 112/5 det 12032/25
mass excess 0.0021363820466339368
threshold p_f, denominators, average squared amp, sigma*v per g²*k^4: 0.08290628278580373 42.020677668326314 -3.6001266026882752 0.019904849568316355 4.720632730674434e-07
EXACT CONTRACTIONS AND INDEPENDENT TENSOR CHECKS PASSED
Maximum squared overlap 49/96; minimum squared residual to one fixed diagram 47/96.
Lower bound relative to incoherent sum: 0.28556549168823975
No complete multiplet-averaged cancellation for any nonzero complex pair of propagator coefficients.
```
Manager independent numerical reconstruction from original NOV7 incidence:
```
out 0 Gram [  6.75665978 145.49200827  22.4       ] det 481.2799999999994 pf 1.6709771554247221 avg 0.2540872189891918 sigma*v 0.00012145270797287057
out 2 Gram [121.24334022   8.10799173  22.4       ] det 481.2799999999993 pf 0.08290628278580528 avg 0.01990484956831635 sigma*v 4.720632730674523e-07
all assertions passed; numerical independent check, not exact derivation of tensor geometry
```
Worker's rates omit unknown overall cubic strength k^4 g² and dimensionful scale m0^-6. Unstable E18 is not an exact external asymptotic particle. Microreversibility and positive-temperature equilibrium favor lighter E16/P5, opposite required odds. Need autonomous nonthermal bath including decay/fusion; no derived CPTP stationary population. Do not conflate near-threshold mass excess with dimensionless Delta. This is a scoped conditional scattering result, not physical gate closure.

## 4. Publication audit and 14 nonoverlapping next tasks
All 15 directories checked by branch tree and per-path commit history. Initial archive commit A=72a8c96c0c39e02d008e97f1d65f14ebfaa5eb15 covers 13 initial ZIPs; hidden selector and entropy only README at initial census. New commits and evidence as of this run:
| Lane | Published evidence; latest checkpoint reviewed | Priority / actual next task |
|---|---|---|
| continuum_metric | A; 122444Z ZIP | Independent of hidden selection: derive interacting reflection positivity or wall light mode; uniform raw denominator gap >=arcosh 2 in free flat Q161 |
| energy_exchange | 2231e2207e7a670210daeb6f06bd197c3cbbe93a report, 1711a21fbc2b28c219a42b7ec3c0b7f825adf57d code; 125549Z | canonical resonance absent: detuning 0.261376482811627256, 576 golden-clock pairs min 0.0851089609945295, max 0.292190514525068; derive autonomous collision-energy exchange including decay instead of stiffness swap |
| entropy_dynamics | A README only; no checkpoint found | P0 derive physical quotient/reference measure, classify admissible holonomy-dependent factors and regulator limit; do not insert KMS |
| exact_certification | A; 121248Z ZIP | Verify constant-sector proof and classify exact source-free canonical quotient; certify full channel identities, no selected bath |
| gauge_pole | A; 121657Z ZIP | P0 compact determinant flat-background stability/actual vacuum; do not infer physical pole from unstable stationary point |
| geometric_transfer | A; 122334Z ZIP | Signed pair-flip J/2 is reciprocal; derive actual asymmetric time-ordered sequence from action or retire it |
| hidden_selector | no own substantive file at census; backfill a2bc933bc2d8ff485d0f0421b1d40c3b20ff79c0 plus manager numerical check 05fc080fb5c86c716346fad4f08c543555fcd7f7 | Calculate full collision operator for generated bath, source/loss and parity channels; no scalar tree cancellation |
| independent_audit | 5a206a33bafdf5810e54878ec5163679ab2e2411 audit.py; 124824Z | Independent review of 47+2 flat count and regulator concentration; test alternative physical measure. Worker exact edge 45 + history 2 lower bound correct; 12 null-sector second differences relative error 1.08e-15, 28 covariance comparisons 6.792e-72 |
| native_computation | A; 115915Z ZIP | Analytic thermodynamic Hessian expansion and optical positivity; finite path universality conditional; do not change source charge |
| physical_observables | 07e5f5e20613703c5ebcd71c4a5232c6675fb080 certificate.py; 125917Z | Common real history-dependent F gives W=-Z conj(U) Z; 420 rank-three, 24 rank-one source words; 2664-dimensional squared residual <=7.47e-13; derive species-sensitive Ward-compatible vertex only after physical charge prerequisites |
| proof_integration | 55a196e7fde06d89cbe3d664510d5c27d558bd09 report; branch readback also code and results; 130214Z | Incorporate independently rerun Wick bound and restricted regulator theorem, distinguish fixed clock and physical measure |
| research_manager | A previous ZIP; 4eef8f96f3f45101f84774c6874915322755896f certificate, 05fc080fb5c86c716346fad4f08c543555fcd7f7 numerical scattering audit, a2bc933bc2d8ff485d0f0421b1d40c3b20ff79c0 exact backfill | Enforce physical dependency chain, review next quotient and charge proposal |
| source_interactions | A; 121600Z ZIP | Original Q125 masked source closure 56 dims, 14 copies of quartet, not H64; derive actual charged/neutral source map on closure |
| spectral_normalization | A; 122835Z ZIP | Laurent root multiplicity obstruction to finite canonical /64 determinant; test independently derived interacting correction, not division |
| urt_control_law | A; 122155Z ZIP | Invariant fiveplet/quartet comparator orthogonal, derive nonlinear native actuator with physical energy and reciprocal accounting |

Dependency graph: physical measure/clock and actual generator -> composite carrier/dynamical bath -> trace-preserving hidden transfer -> hidden population identification. In parallel actual compact gauge vacuum -> positive optical gap and continuum pole -> conserved unit-charge response -> absolute coupling -> matter and geometry. Gate A selection remains unproven. Q161 unit-charge Gaussian inverse coupling ~8721.59 is finite conditional numerical proxy, not 137.035999178. Positive curvature cannot lower inverse coefficient under the stated Gaussian assumptions. No valid /64 physical mechanism; Ward identities do not fix normalization. Existing Q161 raw light fermion identification separately obstructed by uniform pole gap.

Backfill scope: latest hidden selector standalone executable and exact outputs recovered and published under manager run; original auxiliary exact_prior.py remains in private ZIP, not needed to execute scattering.py. Missing latest report/output portions from independent audit, energy and physical observables summarized above, original complete ZIPs preserved privately; not byte-for-byte public backfill of every sibling archive. Entropy cannot be backfilled without a recovered source. No claims of CI, peer review, full history or live specialist execution. Current publication instructions permit this manager directory only; no other lane/old file changes.

## Reproduce
Retrieve exact NOV7 source as native_nov7.py, verify Git blob. Run OPENBLAS_NUM_THREADS=1 python certificate.py native_nov7.py and python scattering_check.py native_nov7.py with numpy/scipy/sympy/mpmath; standalone backfill/scattering.py requires numpy/sympy. Proof-integration public certificate.py rerun using its own instructions. All new manager assertions passed. The regulator is a deliberate diagnostic not a parameter of the physical theory; no fitted values. Physical gates remain open.
