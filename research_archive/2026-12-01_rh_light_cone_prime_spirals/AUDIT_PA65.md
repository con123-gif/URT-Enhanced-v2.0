# PA65 — Local causal scale-field obstruction and pressure identification test
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for restricted model, P1/G1 OPEN. No claim of literature priority, fundamental law or arithmetic generation.

Preflight: read root AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, BOARD M65 db127a7e, CERTIFICATION 8fd1470e, OBLIGATIONS afcedd64, previous PA64 and PSI20 in SPIRAL_INTERACTIONS 63cdcb79. Root CI summary a8f46b63 records unrelated PASS 2026-12-04 11:29:50Z run 47322437332, not this certificate. Personal context recovered M65, PSI19/20, PSI46, earlier cone/spiral work and AS70. PSI20 already tested a finite radial-spring lattice with independent radii and found asymptotic relative-radius convergence; do not present localizing radii as novel. Here the distinct contribution is a continuum exact homogeneous-manifold obstruction for a single real field, a local-versus-global causal comparison and a pressure-mixture discriminator. Historical/auxiliary retrieval not exhaustive. M65's continuum asymptotic detailed audit assigned to Certification; no duplicate spectral sweep. I61 previously accepted in PA62/64; PA64 finite-calibration result unchanged. Old files, gates, workflows and schedules untouched.

## 1. Minimal finite-speed completion of M65
Use dimensionless reference coordinates and time as M65; on a connected periodic 2D square of area A, replace the globally constrained R(t) by a positive local scalar R(x,t). Assume constant positive local inertia density i and scale-wave speed u. The autonomous local action density is
 L = [i R_t^2-i u^2 |grad R|^2+R^2 phi_t^2-c^2 |grad phi|^2]/2.
Canonical P=i R_t, p=R^2 phi_t. The Hamiltonian density is
 h = [P^2/i+i u^2 |grad R|^2+p^2/R^2+c^2 |grad phi|^2]/2.
Euler-Lagrange equations R_tt-u^2 Lap R=p^2/(i R^3), p_t=c^2 Lap phi, phi_t=p/R^2. Smooth solutions for R>0 have principal wave speeds u and c/R; local energy equation h_t=div(i u^2 R_t grad R+c^2 phi_t grad phi). This is a local effective scalar scale field, NOT Cartesian elasticity or a Lorentz-covariant vacuum. Integral H is conserved on the torus. Restricting the action to homogeneous R reproduces M65 with I=i A. But restricting an action and proving that its homogeneous submanifold is invariant are different operations.

Theorem (exact obstruction): for a smooth real single scalar phi on a connected torus, any solution with R(x,t)=G(t)>0 on a time interval has only the spatial zero mode of phi throughout that interval. Indeed i G_tt=G phi_t(x,t)^2 is independent of x. At each fixed t continuity and connectedness imply phi_t spatially constant (including the case where its square vanishes). Therefore p_t is spatially constant; c^2 Lap phi=p_t has zero spatial integral, so Lap phi=0 and phi is spatially constant. Conversely spatially constant preparations preserve uniform R. This proves the exact global M65 truncation is not a consistent invariant sector for its nonzero-k real scalar wave data in this minimal local completion. It does NOT exclude asymptotic relative synchronization as in PSI20, complex/multifield uniform stress, other constitutive couplings, or approximate homogeneous scale in finite devices.

For an initially uniform R=1, R_t=v0, phi=0, p=p0(x), direct Taylor expansion in L2 gives std_x R(t) = t^2 std_x(p0^2)/(2i)+O(t^3) when variance nonzero; independent of any finite u. Mean R acceleration initially equals global acceleration <p0^2>/i. Thus average agreement is insufficient evidence of local realization.

Causal discriminator: compare localized smooth compact p0 with p0=0 at equal R,R_t,phi. For R>0 smooth solutions, standard finite domain of dependence of the hyperbolic equations gives R=1+v0 t in regions outside the future cone of initial support (speed max(u,c/min R) on the comparison interval). In 2D the retarded wave kernel is nonnegative, so with R0=1,R_t0=v0>0 and source p^2/(iR^3)>=0, R>=1+v0 t while smooth (periodic kernel is sum of positive Euclidean kernels); thus max(u,c) suffices. Global M65 instead predicts G_tt(0)=integral p0^2/I>0 everywhere. Compare equal-energy uniform and localized preparations; only the latter has a remote no-response window. The global prediction is inconsistent with a causal, spatially local realization of that exact variable as a local scale observable. A nonlocal collective average is a different observable and not ruled out.

Inertia scaling: even for a local scalar scale field i independent of domain size, I=i A diverges as L^2 on a square of linear size L. A localized pulse with fixed total E can increase homogeneous v^2 by at most 2E/(i A), not a finite nonzero amount as L tends to infinity. If R is instead an actual affine dilation of a two-dimensional material with fixed reference surface mass density rho0 and position R x, kinetic energy is v^2/2 times I_aff=integral rho0 |x|^2 dx; on a centered square I_aff=rho0 L^4/6. This grows faster. Fixed initial affine v0 also gives edge speeds growing with L, so a fixed material speed bound requires v0=O(1/L). This is a separate mechanical kinematic observation; do not conflate scalar i with affine inertia. Maintaining finite I for an infinite domain requires a nonuniform integrable inertia density, vanishing density in the limit, external actuator or a nonlocal constraint, none established by M65. No universal finite-energy obstruction to local expansion of arbitrary matter is claimed.

## 2. M65 energy is not M64 positive frozen pressure mixture
M65 gives E'(z)=-integral |y|^2 (z=log G). For zero initial momentum and finite band nonzero displacement with nonzero field energy, y(0)=0 and y'(0)=-c^2 k^2 q0/v0. Hence E'(0)=E''(0)=0, E'''(0)=-2 c^4/v0^2 integral k^4 |q0|^2<0. In particular E''(z)<0 for sufficiently small positive z. The positive M64 pressure-reservoir Laplace transform L(z)=integral exp(-alpha z)dB(alpha), alpha in (0,1], has L'(0)<0 and L''(z)>0 for any nonzero B; adding a constant zero exponent cannot remove this contradiction. Thus no positive constant B identifies the entire M65 release energy history (even up to positive scaling or additive constant) with M64's stored energy. This exact counterexample does not exclude a late-time approximate effective pressure distribution or another observable. Also in the local model field energy derivative in laboratory time is -integral R R_t phi_t^2, not guaranteed nonpositive merely by total energy conservation, since local R_t need not be positive. M65 mode decay is not automatically the same as a material pressure or a physical clock.

## 3. Executed reciprocal local/global wave experiment
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pa65.py. Five equal-energy initial momentum profiles: uniform, single Fourier mode, generic power-law, seeded random Fourier profile, smooth compact bump. Two finite scale speeds, two grids 32^2/64^2, local and projected global system integrated jointly (20 solver calls, 40 paired physical-model trajectories). Centered periodic nearest-neighbor spatial Laplacian, DOP853. Discrete Hamiltonian uses matching forward edge differences; no energy correction imposed. The lattice ODE does not have strict finite propagation support; exact continuum causal result above is analytical; numerical remote response is a small-error test, not proof of signal-front speed. All assertions passed first run. Max relative energy error 4.5774495305295204e-12; maximum absolute spatial refinement discrepancy of measured observables .0004275236640585156. For nonuniform data early std(R)/t^2 agrees with predicted coefficient to about .051% at t=.001. Uniform control local/global matched below 1e-10. Refined bump at t=.35: global excess R=.00407757294844, remote local excess magnitude <=6.11e-16 for either u=1 or 2; at t=.8 local scale standard deviation .04376885799 (u=1), .02437975434 (u=2). Initial equal energy per area .17; no arithmetic inputs. At time .8 global mean minus local mean for bump .00122245626 (u=1), .00107407141 (u=2), so testing just the mean can hide large spatial variance. A 2D finite-grid effective PDE test, not laboratory data, not a late-time soft-tail test, no independent CI or rigorous floating-point enclosure.

Exact executed code:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
L=2*np.pi; c=1.; v0=.5; rms=.3

def experiment(n,kind,u):
 h=L/n; x=(np.arange(n)-n//2)*h; X,Y=np.meshgrid(x,x,indexing='ij'); r2=X*X+Y*Y
 if kind=='uniform': p=np.ones_like(X)
 elif kind=='single': p=np.cos(X)
 elif kind=='power': p=sum(j**-1.5*np.cos(j*X+j*Y) for j in range(1,5))
 elif kind=='random':
  rng=np.random.default_rng(651204);p=sum(rng.normal()*np.cos(a*X+b*Y+rng.uniform(0,2*np.pi)) for a,b in [(1,0),(0,1),(2,1),(1,3),(3,2),(2,-1)])
 elif kind=='bump':
  p=np.zeros_like(X); sel=r2<.8**2;p[sel]=np.exp(-1/(1-r2[sel]/.8**2))
 p*=rms/np.sqrt(np.mean(p*p)); sz=n*n
 def lap(a):return sum(np.roll(a,s,axis=ax)-a for ax in (0,1) for s in (-1,1))/h**2
 def grad2(a):return sum(np.mean(((np.roll(a,1,axis=ax)-a)/h)**2) for ax in (0,1))
 def unpack(w):return w[:6*sz].reshape(6,n,n),w[-2],w[-1]
 def rhs(t,w):
  (R,P,q,p,Q,B),G,V=unpack(w)
  return np.r_[np.array([P,u*u*lap(R)+p*p/R**3,p/R**2,c*c*lap(q),B/G**2,c*c*lap(Q)]).ravel(),V,np.mean(B*B)/G**3]
 w=np.r_[np.array([np.ones_like(X),v0*np.ones_like(X),np.zeros_like(X),p,np.zeros_like(X),p]).ravel(),1.,v0]
 times=[0,.001,.002,.01,.1,.35,.8]; sol=solve_ivp(rhs,[0,times[-1]],w,t_eval=times,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.25*h/max(1,u));assert sol.success
 E0=.5*(v0*v0+rms*rms); maxE=0.; data=[]
 for t,w in zip(times,sol.y.T):
  (R,P,q,pnow,Q,B),G,V=unpack(w)
  e=.5*(np.mean(P*P+(pnow/R)**2)+u*u*grad2(R)+c*c*grad2(q)); eg=.5*(V*V+np.mean((B/G)**2)+c*c*grad2(Q));maxE=max(maxE,abs(e/E0-1),abs(eg/E0-1));assert R.min()>0
  data.append([np.std(R),G-np.mean(R),G-1-v0*t,R[0,0]-1-v0*t])
 data=np.array(data); expected=.5*np.std(p*p); assert maxE<2e-8
 if kind=='uniform':assert np.max(abs(data[:,:2]))<1e-10
 else:
  assert abs(data[1,0]/(.001**2)/expected-1)<.005
  assert data[-1,0]>1e-4
 if kind=='bump':assert abs(data[5,3])<1e-7 and data[5,2]>1e-3
 print(n,kind,u,'Eerr',maxE,'early',data[1,0]/.001**2,'pred',expected,'final',data[-1].tolist(),'remote@.35',data[5,2:].tolist(),flush=True)
 return maxE,data
if __name__=='__main__':
 maxE=0.; maxRef=0.; count=0
 for kind in ['uniform','single','power','random','bump']:
  for u in [1.,2.]:
   a,A=experiment(32,kind,u);b,B=experiment(64,kind,u); count+=4;maxE=max(maxE,a,b);maxRef=max(maxRef,np.max(abs(A-B)))
   assert np.max(abs(A-B))<.015
 print('trajectories',count,'max energy rel',maxE,'max spatial refinement discrepancy',maxRef)
~~~

## Manager handoff / resume
M65 internally consistent as global Hamiltonian (energy and v equations directly checked), full soft-tail certification delegated; do not infer M64 pressure, locally causal scale or arithmetic selection. PA65 is a restricted no-go for exact uniform scale in one natural local completion and a finite-energy thermodynamic scaling qualification, not a no-go for local emergent approximate scale. The local constitutive action, momentum profiles and finite square were investigator-selected. A discriminating laboratory analogue would independently calibrate both wave speeds and local inertia, compare matched-energy localized and uniform pulses, record remote actuator displacement before the causal arrival time and spatial variance, not infer causality from average response. No physical medium identified. Next independent task: test whether two real quadratures or a local statistically homogeneous ensemble can make the stress exactly/approximately uniform without encoding arithmetic, and whether finite causal volume still cuts off the proposed soft tail; avoid duplicating manager's upcoming finite-domain calculation or PSI20. No substantial fundamental discovery or decisive broad falsification; checkpoint only.