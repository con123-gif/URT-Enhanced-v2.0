# PCE84 — reciprocal multi-dipole threshold and preparation-sensitive radiation
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified linear continuum; P1/G1 OPEN. Manager audit requested via this owned record. Recovered PCE83 commit 41827af6fdc833e2ca70e7ed837f01a69888e390, complete file blob 4c27fece272fb86470b1a79219d6cd5076c27dd2; AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CONE_ENERGY 66f5f61a and manager BOARD M88 c09c9d52 inspected (state/log/protocol excerpts). Followed PCE83 RESUME HERE on multi-dipole threshold rather than duplicating M88 clock. M88 requests protected frequency ratio inertia sensitivity; that remains next, not claimed completed here. Full historical reconciliation and current CI not obtained; no CI claim. No old gate, registry, board, protected workflow or schedule edits.

## Native reciprocal model
In units c=epsilon=1, N distinct collinear centers x_j, equal Gaussian source widths a>0, parallel y dipoles. Positive symmetric mass M and stiffness K; longitudinal contributions absorbed in K. Generalize PCE83 to vector coordinates q and transverse field A with real reciprocal coupling operator L(k) from field polarizations to mechanical space. Equations M q''+Kq=-integral L A' dk, A''+k² A=L^T q'. Total E=(q'^T M q'+q^T Kq+integral (|A'|²+k²|A|²)dk)/2 is conserved by exact cancellation of signed power. The angularly integrated Gram matrix G=L L^T is
G_ij(k)=C k^nu exp(-a² k²) [J0(k(x_i-x_j))-J2(k(x_i-x_j))],
C=1/(4pi), nu=1 for two-dimensional transverse electromagnetism. nu=3 with the same angular kernel is a generic super-Ohmic control, NOT three-dimensional Maxwell. This follows by integrating 2 cos²(theta) exp(i k(x_i-x_j)cos(theta)) over normalized angular measure. G positive definite for every k>0: a null vector would give a finite exponential polynomial zero for all cos(theta) in an interval; analyticity and the Vandermonde of distinct centers imply every coefficient zero. No prime or zeta inputs.

Define B(s)=integral G(k)/(s²+k²)dk, D(s)=K+s²(M+B(s)). On retarded boundary s=0+-i omega, B=PV integral G(k)/(k²-omega²) dk+i pi G(omega)/(2omega); D=K-omega²(M+B). For release q(0)=q0, q'(0)=0, A=A'=0, exact Laplace velocity V=-D^-1 K q0. Energy spectrum in outgoing field is e(omega)=V* G(omega)V/2. In particular this expression incorporates reciprocal dynamics, not prescribed independent radiation amplitudes.

Justification of final spectrum: energy-normalized initial displacement autocorrelation has matrix cosine spectral measure W=K^(1/2) D^-1 G (D^-1)* K^(1/2), by the Stieltjes transform (I-K^(1/2)D^-1 K^(1/2))/s². D inverse has no real positive-frequency pole since Im D=-pi omega G/2 negative definite. Smooth boundary on compact positive-frequency intervals and vanishing zero atom (s²B ->0) imply absolutely continuous measure. Symmetry of D and reality of G ensure D^-1 G (D^-1)*=(D^-1)* G D^-1 by the inverse imaginary-part identity. Therefore initial displacement energy-normalized autocorrelation density is e/(q0^T K q0/2), with integral one. For the Gaussian-Bessel profile B has threshold logarithm for nu=1 and finite limit for nu=3; Taylor subtraction of G at zero in the PV integral gives differentiated remainders O(omega² log omega) for B after the leading constant/log, through order two. At infinity Gaussian decay of G, B=O(omega^-2), D~ -omega² M; hence (omega W)'' is integrable. Twice integrating the sine transform of omega W gives q'=O(t^-2); q' is integrable, so mode-wise time integrals converge and dominated convergence with integrable G proves the final field energy spectrum. This is all-mode emitted energy, not instantaneous local signed work or directional far-field flux.

## Exact protected preparation exponent, not protected eigenfrequency
Put Q=sum_j q0_j and X=sum_j x_j q0_j. As omega->0, D^-1 K q0=q0+O(omega²(1+|log omega|)) in fixed configurations. Therefore:
- Q !=0: e(omega) ~ C Q² omega^nu/2.
- Q=0 and X !=0: e(omega) ~ 3 C X² omega^(nu+2)/8.
Proof: angular radiation amplitude of D^-1 K q0 is Q+i omega cos(theta) X+O(omega²(1+|log omega|)). In the dark case, its leading linear term squared integrates with weight 2 cos²(theta), giving 2 average cos^4(theta)=3/4. This is insensitive to arbitrary positive M,K, including detuning and cross stiffness; it holds because the zero-frequency release transform equals -q0, not because the antisymmetric state is an eigenmode. No assertion for Q=X=0 or overlapping centers. For a nearly neutral initial displacement Q=eta !=0 the true asymptotic is bright again. In joint limit eta->0 and omega proportional to |eta| with X->X0 !=0, the two contributions add to leading order (angular odd cross term vanishes); crossover omega_c~2|eta|/(sqrt(3)|X0|). It is set by preparation/geometry, not a universal constant. The physical 2D radiated-energy exponent changes 1 to 3; the generic nu=3 control changes 3 to 5. A robust exponent difference of two is ordinary spatial multipole cancellation, not arithmetic neutrality. Local single dipole release is bright, so no spontaneous dark selection is established.

Falsifiable measurement: prepare two separated equal parallel dipoles with independently calibrated q0 displacements, release from rest with initially absent transverse field, collect emitted energy per frequency over all directions. Independently change mechanical inertia and cross stiffness and measure leading coefficient at low frequency. Equal opposite displacements predict suppression by omega² and coefficient 3 C (distance times displacement)²/8. Single dipole and a deliberately imbalanced pair recover linear low-frequency energy. In physical units replace k by omega/c in the angular phase; C and frequency-density Jacobian follow physical normalization (PCE82); this record uses consistent reference units only. Finite box, infrared cutoff, longitudinal initial preparation, unequal charge/profile, material loss and finite measurement dynamic range limit test. No real experiment, spontaneous selection, or fundamental discovery.

## Executed numerical certificate
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce84.py, exit 0. Six configurations: three 2-dipole and two 4-dipole 2D controls (including random detuned positive mass/stiffness and random centers), one generic cubic spectral-density control. 36 retarded matrix PV quadratures and solves, 18 independent angular trapezoidal Gram comparisons with 4096 angles, 108 emitted-energy evaluations (three preparations per six frequencies per configuration). All assertions passed. At omega=.000625, maximum relative discrepancy in bright/dark leading coefficient over five physical configurations 2.333985925861981e-6; dark coefficient ratios range 1.00000010 to 1.00000075, bright 1.00000058 to 1.00000234. With eta=.01 the leading bright coefficient ratio is 1.0042620 to 1.0043057, consistent with remaining finite-frequency dipole power. Generic nu=3 dark ratio 1.00000056, bright ratio 1.00000038533. Numerical PV subtraction uses a small finite-difference replacement near its removable singularity, not interval certification. No native time integration or integrated emitted energy numerical test performed. Seed 841205; all parameters investigator-selected, no fits or prime inputs. Geometry and initial neutrality deliberately prepared, no claim of newly discovered fundamental law. No notification warranted.

Exact replay of final executed code:
~~~python
import numpy as np
from scipy.special import jv
from scipy.integrate import quad_vec
from numpy.linalg import solve,norm
C=1/(4*np.pi); rng=np.random.default_rng(841205)
# identical parallel dipoles oriented y, centers along x. units c=epsilon=1.
def run(x,a,M,K,nu=1):
 n=len(x); d=x[:,None]-x[None,:]; one=np.ones(n); I=np.eye(n)
 def G(k):
  z=k*d
  return C*k**nu*np.exp(-(a*k)**2)*(jv(0,z)-jv(2,z))
 def B(k):
  g=G(k)
  def f(u):
   if abs(u-k)<1e-8*k:
    h=1e-5*k; return (G(k+h)-G(k-h))/(4*h*k)
   return (G(u)-g)/((u-k)*(u+k))
  re=quad_vec(f,0,np.inf,epsabs=2e-10,epsrel=2e-9)[0]
  return re+1j*np.pi*g/(2*k)
 # direct angular check of radiation matrix, independent of Bessel formula
 th=2*np.pi*np.arange(4096)/4096
 for k in [.01,.4,2.]:
  z=np.exp(1j*k*np.outer(np.cos(th),x)); direct=2*C*k**nu*np.exp(-(a*k)**2)*(z.conj().T@(np.cos(th)[:,None]**2*z))/len(th)
  assert norm(direct-G(k))<1e-12
 ks=np.array([.02,.01,.005,.0025,.00125,.000625]); gs=[]; vs=[]
 for k in ks:
  g=G(k); D=K-k*k*(M+B(k)); assert np.linalg.eigvalsh(g)[0]>-1e-12
  gs.append(g); vs.append(solve(D,K))
 def emit(q):return np.array([.5*np.vdot(v@q,g@(v@q)).real for g,v in zip(gs,vs)])
 q=np.zeros(n);q[0]=1;q[-1]=-1
 pred=.5*C*.75*(x@q)**2; ed=emit(q); assert abs(ed[-1]/ks[-1]**(nu+2)/pred-1)<.002
 bright=np.zeros(n);bright[0]=1; eb=emit(bright); assert abs(eb[-1]/ks[-1]**nu/(.5*C)-1)<.002
 # slight imbalance: scale crossover prediction using radiation amplitude moments
 eta=.01; qi=q+eta*bright; ei=emit(qi); low=.5*C*eta**2; assert abs(ei[-1]/ks[-1]**nu/low-1)<.10
 print('nu',nu,'n',n,'x',x,'a',a,'dark ratios',ed[-2:]/ks[-2:]**(nu+2)/pred,'bright',eb[-1]/ks[-1]**nu/(.5*C),'imperfect',ei[-1]/ks[-1]**nu/low)
 # generalized dark-mode counterexample: changing stiffness or mass doesn't modify leading dipole coefficient.
 return max(abs(ed[-1]/ks[-1]**(nu+2)/pred-1),abs(eb[-1]/ks[-1]**nu/(.5*C)-1))
errs=[]
for j in range(5):
 n=2 if j<3 else 4;x=np.linspace(0,1.2,n) if j<2 else np.r_[0,np.sort(rng.uniform(.1,1.1,n-2)),1.2];a=rng.uniform(.3,.8)
 if j==0: M=.8*np.eye(n); K=1.2*np.eye(n)
 else:
  A=rng.normal(size=(n,n));K=np.eye(n)+A.T@A/n;M=np.diag(rng.uniform(.5,1.5,n))
 errs.append(run(x,a,M,K))
print('max endpoint relative discrepancy',max(errs))
run(np.array([0.,1.2]),.6,np.diag([.8,1.1]),np.array([[1.2,.2],[.2,1.4]]),nu=3)
~~~

RESUME HERE: M88 manager asks inertia derivative of protected frequency ratios; PCE84 protects an observable threshold exponent only, not a ratio. Next derive and test whether positive inertia variations in a native interacting geometry can protect any *nondegenerate* frequency ratio under all independently local mass perturbations, rather than repeating multipole or clock sweeps. P1/G1 OPEN. Preserve prior evidence.
