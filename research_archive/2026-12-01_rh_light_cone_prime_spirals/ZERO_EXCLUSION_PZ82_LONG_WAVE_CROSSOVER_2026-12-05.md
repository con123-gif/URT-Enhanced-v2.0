# P-Z82 — untuned equal-speed long-wave crossover, with autonomous depletion
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified invariant sector and bounded slow-time limit. P1/G1 OPEN. Manager audit requested via this note. No notification warranted.

Continuity: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd openings read; BOARD 21130935 tail M84, main ZERO_EXCLUSION 9dcabf1b tail read. P-Z81 commit 4905886744c3d044c6f3578c947af991b00c1a92 full diff recovered; its fixed-k mismatch and invariant helical Hamiltonian are the starting point. P-Z80 prescribed detuning law is not new here; what is new within this lane is deriving its dimensionless detuning and slow-time scale jointly from the untuned microscopic dispersion and bond vertex, with a bounded-time averaging argument and executed convergence check. Full older auxiliary records and transcripts not exhaustively recovered. No Cathedral native operator is asserted; old queue, registry, gates and workflows unchanged per user separation.

## Exact reduction and scaling
Retain P-Z81's positive reciprocal ring Hamiltonian at equal stiffness r=1:
H=1/2 sum_j (|z'|²+|Dz|²+|Q'|²+|DQ-g(Dz)²|²).
A circular helical mode z_j=a exp(ikj), Q_j=b exp(2ikj) is exactly invariant. k=2pi/N for a fundamental ring mode, or any allowed k away from 0 and pi. Let d=exp(ik)-1, e=exp(2ik)-1, w=|d|=2sin(k/2), nu=|e|=2sin(k), 0<k<pi/2. Set a=A x, b=A c y with c=d² conj(e)/(w² nu) a unit phase, A>0 the initial pump displacement; tau=w t, v=nu/w=2cos(k/2), eps=g A nu>0, h=g A w. Initial x=1,x_tau=i,y=y_tau=0. Dimensionless exact equations (dots here refer to tau):
x''+x=2 eps conj(x)y-2h²|x|²x,
y''+v²y=eps x².
Energy normalized by A²w² is F=(|x'|²+|x|²+|y'|²+|v y-h x²|²)/2; angular momentum normalized by A²w is J=Im(conj(x)x'+2conj(y)y'). Both conserved; F(0)=1+h²/2. Bare receiver fraction q=(|y'|²+v²|y|²)/(2F(0)) (not exactly a positive partition of total energy because cross terms occur).

Equal linear speeds need no tuning. The mismatch 2w-nu~k³/4; nonlinear slow rate is eps*w/2~g A k². Set slow u=eps*tau/2 and D=(4-v²)/(4eps)=sin²(k/2)/(g A nu). In the joint limit k↓0, g A=lambda k with fixed lambda>0, eps=O(k²), h=O(k²), and D→1/(8 lambda). Thus shrinking detuning alone does not select resonance: the vertex also vanishes and the ratio depends on prepared amplitude and the microscopic nonlinearity. Dimensional units inherited from P-Z81: physical time t_phys=sqrt(m/K)*t; k is dimensionless lattice wave number, A displacement in the chosen length units, g the dimensionless bond coefficient. At fixed g A the strong-locking extrapolation is not proved here; this theorem concerns fixed lambda, not uniform limits lambda→0 or ∞. At fixed strain rather than fixed displacement the scaling changes.

## Controlled averaging and conversion ceiling
Use exact oscillator projections x=X_+ exp(i tau)+X_- exp(-i tau), x'=i[X_+ exp(i tau)-X_- exp(-i tau)], y=(B_+ exp(2i tau)+B_- exp(-2i tau))/2, y'=i[B_+ exp(2i tau)-B_- exp(-2i tau)]. These define the amplitudes from positions and velocities, not independent ansatz constraints. Rewrite y''+4y=eps x²+(4-v²)y. On u-time, projection gives finite polynomial vector fields with coefficients bounded for fixed lambda; all nonzero Fourier harmonics in tau have bounded primitives O(eps) in u. The h²/eps correction in x is O(eps). Exact F conservation bounds x,x',y',y uniformly on fixed u intervals since v→2, h→0 and |x| bounded. Thus amplitudes and u derivatives are bounded. Integration by parts on each oscillating polynomial followed by Gronwall against the averaged polynomial field gives O_lambda,U(eps) uniform amplitude error on 0≤u≤U; the averaged solution is bounded by the conserved positive population sum below, so a compact Lipschitz region can be used. No infinite-time averaging claim.

Averaged positive branch (negative branch has conjugate-sign equations and remains identically zero from its zero initial data; cross-branch products have nonresonant harmonics):
X_u=-i conj(X) B, B_u=-i X²-2i D B, X(0)=1,B(0)=0.
The averaged invariants are |X|²+|B|²=1 and Re(X² conj(B))+D|B|²=0. Consequently q_av=|B|² obeys (dq_av/du)²=4 q_av[(1-q_av)²-D² q_av]. It starts q_av=u²+O(u⁴), increases to the first simple positive turning root in finite time for D>0 (integrable square-root endpoints), with ceiling Q(D)=((sqrt(D²+4)-|D|)/2)². The exact bare receiver observable differs from |B|² by O(eps) uniformly on bounded u (projection plus v²-4=O(eps), F(0)=1+O(eps²)). Therefore on intervals containing the first averaged maximum, the exact peak converges to Q(1/(8 lambda)) as k→0, with O_lambda,U(k²) error. This does not establish a global exact peak bound over all times. Q(1)=phi^-2 occurs specifically at g A/k→1/8, while lambda=1/4 gives Q=.6096118 and lambda=1/2 gives Q=.7793044. No arithmetic or golden ratio is an input; the golden value is a preparation-dependent point, not a constant of nature. No RH statement follows.

## Executed independent time integrations
Container NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz82.py, exit 0. Fifteen exact reduced dynamics integrations (9 joint-limit, 2 power-law, 3 seeded random strength, 1 tighter refinement) and fifteen independent averaged integrations; 1001 samples in 0≤u≤5. In each row: lambda, k, exact sampled peak, Q(D at finite k), max pointwise q discrepancy:
.125 .4 .363775483 .377370866 .043870859
.125 .2 .377367751 .380824726 .011212729
.125 .1 .380812141 .381681156 .002818091
.25 .4 .576703150 .605619671 .103369684
.25 .2 .601350218 .608623054 .026569762
.25 .1 .607544374 .609365185 .006684867
.5 .4 .724640408 .776689574 .128497989
.5 .2 .765873246 .778657737 .033798319
.5 .1 .775964412 .779143200 .008557615
Power-law g=.125 k^p at k=.2: p=.5 peak .632780686 (Q=.640805842); p=1.5 peak .144207132 (Q=.145172634). Random lambda .317011395,.389775332,.407536542 at k=.2: peaks .666046560,.715320895,.725071950; Q .674967007,.725859617,.735984808. All assertions passed. Maximum sampled relative energy drift 1.03447447e-7, absolute normalized J drift 1.03583970e-7. Tightened tolerance at k=.1 lambda=.125 gave peak .380812258, difference 1.16849052e-7. Pointwise discrepancy drops approximately fourfold per halving k on the tested fixed-lambda curves; finite numerical evidence, not a certified error constant. Wavenumbers in experiment are continuous reduced-mode parameters; exact periodic rings require k=2pi m/N. The same limit can be taken along fundamental ring wave numbers; no finite full-ring stability experiment claimed.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(821205)
U=5.; grid=np.linspace(0,U,1001)
def averaged(D):
 def f(u,y):
  a,b=y;return [-1j*a.conjugate()*b,-1j*a*a-2j*D*b]
 sol=solve_ivp(f,[0,U],np.array([1,0],complex),t_eval=grid,rtol=1e-11,atol=1e-13,method='DOP853');assert sol.success
 a,b=sol.y;q=abs(b)**2
 assert np.max(abs(abs(a)**2+q-1))<1e-9
 assert np.max(abs((a*a*b.conjugate()).real+D*q))<1e-9
 return q,((np.sqrt(D*D+4)-abs(D))/2)**2
def exact(k,g,tol=2e-9):
 w=2*np.sin(k/2); nu=2*np.sin(k);v=nu/w; eps=g*nu; h=g*w; D=(4-v*v)/(4*eps)
 def f(t,z):
  x,p,y,r=z;return [p,-x+2*eps*x.conjugate()*y-2*h*h*abs(x)**2*x,r,-v*v*y+eps*x*x]
 sol=solve_ivp(f,[0,2*U/eps],np.array([1,1j,0,0],complex),t_eval=2*grid/eps,rtol=tol,atol=tol*.02,method='DOP853');assert sol.success
 x,p,y,r=sol.y
 H=(abs(p)**2+abs(x)**2+abs(r)**2+abs(v*y-h*x*x)**2)/2
 J=(x.conjugate()*p+2*y.conjugate()*r).imag
 q=(abs(r)**2+v*v*abs(y)**2)/(2*H[0])
 av,ceiling=averaged(D)
 return np.array([q.max(),ceiling,np.max(abs(q-av)),np.max(abs(H/H[0]-1)),np.max(abs(J-J[0])),D]),q
rows=[]
for lam in [.125,.25,.5]:
 for k in [.4,.2,.1]:
  z,q=exact(k,lam*k);rows.append(z);print('linear',lam,k,*z,flush=True)
for p in [.5,1.5]:
 k=.2;g=.125*k**p;z,q=exact(k,g);rows.append(z);print('power',p,k,*z,flush=True)
for lam in rng.uniform(.09,.45,3):
 k=.2;z,q=exact(k,lam*k);rows.append(z);print('random',lam,k,*z,flush=True)
z,q=exact(.1,.125*.1,2e-11);rows.append(z);ref=z.copy();print('refine',*z,flush=True)
z=np.array(rows);assert z[:,3].max()<5e-6 and z[:,4].max()<5e-6
assert abs(ref[0]-rows[2][0])<2e-5
for j in [0,3,6]:assert rows[j+2][2]<rows[j+1][2]<rows[j][2]
assert max(rows[j][2] for j in [2,5,8])<.02
print('solves',len(rows),'max energy and J errors',z[:,3:5].max(axis=0), 'peak refinement',abs(ref[0]-rows[2][0]))
~~~

Physical prediction: at fixed microscopic g, prepare equal-speed reciprocal rings with increasing N and initial circular fundamental displacement A proportional to k/g (decreasing strain). Independently measure g from the bond force and w,nu from linear dispersion, not from conversion fits. Plot bare 2k energy fraction against u=g A nu w t/2. At fixed g A/k the traces should collapse to the derived depletion curve; vary preparation ratio to distinguish a universal golden fraction from its continuously variable alternative. This experiment tests a chosen Hamiltonian, not a fundamental law. No external drive after preparation; damping, finite packet bandwidth, additional modes, actual lattice calibration and sideband instability may invalidate the ideal prediction. Controls are strength variations, not random spatial disorder. Numerical parameters and Hamiltonian were investigator-selected, not fitted; no hardware or CI execution claimed here.

RESUME HERE: test transverse sideband stability of the exact helical invariant manifold in the same long-wave scaling, not another reduced detuning sweep. In particular derive whether the adjacent long-wave modes have comparable nonlinear and dispersive rates and then perturb the actual periodic lattice with fixed relative energy in those modes. P1/G1 remain open; no substantial physical discovery or decisive falsification of the broad hypothesis. Preserve schedules and previous work.
