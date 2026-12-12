# Entropy dynamics — 2026-12-12 05:31:41 UTC run (T1 / T2 bridge)

**Manager handoff — candidate mathematics, not physical gate closure.** No measured parameter, frozen Delta, coupling or cosmological number was used. RH archives untouched. This is a continuation of the common Cathedral programme, not a replacement of its 190-dimensional Hodge action. Clock steps are dimensionless updates; no seconds, area in square metres, KMS temperature or horizon coefficient is inferred.

## Provenance and coordination

Repository con123-gif/URT-Enhanced-v2.0, newtons-cathedral. Read and used the current records: claude_team/STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00; docs/RESEARCH_STATE.md blob 3e308e61b16e9b270f3ad036d564d14143ebaafd; claude_team/PROGRAMME.md blob fdc9292ae1d6697ffff10ac0149c028e0335814f; research_archive/cathedral_arf_runner/registry.toml blob f777a4c9a7efccf274a2d9a72175c7632774f8fd. Latest manager run 20261212T051512Z/REPORT.md blob 58a2713fa1c67163b789734ca79227a3cdc16b00 supplies 600-cell character bands and coset 4+4 maps; this run did an independent trace calculation. Same-hour V1 051207Z (blob c3366aa70fc6971cbee5ceafb437193e25ca5328) positive conditional transfer gap, J1 050044Z (blob 8752afa94df1cf65b5c9f0306914f671d67bae73) angular bounds are read as separate observables, not equated to our coin frequencies. Previous lane record 20261212T043827Z (blob 2d02efe4265e0cbc616f4c6770d64283ee1feaa9; commit 0f40c22789ba5551552c63dd5ec91ec38086db42) and unique private prior checkpoint were located. The seven Dec 8 archives were inspected in earlier runs and are preserved; original NOV7 source local copy retained. Dec 9 excitation/clocks report and replay were not found in restored scratch this run; no assertion of re-reading them. Local contact finite-coupling and native polarization self-energy remain separate dependencies; no claimant's kernel is replaced here.

## T1: explicit reversible coherent counter on the 600-cell Hopf candidate

Use the exact prior 600-cell construction (appendix, integer pairs in Q(phi), all 120 vertices norm one). The right order-10 subgroup has 12 fibres, each 10 vertices. Exact neighbour counts: 2 within a fibre, 2 to each of its five icosahedral neighbour fibres. Lumped scalar walk has P=(I+A_ico)/6, constant total crossing probability 5/6 each step; its first crossing time is geometric with mean 6/5. This is a useful classical control. The 600-cell remains a candidate and is not identified with the original five-solid Hodge action.

We now define a different physical-mechanism hypothesis: a coherent wave on directed arcs (dimension 120*12=1440), local permutation-symmetric reflection C=2 Pi-I, Pi projection onto the uniform outgoing arc at each vertex, followed by flip-flop reversal S. There is no angle fit: this is the unique nonidentity involution with +1 on the uniform line and -1 on its orthogonal complement under this sign convention, though the identity and other phase evolutions are possible and no native action has yet selected this one. Count crossing arcs by a reversible controlled translation on a finite cyclic register (M>n for n steps). U=S shift_count C preserves norm, conserves total von Neumann entropy and needs no reset. We test multiple coherent and mixed starts. This is not a collapse-dependent first-arrival construction: count zero is a single branch with no crossings; its norm is the killed-walk survival probability. No temperature is set.

### Exact phase-resolved first crossing

For a uniform outgoing coin wave supported on one fibre with cyclic Fourier character k, theta=2*pi*k/10. Cross projection kills all but the two fibre-arc components. In the remaining two-dimensional space,
```
C2 = J2/6 - I2
Sk = [[0, exp(i theta)], [exp(-i theta), 0]]
Kk = Sk C2
xi = Sk (1,1)^T/sqrt(12)
S_n = || Kk^(n-1) xi ||^2, n>=1; S_0=1.
xi xi^dagger = (3/10)(I-Kk Kk^dagger).
```
C2 eigenvalues -2/3 and -1. For k not 0 or 5, a unit-modulus eigenvector would need to be in the unit singular subspace (antisymmetric line) and Sk would have to preserve it; exp(2i theta)=1 is necessary. Thus all eigenvalues strictly inside the unit circle for those eight characters. Summing trace telescoping gives sum_{j>=0} ||Kk^j xi||²=(3/10)*2=3/5, hence mean first-crossing wait 8/5. For k=0 or 5, xi lies entirely in the bright line with survival ratio 4/9, so mean 1+(1/6)/(1-4/9)=13/10. Localized vertex uniform coin decomposes equally among ten k, mean (2*13/10+8*8/5)/10=77/50. For arbitrary arc initial state and dark antisymmetric fibre state we also test direct forward dynamics (dark state no crossings indefinitely). A coherent clock therefore has measurable phase dependence; it does not inherit scalar strong lumpability.

Second-step survival S_2=(1/6)(1-(5/9)cos²theta). For k=2,8 it is (57+5 sqrt(5))/432 and for k=4,6 (57-5 sqrt(5))/432. The difference is nonzero even though the two mean waits are both 8/5. This is a dimensionless experimental discriminator within the specified unitary, not a physical time unit or a fundamental law. The full 1440-arc counter was simulated through 64 ticks for all shown initial states. Count Shannon entropy and register von Neumann entropy measured separately; total pure evolution has entropy zero.

### Independent exact character calculation and macroscopic noise

Let R be right multiplication by the exact order-10 generator and A be the adjacency matrix. They commute. In each k use the projector (1/10) sum exp(-2pi i*k*j/10) R^j. Compute all 13 power traces from integer Tr(A^p R^j), discrete Fourier in Q[x]/(x^4-x^3+x²-x+1). Newton identities give the characteristic polynomial of the 12-dimensional block, factored exactly over Q(sqrt(5)); see outputs. Independent algorithm (not manager table). In particular the -3 band occurs in k=2,4,6,8 with multiplicity 4 each, consistent with the manager's candidate bands. The corresponding uniform-coin Grover arc spectral phase uses acos(-3/12). Original H64 exchange energies 18/16 use a different operator (for 15-Hbits, eigenvalues -3/-1 and normalized -1/5,-1/15); they are not equal to these quasiphases and do not establish a bath or bias.

Block reduction of the counted walk: for a simultaneous eigenvector of A and Aw=R+R^-1, let lambda_w=cos(theta), lambda_c=(a-2 lambda_w)/10. The normalized lifts into the within and cross outgoing arc subspaces, together with their reversals, span respectively 1 dimension if lambda=+/-1 and 2 otherwise. Orthogonality between distinct common eigenvectors follows from their common adjacency eigenbasis. Reversal in the two-dimensional span is [[lambda,sqrt(1-lambda²)],[sqrt(1-lambda²),-lambda]]; a sign at endpoints. C reflects on sqrt(1/6)*uniform-within + sqrt(5/6)*uniform-cross. Thus U(chi)=S diag(1_within,e^(i chi)_cross) C on blocks of dimension <=4, exact dimension bookkeeping using the exact bands (endpoint classification also checked numerically). The complementary subspaces orthogonal to both outgoing and reversed uniform lifts are invariant under S and C=-I; their types do not mix. Within arcs total 240, cyclic dimension 216, complement 24; cross arcs total1200, cyclic dimension239, complement961. For initial I/1440 and a pure count-zero register:

- A fraction 24/1440=1/60 always has count zero, while 961/1440 always has count n after n steps.
- The mean count is exactly 5n/6 for n without wrap. Proof: in count Fourier space each U(chi) is unitary and diagonal momentum blocks of the full arc density remain I/1440 times the initial momentum probability, hence each count increment has average Tr(C^dagger P_cross C)/1440=5/6. Same mean as scalar control, radically different fluctuations.
- The remaining fraction 455/1440 has average velocity 239/455. Jensen within this block and the two deterministic groups give the exact all-n lower bound Var(N_n) >= (2461/40950)n² (about 0.06009768 n²), whereas the stationary scalar count has binomial variance 5n/36. No independence of quantum increments is assumed.
- Numerical FFT of the block evolution to n=512 agrees with direct propagation through n=64. For n=64 Var=346.331268364 versus classical 8.888888889; n=512 Var/n²=0.08452825282746856.
- The limiting ballistic coefficient exists. Parseval gives E N_n²= integral ||d/dchi U(chi)^n||_HS²/d, where d=1440 and integral normalized by 2pi. Logarithmic derivative divided by n is a Cesaro average of unitary conjugates of O=C^dagger P_cross C, up to a unitary factor. Finite-dimensional mean ergodic projection onto equal-eigenphase blocks gives limit integral d^{-1} sum_lambda ||P_lambda O P_lambda||_HS² - (5/6)^2. Dominated convergence uses ||O||<=1. Floating quadrature at grid128,512,2048 gives 0.08452779658796583 each; no rigorous numerical interval asserted. The exact rational lower bound above does not depend on quadrature. This separates an operational event clock from both reversible entropy balance and the classical scalar mixing time.

### Graph cut area and reversible activity (shared state)

To avoid silently using the total crossing rate as a horizon area, choose a region made of all fibres above an icosahedral ball of radius r=0,1,2 (graph distance; complement r=2 is one fibre). Let b_v be the number of cut arcs leaving vertex v. Fine undirected cut edges =20 times coarse boundary edges, independently verified. For uniform arc state I/1440 the expected count per tick is p=sum b_v/1440=|boundary quotient|/36. Signed cut flux vanishes: equal numbers of arcs cross in both directions; for any trajectory the signed cut count telescopes to the change in binary endpoint region occupancy, hence no unbounded signed growth. Closed unitary total entropy unchanged (this is not a proof of a dissipative quantum entropy production formula); classical reversible stationary balance has EP zero. The two-event probability is exact q=sum_v b_v/1440 * (1-4/12+4 b_v/12²), because a crossing arrives at a cut arc and reflecting the outgoing basis gives return and other cut amplitudes. Classical control q_c=sum b_v²/(1440*12). Thus Var(N_2)=2p+2q-4p²; independently verified by full 1440x1440 wave propagation, see output. Fine edge count 100,200,100 for volume10,60,110, corresponding event probabilities 5/36,5/18,5/36. This is a combinatorial boundary scaling, not a physical horizon area law or Newton's constant. Actual area measure and length unit must come from one common native action, not be chosen to reproduce an entropy coefficient.

## T1/T2 native P/8 delayed second law and reversible energy activity

A second route uses original level-resolved readout, not the 600-cell candidate. Source research_archive/2026-12-02_q168_p8_second_law_beta3/Q168_P8_SECOND_LAW.py, blob a458fdf51976ea9ae655a24d0591b4ec05618a84 (which invokes Q167/Q166/Q165; here independent exact construction using its printed constants, not rerunning entire historical certificate). Q168 proves one-step hidden KL contraction at beta=3 and gives a rigorous counterexample at beta=-227/250. Preserve both statements. The orbit weights w (five invariant orbit classes) obey native column-stochastic T, level g=sqrt(5)-1, equilibrium pi_c ∝ size_c x^level, x=e^(-beta*g), u=x/(1+x). Readout z=Lw, q=Lpi with exact stochastic L (appendix). Native u is a diagnostic parameter, not a derived temperature. We neither pin u from Delta nor interpret odds as dark matter density.

**Constructive result:** batched clock M_m=L T^m L^-1 is eventually a genuine stochastic map on the entire readout simplex, with a uniform exact finite positivity certificate across large u intervals. This is stronger than monotonicity restricted to physical Lw; it restores relative-majorization/data-processing at the selected coarse update spacing. Proof: T primitive for 0<u<1 (connected undirected nonzero cross-level link graph and nonzero diagonals), pi positive, so T^m→pi 1^T. L invertible and column stochastic; 1^T L^-1=1^T; M_m→q1^T. Since q_i>0, all entries positive for sufficiently large m. Explicit elementary bound: a=min(u,1-u)/13, all graph edges and diagonal probabilities ≥a; every ordered pair has path of length <=4 padded by stays. T^4>=a^4 11^T. Decompose T^4 with uniform stationary-*independent* component of mass 5a^4 plus residual stochastic matrix, giving l1 contraction <=1-5a^4 on differences. Then ||T^m-pi1^T||_1<=2(1-5a^4)^floor(m/4), and ||L||_1=1, ||L^-1||_1=5. Whenever 10(1-5a^4)^floor(m/4)<min q_i, M_m is strictly positive. This all-finite-beta bound is deliberately conservative.

Sharper executed exact proof: T(u) affine, choose interval [l,h], t=(u-l)/(h-l); A=Q T(l), B=Q T(h) integer nonnegative Q=13*lcm denominators. Expand ((1-t)A+tB)^m= sum_j t^j(1-t)^(m-j) C_mj, with C_0,0=I and C_m+1,j=A C_mj+B C_m,j-1. All C integer nonnegative. The Bernstein coefficient matrices for M are L C_mj L^-1/(binom(m,j) Q^m). Enclose p=490/739+105 sqrt(5)/1478 rigorously using rational sqrt(5) enclosure whose squared endpoints bracket 5. Entries of L and inverse monotone in p; bound each product using exact Fraction endpoint arithmetic. All lower bounds positive for these m:

| u slab (exact rational) | m | proved elementwise bound epsilon | KL factor <=1-epsilon |
|---|---:|---:|---:|
| [1/2,4/5] | 30 | 50549/100000000 | 99949451/100000000 |
| [1/10,1/2] | 27 | 515637/100000000 | 99484363/100000000 |
| [1/100,1/10] | 53 | 81/2000000 | 1999919/2000000 |

No claim these m are minimal. Because Bernstein basis is nonnegative partition of unity, bounds hold continuum-wide. All maps conserve mass and M q=q. For each row M_ij>=epsilon>=epsilon q_i; decompose M=epsilon q1^T+(1-epsilon)R, R stochastic stationary q. KL joint convexity and DPI imply D(Mz||q)<=(1-epsilon)D(z||q), including starts outside L simplex image. Iterate m-step map for attraction to q. At beta=-227/250, the one-step counterexample has hidden KL drop about -2.08463797e-6 but 30-step drop +0.08629597518 for same w, numerically checked. No log interval needed for the batch theorem; one-step numerical values are reproduction, historical exact failure proof remains separate. At beta4 the slab certificate is not applied; all-finite-beta proof still holds.

**Entropy-energy balance on the very same state:** L is a classical noisy channel. Joint law J(i,c)=L_ic w_c, reference J0=L_ic pi_c. By conditional relative entropy chain rule,
D(w||pi)=D(Lw||Lpi)+I_cond(w), where I_cond=sum_i z_i D(J(c|i)||J0(c|i)).
Consequently true micro-EP per step Σ=D(w||pi)-D(Tw||pi)>=0, and hidden KL drop = Σ - (I_cond(w)-I_cond(Tw)). The one-step readout rise is exactly supplied by conditional-information loss; no entropy violation. At orbit-invariant starts, S=-sum w_c ln(w_c/size_c), ΔE=g sum level_c Δw_c, detailed balance gives Σ=ΔS-beta ΔE. Positivity from stationary stochastic DPI. Define upward/downward flux by sum of w_c T_dc over up/down levels, ΔE=g(F_up-F_down). Test from ground, top, flat and known counterexample starts at multiple beta; equilibrium π has F_up=F_down>0 and EP=0 for every finite beta. At beta=-0.908 and known counterexample: F_up=0.06094065445, F_down=0.07194668891, ΔE=-0.01360420676, ΔS=0.22080965330, Σ=0.20845703356; loss of conditional information 0.20845911820. At stationary same beta, F_up=F_down=0.05929571346. Both readout resolution and true activity computed from identical w,T. At β zero the stationary energy-changing update probability is 2*(0.08316008316)=0.16632016632, no mean entropy production. Counts do not include same-level microstate transitions or proposals rejected by the chosen coarse update; don't identify them with the entire microscopic clock. This connects the native P/8 law to reversible activity and reconciles one-step versus batched readout entropy. No autonomous temperature or bath preparation selected.

## Disposition and next tests (manager / checker Exact Certification)

- T1 candidate clock: Exact Certification can reproduce the integer character traces, dimensions and rational variance/area bounds; exact arithmetic already used wherever indicated. **Next gap** select an actual propagation operator/measurement using the original 190-D oriented Hodge action and local gauge excitation, with an isometric map/intertwiner to the common state space. Needed inputs: native polarization self-energy, virtual recoil and spatial Gauss operator from local contact lane; 600-cell coset maps; original NOV7 chronology. Test [H,S], [H,Pi], projected arc norm and phase-dependent survival under the native one-step unitary; if reflection not selected, evaluate exactly the same counter with native propagator. Closure: independent clock/event distribution, energy flux and calibrated length/time unit from same native state, not Grover analogy.
- T1/T2 P/8: native entropy reconciliation and uniform batched proof to checker; old one-step failure remains. Next run use the exact native hidden exchange with a clock prepared by that same Hamiltonian, calculate transition instrument and reverse conditional amplitudes, compare inferred u and conditional entropy without imposed beta. Need availability of coupling/clock state and absolute units. Measurable closure: independently derived invariant joint state, nonzero autonomous activity and predicted odds, no imposed Gibbs. P/8 stationary weights alone do not select cosmological density or redshift. T2 expansion/background and 9/13 independent observational test remain queued; neither area cut nor batched entropy is a cosmological observable until stress-energy and evolution identification exists.
- Manager note: no physical gate closed here; no notification candidate. No new arbitrary constants or retrofitting. Finite code experiments are simulations, not observations. Older work preserved. All dependencies, proofs and replay below.

## Reproduction

Python 3 with numpy, scipy, sympy. Save each appendix code block with its filename in one directory, then run each listed script with OPENBLAS_NUM_THREADS=1 (first exact geometry script used by the three graph scripts). Fraction and symbolic polynomial portions exact; floating evolution and entropy values diagnostic with asserted tolerances. One initial P/8 execution passed exact certificates but failed a floating matrix inverse exact-equality assertion; fixed by feeding rational midpoint to exact inverse before float conversion, reran all successfully. No source definitions altered. 

Run began 05:31:41 UTC; substantive execution, proofs, source recovery and checkpoint assembly continued until 2026-12-12 05:42:26 UTC. Wall-clock span is elapsed, not CPU time or an independently instrumented activity log. Publication and private checkpoint readback follow.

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

### entropy_600_coherent_event_clock.py

```python
"""Exact graph-derived Grover reflection clock and reversible counter.
Conditional unitary dilation of nearest-neighbor 600-cell graph; no physical
time unit or external reset. Native scalar walk comparison, no fit.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_600_coherent_event_clock.py
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_600_hopf_exact.py").read_text())
from scipy.linalg import solve_discrete_lyapunov
from math import log
N=len(Q);d=12;labels=np.asarray(labels)
ii={q:i for i,q in enumerate(Q)}
# Exact 2I closure, left multiplication transitivity and preservation of
# right-fiber partition. The latter follows from associativity.
assert all(half(qmul(x,y)) in ii for x in Q for y in Q)
right=np.array([ii[half(qmul(q,q0))] for q in Q])
for v in range(N):
    assert labels[v]==labels[right[v]]
v0=int(np.flatnonzero(labels==0)[0]);orb=[v0]
for j in range(9):orb.append(right[orb[-1]])
orb=np.array(orb);assert len(set(orb))==10
nei=np.array([np.flatnonzero(row) for row in A])
look={(v,int(w)):d*v+j for v in range(N) for j,w in enumerate(nei[v])}
perm=np.array([look[int(w),v] for v in range(N) for w in nei[v]])
assert np.array_equal(perm[perm],np.arange(N*d))
cross=(labels[nei]!=labels[:,None]).ravel()
assert np.all(cross.reshape(N,d).sum(1)==10)
assert np.array_equal(cross[perm],cross)
def e(p):
    z=np.asarray(p);z=z[z>1e-16];return -float(z@np.log(z))
def step(psi):
    # coin, controlled reversible counter increment, shift. Count is
    # modulo M; no wrap for n<M and initial count0.
    M=psi.shape[1];z=psi.reshape(N,d,M)
    y=(2*z.mean(1,keepdims=True)-z).reshape(N*d,M)
    y[cross]=np.roll(y[cross],1,axis=1)
    return y[perm]
def plain(psi):
    z=psi.reshape(N,d,-1)
    return (2*z.mean(1,keepdims=True)-z).reshape(N*d,-1)[perm]
def init(k=None,kind="coin"):
    z=np.zeros((N,d),complex)
    if kind=="coin":
        if k is None:z[v0]=1/np.sqrt(d)
        else:z[orb]=np.exp(2j*np.pi*k*np.arange(10)/10)[:,None]/np.sqrt(10*d)
    elif kind=="arc":
        z[v0,0]=1
    elif kind=="dark":
        for j,v in enumerate(orb):
            z[v,np.flatnonzero(nei[v]==right[v])[0]]=1/np.sqrt(20)
            z[v,np.flatnonzero(nei[v]==orb[(j-1)%10])[0]]=-1/np.sqrt(20)
    else:raise ValueError(kind)
    return z.ravel()
def ideal_survive(k,n):
    t=2*np.pi*k/10
    S=np.array([[0,np.exp(1j*t)],[np.exp(-1j*t),0]])
    C=np.ones((2,2))/6-np.eye(2);K=S@C
    xi=S@np.ones(2)/np.sqrt(12)
    assert np.linalg.norm(np.outer(xi,xi.conj())-.3*(np.eye(2)-K@K.conj().T))<1e-12
    if n==0:return 1.
    return float(np.linalg.norm(np.linalg.matrix_power(K,n-1)@xi)**2)
def first_exact():
    for k in range(10):
        t=2*np.pi*k/10
        S=np.array([[0,np.exp(1j*t)],[np.exp(-1j*t),0]])
        K=S@(np.ones((2,2))/6-np.eye(2))
        d0=np.linalg.eigvals(K)
        assert np.max(abs(d0))<=1+1e-10
        if k%5:
            X=solve_discrete_lyapunov(K.conj().T,np.eye(2))
            x=S@np.ones(2)/np.sqrt(12)
            avg=1+np.vdot(x,X@x).real;assert abs(avg-1.6)<1e-10
        else:
            avg=1.3
        surv=[ideal_survive(k,n) for n in (1,2,4,8,16,32,64)]
        print("character",k,"killed spectral radius",max(abs(d0)),"mean",avg,"surv",surv,flush=True)
first_exact()
M=65;steps=64
times=(0,1,2,4,8,16,32,64)
def evolve(z,k=None,kind="coin",ret=False):
    psi=np.zeros((N*d,M),complex);psi[:,0]=z;seq=[];mean=[]
    for n in range(steps+1):
        p=np.sum(abs(psi)**2,axis=0)
        assert abs(p.sum()-1)<1e-11
        assert np.sum(p[n+1:])<1e-20
        seq.append(p[0]);mean.append(p@np.arange(M))
        if kind=="coin":
            ref=ideal_survive(k,n) if k is not None else np.mean([ideal_survive(j,n) for j in range(10)])
            assert abs(p[0]-ref)<1e-11
        if kind=="dark":assert abs(p[0]-1)<1e-11
        if n in times:
            # Count marginal diagonal probabilities; von Neumann entropy
            # of entangled register can differ due offdiagonal coherence.
            rho=psi.conj().T@psi;ev=np.linalg.eigvalsh(rho)
            assert ev.min()>-1e-11
            print("counter",kind,k,n,"no-event",p[0],"E count",mean[-1],
                  "H count",e(p),"S register",e(ev),
                  "S total",0.,flush=True)
        if n<steps:psi=step(psi)
    return np.array(seq),np.array(mean)
for k in (0,1,2,4,5,None):
    evolve(init(k),k)
evolve(init(kind="arc"),kind="arc")
evolve(init(kind="dark"),kind="dark")
# Uniform stationary arc density: by exact left translations it suffices
# to average the 12 outgoing basis states at one vertex. Count memory
# remains coherent, no reset; uniform initial arc density is a mixture,
# global entropy log(1440) unchanged. Mean increment must equal 5/6.
psi=np.zeros((d,N*d,M),complex)
for j in range(d):psi[j,v0*d+j,0]=1
for n in range(steps+1):
    p=np.mean(np.sum(abs(psi)**2,axis=1),axis=0)
    assert abs(p.sum()-1)<1e-11 and abs(p@np.arange(M)-5*n/6)<1e-10
    if n in times:
        var=p@(np.arange(M)-5*n/6)**2
        print("stationary counter",n,"mean",p@np.arange(M),"variance",var,
              "classical binomial variance",5*n/36,"H count",e(p),"no-event",p[0],flush=True)
    if n<steps:psi=np.array([step(x) for x in psi])
print("ALL REACHED ASSERTIONS PASSED; reversible conditional discrete clock not native physical selection.",flush=True)
```

### entropy_600_character_counts.py

```python
"""Exact character spectrum by integer traces; coherent counter block reduction.
Uses independently constructed 600-cell exact quotient; no target inputs.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_600_character_counts.py
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_600_hopf_exact.py").read_text())
import sympy as sy
from fractions import Fraction
from math import pi,sqrt
from scipy.linalg import eig
ii={q:i for i,q in enumerate(Q)}
R=np.array([ii[half(qmul(q,q0))] for q in Q]);rp=[np.arange(120)]
for j in range(9):rp.append(R[rp[-1]])
assert np.array_equal(R[rp[-1]],rp[0])
assert np.array_equal(A[np.ix_(R,R)],A)
tr=np.zeros((13,10),dtype=np.int64);Ap=np.eye(120,dtype=np.int64)
for p in range(13):
    for n in range(10):tr[p,n]=Ap[np.arange(120),rp[n]].sum()
    if p<12:Ap=Ap@A
# Exact cyclotomic field Q[x]/Phi_10, use Fraction arrays with degree<4.
def addp(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,s):return tuple(s*x for x in a)
def mulp(a,b):
    c=[Fraction(0) for _ in range(7)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    # x^4=x^3-x^2+x-1.
    for j in range(6,3,-1):
        for k,sgn in enumerate((-1,1,-1,1)):c[j-4+k]+=sgn*c[j]
    return tuple(c[:4])
one=(Fraction(1),Fraction(0),Fraction(0),Fraction(0));xp=(0,1,0,0)
z=[one]
for j in range(10):z.append(mulp(z[-1],xp))
assert z[10]==one
phf=addp(z[1],z[9]);assert phf==(1,0,1,-1)
def power(a,p):
    b=one
    for j in range(p):b=mulp(a,b)
    return b
def exactmom(k,p):
    out=(0,0,0,0)
    for n in range(10):out=addp(out,scale(z[(-k*n)%10],Fraction(int(tr[p,n]),10)))
    return out
# Independently compute charpoly via Faddeev/Newton traces and exact factor.
x=sy.Symbol('x');phi=(1+sy.sqrt(5))/2
bands=[]
for k in range(10):
    m=[exactmom(k,p) for p in range(13)]
    assert m[0]==scale(one,12)
    c=[one]
    for j in range(1,13):
        v=(0,0,0,0)
        for l in range(1,j+1):v=addp(v,mulp(c[j-l],m[l]))
        c.append(scale(v,Fraction(-1,j)))
    cs=[]
    for a in c:
        assert a[1]==0 and a[2]==-a[3]
        cs.append(sy.Rational(a[0]-a[2])+sy.Rational(a[2])*phi)
    pol=sy.Poly(sum(v*x**(12-i) for i,v in enumerate(cs)),x,extension=sy.sqrt(5))
    factors=sy.factor_list(pol,extension=sy.sqrt(5))[1]
    vals=[]
    for fac,deg in factors:
        assert fac.degree()==1
        e0=sy.simplify(-fac.all_coeffs()[1]/fac.all_coeffs()[0]);vals.append((e0,deg))
    assert sum(n for _,n in vals)==12
    bands.append(vals)
    print("exact independent character",k,"spectrum",vals,flush=True)
print("all exact trace moments and characteristic polynomials passed",flush=True)

# Decompose uniform-coin cyclic space by common eigenvector x of A and
# within-fibre A_w (R+R^-1). In each channel construct orthonormal outgoing
# and reversed coin spans by type. D_w=cos theta_k, D_c=(a-2D_w)/10.
def part(lam):
    if abs(abs(lam)-1)<1e-12:return np.array([[1. if lam>0 else -1.]])
    v=sqrt(max(0.,1-lam*lam));return np.array([[lam,v],[v,-lam]])
blocks=[];dw=dc=0
for k,vals in enumerate(bands):
    l=np.cos(2*pi*k/10)
    for a,m in vals:
        Aw=part(l);Ac=part((float(a)-2*l)/10)
        dw+=m*len(Aw);dc+=m*len(Ac)
        n=len(Aw)+len(Ac);S=np.zeros((n,n));S[:len(Aw),:len(Aw)]=Aw;S[len(Aw):,len(Aw):]=Ac
        u=np.zeros(n);u[0]=sqrt(1/6);u[len(Aw)]=sqrt(5/6)
        C=2*np.outer(u,u)-np.eye(n);P=np.diag([0.]*len(Aw)+[1.]*len(Ac))
        assert np.linalg.norm(S@S-np.eye(n))<1e-10
        assert np.linalg.norm(C@C-np.eye(n))<1e-10
        blocks.append((k,a,m,S,C,P))
birth0=240-dw;birth1=1200-dc
assert birth0==24 and birth1==961
assert birth0+birth1+sum(m*len(S) for _,_,m,S,C,P in blocks)==1440
print("exact geometric count birth blocks",birth0,birth1,"cyclic dimensions",dw,dc,flush=True)

# Full stationary density I/1440, count distribution from Fourier
# polynomial U(t)^n (matrix dimension <=4 per block). Inverse FFT to
# recover coefficients, Frobenius sum for initial uniform arc basis.
def count(n):
    M=1<<(n+1).bit_length();t=2*pi*np.arange(M)/M
    p=np.zeros(M);p[0]=birth0/1440;p[n]=birth1/1440
    for k,a,m,S,C,P in blocks:
        D=np.exp(1j*t[:,None]*np.diag(P))
        E=S[None,:,:]@ (D[:,:,None]*C[None,:,:])
        q=np.linalg.matrix_power(E,n)
        coeff=np.fft.fft(q,axis=0)/M
        p+=m*np.sum(abs(coeff)**2,axis=(1,2))/1440
    assert abs(p.sum()-1)<1e-10 and p[n+1:].sum()<1e-16
    mean=p@np.arange(M);var=p@(np.arange(M)-mean)**2
    assert abs(mean-5*n/6)<1e-9
    z=p[p>1e-15];H=-z@np.log(z)
    print("block count n",n,"no-event",p[0],"mean",mean,"variance",var,"variance/n²",var/n**2,
          "count entropy",H,flush=True)
    return var/n**2
for n in (1,2,4,8,16,32,64,128,256,512):count(n)

# Long n stationary ballistic coefficient by mean-ergodic projection
# of one-step count observable C†P C onto U(t) spectral subspaces.
# Integrate t periodic. Use orthonormal Schur vectors for unitary matrix.
from scipy.linalg import schur
def ballistic(Ngrid):
    val=birth1/1440
    for k,a,m,S,C,P in blocks:
        obs=C@P@C;v=0.
        for t in 2*pi*(np.arange(Ngrid)+.5)/Ngrid:
            U=S@(np.exp(1j*t*np.diag(P))[:,None]*C)
            T,Q0=schur(U,output='complex');lam=np.diag(T);O=Q0.conj().T@obs@Q0
            same=abs(lam[:,None]-lam[None,:])<1e-9
            v+=np.sum(abs(O[same])**2)
        val+=m*v/Ngrid/1440
    var=val-(5/6)**2
    print("ballistic integral grid",Ngrid,"coefficient",var,"velocity second moment",val,flush=True)
    return var
for n in (128,512,2048):ballistic(n)
print("ALL REACHED ASSERTIONS PASSED; count statistics conditional unitary, not physical time.",flush=True)
```

### entropy_600_boundary_clock.py

```python
"""Exact graph-cut event rate plus two-tick coherence test."""
from pathlib import Path
exec(Path(__file__).with_name("entropy_600_hopf_exact.py").read_text())
from fractions import Fraction as F
d=12;D=120*d
near=np.array([np.flatnonzero(row) for row in A])
lk={(v,int(w)):d*v+j for v in range(120) for j,w in enumerate(near[v])}
perm=np.array([lk[int(w),v] for v in range(120) for w in near[v]])
dist=np.full(12,-1);dist[0]=0
for r in range(3):
    for v in np.flatnonzero(dist==r):
        dist[(AI[v]==1)&(dist==-1)]=r+1
assert set(dist)=={0,1,2,3}
for radius in range(3):
    cap=dist<=radius; fine=cap[np.asarray(labels)]
    boundary=int(AI[cap][:,~cap].sum())
    mask=(fine[:,None]!=fine[near]);b=mask.sum(1)
    edges=int(b.sum())//2
    assert edges==20*boundary
    p=F(int(b.sum()),D)
    assert p==F(boundary,36)
    # Two consecutive cross-cut events, no measurement/reset:
    q=sum(F(int(y),D)*(1-F(4,d)+F(4*int(y),d*d)) for y in b)
    qc=sum(F(int(y)**2,D*d) for y in b)
    # Both-count amplitude uniquely consists of P_c S C P_c S C.
    psi=np.eye(D)
    def crossed(z):
        z=z.reshape(120,d,D); z=(2*z.mean(1,keepdims=True)-z).reshape(D,D)
        z[~mask.ravel()]=0
        return z[perm]
    one=crossed(psi);two=crossed(one)
    assert abs(np.sum(one**2)/D-float(p))<1e-12
    assert abs(np.sum(two**2)/D-float(q))<1e-12
    var=2*p+2*q-4*p*p
    varc=2*p+2*qc-4*p*p
    print("radius",radius,"fine volume",int(fine.sum()),"quotient boundary",boundary,
          "fine undirected cut edges",edges,"event p",p,"both quantum",q,
          "both classical",qc,"variance quantum",var,"variance classical",varc,
          "net stationary flux",0,"EP",0)
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_p8_batched_clock.py

```python
#!/usr/bin/env python3
"""Exact positivity of delayed native Q168 readout; no temperature selected."""
import math
from fractions import Fraction as F
import numpy as np

N=np.array([[0,4,2,0,0],[2,0,0,1,2],[1,0,0,0,2],[0,5,0,1,0],[0,2,2,0,1]])
lev=np.array([0,1,1,2,2])
size=np.array([60,120,120,24,120])
def T(u):
    a=np.zeros((5,5),dtype=object)
    for c in range(5):
        for d in range(5):
            if lev[d]!=lev[c]:
                a[d,c]=F(int(N[c,d]),13)*(u if lev[d]>lev[c] else 1-u)
        a[c,c]=1-sum(a[:,c])
    return a

slo,shi=F(2236067977499789,10**15),F(2236067977499790,10**15)
assert slo*slo<5<shi*shi
p0,p1=[F(490,739)+F(105,1478)*s for s in (slo,shi)]
def readout(p):
    L=np.eye(5,dtype=object)
    L[1,2]=1-p; L[2,2]=p
    L[3:5,3:5]=[[F(1,2),F(3,4)],[F(1,2),F(1,4)]]
    R=np.eye(5,dtype=object)
    R[1,2]=1-1/p; R[2,2]=1/p
    R[3:5,3:5]=[[-1,3],[2,-2]]
    assert np.array_equal(L@R,np.eye(5,dtype=object))
    return L,R
L0,R0=readout(p0); L1,R1=readout(p1)
# Each entry of L, R monotone in p. Interval products are outward exact.
def bounds(A,B):
    return np.minimum(A,B),np.maximum(A,B)
LL,LH=bounds(L0,L1); RL,RH=bounds(R0,R1)
def lower(B):
    # B is entrywise nonnegative (integer path counts).
    assert np.min(B)>=0
    X=LL@B; Y=LH@B
    r=np.zeros((5,5),dtype=object)
    for i in range(5):
        for j in range(5):
            r[i,j]=sum(min(X[i,k]*RL[k,j],X[i,k]*RH[k,j],
                           Y[i,k]*RL[k,j],Y[i,k]*RH[k,j]) for k in range(5))
    return r
def certificate(lo,hi,maxm=60):
    Q=13*math.lcm(lo.denominator,hi.denominator)
    A=np.vectorize(int,otypes=[object])(T(lo)*Q)
    B=np.vectorize(int,otypes=[object])(T(hi)*Q)
    Z=np.zeros((5,5),dtype=object)
    C=[np.eye(5,dtype=object)]
    for m in range(1,maxm+1):
        C=[A@(C[j] if j<m else Z)+B@(C[j-1] if j>0 else Z) for j in range(m+1)]
        mins=[min(lower(P).flat)/F(math.comb(m,j)*Q**m) for j,P in enumerate(C)]
        mn=min(mins)
        if m in [1,2,4,8,16,32] or mn>0:
            print("slab",lo,hi,"m",m,"lower",float(mn),"endpoint_lowers",float(mins[0]),float(mins[-1]))
        if mn>0:
            e=F(math.floor(mn*10**8),10**8)
            assert 0<e<=mn
            print("CERTIFICATE",lo,hi,"batch",m,"strict rational lower",e,
                  "argmin control index",mins.index(mn),"KL factor <=",1-e)
            return m,e
    raise RuntimeError("not certified")

slabs=[(F(1,2),F(4,5)),(F(1,10),F(1,2)),(F(1,100),F(1,10))]
certs=[certificate(*s) for s in slabs]
p=(p0+p1)/2; L,R=map(lambda A:np.array(A,dtype=float),readout(p))
def KL(a,b):
    mask=a>0
    return float(np.sum(a[mask]*np.log(a[mask]/b[mask])))
def hidden_info(w,pi):
    z=L@w; q=L@pi
    joint=L*w[None,:]; jref=L*pi[None,:]
    # weighted conditional KL using joint KL minus readout KL
    D=KL(joint.ravel(),jref.ravel())
    assert abs(D-KL(w,pi))<1e-12
    return D-KL(z,q)

def physical_balance(P,w,beta):
    wp=P@w
    event=P*w[None,:]
    de=lev[:,None]-lev[None,:]
    up=float(event[de>0].sum()); down=float(event[de<0].sum())
    energy=(math.sqrt(5)-1)*(up-down)
    # Microstate entropy for uniform conditional weights within each orbit.
    entropy=lambda a: -sum(a[i]*math.log(a[i]/size[i]) for i in range(5) if a[i]>0)
    ds=entropy(wp)-entropy(w)
    return up,down,energy,ds,ds-beta*energy

for beta in [-1,-.908,0,1,3,4]:
    x=math.exp(-beta*(math.sqrt(5)-1)); u=x/(1+x)
    P=np.array(T(u),dtype=float); pi=size*x**lev; pi=pi/pi.sum(); q=L@pi
    assert np.max(abs(P@pi-pi))<1e-14
    assert np.max(abs(P*pi[None,:]-P.T*pi[:,None]))<1e-14
    m=next((m for (lo,hi),(m,e) in zip(slabs,certs) if float(lo)<=u<=float(hi)),None)
    print("beta",beta,"u",u,"q",q.tolist(),"m",m)
    print("stationary up,down,deltaE,deltaS,EP",physical_balance(P,pi,beta))
    for name,w in [("known",np.array([2856,23631,8491,65022,0])/1e5),
                   ("ground",np.eye(5)[0]),("top",np.eye(5)[3]),("flat",np.ones(5)/5)]:
        w1=P@w; dm=KL(w,pi)-KL(w1,pi); dh=KL(L@w,q)-KL(L@w1,q)
        di=hidden_info(w,pi)-hidden_info(w1,pi)
        assert abs(dm-dh-di)<1e-12 and dm>=-1e-14
        bal=physical_balance(P,w,beta)
        assert abs(bal[-1]-dm)<1e-12
        if m is not None:
            wb=np.linalg.matrix_power(P,m)@w
            db=KL(L@w,q)-KL(L@wb,q)
            assert db>=-1e-14
        else: db=float('nan')
        print(name,"microscopic EP",dm,"hidden KL drop",dh,"conditional-info drop",di,
              "batch hidden drop",db,"up,down,deltaE,deltaS,EP",bal)
print("ALL REACHED ASSERTIONS PASSED")
```

## Exact captured outputs

### entropy_600_coherent_event_clock.py

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
character 0 killed spectral radius 0.9999999999999994 mean 1.3 surv [0.1666666666666667, 0.07407407407407414, 0.01463191586648378, 0.0005709145651302897, 8.691825084744149e-07, 2.014608621460298e-12, 1.0823139216246154e-23]
character 1 killed spectral radius 0.9623912746223408 mean 1.6000000000000008 surv [0.16666666666666677, 0.10606402803819692, 0.039473701713875334, 0.014874089998887579, 0.007143295546644303, 0.0020847465024683032, 0.00017928766901224575]
character 2 killed spectral radius 0.8696221442394327 mean 1.6 surv [0.1666666666666667, 0.15782486085069206, 0.06998703216815484, 0.016037449956193058, 0.0012781074707703174, 1.3278995978424731e-05, 1.721131069599146e-09]
character 3 killed spectral radius 0.8696221442394327 mean 1.6000000000000005 surv [0.1666666666666667, 0.15782486085069208, 0.06998703216815487, 0.016037449956193092, 0.0012781074707703228, 1.3278995978424833e-05, 1.7211310695991731e-09]
character 4 killed spectral radius 0.9623912746223406 mean 1.6 surv [0.16666666666666677, 0.10606402803819696, 0.039473701713875334, 0.014874089998887572, 0.007143295546644293, 0.0020847465024682976, 0.00017928766901224478]
character 5 killed spectral radius 0.9999999999999999 mean 1.3 surv [0.1666666666666667, 0.07407407407407414, 0.01463191586648378, 0.0005709145651302897, 8.691825084744149e-07, 2.014608621460298e-12, 1.0823139217146009e-23]
character 6 killed spectral radius 0.9623912746223402 mean 1.600000000000001 surv [0.16666666666666677, 0.10606402803819696, 0.03947370171387535, 0.014874089998887582, 0.00714329554664431, 0.002084746502468307, 0.00017928766901224665]
character 7 killed spectral radius 0.8696221442394327 mean 1.6000000000000003 surv [0.16666666666666677, 0.15782486085069206, 0.06998703216815484, 0.01603744995619307, 0.0012781074707703208, 1.3278995978424804e-05, 1.7211310695991663e-09]
character 8 killed spectral radius 0.8696221442394328 mean 1.6 surv [0.16666666666666666, 0.15782486085069206, 0.06998703216815484, 0.016037449956193064, 0.001278107470770319, 1.3278995978424746e-05, 1.7211310695991516e-09]
character 9 killed spectral radius 0.9623912746223411 mean 1.600000000000001 surv [0.16666666666666677, 0.10606402803819696, 0.03947370171387536, 0.014874089998887586, 0.007143295546644303, 0.002084746502468302, 0.0001792876690122455]
counter coin 0 0 no-event 0.9999999999999973 E count 0.0 H count 2.664535259100372e-15 S register 2.2204460492503126e-16 S total 0.0
counter coin 0 1 no-event 0.16666666666666663 E count 0.8333333333333313 H count 0.45056120886630635 S register 0.45056120886630474 S total 0.0
counter coin 0 2 no-event 0.07407407407407407 E count 1.6666666666666583 H count 0.7273876291758049 S register 0.7273876291758025 S total 0.0
counter coin 0 4 no-event 0.014631915866483776 E count 3.0772748056698562 H count 1.0241658086106515 S register 0.9332179034196272 S total 0.0
counter coin 0 8 no-event 0.0005709145651302922 E count 6.318431083287387 H count 1.3293540458434125 S register 1.2103160843321583 S total 0.0
counter coin 0 16 no-event 8.691825084744286e-07 E count 12.71592291451311 H count 1.7550749316151812 S register 1.4459376531099497 S total 0.0
counter coin 0 32 no-event 2.0146086214343996e-12 E count 25.38594456753957 H count 2.354450920533779 S register 1.7942883147352942 S total 0.0
counter coin 0 64 no-event 1.0823061060154166e-23 E count 50.762132166474274 H count 2.961604673054281 S register 1.9565310840966317 S total 0.0
counter coin 1 0 no-event 0.9999999999999973 E count 0.0 H count 2.664535259100372e-15 S register 2.2204460492503126e-16 S total 0.0
counter coin 1 1 no-event 0.1666666666666666 E count 0.8333333333333316 H count 0.4505612088663061 S register 0.4505612088663049 S total 0.0
counter coin 1 2 no-event 0.10606402803819678 E count 1.643518518518503 H count 0.7334306692965392 S register 0.733430669296534 S total 0.0
counter coin 1 4 no-event 0.0394737017138753 E count 2.9441950222330666 H count 1.264522540963604 S register 1.142540051376605 S total 0.0
counter coin 1 8 no-event 0.014874089998887565 E count 5.732996066784471 H count 1.6821344310775717 S register 1.4873316117009365 S total 0.0
counter coin 1 16 no-event 0.0071432955466442915 E count 11.653875818088295 H count 2.066882468979812 S register 1.6568491877286078 S total 0.0
counter coin 1 32 no-event 0.0020847465024682993 E count 23.171301166998138 H count 2.5446214575053046 S register 1.797558401355937 S total 0.0
counter coin 1 64 no-event 0.00017928766901224543 E count 46.382746355043665 H count 3.1465778120511985 S register 1.994383906531584 S total 0.0
counter coin 2 0 no-event 0.999999999999998 E count 0.0 H count 1.9984014443252798e-15 S register 2.2204460492503126e-16 S total 0.0
counter coin 2 1 no-event 0.1666666666666666 E count 0.8333333333333316 H count 0.4505612088663061 S register 0.450561208866305 S total 0.0
counter coin 2 2 no-event 0.15782486085069197 E count 1.614905833854179 H count 0.6758404268833987 S register 0.6758404268834021 S total 0.0
counter coin 2 4 no-event 0.06998703216815481 E count 2.664734215384729 H count 1.2753723306627593 S register 1.0442215233516503 S total 0.0
counter coin 2 8 no-event 0.016037449956193068 E count 5.615006449893216 H count 1.4218572507346268 S register 1.1727629979453678 S total 0.0
counter coin 2 16 no-event 0.0012781074707703204 E count 11.061583974433635 H count 2.149767928898217 S register 1.700494394940367 S total 0.0
counter coin 2 32 no-event 1.3278995978424799e-05 E count 22.15172800079681 H count 2.421147326336499 S register 1.8029389865376952 S total 0.0
counter coin 2 64 no-event 1.7211310695991647e-09 E count 44.39356997398991 H count 3.0619664537638935 S register 2.031114907884274 S total 0.0
counter coin 4 0 no-event 0.9999999999999973 E count 0.0 H count 2.664535259100372e-15 S register 1.1102230246251564e-16 S total 0.0
counter coin 4 1 no-event 0.1666666666666666 E count 0.8333333333333313 H count 0.45056120886630635 S register 0.4505612088663049 S total 0.0
counter coin 4 2 no-event 0.10606402803819687 E count 1.7184274994791553 H count 0.5823186597765365 S register 0.5823186597765342 S total 0.0
counter coin 4 4 no-event 0.03947370171387531 E count 2.96148034794401 H count 1.2558893967648619 S register 1.0450980099279712 S total 0.0
counter coin 4 8 no-event 0.014874089998887566 E count 5.792898165174357 H count 1.652287856044783 S register 1.1467893538889382 S total 0.0
counter coin 4 16 no-event 0.007143295546644295 E count 11.676489631882756 H count 2.032856596433999 S register 1.2540763824932595 S total 0.0
counter coin 4 32 no-event 0.0020847465024682998 E count 23.249807746487853 H count 2.4113377306798136 S register 1.4923215324886625 S total 0.0
counter coin 4 64 no-event 0.0001792876690122454 E count 46.54799263734763 H count 3.0754104962133555 S register 1.8648170984133556 S total 0.0
counter coin 5 0 no-event 0.9999999999999973 E count 0.0 H count 2.664535259100372e-15 S register 2.2204460492503126e-16 S total 0.0
counter coin 5 1 no-event 0.16666666666666663 E count 0.8333333333333313 H count 0.45056120886630635 S register 0.45056120886630474 S total 0.0
counter coin 5 2 no-event 0.07407407407407407 E count 1.7592592592592553 H count 0.5650548049658604 S register 0.5650548049658587 S total 0.0
counter coin 5 4 no-event 0.014631915866483776 E count 3.197302240512118 H count 1.0684918726378607 S register 0.8727662477587402 S total 0.0
counter coin 5 8 no-event 0.0005709145651302922 E count 6.38375365454664 H count 1.2882125999077316 S register 0.8372424128470972 S total 0.0
counter coin 5 16 no-event 8.691825084744286e-07 E count 12.88565446605281 H count 1.5776976084698409 S register 0.7585469147873413 S total 0.0
counter coin 5 32 no-event 2.0146086214343996e-12 E count 25.724817126958897 H count 2.2037215634973415 S register 0.9210506445158367 S total 0.0
counter coin 5 64 no-event 1.082306106017845e-23 E count 51.463720578397684 H count 2.8565978831514043 S register 0.9765130713721736 S total 0.0
counter coin None 0 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register -2.220446049250313e-16 S total 0.0
counter coin None 1 no-event 0.16666666666666685 E count 0.8333333333333344 H count 0.45056120886630396 S register 0.4505612088663041 S total 0.0
counter coin None 2 no-event 0.12037037037037049 E count 1.666666666666661 H count 0.6636539180629504 S register 0.6636539180629475 S total 0.0
counter coin None 4 no-event 0.04671067672610889 E count 2.8684413580246897 H count 1.2866116115431383 S register 1.1016570581431282 S total 0.0
counter coin None 8 no-event 0.01247879889505833 E count 5.81935463215059 H count 1.6850045471309478 S register 1.44184380787817 S total 0.0
counter coin None 16 no-event 0.003368735043467546 E count 11.647615486218132 H count 2.18293220826836 S register 1.8621390762514434 S total 0.0
counter coin None 32 no-event 0.0008392101997816132 E count 23.259444434456086 H count 2.683718482218852 S register 2.3082678881802154 S total 0.0
counter coin None 64 no-event 7.171575605732612e-05 E count 46.575104527242985 H count 3.3247225162617835 S register 2.7971994507224562 S total 0.0
counter arc None 0 no-event 1.0 E count 0.0 H count -0.0 S register -0.0 S total 0.0
counter arc None 1 no-event 0.05555555555555555 E count 0.9444444444444446 H count 0.21455915517640486 S register 0.21455915517640486 S total 0.0
counter arc None 2 no-event 0.04012345679012347 E count 1.8518518518518452 H count 0.41363058836833294 S register 0.41363058836832967 S total 0.0
counter arc None 4 no-event 0.015570225575369611 E count 3.697545153177868 H count 0.6299187462917635 S register 0.6144034147193494 S total 0.0
counter arc None 8 no-event 0.004159599631686106 E count 7.441608319033352 H count 0.8315034319511362 S register 0.7944682229075042 S total 0.0
counter arc None 16 no-event 0.001122911681155847 E count 14.924109002342666 H count 0.977364124011116 S register 0.9194973495244743 S total 0.0
counter arc None 32 no-event 0.0002797367332605373 E count 29.877986488300657 H count 1.0817582951740596 S register 1.0157157230361076 S total 0.0
counter arc None 64 no-event 2.3905252019108682e-05 E count 59.79222089449322 H count 1.2130886390444042 S register 1.1155719890598206 S total 0.0
counter dark None 0 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 1 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 2 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 4 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 8 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 16 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 32 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
counter dark None 64 no-event 1.0000000000000002 E count 0.0 H count -2.220446049250313e-16 S register 1.1102230246251564e-16 S total 0.0
stationary counter 0 mean 0.0 variance 0.0 classical binomial variance 0.0 H count -0.0 no-event 1.0
stationary counter 1 mean 0.8333333333333335 variance 0.1388888888888889 classical binomial variance 0.1388888888888889 H count 0.4505612088663045 no-event 0.16666666666666666
stationary counter 2 mean 1.6666666666666612 variance 0.46296296296296263 classical binomial variance 0.2777777777777778 H count 0.6636539180629503 no-event 0.12037037037037035
stationary counter 4 mean 3.3333333333333295 variance 1.4949131229995423 classical binomial variance 0.5555555555555556 H count 0.9665209331304311 no-event 0.07171639231824421
stationary counter 8 mean 6.666666666666663 variance 5.557551129788619 classical binomial variance 1.1111111111111112 H count 1.2708410444699931 no-event 0.04261537699692584
stationary counter 16 mean 13.3333333333333 variance 21.722304558195894 classical binomial variance 2.2222222222222223 H count 1.5174858029826483 no-event 0.027912628927898146
stationary counter 32 mean 26.66666666666658 variance 86.64927230297033 classical binomial variance 4.444444444444445 H count 1.7185937318420692 no-event 0.019811201013898525
stationary counter 64 mean 53.33333333333329 variance 346.3312683640052 classical binomial variance 8.88888888888889 H count 1.936500944896056 no-event 0.016936586597733075
ALL REACHED ASSERTIONS PASSED; reversible conditional discrete clock not native physical selection.
```

### entropy_600_character_counts.py

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
exact independent character 0 spectrum [(12, 1), (2 + 2*sqrt(5), 3), (2 - 2*sqrt(5), 3), (0, 5)]
exact independent character 1 spectrum [(3 + 3*sqrt(5), 2), (3, 4), (-2, 6)]
exact independent character 2 spectrum [(2 + 2*sqrt(5), 3), (-3, 4), (0, 5)]
exact independent character 3 spectrum [(3 - 3*sqrt(5), 2), (3, 4), (-2, 6)]
exact independent character 4 spectrum [(2 - 2*sqrt(5), 3), (-3, 4), (0, 5)]
exact independent character 5 spectrum [(-2, 12)]
exact independent character 6 spectrum [(2 - 2*sqrt(5), 3), (-3, 4), (0, 5)]
exact independent character 7 spectrum [(3 - 3*sqrt(5), 2), (3, 4), (-2, 6)]
exact independent character 8 spectrum [(2 + 2*sqrt(5), 3), (-3, 4), (0, 5)]
exact independent character 9 spectrum [(3 + 3*sqrt(5), 2), (3, 4), (-2, 6)]
all exact trace moments and characteristic polynomials passed
exact geometric count birth blocks 24 961 cyclic dimensions 216 239
block count n 1 no-event 0.16666666666666669 mean 0.8333333333333328 variance 0.13888888888888887 variance/n² 0.13888888888888887 count entropy 0.45056120886630513
block count n 2 no-event 0.12037037037037038 mean 1.666666666666666 variance 0.46296296296296297 variance/n² 0.11574074074074074 count entropy 0.6636539180629483
block count n 4 no-event 0.0717163923182442 mean 3.3333333333333335 variance 1.494913122999543 variance/n² 0.09343207018747143 count entropy 0.9665209331304329
block count n 8 no-event 0.04261537699692586 mean 6.666666666666666 variance 5.557551129788636 variance/n² 0.08683673640294744 count entropy 1.2708410444699947
block count n 16 no-event 0.027912628927898153 mean 13.33333333333334 variance 21.722304558195923 variance/n² 0.08485275218045282 count entropy 1.5174858029826483
block count n 32 no-event 0.019811201013898525 mean 26.66666666666667 variance 86.64927230297053 variance/n² 0.08461842998336966 count entropy 1.7185937318420719
block count n 64 no-event 0.016936586597733075 mean 53.33333333333336 variance 346.33126836400595 variance/n² 0.08455353231543114 count entropy 1.9365009448960642
block count n 128 no-event 0.016668663070215733 mean 106.66666666666676 variance 1385.027220341404 variance/n² 0.08453535280404077 count entropy 2.15249206235959
block count n 256 no-event 0.016666666775880485 mean 213.33333333333377 variance 5539.730802117303 variance/n² 0.08452958377254186 count entropy 2.367866878635608
block count n 512 no-event 0.016666666666666666 mean 426.6666666666683 variance 22158.57430920392 variance/n² 0.08452825282746856 count entropy 2.5825383533966884
ballistic integral grid 128 coefficient 0.08452779658796583 velocity second moment 0.7789722410324104
ballistic integral grid 512 coefficient 0.08452779658796583 velocity second moment 0.7789722410324104
ballistic integral grid 2048 coefficient 0.08452779658796583 velocity second moment 0.7789722410324104
ALL REACHED ASSERTIONS PASSED; count statistics conditional unitary, not physical time.
```

### entropy_600_boundary_clock.py

```text
EXACT Q(phi) certificate: 120 vertices, 12 fibers of 10, all 120x12 neighbor counts, angular icosa criterion verified.
Right order-10 cyclic subgroup acts on entire 600-cell, exact fiber orbits.
L600 on fiber constants = 2 Lico; lazy one-step quotient = (I+Aico)/6.
radius 0 fine volume 10 quotient boundary 5 fine undirected cut edges 100 event p 5/36 both quantum 25/216 both classical 5/72 variance quantum 35/81 variance classical 55/162 net stationary flux 0 EP 0
radius 1 fine volume 60 quotient boundary 10 fine undirected cut edges 200 event p 5/18 both quantum 35/162 both classical 5/54 variance quantum 55/81 variance classical 35/81 net stationary flux 0 EP 0
radius 2 fine volume 110 quotient boundary 5 fine undirected cut edges 100 event p 5/36 both quantum 25/216 both classical 5/72 variance quantum 35/81 variance classical 55/162 net stationary flux 0 EP 0
ALL REACHED ASSERTIONS PASSED
```

### entropy_p8_batched_clock.py

```text
slab 1/2 4/5 m 1 lower -0.12644812507936692 endpoint_lowers -0.12644812507936692 -0.050579250031746764
slab 1/2 4/5 m 2 lower -0.21885252417582735 endpoint_lowers -0.21885252417582735 -0.09104265005714418
slab 1/2 4/5 m 4 lower -0.31825703852616943 endpoint_lowers -0.31825703852616943 -0.1452359797370401
slab 1/2 4/5 m 8 lower -0.30735531108178127 endpoint_lowers -0.30735531108178127 -0.17866265935072576
slab 1/2 4/5 m 16 lower -0.12353380414173373 endpoint_lowers -0.07454679051428532 -0.12302438125177767
slab 1/2 4/5 m 30 lower 0.0005054929110023053 endpoint_lowers 0.09150574662020818 0.0005054929110023053
CERTIFICATE 1/2 4/5 batch 30 strict rational lower 50549/100000000 argmin control index 30 KL factor <= 99949451/100000000
slab 1/10 1/2 m 1 lower -0.22760662514286045 endpoint_lowers -0.22760662514286045 -0.12644812507936692
slab 1/10 1/2 m 2 lower -0.37292470119560983 endpoint_lowers -0.37292470119560983 -0.21885252417582735
slab 1/10 1/2 m 4 lower -0.5013144179546775 endpoint_lowers -0.5013144179546775 -0.31825703852616943
slab 1/10 1/2 m 8 lower -0.45851832418848 endpoint_lowers -0.45851832418848 -0.30735531108178127
slab 1/10 1/2 m 16 lower -0.1908063565329129 endpoint_lowers -0.1908063565329129 -0.07454679051428532
slab 1/10 1/2 m 27 lower 0.005156374298933834 endpoint_lowers 0.005156374298933834 0.09041090071871548
CERTIFICATE 1/10 1/2 batch 27 strict rational lower 515637/100000000 argmin control index 0 KL factor <= 99484363/100000000
slab 1/100 1/10 m 1 lower -0.2503672876571465 endpoint_lowers -0.2503672876571465 -0.22760662514286045
slab 1/100 1/10 m 2 lower -0.4050172353407531 endpoint_lowers -0.4050172353407531 -0.37292470119560983
slab 1/100 1/10 m 4 lower -0.5396380492394885 endpoint_lowers -0.5396380492394885 -0.5013144179546775
slab 1/100 1/10 m 8 lower -0.5130217090191251 endpoint_lowers -0.5130217090191251 -0.45851832418848
slab 1/100 1/10 m 16 lower -0.2882603406042557 endpoint_lowers -0.2882603406042557 -0.1908063565329129
slab 1/100 1/10 m 32 lower -0.06760464851370315 endpoint_lowers -0.06760464851370315 0.005229376125267614
slab 1/100 1/10 m 53 lower 4.0506343310457545e-05 endpoint_lowers 4.0506343310457545e-05 0.005728105983608269
CERTIFICATE 1/100 1/10 batch 53 strict rational lower 81/2000000 argmin control index 0 KL factor <= 1999919/2000000
beta -1 u 0.7748788473286717 q [0.02314667313575965, 0.18772128091380225, 0.13096698424654774, 0.4662002520402557, 0.19196480966363472] m 30
stationary up,down,deltaE,deltaS,EP (0.055767476408088545, 0.055767476408088566, -2.5730833661664686e-17, np.float64(0.0), np.float64(-2.5730833661664686e-17))
known microscopic EP 0.20317212431703924 hidden KL drop 0.0005436346175732854 conditional-info drop 0.2026284896994659 batch hidden drop 0.0852450424442798 up,down,deltaE,deltaS,EP (0.06259292510525473, 0.06595409043835393, -0.0041546288353263355, np.float64(0.20732675315236548), np.float64(0.20317212431703915))
ground microscopic EP 1.569644300243287 hidden KL drop 1.5753354967251827 conditional-info drop -0.005691196481895755 batch hidden drop 3.765829387198068 up,down,deltaE,deltaS,EP (0.35763639107477163, 0.0, 0.44206289059611686, np.float64(1.1275814096471697), np.float64(1.5696443002432865))
top microscopic EP 0.3268931305623546 hidden KL drop 0.1941995824400885 conditional-info drop 0.13269354812226597 batch hidden drop 0.5042988908138111 up,down,deltaE,deltaS,EP (0.0, 0.08658505871974165, -0.1070250184134116, np.float64(0.4339181489757662), np.float64(0.3268931305623546))
flat microscopic EP 0.1464474549474366 hidden KL drop 0.12653545303167094 conditional-info drop 0.019912001915765615 batch hidden drop 0.3291444313723772 up,down,deltaE,deltaS,EP (0.13113334339408295, 0.041560828185476, 0.11071771771347197, np.float64(0.03572973723396444), np.float64(0.1464474549474364))
beta -0.908 u 0.7544243058823756 q [0.027825354761932, 0.20140879450248467, 0.14051631380480123, 0.4464267553259707, 0.18382278160481147] m 30
stationary up,down,deltaE,deltaS,EP (0.05929571345841609, 0.05929571345841609, 0.0, np.float64(-8.881784197001252e-16), np.float64(-8.881784197001252e-16))
known microscopic EP 0.20845703356045353 hidden KL drop -2.0846379705785623e-06 conditional-info drop 0.20845911819842433 batch hidden drop 0.08629597517797612 up,down,deltaE,deltaS,EP (0.06094065445001089, 0.07194668891440059, -0.013604206760691165, np.float64(0.2208096532991597), np.float64(0.20845703356045212))
ground microscopic EP 1.500102668717838 hidden KL drop 1.5056436342123751 conditional-info drop -0.005540965494537087 batch hidden drop 3.5817385726774242 up,down,deltaE,deltaS,EP (0.3481958334841734, 0.0, 0.43039371966863577, np.float64(1.1093051712587183), np.float64(1.5001026687178396))
top microscopic EP 0.3587258527141881 hidden KL drop 0.21397574905497702 conditional-info drop 0.14475010365921137 batch hidden drop 0.5492390323969897 up,down,deltaE,deltaS,EP (0.0, 0.09445219004524015, -0.11674932751964577, np.float64(0.4647342421020264), np.float64(0.35872585271418805))
flat microscopic EP 0.13035655304074495 hidden KL drop 0.1096767205578818 conditional-info drop 0.020679832482863147 batch hidden drop 0.2815522741725599 up,down,deltaE,deltaS,EP (0.12767180561086358, 0.045337051221715274, 0.10177135333573649, np.float64(0.03794816421189662), np.float64(0.13035655304074534))
beta 0 u 0.5 q [0.13513513513513514, 0.31840194242813924, 0.22213859811240133, 0.22972972972972974, 0.0945945945945946] m 30
stationary up,down,deltaE,deltaS,EP (0.08316008316008316, 0.08316008316008316, 0.0, np.float64(0.0), np.float64(0.0))
known microscopic EP 0.3696871388890568 hidden KL drop 0.09024115536403599 conditional-info drop 0.27944598352502104 batch hidden drop 0.3288941349798439 up,down,deltaE,deltaS,EP (0.04038884615384615, 0.14648576923076925, -0.13114300912664312, np.float64(0.3696871388890566), np.float64(0.3696871388890566))
ground microscopic EP 0.8470490690476513 hidden KL drop 0.85072138279161 conditional-info drop -0.0036723137439589326 batch hidden drop 2.001408757670723 up,down,deltaE,deltaS,EP (0.23076923076923078, 0.0, 0.28524645634610535, np.float64(0.8470490690476513), np.float64(0.8470490690476513))
top microscopic EP 0.7990591844756403 hidden KL drop 0.5043433247092426 conditional-info drop 0.2947158597663977 batch hidden drop 1.2197782387438711 up,down,deltaE,deltaS,EP (0.0, 0.19230769230769232, -0.23770538028842114, np.float64(0.7990591844756403), np.float64(0.7990591844756403))
flat microscopic EP 0.056529137951452646 hidden KL drop 0.02634807371898868 conditional-info drop 0.03018106423246396 batch hidden drop 0.04821005752215444 up,down,deltaE,deltaS,EP (0.08461538461538462, 0.09230769230769231, -0.009508215211536846, np.float64(0.0565291379514532), np.float64(0.0565291379514532))
beta 1 u 0.22512115267132823 q [0.42289238073769164, 0.2894808151447553, 0.20196127563262037, 0.06067974934349404, 0.02498577914143872] m 27
stationary up,down,deltaE,deltaS,EP (0.06521516508562107, 0.06521516508562107, 0.0, np.float64(-8.881784197001252e-16), np.float64(-8.881784197001252e-16))
known microscopic EP 0.7504567715008692 hidden KL drop 0.39918696038307555 conditional-info drop 0.35126981111779365 batch hidden drop 1.192275434699677 up,down,deltaE,deltaS,EP (0.018184767202437578, 0.22701744802318455, -0.2581313894179598, np.float64(0.49232538208290855), np.float64(0.7504567715008683))
ground microscopic EP 0.34329761293338756 hidden KL drop 0.3449510439394091 conditional-info drop -0.0016534310060215551 batch hidden drop 0.8602494553874745 up,down,deltaE,deltaS,EP (0.10390207046368996, 0.0, 0.1284300220960939, np.float64(0.4717276350294819), np.float64(0.343297612933388))
top microscopic EP 1.4572332003322583 hidden KL drop 1.0004950289217285 conditional-info drop 0.4567381714105294 batch hidden drop 2.55052960917394 up,down,deltaE,deltaS,EP (0.0, 0.298030325895643, -0.3683857421634307, np.float64(1.088847458168828), np.float64(1.4572332003322588))
flat microscopic EP 0.18799217931365986 hidden KL drop 0.14764988124202524 conditional-info drop 0.04034229807163467 batch hidden drop 0.39068581050543394 up,down,deltaE,deltaS,EP (0.03809742583668632, 0.14305455642990866, -0.12973414813654566, np.float64(0.05825803117711459), np.float64(0.18799217931366025))
beta 3 u 0.023934612827670527 q [0.9094801361495775, 0.052547025925504504, 0.03666033751255151, 0.0009296877920928993, 0.0003828126202735468] m 53
stationary up,down,deltaE,deltaS,EP (0.010457399143257785, 0.010457399143257783, 2.144236138472057e-18, np.float64(0.0), np.float64(-6.4327084154161715e-18))
known microscopic EP 1.6050766016900027 hidden KL drop 1.210524519225705 conditional-info drop 0.3945520824642972 batch hidden drop 4.43654659176489 up,down,deltaE,deltaS,EP (0.0019333827904973152, 0.28595937811893457, -0.3510754376029862, np.float64(0.5518502888810444), np.float64(1.605076601690003))
ground microscopic EP 0.03448277838084536 hidden KL drop 0.03465856919613214 conditional-info drop -0.00017579081528677765 batch hidden drop 0.09487927352370876 up,down,deltaE,deltaS,EP (0.011046744382001782, 0.0, 0.013654526986218107, np.float64(0.07544635933949984), np.float64(0.034482778380845513))
top microscopic EP 2.6580668697342276 hidden KL drop 2.082742970196797 conditional-info drop 0.5753238995374303 batch hidden drop 6.731157923438847 up,down,deltaE,deltaS,EP (0.0, 0.3754097642970498, -0.46403198808832713, np.float64(1.265970905469246), np.float64(2.6580668697342276))
flat microscopic EP 0.7004926629646224 hidden KL drop 0.6527879693385725 conditional-info drop 0.047704693626049455 batch hidden drop 2.5914004803507478 up,down,deltaE,deltaS,EP (0.00405047294006732, 0.18019668686258392, -0.2177286943874504, np.float64(0.04730657980227093), np.float64(0.7004926629646222))
beta 4 u 0.007073705974975358 q [0.9721780096817152, 0.016318611903676027, 0.011384960606014736, 8.387928108753968e-05, 3.453852750663398e-05] m None
stationary up,down,deltaE,deltaS,EP (0.0032116404377635467, 0.0032116404377635476, -1.0721180692360286e-18, np.float64(0.0), np.float64(4.288472276944114e-18))
known microscopic EP 1.9899451354389477 hidden KL drop 1.5933135484991157 conditional-info drop 0.396631586939832 batch hidden drop nan up,down,deltaE,deltaS,EP (0.0005713976447216441, 0.2908991439394254, -0.35886483017456655, np.float64(0.5544858147406817), np.float64(1.989945135438948))
ground microscopic EP 0.01014799052555053 hidden KL drop 0.010199944260895776 conditional-info drop -5.1953735345246915e-05 batch hidden drop nan up,down,deltaE,deltaS,EP (0.0032647873730655497, 0.0, 0.004035499125191986, np.float64(0.026289987026318684), np.float64(0.010147990525550741))
top microscopic EP 3.1678113066823164 hidden KL drop 2.5825490538258187 conditional-info drop 0.5852622528564977 batch hidden drop nan up,down,deltaE,deltaS,EP (0.0, 0.38189472847116335, -0.47204784463918226, np.float64(1.279619928125587), np.float64(3.167811306682316))
flat microscopic EP 0.9463167375923343 hidden KL drop 0.8979982659960508 conditional-info drop 0.04831847159628344 batch hidden drop nan up,down,deltaE,deltaS,EP (0.0011970887034573683, 0.18330946966615844, -0.22510328241423713, np.float64(0.04590360793538473), np.float64(0.9463167375923333))
ALL REACHED ASSERTIONS PASSED
```

