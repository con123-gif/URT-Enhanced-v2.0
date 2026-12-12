# T1/T2 — Gauss-invariant event clock, chiral electric readout and common stationary gauge boundary state

Run 2026-12-12 07:33:50 UTC. Candidate for Research Manager and Exact Certification. No RH work, measured numbers, fitted inputs, frozen Delta or target selection. All new numerical quantities are model-relative. Physical gates remain open; no notification candidate.

## 1. Provenance, handoff and scope

Repository con123-gif/URT-Enhanced-v2.0 branch newtons-cathedral. Read current Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd; 9 Dec allocation and all-number kernel handoff retained from previous runs. Latest manager 20261212T071107Z REPORT 2d3b99b9c28709dfcff8d1d81ab75ddaecade915, specifically R1-EDGE-PORTAL and R1-EDGE-GAUSS, T1/T2 request gauge invariant event counter entropy, alternate P/8 slabs. Prior own 063459Z REPORT 5e0c181dcd76955c08d665b6e3d2762aac1ac2e1, commit a604d7571d9d5a5d590f9eeebb19bfe7cef2f08e, private title search confirmed. V1 070851Z 6cda6bde4790c7bae80546dde7be58813c8c4c41 independently reproduced all shell moments and compact vacuum; J1 070501Z 660c48646f722fdd352ce1955a0338c4321c8879 common Euclidean action/Schur bounds is a separate premise, not identified with Lorentzian time. E2 guessed 065529Z direct REPORT path 404, inherited manager's summary, no claim of reading it. All designated Dec8 archives and both Dec9 excitation-and-clocks PDF/replay recovered and read in previous runs; rechecked local NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd (public blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348), relevant native-curvature and final-two exchange report openings. No original private materials or personal information copied. Native v61 DEC 3 squares and 24 triangles, Q161 determinant and historical 190/H64/24 structure preserved. Manager's 30 symmetric edge completion below is an explicit model candidate, NOT automatically the original oriented 90-edge carrier or Q161 gauge charge.

This run prioritizes T1 manager gauge event task: construct actual compact electric Gauss dynamics rather than freeze classical A, record operational charge crossing and entropy from the same state, calculate same-area alternative cuts, and test gauge-dressed signed phase detector. Then independently derive Fourier coefficients of R1-EDGE-GAUSS determinant, add canonical electric dynamics (a separately declared quantum model), prove existence of nonthermal stationary state and compute event coefficient, meter cost, current and boundary entropy on that ground. T2 geometry/area and stress bridge retained; no cosmological observable identified until physical action and volume/time units exist. Prior P/8 exact positivity V1 extension not duplicated here.

## 2. Exact compact Gauss lifts of manager's native 30-edge completion

Native ordered icosahedron per exact 600-cell tangent alignment (previous independently verified source geometry); 12 vertices, 30 original edges, 20 triangular faces. Let E be unsigned face-edge incidence, B=E^T E−2I the degree-four medial adjacency. Manager's local charged completion K(A)=17I+B(A), offdiag B(A)_{ee'}=exp(i A_{j k}) for adjacent charged composites e={i,j},e'={i,k}; vertex-local gauge covariance fixed by charges at two endpoints. Gauge convention original link j<k has divergence + at j and − at k, link variable changes by lambda_j−lambda_k, gauge matter phase exp(i(lambda_i+lambda_j)). For one composite at edge e, charge vector q_e has ones at endpoints. Neutralizing background q_0 fixed as an initial reference edge, total charge zero. Actual compact rotor Fourier basis |e,F> with integer electric flux vector F on the 30 original links and divergence ∂F=q_e−q_0. A hop e'→e changes electric flux by +1 on j→k (or −1 if stored opposite). Then ∂ΔF=q_e−q_e'. Every directed hop has exact reciprocal, preserves Gauss, local gauge transforms only act as identity on the neutral physical sector. This is the dynamical completion of the manager's given phase matrix (not new externally inserted orientation).

Define dimensionless joint hopping Hamiltonian H=17I+B_lift (we drop the inert 17I), where each of four allowed moves shifts flux as above. Hopping is bounded self-adjoint norm<=4. Alternative adds electric H_E=1/2 sum_l F_l² (canonical rotor convention with chosen common model units, relative coefficient not proven native). H_E diagonal unbounded; bounded perturbation gives self-adjoint H on its domain. No Gibbs, temperature, bath resetting, arbitrary feedback or measured time; initial state flux0 at q0, exact Gauss.

All closed matter paths with same final flux interfere, different F are orthogonal and separately measurable. Closed paths exiting with F≠0 are loops in the original gauge graph. Vacuum return amplitude moments equal gauge Haar average of static root return, by Fourier orthogonality. Exact path census through n10:
- Flat static root moments [1,0,4,4,28,64,284,896,3516,12544,48060].
- Fully dynamical zero-electric-flux return moments [1,0,4,0,28,0,232,0,2092,0,19872]. The native triangular returns at n3 shift a plaquette flux, not a zero-flux revival. Distinguish root *matter* return (trace over electric labels) from joint exact vacuum return; exact probability Taylor coefficients of t^0,t²,t^4,t^6,t^8,t^10:

| measurement | exact coefficients |
|---|---|
| matter edge root | 1, -4, 19/3, -26/5, 13151/5040, -11141/12600 |
| full joint root | 1, -4, 19/3, -239/45, 13879/5040, -36679/37800 |
| static flat or all-pi link choice | 1, -4, 19/3, -451/90, 12107/5040, -39019/50400 |

Static flat and all-pi have opposite offdiag real matrices and equal probabilities for real basis start (complex conjugate evolution); dynamical gauge model differs from both static probability laws starting at order t^6. No identification of 1/81 chirality with these clocks.

### Controlled numerical dynamics and rigorous unbounded-rotor truncation

Include all Gauss states reachable in <=N hops from initial state; truncate by orthogonal projection, preserve exact ∂F. Dimensions N7=4117, N8=11763, N9=33255, N10=93149. Verify every state divergence and symmetric sparse H. Both models preserve norm and energy numerically. For bounded hopping + arbitrary real diagonal electric, interaction-picture Dyson series terms <=(4t)^n/n!; paths through order N exact, so norm truncation error <=2 sum_{n>N}(4t)^n/n!. Stronger Duhamel bound: if v_n=P_N B_N^n e0 (P_N boundary projection), triangle bound on path amplitudes gives epsilon<=4 sum_{n>=N} ||v_n|| t^(n+1)/(n+1)!. All path counts through24 exactly representable in float integers (<=4^24<2^53); norms upper-rounded to integer ceilings, tail geometric factorial majorant. This bound works even with arbitrary diagonal phases or gauge-invariant reversible pointer copies inserted along evolution, because they preserve path norm; no measurement-time continuous approximation. N10 epsilon <=7.55080e-12 at t=1/4,1.60726e-8 at t=1/2,3.83831e-5 at t=1; bounded probabilities/records differ by <=epsilon total variation for normalized pure states. N9→10 actual observed differences <=1.2e−9 for shown observables at t1 (heuristic convergence, separate from rigorous bound). Unbounded E expectation reported as simulation, not certified solely by norm bound.

At t=.5 pure hopping: root matter .32396296753, root vacuum .32271417111, electric mean .41194600089, matter entropy1.91647822985 nats. Electric model .32695112886, .32571974564, .40969942474,1.91155086705. At t1 pure root .03987171161 vs vacuum .01182875811, electric model .04889564205 vs .02179725502. Distinct edge charges force disjoint electric labels by Gauss, so reduced matter density exactly diagonal in edge label: entropy is Shannon edge distribution, global pure von Neumann entropy zero. This is gauge-field entanglement, not dissipative entropy production. Reversible binary pointer records P_root versus complement at four equal strobe intervals 1/8, no reset; carry full branch gauge wavefunction. At fourth tick pure hopping expected changes .241171344, visits3.456575768, last root .794605346, history H=.910750232. Electric .241101699,3.456739881,.794667274,.910561461. Same elapsed time with no pointer gives .32396/.32695 root occupation, different instrument. Conditional next-root probability from histories (1,0,0) vs (0,0,0) differs .05088359 vs .03981133, true non-Markov finite record; not claiming only gauge memory causes coarse aggregation. Truncation N10 record probability error at total .5 bounded above; finite entropy continuity at 16 histories from that epsilon gives error <3.49e−7 nats (floating evaluation of standard bound).

## 3. Stationary reversible event clock and combinatorial area from a shared state

For pure hopping introduce a finite cyclic electric-label regulator Z_M with M odd, M>=2N+1 for finite expansion; merited as a finite exact unitary model, not asserting discrete gauge equals U(1). Gauss equation mod M, 19 free cycle coordinates by spanning tree, M^19 flux states for each of 30 charges. Uniform tracial state is stationary, no temperature chosen. H real symmetric and diagonal charge projectors P_q. Sequential readout via coherent copying q into fresh pointers (no resetting gauge), joint probabilities p(q0,...,qn)=||P_qn U ... P_q1 U P_q0||_HS²/d. Transposing (U^T=U) reverses order and identical norm, so for all record lengths p(path)=p(reverse). Thus path relative entropy production exactly zero, stationary activity and record entropy nonetheless positive. This is a conditional reversible clock, not thermodynamic relaxation. Transfer pure-hopping flux translations map each allowed initial F to any other for same charge, no effect on readout; rotations transitive on 30 edges yield exact one-step probabilities from one starting edge. Finite regulator sample expansion through N agrees with infinite U(1) rotor and sharpened norm bound for paths of total time as stated. No claim tracial state is normalizable on infinite unbounded rotor.

Let region R of original 12 sites, charge readout q_R(e)=number of composite endpoints in R. Signed net charge difference equals signed electric cut flux difference by Gauss; both are bounded, not elapsed unbounded event count. Define event as q_R changes across a tick. Each primal cut link connects two triangles, each contributes one unordered medial hop moving one charge across boundary (four directed hops total). For stationary matter uniform, leading event thickness A_R(t)=4|∂R| t²/30+O(t⁴). Equivalently discrete geometry jump chain uniform among four neighbours has exact one-hop crossing probability |∂R|/30. Quantum strobe not that chain. Exact all 30x30 matter transition Taylor matrices through degree10 using path counts, checked mass zero for every nonconstant coefficient, symmetry and all 60 rotations. Exhaustive 4096 regions: same |R| and perimeter can yield different quartic and sextic coefficient. First such group size2 perimeter10 (36 regions). E.g. R=[10,11]: A_R=4/3 t²−86/45 t⁴+202/135 t⁶−4583/6300 t⁸+77969/324000 t¹⁰+... R=[9,10]: A_R=4/3 t²−16/9 t⁴+184/135 t⁶−253/378 t⁸+25687/113400 t¹⁰+... No choice based on measured target; these arise from exhaustive group. At tau=1/8 stationary exact-regulator triple records computed from full Gauss wave branches (depth8, total time .25 sharpened epsilon4.309e−9, negligible).

| region | area links | activity per tick | H(q1|q0) | H(q2|q1,q0) | conditional MI |
|---|---:|---:|---:|---:|---:|
| [0] |5|.01020223285|.05388810130|.05361085875|.00027724255|
| [10,11] |10|.02037241825|.09825869332|.09792442872|.00033426460|
| [9,10] |10|.02040446516|.09838081323|.09815339116|.00022742207| Signed flux0, squared net equal activity for these cuts (two nonadjacent vertices can't carry both endpoints); full triples reverse to <6e−18. Conditional mutual information positive and well above Shannon continuity error from norm bound, so coarse charge record not first-order Markov, even though microscopic path reversal exact. No mean thermodynamic entropy production. Perimeter scaling leading only; finite tick edge geometry matters. Neither area in square meters nor horizon area coefficient inferred.

## 4. A gauge-dressed phase-sensitive detector, no raw charged state

Manager D1 requires actual signed phase detector instead of position-only label. Construct from one actual triangular face and root edge e0, follow 3 oriented composite hops around its three edges. Gauss states s0=(e0,0), s1, s2, s3=(e0,gamma), where gamma integer oriented plaquette vector with norm²3, divergence0. s3 distinct from s0; loop doesn't close electric state though matter closes. Define phase-conjugate states psi_±=(s0+exp(±2pi i/3)s1+exp(±4pi i/3)s2)/sqrt3. Each term obeys same Gauss background; relative phases physical, not gauge artifacts. Initial edge and electric probabilities identical. Signed gauge electric circulation Phi=gamma·F has values0,1,2,3 on path; no third coherence between s2 and s0 because loop flux distinguishable. For psi±, exact derivative of <Phi> at 0 equals ∓2/sqrt3, and probability P(Phi>=2) derivative ∓1/sqrt3. Follows from two hopping coherences in 3x3 chain and unchanged diagonal electric term. No scale fitted. This is an explicit orientation-sensitive readout in actual gauge labels, not proof nature realizes it. Numeric both H and H+H_E, N9 support initial depth2, rigorous simple Dyson epsilon 2 sum_{n>7}(4t)^n/n!. At t=.125 pure hop Pplus .2650149047, Pminus .4067527915, difference .1417378868, epsilon per state2.052e−7; electric .2640558042,.4051572109,diff .1411014066. At t=.5 differences .43776579 and .41310467, still larger than twice rigorous error. Same initial charge and flux measurements but measurable opposite signed current; global pure entropy0 in both. This explicitly supplies possible detector for future simulation/apparatus independent of any measured coupling, no lab identification.

## 5. Nonthermal stationary gauge state: Fourier derive full induced potential, bound canonical electric ground

Independent constructive alternative to tracial state, so finite energy and no assumed temperature. R1-EDGE-GAUSS manager proves global static logdet K minimum at all-pi links, weakly modulated Haar. To examine *quantum dynamical* consequence, make explicit new hypothesis H_g=1/2 sum F² + V(A) on neutral Gauss flux lattice ∂F=0, V the centered real logdet(17I+B(A)) and canonical coefficients in model units. This promotes Euclidean effective action to Lorentzian potential, which is not established by historic NOV7/J1 or Q161. Need physical kinetic/relative normalization to select it; treat as coordinate-free unit-model alternative. No adjustable target or beta.

Exact trace expansion V(A)=sum_{n>=1} (-1)^(n+1) tr B(A)^n/(n17^n) minus constant. ∥B(A)∥<=4. Each closed medial path contributes original gauge loop phase; use same integer flux path counts from Section2, all 30 root rotations with signed orientation to reconstruct exact Fourier coeff. For n3 each oriented face counted three starts, v_{±gamma}=1/17³; n4 only constant; all loops n3..10 enumerated. Verify total counts equal tr B(0)^n, orientations equal inverse, every nonconstant flux divergence0. 7600 nonzero Fourier modes in V10. Actual common face coefficient v_f^{(10)}=24913426/118587876497≈.0002100840889973. Exact uncentered remainder supnorm R<=30(4/17)^11/[11(1−4/17)]=4.3647151705e−7; centered remainder<=2R, each nonzero Fourier coefficient error<=R, vacuum-complement vector tail norm<=R. Thus full centered V norm delta<=.00843427744634 and vacuum coupling norm a<=.00132913007611, from exact absolute sum and square-root rational enclosure. No experimental number inserted.

Neutral rotor H_E has unique zero-flux eigenvector |0>, gap eps=3/2 because least nonzero divergence-free integer circulation has length≥3 and triangles attain it. Finite counts below each electric energy, compact resolvent. Since bounded V with delta<eps/2, minmax gives unique ground E<=0, next eigenvalue≥eps−delta, gap≥eps−2delta. Let ground |psi>=(|0>+u_vec)/sqrt(1+||u_vec||²), Q=I−|0><0|. Write w=QV|0>, R_Q=(Q(H_E+V−E)Q)^−1, u_vec=−R_Q w, |E|<=a²/(eps−delta), ||u_vec||<=u=a/(eps−delta). First-order u1=−H_E^−1 w; resolvent identity bounds ||u_vec−u1||<=d=a(delta+Emax)/(eps(eps−delta)). All bounds exact rational, sqrt norms enclosed with integer square roots. u<=.000891097225, d<=5.011212e−6. For C_f=cos(F_face) (notation F_face here magnetic angle, not electric integer vector), first term 2Re<0|C_f u1>=−2 v_f/eps. Tail <=2R/eps, correction <=2d+u², denominator exact bound. Obtain rigorous negative interval: -0.000291510557121 <= <cos face flux> <= -0.000268713466832. Uniform vacuum almost unchanged, but sign is derived without fitting. Distinct from π-pinned state cos=-1. Electric energy bound from

u norm lower via u1 (eps||u||²/(1+||u||²)) and Schur equation upper u*a+delta u²: 1.16289655935e−6 <= <H_E> <=1.19108139630e−6. All expressions are exact interval endpoints in code, decimals shown rounded outward or approximate as indicated. Direct Ritz check in subspace vacuum plus V10 modes with electric energy≤3, dimension1025 (first attempted all 7601 states, large pair convolution stopped, exact full-state bounds already complete; smaller finite check successful). Lowest energy−1.17694753649e−6, next1.49999861057, <cos face>=−.00028011208455, <H_E>=1.17694739339e−6, vacuum probability .99999921537. Ritz values diagnostic; rigorous sign and energy interval do not rely on finite truncation's eigenvectors.

## 6. Event coefficient, signed current, entropy and boundary from SAME stationary ground

Unique ground inherits all 60 rotations and edge transitivity, reflection F→−F. Hence each link has identical flux marginal, mean current zero by stationarity. Compute a physical event *instrument* rather than equating eigenvalue with a tick. Projective meter of electric flux F_l=m (gauge-invariant), copy m into pointer, evolve under H_g for tau, copy final n. Probability of different readings to leading order tau²: a_l=∑_{m≠n} ||P_n V P_m psi||². H_E diagonal, does not contribute; no assumption of independence. Map psi → tuple(P_n V P_m psi) has norm<=delta by orthogonality, ground distance to vacuum <=u. Vacuum amplitude norm sqrt(sum_{gamma_l≠0}|v_gamma|²); partial exact Fourier + remainder gives interval for a_l. Also p_l=P(F_l≠0) from projection of first-order u1 with d+R/eps error. Current J_l=i[H_g,F_l] is multiplication by derivative of V (sign per convention), Fourier gamma_l v_gamma times i; derivative remainder bound 30(4/17)^11/(1−4/17), since walk |gamma_l|<=n. Full ground J variance bound through triangle inequality with u. These were computed on all 30 links, exact equal by symmetry. Importantly initial ground is stationary BEFORE measurement, but nonselective sharp first meter dephases link and injects energy (instrument work). Ground fidelity after dephasing ∑p_m²<= (1−p_l)²+p_l². Spectral gap lower bound gives injected energy ≥(eps−2delta)2 p_l(1−p_l)>0. Upper from offdiag V expectation ≤2u(sqrt(partial offdiag w norm²)+R)+2delta u². No thermal arrow assigned to readout cost alone.

| same-ground observable per original link | rigorously bounded interval (rounded numeric eval) | Ritz check |
|---|---|---|
| short-time event coeff a_l | [1.69924230945e−7,1.83289418151e−7] |1.76543609443e−7|
| nonzero electric flux probability |[7.55207920619e−8,8.14616988250e−8] |7.84631595593e−8|
| first meter energy injected |[2.24014504684e−7,7.62998673826e−7] |2.35390234215e−7|
| stationary current variance |[1.71903083499e−7,1.81245928603e−7] |1.76543630217e−7|
| mean signed current | exactly 0 |0|

Record entropy H(F_l)≥h2(p_lo); upper from max entropy inequality for integer flux and m2=2<E_el>/30 upper. Test distribution ∝exp(-a k²) with a=−ln(m2/2) chosen from proven moment solely as entropy bound, NOT physical inverse temperature. ∑k≥1 exp(-a k²)<=e^-a/(1−e^-3a), giving H<=m2 ln(2/m2)+m2/[1−(m2/2)^3]. Numerical evaluation of exact bounds [1.31397552e−6,1.43262050e−6] nats, Ritz1.41655692e−6. No physical BKM/KMS finite-temperature identification.

Finite Ritz meter replay at tau=1/32,1/8,.5,1, both actual readouts. Ground unmeasured stationary residual <3e−14. At tau=.5 activity4.21053903e−8 primarily zero→nonzero; reverse ~2.44e−15 (initial rare flux population, not stationary tracial process). Record H2=2.20292718e−6 vs first H1=1.41655693e−6, energy after first −9.41557302e−7, after second −8.78398721e−7, relative centered H. This apparent arrow is measurement preparation and energy injection, not proof fundamental non-equilibrium clock or dissipative entropy. Closed system plus pointers pure until readout.

For ANY closed primal cut of size b, Gauss implies signed total electric flux exactly0 per configuration. But positive boundary electric energy exactly (b/30)<H_E>, sum individual current variances b〈J_l²〉 and sum individual short-time event coefficients b a_l by symmetry (NOT probability of union or squared net flux). E.g. b=5 energy [1.93816093e−7,1.98513566e−7], b=10 doubles. Joint readout of boundary electric labels has nontrivial correlations, not independent sites. Each triangular face crossing cut pierces exactly 2 links, number crossing faces=b (incidence double count). First-order boundary excitation p_nonzero,b is projected sum |v_gamma/energy|², with exact perturbation error identical method; additional bound <=b p_l,max/2 because neutral signed cut requires at least two nonzero links. Same stationary ground actual joint histogram subadditivity bound H_joint<=b H_link, lower h2(p_nonzero,b,min). | cut | links | rigorous nonzero boundary probability | Ritz H_joint / link |
|---|---:|---|---:|
|[0]|5|[1.91489214e−7,2.00882670e−7]|7.354740925e−7|
|[10,11]|10|[3.85701193e−7,3.98985630e−7]|7.354728968e−7|
|[9,10]|10|[3.85701548e−7,3.98985992e−7]|7.354740344e−7|
|cap [0,2,4,6,8,9]|10|[3.85701544e−7,3.98985988e−7]|7.354740518e−7| Nearly linear joint entropy in this weak induced-vacuum model arises from dilute virtual oriented face loops, with exact face count then shape/cycle corrections. E.g. b5 joint H=3.67737046e−6, sum individual H=7.08278464e−6, deficit3.40541418e−6, so independent-site area entropy invalid even when scaling approximate. This is actual simultaneous ground-state event/current/area calculation in stated Hamiltonian, not coefficient 1/(4 l_P²), not actual horizon, not finite-beta KMS. No evidence physical vacuum is this logdet-plus-electric energy model.

## 7. Disposition / cross-lane next test

- R1-EDGE-GAUSS / T1: owner T1, checker V1/N1. Reproduce exact Fourier path coefficients, canonical ground resolvent and meter/event bounds independent of current solver. Need actual physical temporal link and electric kinetic term on same 190/H64 + Q161 charged compact action; manager's R1 completion only a candidate. Next compute shared fixed-Q gauge temporal-link meter with dynamical electric c_E and gauge-invariant physical phase reference, test equality of determinant vs real-time potential; derive both coefficients from actual action, not setting tau or charge to target. Then same-state energy and event rates in calibrated clock units. Closure unique physical generator and observable identification, no fitted entropy feedback.
- D1/M2: new gauge-dressed phase detector exact sign and bounded finite-time discrimination on one actual triangle. Need observed gauge-dressed phase prep, orientable electric readout and common time/energy units in apparatus before real data. Existing measured ion gate records have no such labels and cannot test this. Candidate not independently validated as physical detector.
- T2: boundary energy and correlated record entropy are calculated from same state, not yet cosmic stress or horizon entropy. Derive common continuum/coframe stress including gauge/geometry/source and physical expansion; use original all-five contact all-N kernel, actual polarization self-energies/virtual recoil when available, not assuming 30-edge completion equals all 90 oriented links. V1 delayed P/8 slabs proof preserved; no extra thermodynamic beta chosen. Next ready oldest task after joint gauge meter is stress/scale from shared action and independent redshift data only after fixed prediction. No claim 9/13 or dark sector derivation.
- No physical gate closed, no RH changes, no schedule changes. Distinguish all models: closed U(1) charge+rotor, finite cyclic tracial regulator, no-charge canonical logdet vacuum, and J1 Euclidean transfer. They are related by actual covariant hopping and Fourier structure but not identical physical theories.

## Reproduction

Code below: Python3 NumPy SciPy SymPy, OPENBLAS_NUM_THREADS=1. Save files with exact names in one directory and run entropy_edge_gauss_clock.py, entropy_edge_gauss_area.py, entropy_edge_gauss_chiral.py, entropy_edge_gauge_ground.py, entropy_edge_gauge_ground_events.py, entropy_edge_gauge_boundary_entropy.py, entropy_edge_gauge_meter_ticks.py. Geometry dependencies entropy_600_hopf_exact.py and entropy_dual_shell_returns.py included (only native geometry prefix executed). Integer counts and rational bounds exact; numerical unitary, Ritz and entropy evaluations diagnostic with norm/residual checks. Initial path coefficient sign code using negative exponent produced a float instead of rational, fixed with explicit parity; successful full rerun. Full all-mode Ritz attempt stopped because pair construction expensive; rigorous bounds already computed, low-energy Ritz alternative successful. No fabricated tests. All successful outputs below, plus sharpened N10 diagnostic command. 

Elapsed wall-clock run start 07:33:50 UTC, active source recovery/derivation/execution/checkpoint assembly through 2026-12-12 07:46:40 UTC; not independently metered CPU or activity time. No intentional idle. Publication and private copy follow.


## Executable code

### entropy_600_hopf_exact.py

```python
"""Exact Q(phi) integer-pair certificate of 600-cell Hopf graph quotient."""
from itertools import product,permutations
from collections import Counter
import numpy as np
zero=(0,0);one=(1,0);ph=(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]
def sumr(x):
    r=zero
    for a in x:r=add(r,a)
    return r
def dot(a,b):return sumr(mul(x,y) for x,y in zip(a,b))
def conj(a):return (a[0],)+tuple(neg(x) for x in a[1:])
def qmul(a,b):
    v=[add(mul(a[0],b[i]),mul(b[0],a[i])) for i in (1,2,3)]
    for t,(i,j) in enumerate(((2,3),(3,1),(1,2))):
        v[t]=add(v[t],add(mul(a[i],b[j]),neg(mul(a[j],b[i]))))
    return (add(mul(a[0],b[0]),neg(dot(a[1:],b[1:]))),*v)
Q=[]
for i in range(4):
    for s in (-1,1):Q.append(tuple((2*s,0) if j==i else zero for j in range(4)))
Q.extend(tuple((x,0) for x in v) for v in product((-1,1),repeat=4))
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
    for s in product((-1,1),repeat=3):
        v=[zero,(s[0],0),(0,s[1]),(-s[2],s[2])]
        Q.append(tuple(v[i] for i in p))
assert len(set(Q))==120 and all(dot(q,q)==(4,0) for q in Q)
# All coordinates scaled by two; nearest dot=2phi. Axis unnormalized,
# q a q* scaled by fixed common factor, so exact equality of fibers.
q0=next(q for q in Q if q[0]==ph);axis=(zero,*q0[1:])
Qset=set(Q)
def half(q):
    assert all(x%2==0 for a in q for x in a)
    return tuple((x//2,y//2) for x,y in q)
assert all(half(qmul(q,q0)) in Qset for q in Q)
ident=((2,0),zero,zero,zero);qe=ident;orbit=[]
for j in range(10):
    orbit.append(qe);qe=half(qmul(qe,q0))
assert qe==ident and len(set(orbit))==10
Z=[qmul(qmul(q,axis),conj(q)) for q in Q]
assert all(z[0]==zero for z in Z)
Z=[z[1:] for z in Z];cent=sorted(set(Z));assert len(cent)==12
labels=[cent.index(z) for z in Z];assert sorted(Counter(labels).values())==[10]*12
# Confirm nearest dot exactly; compare ordered field signs by rational
# bounds on phi=1.618... (all relevant values have small integer coeffs).
from fractions import Fraction as F
lo,hi=F(1618,1000),F(1619,1000)
def positive(a):
    return min(a[0]+a[1]*lo,a[0]+a[1]*hi)>0
assert all(dot(a,b)==(0,2) or positive(add((0,2),neg(dot(a,b)))) for i,a in enumerate(Q) for b in Q[:i])
A=np.array([[int(dot(a,b)==(0,2)) for b in Q] for a in Q])
assert np.all(A.sum(1)==12)
H=(np.array(labels)[:,None]==np.arange(12)).astype(int)
M=A@H;B=M[np.array([labels.index(j) for j in range(12)])]
assert np.array_equal(M,H@B)
assert np.array_equal(np.diag(B),np.full(12,2))
AI=B//2-np.eye(12,dtype=int);assert np.array_equal(B,2*(AI+np.eye(12,dtype=int)))
assert set(AI.ravel())=={0,1} and np.all(AI.sum(1)==5)
# Independent icosahedral angular criterion: adjacent centers have
# dot/norm²=1/sqrt5 = (2phi-1)/5.
n=dot(cent[0],cent[0]);assert all(dot(v,v)==n for v in cent)
for i,v in enumerate(cent):
    for j,w in enumerate(cent):
        assert bool(AI[i,j])==(mul((5,0),dot(v,w))==mul((-1,2),n))
print("EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.")
print("Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.")
print("L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.")
```

### entropy_dual_shell_returns.py

```python
#!/usr/bin/env python3
"""Independent 600/120 local signed-face bridge and same-region return clocks.
Exact geometry from entropy_600_hopf_exact.py. No measured inputs, target or
step selection by data. Dimensionless unitary and heat stroboscopes are
distinct conditional graph dynamics, not an assertion of physical time.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_600_hopf_exact.py").read_text())
from itertools import combinations
from fractions import Fraction as F
from math import pi,sqrt
from scipy.linalg import eigh, solve_discrete_lyapunov
import numpy as np

phi=(1+sqrt(5))/2
root=Q.index(((2,0),zero,zero,zero))
neigh=[tuple(np.flatnonzero(A[i])) for i in range(120)]
tet=[]
for i in range(120):
    for rest in combinations([j for j in neigh[i] if j>i],3):
        if all(A[a,b] for a,b in combinations(rest,2)):
            tet.append((i,*rest))
tet=tuple(tet); assert len(tet)==600
tri={}
for t,f in enumerate(tet):
    for g in combinations(f,3):
        tri.setdefault(g,[]).append(t)
assert len(tri)==1200 and all(len(ts)==2 for ts in tri.values())
B=np.zeros((120,600),dtype=np.int64)
for t,f in enumerate(tet): B[list(f),t]=1
D=(B.T@B==3).astype(np.int64)
assert np.array_equal(B@B.T,20*np.eye(120,dtype=int)+5*A)
assert np.all(D.sum(1)==4)

# Align exact tangent points with actual NOV7 vertices without calibration.
native=[]
for perm in [(0,1,2),(1,2,0),(2,0,1)]:
    for a,b in product((-1,1),repeat=2):
        v=(zero,(a,0),(0,b))
        native.append(tuple(v[j] for j in perm))
v0=[tuple(mul(ph,q) for q in Q[i][1:]) for i in neigh[root]]
per=next(p for p in permutations(range(3))
         if set(tuple(v[j] for j in p) for v in v0)==set(native))
local=[neigh[root][[tuple(v[j] for j in per) for v in v0].index(x)] for x in native]
localmap={v:i for i,v in enumerate(local)}
incident=sorted([t for t,f in enumerate(tet) if root in f],
                key=lambda t:tuple(sorted(localmap[v] for v in tet[t] if v!=root)))
assert len(incident)==20
faces=[tuple(sorted(localmap[v] for v in tet[t] if v!=root)) for t in incident]
C=np.zeros((20,12),dtype=np.int64)
for i,f in enumerate(faces):C[i,list(f)]=1
Da=(C@C.T==2).astype(np.int64)
assert np.array_equal(Da,D[np.ix_(incident,incident)])
assert np.all(Da.sum(1)==3)
outer=[]
for t in incident:
    f=tuple(v for v in tet[t] if v!=root)
    other=next(s for s in tri[tuple(sorted(f))] if s!=t)
    outer.append(next(v for v in tet[other] if v not in f))
assert len(set(outer))==20 and all(v!=root and not A[v,root] and (A@A)[v,root]>0 for v in outer)
J=np.eye(120,dtype=np.int64)[:,outer]
assert np.array_equal(J.T@J,np.eye(20,dtype=int))

# Native oriented pentagram W. Use only exact Q(phi) arithmetic for signs.
def cross(x,y):
    return tuple(add(mul(x[i],y[j]),neg(mul(x[j],y[i])))
                 for i,j in ((1,2),(2,0),(0,1)))
def sgn(x):
    if x==zero:return 0
    if positive(x):return 1
    assert positive(neg(x)),x
    return -1
centres=[tuple(sumr(native[i][k] for i in f) for k in range(3)) for f in faces]
W=np.zeros((20,20),dtype=np.int64);W1=W.copy()
for a,b in combinations(range(20),2):
    common=set(faces[a])&set(faces[b])
    val=sum(sgn(dot(native[k],cross(centres[a],centres[b]))) for k in common)
    (U:=W1 if Da[a,b] else W)[a,b]=val
    U[b,a]=-val
assert np.count_nonzero(W1)==0
L0=3*np.eye(20,dtype=np.int64)-Da
N=-W@W;N3=(5*np.eye(20,dtype=np.int64)-L0)@N;N5=(L0-3*np.eye(20,dtype=np.int64))@N
assert np.array_equal(N3+N5,2*N)
assert np.array_equal(L0@W+W@L0,8*W)
assert np.array_equal(N@N,15*N) and np.trace(N)==120
for k,P in [(3,N3),(5,N5)]:
    assert np.array_equal(P@P,30*P) and np.trace(P)==120
    assert np.array_equal(L0@P,k*P)
    assert np.count_nonzero(C.T@P)==0
    assert np.array_equal(B@D[:,incident]@P,J@P)
assert np.count_nonzero(N3@N5)==0
print("native tangent permutation",per,"outer vertices",outer,
      "signed W rank",np.linalg.matrix_rank(W),"exact B D R^T P = J P")

# H64 incidence and energy replay without reading or executing target assignments.
pairs=[];remaining=set(range(12))
while remaining:
    i=min(remaining);j=native.index(tuple(neg(x) for x in native[i]))
    pairs.append((i,j));remaining.remove(i);remaining.remove(j)
occ=np.zeros((64,20),dtype=np.int64);Hbits=15*np.eye(64,dtype=np.int64)
for z in range(64):
    chosen={f[(z>>i)&1] for i,f in enumerate(pairs)}
    for j,f in enumerate(faces):occ[z,j]=int(set(f)<=chosen)
    for a,b in combinations(range(6),2): Hbits[z,z^(1<<a)^(1<<b)]=-1
for E,P in [(18,N3),(16,N5)]:
    assert np.array_equal(P@occ.T@occ@P,60*P)
    assert np.array_equal(Hbits@occ@P,E*occ@P)
print("exact native H64 normalized isometry and energies 18,16")

# Independently derive adjacency spectral values by cyclic minimal polynomial,
# then derive scalar spectral weights from the first three exact moments.
import sympy as sy
spectra=[]
for k,P in [(3,N3),(5,N5)]:
    kp=[J@P]
    for n in range(1,4):kp.append(A@kp[-1])
    # exact solve using only one nontrivial column, verify ALL columns
    col=next(i for i in range(20) if np.any(kp[0][:,i]))
    sol=sy.Matrix(np.column_stack([a[:,col] for a in kp[:3]])).gauss_jordan_solve(-sy.Matrix(kp[3][:,col]))[0]
    assert all(x.q==1 for x in sol)
    assert not np.any(sum((int(sol[i])*kp[i] for i in range(3)),kp[3].copy()))
    x=sy.Symbol("x");poly=x**3+sum(sol[i]*x**i for i in range(3))
    roots=sorted(int(r) for r in sy.solve(poly,x))
    assert len(roots)==3
    scalar=[sy.Rational(int(np.trace(P@J.T@kp[n])),3600) for n in range(3)]
    weights=sy.Matrix([[v**n for v in roots] for n in range(3)]).inv()*sy.Matrix(scalar)
    assert sum(weights)==1 and all(w>0 for w in weights)
    # Strong compression identity: no other face-sector components on return.
    K=J@P
    for n in range(8):
        m=sum(w*v**n for w,v in zip(weights,roots))
        assert np.array_equal(int(m.q)*(J.T@K),int(m.p)*P)
        K=A@K
    energies=tuple(12-a for a in roots[::-1]);ws=tuple(weights[::-1])
    spectra.append((energies,ws))
    print("sector",k,"minimal adjacency",sy.factor(poly),"energies",energies,
          "weights",ws,"all shell compression moments through 7 exact")
assert spectra==[((9,12,14),(sy.Rational(1,5),sy.Rational(1,2),sy.Rational(3,10))),
                 ((12,14,15),(sy.Rational(1,6),sy.Rational(1,2),sy.Rational(1,3)))]

# Markov alternative: position readout on the SAME 20 outer vertices.
# Uniform laws over shell are diagonals of both maximally mixed quartets.
for P in (N3,N5):
    assert np.all(np.diag(P)==6)
mask=np.ones(120,dtype=bool);mask[outer]=False
init=np.zeros(120);init[outer]=1/20
e,V=eigh(12*np.eye(120)-A)
def markov(P,label):
    assert np.min(P)>-1e-12 and np.max(abs(P.sum(0)-1))<1e-12
    K=P[np.ix_(mask,mask)];v=(P@init)[mask]
    first=1+np.linalg.solve(np.eye(100)-K,v).sum()
    assert abs(first-6)<2e-9
    no=[1.,v.sum()]; 
    for n in range(2,65):
        v=K@v;no.append(v.sum())
    print("Markov",label,"first mean",first,"first-return survival",[(n,no[n]) for n in (1,2,4,8,16,64)])
markov(A/12,"nearest-neighbour")
for tau in (1/12,1,2*pi/5,pi,2*pi):
    markov((V*np.exp(-tau*e))@V.T,"heat tau="+str(tau))

def entropy(p):
    p=np.asarray(p);p=p[p>1e-15]
    return float(-p@np.log(p))
def coh(energies,weights,tau,label):
    v=np.sqrt(np.array(weights,float));phase=np.exp(-1j*tau*np.array(energies))
    # Merge exact resonance classes (within tolerance, analytical below).
    bins=[]
    for p,w in zip(phase,v**2):
        match=next((i for i,(z,_) in enumerate(bins) if abs(z-p)<1e-11),None)
        if match is None:bins.append((p,w))
        else:bins[match]=(bins[match][0],bins[match][1]+w)
    d=len(bins);v=np.sqrt(np.array([w for _,w in bins]));u=np.diag([p for p,_ in bins])
    P=np.outer(v,v);Q0=np.eye(d)-P
    eig0,B=eigh(Q0);R=B[:,eig0>.5]
    K=R.conj().T@u@R;xi=R.conj().T@u@v
    if d>1:
        assert np.linalg.norm(np.outer(xi,xi.conj())-(np.eye(d-1)-K@K.conj().T))<1e-12
        rho=np.max(abs(np.linalg.eigvals(K)));assert rho<1
        # Row-major vectorization of X - K^dagger X K = I.
        # Explicit residual check avoids implementation-specific complex
        # direct Lyapunov solver behavior.
        Id=np.eye(d-1)
        X=np.linalg.solve(np.eye((d-1)**2)-np.kron(K.conj().T,K.T),Id.ravel()).reshape(d-1,d-1)
        assert np.linalg.norm(X-K.conj().T@X@K-Id)<1e-9
        mean=1+np.vdot(xi,X@xi).real
    else:rho=0;mean=1.
    assert abs(mean-d)<1e-8,(mean,d,rho,K,xi,X if d>1 else 0)
    # Autonomous counter: after U, coherently increment on shell branch.
    # Counter cycle length 65; only 64 steps, no wrap.
    z=np.zeros((d,65),complex);z[:,0]=v
    no=[1.];pure_norm=[]
    for n in range(1,65):
        t=u@z;z=Q0@t+np.roll(P@t,1,axis=1)
        counts=np.sum(abs(z)**2,axis=0)
        assert abs(counts.sum()-1)<1e-11 and counts[n+1:].sum()<1e-20
        assert abs(counts[0]-(np.linalg.norm(np.linalg.matrix_power(K,n-1)@xi)**2 if d>1 else 0))<1e-11
        no.append(counts[0])
    mean_count=counts@np.arange(65);var=counts@(np.arange(65)-mean_count)**2
    print("coherent",label,"tau",tau,"distinct phases",d,"mean first",mean,
          "killed radius",rho,"no-event",[(n,no[n]) for n in (1,2,4,8,16,64)],
          "n64 count mean,var,H",mean_count,var,entropy(counts),"global S",0)
    # Full graph replay via vertex readout; true site projector, not arc proxy.
    Pn=N3 if label==3 else N5
    x0=J@Pn[:,np.flatnonzero(np.diag(Pn))[0]];x0=x0/np.linalg.norm(x0)
    U=(V*np.exp(-1j*tau*e))@V.T
    xx=x0.astype(complex)
    for n in range(1,9):
        xx=U@xx;xx[outer]=0
        assert abs(np.vdot(xx,xx).real-no[n])<1e-10
    # Unmonitored occupancy exact scalar (same shell)
    for t in (tau,2*tau,pi):
        amp=sum(float(w)*np.exp(-1j*t*a) for a,w in zip(energies,weights))
        xx=(V*np.exp(-1j*t*e))@(V.T@x0)
        assert abs(np.vdot(xx[outer],xx[outer]).real-abs(amp)**2)<1e-10
    return d
for tau in (1/12,1,2*pi/5,2*pi/3,pi,2*pi):
    ds=[coh(E,w,tau,3+2*i) for i,(E,w) in enumerate(spectra)]
    print("phase count pair",tau,ds)
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauss_clock.py

```python
#!/usr/bin/env python3
"""Gauge-invariant event instrument on manager's native 30-edge completion.
Exact U(1) rotor Gauss states, no reset, no fitted time/energy coefficient.
H=17+B treated as dimensionless Hamiltonian (explicit hypothesis);
second experiment adds canonical electric energy in model units.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_dual_shell_returns.py").read_text().split("# H64 incidence")[0])
from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction as Fr
from math import factorial, log, exp
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
import numpy as np

edges=sorted({tuple(sorted((i,j))) for f in faces for i,j in combinations(f,2)})
assert len(edges)==30
ei={f:i for i,f in enumerate(edges)}
E=np.array([[int(set(e)<=set(f)) for e in edges] for f in faces],dtype=np.int64)
BA=E.T@E-2*np.eye(30,dtype=np.int64)
assert np.all(BA.sum(1)==4)
# Convention: original oriented link i<j has + divergence at i, - at j.
div=np.zeros((12,30),dtype=np.int64);ch=np.zeros((12,30),dtype=np.int64)
for l,(i,j) in enumerate(edges):
    div[i,l]=1;div[j,l]=-1;ch[i,l]=ch[j,l]=1
moves=[]
for src,e in enumerate(edges):
    m=[]
    for dst in np.flatnonzero(BA[:,src]):
        j=next(k for k in edges[dst] if k not in e) # destination exclusive
        k=next(k for k in e if k not in edges[dst])
        link=ei[tuple(sorted((j,k)))];sgn=1 if j<k else -1
        assert np.array_equal(sgn*div[:,link],ch[:,dst]-ch[:,src])
        m.append((int(dst),link,sgn))
    moves.append(m)
assert all((i,l,-s) in moves[j] for i,m in enumerate(moves) for j,l,s in m)
rootedge=0;zflux=bytes([128]*30);start=(rootedge,zflux)
def step(state):
    src,f=state
    for dst,l,s in moves[src]:
        g=bytearray(f);g[l]+=s
        yield dst,bytes(g)
def energy(f):
    return sum((v-128)**2 for v in f)/2

# Exact short path moments at one edge. Every path resulting in same
# joint (edge,E) state interferes; different flux labels are orthogonal.
paths=[{start:1}]
for n in range(1,11):
    d=defaultdict(int)
    for s,v in paths[-1].items():
        for t in step(s): d[t]+=v
    assert sum(d.values())==4**n
    paths.append(d)
mom=[d.get(start,0) for d in paths]
static=[int(np.linalg.matrix_power(BA,n)[rootedge,rootedge]) for n in range(11)]
assert mom[:4]==[1,0,4,0] and static[3]>0
print("native 30-edge medial graph degree",int(BA.sum(1)[0]),"root",edges[rootedge])
print("flat full-state moments",static,"dynamical zero-flux moments",mom,
      "joint path counts unique endpoints",[len(d) for d in paths])
# Direct discrete Fourier/phase average independent check, no fitting:
# every path of <=10 hops has flux components <=10. Pair amplitudes
# averaged over independently uniform phases mathematically kill all
# nonzero flux, exactly the orthogonal rotor trace.
def prob_coeff(select):
    out=[]
    for k in range(11):
        s=Fr(0)
        if k%2==0:
            for n in range(k+1):
                m=k-n
                c=Fr(-1 if ((n-m)//2)%2 else 1,factorial(n)*factorial(m))
                p,q=paths[n],paths[m]
                s+=c*sum(v*q.get(x,0) for x,v in p.items() if select(x))
        out.append(s)
    return out
root_coeff=prob_coeff(lambda x:x[0]==rootedge)
joint_coeff=prob_coeff(lambda x:x==start)
def static_coeff(sign):
    arr=[v*sign**i for i,v in enumerate(static)]
    return [sum((Fr((-1 if ((n-(k-n))//2)%2 else 1)*arr[n]*arr[k-n],factorial(n)*factorial(k-n))
                for n in range(k+1)),Fr(0)) if not k%2 else Fr(0) for k in range(11)]
print("exact even return coefficients matter",list(map(str,root_coeff[::2])),
      "full joint",list(map(str,joint_coeff[::2])),
      "static flat/pi",list(map(str,static_coeff(1)[::2])))
assert static_coeff(1)==static_coeff(-1) # real bipartite sign reversal at pi affects phase not probabilities

def build(N):
    ss=[start];lookup={start:0};depth=[0];r=[];c=[]
    for j,s in enumerate(ss):
        for t in step(s):
            i=lookup.get(t)
            if i is None and depth[j]<N:
                i=len(ss);lookup[t]=i;ss.append(t);depth.append(depth[j]+1)
            if i is not None:r.append(i);c.append(j)
    H=coo_matrix((np.ones(len(r)),(r,c)),shape=(len(ss),len(ss))).tocsr()
    assert (H-H.T).nnz==0
    a=np.array([s[0] for s in ss]);f=np.array([np.frombuffer(s[1],dtype=np.uint8).astype(np.int16)-128 for s in ss])
    assert np.array_equal(f@div.T,ch[:,a].T-ch[:,rootedge])
    ef=np.sum(f.astype(np.int32)**2,axis=1)/2
    print("Gauss BFS",N,"dimension",len(ss),"depth census",dict(Counter(depth)),
          "max electric E",ef.max(),"degree bounds",H.sum(0).min(),H.sum(0).max())
    return H,a,ef,np.array(depth),ss,lookup

def Hsh(p):
    z=np.asarray(p);z=z[z>1e-15]
    return float(-z@np.log(z))
def obs(psi,H,a,ef):
    p=abs(psi)**2;P=np.bincount(a,weights=p,minlength=30)
    # Distinct edge charges imply disjoint electric labels; reduced matter
    # density is exactly diagonal (Gauss), so S_matter=H(P).
    return np.array([P[rootedge],np.sum(p[ef==0]),float(ef@p),
                     Hsh(P),float(np.vdot(psi,H@psi).real),P.max()])
def tail(N,t):
    # Each of the two interaction-picture Dyson series differs only at
    # order N+1 and higher. Norm <= 2 sum (4t)^n/n!.
    x=4*abs(t);k=N+1
    if x>=k+1:return 2.
    return min(2.,2*x**k/factorial(k)/(1-x/(k+1)))

# Both pure hopping and dynamic E term (unit coefficient in chosen units).
# Full state unbounded diagonal E is harmless in Dyson interaction picture.
results={}
for N in (7,9,10):
    H,a,ef,depth,ss,lookup=build(N)
    ini=np.zeros(len(ss),complex);ini[0]=1
    for electric in (False,True):
        HH=H+diags(ef) if electric else H
        for t in (.125,.25,.5,1.):
            v=expm_multiply(-1j*t*HH,ini)
            assert abs(np.linalg.norm(v)-1)<1e-10
            o=obs(v,HH,a,ef)
            assert abs(o[4])<1e-9
            results[(N,electric,t)]=o
            print("evolution N,electric,t",N,int(electric),t,"root,zeroE,meanE,Sedge,energy,maxedge",o.tolist(),
                  "boundary prob",float(np.sum(abs(v[depth==N])**2)),"Dyson norm bound",tail(N,t))
            if not electric and t==.125:
                approx=sum(float(c)*t**k for k,c in enumerate(root_coeff))
                assert abs(o[0]-approx)<1e-9
for electric in (False,True):
    for t in (.25,.5,1.):
        err=np.max(abs(results[(9,electric,t)]-results[(10,electric,t)]))
        print("N9->10 observable difference",electric,t,err)

# Gauge-invariant cut record at four equal strobe steps. P=one edge and Q
# complement, recorded in fresh TWO-LEVEL quantum pointers, no resets.
# Branch vectors are orthogonal by pointer history; the original gauge
# degrees remain in each branch, so this preserves non-Markov memory.
# In each branch total evolution is a product of physical unitary and
# gauge-invariant controlled copy. We compare full path entropy to pairwise
# Markov approximation and coherent zero-count record.
N=10;H,a,ef,depth,ss,lookup=build(N);P=a==rootedge
ini=np.zeros(len(ss),complex);ini[0]=1
def record(H,label):
    tau=Fr(1,8);branches={():ini}
    for n in range(1,5):
        nxt={}
        for hist,v in branches.items():
            w=expm_multiply(-1j*float(tau)*H,v)
            for bit,mask in [(1,P),(0,~P)]:
                q=w.copy();q[~mask]=0;nxt[hist+(bit,)]=q
        branches=nxt
        p={h:float(np.vdot(v,v).real) for h,v in branches.items()}
        assert abs(sum(p.values())-1)<1e-10
        changes=sum(x*sum(u!=v for u,v in zip((1,)+h,h)) for h,x in p.items())
        visits=sum(x*sum(h) for h,x in p.items())
        last=sum(x for h,x in p.items() if h[-1])
        print("record",label,n,"changes",changes,"visits",visits,"last root",last,
              "H history",Hsh(list(p.values())),"norm bound",tail(N,float(tau)*n))
    # Conditional probability at t4 for histories ending same bit but
    # differing earlier -> direct test of memory after gauge record.
    for h in [(1,1,1),(0,1,1),(1,0,0),(0,0,0)]:
        p0=p[h+(0,)]+p[h+(1,)]
        print("record conditional",label,h,"p(root next)",p[h+(1,)]/p0,"history probability",p0)
    # Gauge-invariant entropy after dephasing pointers is Shannon over
    # records; global pure state with coherent pointers has entropy zero.
record(H,"pure hopping")
record(H+diags(ef),"electric")
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauss_area.py

```python
#!/usr/bin/env python3
"""Stationary gauge-invariant crossing clock with exact short-time area coefficients.
Finite Z_M regulator of original U(1) electric labels, M>=2N+1; pure hopping.
Uniform tracial Gauss state (no temperature); no independent resetting of flux.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauss_clock.py").read_text().split("# Both pure hopping")[0])
from math import isqrt,lcm
from itertools import product
import numpy as np

def sharpen(H,dep,N,t,nmax=24):
    """Rigorous integer path-count upper bound on norm error.
    For every diagonal field and gauge-invariant diagonal pointer circuit,
    component norm <= positive semigroup path count.
    Duhamel residual outside BFS ball <=4||boundary||.
    """
    t=Fr(t);v=np.zeros(H.shape[0]);v[0]=1;tot=Fr(0)
    # n<=24: path counts <=4**24 <2**53, all sums float-exact integers.
    assert 4**nmax<2**53
    for n in range(nmax+1):
        if n>=N:
            q=sum(int(x)**2 for x in v[dep==N])
            r=isqrt(q)+(isqrt(q)**2<q)
            tot+=4*r*t**(n+1)/factorial(n+1)
        v=H@v
    # remaining n>nmax bounded by ||B||^n <=4^n.
    k=nmax+2;x=4*t
    tot+=x**k/factorial(k)/(1-x/(k+1))
    return tot

# Exact group action on tangent native vertices (conjugation of 2I).
qi={q:i for i,q in enumerate(Q)}
nl={v:i for i,v in enumerate(local)}
perms=set()
for g in Q:
    p=[]
    for v in local:
        q=half(qmul(half(qmul(g,Q[v])),conj(g)))
        p.append(nl[qi[q]])
    perms.add(tuple(p))
assert len(perms)==60
pe=[np.array([ei[tuple(sorted((p[i],p[j])))] for i,j in edges]) for p in sorted(perms)]
assert all(np.array_equal(BA[np.ix_(p,p)],BA) for p in pe)
rootperm=[next(p for p in pe if p[rootedge]==i) for i in range(30)]

# Derive full exact probability Taylor matrices T_{f,e}(t) for the
# matter-only first sample, flux traced. Unlike amplitudes these are
# nonnegative stochastic at finite t; coefficients can be signed.
coef={}
for k in (0,2,4,6,8,10):
    root=[Fr(0)]*30
    for n in range(k+1):
        m=k-n;w=Fr(-1 if ((n-m)//2)%2 else 1,factorial(n)*factorial(m))
        cnt=[0]*30
        for x,v in paths[n].items():
            cnt[x[0]]+=v*paths[m].get(x,0)
        root=[a+w*c for a,c in zip(root,cnt)]
    den=lcm(*(x.denominator for x in root));vec=np.array([int(x*den) for x in root],np.int64)
    mat=np.zeros((30,30),np.int64)
    for e,p in enumerate(rootperm):mat[p,e]=vec
    assert np.array_equal(mat,mat.T) and np.all(mat.sum(0)==(den if k==0 else 0))
    assert all(np.array_equal(mat[np.ix_(p,p)],mat) for p in pe)
    coef[k]=(mat,den)
    print("exact stochastic readout t coefficient",k,"denominator",den,"root vector",vec.tolist())

def cutdata(mask):
    q=np.array([int(mask[i])+int(mask[j]) for i,j in edges])
    ar=sum(mask[i]!=mask[j] for i,j in edges)
    changes=q[:,None]!=q[None,:]
    delta=(q[:,None]-q[None,:])**2
    activity=[Fr(int(np.sum(M*changes)),30*d) for M,d in coef.values()]
    flux2=[Fr(int(np.sum(M*delta)),30*d) for M,d in coef.values()]
    assert activity[1]==Fr(4*ar,30) and flux2[1]==activity[1]
    return ar,activity,flux2,q
# all 4096 cuts: exact area-law leading term, find higher-order shape
# dependence within same perimeter AND size, without cherry-picking data.
groups=defaultdict(list)
for bits in product((False,True),repeat=12):
    ar,c,fl,q=cutdata(bits)
    groups[(sum(bits),ar)].append((tuple(bits),c,fl))
for (v,ar),g in sorted(groups.items()):
    if v>6 or ar==0:continue
    c4=[x[1][2] for x in g];c6=[x[1][3] for x in g]
    print("cut group V,area,count",v,ar,len(g),"t4 range",str(min(c4)),str(max(c4)),
          "t6 range",str(min(c6)),str(max(c6)))
diffs=[((v,ar),g) for (v,ar),g in sorted(groups.items()) if v<=6 and len(set(x[1][2] for x in g))>1]
assert diffs
key,gg=diffs[0]
gmin=min(gg,key=lambda x:x[1][2]);gmax=max(gg,key=lambda x:x[1][2])
print("first equal-volume/perimeter distinct higher coefficients",key,tuple(np.flatnonzero(gmin[0])),[str(c) for c in gmin[1]],
      tuple(np.flatnonzero(gmax[0])),[str(c) for c in gmax[1]])

# One actual quantum state, reference 0, then rotation yields all
# starting matter sites in tracial regulator; no reset between samples.
N=8;H,a,ef,dep,ss,lookup=build(N);ini=np.zeros(len(ss),complex);ini[0]=1
for t in (Fr(1,8),Fr(1,4),Fr(1,2),Fr(1)):
    bound=sharpen(H,dep,N,t)
    print("rigorous sharpened Duhamel bound",N,t,"<=",float(bound),"numerator bits",bound.numerator.bit_length())
    if t<=Fr(1,2):assert float(bound)<tail(N,float(t))

# Three records including initial charge (2 physical intervals).
# Stationary tracial process on finite compact regulator. The relative
# flux translation gauge labels are not erased by recording q.
def conditional_mi(p):
    m01=p.sum(2);m12=p.sum(0);m1=m01.sum(0)
    s=0.
    for i,j,k in product(range(3),repeat=3):
        if p[i,j,k]>1e-15:s+=p[i,j,k]*np.log(p[i,j,k]*m1[j]/(m01[i,j]*m12[j,k]))
    return s
def readout_paths(q,tau):
    p=np.zeros((3,3,3))
    mat1=np.zeros((30,30))
    for e,p0 in enumerate(rootperm):
        qr=q[p0[a]]
        z=expm_multiply(-1j*tau*H,ini);i=q[e]
        for j in range(3):
            w=z*(qr==j);u=expm_multiply(-1j*tau*H,w)
            for k in range(3):p[i,j,k]+=np.sum(abs(u[qr==k])**2)/30
    assert abs(p.sum()-1)<1e-10
    return p

# Same V/perimeter comparison plus one vertex cap. Exact t² coefficient
# is shared between cut geometries; finite tick correction differs.
sets=[tuple([True]+[False]*11),gmin[0],gmax[0]]
seen=[]
for v in sets:
    if v in seen:continue
    seen.append(v);ar,co,fl,q=cutdata(v)
    tau=.125
    p=readout_paths(q,tau)
    pair=p.sum(2);rev=np.max(abs(p-p.transpose(2,1,0)))
    # For the full finite regulator exact time reversal by transpose U.
    # Here cut truncated path amplitudes; numerical tiny residual checked.
    assert rev <1e-9
    act=np.sum(pair*(np.arange(3)[:,None]!=np.arange(3)[None,:]))
    flux2=np.sum(pair*(np.arange(3)[:,None]-np.arange(3)[None,:])**2)
    signed=np.sum(pair*(np.arange(3)[:,None]-np.arange(3)[None,:]))
    assert abs(signed)<1e-9
    pred=sum(float(c)*tau**k for (k,c) in zip(coef,co));assert abs(pred-act)<1e-8
    cm=conditional_mi(p)
    h1=Hsh(pair.ravel())-Hsh(pair.sum(0));h2=Hsh(p.ravel())-Hsh(pair.ravel())
    assert abs(h1-h2-cm)<1e-10
    print("stationary cut",np.flatnonzero(v).tolist(),"area",ar,"tau",tau,"event activity",act,
          "signed",signed,"flux squared",flux2,"H1",h1,"H2",h2,"conditional MI",cm,
          "time reversal residual",rev,"path reversal EP exactly 0 in regulator")
    print("stationary cut pair",pair.tolist(),"path triples",p.tolist())
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauss_chiral.py

```python
#!/usr/bin/env python3
"""Physical Gauss-dressed circular preparation and signed flux detector."""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauss_area.py").read_text().split("# Derive full exact probability")[0])
from math import sqrt,pi
import numpy as np

face=next(f for f in faces if set(edges[rootedge])<=set(f))
tri_edges=[ei[tuple(sorted(e))] for e in combinations(face,2)]
other=[i for i in tri_edges if i!=rootedge]
def hop(s,i):return next(t for t in step(s) if t[0]==i)
s0=start;s1=hop(s0,other[0]);s2=hop(s1,other[1]);s3=hop(s2,rootedge)
gamma=np.array(list(s3[1]),int)-128
assert np.count_nonzero(gamma)==3 and gamma@gamma==3 and not np.any(div@gamma)
assert s3!=s0
phi_path=[gamma@(np.array(list(s[1]),int)-128) for s in (s0,s1,s2,s3)]
assert phi_path==[0,1,2,3]
print("Gauss-closed face loop",face,"edges",tri_edges,"cycle coefficients",gamma.tolist(),
      "electric circulation path",phi_path)
N=9;H,a,ef,dep,ss,lookup=build(N)
pidx=[lookup[s] for s in (s0,s1,s2)]
assert np.array_equal(H[pidx,:][:,pidx].toarray(),[[0,1,0],[1,0,1],[0,1,0]])
flux=np.array([gamma@(np.array(list(s[1]),int)-128) for s in ss])
P=flux>=2
z=np.zeros(len(ss),complex);z[pidx]=np.exp(2j*pi*np.arange(3)/3)/sqrt(3)
conjz=z.conj()
assert np.max(abs(abs(z)**2-abs(conjz)**2))==0
for HH,label in [(H,"pure hop"),(H+diags(ef),"electric")]:
    for sign,zz in [(1,z),(-1,conjz)]:
        dp=2*np.imag(zz.conj()*(HH@zz))
        assert abs(flux@dp+sign*2/sqrt(3))<1e-12
        assert abs(P@dp+sign/sqrt(3))<1e-12
        print("signed phase",label,sign,"initial circulation",float(flux@abs(zz)**2),
              "exact derivative circulation",float(flux@dp),"threshold probability derivative",float(P@dp))
    for t in (1/32,1/16,1/8,1/4,1/2):
        # Initial support radius <=2, so use N-2 rather than N in bound.
        ep=tail(N-2,t)
        vp=expm_multiply(-1j*t*HH,z);vm=expm_multiply(-1j*t*HH,conjz)
        assert max(abs(np.linalg.norm(v)-1) for v in (vp,vm))<1e-10
        assert abs(np.vdot(vp,HH@vp)-np.vdot(z,HH@z))<1e-9
        vals=[float(P@abs(v)**2) for v in (vp,vm)]
        assert vals[1]-vals[0]>2*ep # bounded gauge-invariant readout certified
        pp=[np.bincount(a,weights=abs(v)**2,minlength=30) for v in (vp,vm)]
        print("chiral detector",label,"t",t,"Pplus,Pminus",vals,"difference",vals[1]-vals[0],
              "rigorous trunc norm eps per state",ep,"circulation means",
              [float(flux@abs(v)**2) for v in (vp,vm)],"matter entropy",[Hsh(p) for p in pp])
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauge_ground.py

```python
#!/usr/bin/env python3
"""Exact Fourier induced determinant and canonical electric ground bound.
Conditional Hamiltonian H_E + logdet K(A), not native proof that
a Euclidean logdet is a Lorentzian potential or its scale is fixed.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauss_area.py").read_text().split("# Derive full exact probability")[0])
from math import isqrt
from scipy.sparse.linalg import eigsh
from scipy.sparse import coo_matrix
from fractions import Fraction as Fr
import numpy as np

vp=sorted(perms)
rot=[]
for dst in range(30):
    k=next(k for k,p in enumerate(pe) if p[rootedge]==dst)
    p=vp[k];em=pe[k]
    sign=[1 if p[i]<p[j] else -1 for i,j in edges]
    rot.append((em,sign))
def transform(f,em,sign):
    z=[0]*30
    for i,(m,s) in enumerate(zip(em,sign)):z[int(m)]=s*f[i]
    return tuple(z)
F=defaultdict(Fr);zero=(0,)*30
# Trace closed matter walks in every root; nonzero Gauss-neutral flux
# labels are exactly Fourier coefficients on compact gauge quotient.
for n in range(3,11):
    cn=Fr((-1)**(n+1),n*17**n)
    count=defaultdict(int)
    for (e,f),v in paths[n].items():
        if e!=rootedge:continue
        x=tuple(a-128 for a in f)
        for em,sign in rot:count[transform(x,em,sign)]+=v
    assert sum(count.values())==int(np.trace(np.linalg.matrix_power(BA,n)))
    assert all(count[x]==count[tuple(-a for a in x)] for x in count)
    for x,v in count.items():F[x]+=cn*v
    print("logdet series n",n,"closed trace",sum(count.values()),"distinct flux modes",len(count),"nonconstant",sum(1 for x in count if x!=zero))
F.pop(zero,None);F={x:c for x,c in F.items() if c}
assert all(not np.any(div@np.array(x)) for x in F)
assert all(F[x]==F[tuple(-a for a in x)] for x in F)
faces_flux=[]
for i,j,k in faces:
    f=[0]*30
    for u,v in [(i,j),(j,k),(k,i)]:
        f[ei[tuple(sorted((u,v)))]]=1 if u<v else -1
    faces_flux.append(tuple(f))
assert len(set(faces_flux))==20 and all(x in F for x in faces_flux)
coeffs=[F[x] for x in faces_flux];assert len(set(coeffs))==1
vf=coeffs[0]
assert vf>0
bound=Fr(30,11)*Fr(4,17)**11/(1-Fr(4,17))
delta=sum(abs(c) for c in F.values())+2*bound
def sqrt_up(x,den=10**18):
    a=(x.numerator*den**2+x.denominator-1)//x.denominator
    k=isqrt(a);return Fr(k+(k*k<a),den)
def sqrt_lo(x,den=10**18):
    return Fr(isqrt(x.numerator*den**2//x.denominator),den)
en=lambda x:Fr(sum(a*a for a in x),2)
assert min(en(x) for x in F)==Fr(3,2)
eps=Fr(3,2)
a=sqrt_up(sum(c*c for c in F.values()))+bound
assert delta<eps/2
emax=a*a/(eps-delta)
u=a/(eps-delta)
diff=a*(delta+emax)/(eps*(eps-delta))
# Ground |psi>=(|0>+u_vec)/sqrt(1+||u||²).
# First order cos F = -2 v_face/eps. Tail in coefficient <=bound,
# numerator error <=2||u-u1||+||u||²; denom correction bounded.
lead=-2*vf/eps
err=2*bound/eps+2*diff+u*u
lo=lead-err;hi=(lead+err)/(1+u*u) if lead+err<0 else lead+err
assert hi<0
v1lo=sqrt_lo(sum((c/en(x))**2 for x,c in F.items()))-bound/eps
ulower=max(Fr(0),v1lo-diff)
elo=eps*ulower**2/(1+u*u)
ehi=u*a+delta*u*u
print("exact Fourier support",len(F),"face coefficient",str(vf),"float",float(vf),
      "leading n3 coefficient",str(Fr(1,17**3)))
print("rigorous remainder uncentered L∞",float(bound),"centered potential norm",float(delta),
      "vacuum coupling norm",float(a),"ground energy lower bound",-float(emax),
      "vacuum complement amplitude bound",float(u),"first order remainder",float(diff))
print("RIGOROUS ground cos face interval",float(lo),float(hi),"electric E interval",float(elo),float(ehi),
      "first order cos",float(lead))

# Independent Ritz control: span vacuum plus V_10 Fourier modes with
# electric energy <=3. Matrix elements exact before conversion; full V has tail
# controlled by norm (above proof, not by Ritz).
states=[zero]+sorted(x for x in F if en(x)<=3);index={x:i for i,x in enumerate(states)}
r=[];c=[];val=[]
for i,x in enumerate(states):
    if i:r.append(i);c.append(i);val.append(float(en(x)))
    for j,z in enumerate(states):
        y=tuple(a-b for a,b in zip(z,x))
        if y in F:r.append(j);c.append(i);val.append(float(F[y]))
H=coo_matrix((val,(r,c)),shape=(len(states),len(states))).tocsr()
assert np.max(abs((H-H.T).data),initial=0)<1e-15
ee,Z=eigsh(H,k=2,which="SA",v0=np.eye(1,len(states),0).ravel(),tol=1e-12)
v=Z[:,np.argmin(ee)];v*=np.sign(v[0])
assert abs(np.linalg.norm(v)-1)<1e-12
e_el=sum(float(en(x))*w*w for x,w in zip(states,v))
def cosobs(g):
    return sum(v[i]*v[index[z]] for i,x in enumerate(states)
               if (z:=tuple(a+b for a,b in zip(x,g))) in index)
vals=[cosobs(g) for g in faces_flux]
assert max(vals)-min(vals)<1e-10
assert float(lo)<vals[0]<float(hi) and float(elo)<e_el<float(ehi)
print("Ritz dimension",len(states),"nnz",H.nnz,"lowest eig",ee.tolist(),
      "cos face",vals[0],"electric E",e_el,"vacuum probability",float(v[0]**2))
print("ALL REACHED ASSERTIONS PASSED; conditional canonical gauge Hamiltonian")
```

### entropy_edge_gauge_ground_events.py

```python
#!/usr/bin/env python3
"""Stationary gauge ground: current variance, charge-cut area and meter cost.
Uses gauge ground certificate (conditional Lorentzian interpretation).
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauge_ground.py").read_text())
from fractions import Fraction as Fr
import numpy as np

# Unique ground inherits A5 edge transitivity. One link suffices,
# verify all Fourier coefficient norms exactly equivalent.
def values(l):
    fw=[(x,c) for x,c in F.items() if x[l]]
    return (sum(c*c for x,c in fw),sum((c/en(x))**2 for x,c in fw),
            sum((x[l]*c)**2 for x,c in fw),sum(abs(x[l]*c) for x,c in fw))
vv=[values(l) for l in range(30)]
assert all(z==vv[0] for z in vv)
b0,p0,j0,j1=vv[0]
# Ground distance from electric vacuum <=u. Event amplitude map A:
# psi -> tuple_(m != n) P_n V P_m psi has norm <=||V||, by orthogonality.
meter_err=delta*u+bound
a_lo=max(Fr(0),sqrt_lo(b0)-meter_err)**2
a_hi=(sqrt_up(b0)+meter_err)**2
# Ground marginal electric flux nonzero probability on that link.
flerr=bound/eps+diff
p_lo=max(Fr(0),sqrt_lo(p0)-flerr)**2/(1+u*u)
p_hi=(sqrt_up(p0)+flerr)**2
assert p_lo>0 and p_hi<Fr(1,2)
# Energy cost of dephasing first measurement, from spectral gap and
# retained ground fidelity sum p_m^2 <= (1-p)^2+p^2.
gap=eps-2*delta
costlo=gap*2*p_lo*(1-p_hi)
# Upper bound via off-diagonal potential expectation: ||V_off||<=2delta,
# vacuum offdiag vector norm <=sqrt(b0)+tail; cross and quadratic terms.
costhi=2*u*(sqrt_up(b0)+bound)+2*delta*u*u
assert a_lo>0 and costlo>0
# J=i[H,E_l] is multiplication by derivative of V, Fourier coeff
# -i gamma_l v_gamma. Tail derivative <=30 sum_(n>=11) (4/17)^n.
dertail=30*Fr(4,17)**11/(1-Fr(4,17))
jerr=(j1+dertail)*u+dertail
jslo=max(Fr(0),sqrt_lo(j0)-jerr)**2
jshi=(sqrt_up(j0)+jerr)**2
assert jslo>0
print("rigorous per-link short-time two-measurement event coefficient interval",float(a_lo),float(a_hi))
print("rigorous per-link nonzero electric flux probability",float(p_lo),float(p_hi))
print("rigorous first Lüders meter energy-injection interval",float(costlo),float(costhi))
print("rigorous stationary mean-square electric current interval",float(jslo),float(jshi))
print("mean current exactly zero by stationarity and reflection; no strong measurement entropy assigned to equilibrium alone")

# In a closed physical Gauss state div E=0. The signed cut flux is
# exactly zero for every configuration, yet positive cut electric energy
# scales with number of primal links by edge transitivity.
for ar in (5,10,20,30):
    print("cut size",ar,"rigorous electric boundary energy",float(elo*ar/30),float(ehi*ar/30),
          "current variance sum",float(jslo*ar),float(jshi*ar),
          "leading sum individual link event coefficients",float(a_lo*ar),float(a_hi*ar))
# Note ar=30 is a full-link reference, not a realizable separating cut.

# Ritz comparison (basis electric energy <=3 as prior); use V_10
# restricted matrix. Meter coefficient is projected Hilbert result.
Elink=np.array([x[0] for x in states])
diagH=np.array([float(en(x)) for x in states])
co=H.tocoo();same=Elink[co.row]==Elink[co.col]
off=coo_matrix((co.data[~same],(co.row[~same],co.col[~same])),shape=H.shape).tocsr()
current=coo_matrix((1j*co.data*(Elink[co.col]-Elink[co.row]),(co.row,co.col)),shape=H.shape).tocsr()
meter=0.;entp=[]
for m in sorted(set(Elink)):
    pm=Elink==m;w=v*pm
    meter+=np.linalg.norm((H@w)[~pm])**2
    entp.append(np.vdot(w,w).real)
cost=-float(v@(off@v))
jvar=float(np.linalg.norm(current@v)**2)
pnz=float(np.sum(v[Elink!=0]**2))
assert float(a_lo)<meter<float(a_hi)
assert float(p_lo)<pnz<float(p_hi)
assert float(costlo)<cost<float(costhi)
assert float(jslo)<jvar<float(jshi)
print("Ritz meter coefficient",meter,"nonzero link probability",pnz,"measurement energy cost",cost,
      "current variance",jvar,"record Shannon entropy",Hsh(entp))
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauge_boundary_entropy.py

```python
#!/usr/bin/env python3
"""Same stationary ground: joint electric boundary readout, not a horizon law."""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauge_ground_events.py").read_text())
from math import log
import numpy as np

# Exact sign-neutral flux constraint implies sum signed flux across
# cut is zero. Each crossing triangular face has exactly two cut links.
# There is no physical area unit: count only original links.
m2=2*ehi/30;z=float(m2)/2
def binary(p):
    p=float(p);return -p*log(p)-(1-p)*np.log1p(-p)
# Entropy bound (diagnostic test distribution e^-a k², not temperature).
sl=binary(p_lo)
su=float(m2)*log(2/float(m2))+float(m2)/(1-z**3)
print("one-link record entropy interval from variance and binary coarse readout (floating evaluation of exact bounds)",sl,su)
for vertices in [(0,), (10,11), (9,10), tuple([0]+[j for j in range(12) if (min(0,j),max(0,j)) in ei])]:
    reg=set(vertices)
    cut=[l for l,(i,j) in enumerate(edges) if (i in reg)!=(j in reg)]
    orient=[1 if edges[l][0] in reg else -1 for l in cut]
    assert all(sum(s*x[l] for s,l in zip(orient,cut))==0 for x in states)
    intersect=[f for f in faces if 0<len(set(f)&reg)<3]
    assert len(intersect)==len(cut)
    d0=sum((c/en(x))**2 for x,c in F.items() if any(x[l] for l in cut))
    pmin=max(Fr(0),sqrt_lo(d0)-flerr)**2/(1+u*u)
    pmax=(sqrt_up(d0)+flerr)**2
    # use physical constraint at least two nonzero links per nonzero cut
    pmax=min(pmax,len(cut)*p_hi/2)
    hist=defaultdict(float)
    for x,w in zip(states,v):hist[tuple(x[l] for l in cut)]+=w*w
    q=1-hist[(0,)*len(cut)]
    ent=Hsh(list(hist.values()))
    assert float(pmin)<q<float(pmax)
    assert binary(pmin)<ent<len(cut)*su
    single=[]
    for l in cut:
        hh=defaultdict(float)
        for x,w in zip(states,v):hh[x[l]]+=w*w
        single.append(Hsh(list(hh.values())))
    print("ground boundary vertices",vertices,"cut links",len(cut),"face crossing count",len(intersect),
          "rigorous nonzero boundary probability",float(pmin),float(pmax),"Ritz probability",q,
          "joint record H",ent,"sum marginal H",sum(single),"mutual-information deficit",sum(single)-ent,
          "H per edge",ent/len(cut),"entropy bounds",binary(pmin),len(cut)*su)
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_edge_gauge_meter_ticks.py

```python
#!/usr/bin/env python3
"""Two readouts of the SAME ground state; record entropy and measurement work."""
from pathlib import Path
exec(Path(__file__).with_name("entropy_edge_gauge_ground_events.py").read_text())
ms=sorted(set(Elink));eg=float(v@(H@v))
for tau in (1/32,1/8,1/2,1.):
    P=np.zeros((len(ms),len(ms)));postE=0.
    for i,m in enumerate(ms):
        z=expm_multiply(-1j*tau*H,v*(Elink==m))
        for j,n in enumerate(ms):
            zz=z*(Elink==n)
            P[i,j]=np.vdot(zz,zz).real
            postE+=float(np.vdot(zz,H@zz).real)
    assert abs(P.sum()-1)<1e-10
    act=P.sum()-np.trace(P)
    if tau==1/32:assert abs(act/tau**2-meter)<1e-9
    ground_same=np.linalg.norm(expm_multiply(-1j*tau*H,v)-np.exp(-1j*tau*eg)*v)
    assert ground_same<1e-10
    z=ms.index(0)
    print("same gauge ground two-time meter tau",tau,"outcomes",ms,"activity",act,
          "activity/t²",act/tau**2,"0->nonzero",P[z,:].sum()-P[z,z],
          "nonzero->0",P[:,z].sum()-P[z,z],"H history",Hsh(P.ravel()),
          "H first",Hsh(P.sum(1)),"energy after first",eg+cost,
          "energy after both",postE,"unmeasured stationary residual",ground_same)
print("ALL REACHED ASSERTIONS PASSED; finite Ritz readout, not independent thermodynamic entropy")
```

## Captured successful stdout

### Gauss clock

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
Gauss BFS 7 dimension 4117 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700} max electric E 8.5 degree bounds 1.0 4.0
evolution N,electric,t 7 0 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390265422401207, 0.9390261269146627, 0.030847475107081936, 0.3173043015249792, 0.0, 0.9390265422401207] boundary prob 2.8118483269218685e-17 Dyson norm bound 2.0516018907563026e-07
evolution N,electric,t 7 0 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7735090367262523, 0.7734840337304734, 0.11876364627137599, 0.8864652737370627, 0.0, 0.7735090367262523] boundary prob 4.4744405095271807e-13 Dyson norm bound 5.5803571428571434e-05
evolution N,electric,t 7 0 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.32396296752729237, 0.32271417110841094, 0.4119460008731928, 1.9164782298477183, 0.0, 0.32396296752729237] boundary prob 6.520579127564877e-09 Dyson norm bound 0.016326530612244896
evolution N,electric,t 7 0 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.039871667732902134, 0.01182875819739071, 1.0902873911351902, 2.8761838587311033, 0.0, 0.09332794543611705] boundary prob 6.640887765843123e-05 Dyson norm bound 2.0
evolution N,electric,t 7 1 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390462065288582, 0.9390457916063005, 0.030837408467740152, 0.3172213853945087, 1.3183898417423734e-16, 0.9390462065288582] boundary prob 2.804726420688582e-17 Dyson norm bound 2.0516018907563026e-07
evolution N,electric,t 7 1 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7737929615240403, 0.7737680535975463, 0.11860740173285937, 0.885635719088548, -6.938893903907228e-16, 0.7737929615240403] boundary prob 4.4293638130688155e-13 Dyson norm bound 5.5803571428571434e-05
evolution N,electric,t 7 1 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.3269511288582202, 0.32571974563860406, 0.4096994247170535, 1.9115508670439736, -9.488937413593135e-16, 0.3269511288582202] boundary prob 6.26364451165001e-09 Dyson norm bound 0.016326530612244896
evolution N,electric,t 7 1 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.04889563995648644, 0.021797255070039153, 1.0619144791509993, 2.8630058420792195, 1.4918621893400541e-15, 0.09567857076759924] boundary prob 5.681784911547637e-05 Dyson norm bound 2.0
Gauss BFS 9 dimension 33255 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646, 9: 21492} max electric E 13.5 degree bounds 1.0 4.0
evolution N,electric,t 9 0 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390265422401207, 0.9390261269146627, 0.030847475107081936, 0.3173043015249792, 0.0, 0.9390265422401207] boundary prob 1.2994687841009384e-23 Dyson norm bound 5.638588382884017e-10
evolution N,electric,t 9 0 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7735090367262523, 0.7734840337304734, 0.11876364627137603, 0.8864652737370636, 0.0, 0.7735090367262523] boundary prob 3.3234623388124367e-18 Dyson norm bound 6.062610229276895e-07
evolution N,electric,t 9 0 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.32396296752821835, 0.3227141711084189, 0.4119460008942319, 1.9164782298547232, 0.0, 0.32396296752821835] boundary prob 7.891599308705528e-13 Dyson norm bound 0.0006897903194199491
evolution N,electric,t 9 0 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.0398717115650701, 0.011828758109287763, 1.090288343246406, 2.8761840377192534, 0.0, 0.0933279269565317] boundary prob 1.387102666520771e-07 Dyson norm bound 0.9081582262534643
evolution N,electric,t 9 1 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390462065288577, 0.9390457916063001, 0.030837408467740145, 0.31722138539450917, 2.5326962749261384e-16, 0.9390462065288577] boundary prob 1.2950707693235291e-23 Dyson norm bound 5.638588382884017e-10
evolution N,electric,t 9 1 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7737929615240408, 0.7737680535975467, 0.11860740173285907, 0.8856357190885467, -6.994405055138486e-15, 0.7737929615240408] boundary prob 3.2788125439688238e-18 Dyson norm bound 6.062610229276895e-07
evolution N,electric,t 9 1 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.32695112885884775, 0.3257197456386091, 0.40969942473758, 1.9115508670506374, 1.734723475976807e-16, 0.32695112885884775] boundary prob 7.480098188138145e-13 Dyson norm bound 0.0006897903194199491
evolution N,electric,t 9 1 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.04889564203580144, 0.021797255019930586, 1.0619153368474645, 2.863005959512684, -3.795574965437254e-15, 0.09567856505630529] boundary prob 1.1289549122546526e-07 Dyson norm bound 0.9081582262534643
Gauss BFS 10 dimension 93149 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646, 9: 21492, 10: 59894} max electric E 17.0 degree bounds 1.0 4.0
evolution N,electric,t 10 0 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390265422401207, 0.9390261269146627, 0.030847475107081936, 0.3173043015249792, 0.0, 0.9390265422401207] boundary prob 6.334903516539353e-27 Dyson norm bound 2.5528643055816968e-11
evolution N,electric,t 10 0 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7735090367262523, 0.7734840337304734, 0.11876364627137603, 0.8864652737370636, 0.0, 0.7735090367262523] boundary prob 6.4923077438627905e-21 Dyson norm bound 5.465914556823648e-08
evolution N,electric,t 10 0 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.32396296752821835, 0.3227141711084189, 0.4119460008942259, 1.9164782298547032, 0.0, 0.32396296752821835] boundary prob 6.210863000885926e-15 Dyson norm bound 0.00012313612313612313
evolution N,electric,t 10 0 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.03987171161162729, 0.011828758109280173, 1.090288344439195, 2.876184037847867, 0.0, 0.09332792694156601] boundary prob 4.497728846604601e-09 Dyson norm bound 0.3152284752284752
evolution N,electric,t 10 1 0.125 root,zeroE,meanE,Sedge,energy,maxedge [0.9390462065288577, 0.9390457916063001, 0.03083740846774016, 0.3172213853945093, -2.7755575615628914e-17, 0.9390462065288577] boundary prob 6.310428551765276e-27 Dyson norm bound 2.5528643055816968e-11
evolution N,electric,t 10 1 0.25 root,zeroE,meanE,Sedge,energy,maxedge [0.7737929615240409, 0.7737680535975469, 0.11860740173285912, 0.8856357190885468, -6.841749389252527e-15, 0.7737929615240409] boundary prob 6.3928469859545826e-21 Dyson norm bound 5.465914556823648e-08
evolution N,electric,t 10 1 0.5 root,zeroE,meanE,Sedge,energy,maxedge [0.32695112885884825, 0.3257197456386096, 0.4096994247375735, 1.911550867050634, -1.1032841307212493e-14, 0.32695112885884825] boundary prob 5.84308036233144e-15 Dyson norm bound 0.00012313612313612313
evolution N,electric,t 10 1 1.0 root,zeroE,meanE,Sedge,energy,maxedge [0.04889564204747293, 0.02179725501993058, 1.061915337852796, 2.8630059595838118, 5.551115123125783e-16, 0.0956785650580826] boundary prob 3.5603699557957805e-09 Dyson norm bound 0.3152284752284752
N9->10 observable difference False 0.25 0.0
N9->10 observable difference False 0.5 1.9984014443252818e-14
N9->10 observable difference False 1.0 1.1927889786988999e-09
N9->10 observable difference True 0.25 1.5265566588595902e-16
N9->10 observable difference True 0.5 1.1206313654810174e-14
N9->10 observable difference True 1.0 1.005331373704621e-09
Gauss BFS 10 dimension 93149 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646, 9: 21492, 10: 59894} max electric E 17.0 degree bounds 1.0 4.0
record pure hopping 1 changes 0.06097345775987799 visits 0.9390265422401218 last root 0.9390265422401218 H history 0.22963766720570591 norm bound 2.5528643055816968e-11
record pure hopping 2 changes 0.12178898726599569 visits 1.8243572235693548 last root 0.8853306813292332 H history 0.458839874103762 norm bound 5.465914556823648e-08
record pure hopping 3 changes 0.18203485017291646 visits 2.661970422016335 last root 0.8376131984469802 H history 0.6864306833888065 norm bound 4.953019915352505e-06
record pure hopping 4 changes 0.24117134396151824 visits 3.4565757683752385 last root 0.7946053463589065 H history 0.9107502318862276 norm bound 0.00012313612313612313
record conditional pure hopping (1, 1, 1) p(root next) 0.9390265422406956 history probability 0.8280062295365815
record conditional pure hopping (0, 1, 1) p(root next) 0.9390265441019244 history probability 0.0033427788980635894
record conditional pure hopping (1, 0, 0) p(root next) 0.05088358761121993 history probability 0.05391291631043756
record conditional pure hopping (0, 0, 0) p(root next) 0.039811330253515215 history probability 0.0544922123479909
record electric 1 changes 0.060953793471140216 visits 0.9390462065288595 last root 0.9390462065288595 H history 0.22958389369724283 norm bound 2.5528643055816968e-11
record electric 2 changes 0.12174996443427433 visits 1.8244117273478766 last root 0.8853655208190165 H history 0.45873312080098005 norm bound 5.465914556823648e-08
record electric 3 changes 0.18197809607560314 visits 2.662072607647727 last root 0.837660880299851 H history 0.6862754834344764 norm bound 4.953019915352505e-06
record electric 4 changes 0.2411016988466679 visits 3.4567398813629335 last root 0.794667273715209 H history 0.9105614611358748 norm bound 0.00012313612313612313
record conditional electric (1, 1, 1) p(root next) 0.9390462077440203 history probability 0.8280582495447066
record conditional electric (0, 1, 1) p(root next) 0.9390463219512248 history probability 0.003340885194060902
record conditional electric (1, 0, 0) p(root next) 0.0508903078714663 history probability 0.053897532858090035
record conditional electric (0, 0, 0) p(root next) 0.039875246468980954 history probability 0.05447520076180539
ALL REACHED ASSERTIONS PASSED
```

### stationary area

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
exact stochastic readout t coefficient 0 denominator 1 root vector [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
exact stochastic readout t coefficient 2 denominator 1 root vector [-4, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
exact stochastic readout t coefficient 4 denominator 12 root vector [76, 3, 3, -25, -25, 0, 0, 0, 0, 0, 3, 3, -25, -25, 0, 0, 0, 0, 0, 3, 0, 0, 3, 0, 3, 0, 3, 0, 0, 0]
exact stochastic readout t coefficient 6 denominator 180 root vector [-936, -60, -60, 344, 344, 0, 0, 0, 0, 0, -60, -60, 344, 344, 0, 0, 0, 0, 10, -65, 5, 10, -65, 5, -65, 5, -65, 5, 10, 10]
exact stochastic readout t coefficient 8 denominator 20160 root vector [52604, 4172, 4172, -20494, -20494, 0, 105, 105, 35, 35, 4172, 4172, -20494, -20494, 105, 105, 35, 35, -1246, 4865, -588, -1246, 4865, -588, 4865, -588, 4865, -588, -1246, -1246]
exact stochastic readout t coefficient 10 denominator 604800 root vector [-534768, -47721, -47721, 215829, 215829, 168, -2772, -2772, -784, -784, -47721, -47721, 215829, 215829, -2772, -2772, -784, -784, 19496, -59166, 8768, 19496, -59166, 8768, -59166, 8768, -59166, 8768, 19496, 19496]
cut group V,area,count 1 5 12 t4 range -8/9 -8/9 t6 range 92/135 92/135
cut group V,area,count 2 8 30 t4 range -67/45 -67/45 t6 range 796/675 796/675
cut group V,area,count 2 10 36 t4 range -86/45 -16/9 t6 range 184/135 202/135
cut group V,area,count 3 9 20 t4 range -3/2 -3/2 t6 range 82/75 82/75
cut group V,area,count 3 11 60 t4 range -191/90 -191/90 t6 range 1147/675 1147/675
cut group V,area,count 3 13 120 t4 range -119/45 -113/45 t6 range 1346/675 1451/675
cut group V,area,count 3 15 20 t4 range -46/15 -46/15 t6 range 22/9 22/9
cut group V,area,count 4 10 30 t4 range -74/45 -74/45 t6 range 163/135 163/135
cut group V,area,count 4 12 60 t4 range -13/6 -13/6 t6 range 368/225 368/225
cut group V,area,count 4 14 180 t4 range -26/9 -239/90 t6 range 1393/675 3221/1350
cut group V,area,count 4 16 195 t4 range -307/90 -146/45 t6 range 1772/675 1907/675
cut group V,area,count 4 18 30 t4 range -59/15 -59/15 t6 range 244/75 244/75
cut group V,area,count 5 11 60 t4 range -82/45 -82/45 t6 range 1799/1350 1799/1350
cut group V,area,count 5 13 60 t4 range -104/45 -104/45 t6 range 1181/675 1181/675
cut group V,area,count 5 15 252 t4 range -19/6 -44/15 t6 range 209/90 239/90
cut group V,area,count 5 17 300 t4 range -329/90 -311/90 t6 range 1849/675 4133/1350
cut group V,area,count 5 19 120 t4 range -194/45 -77/18 t6 range 2453/675 4951/1350
cut group V,area,count 6 10 12 t4 range -29/18 -29/18 t6 range 323/270 323/270
cut group V,area,count 6 12 80 t4 range -61/30 -2 t6 range 328/225 661/450
cut group V,area,count 6 14 120 t4 range -118/45 -118/45 t6 range 1378/675 1378/675
cut group V,area,count 6 16 300 t4 range -146/45 -28/9 t6 range 1637/675 3529/1350
cut group V,area,count 6 18 340 t4 range -59/15 -19/5 t6 range 78/25 83/25
cut group V,area,count 6 20 72 t4 range -85/18 -211/45 t6 range 551/135 1111/270
first equal-volume/perimeter distinct higher coefficients (2, 10) (np.int64(10), np.int64(11)) ['0', '4/3', '-86/45', '202/135', '-4583/6300', '77969/324000'] (np.int64(9), np.int64(10)) ['0', '4/3', '-16/9', '184/135', '-253/378', '25687/113400']
Gauss BFS 8 dimension 11763 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646} max electric E 11.0 degree bounds 1.0 4.0
rigorous sharpened Duhamel bound 8 1/8 <= 8.324904466000908e-12 numerator bits 126
rigorous sharpened Duhamel bound 8 1/4 <= 4.308836387442045e-09 numerator bits 108
rigorous sharpened Duhamel bound 8 1/2 <= 2.303819411667335e-06 numerator bits 93
rigorous sharpened Duhamel bound 8 1 <= 0.001401510814168044 numerator bits 76
stationary cut [0] area 5 tau 0.125 event activity 0.010202232853745007 signed 8.673617379884035e-19 flux squared 0.010202232853745007 H1 0.05388810129755889 H2 0.05361085874963889 conditional MI 0.00027724254791989644 time reversal residual 2.6020852139652106e-18 path reversal EP exactly 0 in regulator
stationary cut pair [[0.8282322169064608, 0.005101116426872503, 0.0], [0.005101116426872504, 0.1615655502397942, 0.0], [0.0, 0.0, 0.0]] path triples [[[0.8233572589944332, 0.004874957912027492, 0.0], [0.00023097410981343566, 0.004870142317059067, 0.0], [0.0, 0.0, 0.0]], [[0.004874957912027489, 0.00022615851484501478, 0.0], [0.004870142317059066, 0.15669540792273512, 0.0], [0.0, 0.0, 0.0]], [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]]
stationary cut [10, 11] area 10 tau 0.125 event activity 0.0203724182528785 signed 0.0 flux squared 0.0203724182528785 H1 0.09825869332404014 H2 0.09792442872142504 conditional MI 0.0003342646026152104 time reversal residual 5.204170427930421e-18 path reversal EP exactly 0 in regulator
stationary cut pair [[0.6564804575402272, 0.01018620912643925, 0.0], [0.01018620912643925, 0.3231471242068941, 0.0], [0.0, 0.0, 0.0]] path triples [[[0.6468107602409774, 0.009669697299249849, 0.0], [0.0005194264677942529, 0.009666782658644997, 0.0], [0.0, 0.0, 0.0]], [[0.009669697299249843, 0.0005165118271894059, 0.0], [0.009666782658644998, 0.3134803415482491, 0.0], [0.0, 0.0, 0.0]], [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]]
stationary cut [9, 10] area 10 tau 0.125 event activity 0.02040446516267961 signed 0.0 flux squared 0.02040446516267961 H1 0.09838081323167569 H2 0.09815339116147292 conditional MI 0.0002274220702028967 time reversal residual 5.204170427930421e-18 path reversal EP exactly 0 in regulator
stationary cut pair [[0.6564644340853267, 0.010202232581339805, 0.0], [0.010202232581339805, 0.3231311007519935, 0.0], [0.0, 0.0, 0.0]] path triples [[[0.6467145701510182, 0.00974986393430859, 0.0], [0.0004619491946678456, 0.009740283386671959, 0.0], [0.0, 0.0, 0.0]], [[0.009749863934308585, 0.00045236864703121965, 0.0], [0.009740283386671962, 0.31339081736532154, 0.0], [0.0, 0.0, 0.0]], [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]]
ALL REACHED ASSERTIONS PASSED
```

### chiral

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
Gauss-closed face loop (0, 2, 8) edges [0, 3, 12] cycle coefficients [-1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] electric circulation path [np.int64(0), np.int64(1), np.int64(2), np.int64(3)]
Gauss BFS 9 dimension 33255 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646, 9: 21492} max electric E 13.5 degree bounds 1.0 4.0
signed phase pure hop 1 initial circulation 1.0000000000000002 exact derivative circulation -1.1547005383792521 threshold probability derivative -0.5773502691896261
signed phase pure hop -1 initial circulation 1.0000000000000002 exact derivative circulation 1.1547005383792521 threshold probability derivative 0.5773502691896261
chiral detector pure hop t 0.03125 Pplus,Pminus [0.3154742264669657, 0.3515175374734355] difference 0.03604331100646979 rigorous trunc norm eps per state 2.9982215681786028e-12 circulation means [0.9639390868590052, 1.0360609131409955] matter entropy [1.1131229903880444, 1.1131229903880442]
chiral detector pure hop t 0.0625 Pplus,Pminus [0.2980605542844906, 0.36990143292861866] difference 0.07184087864412808 rigorous trunc norm eps per state 7.785096460459184e-10 circulation means [0.9280187161588824, 1.0719812838411178] matter entropy [1.1458013465448758, 1.1458013465448755]
chiral detector pure hop t 0.125 Pplus,Pminus [0.26501490468346517, 0.4067527915103675] difference 0.1417378868269023 rigorous trunc norm eps per state 2.0516018907563026e-07 circulation means [0.8571519492205864, 1.1428480507794125] matter entropy [1.24394650421592, 1.2439465042159197]
chiral detector pure hop t 0.25 Pplus,Pminus [0.2086144945791962, 0.4772248162473667] difference 0.26861032166817045 rigorous trunc norm eps per state 5.5803571428571434e-05 circulation means [0.7229140038381473, 1.2770859961618544] matter entropy [1.5088998729013254, 1.5088998729013257]
chiral detector pure hop t 0.5 Pplus,Pminus [0.1444533796374124, 0.5822191707784572] difference 0.4377657911410448 rigorous trunc norm eps per state 0.016326530612244896 circulation means [0.5058972075506645, 1.4941027924490133] matter entropy [2.109404884204164, 2.109404884204272]
signed phase electric 1 initial circulation 1.0000000000000002 exact derivative circulation -1.154700538379252 threshold probability derivative -0.577350269189626
signed phase electric -1 initial circulation 1.0000000000000002 exact derivative circulation 1.154700538379252 threshold probability derivative 0.577350269189626
chiral detector electric t 0.03125 Pplus,Pminus [0.3153980722952115, 0.3514311264692774] difference 0.03603305417406588 rigorous trunc norm eps per state 2.9982215681786028e-12 circulation means [0.9637779676830449, 1.0358968621719924] matter entropy [1.1131132777190176, 1.113130803292497]
chiral detector electric t 0.0625 Pplus,Pminus [0.2977773672310603, 0.36953669593623634] difference 0.07175932870517604 rigorous trunc norm eps per state 7.785096460459184e-10 circulation means [0.9273821426955926, 1.0713213698191133] matter entropy [1.1457202795951718, 1.145858499213963]
chiral detector electric t 0.125 Pplus,Pminus [0.26405580420397573, 0.4051572108531151] difference 0.1411014066491394 rigorous trunc norm eps per state 2.0516018907563026e-07 circulation means [0.8546836404924323, 1.140196598331659] matter entropy [1.2432821970732615, 1.2443317175140334]
chiral detector electric t 0.25 Pplus,Pminus [0.20609516354409818, 0.47009448180560276] difference 0.2639993182615046 rigorous trunc norm eps per state 5.5803571428571434e-05 circulation means [0.7138552694171303, 1.2666693108907447] matter entropy [1.5040055753353387, 1.5109319472061036]
chiral detector electric t 0.5 Pplus,Pminus [0.14136615917588827, 0.554470830126252] difference 0.41310467095036374 rigorous trunc norm eps per state 0.016326530612244896 circulation means [0.47757126805449146, 1.4575537835133434] matter entropy [2.083494811820917, 2.111523629742609]
ALL REACHED ASSERTIONS PASSED
```

### canonical ground

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
logdet series n 3 closed trace 120 distinct flux modes 40 nonconstant 40
logdet series n 4 closed trace 840 distinct flux modes 1 nonconstant 0
logdet series n 5 closed trace 1920 distinct flux modes 64 nonconstant 64
logdet series n 6 closed trace 8520 distinct flux modes 281 nonconstant 280
logdet series n 7 closed trace 26880 distinct flux modes 304 nonconstant 304
logdet series n 8 closed trace 105480 distinct flux modes 701 nonconstant 700
logdet series n 9 closed trace 376320 distinct flux modes 2304 nonconstant 2304
logdet series n 10 closed trace 1441800 distinct flux modes 5297 nonconstant 5296
exact Fourier support 7600 face coefficient 24913426/118587876497 float 0.00021008408899732893 leading n3 coefficient 1/4913
rigorous remainder uncentered L∞ 4.3647151704573135e-07 centered potential norm 0.008434277446331481 vacuum coupling norm 0.0013291300761027528 ground energy lower bound -1.1843841223277677e-06 vacuum complement amplitude bound 0.0008910972248860653 first order remainder 5.011211085166478e-06
RIGOROUS ground cos face interval -0.0002915105571203655 -0.0002687134668327708 electric E interval 1.162896559354197e-06 1.19108139629947e-06 first order cos -0.0002801121186631052
Ritz dimension 1025 nnz 102520 lowest eig [-1.1769475364928876e-06, 1.499998610566718] cos face -0.00028011208455277006 electric E 1.1769473933892353e-06 vacuum probability 0.999999215370081
ALL REACHED ASSERTIONS PASSED; conditional canonical gauge Hamiltonian
```

### ground events

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
logdet series n 3 closed trace 120 distinct flux modes 40 nonconstant 40
logdet series n 4 closed trace 840 distinct flux modes 1 nonconstant 0
logdet series n 5 closed trace 1920 distinct flux modes 64 nonconstant 64
logdet series n 6 closed trace 8520 distinct flux modes 281 nonconstant 280
logdet series n 7 closed trace 26880 distinct flux modes 304 nonconstant 304
logdet series n 8 closed trace 105480 distinct flux modes 701 nonconstant 700
logdet series n 9 closed trace 376320 distinct flux modes 2304 nonconstant 2304
logdet series n 10 closed trace 1441800 distinct flux modes 5297 nonconstant 5296
exact Fourier support 7600 face coefficient 24913426/118587876497 float 0.00021008408899732893 leading n3 coefficient 1/4913
rigorous remainder uncentered L∞ 4.3647151704573135e-07 centered potential norm 0.008434277446331481 vacuum coupling norm 0.0013291300761027528 ground energy lower bound -1.1843841223277677e-06 vacuum complement amplitude bound 0.0008910972248860653 first order remainder 5.011211085166478e-06
RIGOROUS ground cos face interval -0.0002915105571203655 -0.0002687134668327708 electric E interval 1.162896559354197e-06 1.19108139629947e-06 first order cos -0.0002801121186631052
Ritz dimension 1025 nnz 102520 lowest eig [-1.1769475364928876e-06, 1.499998610566718] cos face -0.00028011208455277006 electric E 1.1769473933892353e-06 vacuum probability 0.999999215370081
ALL REACHED ASSERTIONS PASSED; conditional canonical gauge Hamiltonian
rigorous per-link short-time two-measurement event coefficient interval 1.699242309446811e-07 1.8328941815041998e-07
rigorous per-link nonzero electric flux probability 7.552079206190931e-08 8.146169882491457e-08
rigorous first Lüders meter energy-injection interval 2.2401450468425694e-07 7.629986738258805e-07
rigorous stationary mean-square electric current interval 1.7190308349915046e-07 1.8124592860246673e-07
mean current exactly zero by stationarity and reflection; no strong measurement entropy assigned to equilibrium alone
cut size 5 rigorous electric boundary energy 1.938160932256995e-07 1.9851356604991167e-07 current variance sum 8.595154174957524e-07 9.062296430123336e-07 leading sum individual link event coefficients 8.496211547234055e-07 9.164470907520999e-07
cut size 10 rigorous electric boundary energy 3.87632186451399e-07 3.9702713209982334e-07 current variance sum 1.7190308349915048e-06 1.8124592860246672e-06 leading sum individual link event coefficients 1.699242309446811e-06 1.8328941815041998e-06
cut size 20 rigorous electric boundary energy 7.75264372902798e-07 7.940542641996467e-07 current variance sum 3.4380616699830096e-06 3.6249185720493344e-06 leading sum individual link event coefficients 3.398484618893622e-06 3.6657883630083995e-06
cut size 30 rigorous electric boundary energy 1.162896559354197e-06 1.19108139629947e-06 current variance sum 5.157092504974514e-06 5.437377858074002e-06 leading sum individual link event coefficients 5.097726928340433e-06 5.4986825445125995e-06
Ritz meter coefficient 1.7654360944298477e-07 nonzero link probability 7.846315955928283e-08 measurement energy cost 2.3539023421485604e-07 current variance 1.7654363021740438e-07 record Shannon entropy 1.4165569165630975e-06
ALL REACHED ASSERTIONS PASSED
```

### boundary entropy

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
logdet series n 3 closed trace 120 distinct flux modes 40 nonconstant 40
logdet series n 4 closed trace 840 distinct flux modes 1 nonconstant 0
logdet series n 5 closed trace 1920 distinct flux modes 64 nonconstant 64
logdet series n 6 closed trace 8520 distinct flux modes 281 nonconstant 280
logdet series n 7 closed trace 26880 distinct flux modes 304 nonconstant 304
logdet series n 8 closed trace 105480 distinct flux modes 701 nonconstant 700
logdet series n 9 closed trace 376320 distinct flux modes 2304 nonconstant 2304
logdet series n 10 closed trace 1441800 distinct flux modes 5297 nonconstant 5296
exact Fourier support 7600 face coefficient 24913426/118587876497 float 0.00021008408899732893 leading n3 coefficient 1/4913
rigorous remainder uncentered L∞ 4.3647151704573135e-07 centered potential norm 0.008434277446331481 vacuum coupling norm 0.0013291300761027528 ground energy lower bound -1.1843841223277677e-06 vacuum complement amplitude bound 0.0008910972248860653 first order remainder 5.011211085166478e-06
RIGOROUS ground cos face interval -0.0002915105571203655 -0.0002687134668327708 electric E interval 1.162896559354197e-06 1.19108139629947e-06 first order cos -0.0002801121186631052
Ritz dimension 1025 nnz 102520 lowest eig [-1.1769475364928876e-06, 1.499998610566718] cos face -0.00028011208455277006 electric E 1.1769473933892353e-06 vacuum probability 0.999999215370081
ALL REACHED ASSERTIONS PASSED; conditional canonical gauge Hamiltonian
rigorous per-link short-time two-measurement event coefficient interval 1.699242309446811e-07 1.8328941815041998e-07
rigorous per-link nonzero electric flux probability 7.552079206190931e-08 8.146169882491457e-08
rigorous first Lüders meter energy-injection interval 2.2401450468425694e-07 7.629986738258805e-07
rigorous stationary mean-square electric current interval 1.7190308349915046e-07 1.8124592860246673e-07
mean current exactly zero by stationarity and reflection; no strong measurement entropy assigned to equilibrium alone
cut size 5 rigorous electric boundary energy 1.938160932256995e-07 1.9851356604991167e-07 current variance sum 8.595154174957524e-07 9.062296430123336e-07 leading sum individual link event coefficients 8.496211547234055e-07 9.164470907520999e-07
cut size 10 rigorous electric boundary energy 3.87632186451399e-07 3.9702713209982334e-07 current variance sum 1.7190308349915048e-06 1.8124592860246672e-06 leading sum individual link event coefficients 1.699242309446811e-06 1.8328941815041998e-06
cut size 20 rigorous electric boundary energy 7.75264372902798e-07 7.940542641996467e-07 current variance sum 3.4380616699830096e-06 3.6249185720493344e-06 leading sum individual link event coefficients 3.398484618893622e-06 3.6657883630083995e-06
cut size 30 rigorous electric boundary energy 1.162896559354197e-06 1.19108139629947e-06 current variance sum 5.157092504974514e-06 5.437377858074002e-06 leading sum individual link event coefficients 5.097726928340433e-06 5.4986825445125995e-06
Ritz meter coefficient 1.7654360944298477e-07 nonzero link probability 7.846315955928283e-08 measurement energy cost 2.3539023421485604e-07 current variance 1.7654363021740438e-07 record Shannon entropy 1.4165569165630975e-06
ALL REACHED ASSERTIONS PASSED
one-link record entropy interval from variance and binary coarse readout (floating evaluation of exact bounds) 1.3139755212201437e-06 1.4326204995511739e-06
ground boundary vertices (0,) cut links 5 face crossing count 5 rigorous nonzero boundary probability 1.9148921427082424e-07 2.008826698607284e-07 Ritz probability 1.961578983689094e-07 joint record H 3.677370462664441e-06 sum marginal H 7.082784638881746e-06 mutual-information deficit 3.405414176217305e-06 H per edge 7.354740925328881e-07 entropy bounds 3.1535275360503666e-06 7.1631024977558695e-06
ground boundary vertices (10, 11) cut links 10 face crossing count 10 rigorous nonzero boundary probability 3.857011927849029e-07 3.989856302441175e-07 Ritz probability 3.9231539772366375e-07 joint record H 7.354728968130332e-06 sum marginal H 1.4165569277763486e-05 mutual-information deficit 6.810840309633154e-06 H per edge 7.354728968130332e-07 entropy bounds 6.081814584205688e-06 1.4326204995511739e-05
ground boundary vertices (9, 10) cut links 10 face crossing count 10 rigorous nonzero boundary probability 3.85701548046527e-07 3.9898599157210645e-07 Ritz probability 3.923157694263324e-07 joint record H 7.35474034402034e-06 sum marginal H 1.4165569277763486e-05 mutual-information deficit 6.810828933743147e-06 H per edge 7.35474034402034e-07 entropy bounds 6.081819830781126e-06 1.4326204995511739e-05
ground boundary vertices (0, 2, 4, 6, 8, 9) cut links 10 face crossing count 10 rigorous nonzero boundary probability 3.857015437444371e-07 3.9898598719655506e-07 Ritz probability 3.923157649854403e-07 joint record H 7.35474051838446e-06 sum marginal H 1.4165569277763485e-05 mutual-information deficit 6.810828759379025e-06 H per edge 7.354740518384459e-07 entropy bounds 6.081819767246997e-06 1.4326204995511739e-05
ALL REACHED ASSERTIONS PASSED
```

### meter ticks

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
logdet series n 3 closed trace 120 distinct flux modes 40 nonconstant 40
logdet series n 4 closed trace 840 distinct flux modes 1 nonconstant 0
logdet series n 5 closed trace 1920 distinct flux modes 64 nonconstant 64
logdet series n 6 closed trace 8520 distinct flux modes 281 nonconstant 280
logdet series n 7 closed trace 26880 distinct flux modes 304 nonconstant 304
logdet series n 8 closed trace 105480 distinct flux modes 701 nonconstant 700
logdet series n 9 closed trace 376320 distinct flux modes 2304 nonconstant 2304
logdet series n 10 closed trace 1441800 distinct flux modes 5297 nonconstant 5296
exact Fourier support 7600 face coefficient 24913426/118587876497 float 0.00021008408899732893 leading n3 coefficient 1/4913
rigorous remainder uncentered L∞ 4.3647151704573135e-07 centered potential norm 0.008434277446331481 vacuum coupling norm 0.0013291300761027528 ground energy lower bound -1.1843841223277677e-06 vacuum complement amplitude bound 0.0008910972248860653 first order remainder 5.011211085166478e-06
RIGOROUS ground cos face interval -0.0002915105571203655 -0.0002687134668327708 electric E interval 1.162896559354197e-06 1.19108139629947e-06 first order cos -0.0002801121186631052
Ritz dimension 1025 nnz 102520 lowest eig [-1.1769475364928876e-06, 1.499998610566718] cos face -0.00028011208455277006 electric E 1.1769473933892353e-06 vacuum probability 0.999999215370081
ALL REACHED ASSERTIONS PASSED; conditional canonical gauge Hamiltonian
rigorous per-link short-time two-measurement event coefficient interval 1.699242309446811e-07 1.8328941815041998e-07
rigorous per-link nonzero electric flux probability 7.552079206190931e-08 8.146169882491457e-08
rigorous first Lüders meter energy-injection interval 2.2401450468425694e-07 7.629986738258805e-07
rigorous stationary mean-square electric current interval 1.7190308349915046e-07 1.8124592860246673e-07
mean current exactly zero by stationarity and reflection; no strong measurement entropy assigned to equilibrium alone
cut size 5 rigorous electric boundary energy 1.938160932256995e-07 1.9851356604991167e-07 current variance sum 8.595154174957524e-07 9.062296430123336e-07 leading sum individual link event coefficients 8.496211547234055e-07 9.164470907520999e-07
cut size 10 rigorous electric boundary energy 3.87632186451399e-07 3.9702713209982334e-07 current variance sum 1.7190308349915048e-06 1.8124592860246672e-06 leading sum individual link event coefficients 1.699242309446811e-06 1.8328941815041998e-06
cut size 20 rigorous electric boundary energy 7.75264372902798e-07 7.940542641996467e-07 current variance sum 3.4380616699830096e-06 3.6249185720493344e-06 leading sum individual link event coefficients 3.398484618893622e-06 3.6657883630083995e-06
cut size 30 rigorous electric boundary energy 1.162896559354197e-06 1.19108139629947e-06 current variance sum 5.157092504974514e-06 5.437377858074002e-06 leading sum individual link event coefficients 5.097726928340433e-06 5.4986825445125995e-06
Ritz meter coefficient 1.7654360944298477e-07 nonzero link probability 7.846315955928283e-08 measurement energy cost 2.3539023421485604e-07 current variance 1.7654363021740438e-07 record Shannon entropy 1.4165569165630975e-06
ALL REACHED ASSERTIONS PASSED
same gauge ground two-time meter tau 0.03125 outcomes [np.int64(-1), np.int64(0), np.int64(1)] activity 1.7237433702632643e-10 activity/t² 1.7651132111495826e-07 0->nonzero 1.7237433702632643e-10 nonzero->0 0.0 H history 1.4207239803099045e-06 H first 1.4165569181174095e-06 energy after first -9.415573019658929e-07 energy after both -9.412987383032525e-07 unmeasured stationary residual 1.0868150626249714e-15
same gauge ground two-time meter tau 0.125 outcomes [np.int64(-1), np.int64(0), np.int64(1)] activity 2.750421668196168e-09 activity/t² 1.7602698676455475e-07 0->nonzero 2.750421446151563e-09 nonzero->0 2.220446049250313e-16 H history 1.475428749386254e-06 H first 1.416556918672521e-06 energy after first -9.415573019658929e-07 energy after both -9.374316344058738e-07 unmeasured stationary residual 4.304281671168434e-15
same gauge ground two-time meter tau 0.5 outcomes [np.int64(-1), np.int64(0), np.int64(1)] activity 4.21053902854851e-08 activity/t² 1.684215611419404e-07 0->nonzero 4.2105387842994446e-08 nonzero->0 2.4424906541753444e-15 H history 2.2029271835323565e-06 H first 1.4165569253338591e-06 energy after first -9.415573019658929e-07 energy after both -8.78398720726157e-07 unmeasured stationary residual 1.200074122568356e-14
same gauge ground two-time meter tau 1.0 outcomes [np.int64(-1), np.int64(0), np.int64(1)] activity 1.4582644292104874e-07 activity/t² 1.4582644292104874e-07 0->nonzero 1.4582643381721994e-07 nonzero->0 9.103828801926284e-15 H history 3.958894478509976e-06 H first 1.416556894247618e-06 energy after first -9.415573019658929e-07 energy after both -7.228163363804579e-07 unmeasured stationary residual 2.2401616527633703e-14
ALL REACHED ASSERTIONS PASSED; finite Ritz readout, not independent thermodynamic entropy
```

### N10 Duhamel diagnostic

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
native 30-edge medial graph degree 4 root (0, 2)
flat full-state moments [1, 0, 4, 4, 28, 64, 284, 896, 3516, 12544, 48060] dynamical zero-flux moments [1, 0, 4, 0, 28, 0, 232, 0, 2092, 0, 19872] joint path counts unique endpoints [1, 4, 13, 40, 121, 360, 1057, 3060, 8703, 24552, 68597]
exact even return coefficients matter ['1', '-4', '19/3', '-26/5', '13151/5040', '-11141/12600'] full joint ['1', '-4', '19/3', '-239/45', '13879/5040', '-36679/37800'] static flat/pi ['1', '-4', '19/3', '-451/90', '12107/5040', '-39019/50400']
Gauss BFS 10 dimension 93149 depth census {0: 1, 1: 4, 2: 12, 3: 36, 4: 108, 5: 320, 6: 936, 7: 2700, 8: 7646, 9: 21492, 10: 59894} max electric E 17.0 degree bounds 1.0 4.0
N10 sharpened norm error [('1/4', 7.550799708732234e-12), ('1/2', 1.6072506439607177e-08), ('1', 3.838307483887769e-05)]
N10 bounded-record entropy continuity 1.6072506439607177e-08 3.4803736364887335e-07
```
