# PCE85 — exact local-inertia ratio rigidity and port invisibility
2026-12-05. OBSTRUCTION / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite positive linear mechanical pencils. P1/G1 OPEN. Manager audit requested via this owned file. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, claim ledger e1198f038, closure ledger 93274569, CONE_ENERGY 66f5f61a (PCE-HESSIAN), BOARD M89 handoff, PCE84 commit 2ef09ade26c3694f73fffe85ad0ea63df1538bce (commit diff), ZERO_EXCLUSION latest tail. Older CI summary 637461eb, 11:47:49Z, head f7a02a4, PASS on older head only. Historical auxiliary files and 23 Nov–1 Dec conversations not exhaustively recovered. No old files, workflows, gates or schedules changed. Distinct from PCE-HESSIAN's derivative/product law: exact open-interval ratio rigidity for a *single* local mass, plus its observable consequence and curvature test. No claim of literature priority.

## Model and exact obstruction
Real finite linear reciprocal oscillator dynamics M(t) q''+Kq=0 with K symmetric positive definite, M(t)=M0+t vv^T positive definite on an open interval, nonzero real v. The parameter t is an independently tunable mass increment in the coordinate v^T q; in a grounded spring network v=e_i. K independent of t. Units: K mass/time², M mass, lambda=omega² time^-2; v dimensionless. Conserved positive energy E=(q'^T M q'+q^T Kq)/2 at each fixed setting (not during active mass modulation). Physical power from an applied force f v is f v^T q'. This includes the reduced wave–rotor Hessian pencil of PCE-HESSIAN when only a rotor inertia changes, K held fixed and the constrained equilibrium unchanged. Not a frequency-dependent continuum effective pencil.

Claim: any two distinct simple positive eigenfrequencies whose ratio is constant on an open mass interval are BOTH constant and BOTH dark to the mass port. This holds for any positive constant ratio other than 1, not just a particular candidate arithmetic ratio.

Proof: choose base mass at an interior point, use determinant linearity for a rank-one change:
det(K-lambda M(t))=p(lambda)-t lambda q(lambda),
p=det(K-lambda M0), q=v^T adj(K-lambda M0)v.
At lambda=0, p(0)>0 and q(0)>0, so rational R(lambda)=p/(lambda q) has a genuine simple pole at zero. Suppose two squared eigenvalue branches satisfy lambda_b=c lambda_a, c>1 (interchange labels if needed). If lambda_a varies, analyticity on a simple branch yields an interval of its values, excluding finitely many zeros of q at either argument. On this interval t=R(lambda_a)=R(c lambda_a); rational functions agreeing on an interval are identical. But their Laurent residues at zero differ by factor 1/c. Contradiction. Thus both eigenvalues are constant. Differentiation with u^T M u=1 gives lambda'=-lambda |v^T u|², so both modes are dark. Conversely, a mode with v^T u=0 is an unchanged generalized eigenvector for every mass change, and two distinct such modes give a fixed ratio where resolved. For a multiple eigenvalue branch use care with crossings; theorem stated only for simple modes. Exact darkness at one setting also suffices for persistence as a mode, though its sorted rank can change at crossings.

Observable consequence: collocated displacement response chi(z)=v^T(K-zM)^-1 v=sum_j (v^T u_j)^2/(lambda_j-z), for a complete mass-normalized eigenbasis. Invariant nondegenerate ratios under local mass loading cannot be simultaneously observed as two genuine poles at that same port. This concerns intrinsic normal modes, not driven transmission zeros, nonlinear frequencies, or damping poles. Test at separate probe ports to avoid mistaking invisibility for absence. If all independent coordinate masses can vary over an open set, no simple positive pair has an invariant ratio: apply theorem to each coordinate; a mode cannot vanish at every coordinate. Alternative global separation check: with K eigenvalues between a,b>0, A=M^-1/2 K M^-1/2 satisfies a M^-1 <= A <= b M^-1. Choose successive diagonal masses with ratios > c b/a; ordered squared frequencies then separated by more than c. This also explains why ratio universality needs restrictions on allowed perturbations.

## Quantitative local test: first-order cancellation is insufficient
For coordinate i, x=log m_i, p_j=m_i u_ij², all mass-normalized; completeness sum_j p_j=1. d log(lambda_j)/dx=-p_j. Differentiate generalized eigenvectors: for k!=j, u_k^T M u'_j=lambda_j m_i u_ik u_ij/(lambda_k-lambda_j), while u_j^T M u'_j=-p_j/2. Thus
d² log(lambda_j)/dx² = -p_j(1-p_j)-2 p_j sum_(k!=j) lambda_j p_k/(lambda_k-lambda_j).
Derivatives of log omega are half these. Two identical grounded coupled oscillators K=[[2,-1],[-1,2]], M=diag(exp(x),1), have equal first log slopes at x=0, but d² log(omega_high/omega_low)/dx²=1/2 there. The apparent first-order robust ratio sqrt(3) shifts to 1.93185165 when first mass doubles. This is not a fitted model; chosen dimensionless springs for illustrative falsification. A connected hub with two symmetric leaf pairs, different grounding and coupling, gives exact counterexample to blanket ratio nonexistence under *partial* loading: pair antisymmetric modes squared frequencies 2 and 5, port hub displacement zero; ratio sqrt(5/2) invariant under hub mass, but not visible at hub, and breaks under generic independent leaf loading.

## Executed numerical certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 81 mass/port/network cases (5,9,17 nodes, ring, inverse-square and randomized positive springs, heterogeneous groundings/masses, 3 port indices, 3 mass settings); each solves three independent generalized eigensystems for centered derivatives. Nine extreme mass-hierarchy eigensystems tested; minimum adjacent squared frequency ratio 14.2983324 (required >2). Five hub mass settings and five ratio evaluations (three curvature evaluations plus two printed ratio evaluations). Max slope error 8.45218156e-7, curvature error 1.40047128e-4 (finite-difference conditioning near gaps), completeness error 1.55431223e-15, darkness/eigenvalue error 2.22044605e-15. Symmetric pair first derivative -5.55e-14, curvature .499999885606. Dark pair ratio 1.58113883008 across hub masses .1 to 10; other frequency shifts e.g. highest 9.60644 to 2.32483. All assertions passed. Random and power-law controls are genuine positive spring graphs, not Cathedral operators; parameters selected, no fitting, no arithmetic inputs. Extreme hierarchy is a mathematical diagnostic, not practical fabrication. No native nonlinear trajectory or lab measurement; no interval-certified numerical errors. No current CI claim.

Replay exact local code:
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(851205)
err=np.zeros(4);count=0
for n in [5,9,17]:
 for kind in ['ring','power','random']:
  K=np.diag(rng.uniform(.6,1.5,n))
  for i in range(n):
   for j in range(i+1,n):
    d=min(j-i,n-j+i)
    w=(1. if d==1 else 0.) if kind=='ring' else d**-2 if kind=='power' else rng.uniform(.2,1.2) if (d==1 or rng.random()<.25) else 0.
    v=np.eye(n)[i]-np.eye(n)[j]; K+=w*np.outer(v,v)
  m=rng.uniform(.7,1.4,n)
  for i in [0,n//2,n-1]:
   for t in [.5,1.,2.]:
    mass=m.copy();mass[i]*=t
    def modes(h):
     mm=mass.copy();mm[i]*=np.exp(h);return eigh(K,np.diag(mm))
    lam,U=modes(0);p=mass[i]*U[i]**2;h=1e-4
    lp,_=modes(h);lm,_=modes(-h)
    gap=np.min(np.diff(lam));assert gap>1e-6
    der=(np.log(lp)-np.log(lm))/(2*h)
    dd=(np.log(lp)-2*np.log(lam)+np.log(lm))/h**2
    pred=np.array([-p[j]*(1-p[j])-2*p[j]*sum(lam[j]*p[k]/(lam[k]-lam[j]) for k in range(n) if k!=j) for j in range(n)])
    err[0]=max(err[0],np.max(abs(der+p)));err[1]=max(err[1],np.max(abs(dd-pred)));err[2]=max(err[2],abs(p.sum()-1));count+=1
  kap=np.linalg.cond(K);c=2.;mu=(2*c*kap)**np.arange(n,dtype=float)
  A=K/np.sqrt(mu[:,None]*mu[None,:]);v=np.linalg.eigvalsh(A);assert np.all(v>0)
  ratios=v[1:]/v[:-1];assert min(ratios)>c
  print(n,kind,'min separated squared ratio',min(ratios))
K=np.array([[2.,-1.],[-1.,2.]])
def ratio(x):
 l=eigh(K,np.diag([np.exp(x),1.]),eigvals_only=True);return .5*np.log(l[1]/l[0])
h=1e-3;d=(ratio(h)-ratio(-h))/(2*h);dd=(ratio(h)-2*ratio(0)+ratio(-h))/h**2
assert abs(d)<1e-10 and abs(dd-.5)<1e-6
print('symmetric pair derivative curvature',d,dd,'frequency ratio at t=1,2',np.exp(ratio(0)),np.exp(ratio(np.log(2))))
K=np.diag([1.,1.,1.,2.,2.])
for j,w in enumerate([1.,1.,3.,3.],1):
 v=np.eye(5)[0]-np.eye(5)[j];K+=w*np.outer(v,v)
for t in [.1,.5,1.,2.,10.]:
 l,U=eigh(K,np.diag([t,1,1,1,1]));j=np.argmin(abs(l-2));k=np.argmin(abs(l-5));err[3]=max(err[3],abs(l[j]-2),abs(l[k]-5),abs(U[0,j]),abs(U[0,k]));assert abs(l[j]-2)<1e-12 and abs(l[k]-5)<1e-12 and max(abs(U[0,j]),abs(U[0,k]))<1e-12
 print('hub mass',t,'dark ratio',np.sqrt(l[k]/l[j]),'other frequencies',np.sqrt(np.delete(l,[j,k])))
print('cases',count,'max slope curvature completeness darkness errors',err)
assert err[0]<2e-5 and err[1]<2e-4 and err[2]<1e-12 and err[3]<1e-12
~~~

Lab discriminator: a grounded coupled oscillator array with calibrated K, independent removable masses, and independently measured displacement residues at the loaded port and adjacent ports. Vary mass statically over an interval (no modulation work). Compare frequency slopes and curvature, with symmetric pair control and protected dark leaf pairs. If two resolved genuinely collocated resonances of constant unequal ratio remain over an open interval, the assumed finite fixed-K rank-one pencil is false. In a real device loading may change stiffness, boundary geometry, dissipation or continuum coupling, so independent calibration is essential. This is a decisive finite-model obstruction, not a falsification of RH as a physical law, and not a demonstrated novel fundamental phenomenon.

RESUME HERE: manager may audit rational pole-at-zero proof and dark-port prediction. The M89 cone lane handoff is fulfilled. Do not repeat finite mass sweeps. Next concrete candidate: a reciprocal continuum with a physical local inertial perturbation, where the secular function is not rational; test whether passivity and low-frequency structure retain the no-ratio conclusion for isolated bound modes, or admit a genuinely observable protected ratio. Need discriminate continuum resonances from isolated point spectrum, and not assume analytic continuation through spectral cuts. No user-facing discovery notification warranted.