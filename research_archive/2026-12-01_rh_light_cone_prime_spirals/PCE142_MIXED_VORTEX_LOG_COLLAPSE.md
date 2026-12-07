# PCE142 — mixed circulation generates an exact logarithmic chirp, not a universal frequency
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact ideal equations and executed finite-time tests. P1/G1 OPEN. Manager audit requested; no routine notification.

Preflight: root AGENTS, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI summary d7a5b468 (22:42:49Z PASS for unrelated ed4290a), BOARD d120d99b (M148), CONE_ENERGY 66f5f61a, LOG_TIME 59aeeff7, OBLIGATIONS b65d8f8e, PRIME_GEOMETRY c633efb8 and URT_SPIRALS bf50a2e6; prior PCE141 commit 6880ca5ae9e86f0506293a3769e5b81f67feaff3. Reviewed relevant portions and keyword matches, not exhaustive historical archive or registry. M148 gravitational marginal escape, manager earlier like-signed three vortices, PG earlier neutral dipole scattering and GP controls, and threshold lane's periodic/bounded vortex stability are distinct from mixed-sign self-similar collapse and exact smooth-core lower cutoff considered here. Current recovered conversation supplies arithmetic cone, prime energy and signed interference definitions; not used as physical inputs. No prior full transcript or independent laboratory data recovered. No novelty claim for classical point-vortex collapse or model-specific regularization.

## Exact equations and conserved signed energy
Consider planar incompressible point vortices with circulation unit kappa [length²/time], position r=ell z, dimensionless time tau=kappa t/(2pi ell²), circulations q_i kappa. Independent native model dz_i/dtau=i sum_{j!=i} q_j (z_i-z_j)/|z_i-z_j|² in complex coordinates. The conserved dimensionless interaction energy H=-sum_{i<j} q_i q_j log r_ij (here r_ij=|z_i-z_j|), center moment C=sum q_i z_i and signed squared-distance moment L=sum_{i<j}q_i q_j r_ij² follow from Hamiltonian structure and translation/rotation symmetry; explicitly dL=0 since L=Q sum q_i|z_i|²-|C|², Q=sum q_i, and pair terms in dC and d sum q_i|z_i|² cancel. Energy is signed and defined relative to arbitrary reference length, not positive field energy. Under a uniform dilation by lambda, H shifts by -A log lambda with A=sum_{i<j}q_i q_j. Therefore any genuinely shrinking or expanding fixed-shape orbit requires A=0 by energy conservation and L=0 by the signed moment. In a nonzero neutral circulation collection A=-sum q_i²/2<0, so exact fixed-shape nonconstant scaling is impossible, though subset collisions and non-self-similar dynamics are not excluded.

For three nonzero integer circulations of mixed signs choose a,b,-c with positive integer a,b,c; A=ab-c(a+b)=0 requires c=ab/(a+b). The smallest total absolute charge possible is five: if a=1 then c<1; similarly b=1; a,b>=2 gives c>=1 and (2,2,-1) realizes equality. This is a conditional integer-circulation compatibility, not an emergence of circulation quantization or primes. Doubly quantized vortices may split in real superfluids; an ideal classical circulation ratio 2:2:-1 need not be quantized.

Choose q=(2,2,-1), initial positive vortex separation one, z1=-1/2, z2=1/2, z3=a+ib, a>0, b=sqrt(3/4-a²)>0. Subtract C/Q to fix center without changing distances. Set s=|z2-z1|²; initially r13²=1+a, r23²=1-a. L=0 forces r13²+r23²=2s; energy conservation gives r13² r23²/s²=1-a². Hence r13²/s=1+a and r23²/s=1-a throughout regular evolution by continuity; the triangle is nondegenerate and orientation fixed until collapse. Reconstruct z3 relative to pair midpoint as sqrt(s)(a+ib) rotated through the pair angle theta. Direct substitution in relative equation yields
s'=-c0, theta'=w0/s,
c0=4ab/(1-a²), w0=(3-2a²)/(1-a²).
Thus s=1-c0 tau, theta-theta0=-(w0/c0) log(1-c0 tau). This is independently generated half-power contraction of length and an exact logarithmic spiral in physical remaining time, with no arithmetic or imposed time reparametrization in the equations. Dimensionless log-frequency w0/c0=(3-2a²)/(4a sqrt(3/4-a²)) varies continuously with initial shape, diverging at both ends of a in (0,sqrt(3/4)). The successive equal-angle remaining-time ratio exp(-2pi c0/w0) is likewise not universal. All circulations held fixed. The half exponent follows Biot–Savart homogeneity and does not select critical-line neutrality or an RH spectrum. The collapse set requires L=0 and A=0, not generic initial data. No stability claim.

## Exact regularized core cutoff
Replace velocity kernel by 1/(r²+e²), e>0, an assumed conservative smooth-core surrogate, not an exact GP or Navier–Stokes reduction. H_e=-1/2 sum q_i q_j log(r_ij²+e²), C and L remain conserved by central pair Hamiltonian. For same initial shape, H_e=log(1-d²), d=a/(1+e²). Let r13²=s+v, r23²=s-v; from L=0 and H_e conservation, v=d(s+e²)>0. Geometry gives normalized third-vertex horizontal coordinate v/s and squared height 3/4-(v/s)². Nonnegative squared height therefore yields exact
s >= e² d/(sqrt(3/4)-d).
At equality the third vortex is collinear; numerical tests show a turning point there, not a theorem of turning for every regularization or arbitrary preparation. Bound scales with core area and shape; at fixed initial a the leading e² coefficient is a/(sqrt(3/4)-a). This gives a falsifiable cutoff length measurement independently of spiral angle. Smoothing is a control, not a claim of a material law. A power-law radial Hamiltonian H_p=sum q_i q_j r_ij^(-p)/p, p>0, yields kernel s^(-1-p/2) for squared distance s; its nonzero energy forbids constant-shape dilation because H_p scales as lambda^(-p). For tested starting shapes H_p nonzero by strict convexity of x^(-p/2) (weights 4,-2,-2). Compare to a logarithmic kernel in independently calibrated media; the power-law here is a synthetic physical control.

## Executed receipt
Local container /tmp/pce142.py NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. Thirty trajectories, two tolerances 1e-9 and 1e-11; at each tolerance six singular logarithmic cases (three fixed shapes .2,.45,.7 and three random shapes seed 142), six smoothed cases (three shapes times e=.08,.16), three power controls p=.5. 4001 dense-output measurements per run. Singular runs stop at s=.03; no numerical approach to collision beyond that. Fine log-frequency values for fixed shapes 4.3317530524,1.9483761077,1.4148378321; random shapes .23114503,.27374557,.54391553 yield 3.7492334880,3.1679973399,1.6425506894. Across both resolutions max absolute separation discrepancy 1.362e-10, phase discrepancy 4.656e-9. Smooth-core observed squared-distance minima at e=.08/.16 respectively: shape .2 -> .00190599027/.00743981644, .45 -> .00683173223/.02628962920, .7 -> .02611230520/.09522006495. Predicted minima .00190598728/.00743974474, .00683163862/.02628962632, .02611210061/.09522005215; max relative difference below 1.4e-5. Sampled minima are slightly high because of finite time sampling. Power-law max normalized shape-coordinate changes .07004086,.14813543,.19631045; these were measured, not separately asserted. Max sampled absolute invariant discrepancy 9.6543433e-8 (coarse smoothed H); fine max 9.587e-10. All programmed assertions passed. Independent observable: measure core separations and unwrapped pair orientation versus remaining time inferred from independently calibrated circulation and initial geometry, compare sqrt time and shape-dependent chirp slope; vary shape at fixed circulation and independently calibrated core, compare lower cutoff. No physical laboratory, independent solver, certified errors or fresh CI; initial geometry chosen exactly on special signed-moment surface, random shapes still on it, one seed, ideal inviscid point particles, no core splitting or compressibility, no claim actual finite-core fluid follows smoothing. No fit to primes/zeta. No independent arithmetic spectrum generated. No substantial new fundamental discovery.

## Replay (executed)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(142)
q=np.array([2.,2.,-1.]);pairs=[(0,1),(0,2),(1,2)]
def initial(a):
 b=np.sqrt(.75-a*a);z=np.array([-.5+0j,.5+0j,a+1j*b]);return z-np.dot(q,z)/sum(q)
def dist(z):return np.array([abs(z[i]-z[j])**2 for i,j in pairs])
def run(a,eps,p,tol):
 z0=initial(a);b=np.sqrt(.75-a*a);c=4*a*b/(1-a*a);w=(3-2*a*a)/(1-a*a)
 def rhs(t,z):
  d=z[:,None]-z[None,:];s=abs(d)**2;np.fill_diagonal(s,np.inf);return 1j*((d/(s+eps**2)**(1+p/2))@q)
 def H(z):
  s=dist(z)+eps**2;weights=np.array([4.,-2.,-2.]);return -np.dot(weights,np.log(s))/2 if p==0 else np.dot(weights,s**(-p/2))/p
 h0=H(z0);tend=.97/c if eps==0 else 1.4/c
 def event(t,z):return dist(z)[0]-.03
 event.terminal=True;event.direction=-1
 sol=solve_ivp(rhs,[0,tend],z0,rtol=tol,atol=tol*.01,method='DOP853',max_step=.005,dense_output=True,events=event if eps==0 else None);assert sol.success
 t=np.linspace(0,sol.t[-1],4001);z=sol.sol(t).T;s=np.array([dist(zz) for zz in z]);phi=np.unwrap(np.angle(z[:,1]-z[:,0]));errH=max(abs(H(zz)-h0) for zz in z);errI=max(abs(s@np.array([4.,-2.,-2.])));errC=max(abs(z@q));assert max(errH,errI,errC)<2e-6,(a,eps,p,errH,errI,errC)
 if p==0 and eps==0:
  ss=1-c*t;ph=-w/c*np.log(ss);se=max(abs(s[:,0]-ss));pe=max(abs(phi-ph));assert max(se,pe)<1e-6
  slope=np.polyfit(-np.log(s[:,0]),phi,1)[0];assert abs(slope-w/c)<1e-6
  out=[se,pe,slope,w/c]
 elif p==0:
  d=a/(1+eps**2);m=eps**2*d/(np.sqrt(.75)-d);ix=np.argmin(s[:,0]);assert 0<ix<len(t)-1,(a,eps,ix,m,s[ix,0]);assert abs(s[ix,0]/m-1)<.025,(a,eps,m,s[ix,0]);out=[s[ix,0],m,t[ix],phi[ix]]
 else:
  shape=s[:,1]/s[:,0];out=[s[-1,0],max(abs(shape-shape[0])),phi[-1],t[-1]]
 print(a,eps,p,tol,errH,errI,errC,out,flush=True);return max(errH,errI,errC)
A=[.2,.45,.7,*rng.uniform(.22,.72,3)]
errors=[]
for tol in [1e-9,1e-11]:
 for a in A:errors.append(run(a,0,0,tol))
 for a in [.2,.45,.7]:
  for eps in [.08,.16]:errors.append(run(a,eps,0,tol))
 for a in [.2,.45,.7]:errors.append(run(a,0,.5,tol))
print('runs',len(errors),'max invariant error',max(errors))
~~~

RESUME HERE: ask manager to independently audit signed-moment geometry, phase slope and smooth-core bound. Conventional mixed-vortex collapse produces a nonstationary logarithmic clock but its rate is continuously selectable and core-limited. Next distinct step if not overlapping manager M148 longitudinal task: derive exact nonzero-L mixed-vortex closest-approach bound using conserved product of distances and signed sum, then test both signs of L at fixed circulations and compare with core cutoff, only if it yields a distinct measurable phase-window prediction. No changes to old project, gates, board, other specialist files, workflows or schedules.