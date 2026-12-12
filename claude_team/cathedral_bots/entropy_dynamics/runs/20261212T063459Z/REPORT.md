# T1/T2 — native hidden dual-shell return clock and autonomous resonant exchange
Run 2026-12-12 06:34:59 UTC. Candidate for Research Manager and Exact Certification. RH remains paused. No experimental numbers, frozen Delta, beta, adjustable fit or target selection used in the new calculations. No physical gate closure or notification candidate. All time/energy units below are model units, not seconds/eV.

## 1. Provenance and scope

Repository con123-gif/URT-Enhanced-v2.0 branch newtons-cathedral. Current STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f; registry f777a4c9a7efccf274a2d9a72175c7632774f8fd; allocation 20261209T133500Z 684fe61c3156e679f01bcf4f026477f2d08875a2, manager local-contact 20261209T135223Z 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69. Latest operative handoff manager 20261212T061414Z REPORT 645aac83fe58d12d13bb19b18a1a31e577e23ad3, replay b64 13f0289c04e250cc05c17a7518d3d6725334ac5f. Two guessed direct script URLs returned 404; actual replay is bundled, and independent code below does not import manager code/weights. Latest own T1 checkpoint 053141Z aa623482ec25233b7f36b691d3a0762320d0bc36 at commit e25b46679e74ba3858000c9930cdd165dd2d8b66; private checkpoint title verified. V1 060337Z 0e0db05b4db6a7a8d36fa503c506758b179245ac independently reproduced P/8 batched positivity and extended to all m>=m0 on five slabs; no need to duplicate that proof. V1 signed A5/parity/W coset intertwiners and B1 061116Z 8f9fc7adbf82d29a41712c141c5723b72cdc021f are distinct from the local outer-shell transport here; preserve them. J1 distinctions of canonical oscillator frequencies vs transfer eigenvalues reported by manager; not equated here.

All seven specified Dec8 archives available locally; reviewed opening reports and the hidden native-exchange proof in this run, inherited full prior read/inspection. NOV7 source verified SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd, repository blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Source operators reconstructed using exact geometry, not executing target-bearing assignments. W orientation convention in Dec8 native_exchange.py / hidden_bridge.py. Recovered both requested Dec9 excitation/clocks PDF and replay archive, read report pp1–4 and replay README. Inherited angular source parity rule, distinction between collision and time occupancy, ion event-readout laboratory baseline and unmatched light/matter speeds unchanged. No new observational test: the ion data do not carry spatial shell labels. No original private archive contents published. Prior all-number contact kernel and N>=94 sufficient bound remain inputs to local-contact work; physical self-energy/recoil common action still needed, not replaced by these finite graph models.

This run implements manager T1/T2 handoff: independently verify local dual-shell weights; compute same-region coherent first-return clock vs stochastic heat/nearest-neighbour alternatives, then build a reversible hidden/graph exchange that has an actual nonthermal stationary preparation and calculate its directional activity and entropy. Compare exact chronology and canonical wave generator. The 600/120-cell remains an explicitly tested common-lattice candidate, not an imposed replacement for all-five native 190 cochains.

## 2. Exact independently reproduced local hidden-to-shell spectral law

Construct doubled unit quaternions in Q(phi) integer pairs as prior exact script. Edges nearest inner product 2phi, all 600 tetrahedral cliques, 1200 triangular faces, dual adjacency D=1_{B^T B=3} where B is vertex/tetrahedron incidence; B B^T=20I+5A exactly. The twelve nearest tangent vertices multiplied by phi and coordinate-swapped (0,2,1) match native NOV7 points in exact order. Incident tetrahedra give twenty ordered faces, their local dual adjacency is D0=C C^T==2; C is the native unsigned face incidence. Map each incident tetrahedron across its opposite triangular face to the vertex on the other side. These twenty vertices are distinct and exactly distance two. Let J denote their injection (120x20); J^T J=I. W is native signed pentagram sum using orientation signs of vertex dot(face-centre cross face-centre); edge/one-step pentagon sum vanishes. N=-W²=15Ph, N3=(5I-Lface)N=30P3, N5=(Lface-3I)N=30P5. Integer assertions: P idempotent, rank4, C^T P=0, Lface P_s=sP_s, W antisymmetric, Lface W+W Lface=8W, B D R^T P_s=J P_s, R selects incident tetrahedra. Native six antipodal axes and 64 histories reconstructed; occupancy isometry M P_s/sqrt(2) gives native Hbits eigenvalues 18 and16, not substituted by face L.

Independent spectral minimal polynomial of A on each J P_s was solved from integer Krylov recurrence for one nonzero column, checked all columns and exact three scalar moments. The stronger whole-shell identity J^T A^n J P_s= m_s(n) P_s verified through n=7, no cross-return, and the minimal polynomial extends it to all n. This reproduces manager weights exactly:
| native shell sector | A spectral measure | graph L=12I-A spectral measure |
|---|---|---|
| P3 | 3:1/5, 0:1/2, -2:3/10 | 9:1/5,12:1/2,14:3/10 |
| P5 | 0:1/6,-2:1/2,-3:1/3 | 12:1/6,14:1/2,15:1/3 |

All polarizations in a quartet have same normalized measure. For the declared dimensionless wave U(t)=exp(-it L), shell return amplitude g_s(t)=sum w_j exp(-i E_j t); actual projection onto entire 20-vertex shell sends it exactly to original hidden face vector times g_s(t). Thus unmonitored return probability |g_s|², no use of signed amplitude as probability. Time average over 2pi: P3 19/50, P5 7/18; t=pi gives 9/25 vs 1/9; both recurrence at 2pi. These are intrinsic phase-dependent return observables of the specified generator, not birth or population probabilities.

## 3. A no-reset reversible record of returns, with matched classical readout

A finite counter register initially zero is advanced coherently if the wave is on one of the twenty actual shell sites after a strobe step. For n<65 no wrap; joint operator (Q_shell + P_shell shift_register) U is unitary. No repeated measurement, reset, loss, or external bath; final zero-count branch is exactly first-return survival. For a normalized hidden initial vector, minimal polynomial and scalar compression reduce all strobe-accessible states to a cyclic space with one normalized starting v, P=vv^*, and d distinct phases with nonzero weights (merge colliding phases). Complement Q, K=Q U Q restricted to Q, xi=Q U v. First-return survival S_n=||K^(n-1)xi||² for n>=1, S0=1. Since v is cyclic, a modulus-one K eigenvector would be a U eigenvector orthogonal to v, impossible. Thus K^n→0. Unitarity gives xi xi^*=I_Q-K K^*; summing the norm squares telescopes trace:
E T_return=1+sum_{n>=1} S_n=1+tr I_Q=d.
This is a detection/record construct, not return probability to a phase-insensitive site. Count-register Shannon entropy also computed separately from unchanged joint pure-state entropy. Exact mean may be discontinuous at resonant strobe times because rare long survival tails carry finite mean.

| strobe tau | P3 mean first-return ticks | P5 mean first-return ticks | classical mean |
|---|---:|---:|---:|
| generic including 1/12,1 | 3 | 3 | 6 |
| 2pi/5 | 2 | 3 | 6 |
| 2pi/3 | 2 | 2 | 6 |
| pi | 2 | 2 | 6 |
| 2pi | 1 | 1 | 6 |

Only phase coincidences from integer energy differences determine these results. At tau=2pi/5, P3 energies 9 and14 coincide; P5 none. First survival P3=(5+sqrt5)/8, P5=(55-sqrt5)/72. At t=1/12 quantum no-event after one is .02064138 (P3) vs .00692037 (P5), after 64 .01030115 vs .00540725, despite mean3. At tau=1 quantum no-event after one .90880309 vs .61036731; n64 counts with mean24.9894 vs30.5353 and variances91.0453 vs181.3914 from coherent counters (not independent Bernoulli trials). Replayed full 120-vertex projection for each sector and strobe, including unmonitored return, in addition to reduced count dynamics through64. Numerical Lyapunov helper returned inconsistent complex quadratic result in one case; explicit row-major vectorized equation with residual assertion substituted, all reruns passed exact mean law. This was a solver issue, not a changed model.

Classical control uses symmetric A/12 and exp(-tau L). For both maximally mixed hidden shell projectors, actual diagonal law is same uniform on outer20 (diag P_s=1/5). This is a common region and starting position distribution, no conversion of hidden signs to probabilities. Reversible uniform full graph stationary occupancy of shell=1/6. Write outside submatrix K and v=(T p_in)_out. From stationary block equation pi_out=K pi_out+(1/6)v, sum solution (I-K)^-1 v=5, hence mean first return=6 independent of strobe. Full numerical heat and classical survival verified, nearest neighbor one-step survival3/4. Distinguish first return, every occupancy visit, transitions, and total entropy. Real ion gate baseline measures still other event instruments, no mapping claimed.

## 4. Native shell-based energy-conserving exchange (explicit physical-model hypothesis)

Use actual 8D H64 hidden M P_h/sqrt2 as system, graph L as bath Hamiltonian on 120 vertices, local W_h and W_b=i J W J^T/sqrt(15) (W_h=i native W/sqrt15 transported to H64). W_h and W_b Hermitian, norm1. H0=diag(18,16)⊗I+I⊗L in representative polarization; each hidden sector fourfold. K=W_h⊗W_b, unit strength in these dimensionless units is a declared normalized interaction, not derived relative normalization from historical kinetic action. Both inversion parities flip and total parity conserved. Derive resonant part K0=sum_E P_E K P_E as exact infinite-time adjoint average under H0, not fitted rate. We specifically test autonomous H=H0+K0, no reset. This is an explicit possible physical mechanism, with all coefficients fixed by specified operators. It is not an identification of the native physical dispersion, addressed below.

For each sector, graph cyclic energy lifts Q_{s,j}=E_j J F_s/sqrt(w_j) are isometric; F3 orthonormal native P3 frame, F5=W F3/sqrt15. All 24 lifted columns orthonormal, direct graph and W_b compression verified. Hbits split verified on actual H64. Hence full 8x24 joint reduces to 12D species/energy system times identity on 16 polarization pairs. The only H0-resonant pairs (total energy30) connecting h3 and h5 are
- (h3, bath3 E12) ↔ (h5, bath5 E14): magnitude sqrt((1/2)(1/2))=1/2.
- (h3, bath5 E12) ↔ (h5, bath3 E14): sqrt((1/6)(3/10))=1/sqrt20.
Relative signs directly from W (verified), irrelevant to probabilities within disjoint pairs. Matrix coefficients are not temperature or Delta. Each pair Rabi probabilities sin²(g_j t). H0 exactly conserved; for hidden p5=p, energy E_h=18−2p, bath change −ΔE_h. For product start with incoherent hidden sector population p and local shell bath with P5 weight a, v_s=sqrt(w_s) in three energies, bath rho_B=(1−a)v3v3^*⊕a v5v5^*. This is a natural excitation prep, but a is an initial state variable, not derived equilibrium or fit. Exact closed evolution (single ongoing bath):
F(t)=(1−a)/2 sin²(t/2)+a/6 sin²(t/sqrt20),
R(t)=a/2 sin²(t/2)+(1−a)3/10 sin²(t/sqrt20),
p(t)=(1−p)F+p(1−R).
For symmetric local shell a=1/2, short-time forward t² coefficient1/15; reverse7/100; odds ratio20/21. Both pair amplitudes come from geometry; asymmetry arises from preparation and spectral weights rather than imposed temperature. Infinite-time averaged rates Fbar=1/6,Rbar=1/5, so pbar=1/6+(19/30)p; for p=0,1/2,1 gives1/6,29/60,4/5. NOT iterated reset dynamics and NOT a unique attractor. Dephased initial bath energy version has same p(t) but distinct reduced entropy; tracial cyclic bath preserves symmetric p. Simulated all a=0,1/2,1 and p=0,1/4,1/2,1 through t64, exact population law and energy checks. Joint von Neumann entropy constant, reduced sum increases by mutual information from product start (not monotonic): I=S_h+S_B−S_joint. At a=p=1/2,t=pi, p=.48608457, E_h=17.02783086, E_b=12.97216914, I=.6940214 nats; same probabilities with energy-dephased bath, I=.00602349. No dissipative entropy production identified. Also ran full H0+K without resonant projection, exact total H conserved including interaction energy; avg p=.21861770,.46312850,.70763929 for p=0,1/2,1 (a=.5), different from projected. These demonstrate dependence on actual action, not a universal equilibrium.

## 5. Constructive stationary bath from the common geometry, not Gibbs/reset

A materially different preparation that does not remain localized: take the exact local shell density and average over all 120 root translations by 2I. This introduces no fitted parameter, is a translation-invariant mixture at a fixed excitation weight, and is stationary for free L. Exact group permutations used; independently verify T_s=sum_g U_g (30 J P_s J^T) U_g^T, Hermiticity, trace14400, uniform diagonal120, commute A and every left translation. Define rho_s=T_s/14400. Graph minimal polynomial independently verified by integer Horner:
(A−12)(A−3)A(A+2)(A+3)[(A−3)²−45][(A−2)²−20]=0.
Rational energy projectors via quotient polynomial; exact ranks E9:16,E12:25,E14:36,E15:16. Exact matrix equality of twirl to weighted spectral projections established by integer common denominator, not relying on representation degeneracy counting. The twirl redistributes local spectral weight w over whole energy eigenspace, with per-eigenvector probabilities:
| seed | E9 | E12 | E14 | E15 |
|---|---:|---:|---:|---:|
| rho3 | 1/80 | 1/50 | 1/120 | 0 |
| rho5 | 0 | 1/150 | 1/72 | 1/48 |
| symmetric rho_B=(rho3+rho5)/2 | 1/160 | 1/75 | 1/90 | 1/96 |

Other eigenspaces zero. This is a nonthermal state fixed by initial preparation, graph and symmetry; no Gibbs assumption. In whole graph 240D representative joint model with H0+K0, all resonant pair initial bath populations per vector are r12 and r14. There are four polarization copies of each pair. Thus forward conditional probability
F=4 r12 [sin²(t/2)+sin²(t/sqrt20)],
R=4 r14 [sin²(t/2)+sin²(t/sqrt20)].
Their ratio is duration-independent whenever activity nonzero. Initial product with stationary hidden p*=r12/(r12+r14) commutes with joint H exactly: every active equal-energy pair carries identical diagonal weight, other subspaces commute. This is an **actual stationary joint state in the declared autonomous model**, not a reset-channel fixed point. P3-only, equal, P5-only seed give p*=12/17,6/11,12/37 respectively. For symmetric preparation ratio6/5, p*=6/11; this differs even in sign of deviation from 1/2 from local preparation above. The unique p within product family is not a unique physical global state. Uniform mixing of all roots is a clear preparation principle; equal seed weights a=1/2 still not dynamically selected. Replayed full 240D model for multiple initial p,a, verified exact stationarity, probability transfer, energy. At symmetric seed p* and t=pi, each directional joint probability .0343627353241, mean signed flux0 but total activity .0687254706481; stationary S constant, no external source. At a=p=.5 same time p(t)=.5062998348094, hidden energy falls .01259966962. Time-averaged p for p0=.5 is .50444444, not p*, no attraction.

Further exact common-lattice structure: local 24-dimensional cyclic subspace projector computed over rationals (interpolation, denominator81000, max entry32400 and 120*max²=125971200000 safely <2^63). Across all 120 root translations, tr(P_local P_g) histogram 128/25 (30),244/45 (48),112/15 (40),24 (2); no orthogonal root partners. Therefore disjoint tensor bath copies cannot be inferred just by moving through native graph roots. Exact rank of summed translated active E12 and E14 subspace projectors: local 8,8; orbit C10 20,28; all 2I 25,36. Computed rational DomainMatrix ranks, no tolerance. This identifies precisely which modes the C10 clock can visit; the entire 2I translation family covers both energy blocks but remains overlapping. No arbitrary independent bath injection.

## 6. Universal no-reset population law for all energy-conserving dynamics on these carriers

This follows from the distinct full graph energies, not only chosen K0. Exact +2 difference in full L spectrum occurs only between E12,E14. With hidden H64 E18/E16 and H0 additive, the only total-energy block with both hidden species is total30, splits d3=25,d5=36 (per hidden polarization; extend with factors of4). For ANY unitary U commuting H0, write its two offdiagonal blocks on this shell. From U^*U=UU^*=I, equality of their Hilbert-Schmidt squared traces Theta, 0<=Theta<=min(25,36)=25. Other total energies cannot change hidden species. For initial product with symmetric translation twirl (scalar r12=1/75,r14=1/90), exact:
p'=p+Theta[(1−p)/75−p/90].
Thus even if a different physical chronology/mixing operator acting in these carriers were derived, p*=6/11 stationary for this bath and all such U; no choice of time can change this odds ratio. Starting p=0 gives p'<=1/3; starting p=1 gives p'>=13/18. Same law applies to arbitrary many steps with no reset by replacing U with total product, so no universal attraction from these two ends. Max-rank swap and 61D Fourier mixing controls realize Theta=25 and900/61 respectively and verify bound and populations in full graph. C10 moved interaction restricts active dimensions further, Theta<=20 for local translated sequence. Full Hbits spectator leakage or genuinely different energy operator is outside theorem scope. This gives a concrete redesign target: alter actual energy dispersion or derive new reservoir degrees and preparation, not fit collision duration.

Constructively, stationary exact energy-current autocorrelation follows for H0+K0 symmetric prepared state. Let J_E=i[H,H_h] (opposite bath current since [H,H0]=0), stationary pair state per participating bath vector d=(5/11)/75=1/165. Each 2-level pair has H_h gap2, current amplitude2g, two states and four polarization copies. Therefore
C(t)=tr(rho J_E(t) J_E(0)) = (8/165) cos t + (8/825) cos(t/sqrt5),
C(0)=16/275; mean0. Two spectral lines at ratio sqrt5 with strength ratio5, both derived from the same geometry weights. Energy transfer mean square <(H_h(t)−H_h)^2>=32/165[sin²(t/2)+sin²(t/sqrt20)] (bounded, no diffusive secular growth). At t=pi .27490188259. Full matrix direct trace validated all listed times. Distinguish signed energy flux from event activity, and closed entropy from a physical nonequilibrium thermodynamic arrow. These line and normalized variance ratios are independently falsifiable in the declared candidate implementation, but not an identified experimental apparatus or native physical observable.

Test additional actual no-reset discrete chronology: left multiplication by exact q0 (order10) at every step, combined with either polar full swap S of K0 (identity on kernel, as Dec8 collision convention) or amplitude-generated R=exp(-iK0) at unit model tick. Both U=G S and G R commute H0, preserve stationary joint product. No resets, no external time variation; fixed Floquet hypothesis. Full unitary Schur spectral dephasing, samples to500, finite Cesaro4096. Moving full swap time-average p0=0→.14135008, p0=1→.88220827; p0=.5→.51177917; moving amplitude p0=0→.03098736,p0=1→.97417720, p0=.5→.50258228. Local swap gives .05333333/.95555556/.50444444. Difference from repeated fresh-bath channel explicit; all remain inside exact general bound. Numerical phase grouping tolerance1e−9, not interval certification; exact stationary law independent. Both physical chronology choices still declared, neither directly selected by NOV7/native 24 clock.

## 7. Canonical wave frequencies and T2 scaling discriminator

J1 and physical clock integration require not conflating stiffness eigenvalues with physical excitation energies. Construct different Hamiltonian using canonical harmonic frequencies sqrt(Hbits) and sqrt(L) on the same cyclic carriers, with identical native W product. For a potential resonance of e,e' in integer shell support, sqrt(e')−sqrt(e)=sqrt18−4. Squaring gives sqrt(e e')=(e+e'−34)/2+12sqrt2; its square rational forces e+e'=34 and e e'=288, so e,e'=16,18, which are absent. Thus K0 from the harmonic energy operator exactly vanishes at equal reference scale. This does not say full off-resonant interaction vanishes. Direct full H_wave+K evolution conserves actual total Hamiltonian and global entropy, substantial oscillatory exchange. Symmetric local bath a=.5, initial p=0,.5,1 gives dephased averages .50099468,.50522972,.50946476, no unique attraction despite near mixing; no physical identification of unit relative stiffness. All tested starts and time values recorded. Distinguishes arithmetic stiffness resonance from quantum frequency resonance. If bath wave stiffness scales as inverse length² while hidden internal stiffness stays fixed (explicit dilation hypothesis), resonant length/reference ratios are (sqrt(e')−sqrt(e))/(sqrt18−4); e=12 to14 gives1.1438962481, other pairs shown in output. This is a conditional frequency/length discriminator, not cosmological redshift, scale-factor equation, acceleration or dark component. A physical background, stress-energy identification, absolute clock and independent data must first be derived. No observational comparison to 9/13 or fitted redshift relation.

## 8. Manager/checker handoff and next test

- Exact Certification: independent replay all local spectral/compression moments; verify twirl matrices, exact 61D resonance/rank theorem and stationary current lines using an alternate face orientation or spectral polynomial. Scope closure mathematical: no uncertainty about 120-site candidate if independently certified. Physical gates remain open. T1/E2/H1 next integrate actual native quadratic portal and 190-dimensional kinetics, spatial Gauss/contact finite-coupling self-energy and virtual recoil into the *same* generator, determine whether energies are Hbits/L, square roots or neither, and obtain normalized K without declaring unit relative strength. Compare current spectral ratios under that physically selected operator; closure unique derived energy/event law in shared units, no reset or bath temperature fitted. Use actual polarization/recoil inputs from J1/E2/G1; do not equate earlier 4+4 coset phase k with this shell Green function.
- T1/A1: translationally invariant bath is an explicit candidate stationary free state but seed mix a not uniquely set. Need derive bath preparation from NOV7 unforced nonlinear evolution and native Q2/24 chronology; compare the actual transition instrument on p and graph energy, derive forward/reverse using actual recurrent state, no external feedback. Next executable test: restrict history-to-clock instrument on real joint state, compare energy conservation and all-sector stationary populations, run multiple microcanonical preparations. Closure: unique physical stationary bias and normalized activity, not product-state counterfactual.
- T2: V1 has independently extended exact delayed P/8 hidden KL, keep that proof and one-step known counterexample. Current canonical dilation probe explicitly separates physical energy assignment from graph stiffness; no independent cosmological background or dark-sector number yet. Next oldest ready task: derive common kinetic/volume stress law from J1/E2 rather than treating finite-graph level population as cosmic density; then measured redshift dependent acceleration test only with independently fixed units and prediction. No look-elsewhere target choices.
- Actual science performed: two exact bridge/return mechanisms, resonant/autonomous vs full exchange, translation-invariant nonthermal bath and universal energy-shell law, current autocorrelation and moving no-reset chronology, canonical wave dispersion alternative, exact active span rank. None of these conditional constructions independently reviewed as physical mechanism. No changes to original files, RH, gates, or schedules.

## Reproduction

Python3 NumPy, SciPy, SymPy. Save the seven scripts below with exact filenames into one directory, run each of six entropy_dual_shell_*.py scripts with OPENBLAS_NUM_THREADS=1; exact geometry dependency entropy_600_hopf_exact.py is executed in the scripts. The other scripts import only reconstruction prefixes of the earlier files. Integer projector identities and polynomial coefficients exact, many outputs are floating simulations with asserted norm, exact-input identities and matrix residuals. Full captured outputs below. One preliminary complex Lyapunov numerical check failed (value3.305438 instead of3); corrected solver to explicit equation/residual; all final runs exit0. A diagnostic overflow verification command first omitted __file__, corrected and included valid output. No claims of empirical observation. 

Run start 06:34:59 UTC; active source recovery, code, math, execution and checkpoint assembly through 2026-12-12 06:47:41 UTC. Elapsed wall time, not CPU time or an independent activity meter; no intentional idle. Publication/readback and private copy follow.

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

### entropy_dual_shell_exchange.py

```python
#!/usr/bin/env python3
"""Conditional autonomous energy exchange using the actual dual shell.
Run after entropy_dual_shell_returns.py; use its exact reconstruction prefix.
No bath temperature, target, reset, or fitted parameter.
"""
from pathlib import Path
prefix=Path(__file__).with_name("entropy_dual_shell_returns.py").read_text().split("# Markov alternative:")[0]
exec(prefix)
from scipy.linalg import eigh
from math import sqrt
import numpy as np

L=12*np.eye(120)-A
E,V=eigh(L)
_,Z=eigh(N3.astype(float));F3=Z[:,-4:]
F5=W@F3/sqrt(15)
F=np.column_stack((F3,F5))
assert np.linalg.norm(F.T@F-np.eye(8))<1e-12
Jh=F.T@W@F/sqrt(15)
Yh=1j*Jh
Y=np.array([[0,-1j],[1j,0]])
assert np.linalg.norm(Yh-np.kron(Y,np.eye(4)))<1e-12
Hh=occ@F/sqrt(2)
assert np.linalg.norm(Hh.T@Hh-np.eye(8))<1e-12
assert np.linalg.norm(Hbits@Hh-Hh@np.diag([18]*4+[16]*4))<1e-11

# Spectral lifts of shell quartet; no assumed eigenvector correspondence.
Qb=[];Eb=[];ws=[]
for i,(es,w) in enumerate(spectra):
    for e,weight in zip(es,w):
        mask=abs(E-e)<1e-9
        X=V[:,mask]@(V[:,mask].T@J@F[:,4*i:4*i+4])/sqrt(float(weight))
        Qb.append(X);Eb.extend([e]*4);ws.append(float(weight))
Qb=np.column_stack(Qb)
assert np.linalg.norm(Qb.T@Qb-np.eye(24))<1e-11
assert np.linalg.norm(L@Qb-Qb@np.diag(Eb))<1e-11
v3=np.sqrt(ws[:3]);v5=np.sqrt(ws[3:])
X=np.zeros((6,2));X[:3,0]=v3;X[3:,1]=v5
Yb=X@Y@X.T
Wb=1j*J@W@J.T/sqrt(15)
assert np.linalg.norm(Qb.conj().T@Wb@Qb-np.kron(Yb,np.eye(4)))<1e-11
assert np.linalg.norm(Wb@Qb-Qb@np.kron(Yb,np.eye(4)))<1e-11
print("actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed")

# One copy of each polarization pair; the full 192D joint action is the
# following 12D system tensored with identity on 16 polarization labels.
E_h=np.array([18,16]);E_b=np.array([9,12,14,12,14,15])
HH=np.kron(np.diag(E_h),np.eye(6));HB=np.kron(np.eye(2),np.diag(E_b))
H0=HH+HB
K=np.kron(Y,Yb)
en=np.diag(H0)
K0=np.where(en[:,None]==en[None,:],K,0)
assert np.linalg.norm(K0-K0.conj().T)<1e-13
assert np.linalg.norm(H0@K0-K0@H0)<1e-13
assert np.linalg.norm(K-K.conj().T)<1e-13
edges=[(i//6,i%6,j//6,j%6,en[i],K0[i,j]) for i in range(12) for j in range(i+1,12) if abs(K0[i,j])>1e-12]
print("resonant pairs h,b labels (0=P3,1=P5; b 0..5)",edges)
amps=sorted(abs(ed[-1]) for ed in edges)
assert np.allclose(amps,[1/sqrt(20),1/2],atol=1e-14)
print("exact squared exchange amplitudes 1/20 and 1/4; only total free energy 30")

def rho_shell(a):
    return X@np.diag([1-a,a])@X.T
def entropy(r):
    ev=np.linalg.eigvalsh(r)
    assert ev.min()>-1e-10 and abs(ev.sum()-1)<1e-10
    ev=ev[ev>1e-14]
    return float(-ev@np.log(ev))
def metrics(r,initial_S):
    t=r.reshape(2,6,2,6)
    rh=np.trace(t,axis1=1,axis2=3);rb=np.trace(t,axis1=0,axis2=2)
    p=float(rh[1,1].real);S_h=entropy(rh);S_b=entropy(rb);S=entropy(r)
    assert abs(S-initial_S)<1e-10
    I=S_h+S_b-S
    assert I>-1e-10
    assert abs(rh[1,0])<1e-10 # double parity: no hidden coherence for diagonal start
    return p,float(np.trace(r@HH).real),float(np.trace(r@HB).real),S_h,S_b,S,I
def unitary(H):
    ev,Z=eigh(H)
    return ev,Z
def evolution(r,ev,Z,t):
    U=(Z*np.exp(-1j*t*ev))@Z.conj().T
    return U@r@U.conj().T
def dephase(r,ev,Z):
    z=Z.conj().T@r@Z
    z[abs(ev[:,None]-ev[None,:])>1e-9]=0
    return Z@z@Z.conj().T

# Exact population law for arbitrary shell sector mixture a and hidden P5
# population p. Coherence in bath energy does not alter populations here:
# each changed basis vector has precisely one partner, all others uncoupled.
def analytic(p,a,t):
    s=np.sin(t/2)**2;z=np.sin(t/sqrt(20))**2
    f=(1-a)/2*s+a/6*z
    r=a/2*s+(1-a)*3/10*z
    return (1-p)*f+p*(1-r)
def avg(p,a):
    f=(1-a)/4+a/12
    r=a/4+(1-a)*3/20
    return (1-p)*f+p*(1-r)

ev,Z=unitary(H0+K0)
for a in (0.,.5,1.):
    for p in (0.,.25,.5,1.):
        r0=np.kron(np.diag([1-p,p]),rho_shell(a))
        S0=entropy(r0);E0=float(np.trace(r0@H0).real)
        for t in (0.,1.,2.,np.pi,2*np.pi,8.,16.,32.,64.):
            r=evolution(r0,ev,Z,t);m=metrics(r,S0)
            assert abs(m[0]-analytic(p,a,t))<1e-11
            assert abs(m[1]+m[2]-E0)<1e-11
            if t in (1.,np.pi,16.,64.):
                print("resonant prep shell P5",a,"hidden P5",p,"t",t,
                      "p,Eh,Eb,Sh,Sb,Sjoint,I",m)
        rd=dephase(r0,ev,Z);pa=float(np.trace(rd@np.kron(np.diag([0,1]),np.eye(6))).real)
        assert abs(pa-avg(p,a))<1e-11
        print("exact infinite-time population avg",a,p,pa,
              "free energy",E0,"dephased joint S",entropy(rd),"initial S",S0)

# Alternative stationary free bath preparations. Distinguish direct
# shell mixture, its energy-dephased version, and maximally mixed cyclic.
for name,rb in [("shell",rho_shell(.5)),
                ("energy dephased shell",np.diag(np.diag(rho_shell(.5)))),
                ("uniform cyclic",np.eye(6)/6)]:
    for p in (0.,.5,1.):
        r0=np.kron(np.diag([1-p,p]),rb)
        state=evolution(r0,ev,Z,np.pi)
        m=metrics(state,entropy(r0))
        if name!="uniform cyclic":assert abs(m[0]-analytic(p,.5,np.pi))<1e-11
        if name=="uniform cyclic" and p==.5:assert abs(m[0]-.5)<1e-12
        print("control",name,p,"t pi",m)

# Full interaction at the same unit-norm normalization, NOT averaging:
# total H conserved but free energy may exchange with interaction energy.
evf,Zf=unitary(H0+K)
for p in (0.,.5,1.):
    r0=np.kron(np.diag([1-p,p]),rho_shell(.5));S0=entropy(r0)
    Et=float(np.trace(r0@(H0+K)).real)
    for t in (1.,np.pi,16.,64.):
        r=evolution(r0,evf,Zf,t);m=metrics(r,S0)
        ek=float(np.trace(r@K).real)
        assert abs(m[1]+m[2]+ek-Et)<1e-10
        print("full unaveraged",p,t,"p,Eh,Eb,Sh,Sb,S,I",m,"Eint",ek,"Et",Et)
    rd=dephase(r0,evf,Zf)
    pa=float(np.trace(rd@np.kron(np.diag([0,1]),np.eye(6))).real)
    print("full infinite-time population avg",p,pa)
print("ALL REACHED ASSERTIONS PASSED; autonomous CONDITIONAL model, not physical gate")
```

### entropy_dual_shell_twirl.py

```python
#!/usr/bin/env python3
"""Exact native-shell translation twirl as a free stationary bath candidate.
No reset. No temperature. All weights obtained from graph projections.
Run in same directory as preceding two scripts.
"""
from pathlib import Path
prefix=Path(__file__).with_name("entropy_dual_shell_exchange.py").read_text().split("# One copy of each polarization pair;")[0]
exec(prefix)
from fractions import Fraction as Fr
from collections import Counter
from math import lcm
import sympy as sy

qi={q:i for i,q in enumerate(Q)}
perm=[np.array([qi[half(qmul(g,q))] for q in Q]) for g in Q]
assert all(len(set(p))==120 for p in perm)
assert all(np.array_equal(A[np.ix_(p,p)],A) for p in perm)
assert len({p[root] for p in perm})==120
def translate(T,p):
    U=np.empty_like(T);U[np.ix_(p,p)]=T
    return U
shell=[J@N3@J.T,J@N5@J.T]  # 30 times rank4 shell projector
Ts=[sum((translate(T,p) for p in perm),np.zeros((120,120),dtype=np.int64)) for T in shell]
for T in Ts:
    assert np.trace(T)==14400 and np.all(T.diagonal()==120)
    assert np.array_equal(T@A,A@T)
    assert all(np.array_equal(translate(T,p),T) for p in perm)

# Exact full adjacency minimal polynomial and integer rational projectors.
x=sy.Symbol("x")
pol=(x-12)*(x-3)*x*(x+2)*(x+3)*((x-3)**2-45)*((x-2)**2-20)
def matpoly(f):
    cs=list(map(int,sy.Poly(f,x).all_coeffs()))
    I=np.eye(120,dtype=np.int64);M=np.zeros_like(I)
    bound=0
    for c in cs:
        # max row-sum bound prevents overflow of integer matmul or add
        bound=12*bound+abs(c)
        assert bound<2**62
        M=A@M+c*I
    return M
assert np.count_nonzero(matpoly(pol))==0
proj={}
for a in (3,0,-2,-3):
    f=sy.div(pol,x-a,x)[0];q=int(f.subs(x,a));M=matpoly(f)
    # In this graph the projectors have small exact rational denominator.
    from functools import reduce
    from math import gcd
    gg=reduce(gcd,[abs(q),*map(abs,map(int,M.flat))])
    M=M//gg;q=q//gg
    if q<0:M=-M;q=-q
    assert np.array_equal(M@M,q*M) and np.array_equal(A@M,a*M)
    dim=int(np.trace(M))//q
    assert dim*q==np.trace(M)
    proj[12-a]=(M,q,dim)
    print("exact full graph E",12-a,"rank",dim,"projector denom",q)
assert [proj[e][2] for e in (9,12,14,15)]==[16,25,36,16]
for T,(energies,weights) in zip(Ts,spectra):
    coeff=[Fr(int(w.p),int(w.q))*14400/proj[e][2] for e,w in zip(energies,weights)]
    den=lcm(*(c.denominator*proj[e][1] for e,c in zip(energies,coeff)))
    expr=sum((int(c*den/proj[e][1])*proj[e][0] for e,c in zip(energies,coeff)),np.zeros_like(T))
    assert np.array_equal(den*T,expr)
    print("exact translation twirl scaled coefficients",list(zip(energies,map(str,coeff))),
          "trace 14400; spectral weight per eigenvector native-derived")

# Local cyclic sector projector exact by polynomial interpolation, not
# computed using floats for independence census.
terms=[]
for P,(es,w) in zip((N3,N5),spectra):
    for e,r in zip(es,w):
        ar=12-e;other=[12-a for a in es if a!=e]
        G=(A-other[0]*np.eye(120,dtype=np.int64))@(A-other[1]*np.eye(120,dtype=np.int64))@J@P
        ds=(ar-other[0])*(ar-other[1])
        fac=Fr(int(r.q),900*ds*ds*int(r.p))
        terms.append((G@G.T,fac))
den=lcm(*(f.denominator for _,f in terms))
Cyc=sum((int(f*den)*X0 for X0,f in terms),np.zeros_like(A))
assert np.array_equal(Cyc@Cyc,den*Cyc) and np.trace(Cyc)==24*den
assert np.linalg.norm(Cyc/den-Qb@Qb.T)<1e-10
hist=Counter()
for p in perm:
    tr=int(np.sum(Cyc*translate(Cyc,p)))
    hist[Fr(tr,den*den)]+=1
print("exact local 24-cyclic subspace overlap trace histogram",
      [(str(k),v) for k,v in sorted(hist.items())])
assert sum(hist.values())==120
print("orthogonal root partners",hist[Fr(0)],"(zero only if present)")

# Full 240D two-sector representative H with actual local W_b, no reset.
# H0 spectral resonant projection via the verified local cyclic carriers.
E_h=np.array([18,16]);Eb=np.array([9,12,14,12,14,15])
HH=np.kron(np.diag(E_h),np.eye(120));HB=np.kron(np.eye(2),L)
H0=HH+HB
K=np.kron(Y,Wb)  # Wb already Hermitian i W/sqrt15
check=np.zeros((120,120),complex)
# off-diagonal H3->H5 block: bath energy increases by two.
P12=proj[12][0]/proj[12][1];P14=proj[14][0]/proj[14][1]
check=P14@Wb@P12
K0=np.zeros((240,240),complex)
K0[120:,:120]=Y[1,0]*check
K0[:120,120:]=K0[120:,:120].conj().T
assert np.linalg.norm(H0@K0-K0@H0)<1e-10
ev,Z=eigh(H0+K0)
for a in (Fr(0),Fr(1,2),Fr(1)):
    # a = source shell sector probability, NOT equilibrium temperature.
    rb=((1-float(a))*Ts[0]+float(a)*Ts[1])/14400
    r12=(1-a)*Fr(1,50)+a*Fr(1,150)
    r14=(1-a)*Fr(1,120)+a*Fr(1,72)
    p_eq=r12/(r12+r14)
    print("twirled prep P5",a,"stationary hidden P5",p_eq,"per-eigenvector r12,r14",r12,r14)
    rho=np.kron(np.diag([1-float(p_eq),float(p_eq)]),rb)
    assert np.linalg.norm((H0+K0)@rho-rho@(H0+K0))<1e-12
    for p in (0.,.5,float(p_eq),1.):
        rho=np.kron(np.diag([1-p,p]),rb)
        pre=float(np.trace(rho@H0).real)
        for t in (1.,np.pi,16.,64.):
            U=(Z*np.exp(-1j*t*ev))@Z.conj().T
            state=U@rho@U.conj().T
            sp=float(np.trace(state[120:,120:]).real)
            s=np.sin(t/2)**2+np.sin(t/sqrt(20))**2
            f=4*float(r12)*s;rev=4*float(r14)*s
            assert abs(sp-((1-p)*f+p*(1-rev)))<1e-11
            assert abs(np.trace(state@H0).real-pre)<1e-10
            # Two-time population-changing event probabilities use the
            # actual transition blocks of this autonomous unitary.
            uf=U[120:,:120];ur=U[:120,120:]
            f0=float(np.trace(uf@rb@uf.conj().T).real)
            r0=float(np.trace(ur@rb@ur.conj().T).real)
            assert abs(f-f0)<1e-11 and abs(rev-r0)<1e-11
            if t==np.pi:
                print("twirl a,p,t",a,p,t,"p(t)",sp,
                      "joint forward,reverse",((1-p)*f0,p*r0),
                      "energy delta hidden",2*(p-sp))
        avgp=(1-p)*4*float(r12)+p*(1-4*float(r14))
        print("time-averaged conditional p (not attraction)",a,p,avgp)
    # Every event-changing pair has forward/reverse equality in the
    # stationary product. Uniform source translations select a stationary
    # free bath, but a mixed shell seed a is still a preparation choice.
print("ALL REACHED ASSERTIONS PASSED; no user target inserted")
```

### entropy_dual_shell_current.py

```python
#!/usr/bin/env python3
"""No-reset energy current and geometry-moving collision replay."""
from pathlib import Path
prefix=Path(__file__).with_name("entropy_dual_shell_twirl.py").read_text().split("for a in (Fr(0),Fr(1,2),Fr(1)):")[0]
exec(prefix)
from scipy.linalg import schur
rb=(Ts[0]+Ts[1])/28800
p_eq=Fr(6,11)
rho=np.kron(np.diag([1-float(p_eq),float(p_eq)]),rb)
H=H0+K0
current=1j*(H@HH-HH@H)
assert np.linalg.norm(current-current.conj().T)<1e-12
assert np.linalg.norm(current+1j*(H@HB-HB@H))<1e-10
assert abs(np.trace(rho@current))<1e-12
assert np.linalg.norm(H@rho-rho@H)<1e-12
d=Fr(1,165)
print("stationary current line coefficients",8*d,Fr(8,5)*d,
      "equal-time",Fr(48,5)*d,"frequency ratio sqrt(5)")
for t in (0.,1.,np.pi,8.,16.,32.,64.):
    U=(Z*np.exp(-1j*t*ev))@Z.conj().T
    Jt=U.conj().T@current@U
    c=np.trace(rho@Jt@current)
    ref=8*float(d)*np.cos(t)+8*float(d)/5*np.cos(t/sqrt(5))
    assert abs(c-ref)<1e-11
    diff=U.conj().T@HH@U-HH
    ms=float(np.trace(rho@diff@diff).real)
    refms=32*float(d)*(np.sin(t/2)**2+np.sin(t/sqrt(20))**2)
    assert abs(ms-refms)<1e-10
    print("stationary current t",t,"C(t)",c.real,"energy change mean square",ms,
          "mean energy current",float(np.trace(rho@Jt).real))

# Alternative autonomous geometry-clock: a fixed left translation by q0
# at each update, then the same interaction in the translated local frame.
# This is a declared Floquet step, not derivation of time from URT.
# Full swap is the polar part of the exact resonant K0, identity on kernel;
# compare with the actual amplitude-generated unit-tick evolution.
g=perm[qi[q0]]
G=np.eye(120)[:,g];G=np.kron(np.eye(2),G)
assert np.array_equal(np.linalg.matrix_power(G,10),np.eye(240))
assert np.linalg.norm(G@H0-H0@G)<1e-12
assert np.linalg.norm(G@rho-rho@G)<1e-12
kk,Vk=eigh(K0)
S=(Vk*np.where(abs(kk)>1e-9,np.sign(kk),1.))@Vk.conj().T
assert np.linalg.norm(S@S-np.eye(240))<1e-10
assert np.linalg.norm(S@H0-H0@S)<1e-10
R=(Vk*np.exp(-1j*kk))@Vk.conj().T
P=np.diag(np.r_[np.zeros(120),np.ones(120)])
for name,U in [("local full swap",S),("moving full swap",G@S),
               ("moving actual amplitudes",G@R)]:
    assert np.linalg.norm(U@U.conj().T-np.eye(240))<1e-10
    assert np.linalg.norm(U@H0-H0@U)<1e-10
    assert np.linalg.norm(U@rho-rho@U)<1e-11
    T,V=schur(U,output="complex")
    lam=np.diag(T);assert np.linalg.norm(T-np.diag(lam))<1e-10
    equal=abs(lam[:,None]-lam[None,:])<1e-9
    assert np.max(abs((equal.astype(int)@equal.astype(int)>0)!=equal))==0
    PO=V.conj().T@P@V
    print("Floquet",name,"phase blocks",sum(1/equal.sum(0)))
    for p in (0.,.25,.5,float(p_eq),1.):
        init=np.kron(np.diag([1-p,p]),rb);X=V.conj().T@init@V
        w=X*PO.T
        pav=float(w[equal].sum().real)
        vals=[]
        for n in (1,2,5,10,20,50,100,500):
            l=lam**n
            pp=float(np.sum(w*l[:,None]*l[None,:].conj()).real)
            vals.append((n,pp))
            if p==float(p_eq):assert abs(pp-p)<1e-10
        # Exact finite Cesaro sum at n up to 4096 computed without loops.
        q=lam[:,None]*lam[None,:].conj()
        factor=np.ones_like(q)
        sel=~equal;factor[sel]=(1-q[sel]**4096)/(4096*(1-q[sel]))
        pav4096=float(np.sum(w*factor).real)
        print("Floquet prep",p,"samples",vals,"Cesaro 4096",pav4096,
              "diagonal ensemble",pav)
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_dual_shell_resonance_bound.py

```python
#!/usr/bin/env python3
"""Energy-shell universal transition bound; exact moving-clock active ranks."""
from pathlib import Path
prefix=Path(__file__).with_name("entropy_dual_shell_twirl.py").read_text().split("for a in (Fr(0),Fr(1,2),Fr(1)):")[0]
exec(prefix)
from sympy.polys.matrices import DomainMatrix

# Check all real adjacency roots symbolically: only bath energy pair
# with difference +2 (hidden 18->16) is 12->14.
roots=sy.solve(pol,x)
energies=[12-a for a in roots]
matches=[(i,j) for i in energies for j in energies if sy.simplify(j-i-2)==0]
assert matches==[(12,14)],matches
print("all graph energies",energies,"exact +2 resonance",matches)

# Active spans for one order-10 moving frame. Each local term is a
# positive projector scaled by integer; summing translated projectors
# gives span rank, independent of numerical basis or cutoff.
g=perm[qi[q0]]
orbit=[np.arange(120)]
for _ in range(9):orbit.append(g[orbit[-1]])
assert np.array_equal(g[orbit[-1]],orbit[0])
def exact_rank(M):
    # rational domain; no floating tolerance
    return DomainMatrix.from_Matrix(sy.Matrix(M)).rank()
for e,ids in [(12,[1,3]),(14,[2,4])]:
    scale=lcm(*(terms[i][1].denominator for i in ids))
    T=sum((int(terms[i][1]*scale)*terms[i][0] for i in ids),np.zeros_like(A))
    assert np.array_equal(T@T,scale*T) and np.trace(T)==8*scale
    for label,pg in [("local",[orbit[0]]),("C10",orbit),("whole 2I",perm)]:
        M=sum((translate(T,p) for p in pg),np.zeros_like(A))
        rank=exact_rank(M)
        print("energy",e,label,"exact active span rank",rank)

# For ANY unitary commuting with H0, only the 61-dimensional resonant
# energy shell has both hidden species. Every offdiagonal block has
# equal squared Hilbert-Schmidt norm Theta, <= min(25,36).
rb=(Ts[0]+Ts[1])/28800
U12=V[:,abs(E-12)<1e-9]
U14=V[:,abs(E-14)<1e-9]
assert U12.shape[1]==25 and U14.shape[1]==36
F0=np.zeros((240,25));F1=np.zeros((240,36))
F0[:120]=U12;F1[120:]=U14
Z0=np.column_stack((F0,F1))
assert np.linalg.norm(Z0.T@Z0-np.eye(61))<1e-12
swap=np.eye(240)-F0@F0.T-F1[:,:25]@F1[:,:25].T+F0@F1[:,:25].T+F1[:,:25]@F0.T
fft=np.exp(2j*np.pi*np.outer(np.arange(61),np.arange(61))/61)/sqrt(61)
fourier=np.eye(240)-Z0@Z0.T+Z0@fft@Z0.T
for label,U in [("maximal rank swap",swap),("61D Fourier",fourier)]:
    assert np.linalg.norm(U@U.conj().T-np.eye(240))<1e-10
    assert np.linalg.norm(U@H0-H0@U)<1e-10
    theta=float(np.sum(abs(U[120:,:120])**2));rev=float(np.sum(abs(U[:120,120:])**2))
    assert abs(theta-rev)<1e-12 and theta<=25+1e-12
    ref=25 if label=="maximal rank swap" else 25*36/61
    assert abs(theta-ref)<1e-10
    for p in (0.,.5,6/11,1.):
        rho=np.kron(np.diag([1-p,p]),rb)
        rr=U@rho@U.conj().T
        pp=float(np.trace(rr[120:,120:]).real)
        ans=p+theta*((1-p)/75-p/90)
        assert abs(pp-ans)<1e-11
        print(label,"Theta",theta,"prep",p,"p after",pp)

print("exact p=0 upper",Fr(25,75),"p=1 lower",1-Fr(25,90),
      "stationary p",Fr(6,11),"all H0-preserving unitaries on these carriers")
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_dual_shell_wave_dispersion.py

```python
#!/usr/bin/env python3
"""Compare stiffness-as-energy and canonical square-root wave frequency.
No calibration; length-dilation ratios are model-relative, not redshift.
"""
from pathlib import Path
prefix=Path(__file__).with_name("entropy_dual_shell_exchange.py").read_text().split("ev,Z=unitary(H0+K0)")[0]
exec(prefix)
import sympy as sy
from itertools import product
gap=sy.sqrt(18)-sy.sqrt(16)
matches=[]
for a,b in product((9,12,14),(12,14,15)):
    if a==b:continue
    lo,hi=sorted((a,b))
    # Radical equality would force lo+hi=34, lo*hi=288.
    assert not (lo+hi==34 and lo*hi==288)
    ratio=sy.simplify((sy.sqrt(hi)-sy.sqrt(lo))/gap)
    print("canonical wave pair",lo,hi,"resonant scale relative reference",ratio,"float",float(ratio))
assert matches==[]
EH=np.kron(np.diag(np.sqrt([18,16])),np.eye(6))
EB=np.kron(np.eye(2),np.diag(np.sqrt([9,12,14,12,14,15])))
HF=EH+EB
ee=np.diag(HF)
res=np.where(abs(ee[:,None]-ee[None,:])<1e-11,K,0)
assert np.count_nonzero(res)==0
print("canonical no resonant coupling at unit graph scale; compare FULL nonconserving-free-energy Hamiltonian")
for rba in (0.,.5,1.):
    for p in (0.,.5,1.):
        rho=np.kron(np.diag([1-p,p]),rho_shell(rba));H=HF+K
        ev,Z=eigh(H)
        pobs=np.kron(np.diag([0,1]),np.eye(6))
        E0=np.trace(rho@H).real;S0=entropy(rho)
        for t in (1.,np.pi,16.,64.):
            r=evolution(rho,ev,Z,t)
            assert abs(np.trace(r@H).real-E0)<1e-10 and abs(entropy(r)-S0)<1e-10
            pr=float(np.trace(r@pobs).real)
            if t in (np.pi,64.):
                print("canonical full a,p,t",rba,p,t,"P5",pr,"Etotal",E0)
        rd=dephase(rho,ev,Z)
        print("canonical full dephased average",rba,p,float(np.trace(rd@pobs).real))
print("ALL REACHED ASSERTIONS PASSED")
```

## Captured successful outputs

### returns

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
Markov nearest-neighbour first mean 5.999999999999998 first-return survival [(1, np.float64(0.7500000000000001)), (2, np.float64(0.4999999999999999)), (4, np.float64(0.31770833333333326)), (8, np.float64(0.18645392523871518)), (16, np.float64(0.09380390058145104)), (64, np.float64(0.002009552072495776))]
Markov heat tau=0.08333333333333333 first mean 5.999999999999956 first-return survival [(1, np.float64(0.46283619332095693)), (2, np.float64(0.38537867725552866)), (4, np.float64(0.2881461758353012)), (8, np.float64(0.1900957271102492)), (16, np.float64(0.10513216044595888)), (64, np.float64(0.004648595917545991))]
Markov heat tau=1 first mean 5.999999999999812 first-return survival [(1, np.float64(0.816464207620838)), (2, np.float64(0.6817799045926017)), (4, np.float64(0.4775883268331683)), (8, np.float64(0.23447367700968438)), (16, np.float64(0.05651672044700336)), (64, np.float64(1.1083428007759177e-05))]
Markov heat tau=1.2566370614359172 first mean 5.999999999999771 first-return survival [(1, np.float64(0.8239750359093361)), (2, np.float64(0.6877679255854028)), (4, np.float64(0.4798665912111514)), (8, np.float64(0.23362208475550683)), (16, np.float64(0.05537334508645854)), (64, np.float64(9.817975606576829e-06))]
Markov heat tau=3.141592653589793 first mean 5.999999999999472 first-return survival [(1, np.float64(0.8332088886383331)), (2, np.float64(0.6943614038820194)), (4, np.float64(0.4822242436068744)), (8, np.float64(0.23258193352318512)), (16, np.float64(0.054104059092487694)), (64, np.float64(8.573399900436256e-06))]
Markov heat tau=6.283185307179586 first mean 5.999999999998966 first-return survival [(1, np.float64(0.8333332404144155)), (2, np.float64(0.6944443824984272)), (4, np.float64(0.48225306491066444)), (8, np.float64(0.2325680497340975)), (16, np.float64(0.05408790499426081)), (64, np.float64(8.558562266968375e-06))]
coherent 3 tau 0.08333333333333333 distinct phases 3 mean first 3.000000000000012 killed radius 0.9962370188835487 no-event [(1, np.float64(0.02064137819773389)), (2, np.float64(0.020224157059553695)), (4, np.float64(0.01950475243124873)), (8, np.float64(0.018732441955968102)), (16, np.float64(0.01813192099896284)), (64, np.float64(0.010301153936172676))] n64 count mean,var,H 58.133493266966475 182.2218250140525 2.0219347205180456 global S 0
coherent 5 tau 0.08333333333333333 distinct phases 3 mean first 2.999999999999951 killed radius 0.9990403304070739 no-event [(1, np.float64(0.006920374538143245)), (2, np.float64(0.006872815148948444)), (4, np.float64(0.006782223859963509)), (8, np.float64(0.006633262879403029)), (16, np.float64(0.006490832548183298)), (64, np.float64(0.005407250022969723))] n64 count mean,var,H 60.57698456980628 115.85905562973673 1.5534803470280913 global S 0
phase count pair 0.08333333333333333 [3, 3]
coherent 3 tau 1 distinct phases 3 mean first 3.0 killed radius 0.6903870402618725 no-event [(1, np.float64(0.9088030880286451)), (2, np.float64(0.5673745279060894)), (4, np.float64(0.09954111261136767)), (8, np.float64(0.0045575298665293)), (16, np.float64(1.234348116444092e-05)), (64, np.float64(4.4150424990501935e-21))] n64 count mean,var,H 24.989406935342075 91.04534362290293 3.220580414900008 global S 0
coherent 5 tau 1 distinct phases 3 mean first 3.0 killed radius 0.8619111357508366 no-event [(1, np.float64(0.6103673148685267)), (2, np.float64(0.5257043872673112)), (4, np.float64(0.15563148161027757)), (8, np.float64(0.041520359920971306)), (16, np.float64(0.003113732608109413)), (64, np.float64(2.00240376386177e-09))] n64 count mean,var,H 30.535278545936485 181.3914138148562 3.6108379023154105 global S 0
phase count pair 1 [3, 3]
coherent 3 tau 1.2566370614359172 distinct phases 2 mean first 1.9999999999999998 killed radius 0.3090169943749474 no-event [(1, np.float64(0.9045084971874737)), (2, np.float64(0.08637287570313157)), (4, np.float64(0.0007876020459029553)), (8, np.float64(6.548860633520629e-08)), (16, np.float64(4.527761827007913e-16)), (64, np.float64(4.945275897316071e-65))] n64 count mean,var,H 33.31372543632781 48.5201035151802 2.922831654754431 global S 0
coherent 5 tau 1.2566370614359172 distinct phases 3 mean first 3.0 killed radius 0.7812072409837134 no-event [(1, np.float64(0.7328323892013918)), (2, np.float64(0.6982937991984794)), (4, np.float64(0.1907306004266628)), (8, np.float64(0.017496533154993527)), (16, np.float64(0.0002595630711072567)), (64, np.float64(1.327112042435988e-14))] n64 count mean,var,H 26.888319914078124 114.02083980541951 3.3917604859562003 global S 0
phase count pair 1.2566370614359172 [2, 3]
coherent 3 tau 2.0943951023931953 distinct phases 2 mean first 2.0 killed radius 0.6082762530298216 no-event [(1, np.float64(0.6300000000000006)), (2, np.float64(0.23309999999999986)), (4, np.float64(0.0319113899999999)), (8, np.float64(0.0005980708259378947)), (16, np.float64(2.1007114880963968e-07)), (64, np.float64(3.945019603839312e-28))] n64 count mean,var,H 38.394424314103816 170.45968248930484 3.366673306362374 global S 0
coherent 5 tau 2.0943951023931953 distinct phases 2 mean first 2.0 killed radius 0.49999999999999933 no-event [(1, np.float64(0.7500000000000004)), (2, np.float64(0.18749999999999964)), (4, np.float64(0.011718749999999955)), (8, np.float64(4.577636718749964e-05)), (16, np.float64(6.984919309615977e-10)), (64, np.float64(8.816207631166587e-39))] n64 count mean,var,H 36.05187376296621 120.91351795731245 3.256048777934982 global S 0
phase count pair 2.0943951023931953 [2, 2]
coherent 3 tau 3.141592653589793 distinct phases 2 mean first 2.0 killed radius 0.6 no-event [(1, np.float64(0.64)), (2, np.float64(0.23040000000000002)), (4, np.float64(0.029859840000000037)), (8, np.float64(0.0005015306502144011)), (16, np.float64(1.4148730862127006e-07)), (64, np.float64(7.132430070307088e-29))] n64 count mean,var,H 38.22160728560613 166.20389079531208 3.357822870956164 global S 0
coherent 5 tau 3.141592653589793 distinct phases 2 mean first 2.0 killed radius 0.3333333333333334 no-event [(1, np.float64(0.888888888888889)), (2, np.float64(0.09876543209876547)), (4, np.float64(0.001219326322206984)), (8, np.float64(1.8584458500335164e-07)), (16, np.float64(4.317276221883509e-15)), (64, np.float64(6.785305138568938e-61))] n64 count mean,var,H 33.613176225163485 56.08142937487379 2.9701160456552884 global S 0
phase count pair 3.141592653589793 [2, 2]
coherent 3 tau 6.283185307179586 distinct phases 1 mean first 1.0 killed radius 0 no-event [(1, np.float64(0.0)), (2, np.float64(0.0)), (4, np.float64(0.0)), (8, np.float64(0.0)), (16, np.float64(0.0)), (64, np.float64(0.0))] n64 count mean,var,H 64.0 0.0 0.0 global S 0
coherent 5 tau 6.283185307179586 distinct phases 1 mean first 1.0 killed radius 0 no-event [(1, np.float64(0.0)), (2, np.float64(0.0)), (4, np.float64(0.0)), (8, np.float64(0.0)), (16, np.float64(0.0)), (64, np.float64(0.0))] n64 count mean,var,H 64.0 0.0 0.0 global S 0
phase count pair 6.283185307179586 [1, 1]
ALL REACHED ASSERTIONS PASSED
```

### exchange

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed
resonant pairs h,b labels (0=P3,1=P5; b 0..5) [(0, 1, 1, 4, np.float64(30.0), np.complex128(-0.5000000000000001+0j)), (0, 3, 1, 2, np.float64(30.0), np.complex128(0.22360679774997896-0j))]
exact squared exchange amplitudes 1/20 and 1/4; only total free energy 30
resonant prep shell P5 0.0 hidden P5 0.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.1149244235329651, 17.770151152934073, 12.229848847065933, 0.3566887647876818, 0.3566887647876819, -2.220446049250313e-16, 0.7133775295753639)
resonant prep shell P5 0.0 hidden P5 0.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5000000000000001, 17.0, 13.0, 0.6931471805599453, 0.6931471805599453, 0.0, 1.3862943611198906)
resonant prep shell P5 0.0 hidden P5 0.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.48941487008084633, 17.021170259838307, 12.978829740161693, 0.6929230738673644, 0.6929230738673644, -2.220446049250313e-16, 1.385846147734729)
resonant prep shell P5 0.0 hidden P5 0.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.15203569239261255, 17.695928615214775, 12.304071384785225, 0.4262240109475276, 0.4262240109475276, 0.0, 0.8524480218950552)
exact infinite-time population avg 0.0 0.0 0.25000000000000006 free energy 30.0 dephased joint S 1.3762266043445464 initial S 1.1102230246251564e-16
resonant prep shell P5 0.0 hidden P5 0.25 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.33250540246785043, 17.334989195064303, 12.1650108049357, 0.6359387474036369, 0.32519490440959176, 0.5623351446188083, 0.39879850719442034)
resonant prep shell P5 0.0 hidden P5 0.25 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5936902875911707, 16.81261942481766, 12.687380575182342, 0.6754872352994724, 1.0473884964753453, 0.5623351446188083, 1.1605405871560095)
resonant prep shell P5 0.0 hidden P5 0.25 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.6036781072294037, 16.792643785541195, 12.707356214458809, 0.6714921094397398, 1.1212183998338872, 0.5623351446188083, 1.2303753646548186)
resonant prep shell P5 0.0 hidden P5 0.25 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.29126616504341696, 17.417467669913165, 12.082532330086835, 0.6032814968270909, 0.8477165396295403, 0.5623351446188083, 0.888662891837823)
exact infinite-time population avg 0.0 0.25 0.4000000000000001 free energy 29.500000000000004 dephased joint S 1.9039043899353574 initial S 0.5623351446188083
resonant prep shell P5 0.0 hidden P5 0.5 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5500863814027358, 16.89982723719453, 12.100172762805471, 0.6881214644230152, 0.2725492917465045, 0.6931471805599453, 0.2675235756095745)
resonant prep shell P5 0.0 hidden P5 0.5 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.6873805751823412, 16.625238849635316, 12.374761150364684, 0.6211805027418124, 1.0793935746628418, 0.6931471805599453, 1.0074268968447089)
resonant prep shell P5 0.0 hidden P5 0.5 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.7179413443779611, 16.564117311244075, 12.435882688755923, 0.5948871432499584, 1.129077513636774, 0.6931471805599453, 1.0308174763267872)
resonant prep shell P5 0.0 hidden P5 0.5 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.4304966376942214, 17.139006724611555, 11.860993275388443, 0.6834543883680327, 0.9782542209439358, 0.6931471805599453, 0.9685614287520231)
exact infinite-time population avg 0.0 0.5 0.55 free energy 29.0 dephased joint S 2.0000590668484968 initial S 0.6931471805599453
resonant prep shell P5 0.0 hidden P5 1.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.9852483392725064, 16.029503321454985, 11.970496678545011, 0.0768412125277003, 0.0768412125277003, 1.1102230246251564e-16, 0.1536824250554005)
resonant prep shell P5 0.0 hidden P5 1.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.8747611503646822, 16.250477699270636, 11.749522300729364, 0.3772346805320338, 0.37723468053203363, -2.220446049250313e-16, 0.7544693610640676)
resonant prep shell P5 0.0 hidden P5 1.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.9464678186750758, 16.10706436264985, 11.892935637350153, 0.2087870363755739, 0.208787036375574, 0.0, 0.4175740727511479)
resonant prep shell P5 0.0 hidden P5 1.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.7089575829958302, 16.582084834008338, 11.417915165991662, 0.6030824092743942, 0.6030824092743942, 0.0, 1.2061648185487883)
exact infinite-time population avg 0.0 1.0 0.85 free energy 28.0 dephased joint S 1.237597168232557 initial S 1.1102230246251564e-16
resonant prep shell P5 0.5 hidden P5 0.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.06155989530189737, 17.87688020939621, 13.123119790603798, 0.23123823069498028, 0.8113152671976133, 0.6931471805599452, 0.3494063173326485)
resonant prep shell P5 0.5 hidden P5 0.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.2847885693431439, 17.430422861313712, 13.569577138686288, 0.5974192623612814, 0.9112485151530793, 0.6931471805599453, 0.8155205969544154)
resonant prep shell P5 0.5 hidden P5 0.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.25957748540845765, 17.480845029183087, 13.519154970816917, 0.5726145160657731, 0.8843238666386639, 0.6931471805599452, 0.7637912021444919)
resonant prep shell P5 0.5 hidden P5 0.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.1568629620307979, 17.686274075938407, 13.313725924061597, 0.4344311483710694, 0.959113757831186, 0.6931471805599453, 0.7003977256423101)
exact infinite-time population avg 0.5 0.0 0.16666666666666669 free energy 31.0 dephased joint S 1.9447248801325563 initial S 0.6931471805599453
resonant prep shell P5 0.5 hidden P5 0.25 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.2799604109438657, 17.44007917811227, 13.059920821887733, 0.592915923216577, 0.8442619260745942, 1.2554823251787537, 0.18169552411241763)
resonant prep shell P5 0.5 hidden P5 0.25 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.3854365708029432, 17.229126858394118, 13.270873141605888, 0.6666629787249616, 1.2857713707787009, 1.2554823251787535, 0.696952024324909)
resonant prep shell P5 0.5 hidden P5 0.25 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.376814732630622, 17.24637053473876, 13.253629465261248, 0.6624832289887387, 1.4100309116012388, 1.2554823251787537, 0.8170318154112237)
resonant prep shell P5 0.5 hidden P5 0.25 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.31226245784850065, 17.375475084303, 13.124524915697004, 0.6208989513600119, 1.2181738442536527, 1.2554823251787535, 0.5835904704349111)
exact infinite-time population avg 0.5 0.25 0.325 free energy 30.500000000000004 dephased joint S 2.311872367790197 initial S 1.2554823251787537
resonant prep shell P5 0.5 hidden P5 0.5 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.49836092658583403, 17.003278146828332, 12.99672185317167, 0.6931418074270077, 0.8556041260663574, 1.3862943611198906, 0.16245157237347452)
resonant prep shell P5 0.5 hidden P5 0.5 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.48608457226274243, 17.027830855474516, 12.972169144525486, 0.6927598522914112, 1.3875559102418358, 1.3862943611198906, 0.6940214014133563)
resonant prep shell P5 0.5 hidden P5 0.5 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.49405197985278626, 17.01189604029443, 12.988103959705574, 0.6930764210036146, 1.5418744071402117, 1.3862943611198906, 0.8486564670239358)
resonant prep shell P5 0.5 hidden P5 0.5 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.46766195366620344, 17.064676092667597, 12.935323907332409, 0.6910542215113966, 1.2979994162579829, 1.3862943611198906, 0.6027592766494889)
exact infinite-time population avg 0.5 0.5 0.4833333333333334 free energy 30.0 dephased joint S 2.4116519061010377 initial S 1.3862943611198906
resonant prep shell P5 0.5 hidden P5 1.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.9351619578697706, 16.12967608426046, 12.87032391573954, 0.24007708011403472, 0.8264707190709633, 0.6931471805599453, 0.3734006186250528)
resonant prep shell P5 0.5 hidden P5 1.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.6873805751823411, 16.625238849635316, 12.374761150364684, 0.6211805027418125, 0.9773383718120696, 0.6931471805599453, 0.9053716939939368)
resonant prep shell P5 0.5 hidden P5 1.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.7285264742971147, 16.542947051405772, 12.457052948594232, 0.5847189402889734, 0.9243310122439704, 0.6931471805599453, 0.8159027719729984)
resonant prep shell P5 0.5 hidden P5 1.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.7784609453016089, 16.443078109396783, 12.556921890603219, 0.5288490009444518, 1.0377804520190153, 0.6931471805599453, 0.8734822724035217)
exact infinite-time population avg 0.5 1.0 0.8 free energy 29.0 dephased joint S 1.990934692169886 initial S 0.6931471805599453
resonant prep shell P5 1.0 hidden P5 0.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.008195367070829638, 17.983609265858345, 14.01639073414166, 0.04753376293969218, 0.04753376293969207, 0.0, 0.09506752587938425)
resonant prep shell P5 1.0 hidden P5 0.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.06957713868628766, 17.860845722627428, 14.139154277372576, 0.25254376014071667, 0.2525437601407169, -2.220446049250313e-16, 0.5050875202814338)
resonant prep shell P5 1.0 hidden P5 0.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.02974010073606902, 17.940519798527863, 14.059480201472141, 0.13383756881469275, 0.13383756881469286, -4.440892098500627e-16, 0.26767513762938605)
resonant prep shell P5 1.0 hidden P5 0.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.16169023166898322, 17.676619536662034, 14.323380463337967, 0.4424620708562112, 0.44246207085621175, -2.220446049250313e-16, 0.8849241417124232)
exact infinite-time population avg 1.0 0.0 0.08333333333333333 free energy 32.0 dephased joint S 1.1269287948006759 initial S -2.220446049250313e-16
resonant prep shell P5 1.0 hidden P5 0.25 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.22741541941988097, 17.545169161160242, 13.954830838839763, 0.5361344543996457, 0.17423383355839545, 0.5623351446188078, 0.14803314333923323)
resonant prep shell P5 1.0 hidden P5 0.25 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.17718285401471573, 17.64563429197057, 13.854365708029434, 0.46709471965881827, 0.7954366912092807, 0.5623351446188082, 0.7001962662492908)
resonant prep shell P5 1.0 hidden P5 0.25 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.14995135803184023, 17.700097283936323, 13.799902716063684, 0.4226247041172661, 0.8293964489706863, 0.5623351446188081, 0.6896860084691443)
resonant prep shell P5 1.0 hidden P5 0.25 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.33325875065358435, 17.333482498692835, 14.166517501307172, 0.6364624590043629, 0.7008682520299473, 0.5623351446188081, 0.7749955664155022)
exact infinite-time population avg 1.0 0.25 0.24999999999999997 free energy 31.500000000000004 dephased joint S 1.7470262044661464 initial S 0.5623351446188084
resonant prep shell P5 1.0 hidden P5 0.5 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.44663547176893226, 17.106729056462136, 13.893270943537866, 0.6874407721609241, 0.2550781629344599, 0.6931471805599452, 0.2493717545354388)
resonant prep shell P5 1.0 hidden P5 0.5 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.2847885693431438, 17.430422861313716, 13.56957713868629, 0.5974192623612813, 0.9987022649150833, 0.6931471805599452, 0.9029743467164193)
resonant prep shell P5 1.0 hidden P5 0.5 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.27016261532761143, 17.45967476934478, 13.540325230655224, 0.5834205139309351, 1.0981181539543818, 0.6931471805599453, 0.9883914873253717)
resonant prep shell P5 1.0 hidden P5 0.5 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5048272696381855, 16.99034546072363, 14.009654539276372, 0.693100574771588, 0.761355782219983, 0.6931471805599453, 0.7613091764316257)
exact infinite-time population avg 1.0 0.5 0.41666666666666663 free energy 31.0 dephased joint S 1.9356005054539454 initial S 0.6931471805599452
resonant prep shell P5 1.0 hidden P5 1.0 t 1.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.8850755764670348, 16.22984884706593, 13.770151152934071, 0.3566887647876821, 0.3566887647876821, -2.220446049250313e-16, 0.7133775295753644)
resonant prep shell P5 1.0 hidden P5 1.0 t 3.141592653589793 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5, 17.0, 13.000000000000002, 0.6931471805599453, 0.6931471805599453, 0.0, 1.3862943611198906)
resonant prep shell P5 1.0 hidden P5 1.0 t 16.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.5105851299191538, 16.978829740161693, 13.02117025983831, 0.6929230738673643, 0.6929230738673643, -2.220446049250313e-16, 1.3858461477347288)
resonant prep shell P5 1.0 hidden P5 1.0 t 64.0 p,Eh,Eb,Sh,Sb,Sjoint,I (0.8479643076073876, 16.304071384785228, 13.695928615214779, 0.4262240109475275, 0.4262240109475275, 0.0, 0.852448021895055)
exact infinite-time population avg 1.0 1.0 0.7499999999999999 free energy 30.000000000000004 dephased joint S 1.3579778549873245 initial S -2.220446049250313e-16
control shell 0.0 t pi (0.2847885693431439, 17.430422861313712, 13.569577138686288, 0.5974192623612814, 0.9112485151530793, 0.6931471805599453, 0.8155205969544154)
control shell 0.5 t pi (0.48608457226274243, 17.027830855474516, 12.972169144525486, 0.6927598522914112, 1.3875559102418358, 1.3862943611198906, 0.6940214014133563)
control shell 1.0 t pi (0.6873805751823411, 16.625238849635316, 12.374761150364684, 0.6211805027418125, 0.9773383718120696, 0.6931471805599453, 0.9053716939939368)
control energy dephased shell 0.0 t pi (0.2847885693431439, 17.430422861313712, 13.569577138686288, 0.5974192623612814, 1.3343430851678582, 1.713675819945908, 0.21808652758323177)
control energy dephased shell 0.5 t pi (0.48608457226274243, 17.027830855474516, 12.972169144525486, 0.6927598522914112, 1.7200866411133764, 2.4068230005058533, 0.006023492898934446)
control energy dephased shell 1.0 t pi (0.6873805751823411, 16.625238849635316, 12.374761150364684, 0.6211805027418125, 1.3693293186170576, 1.713675819945908, 0.2768340014129622)
control uniform cyclic 0.0 t pi (0.2362438053529543, 17.527512389294092, 13.139154277372576, 0.5467114241976795, 1.5307558981213165, 1.7917594692280545, 0.2857078530909414)
control uniform cyclic 0.5 t pi (0.49999999999999994, 17.0, 12.666666666666666, 0.6931471805599453, 1.7917594692280547, 2.484906649788, 0.0)
control uniform cyclic 1.0 t pi (0.7637561946470456, 16.472487610705905, 12.194179055960756, 0.5467114241976795, 1.5307558981213163, 1.7917594692280547, 0.28570785309094116)
full unaveraged 0.0 1.0 p,Eh,Eb,Sh,Sb,S,I (0.2214705350248391, 17.557058929950337, 13.213674277373187, 0.5287628772923435, 0.8481439918738509, 0.6931471805599451, 0.6837596886062495) Eint 0.22926679267650235 Et 31.0
full unaveraged 0.0 3.141592653589793 p,Eh,Eb,Sh,Sb,S,I (0.2973135459673751, 17.405372908065257, 13.523432927730152, 0.6085708623999624, 1.0736635754548731, 0.6931471805599451, 0.9890872572948904) Eint 0.07119416420461158 Et 31.0
full unaveraged 0.0 16.0 p,Eh,Eb,Sh,Sb,S,I (0.14516125904926563, 17.709677481901476, 13.310951420516437, 0.4142231583971934, 0.9116575600107942, 0.6931471805599452, 0.6327335378480425) Eint -0.020628902417893617 Et 31.0
full unaveraged 0.0 64.0 p,Eh,Eb,Sh,Sb,S,I (0.22399433385312914, 17.552011332293745, 13.636743945725444, 0.5319171673879423, 1.140085303139559, 0.6931471805599452, 0.9788552899675562) Eint -0.18875527801917774 Et 31.0
full infinite-time population avg 0.0 0.21861769926458385
full unaveraged 0.5 1.0 p,Eh,Eb,Sh,Sb,S,I (0.46642319842924995, 17.067153603141502, 12.833790630381337, 0.6908906795756001, 0.9944223281565923, 1.3862943611198906, 0.29901864661230193) Eint 0.09905576647717214 Et 30.0
full unaveraged 0.5 3.141592653589793 p,Eh,Eb,Sh,Sb,S,I (0.46777971805940577, 17.064440563881192, 12.988677932050445, 0.6910694480333264, 1.405081338907661, 1.3862943611198906, 0.7098564258210971) Eint -0.053118495931623044 Et 30.0
full unaveraged 0.5 16.0 p,Eh,Eb,Sh,Sb,S,I (0.4892486914588135, 17.021502617082373, 13.00706206835222, 0.6929159814710275, 1.407890664267734, 1.3862943611198906, 0.714512284618871) Eint -0.028564685434586044 Et 30.0
full unaveraged 0.5 64.0 p,Eh,Eb,Sh,Sb,S,I (0.37600541816441907, 17.247989163671164, 12.893726534892572, 0.6620746757744584, 1.4858552323017244, 1.3862943611198906, 0.7616355469562921) Eint -0.14171569856372543 Et 30.0
full infinite-time population avg 0.5 0.46312849549171287
full unaveraged 1.0 1.0 p,Eh,Eb,Sh,Sb,S,I (0.7113758618336607, 16.577248276332668, 12.453906983389485, 0.6009151566608862, 0.9074689969806304, 0.6931471805599455, 0.8152369730815713) Eint -0.031155259722158105 Et 29.000000000000004
full unaveraged 1.0 3.141592653589793 p,Eh,Eb,Sh,Sb,S,I (0.6382458901514363, 16.723508219697123, 12.453922936370738, 0.6544207741283499, 1.0318395099128705, 0.6931471805599455, 0.9931131034812749) Eint -0.17743115606785764 Et 29.000000000000004
full unaveraged 1.0 16.0 p,Eh,Eb,Sh,Sb,S,I (0.8333361238683614, 16.333327752263273, 12.703172716188005, 0.4505567176454003, 1.0113633594295823, 0.6931471805599454, 0.7687728965150371) Eint -0.036500468451278474 Et 29.000000000000004
full unaveraged 1.0 64.0 p,Eh,Eb,Sh,Sb,S,I (0.528016502475709, 16.943966995048577, 12.150709124059704, 0.6915765092294824, 0.8984319720016068, 0.6931471805599454, 0.8968613006711439) Eint -0.0946761191082731 Et 29.000000000000004
full infinite-time population avg 1.0 0.7076392917188419
ALL REACHED ASSERTIONS PASSED; autonomous CONDITIONAL model, not physical gate
```

### twirl

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed
exact full graph E 9 rank 16 projector denom 30
exact full graph E 12 rank 25 projector denom 24
exact full graph E 14 rank 36 projector denom 20
exact full graph E 15 rank 16 projector denom 30
exact translation twirl scaled coefficients [(9, '180'), (12, '288'), (14, '120')] trace 14400; spectral weight per eigenvector native-derived
exact translation twirl scaled coefficients [(12, '96'), (14, '200'), (15, '300')] trace 14400; spectral weight per eigenvector native-derived
exact local 24-cyclic subspace overlap trace histogram [('128/25', 30), ('244/45', 48), ('112/15', 40), ('24', 2)]
orthogonal root partners 0 (zero only if present)
twirled prep P5 0 stationary hidden P5 12/17 per-eigenvector r12,r14 1/50 1/120
twirl a,p,t 0 0.0 3.141592653589793 p(t) 0.11339702656941655 joint forward,reverse (0.11339702656941655, 0.0) energy delta hidden -0.2267940531388331
time-averaged conditional p (not attraction) 0 0.0 0.08
twirl a,p,t 0 0.5 3.141592653589793 p(t) 0.5330741327494133 joint forward,reverse (0.05669851328470828, 0.023624380535295118) energy delta hidden -0.06614826549882658
time-averaged conditional p (not attraction) 0 0.5 0.5233333333333333
twirl a,p,t 0 0.7058823529411765 3.141592653589793 p(t) 0.7058823529411767 joint forward,reverse (0.033352066638063685, 0.0333520666380637) energy delta hidden -4.440892098500626e-16
time-averaged conditional p (not attraction) 0 0.7058823529411765 0.7058823529411765
twirl a,p,t 0 1.0 3.141592653589793 p(t) 0.9527512389294102 joint forward,reverse (0.0, 0.047248761070590235) energy delta hidden 0.09449752214117968
time-averaged conditional p (not attraction) 0 1.0 0.9666666666666667
twirled prep P5 1/2 stationary hidden P5 6/11 per-eigenvector r12,r14 1/75 1/90
twirl a,p,t 1/2 0.0 3.141592653589793 p(t) 0.07559801771294436 joint forward,reverse (0.07559801771294436, 0.0) energy delta hidden -0.15119603542588872
time-averaged conditional p (not attraction) 1/2 0.0 0.05333333333333334
twirl a,p,t 1/2 0.5 3.141592653589793 p(t) 0.5062998348094122 joint forward,reverse (0.03779900885647218, 0.03149917404706015) energy delta hidden -0.012599669618824416
time-averaged conditional p (not attraction) 1/2 0.5 0.5044444444444445
twirl a,p,t 1/2 0.5454545454545454 3.141592653589793 p(t) 0.5454545454545456 joint forward,reverse (0.03436273532406562, 0.03436273532406562) energy delta hidden -4.440892098500626e-16
time-averaged conditional p (not attraction) 1/2 0.5454545454545454 0.5454545454545455
twirl a,p,t 1/2 1.0 3.141592653589793 p(t) 0.9370016519058801 joint forward,reverse (0.0, 0.0629983480941203) energy delta hidden 0.12599669618823972
time-averaged conditional p (not attraction) 1/2 1.0 0.9555555555555556
twirled prep P5 1 stationary hidden P5 12/37 per-eigenvector r12,r14 1/150 1/72
twirl a,p,t 1 0.0 3.141592653589793 p(t) 0.03779900885647218 joint forward,reverse (0.03779900885647218, 0.0) energy delta hidden -0.07559801771294436
time-averaged conditional p (not attraction) 1 0.0 0.02666666666666667
twirl a,p,t 1 0.5 3.141592653589793 p(t) 0.4795255368694111 joint forward,reverse (0.01889950442823609, 0.03937396755882519) energy delta hidden 0.040948926261177854
time-averaged conditional p (not attraction) 1 0.5 0.4855555555555555
twirl a,p,t 1 0.32432432432432434 3.141592653589793 p(t) 0.32432432432432445 joint forward,reverse (0.025539870848967687, 0.025539870848967694) energy delta hidden -2.220446049250313e-16
time-averaged conditional p (not attraction) 1 0.32432432432432434 0.32432432432432434
twirl a,p,t 1 1.0 3.141592653589793 p(t) 0.9212520648823499 joint forward,reverse (0.0, 0.07874793511765038) energy delta hidden 0.1574958702353002
time-averaged conditional p (not attraction) 1 1.0 0.9444444444444444
ALL REACHED ASSERTIONS PASSED; no user target inserted
```

### current

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed
exact full graph E 9 rank 16 projector denom 30
exact full graph E 12 rank 25 projector denom 24
exact full graph E 14 rank 36 projector denom 20
exact full graph E 15 rank 16 projector denom 30
exact translation twirl scaled coefficients [(9, '180'), (12, '288'), (14, '120')] trace 14400; spectral weight per eigenvector native-derived
exact translation twirl scaled coefficients [(12, '96'), (14, '200'), (15, '300')] trace 14400; spectral weight per eigenvector native-derived
exact local 24-cyclic subspace overlap trace histogram [('128/25', 30), ('244/45', 48), ('112/15', 40), ('24', 2)]
orthogonal root partners 0 (zero only if present)
stationary current line coefficients 8/165 8/825 equal-time 16/275 frequency ratio sqrt(5)
stationary current t 0.0 C(t) 0.058181818181818126 energy change mean square 2.09601626926464e-26 mean energy current 0.0
stationary current t 1.0 C(t) 0.03493980241930425 energy change mean square 0.05411317323459995 mean energy current 0.0
stationary current t 3.141592653589793 C(t) -0.04688412765319183 energy change mean square 0.27490188259252474 mean energy current 1.734723475976807e-18
stationary current t 8.0 C(t) -0.01584387205875549 energy change mean square 0.2959417377769467 mean energy current 3.469446951953614e-18
stationary current t 16.0 C(t) -0.040195671374057385 energy change mean square 0.2244403092515006 mean energy current 2.168404344971009e-19
stationary current t 32.0 C(t) 0.0387715913855773 energy change mean square 0.12980102597706666 mean energy current 0.0
stationary current t 64.0 C(t) 0.009881244820560096 energy change mean square 0.24712005329438627 mean energy current -3.469446951953614e-18
Floquet local full swap phase blocks 2.0000000000000213
Floquet prep 0.0 samples [(1, 0.10666666666666655), (2, 1.2685165418080402e-17), (5, 0.10666666666666616), (10, 4.336808689942018e-19), (20, 4.9873299934333204e-18), (50, 2.3852447794681098e-18), (100, 1.8431436932253575e-17), (500, 6.830473686658678e-18)] Cesaro 4096 0.0533333333333333 diagonal ensemble 0.05333333333333332
Floquet prep 0.25 samples [(1, 0.30777777777777754), (2, 0.24999999999999978), (5, 0.30777777777777693), (10, 0.24999999999999897), (20, 0.24999999999999803), (50, 0.2499999999999952), (100, 0.24999999999999045), (500, 0.2499999999999527)] Cesaro 4096 0.2788888888888888 diagonal ensemble 0.2788888888888888
Floquet prep 0.5 samples [(1, 0.5088888888888885), (2, 0.4999999999999995), (5, 0.5088888888888878), (10, 0.499999999999998), (20, 0.4999999999999961), (50, 0.49999999999999045), (100, 0.49999999999998096), (500, 0.4999999999999054)] Cesaro 4096 0.5044444444444444 diagonal ensemble 0.5044444444444444
Floquet prep 0.5454545454545454 samples [(1, 0.5454545454545452), (2, 0.545454545454545), (5, 0.5454545454545443), (10, 0.5454545454545432), (20, 0.5454545454545412), (50, 0.545454545454535), (100, 0.5454545454545247), (500, 0.5454545454544422)] Cesaro 4096 0.5454545454545453 diagonal ensemble 0.5454545454545454
Floquet prep 1.0 samples [(1, 0.9111111111111108), (2, 0.9999999999999991), (5, 0.9111111111111094), (10, 0.999999999999996), (20, 0.9999999999999922), (50, 0.9999999999999809), (100, 0.999999999999962), (500, 0.9999999999998108)] Cesaro 4096 0.9555555555555555 diagonal ensemble 0.9555555555555555
Floquet moving full swap phase blocks 46.0
Floquet prep 0.0 samples [(1, 0.10666666666666694), (2, 0.1659259259259265), (5, 0.15243615170450855), (10, 0.14745238426486748), (20, 0.11355684225303717), (50, 0.1604569254535202), (100, 0.15441379729416957), (500, 0.15820776270154693)] Cesaro 4096 0.14132850514616097 diagonal ensemble 0.14135007596062812
Floquet prep 0.25 samples [(1, 0.3077777777777785), (2, 0.3398765432098777), (5, 0.3325695821732772), (10, 0.3298700414768064), (20, 0.31150995622040123), (50, 0.3369141679540049), (100, 0.3336408068677046), (500, 0.3356958714634837)] Cesaro 4096 0.32655294028750415 diagonal ensemble 0.32656462447867385
Floquet prep 0.5 samples [(1, 0.5088888888888901), (2, 0.5138271604938289), (5, 0.5127030126420459), (10, 0.5122876986887454), (20, 0.5094630701877654), (50, 0.5133714104544896), (100, 0.5128678164412396), (500, 0.5131839802254206)] Cesaro 4096 0.5117773754288473 diagonal ensemble 0.5117791729967196
Floquet prep 0.5454545454545454 samples [(1, 0.5454545454545467), (2, 0.5454545454545473), (5, 0.5454545454545492), (10, 0.5454545454545524), (20, 0.5454545454545587), (50, 0.5454545454545777), (100, 0.5454545454546096), (500, 0.5454545454548636)] Cesaro 4096 0.5454545454545461 diagonal ensemble 0.5454545454545461
Floquet prep 1.0 samples [(1, 0.9111111111111132), (2, 0.8617283950617313), (5, 0.872969873579583), (10, 0.8771230131126232), (20, 0.9053692981224933), (50, 0.866285895455459), (100, 0.8713218355883096), (500, 0.8681601977492941)] Cesaro 4096 0.8822262457115336 diagonal ensemble 0.8822082700328109
Floquet moving actual amplitudes phase blocks 50.0
Floquet prep 0.0 samples [(1, 0.014881122639515037), (2, 0.025920471082688183), (5, 0.059367285650639694), (10, 0.0026321102699270226), (20, 0.009552294161156723), (50, 0.03007470244042488), (100, 0.025863412764766534), (500, 0.03300353269479434)] Cesaro 4096 0.030983412717498965 diagonal ensemble 0.03098736443513564
Floquet prep 0.25 samples [(1, 0.25806060809640485), (2, 0.26404025516979057), (5, 0.28215727972743176), (10, 0.25142572639621374), (20, 0.2551741593372992), (50, 0.26629046382191085), (100, 0.26400934858094277), (500, 0.26787691354314913)] Cesaro 4096 0.26678268188864585 diagonal ensemble 0.26678482240236573
Floquet prep 0.5 samples [(1, 0.5012400935532946), (2, 0.5021600392568929), (5, 0.5049472738042238), (10, 0.5002193425225004), (20, 0.5007960245134416), (50, 0.5025062252033968), (100, 0.502155284397119), (500, 0.502750294391504)] Cesaro 4096 0.5025819510597926 diagonal ensemble 0.5025822803695957
Floquet prep 0.5454545454545454 samples [(1, 0.5454545454545473), (2, 0.5454545454545479), (5, 0.5454545454545496), (10, 0.5454545454545525), (20, 0.5454545454545584), (50, 0.5454545454545761), (100, 0.5454545454546056), (500, 0.5454545454548412)] Cesaro 4096 0.5454545454545467 diagonal ensemble 0.5454545454545467
Floquet prep 1.0 samples [(1, 0.9875990644670741), (2, 0.9783996074310976), (5, 0.950527261957808), (10, 0.9978065747750738), (20, 0.9920397548657265), (50, 0.9749377479663688), (100, 0.9784471560294714), (500, 0.9724970560882136)] Cesaro 4096 0.9741804894020865 diagonal ensemble 0.9741771963040559
ALL REACHED ASSERTIONS PASSED
```

### resonance_bound

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed
exact full graph E 9 rank 16 projector denom 30
exact full graph E 12 rank 25 projector denom 24
exact full graph E 14 rank 36 projector denom 20
exact full graph E 15 rank 16 projector denom 30
exact translation twirl scaled coefficients [(9, '180'), (12, '288'), (14, '120')] trace 14400; spectral weight per eigenvector native-derived
exact translation twirl scaled coefficients [(12, '96'), (14, '200'), (15, '300')] trace 14400; spectral weight per eigenvector native-derived
exact local 24-cyclic subspace overlap trace histogram [('128/25', 30), ('244/45', 48), ('112/15', 40), ('24', 2)]
orthogonal root partners 0 (zero only if present)
all graph energies [15, 14, 12, 9, 0, 2*sqrt(5) + 10, 10 - 2*sqrt(5), 3*sqrt(5) + 9, 9 - 3*sqrt(5)] exact +2 resonance [(12, 14)]
energy 12 local exact active span rank 8
energy 12 C10 exact active span rank 20
energy 12 whole 2I exact active span rank 25
energy 14 local exact active span rank 8
energy 14 C10 exact active span rank 28
energy 14 whole 2I exact active span rank 36
maximal rank swap Theta 25.000000000000007 prep 0.0 p after 0.33333333333333337
maximal rank swap Theta 25.000000000000007 prep 0.5 p after 0.5277777777777779
maximal rank swap Theta 25.000000000000007 prep 0.5454545454545454 p after 0.5454545454545454
maximal rank swap Theta 25.000000000000007 prep 1.0 p after 0.7222222222222223
61D Fourier Theta 14.754098360655743 prep 0.0 p after 0.1967213114754099
61D Fourier Theta 14.754098360655743 prep 0.5 p after 0.5163934426229511
61D Fourier Theta 14.754098360655743 prep 0.5454545454545454 p after 0.5454545454545455
61D Fourier Theta 14.754098360655743 prep 1.0 p after 0.8360655737704921
exact p=0 upper 1/3 p=1 lower 13/18 stationary p 6/11 all H0-preserving unitaries on these carriers
ALL REACHED ASSERTIONS PASSED
```

### wave_dispersion

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
native tangent permutation (0, 2, 1) outer vertices [68, 69, 52, 16, 20, 70, 71, 53, 18, 22, 54, 17, 21, 55, 19, 23, 60, 61, 62, 63] signed W rank 8 exact B D R^T P = J P
exact native H64 normalized isometry and energies 18,16
sector 3 minimal adjacency x*(x - 3)*(x + 2) energies (9, 12, 14) weights (1/5, 1/2, 3/10) all shell compression moments through 7 exact
sector 5 minimal adjacency x*(x + 2)*(x + 3) energies (12, 14, 15) weights (1/6, 1/2, 1/3) all shell compression moments through 7 exact
actual 8-H64 and 24-shell cyclic carriers, exact weights and native W compression replayed
resonant pairs h,b labels (0=P3,1=P5; b 0..5) [(0, 1, 1, 4, np.float64(30.0), np.complex128(-0.5000000000000001+0j)), (0, 3, 1, 2, np.float64(30.0), np.complex128(0.22360679774997896-0j))]
exact squared exchange amplitudes 1/20 and 1/4; only total free energy 30
canonical wave pair 9 12 resonant scale relative reference -9*sqrt(2)/2 - 6 + 4*sqrt(3) + 3*sqrt(6) float 1.9127114279461157
canonical wave pair 9 14 resonant scale relative reference -9*sqrt(2)/2 - 6 + 2*sqrt(14) + 3*sqrt(7) float 3.0566076760627268
canonical wave pair 9 15 resonant scale relative reference (3 - sqrt(15))/(4 - 3*sqrt(2)) float 3.597844024313398
canonical wave pair 12 14 resonant scale relative reference -3*sqrt(6) - 4*sqrt(3) + 2*sqrt(14) + 3*sqrt(7) float 1.143896248116611
canonical wave pair 12 15 resonant scale relative reference -3*sqrt(6) - 4*sqrt(3) + 2*sqrt(15) + 3*sqrt(30)/2 float 1.685132596367282
canonical wave pair 12 14 resonant scale relative reference -3*sqrt(6) - 4*sqrt(3) + 2*sqrt(14) + 3*sqrt(7) float 1.143896248116611
canonical wave pair 14 15 resonant scale relative reference -3*sqrt(7) - 2*sqrt(14) + 2*sqrt(15) + 3*sqrt(30)/2 float 0.5412363482506709
canonical no resonant coupling at unit graph scale; compare FULL nonconserving-free-energy Hamiltonian
canonical full a,p,t 0.0 0.0 3.141592653589793 P5 0.07624885228743968 Etotal 7.6971887107203445
canonical full a,p,t 0.0 0.0 64.0 P5 0.597317023262214 Etotal 7.6971887107203445
canonical full dephased average 0.0 0.0 0.4807959567925511
canonical full a,p,t 0.0 0.5 3.141592653589793 P5 0.491847833259542 Etotal 7.575868367160702
canonical full a,p,t 0.0 0.5 64.0 P5 0.7013207679452101 Etotal 7.575868367160702
canonical full dephased average 0.0 0.5 0.5264657576998608
canonical full a,p,t 0.0 1.0 3.141592653589793 P5 0.9074468142316443 Etotal 7.45454802360106
canonical full a,p,t 0.0 1.0 64.0 P5 0.8053245126282064 Etotal 7.45454802360106
canonical full dephased average 0.0 1.0 0.5721355586071705
canonical full a,p,t 0.5 0.0 3.141592653589793 P5 0.14405309607297725 Etotal 7.8395014045760165
canonical full a,p,t 0.5 0.0 64.0 P5 0.5084253486602835 Etotal 7.8395014045760165
canonical full dephased average 0.5 0.0 0.5009946771840356
canonical full a,p,t 0.5 0.5 3.141592653589793 P5 0.4919356674140696 Etotal 7.718181061016374
canonical full a,p,t 0.5 0.5 64.0 P5 0.5591913794470892 Etotal 7.718181061016374
canonical full dephased average 0.5 0.5 0.5052297187526729
canonical full a,p,t 0.5 1.0 3.141592653589793 P5 0.8398182387551618 Etotal 7.59686071745673
canonical full a,p,t 0.5 1.0 64.0 P5 0.6099574102338949 Etotal 7.59686071745673
canonical full dephased average 0.5 1.0 0.5094647603213102
canonical full a,p,t 1.0 0.0 3.141592653589793 P5 0.21185733985851482 Etotal 7.981814098431688
canonical full a,p,t 1.0 0.0 64.0 P5 0.41953367405835307 Etotal 7.981814098431688
canonical full dephased average 1.0 0.0 0.5211933975755201
canonical full a,p,t 1.0 0.5 3.141592653589793 P5 0.4920235015685971 Etotal 7.860493754872046
canonical full a,p,t 1.0 0.5 64.0 P5 0.4170619909489681 Etotal 7.860493754872046
canonical full dephased average 1.0 0.5 0.48399367980548497
canonical full a,p,t 1.0 1.0 3.141592653589793 P5 0.7721896632786793 Etotal 7.739173411312402
canonical full a,p,t 1.0 1.0 64.0 P5 0.4145903078395833 Etotal 7.739173411312402
canonical full dephased average 1.0 1.0 0.4467939620354499
ALL REACHED ASSERTIONS PASSED
```

### overflow diagnostic

```text
orthogonal root partners 0 (zero only if present)
cyclic common denominator 81000 max entry 32400 product bound 125971200000
local term max [(3240, '1/40500'), (1620, '1/16200'), (1620, '1/27000'), (480, '1/5400'), (180, '1/1800'), (180, '1/2700')]
full spectrum projector max [(9, 4, 30), (12, 5, 24), (14, 6, 20), (15, 4, 30)]
```
