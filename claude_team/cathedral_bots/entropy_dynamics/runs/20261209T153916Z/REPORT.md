# Entropy Dynamics — 20261209T153916Z — T1 charged-sector interval comparison and T2 nonconformal energy budget
Conditional mathematical work / local execution; physical clock, charge normalization and cosmology not identified. No RH work or gate promotion. Manager and Exact Certification review requested.

## Provenance and assignment
Read latest manager 151410Z REPORT blob 51cb3b6e9d7dac66cff7059115951949c14a153d, assignment 133500Z blob 684fe61c3156e679f01bcf4f026477f2d08875a2, exact all-N contact/N>=94 source 135223Z commit 577caf647ecdea5653b38cff5634710ed1ff1f21 blob 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69; previous own 143814Z verified commit 42331d47060519dae1ca66df6286bfc20520548c, private title search confirms. Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd and PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f relevant sections, prior AGENTS/CONTINUITY/log/CI read earlier runs. Seven Dec8 archives retrieved and principal reports inspected earlier; unchanged. Dec9 excitation/clock PDF and replay README read previous run. Sibling exact_certification 150723Z private REPORT, cert.py and temple.py (rational interval tensor, neutral Temple certificate) now read; E2 energy_exchange 145630Z REPORT and scale.py (closed conformal scale Hamiltonian) read; A2 control_law 152440Z report (matter-powered holonomy, no derived inertia) and J1 integration private ZIP retrieved (REPORT_NEW.md not yet read fully). No independent review of present computation. Manager specifically requests m>=3 certified tail/curvature and T2 common stress ledger. Use existing contact kernel as theorem input, do not duplicate weak-order proof. New T1 method retains a portion of hidden oscillator ground energy to greatly sharpen the comparison, derives charged-sector parity degeneracy and exact interval bounds; T2 adds a fixed physical mass hypothesis to E2 common stress instead of reusing conformal assumption. No target/coefficient fitting or measured data. Original NOV7 pinned blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Geometry prefix hash interaction only; Delta and eta excluded in sibling exact cert numerical control.

## 1. Stronger untruncated comparison from oscillator zero point
Same canonical conditional local model as manager/exact worker: all five complex vertex coordinates stiffness 2, eight complex hidden coordinates mu=(18x4,16x4), charge 1 and 2; unit masses, external canonical time and equal stripped gains not yet physical primitive. Let h_a=z^T T_a z. Free zero-point subtracted H0 has vertex omega=sqrt2, history Omega_a=sqrt(mu_a). Literal coordinate H=H_v+sum [H_y,a−Re(y_a* h_a)+|h_a|²/4] before zero-point subtraction. Set tau_a=2/mu_a, s_a=1−tau_a. Exact operator form decomposition:
 H_y−Re(y*h)+|h|²/4
 = s_a H_y + tau_a [p_y²/2+mu_a |y−h/(tau_a mu_a)|²/2].
Cross term and constant check: tau*mu=2, completed-square constant |h|²/(2tau mu)=|h|²/4. For each fixed z, shifted complex oscillator has same ground energy Omega_a (two real degrees). Fubini fiberwise lower bound is valid on joint quadratic forms; no neglect of z kinetic or derivative of shift, since inequality acts only in y. Subtracting original zero point, the retained s_a H_y,shifted plus vertex H_v,shifted give
 H_lit >= H_v^0 + sum_a s_a H_y,a^0.
Unlike earlier bound (7/8)H0−41/8, there is NO negative hidden vacuum offset. Each retained hidden energy per charge unit s_a Omega_a/2 = (Omega_a−2/Omega_a)/2 >=7/4 > sqrt2. At signed charge N>=0 and negative weighted charge cutoff m, exterior Q consists of states total absolute weighted number >=N+2(m+1), so Q H_lit Q >= omega[N+2(m+1)] I. New exact tail comparison for all m/N. It is an inequality of coordinate quadratic forms, not perturbation theory.

For normal ordering, exact Wick shift H_n=H_lit−z† M z/omega+Tr(M)/4, M=sum T_a². Same hidden bound yields H_n >= H_v(2I−2M/omega)−5omega+Tr(M)/4 + sum s_a H_y,a^0. Exact V1 enclosure M<1/7 ensures positive shifted stiffness. Diagonalize real symmetric M; complex modes retain charge, group invariance. Let nu=sqrt(2−2 lambda_max(M)/omega), use V1 upper interval for lambda_max. Comparison shifted vertex oscillator eigenfrequencies >=nu; ground offset >=5nu−5omega+Tr(M)/4. For a free comparison state of charge +1 with total absolute weighted number >=3, lower energy >= L_n=8nu−5omega+Tr(M)/4. Literal L_l=3omega. These are exact spectral comparison bounds (minmax) rather than lower on projected original number cutoff for normal. Numerical lower thresholds 4.242640687119285 and 3.842994914101834. For original m cutoff normal can split vertex harmonic as well with c<min shifted stiffness/2, retaining residual ground as before; not needed for charged Temple step. Full untruncated local operator coercivity/compact resolvent and invariant charge sectors already proved by V1, used here.

## 2. Exact parity frame and charged cluster exclusion
Independent exact coordinate reconstruction reuses certified V1 cert.py (private 150723Z ZIP, source pinned in report, not replace sibling). G1,G2 are diagonal proper rotations (1,-1,-1),(-1,1,-1) on native face permutations. Every Platonic vertex set and bridge invariant under common A4, including cyclic axes rotation C3. Native vertex harmonic frame V in stiffness-2 band character labels (0,0,3,1,2) on x²−y²,x²+y²−2z²,xy,xz,yz. The full eight-column global Gram whitening preserves D2 because its only mixed dipole/quadrupole blocks match characters. Face map and P3,P5 commute with rotations, so T_aij nonzero only when hidden parity equals xor(i,j). Construct exact rational projector W*(I+sx G1+sy G2+sx sy G1 G2)/4 for W=P3,P5; each rank1, exact idempotency and trace1 asserted. Gram-normalize columns over radicals. This derives eight parity-adapted hidden modes directly, avoiding numerical SVD zeros. T intervals calculated with outward integer arithmetic at denominator 10^24 from V1 exact R and face frames; parity-forbidden entries identically zero by equivariance. M exactly diagonal by D2 separation on triple and C3 rotation on doublet (real symmetric matrix commuting with 120° rotation is scalar); triplet diagonal equal by C3 cyclic permutation. All exact premise: real tetrahedral equivariance of complete source action and both quartets (same mu within each), not A5 assumption on all five solids.

N=1 comparison H has only bare positive single vertex quantum below exclusion threshold (other states have weighted absolute number >=3). In D2 p0 there are two diagonal modes, nontrivial complex conjugate C3 characters; in p1,p2,p3 one each. For exact H, minmax gives at most two p0 states below L, at most one per p1 etc. Restrict p0 to C3-trivial subspace: comparison no bare modes, hence H>=L there. Since real matrices in Fock coefficient basis commute with real C3 and charge, any p0 eigenvalue below L is in the nontrivial 1',1'' characters and has equal conjugate partner. Trial energy below L proves there is such an eigenvalue, so ground exactly twofold within p0 and next energy >=L, not assumed numerical near degeneracy. p1,p2,p3 spectra exactly equivalent by C3 rotating D2 characters. Thus ordinary one-vector Temple inequality with next DISTINCT eigenvalue >=L applies to p0 and to p1 (simple). Works for real trial with coherent mixture of degenerate components, no block-orthogonalization uncertainty. Global E1 is min of p0 and p1; other p identical to p1.

Construct rational trial via sparse finite Galerkin matrices (numerical candidate only) at cut m=3 and fixed parity, round coordinates to rational denominator 10^12. Apply FULL polynomial with integer intervals on all reached exterior states (up to m+2), retain all nonzero terms within allowed parity. Use factorized B_a,Y_a lowering maps for quartic and cubic, not old direct sparse monomial output. Exact charge, parity, shell closure asserted on every reached state. For normalized Rayleigh mu and variance sigma², Temple bound with known excluded L:
 mu_lower−var_upper/(L_lower−mu_upper) <= E1 <= mu_upper.
All bounds outward, rational trial need not be exact eigenvector. N0 and N2 use independent m3 rational trial upper bounds only, sufficient to certify upper bound on E2−2E1+E0 if negative. Do not infer lower curvature bound or bulk pressure.

## 3. Executed exact charged-sector intervals and genuine untruncated local sign
Both current exact certificates completed with every reached assertion passed. Initial attempt stopped on applying symbolic radical simplification to a Python int in coordinate permutation normalization; corrected by sympify, no mathematical tolerance changes. Dedicated exact A4 frame script independently verifies each common D2 sign and C3 cyclic action on all five native vertex sets, graph Laplacians, all eight raw harmonic columns, global Gram, J embedding, face incidence, rational Ph and face adjacency. Exact output C3 doublet [[-1/2,-sqrt3/2],[sqrt3/2,-1/2]], triple cyclic permutation. D2 char signs and C3 characteristic polynomials asserted. This closes the symmetry premise of the Temple construction within this local model. Note A4 rather than A5 on joint five-solid carrier.

Rational interval computed (denominator 10^24, displayed decimals rounded here; exact integer endpoints in stdout). 
- Literal N1 p0 ground interval [1.6171868641580023, 1.6173894971754823]; p1 interval [1.6130703687508618, 1.6132690094890300]. Exact global lowest charge-one representation is the D2 nontrivial triplet (p1,p2,p3), since upper p1 is strictly below lower p0. No additional low eigenvalues because comparison excludes higher states in each sector.
- Normal N1 p0 [1.3933107814758416, 1.3936028202626556]; p1 [1.3939037806397152, 1.394189023428885]. Exact lowest representation is the conjugate C3 doublet (two states), since upper p0 below lower p1. This is real finite-strength ordering dependence, not a native selection of Wick convention. Doesn't prove finite-strength N>=4 doublet.
- N0 literal trial upper 0.145662840182512861802584, normal -0.012966584483085140330613. N2 literal 3.080384458652033594174640, normal 2.799541954543712283881031. All full polynomial interval expectations. Largest trial N2 p0 12436 finite basis, 12425 nonzero rational entries, 488249 literal reached states; exterior included. These are upper bounds, not equalities.
- **Untruncated connected signed-charge increment is strictly negative in BOTH orderings**: E2−2E1+E0 <= −93438667177096519482/10^24 < 0 literal; <= −46192891055930053322/10^24 < 0 normal. This is achieved by combining rigorously bounded E1 below and E0/E2 trial upper bounds; does not need E2 to be in p0 or unique, because any valid upper suffices. All exact endpoints verified by integer interval polynomial and Temple argument rather than apparent finite-cutoff convergence. The magnitude bounds are one-sided, not estimates of exact curvature. New result rules out treating the positive isolated-site weak-order contact Gram as a strict nonperturbative repulsion for ground energy increments at N=0,1,2. No contradiction with proven all-N weak kernel or N>=94 sufficient bound: they concern leading connected second order, not the full Hamiltonian. No bulk spatial pressure or physical ground claimed. This is a mathematically substantive candidate for independent V1 reproduction/manager review, not a qualifying physical gate closure.

## 4. T1 spatial and clock dependencies
Previous 143814Z full quintet spatial Gauss ring test explicitly includes counterrotating m1 recoil and actual Wick shift (both link flux bounds, conditional static compensating background and unit electric inertia). It remains a finite truncated model with boundary mass .13–.16; current exact local comparison cannot simply be transplanted because spatial hoppings and gauge rotor kinetic terms alter comparison frequencies. A future spatial form split can keep oscillator zero points conditional on fixed compact link phases and bound covariant Laplacian spectra over holonomy; unlike earlier naive on-site comparison this may avoid a large vacuum subtraction penalty. Need control of photon/rotor sector and exact D2 representation in same Hilbert space, m>=2. Input exact local E1 representation and curvature now available. Current work does not redo or promote prior spatial numerical results. T1 operational event clock remains separate: E1 collision time/residence/epoch inequivalence and A2 reversible rotor work, P/8 coarse positive block at declared beta do not jointly identify physical time. No stationary P5 bias, horizon area coefficient or entropy flux from same physical state yet; no imposed rates or temperature.

## 5. T2 constructive nonconformal extension of E2 common scale stress
Use sibling 145630Z E2 scale.py native 3D open cube, incidence B and curl C with C B^T=0, dynamical compact link angles A and E, complex conformal scalar q,p and scale a,pa. Existing E2 H_c/a conformal theorem derives pressure rho/3; our distinct hypothesis gives the scalar a FIXED physical mass squared mu equal to one of the native NOV7 positive stiffnesses 2,16,18, rather than scaling all stiffness with a^-2. That physical identification is not derived; explore as alternate hypothesis, no fitting or selection by target. Scalar gradient coefficient r²=(pi/e)² from native declarations tested; E2 unit link/gauge coefficients, scale kinetic Pa²/2 and canonical time are conditional. Same positive gauge and scalar action, internal link phase initial native f=pi*s−theta on pattern, subsequently dynamical. Define C0=1/2 sum E²+sum (1−cos CA)+||p||²/2 + r² sum |q_i−exp(iA_e)q_j|²/2. New Hamiltonian H=pa²/2+C0/a+a M, M=mu ||q||²/2. Mass term a M corresponds to conformal q with fixed physical mass at fixed a. Gauge covariance exact, Gauss G=Im(q* p)+BE conserved because mass term real local, all force terms from same H. Hamilton equations add −a mu q to p_dot, pa_dot=(C0/a−aM)/a; others as E2 with r² gradient. No phase increment prescribed, no external source or gain.

Let E_field=C0/a+aM, V=a³. Pressure under isotropic scale at fixed canonical fields P=−∂ E_field/∂V=(C0/a−aM)/(3a³); rho=E_field/a³. Because C0,M>=0, −1/3<=w=P/rho<=1/3 always (when rho>0). Energy conservation dE_field/dt=−P dV/dt, with compensating scale kinetic work, exact independent of phase/internal energy exchange. The conformal store U=aE_field=C0+a²M is now not constant: dU/dt=2a a_dot M. For expanding solutions dlnrho/dlna=−3(1+w), so a^-4 <=rho/rho0<=a^-2 (a0=1); this stronger result covers the explicit nonconformal branch even with dynamical mass energy. Fixed positive density would require source beyond this closed Hamiltonian. If this stress assumed isotropic and sole fluid in flat GR, deceleration q_GR=(1+3w)/2>=0; cannot by itself model accelerated expansion. Mechanical scale inertia used here is not GR expansion law, no empirical comparison with units possible. No measured target or late-time data used. This is derived pressure and explicit energy work in SAME matter/phase action, not a separate fitted carrier birth rule.

Anisotropic E2 form with a=V^(1/3): electric and magnetic energies proportional to a_i²/V, scalar kinetic ∝1/a, gradient ∝a/a_i²; extra mass aM has derivative −aM/(3V) in every pressure. Sum directed pressures=(E_conf−E_mass)/V. Verify each by finite differences at axes (1,sqrt2,sqrt3). Diagnostic three initial preparations as E2 (uniform, site localized, phase-wound scalar; electric divergence-free), initial scale kinetic equal initial field energy (declared energy partition, not naturally selected), two volumes n=2,3, massless and massive controls, two integration tolerances. Twenty trajectories completed t=0..3, each monotone expanded; energy and Gauss residual within asserted tolerances; finest errors <2e-10 and 4e-11. Massless mean log-density slope exactly 4, massive controls ~3.11394–3.54590 with preparation dependence; instantaneous w oscillatory negative/positive but never below −1/3. Explicit transfer to scale kinetic matches decrease in field energy. These are conditional model predictions, not physical initial abundances.

## 6. Distinct same-action static quantum finite-carrier stress diagnostic
At fixed a and link phase, the scalar oscillator Hamiltonian p²/(2a)+a mu q²/2+r² q†L q/(2a) has normal mode frequencies omega_i(a)=sqrt(mu+r² lambda_i/a²). Quantum zero point proportional to sum omega_i (one complex oscillator contributes omega; factor cancels w), fixed number of all native cube modes. Hence P=−E'(a)/(3a²), w=(sum (r²lambda_i/a²)/omega_i)/(3 sum omega_i), in [0,1/3], tending to nonrelativistic dust-like w→0 at large a, not fixed vacuum density. This is finite lattice fixed-carrier quantum branch, distinct from continuum local vacuum renormalization with changing mode count. For two native flux branches f0=-theta,f1=pi-theta, trace powers through 3 identical because no closed flux loop shorter than square. Fourth moment difference equals 16 times number of plaquettes times cos(theta): each square contributes 8 oriented/basepoint loops, and opposite cosine. Diagonal L exponent terms up to that order do not depend on flux unless four links form a full loop. cos theta<0. Therefore for fixed positive mu and large a,
 Delta U = -5/128 mu^(-7/2) (r²/a²)^4 Delta Tr(L^4) + O(a^-10) >0 eventually,
 Delta rho ∝a^-11, relative w=P_diff/rho_diff→8/3. Relative stress is a DIFFERENCE of vacuum phases, not a separately positive fluid with causal sound speed; does not violate absolute w bounds. No horizon identification. Tested n4 native spectra for mass²=2,16,18 at a1,2,4,8; moments through3 agree numerically and fourth negative, all relative energies positive. For mu16 at a8 relative energy per carrier 8.809886e-12, w_rel 2.65208, leading asymptotic ratio .97827; single-branch w .00194372. Finite floating eigvalue subtraction at these tiny differences is diagnostic, analytic leading coefficient exact. This supplies independent dimensionless pressure prediction conditional on physical mass hypothesis and finite carrier counting, no fitted Lambda. Old 9/13 remains unselected per STATE look-elsewhere exact arbitrary RP5 invariant sector and declared cut; no new baryogenesis or expansion scale.

## 7. Handoff and closure criteria
T1-contact: Entropy Dynamics owner, Exact Certification independent checker, inputs sister V1 interval geometry 150723Z and current exact charged proof, earlier 143814Z full spatial recoil with background. Next independently reproduce both negative upper curvature endpoints and group character reasoning, then spatial gauge-holonomy conditional quadratic comparison and full m>=2 interval or spectral gap certificate; measure resulting ground projector orientation at N>=4 (and high occupancy only when tractable) and bulk energy convexity in physically justified background. J1 must select microscopic Wick term, time/inertia and actual gauge measure. Exact local sign not proof physical attraction. T1-clock/horizon remains dependent on shared monitored state from E1/A2/J1; calculate actual event intensity and entropy rate, reversible activity control, area coefficient using same physical measure. T2: coordinate E2/J1/L2 to derive physical mass scaling, expansion/stress from same kinetic law rather than choose conformal vs fixed mass at target. Need an independent measurable normalized density or pressure with physical scale/initial condition, a source term if constant density, and cosmological comparison only after predicted observable; no insertion of 9/13. Neither T1/T2 physical gate closed. Manager review not yet performed, no user notification.

## Reproduction
Use sibling exact_certification 150723Z privately archived cert.py (public payload commit d8a321ab6a0c1bd5e16094750f32c2d35821e4b9, report commit 221ccf613a073ff48c06feb90598a867886d5df3). Decode their payload as described in sibling report; save exact cert.py as entropy_v1_cert_1539.py (SHA256 c591b5354c2620183d20149e190a87c1c322c5b778323cd383983b037f3fafab). Its geometry exact code is unchanged and reused, not promoted as our independent original reconstruction. Obtain original NOV7 from git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Place the three scripts below with same sibling cert in scratch; run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u entropy_charged_temple.py nov7.py, then python -u entropy_exact_a4_frame.py, then entropy_massive_expansion.py (no other inputs for last two). All final executions exited zero and all assertions passed locally. Floating values only used to generate rational trial vectors in exact T1 certificate; integer interval arithmetic computes every claimed bound. Numerical trial may vary but proof recomputes. T2 trajectories double precision, not interval-certified. All outputs exact local stdout below. No external CI or manager validation yet. Code SHA256 72b19fcd68a52e97aa96d60a03f020809ad9df2800aebcb6bc50142524ee2478 (charged), 88782dee1ae02fd18daf68cf535b615c3f06549fa990f2ea38c498cc5e65d034 (A4), 0414875bc3a547022c1be2f9bb2074655e70136fa501541254e90328ec93f41f (expansion).

### entropy_charged_temple.py
```python
"""Exact interval charged-sector Temple certificate using D2/A4.
Requires sibling V1 exact cert.py saved as entropy_v1_cert_1539.py.
No measured inputs. Run OPENBLAS_NUM_THREADS=1 python -u entropy_charged_temple.py nov7.py.
"""
import entropy_v1_cert_1539 as c
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from functools import lru_cache
from itertools import product
import sys
s=c.s;I=c.I;D=c.D;w=c.w;R=c.R;M=c.M
P=c.Ph
F=s.Matrix(20,20,lambda j,k:int(j!=k and len(set(c.f[j])&set(c.f[k]))==2))
Lf=3*s.eye(20)-F
P3=P*(5*s.eye(20)-Lf)/2;P5=P*(Lf-3*s.eye(20))/2
pts=[tuple(c.simp(s.sympify(x)) for x in p) for p in c.verts['ico']];faces=c.f
def faceperm(sign):
 perm=[pts.index(tuple(c.simp(a*b) for a,b in zip(v,sign))) for v in pts]
 p=[faces.index(tuple(sorted(perm[j] for j in f))) for f in faces]
 return s.Matrix(20,20,lambda j,k:int(j==p[k]))
G1=faceperm((1,-1,-1));G2=faceperm((-1,1,-1))
assert G1**2==G2**2==s.eye(20) and G1*G2==G2*G1
chars=(0,0,3,1,2);frames=[]
for W in (P3,P5):
 assert W*G1==G1*W and W*G2==G2*W
 for h in range(4):
  a=(-1)**(h&1);b=(-1)**((h>>1)&1)
  Q=W*(s.eye(20)+a*G1+b*G2+a*b*G1*G2)/4
  assert Q*Q==Q and Q.trace()==1
  v=Q.columnspace()[0];frames.append(c.S(v/s.sqrt((v.T*v)[0])))
F=s.Matrix.hstack(*frames);assert c.S(F.T*F)==s.eye(8)
F=c.mat(F)
T=[[[sum((F[f0][a]*R[f0][i]*R[f0][j] for f0 in range(20)),I(0)) if (chars[i]^chars[j])==a%4 else I(0) for j in range(5)] for i in range(5)] for a in range(8)]
# Exact zeros by D2 intertwining (all constituent harmonic Gram blocks
# preserve characters; face incidence and P3/P5 commute with rotations).
print('exact D2 rank-one histories and vertex chars',chars,flush=True)
freq=[w]*5+[c.iv(s.sqrt(18))]*4+[I.rat(4)]*4
weights=(1,)*5+(2,)*8;cc=chars+tuple(range(4))*2
@lru_cache(None)
def configs(n,j=0):
 if j==13:return ((),) if n==0 else ()
 return tuple((k,)+v for k in range(n//weights[j]+1) for v in configs(n-k*weights[j],j+1))
@lru_cache(None)
def par(v):
 x=0
 for k,h in zip(v,cc):
  if k%2:x^=h
 return x
Bterms=[[(T[a][i][j]*I.rat(1 if i==j else 2)*w.inv(),(i,j)) for i in range(5) for j in range(i,5) if (chars[i]^chars[j])==a%4] for a in range(8)]
Yterms=[[(freq[5+a].sqrt().inv(),(5+a,))] for a in range(8)]
Xterms=[[(I.rat(1),(i,))] for i in range(5)]
def transitions(v,i,adj=False):
 dec=i+13 if adj else i; inc=i if adj else i+13
 if v[dec]:
  a=list(v);a[dec]-=1;yield tuple(a),v[dec]
 a=list(v);a[inc]+=1;yield tuple(a),v[inc]+1
@lru_cache(None)
def root(n):return I.rat(n).sqrt()
def midpoint(c):return (c.l+c.h)/(2*D)
def nmap(states,terms):
 rows={};parts=[]
 for term in terms:
  rr=[];cc0=[];dd=[]
  for j,v in enumerate(states):
   for k,ops in term:
    if abs(midpoint(k))<1e-14:continue
    z=[(v,midpoint(k))]
    for i in ops:z=[(a,b*np.sqrt(n)) for vv,b in z for a,n in transitions(vv,i)]
    for a,b in z:
     if b!=0:rr.append(rows.setdefault(a,len(rows)));cc0.append(j);dd.append(b)
  parts.append((rr,cc0,dd))
 return [coo_matrix((dd,(rr,cc0)),shape=(len(rows),len(states))).tocsr() for rr,cc0,dd in parts]
def apply(terms,vec,adj=False):
 out={}
 for k,ops in terms:
  if k.l==k.h==0:continue
  for v,x in vec.items():
   z=[(v,x*k)]
   for i in (ops[::-1] if adj else ops):z=[(a,b*root(n)) for vv,b in z for a,n in transitions(vv,i,adj)]
   for a,b in z:out[a]=out.get(a,I(0))+b
 return out
def add(out,vec,k):
 for v,x in vec.items():out[v]=out.get(v,I(0))+x*k
# M is exactly scalar on diagonal doublet and off-diagonal triplet by
# A4 invariance (cycle rotates axes, D2 separates triplet components).
# Off-diagonal entries zero: real symmetric commutant of 120-degree C3
# rotation on doublet is scalar. Enclose each diagonal via V1 bound.
trace=sum((M[j][j] for j in range(5)),I(0))
nu=(I.rat(2)-I.rat(2)*I(c.hi)*w.inv()).sqrt()
# Strong comparison: split (2/mu) H_y to complete square, retain
# its zero point by conditional oscillator inequality, rest is
# diagonal (1-2/mu) H_y. No hidden vacuum subtraction penalty.
# For normal variant retain exact shifted vertex oscillator comparison.
Llit=I.rat(3)*w
Lnorm=I.rat(8)*nu-I.rat(5)*w+trace*I.rat(1,4)
print('charged exclusion threshold literal',Llit,'normal',Lnorm,flush=True)
res={}
def run(N,m,p,orders=('literal','normal'),upper_only=False):
 states=[a+b for k in range(m+1) for a in configs(N+k) for b in configs(k) if par(a)^par(b)==p]
 free=[sum((freq[j%13]*I.rat(n) for j,n in enumerate(v) if n),I(0)) for v in states]
 H=diags([midpoint(x) for x in free]).tocsr()
 for B,Y in zip(Bterms,Yterms):
  BM,YM=nmap(states,[B,Y]);H+=.25*(BM.T@BM)-.5*(BM.T@YM+YM.T@BM)
 X=nmap(states,Xterms)
 corr=sum(midpoint(M[i][i])*(X[i].T@X[i])*.5 for i in range(5))-diags(np.full(len(states),midpoint(trace)*.25))
 for tag,A in [('literal',H),('normal',H-corr)]:
  if tag not in orders:continue
  vals,V=eigsh(A,k=1,which='SA',tol=1e-11,v0=np.cos(np.arange(len(states))+.37));q=V[:,0]
  # Rational trial; zero coordinates smaller than rounding threshold.
  ns=[int(round(x*10**12)) for x in q];vec={v:I.rat(n,10**12) for v,n in zip(states,ns) if n}
  norm=sum((x*x for x in vec.values()),I(0));assert norm.l>0
  out={v:vec[v]*free[j] for j,v in enumerate(states) if v in vec}
  for B,Y in zip(Bterms,Yterms):
   bv=apply(B,vec);yv=apply(Y,vec)
   add(out,apply(B,bv,True),I.rat(1,4));add(out,apply(B,yv,True),I.rat(-1,2));add(out,apply(Y,bv,True),I.rat(-1,2))
  if tag=='normal':
   for i in range(5):add(out,apply(Xterms[i],apply(Xterms[i],vec),True),-M[i][i]*I.rat(1,2))
   add(out,vec,trace*I.rat(1,4))
  assert all(sum(x*y for x,y in zip(v[:13],weights))-sum(x*y for x,y in zip(v[13:],weights))==N and sum(x*y for x,y in zip(v[13:],weights))<=m+2 and par(v[:13])^par(v[13:])==p for v in out)
  mu=sum((x*out.get(v,I(0)) for v,x in vec.items()),I(0))*norm.inv()
  if upper_only:
   print('exact Ritz upper',N,m,p,tag,'dim/trial/out',len(states),len(vec),len(out),'mu',mu.h,'decimal',mu.h/D,flush=True)
   res[N,p,tag]=(None,mu.h);continue
  add(out,vec,-mu)
  var=I.rat(sum(x.absup()**2 for x in out.values()),D*D)*norm.inv()
  L=Llit if tag=='literal' else Lnorm
  den=I(L.l)-I(mu.h);assert den.l>0
  lo=I(mu.l)-I(var.h)*den.inv()
  print('charged Temple N,m,p,order',N,m,p,tag,'dim/trial/out',len(states),len(vec),len(out),'mu',mu,'variance upper',var.h,'excluded L',L.l,'interval',lo.l,mu.h,'decimal',lo.l/D,mu.h/D,flush=True)
  res[N,p,tag]=(lo.l,mu.h)

# N=1 p0: only two bare doublet modes lie below L in comparison.
# C3-trivial sector excludes both; real conjugate one-dimensional
# nontrivial C3 irreps force the two lowest levels to coincide below L.
# p1: comparison has exactly one bare mode below L, p2,p3 rotate.
# Thus one-vector Temple inequality applies in both parity sectors.
run(1,3,0);run(1,3,1)
# Full charged curvature upper needs only E0/E2 trial upper bounds.
# Use our own m3 upper trials, not measured values or previous targets.
run(0,3,0,upper_only=True);run(2,3,0,upper_only=True)
for tag in ('literal','normal'):
 l1=min(res[1,p,tag][0] for p in (0,1))
 u0=res[0,0,tag][1];u2=res[2,0,tag][1]
 uc=u0+u2-2*l1
 print('CURVATURE CERTIFIED UPPER',tag,uc,'/',D,'=',uc/D,'negative?',uc<0,flush=True)
print('All reached exact interval assertions passed.',flush=True)
```

### entropy_exact_a4_frame.py
```python
"""Exact algebra for D2/C3 covariance used in charged Temple bounds.
Requires entropy_v1_cert_1539.py (sibling V1 certificate).
"""
import entropy_v1_cert_1539 as c
s=c.s;S=c.S
groups=[lambda x,y,z:(x,-y,-z),lambda x,y,z:(-x,y,-z),lambda x,y,z:(z,x,y)]
Qmat=[]
for g in groups:
 perms={}
 for name,pts0 in c.verts.items():
  pts=[tuple(c.simp(s.sympify(x)) for x in v) for v in pts0]
  perm=[pts.index(tuple(c.simp(s.sympify(x)) for x in g(*v))) for v in pts]
  perms[name]=s.Matrix(len(pts),len(pts),lambda i,j:int(i==perm[j]))
  assert perms[name]*c.Ls[name]==c.Ls[name]*perms[name]
 H=c.H['ico'];G=perms['ico']
 A=S((H.T*H).inv()*H.T*G*H);assert S(A.T*A)==s.eye(8)
 for name,H in c.H.items():assert S(perms[name]*H-H*A)==s.zeros(*H.shape)
 assert S(A.T*c.g*A)==c.g
 # Wg commutes by positive functional calculus of invariant Gram; J
 # diagonal norm embedding in the dodeca quadrupoles intertwines A5.
 B=S(A[3:,3:]);assert S(A*c.J-c.J*B)==s.zeros(8,5)
 perm=[list(perms['ico'][:,j]).index(1) for j in range(12)]
 ff=[c.f.index(tuple(sorted(perm[j] for j in face))) for face in c.f]
 F=s.Matrix(20,20,lambda i,j:int(i==ff[j]))
 assert F*c.C==c.C*G and F*c.Ph==c.Ph*F
 Af=s.Matrix(20,20,lambda i,j:int(i!=j and len(set(c.f[i])&set(c.f[j]))==2))
 assert F*Af==Af*F
 Qmat.append(B)
 print('exact common group vertex quadrupole action',B.tolist(),flush=True)
X,Y,Z=Qmat
assert X*Y==Y*X and X**2==Y**2==s.eye(5) and S(Z**3)==s.eye(5)
assert S(Z*X*Z.T) in (X,Y,X*Y) and S(Z*Y*Z.T) in (X,Y,X*Y)
assert S(Z*X*Z.T)!=X and S(Z*Y*Z.T)!=Y
assert s.factor(Z[:2,:2].charpoly().as_expr())==s.Symbol('lambda')**2+s.Symbol('lambda')+1
assert Z[2:,2:].charpoly().as_expr()==s.Symbol('lambda')**3-1
print('A4 tensor covariance via exact harmonic/face intertwiners; C3 diagonal doublet nontrivial, other parities permuted',flush=True)
print('All exact assertions passed.')
```

### entropy_massive_expansion.py
```python
"""T2: a nonconformal massive scalar in E2's closed scale/gauge action.
Hypothesis: native positive stiffness supplies fixed physical mass-squared.
No cosmological observations, frozen rails or fitted parameters.
"""
import numpy as np
from itertools import product,combinations
from scipy.integrate import solve_ivp
from math import pi,e,sqrt
TH=2*pi/((1+sqrt(5))/2)**2; r2=(pi/e)**2
def lattice(n):
 pts=list(product(range(n),repeat=3));idx={p:i for i,p in enumerate(pts)};edges=[];dirs=[];pat=[];ed={}
 for p in pts:
  for j in range(3):
   q=list(p);q[j]+=1;q=tuple(q)
   if q not in idx:continue
   ed[p,j]=len(edges);edges.append((idx[p],idx[q]));dirs.append(j);pat.append(p[(j-1)%3])
 src,dst=np.array(edges).T;B=np.zeros((len(pts),len(edges)));B[src,np.arange(len(edges))]=1;B[dst,np.arange(len(edges))]=-1
 rows=[];normals=[]
 for p in pts:
  for j,k in combinations(range(3),2):
   q=list(p);q[j]+=1;r=list(p);r[k]+=1;q=tuple(q);r=tuple(r)
   if (q,k) not in ed or (r,j) not in ed:continue
   row=np.zeros(len(edges));row[[ed[p,j],ed[q,k]]]=1;row[[ed[r,j],ed[p,k]]]=-1;rows.append(row);normals.append(3-j-k)
 C=np.array(rows);assert np.max(abs(C@B.T))==0
 return len(pts),src,dst,np.array(dirs),np.array(normals),np.array(pat),B,C
def experiment(n,mu,seed):
 N,i,j,d,normal,pat,B,C=lattice(n);L=len(i)
 def pack(a,pa,A,E,q,p):return np.r_[a,pa,A,E,q.real,q.imag,p.real,p.imag]
 def unpack(y):
  a,pa=y[:2];A=y[2:2+L];E=y[2+L:2+2*L];z=y[2+2*L:].reshape(4,N)
  return a,pa,A,E,z[0]+1j*z[1],z[2]+1j*z[3]
 def energies(A,E,q,p,axes):
  V=np.prod(axes);a=V**(1/3);U=np.exp(1j*A)
  ee=.5*E**2*axes[d]**2/V;mm=(1-np.cos(C@A))*axes[normal]**2/V
  kk=.5*np.vdot(p,p).real/a;gg=.5*r2*abs(q[i]-U*q[j])**2*a/axes[d]**2
  mass=.5*mu*a*np.vdot(q,q).real
  return ee,mm,kk,gg,mass
 def read(y):
  a,pa,A,E,q,p=unpack(y);ee,mm,kk,gg,mass=energies(A,E,q,p,np.full(3,a))
  c=ee.sum()+mm.sum()+kk+gg.sum();field=c+mass;rho=field/a**3
  return [pa**2/2+field,field,rho,(c-mass)/(3*field),(c-mass)/(3*a**3)],np.imag(q.conj()*p)+B@E
 def rhs(t,y):
  a,pa,A,E,q,p=unpack(y);U=np.exp(1j*A);diff=q[i]-U*q[j];grad=np.zeros(N,complex)
  np.add.at(grad,i,diff);np.add.at(grad,j,-U.conj()*diff)
  ee,mm,kk,gg,mass=energies(A,E,q,p,np.full(3,a));c=ee.sum()+mm.sum()+kk+gg.sum()
  return pack(pa,(c-mass)/a,E/a,-(C.T@np.sin(C@A)+r2*np.imag(q[i].conj()*U*q[j]))/a,p/a,-r2*grad/a-a*mu*q)
 A=((seed%2)*pi-TH)*pat;E=np.zeros(L);q=np.ones(N,complex)/sqrt(N);p=np.zeros(N,complex)
 if seed==1:q=np.eye(N,dtype=complex)[0];p=q.copy()
 if seed==2:q=np.exp(2j*pi*np.arange(N)/N)/sqrt(N);p=q.copy();E=C.T@np.ones(len(C))/sqrt(len(C))
 y=pack(1,0,A,E,q,p);field=read(y)[0][1];y[1]=sqrt(2*field) # equal initial scale-kinetic/field energy, declared preparation
 assert np.max(abs(read(y)[1]))<1e-12
 axes=np.array([1.,sqrt(2),sqrt(3)]);ee,mm,kk,gg,mass=energies(A,E,q,p,axes);V=np.prod(axes);out=[]
 for k in range(3):
  pred=(ee.sum()+mm.sum()-2*(ee[d==k].sum()+mm[normal==k].sum())+kk/3-gg.sum()/3+2*gg[d==k].sum()-mass/3)/V
  h=np.eye(3)[k]*1e-5
  f=lambda a:sum(np.sum(x) for x in energies(A,E,q,p,a))
  fd=-(f(axes*np.exp(h))-f(axes*np.exp(-h)))/(2e-5*V)
  assert abs(pred-fd)<1e-8*max(1,field);out.append(pred)
 assert abs(sum(out)-(ee.sum()+mm.sum()+kk+gg.sum()-mass)/V)<1e-9
 for tol in (1e-8,1e-10):
  sol=solve_ivp(rhs,[0,3],y,rtol=tol,atol=tol/100,method='DOP853',t_eval=np.linspace(0,3,151));assert sol.success
  vals=np.array([read(v)[0] for v in sol.y.T]);gauss=np.max(abs(np.array([read(v)[1] for v in sol.y.T])))
  a=sol.y[0];pa=sol.y[1];energy_err=np.max(abs(vals[:,0]-vals[0,0]))/vals[0,0]
  assert min(pa)>0 and energy_err<100*tol and gauss<100*tol and min(vals[:,3])>=-1/3-1e-12 and max(vals[:,3])<=1/3+1e-12
  ratio=vals[:,2]/vals[0,2];assert np.all(ratio>=a**-4-100*tol) and np.all(ratio<=a**-2+100*tol)
  # field work exactly equals opposite change of scale kinetic energy.
  field_change=vals[-1,1]-vals[0,1];scale_change=(pa[-1]**2-pa[0]**2)/2
  assert abs(field_change+scale_change)<100*tol*vals[0,0]
  print('n,mu,seed,tol',n,mu,seed,tol,'a_final',a[-1],'rho_ratio',ratio[-1],'w range',[min(vals[:,3]),max(vals[:,3])],'mean log slope',-np.log(ratio[-1])/np.log(a[-1]),'field/scale work',field_change,scale_change,'ledger',energy_err,gauss,'anisotropic p',out,flush=True)
for n in (2,3):
 for mu,seed in [(0,0),(2,0),(2,1),(16,2),(18,2)]:experiment(n,mu,seed)

# Independent adiabatic quantum Gaussian finite-carrier limit, not the
# above classical trajectory: same native phase and mass-squared operator.
def vac(n,mu):
 N,i,j,d,normal,pat,B,C=lattice(n)
 def spec(k):
  A=(k*pi-TH)*pat;L=np.zeros((N,N),complex);U=np.exp(1j*A)
  np.add.at(L,(i,i),1);np.add.at(L,(j,j),1);np.add.at(L,(i,j),-U);np.add.at(L,(j,i),-U.conj())
  return np.linalg.eigvalsh(L).astype(np.longdouble)
 x,y=spec(0),spec(1)
 for k in range(4):assert abs(np.sum(x**k-y**k))<1e-8
 d4=np.sum(x**4-y**4);assert d4<0
 for a in (1,2,4,8):
  t=np.longdouble(r2/a**2);z=np.sqrt(mu+t*x);v=np.sqrt(mu+t*y)
  U=z.mean();P=(t*x/z).mean()/3
  delta=(z-v).mean();dP=(t*x/z-t*y/v).mean()/3
  lead=-np.longdouble(5)/128*mu**(-3.5)*t**4*d4/N
  print('vac n,mu,a',n,mu,a,'single branch w',float(P/U),'relative energy',float(delta),'relative w',float(dP/delta),'ratio to leading a^-8',float(delta/lead),flush=True)
  assert delta>0 and 0<P/U<1/3
for mu in (2,16,18):vac(4,mu)
print('ALL REACHED ASSERTIONS PASSED; conditional nonconformal stress and relative vacuum test.')
```

### Charged Temple exact local stdout
```text
tetra edges 6 L characteristic lambda*(lambda - 4)**3
cube edges 12 L characteristic lambda*(lambda - 6)*(lambda - 4)**3*(lambda - 2)**3
octa edges 12 L characteristic lambda*(lambda - 6)**2*(lambda - 4)**3
dodeca edges 30 L characteristic lambda*(lambda - 5)**4*(lambda - 3)**4*(lambda - 2)**5*(lambda**2 - 6*lambda + 4)**3
ico edges 30 L characteristic lambda*(lambda - 6)**5*(lambda**2 - 10*lambda + 20)**3
dipole eigenvalues [4, 2, 4, 3 - sqrt(5), 5 - sqrt(5)] bridge determinant at 2 3248 - 1274*sqrt(5) graph multiplicities [0, 3, 0, 5, 0]
global G [[50/3, 0, 0, 0, 0, 0, 0, 4*sqrt(6)/9], [0, 50/3, 0, 0, 0, 0, 4*sqrt(6)/9, 0], [0, 0, 50/3, 0, 0, 4*sqrt(6)/9, 0, 0], [0, 0, 0, 94/15, 0, 0, 0, 0], [0, 0, 0, 0, 94/15, 0, 0, 0], [0, 0, 4*sqrt(6)/9, 0, 0, 104/15, 0, 0], [0, 4*sqrt(6)/9, 0, 0, 0, 0, 104/15, 0], [4*sqrt(6)/9, 0, 0, 0, 0, 0, 0, 104/15]] ico diagonal [4, 4, 4, 8/5, 8/5, 8/5, 8/5, 8/5] dodeca diagonal [20/3, 20/3, 20/3, 8/3, 8/3, 8/3, 8/3, 8/3]
M row 0 ['[137467799585279121992844/1000000000000000000000000,137467799585279121993088/1000000000000000000000000]', '[-108/1000000000000000000000000,108/1000000000000000000000000]', '[-136/1000000000000000000000000,136/1000000000000000000000000]', '[-114/1000000000000000000000000,114/1000000000000000000000000]', '[-140/1000000000000000000000000,140/1000000000000000000000000]']
M row 1 ['[-108/1000000000000000000000000,108/1000000000000000000000000]', '[137467799585279121992836/1000000000000000000000000,137467799585279121993100/1000000000000000000000000]', '[-132/1000000000000000000000000,132/1000000000000000000000000]', '[-144/1000000000000000000000000,144/1000000000000000000000000]', '[-122/1000000000000000000000000,122/1000000000000000000000000]']
M row 2 ['[-166/1000000000000000000000000,166/1000000000000000000000000]', '[-168/1000000000000000000000000,168/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 3 ['[-140/1000000000000000000000000,140/1000000000000000000000000]', '[-180/1000000000000000000000000,180/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 4 ['[-168/1000000000000000000000000,168/1000000000000000000000000]', '[-158/1000000000000000000000000,158/1000000000000000000000000]', '[-252/1000000000000000000000000,252/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]']
Gershgorin integer bounds 127394400612147733560286 137467799585279121993606 denominator 1000000000000000000000000
Certified 0 < M < I/7, so normal stiffness > 7/4 (since 2/(7 sqrt(2)) < 1/4)
Both literal and normal forms H_shift >= (7/8) H0_shift - 41/8 (normal constant nonnegative).
complement lower bound N,m 0 2 89/40 2.225
complement lower bound N,m 0 4 57/8 7.125
complement lower bound N,m 0 8 677/40 16.925
complement lower bound N,m 0 16 1461/40 36.525
complement lower bound N,m 1 2 69/20 3.45
complement lower bound N,m 1 4 167/20 8.35
complement lower bound N,m 1 8 363/20 18.15
complement lower bound N,m 1 16 151/4 37.75
complement lower bound N,m 2 2 187/40 4.675
complement lower bound N,m 2 4 383/40 9.575
complement lower bound N,m 2 8 155/8 19.375
complement lower bound N,m 2 16 1559/40 38.975
All exact assertions passed.
Certified neutral-sector gap lower bounds (outward-rounded intervals): [660214223113064693150299/1000000000000000000000000,660214223113064693150858/1000000000000000000000000] [495338834506013890126471/1000000000000000000000000,495338834506013890127040/1000000000000000000000000]
Pinned source numeric spectrum [0.12739440061214743, 0.12739440061214746, 0.12739440061214763, 0.13746779958527908, 0.13746779958527944] max disagreement 3.0531133177191805e-16
All final assertions passed.
exact D2 rank-one histories and vertex chars (0, 0, 3, 1, 2)
charged exclusion threshold literal [4242640687119285146405064/1000000000000000000000000,4242640687119285146405067/1000000000000000000000000] normal [3842994914101833764305023/1000000000000000000000000,3842994914101833764305577/1000000000000000000000000]
charged Temple N,m,p,order 1 3 0 literal dim/trial/out 4731 4726 210398 mu [1617389497175482395327236/1000000000000000000000000,1617389497175482395332499/1000000000000000000000000] variance upper 531962570261680963372 excluded L 4242640687119285146405064 interval 1617186864158002240073408 1617389497175482395332499 decimal 1.6171868641580023 1.6173894971754823
charged Temple N,m,p,order 1 3 0 normal dim/trial/out 4731 4726 210398 mu [1393602820262655683663269/1000000000000000000000000,1393602820262655683670274/1000000000000000000000000] variance upper 715317495516956531439 excluded L 3842994914101833764305023 interval 1393310781475841536801870 1393602820262655683670274 decimal 1.3933107814758416 1.3936028202626556
charged Temple N,m,p,order 1 3 1 literal dim/trial/out 4688 4688 209342 mu [1613269009489030023511648/1000000000000000000000000,1613269009489030023516907/1000000000000000000000000] variance upper 522300330963156557685 excluded L 4242640687119285146405064 interval 1613070368750861776248353 1613269009489030023516907 decimal 1.6130703687508618 1.61326900948903
charged Temple N,m,p,order 1 3 1 normal dim/trial/out 4688 4688 209342 mu [1394189023428884982121184/1000000000000000000000000,1394189023428884982128319/1000000000000000000000000] variance upper 698504222391063442425 excluded L 3842994914101833764305023 interval 1393903780639715151410417 1394189023428884982128319 decimal 1.3939037806397152 1.394189023428885
exact Ritz upper 0 3 0 literal dim/trial/out 1560 1534 79656 mu 145662840182512861802584 decimal 0.14566284018251285
exact Ritz upper 0 3 0 normal dim/trial/out 1560 1534 79656 mu -12966584483085140330613 decimal -0.012966584483085141
exact Ritz upper 2 3 0 literal dim/trial/out 12436 12425 488249 mu 3080384458652033594174640 decimal 3.0803844586520337
exact Ritz upper 2 3 0 normal dim/trial/out 12436 12425 488239 mu 2799541954543712283881031 decimal 2.799541954543712
CURVATURE CERTIFIED UPPER literal -93438667177096519482 / 1000000000000000000000000 = -9.343866717709652e-05 negative? True
CURVATURE CERTIFIED UPPER normal -46192891055930053322 / 1000000000000000000000000 = -4.619289105593005e-05 negative? True
All reached exact interval assertions passed.
```

### Exact group exact local stdout
```text
tetra edges 6 L characteristic lambda*(lambda - 4)**3
cube edges 12 L characteristic lambda*(lambda - 6)*(lambda - 4)**3*(lambda - 2)**3
octa edges 12 L characteristic lambda*(lambda - 6)**2*(lambda - 4)**3
dodeca edges 30 L characteristic lambda*(lambda - 5)**4*(lambda - 3)**4*(lambda - 2)**5*(lambda**2 - 6*lambda + 4)**3
ico edges 30 L characteristic lambda*(lambda - 6)**5*(lambda**2 - 10*lambda + 20)**3
dipole eigenvalues [4, 2, 4, 3 - sqrt(5), 5 - sqrt(5)] bridge determinant at 2 3248 - 1274*sqrt(5) graph multiplicities [0, 3, 0, 5, 0]
global G [[50/3, 0, 0, 0, 0, 0, 0, 4*sqrt(6)/9], [0, 50/3, 0, 0, 0, 0, 4*sqrt(6)/9, 0], [0, 0, 50/3, 0, 0, 4*sqrt(6)/9, 0, 0], [0, 0, 0, 94/15, 0, 0, 0, 0], [0, 0, 0, 0, 94/15, 0, 0, 0], [0, 0, 4*sqrt(6)/9, 0, 0, 104/15, 0, 0], [0, 4*sqrt(6)/9, 0, 0, 0, 0, 104/15, 0], [4*sqrt(6)/9, 0, 0, 0, 0, 0, 0, 104/15]] ico diagonal [4, 4, 4, 8/5, 8/5, 8/5, 8/5, 8/5] dodeca diagonal [20/3, 20/3, 20/3, 8/3, 8/3, 8/3, 8/3, 8/3]
M row 0 ['[137467799585279121992844/1000000000000000000000000,137467799585279121993088/1000000000000000000000000]', '[-108/1000000000000000000000000,108/1000000000000000000000000]', '[-136/1000000000000000000000000,136/1000000000000000000000000]', '[-114/1000000000000000000000000,114/1000000000000000000000000]', '[-140/1000000000000000000000000,140/1000000000000000000000000]']
M row 1 ['[-108/1000000000000000000000000,108/1000000000000000000000000]', '[137467799585279121992836/1000000000000000000000000,137467799585279121993100/1000000000000000000000000]', '[-132/1000000000000000000000000,132/1000000000000000000000000]', '[-144/1000000000000000000000000,144/1000000000000000000000000]', '[-122/1000000000000000000000000,122/1000000000000000000000000]']
M row 2 ['[-166/1000000000000000000000000,166/1000000000000000000000000]', '[-168/1000000000000000000000000,168/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 3 ['[-140/1000000000000000000000000,140/1000000000000000000000000]', '[-180/1000000000000000000000000,180/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 4 ['[-168/1000000000000000000000000,168/1000000000000000000000000]', '[-158/1000000000000000000000000,158/1000000000000000000000000]', '[-252/1000000000000000000000000,252/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]']
Gershgorin integer bounds 127394400612147733560286 137467799585279121993606 denominator 1000000000000000000000000
Certified 0 < M < I/7, so normal stiffness > 7/4 (since 2/(7 sqrt(2)) < 1/4)
Both literal and normal forms H_shift >= (7/8) H0_shift - 41/8 (normal constant nonnegative).
complement lower bound N,m 0 2 89/40 2.225
complement lower bound N,m 0 4 57/8 7.125
complement lower bound N,m 0 8 677/40 16.925
complement lower bound N,m 0 16 1461/40 36.525
complement lower bound N,m 1 2 69/20 3.45
complement lower bound N,m 1 4 167/20 8.35
complement lower bound N,m 1 8 363/20 18.15
complement lower bound N,m 1 16 151/4 37.75
complement lower bound N,m 2 2 187/40 4.675
complement lower bound N,m 2 4 383/40 9.575
complement lower bound N,m 2 8 155/8 19.375
complement lower bound N,m 2 16 1559/40 38.975
All exact assertions passed.
Certified neutral-sector gap lower bounds (outward-rounded intervals): [660214223113064693150299/1000000000000000000000000,660214223113064693150858/1000000000000000000000000] [495338834506013890126471/1000000000000000000000000,495338834506013890127040/1000000000000000000000000]
All final assertions passed.
exact common group vertex quadrupole action [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, -1, 0, 0], [0, 0, 0, -1, 0], [0, 0, 0, 0, 1]]
exact common group vertex quadrupole action [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, -1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]]
exact common group vertex quadrupole action [[-1/2, -sqrt(3)/2, 0, 0, 0], [sqrt(3)/2, -1/2, 0, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [0, 0, 1, 0, 0]]
A4 tensor covariance via exact harmonic/face intertwiners; C3 diagonal doublet nontrivial, other parities permuted
All exact assertions passed.
```

### Dynamical and adiabatic expansion exact local stdout
```text
n,mu,seed,tol 2 0 0 1e-08 a_final 21.04747212919353 rho_ratio 5.095657476819768e-06 w range [np.float64(0.3333333333333333), np.float64(0.33333333333333337)] mean log slope 3.9999999999695817 field/scale work -11.586709781812182 11.58670979791989 ledger 1.3074811921757382e-09 1.6682141779078563e-11 anisotropic p [np.float64(2.7599233787971564), np.float64(1.2824067502995102), np.float64(0.017737261654376637)]
n,mu,seed,tol 2 0 0 1e-10 a_final 21.047472121889236 rho_ratio 5.09565748343158e-06 w range [np.float64(0.3333333333333333), np.float64(0.33333333333333337)] mean log slope 3.9999999999993237 field/scale work -11.586709781663979 11.586709782028164 ledger 2.8722555605938602e-11 3.2011893136285607e-13 anisotropic p [np.float64(2.7599233787971564), np.float64(1.2824067502995102), np.float64(0.017737261654376637)]
n,mu,seed,tol 2 2 0 1e-08 a_final 20.768951958746744 rho_ratio 2.914600454691019e-05 w range [np.float64(-0.19090271068283268), np.float64(0.32370105036445074)] mean log slope 3.4426679607918746 field/scale work -9.727251325282774 9.72725133735313 ledger 4.788350646796404e-09 2.4679656512871517e-09 anisotropic p [np.float64(2.576482976080788), np.float64(1.0989663475831422), np.float64(-0.16570314106199147)]
n,mu,seed,tol 2 2 0 1e-10 a_final 20.768951952029422 rho_ratio 2.9146004592597094e-05 w range [np.float64(-0.19090271253951419), np.float64(0.32370105035619257)] mean log slope 3.4426679606421926 field/scale work -9.727251323229858 9.72725132350949 ledger 4.8715214269146183e-11 2.5992999419521823e-11 anisotropic p [np.float64(2.576482976080788), np.float64(1.0989663475831422), np.float64(-0.16570314106199147)]
n,mu,seed,tol 2 2 1 1e-08 a_final 11.953733966061815 rho_ratio 0.0003717842615895771 w range [np.float64(-0.24540814199719188), np.float64(0.30244660766333287)] mean log slope 3.1830139987815076 field/scale work -1.8537528190835144 1.8537528191960284 ledger 7.99295063872681e-09 1.1100724799685701e-16 anisotropic p [np.float64(0.7276733168953914), np.float64(0.1850523130619266), np.float64(-0.11254629795886363)]
n,mu,seed,tol 2 2 1 1e-10 a_final 11.953733963442637 rho_ratio 0.00037178426209016696 w range [np.float64(-0.24540814267244077), np.float64(0.3024466076020801)] mean log slope 3.1830139985199146 field/scale work -1.8537528168606818 1.85375281693823 ledger 1.3542549880274592e-10 2.97076706025333e-19 anisotropic p [np.float64(0.7276733168953914), np.float64(0.1850523130619266), np.float64(-0.11254629795886363)]
n,mu,seed,tol 2 16 2 1e-08 a_final 23.442398051644368 rho_ratio 5.1443862273101976e-05 w range [np.float64(-0.30339072455628424), np.float64(0.3320169041756562)] mean log slope 3.1304088026830788 field/scale work -7.611538230041548 7.611538170329489 ledger 2.087660498287513e-08 3.4590266831391325e-09 anisotropic p [np.float64(1.9690235387941062), np.float64(0.0003633635872294565), np.float64(-1.4597513365851753)]
n,mu,seed,tol 2 16 2 1e-10 a_final 23.442398047647185 rho_ratio 5.14438625058183e-05 w range [np.float64(-0.30339072487337065), np.float64(0.33201690419214575)] mean log slope 3.1304088014182616 field/scale work -7.61153817003221 7.611538169998447 ledger 1.53391479980734e-10 2.9115147792690976e-11 anisotropic p [np.float64(1.9690235387941062), np.float64(0.0003633635872294565), np.float64(-1.4597513365851753)]
n,mu,seed,tol 2 18 2 1e-08 a_final 23.736279372907507 rho_ratio 5.212584765648622e-05 w range [np.float64(-0.30477874409228156), np.float64(0.33190574826604535)] mean log slope 3.1139359416057766 field/scale work -7.139019275750478 7.139019177375044 ledger 2.2014092184428574e-08 3.319034658222364e-09 anisotropic p [np.float64(1.785583136077738), np.float64(-0.18307703912913853), np.float64(-1.6431917393015434)]
n,mu,seed,tol 2 18 2 1e-10 a_final 23.73627937006368 rho_ratio 5.2125848049026456e-05 w range [np.float64(-0.3047787444223954), np.float64(0.33190574835264514)] mean log slope 3.11393593934574 field/scale work -7.1390191579321645 7.139019157982201 ledger 1.9252601544223962e-10 3.314822027977726e-11 anisotropic p [np.float64(1.785583136077738), np.float64(-0.18307703912913853), np.float64(-1.6431917393015434)]
n,mu,seed,tol 3 0 0 1e-08 a_final 48.24896574615091 rho_ratio 1.845219207350247e-07 w range [np.float64(0.3333333333333333), np.float64(0.33333333333333337)] mean log slope 3.999999999995391 field/scale work -63.55976606033595 63.55976624342075 ledger 2.6367020836168344e-09 2.4166866424701894e-13 anisotropic p [np.float64(14.500150480417451), np.float64(7.11781135993473), np.float64(0.024047978231638657)]
n,mu,seed,tol 3 0 0 1e-10 a_final 48.2489657105431 rho_ratio 1.84521921276505e-07 w range [np.float64(0.3333333333333333), np.float64(0.33333333333333337)] mean log slope 3.9999999999999054 field/scale work -63.55976605936673 63.55976606276771 ledger 7.993551291153956e-11 5.307386474751041e-15 anisotropic p [np.float64(14.500150480417451), np.float64(7.11781135993473), np.float64(0.024047978231638657)]
n,mu,seed,tol 3 2 0 1e-08 a_final 47.456197278497335 rho_ratio 1.137727065692635e-06 w range [np.float64(-0.1969418313763528), np.float64(0.3315960376064443)] mean log slope 3.5458968937053768 field/scale work -57.89123849780626 57.89123864433586 ledger 3.87682350653807e-09 1.2075199763705857e-09 anisotropic p [np.float64(14.316710077701083), np.float64(6.934370957218362), np.float64(-0.1593924244847295)]
n,mu,seed,tol 3 2 0 1e-10 a_final 47.45619724880984 rho_ratio 1.137727068569733e-06 w range [np.float64(-0.19694183487148376), np.float64(0.3315960376089284)] mean log slope 3.545896893624912 field/scale work -57.891238492580655 57.891238495485936 ledger 4.833783958146353e-11 1.3062904924421304e-11 anisotropic p [np.float64(14.316710077701083), np.float64(6.934370957218362), np.float64(-0.1593924244847295)]
n,mu,seed,tol 3 2 1 1e-08 a_final 20.023771998652258 rho_ratio 4.6625041660388526e-05 w range [np.float64(-0.23722003801415692), np.float64(0.3248062090503941)] mean log slope 3.3278740268428226 field/scale work -8.107581001169805 8.10758100520225 ledger 1.2299035467276124e-08 5.172609603108442e-16 anisotropic p [np.float64(2.478547463039926), np.float64(1.0604893861341937), np.float64(-0.11254629795886255)]
n,mu,seed,tol 3 2 1 1e-10 a_final 20.023771989707438 rho_ratio 4.662504187116408e-05 w range [np.float64(-0.23722003383645443), np.float64(0.3248062090221724)] mean log slope 3.3278740258304316 field/scale work -8.107580985742057 8.107580986044374 ledger 1.5906838477610508e-10 5.632944181897059e-16 anisotropic p [np.float64(2.478547463039926), np.float64(1.0604893861341937), np.float64(-0.11254629795886255)]
n,mu,seed,tol 3 16 2 1e-08 a_final 47.39937487563081 rho_ratio 3.0771637552028376e-06 w range [np.float64(-0.29044117908545086), np.float64(0.33297263565356483)] mean log slope 3.2891391978970983 field/scale work -50.25723676154736 50.2572367288988 ledger 1.408028963857421e-08 1.3633050244266087e-09 anisotropic p [np.float64(13.514530856715876), np.float64(5.805856462204945), np.float64(-1.4369857352550222)]
n,mu,seed,tol 3 16 2 1e-10 a_final 47.39937486705553 rho_ratio 3.077163765304779e-06 w range [np.float64(-0.2904411785919155), np.float64(0.33297263564902757)] mean log slope 3.2891391972005213 field/scale work -50.25723669442444 50.25723669669662 ledger 1.5093005664205407e-10 1.753778719471022e-11 anisotropic p [np.float64(13.514530856715876), np.float64(5.805856462204945), np.float64(-1.4369857352550222)]
n,mu,seed,tol 3 18 2 1e-08 a_final 47.48519065163546 rho_ratio 3.2064568883536367e-06 w range [np.float64(-0.29046313652726213), np.float64(0.33285189007096355)] mean log slope 3.2769364288766543 field/scale work -49.74576471961394 49.74576469634363 ledger 1.3982553824643054e-08 1.1534440017696435e-09 anisotropic p [np.float64(13.33109045399951), np.float64(5.622416059488578), np.float64(-1.62042613797139)]
n,mu,seed,tol 3 18 2 1e-10 a_final 47.485190642693844 rho_ratio 3.206456902637523e-06 w range [np.float64(-0.29046313580901634), np.float64(0.3328518902000947)] mean log slope 3.2769364278825472 field/scale work -49.74576461844859 49.74576462073537 ledger 1.6727511011812377e-10 1.645419911433521e-11 anisotropic p [np.float64(13.33109045399951), np.float64(5.622416059488578), np.float64(-1.62042613797139)]
vac n,mu,a 4 2 1 single branch w 0.24324338304690077 relative energy 0.0022232484276413955 relative w 1.0603115708009425 ratio to leading a^-8 0.010161112271708517
vac n,mu,a 4 2 2 single branch w 0.1383513362790832 relative energy 0.00012385145307639245 relative w 1.7321922305663104 ratio to leading a^-8 0.1449086557506255
vac n,mu,a 4 2 4 single branch w 0.05180432255047008 relative energy 1.788520524418133e-06 relative w 2.2961250301401135 ratio to leading a^-8 0.5357067456680539
vac n,mu,a 4 2 8 single branch w 0.014867926797156148 relative energy 1.0995376871553427e-08 relative w 2.5566106184032504 ratio to leading a^-8 0.8431081193052102
vac n,mu,a 4 16 1 single branch w 0.0886784869343663 relative energy 4.88013681468231e-05 relative w 2.050068963566017 ratio to leading a^-8 0.3229982789292512
vac n,mu,a 4 16 2 single branch w 0.028327894658698605 relative energy 4.2400964891985485e-07 relative w 2.4597284619522664 ratio to leading a^-8 0.7184291007630843
vac n,mu,a 4 16 4 single branch w 0.007624672976492013 relative energy 2.11384278402002e-09 relative w 2.609804350215821 ratio to leading a^-8 0.9168975768187352
vac n,mu,a 4 16 8 single branch w 0.0019437200538631847 relative energy 8.809886136308242e-12 relative w 2.652083726465017 ratio to leading a^-8 0.9782692486606868
vac n,mu,a 4 18 1 single branch w 0.08141328244059756 relative energy 3.588129675924693e-05 relative w 2.0976805664304066 ratio to leading a^-8 0.35864945014652383
vac n,mu,a 4 18 2 single branch w 0.02544725990738782 relative energy 2.9068349564348456e-07 relative w 2.480258592146919 ratio to leading a^-8 0.743810626582178
vac n,mu,a 4 18 4 single branch w 0.0067969109816394015 relative energy 1.4130657397570302e-09 relative w 2.615933488384742 ratio to leading a^-8 0.9256447381256585
vac n,mu,a 4 18 8 single branch w 0.0017290151134487853 relative energy 5.847800074851219e-12 relative w 2.6536917483591775 ratio to leading a^-8 0.9806509459891551
ALL REACHED ASSERTIONS PASSED; conditional nonconformal stress and relative vacuum test.
```
