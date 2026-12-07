# P-Z129 — 2026-12-07 — Autonomous frustrated circular modes protected by energy and right-rotation charge

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal Hamiltonian. P1/G1 OPEN. Manager audit requested. Root AGENTS, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897, BOARD 93da496a through M136, ZERO_EXCLUSION 9dcabf1b and exact P-Z128 commit 42950e16f2230d3c20d77b4610c99f8b470aff66 checked (relevant excerpts; not exhaustive archive/history). P-Z128 found single bridge equilibrium alignment but no dynamical locking. Here a frustrated signed triangle supports a genuinely autonomous noncollinear circular-mode relative equilibrium and nonlinear energy-charge stability as a set, rather than just an equilibrium density. No old files, gates, queues, workflows or schedules changed. This is an independently specified model, not a named native Cathedral operator.

## Exact mechanism and scope

Four unit masses with displacements in real quaternion space R^4, central node 0 and outer nodes 1,2,3. Positive scalar traps b_i, positive spoke springs k_i, equal bridge spring stiffness e>0 between each outer pair. Spoke maps Q_i=L(i cos theta_i+j sin theta_i), bridge map s I4, s=+1 or -1. All springs are positive energy squares k_i ||x0-Q_i xi||²/2 and e||xi-s xj||²/2, not negative stiffness. Each angle is an autonomous periodic rotor, constant inertia J_i>0 and momentum p_i. H=(v^Tv+x^TK(theta)x+sum p_i²/J_i)/2; x'=v, v'=-Kx, theta_i'=p_i/J_i, p_i'=-x^TK_i'x/2. Dimensionless; time reference sqrt(m_ref/k_ref), displacement reference a_ref, energy k_ref a_ref², rotational inertia reference m_ref a_ref²; angle dimensionless. No imposed drive. Bridge frustration imposed via negative *map*, not fitted, and the pure imaginary planar family is imposed.

Let d0=b0+sum k, d_i=b_i+k_i+2e. Peripheral block B=diag(d_i+s e)-s e 11^T tensor I4. For s=-1 define m_i=d_i-e; B=diag(m)+e11^T. For lambda<min m_i, Sherman-Morrison gives Schur complement of K-lambda I equal to scalar times I4:
S(lambda,theta)=d0-lambda-sum k_i²/(m_i-lambda)+ e/(1+e sum 1/(m_i-lambda)) |sum [k_i/(m_i-lambda)] exp(i theta_i)|².
Here scalar complex notation records the two components of the imaginary quaternion sum; the squared norm is Euclidean. Let lambda_* be unique root of the angle-independent part in (0,min m_i): at 0 it is strictly positive since m_i=b_i+k_i+e>k_i and d0>sum k_i; at min m it diverges negatively, derivative strictly negative. Weights w_i=k_i/(m_i-lambda_*). If strict triangle inequality 2 max w<sum w holds, weighted triangle closure is attainable, with two chiral configurations modulo common rotation. At lambda_* the peripheral block is positive definite and S>=0 globally, with equality exactly when sum w_i exp(i theta_i)=0. Therefore K(theta)>=lambda_* I everywhere; at closure the lowest eigenvalue is exactly lambda_* with multiplicity four, and the central component is nonzero for every nonzero null vector of K-lambda_* I. Equal k and equal outer b give 120 degrees exactly; unequal weights generally do not. No universal noncollinear angle follows. If triangle inequality fails this construction does not certify the minimizing configuration.

For s=+1 the peripheral inverse of B-lambda I has positive off-diagonals for lambda below its minimum eigenvalue (positive definite irreducible M-matrix, or explicit rank-one formula). The Schur complement is minimized by all angles aligned, since real parts of Q_i Q_j^T equal cos(theta_i-theta_j) and cross coefficients are positive. Choose lambda_* as lowest eigenvalue of aligned K, below min eig(B) because k vector has positive overlap with positive lowest B eigenvector; then Schur complement >=0 globally, equality exactly at alignment. Same positive gap and four-dimensional nullspace.

Right quaternion multiplication R by i is antisymmetric, R²=-I, and commutes with every left-multiplication block and scalar block of K; extend block-diagonally to all four nodes. C=v^T R x is conserved: derivative -x^T K R x+v^TRv=0 by antisymmetry and commutation, even with moving rotors. C is an angular-momentum-like Noether charge, dimension action. For omega=sqrt(lambda_*):
H-omega C=||v-omega Rx||²/2+x^T(K-lambda_* I)x/2+sum p_i²/(2J_i)>=0.
Equality at positive C means p=0, angle configuration minimizing K, x in its lowest eigenspace, v=omega Rx. Rotor torque vanishes there: theta -> x^T(K-lambda_* I)x is globally nonnegative and zero at minimizer, hence each derivative zero; rotation by exp(omega R t) preserves this for all t. Thus exact circular motion x(t)=exp(omega R t)x(0), angles fixed and no external drive. For nonzero fixed C, ||x||²=C/omega on equality set. Lyapunov stability of the equality set relative to fixed C: sublevel H bounded implies x,v,p bounded (positive traps and inertia) and angles compact modulo 2pi. On this compact fixed-C region the continuous conserved excess vanishes exactly on equality set. For any neighborhood of the equality set, its complement in a bounded-energy region has a strictly positive minimum excess if nonempty. Hence sufficiently small excess keeps trajectory in neighborhood forever. Also works for charges near a chosen C>0 by compactness with C restricted to a small interval, comparing to equality sets at the respective charges. For strict triangle the two chiral components cannot interchange inside sufficiently small disjoint neighborhoods by continuity. This proves set/orbital stability, not phase convergence, asymptotic attraction, or thermal self-assembly. In particular rotor kinetic energy is bounded above by the conserved excess, even during reciprocal exchange. The selected physical rotation frequency depends on spring and mass scale. No arithmetic spectrum or echo decay follows.

Physical discriminator: calibrate four multi-axis oscillators with passive sign-inverting outer link maps and independent free angle bearings; prepare a right-circularly polarized lowest-mode state with measured nonzero C. Compare positive-map triangle with same calibrated spring energies; for equal springs negative map predicts stable 120-degree separations vs aligned positive map. Vary spoke weights and predict closure angles from weights at measured/independently calculated lowest frequency; perturb angles and measure conserved H,C and maximum rotor energy. Test whether deviations remain bounded, not whether they converge. Real imperfections: anisotropic masses/traps breaking right symmetry, damping, extra bearing torque, finite sensor errors, unequal bridge springs outside this formula, nonplanar freely moving maps outside model. No claim of new fundamental physics or arithmetic relation. No RH or zeta input. This is an energy-momentum stability construction, not a literature-priority claim.

## Executed certificate

Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pz129.py, exit 0. 6 predicted lowest eigensystems (flat, power, random profiles x two bridge signs); 600 independently sampled angle eigensystems, 18 autonomous DOP853 integrations over t=0..50 (1001 samples), angle perturbations 0,.025,.1 rad. All programmed assertions passed. Negative-map predicted angles degrees flat (0,120,-120), power (0,122.10218685,-120.40702686), random (0,119.20984295,-120.97558920). Positive map all zero. Lowest squared frequencies negative map 1.5669697220,1.5622519193,1.6366733217; positive map 1,1,1.0685158531. Largest sampled total-energy range 1.91320404e-9, charge range 1.85084814e-9. Unperturbed relative angle deviations <=8.44e-15 rad. At .1 rad initial perturbation negative map maximum sampled relative deviations .1000000,.16205397,.16586354 rad, maximum rotor kinetic energies .0010628054,.0008139485,.0008016741; initial conserved excesses .0017393133,.0014545448,.0016960701. Positive map corresponding maxima .1,.11386869,.11047937 rad. Matched sign comparisons share stiffness profile, but different lowest eigenvectors and conserved charge due frequency; no claim of matched entire initial state. Energy initially 1 in exact orbit; perturbed energies slightly larger. Selected e=.8, J=.7, seed 129; random profiles moderate, not universal. Sampled excursions not rigorously certified trajectory maxima; exact set stability is analytical, not inferred from integration. No independent CI, laboratory, or exhaustive prior-history verification. No standalone arithmetic advance; signed tail estimate remains unpaid.

Executed code:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(129)
I=np.eye(4); R=np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]])
def L(q):
 a,b,c,d=q;return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
U=L([0,1,0,0]);V=L([0,0,1,0]);E=np.eye(16);RR=np.kron(np.eye(4),R)
def build(t,k,b,e,sgn):
 K=np.diag(np.repeat(b,4));P=[]
 for i,a in enumerate(t):
  Q=np.cos(a)*U+np.sin(a)*V;Qp=-np.sin(a)*U+np.cos(a)*V
  D=E[:4]-Q@E[4*(i+1):4*(i+2)];Dp=-Qp@E[4*(i+1):4*(i+2)]
  K+=k[i]*D.T@D;P.append(k[i]*(Dp.T@D+D.T@Dp))
 for i in range(1,4):
  for j in range(i+1,4):
   D=E[4*i:4*i+4]-sgn*E[4*j:4*j+4];K+=e*D.T@D
 return K,np.array(P)
def pred(k,b,e,sgn):
 d=b[1:]+k+2*e;d0=b[0]+k.sum();m=d+sgn*e
 if sgn==-1:
  lam=brentq(lambda l:d0-l-np.sum(k*k/(m-l)),0,min(m)-1e-10)
  w=k/(m-lam);assert 2*max(w)<sum(w)
  a=np.arccos((w[2]**2-w[0]**2-w[1]**2)/(2*w[0]*w[1]));z=w[0]+w[1]*np.exp(1j*a)
  t=np.array([0.,a,np.angle(-z)])
 else:
  B=np.diag(m)-e*np.ones((3,3));hi=np.linalg.eigvalsh(B)[0]
  lam=brentq(lambda l:d0-l-k@np.linalg.solve(B-l*np.eye(3),k),0,hi-1e-10);t=np.zeros(3)
 return lam,t
for name,k,b in [('flat',np.ones(3),np.ones(4)),('power',(1+np.arange(3))**(-.2),np.ones(4)),('random',rng.uniform(.85,1.15,3),rng.uniform(.9,1.1,4))]:
 for sgn in [-1,1]:
  e=.8;lam,t=pred(k,b,e,sgn);K,P=build(t,k,b,e,sgn);l,Q=np.linalg.eigh(K);assert abs(l[0]-lam)<1e-10;assert np.max(abs(l[:4]-lam))<1e-10
  a=Q[:,0]/np.sqrt(lam);omega=np.sqrt(lam);v=omega*RR@a;assert max(abs(np.einsum('i,kij,j->k',a,P,a)))<1e-10
  min_margin=1e9
  for _ in range(100):
   K0,_=build(rng.uniform(-np.pi,np.pi,3),k,b,e,sgn);margin=np.linalg.eigvalsh(K0)[0]-lam;min_margin=min(min_margin,margin);assert margin>-1e-10
  print(name,sgn,'lam',lam,'angles',np.degrees(t),'min random margin',min_margin)
  for eps in [0.,.025,.1]:
   J=np.ones(3)*.7;z0=np.r_[a,v,t+eps*np.array([0,1,-1]),np.zeros(3)]
   def rhs(_,z):
    x,y,th,p=z[:16],z[16:32],z[32:35],z[35:];K,P=build(th,k,b,e,sgn)
    return np.r_[y,-K@x,p/J,-.5*np.einsum('i,kij,j->k',x,P,x)]
   sol=solve_ivp(rhs,(0,50),z0,t_eval=np.linspace(0,50,1001),rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
   hs=[];cs=[];rel=[];rke=[];amin=[]
   for z in sol.y.T:
    x,y,th,p=z[:16],z[16:32],z[32:35],z[35:];K,_=build(th,k,b,e,sgn);hs.append(.5*(y@y+x@K@x+sum(p*p/J)));cs.append(y@(RR@x));rel.append(np.max(np.abs(np.angle(np.exp(1j*((th-th[0])-(t-t[0])))))));rke.append(sum(p*p/J)/2);amin.append(np.linalg.norm(x[:4]))
   dh=np.ptp(hs);dc=np.ptp(cs);assert dh<1e-7 and dc<1e-7
   excess=hs[0]-omega*cs[0];assert excess>=-1e-12
   if eps==0:assert max(rel)<1e-7
   print(' eps',eps,'excess',excess,'max_rel_rad',max(rel),'max_rotor_KE',max(rke),'energy_range',dh,'charge_range',dc,'min_center',min(amin))
~~~

RESUME HERE: Manager independently audit the energy-charge proof and triangle criterion. This gives stable geometric relative equilibria, but selected sign frustration and independently selected parameters do not generate prime-log frequencies. Next distinct step: investigate whether autonomous mode coupling can transfer or redistribute the conserved right-rotation charge between multiple local frustrated clusters and destroy individual locking while preserving total charge; compare exact isolated-cluster controls and independently specified bridge. No notification recommended absent broader discovery. Previous research and schedules preserved.
