# PCE43 — autonomous centrifugal loading: collective threshold and relative spectral product
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped to finite conservative slider-rotor chains. Manager handoff; no BOARD edits. Preflight root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, BOARD 29a1ae6c (M44), CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, LOG_TIME 0e476ebd, PRIME_GEOMETRY 6c02dc71; PCE42 commit 07eae7d35736fe8f9d261bd03a46f0f5ac0c94c3 read in full. M44 assigns inertia-independent observable/exclusion; compact-mode selection reserved to manager. PCE42 required externally calibrated passive positive spring probes. Here loads arise from conserved angular momenta and have the opposite stiffness sign. Auxiliary historical records not exhaustive; no priority claim. No changes to old gates, workflows, queues or schedules; M44 reports a separate Cathedral CI PASS, not a certification of this work.

## Physical model and exact nonlinear stability boundary
N mechanically coupled signed radial sliders q_i with positive diagonal radial mass M, linear spring stiffness K=diag(a)+B^T diag(c) B, a_i,c_i>0, B nearest-neighbor difference on an open chain. Each slider is attached to an independently rotating flywheel with angular coordinate theta_i and total inertia I_i(q_i)=I0_i+m_i q_i^2, positive I0_i,m_i. Ideal radial rail allows either signed displacement through the axis, with no angular/radial cross term in the kinetic energy. Radial masses include the moving beads and any added slider inertia. Springs act on the signed radial generalized coordinates (e.g. ideal transmission); no dependence on angular orientations. This is an assumed physical mechanical realization, not a claim all rotating spring networks have this Hamiltonian.

H=p^T M^(-1)p/2+q^T K q/2+sum_i P_i^2/[2(I0_i+m_i q_i^2)].
Each cyclic angular momentum P_i is exactly conserved; the angles evolve at P_i/I_i(q_i). In physical units K is energy/length^2, I0 is mass*length^2, m is mass, P is angular momentum. Choose independent length and energy units and a mass unit (time=length*sqrt(mass/energy)), then the same dimensionless equations hold. The test takes I0_i=1, beta_i=m_i/I0_i and sets P_i^2=s*d_i*I0_i/beta_i; s>=0 is the common squared preparation scale, d_i>0 fixed by the relative prepared momenta and rotor geometry, NOT a fitted arithmetic spectrum. In general beta_i=m_i/I0_i and s*d_i=P_i^2*m_i/I0_i^2, of stiffness units. No zeta data, prime constants or golden angle.

Subtract H at q=p=0 at fixed P. Define D=diag(d_i). Exactly
V_s(q) = 1/2 q^T(K-sD)q + (s/2) sum_i d_i beta_i q_i^4/(1+beta_i q_i^2).
Proof by 1/(1+x)=1-x+x^2/(1+x). The full relative energy adds positive radial kinetic energy. For s>=0, K-sD positive semidefinite is necessary and sufficient for q=0 to be a global minimum; it is the UNIQUE minimum, including at criticality, because all d_i,beta_i>0 and the remainder is strictly positive for nonzero q if s>0. At s=0 K>0. If K-sD has a negative direction, sufficiently small displacement lowers energy. Potential is coercive (quadratic K minus bounded rotor-energy difference); global minima exist and are nonzero above threshold. At and below threshold the origin is Lyapunov stable on the fixed angular-momentum sector, modulo cyclic angles: continuity and a strict minimum give a positive energy barrier on any finite-radius sphere in (q,p). Above threshold reduced linearized equation M q''=-(K-sD)q has a positive real exponent, so the origin is dynamically unstable. This is stronger than a mere negative-energy direction for a general gyroscopic Hamiltonian because the cyclic reduction has ordinary positive kinetic mass and no gyroscopic cross term. No assertion about attraction or damping: H is conserved.

Let lambda_j be generalized eigenvalues K v=lambda D v. Then s_c=lambda_min(K,D)=1/lambda_max(D^(1/2) K^(-1) D^(1/2)), independent of radial masses, although dependent on material and conserved charges. At equality the quadratic soft mode is stabilized by a positive quartic energy; there is no earlier disconnected lower-energy branch. The smallest eigenvalue is simple for the connected tridiagonal chain (irreducible symmetric tridiagonal after D scaling). For Euclidean unit critical vector v, put delta=s-s_c. Lyapunov-Schmidt reduction of grad V=0 gives q=a v+w, w perpendicular to v, w=O(delta*a+a^3), odd in a by inversion symmetry. The scalar equation is
0=-delta*a*v^T D v + 2s_c*a^3 sum_i d_i beta_i v_i^4 + O(delta^2*a+delta*a^3+a^5).
The implicit function theorem for a^2 gives the two nonzero branches
a^2=delta*(v^T D v)/(2s_c sum_i d_i beta_i v_i^4)+O(delta^2).
They are strict local minima for small positive delta (Schur complement on stable perpendicular directions and positive scalar curvature). By coercivity uniformly near s_c, any global minimizer sequence as s decreases to s_c tends to zero, since at s_c only zero minimizes; hence near onset the two local branches are the only global minima. This does not prove uniqueness far above onset. The bifurcating amplitude depends on independently measured beta_i, not a universal value.

## Autonomous relative spectral measure and cooperative instability
Below threshold reduced radial squared frequencies are eigenvalues of M^(-1/2)(K-sD)M^(-1/2). Exclude cyclic neutral modes (theta directions); do not take product over zero frequencies. Exact relative observable against the same chain at P=0:
L(s)=sum_j log[omega_j(s)/omega_j(0)]=1/2 log det(I-s K^(-1/2) D K^(-1/2)) = 1/2 sum_j log(1-s/lambda_j).
The ratio is dimensionless, independent of radial masses, and is now generated by independently conserved momenta without imposing extra springs. It is still PREPARATION dependent: s and d_i are charges, no autonomous selection from generic initial data. For simple onset L(s)=(1/2)log(1-s/s_c)+O(1); this logarithmic singularity and coefficient occur for arbitrary such chains and do not imply the arithmetic critical line. The actual individual soft frequency has a mass-dependent coefficient. In the general multicharge case set k_i=P_i^2 m_i/I0_i^2 and X=K^(-1). For two charges with individual and combined loads stable:
L(12)-L(1)-L(2)=1/2 log[1-k1*k2*X12^2/((1-k1*X11)(1-k2*X22))]<=0.
Unlike passive PCE42, the determinant can vanish before either individual factor vanishes. Example K=[[2,-1],[-1,2]], X=K^(-1), k1=k2=1.2: each alone stable because k<1.5; together smallest curvature 1-1.2<0. The independently stable rotor preparations can therefore cause a collective mechanical bifurcation. This is a concrete discriminator of independent factor composition, and not Euler products. No conserved quantity here selects prime-log spacings. Ordinary centrifugal softening and geometric coupling suffice.

Physical test: calibrate static K, I0, m and radial masses; use measured angular momentum from speed and inertia at q=0, then release a weak radial perturbation with angular drives disengaged; track radial frequencies, growth and angular speed, and repeat with different radial masses (compensate rotor inertia separately). Compare collective threshold with the independently measured static compliance and single-rotor thresholds. Measure both q and theta to verify P conservation, not infer from the radial signal. Near threshold measure equilibrium branch amplitude versus independently prepared P; undamped trajectories need not settle there. Randomized and power-law material controls preserve the log singularity but change the threshold and coefficient. Limitations: ideal constraints, no friction, finite dimensions, independent cyclic rotors, material calibrations and small perturbations for spectroscopy. Laboratory validation and independent audit outstanding. No novel universal or RH-specific physical law established.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 9 native chain configurations (N=2,5,9; uniform, power-law, random), 108 stable relative spectrum comparisons (3 radial mass profiles, 4 loads each), 108 exact energy checks, 27 near-threshold branch computations, 18 full radial/angle integrations at sub/supercritical preparations, and two single-rotor stable versus joint unstable checks. All assertions passed. Max absolute log-product error 5.595524044110789e-13, max energy identity abs error 1.4210854715202004e-14, max relative branch-amplitude leading-order error 0.027275488462152886 (tolerance 5*relative distance to threshold; not exact branch prediction), max sampled relative energy drift 4.440892098500626e-16, max linear trajectory error relative to initial displacement 5.420217709002803e-07. Angular momentum is fixed by exact cyclic reduction, not independently integrated as a varying numerical variable. The eigenvalue thresholds ranged .6936877708933025 to 1.173795598650807; generalized spectral max/min ratios 2.881070659485289 to 5.682937703164642. Uniform threshold 1 follows from chosen unit foundation and unit charge stiffness, not from arithmetic. Numerical parameters and seed investigator-selected, no fit. Minimizer solver status not used as proof: gradient residual and positive Hessian explicitly asserted; global result analytic. No failed numerical assertion in the executed certificate. No CI acceptance claimed.

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
rng=np.random.default_rng(431203)
errprod=errenergy=errbranch=errdyn=errgrowth=0.;cases=branches=trajectories=0
for N in [2,5,9]:
 for kind in ['uniform','power','random']:
  j=np.arange(1,N+1,dtype=float)
  if kind=='uniform': a=np.ones(N); spring=np.ones(N-1); beta=np.ones(N);d=np.ones(N)
  elif kind=='power': a=j**.3;spring=j[:-1]**.4;beta=j**(-.2);d=j**.5
  else: a=rng.uniform(.6,1.4,N);spring=rng.uniform(.5,1.5,N-1);beta=rng.uniform(.5,1.5,N);d=rng.uniform(.5,1.5,N)
  B=np.diff(np.eye(N),axis=0);K=np.diag(a)+B.T@np.diag(spring)@B;D=np.diag(d)
  lam,V=eigh(K,D);sc=lam[0];v=V[:,0];v/=np.linalg.norm(v);v*=np.sign(v.sum());coef=(v@D@v)/(2*sc*np.sum(d*beta*v**4))
  def U(q,s): return .5*q@K@q-.5*s*np.sum(d*q*q/(1+beta*q*q))
  def grad(q,s): return K@q-s*d*q/(1+beta*q*q)**2
  def hess(q,s): return K-np.diag(s*d*(1-3*beta*q*q)/(1+beta*q*q)**3)
  for mtype in ['uniform','power','random']:
   M={'uniform':np.ones(N),'power':j**.6,'random':rng.uniform(.4,2,N)}[mtype];root=np.diag(M**(-.5));w0=eigh(root@K@root,eigvals_only=True)
   for frac in [.1,.5,.95,.999]:
    s=sc*frac;w=eigh(root@(K-s*D)@root,eigvals_only=True);assert w[0]>0
    L=.5*np.log(w/w0).sum();pred=.5*np.log1p(-s/lam).sum();errprod=max(errprod,abs(L-pred));assert abs(L-pred)<1e-9;cases+=1
    q=rng.normal(size=N);ex=.5*q@(K-s*D)@q+.5*s*np.sum(d*beta*q**4/(1+beta*q*q));errenergy=max(errenergy,abs(U(q,s)-ex));assert ex>=-1e-12 and abs(U(q,s)-ex)<1e-10
  for eps in [1e-2,1e-3,1e-4]:
   s=sc*(1+eps);pred=np.sqrt((s-sc)*coef);res=minimize(lambda q:U(q,s),pred*v,jac=lambda q:grad(q,s),hess=lambda q:hess(q,s),method='trust-exact',options={'gtol':1e-12});q=res.x
   assert np.linalg.norm(grad(q,s))<1e-9 and U(q,s)<0 and eigh(hess(q,s),eigvals_only=True)[0]>0
   e=abs(v@q/pred-1);errbranch=max(errbranch,e);assert e<5*eps;branches+=1
  # Full rotor angles evolve; their angular momenta are constants by cyclic symmetry.
  for frac in [.9,1.1]:
   s=sc*frac;M=j**.4;root=np.diag(M**(-.5));ev,Z=eigh(root@(K-s*D)@root);mode=root@Z[:,0];mode/=np.linalg.norm(mode);q0=1e-6*mode;P=np.sqrt(s*d/beta);I0=np.ones(N);theta=np.zeros(N);p0=np.zeros(N)
   def rhs(t,y):
    q,p,th=y.reshape(3,N);return np.r_[p/M,-grad(q,s),P/(I0+beta*q*q)]
   def E(y):
    q,p,th=y.reshape(3,N);return .5*np.sum(p*p/M)+.5*q@K@q+.5*np.sum(P*P/(I0+beta*q*q))
   rate=np.sqrt(abs(ev[0]));T=3/rate;y0=np.r_[q0,p0,theta];sol=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,T,101));assert sol.success
   drift=max(abs(E(y)/E(y0)-1) for y in sol.y.T);errdyn=max(errdyn,drift);assert drift<1e-10
   pred=q0*(np.cosh(3) if frac>1 else np.cos(3));er=np.linalg.norm(sol.y[:N,-1]-pred)/np.linalg.norm(q0);errgrowth=max(errgrowth,er);assert er<1e-6;trajectories+=1
  print(N,kind,'threshold',sc,'branch coefficient',coef,'spectral threshold ratio',lam[-1]/sc)
K=np.array([[2.,-1.],[-1.,2.]]);s=1.2
assert all(eigh(K-np.diag(x),eigvals_only=True)[0]>0 for x in [[s,0],[0,s]])
assert eigh(K-s*np.eye(2),eigvals_only=True)[0]<0
print('cases',cases,'branches',branches,'trajectories',trajectories,'errors',errprod,errenergy,errbranch,errdyn,errgrowth)
~~~

RESUME HERE: PCE42 passive probe limitation partly overcome: a conserved-charge-generated log spectral measure exists, but individual charges are independently prepared; topology/material tune it. P1/G1 OPEN. Next test whether *exchangeable* conserved total angular momentum, rather than separately fixed charges, generates robust collective selection; distinguish actual Hamiltonian exchange from constrained minimization, and check manager/other lanes first. No further generic fixed-charge sweeps. Manager audit requested. No user notification warranted.
