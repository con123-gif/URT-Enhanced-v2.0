# P-G124 — Native radial kinetic metric and causal time-of-flight discriminator

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the radial characteristic theorem and finite linearized numerical experiment. P1/G1 OPEN. Manager handoff only.

Preflight: AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, live BOARD tail M124 and exact PG123 commit 506bd23b34a004f11e33169073ef043cc0e70e31 (blob b85f3b8097317751ef00d581a638a13bed826f35) retrieved. PG46 action and PG49/50 radial kinetic/scattering precedent recovered in PRIME_GEOMETRY.md (c633efb86fb11afc81cf054021b7eac90838d17e); PG97 (68481d2e0e8b0389994cc0327e13f2799e565c22) already derived the angular kinetic form and compact quadrupole instability, not this radial time-of-flight experiment. PG123's claimed missing kinetic metric is available in the earlier archive; do not use its dx-lumped stiffness eigenvalues as frequencies. Latest Cathedral CI summary 2026-12-06 22:10:03 UTC run 47705993598 at 1f004b1 passed its own checks, not this work. Full historical transcripts and all intermediate PG51–96 auxiliary files not exhaustively read; no novelty priority claim. No modifications to old queue, registry, gates, workflows, manager board or schedules.

## Exact action-derived physical discriminator

PG46 specifies Lorentz-invariant sigma field n, scalar a, J=exp(-2a), quartic F_{mu,nu} squared, F_{mu,nu}=n dot (partial_mu n cross partial_nu n). Use dimensionless r=r_phys/ell, tau=c t_phys/ell and x=log r, angular ansatz n=(sin f cos Ntheta,sin f sin Ntheta,cos f), with f=f(tau,r). Then F_{0r}=0, F_{0theta}=N sin(f) f_tau, F_{rtheta}=N sin(f) f_r. The exact radial kinetic energy divided by 2pi is
  (1/2) integral r[(J+lambda N^2 sin^2(f)/r^2) f_tau^2+a_tau^2] dr.
The same coefficient A=J+lambda N^2 sin^2(f)/r^2 multiplies f_r^2 in the static gradient energy. Positive scalar mass controls M(r) in the static energy do not alter this kinetic term. For stationary background the exact quadratic kinetic weight in x is W=diag(r^2 A,r^2). Since the background has zero velocity, variation of W with the perturbation enters only above quadratic order. PG123's static Hessian H is unchanged (apart from using a farther fixed outer wall for the experiment); the actual linearized equation is W q_tau,tau + K q=0. In r the leading coefficients for both fields are D=diag(r A,r) in BOTH kinetic and spatial gradient terms. Thus the principal symbol is D(-omega^2+k_r^2), determinant det(D)(k_r^2-omega^2)^2, and both radial characteristics have speed one, independent of winding, scalar mass profile and quartic strength (on regular annuli where D positive). In logarithmic radius dx/dtau=+/-exp(-x), not a constant.

Finite propagation proof on any compact smooth positive-radius annulus: rewrite the equation as D q_tt - (D q_r)_r + B q_r + C q=0 with bounded matrix coefficients B,C (derivative couplings from H are lower order). Use augmented local energy density e=(q_t^T D q_t+q_r^T D q_r+|q|^2)/2 and flux F=-q_t^T D q_r. Direct differentiation and the PDE yield e_t+F_r=q_t^T(-B q_r-Cq+q), bounded above by C_ann e since D uniformly positive. |F|<=e by Cauchy-Schwarz. Integrate on the shrinking backward unit-speed cone and apply Gronwall: zero initial data on its base imply zero at its tip. This proves a front cannot arrive before r_receiver-r_source_outer for purely outgoing paths on such an annulus. Does not prove every preparation has nonzero signal exactly at the front; detector thresholds, dispersion and polarization matter. Singular origin and global nonlinear well-posedness not asserted. Here the outward backward cones until first arrival lie entirely in positive-radius annuli.

This gives a distinct laboratory discriminator: same compact radial excitation at r=8..9, receivers at 12,16,24,32 in independently calibrated ell units. Front delay differences in tau predicted 4,8,8; a constant log-radius speed calibrated to first delay predicts 4, 4 log(24/16)/log(16/12)=5.638, 4 log(32/24)/log(16/12)=4. No fit to data; the log model calibration is an explicitly separate alternative. Restore physical delays ell/c times these values. Both massless and massive radial channels have same characteristic speed despite different phase/group dispersion. This excludes identifying log radial coordinate with a constant-speed causal time in this model, NOT all possible mappings T=log n or an RH-related physical mechanism.

## Executed numerical certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Ten independently solved stationary finite-annulus BVPs (each case recomputed) and 20 simultaneous-channel free-release trajectories, implicit midpoint, no drive after t=0. PG123 native/power/random mass profiles with seed 122, N=3, lambda=.7; background boundary 2R; perturbations fixed outer wall R, f fixed and a natural at inner r=exp(-9). Consistent FE mass, 4-point Gauss, log mesh inside r=2, uniform radial mesh outside. Unit kinetic norm for each compact velocity pulse in f or a, zero initial displacement; signal measured in same field. At R64, h=.05,.025,.0125 and dt=.02,.01,.005 for all three profiles, plus R96 coarse native. Window tau=36 ends before continuum wall return (indeed no pulse reaches R64 in window). Pulse shape (max(0,1-((r-8.5)/.5)^2))^4. Arrival threshold 1% of each same-channel absolute peak over the window; 0.1% and 5% thresholds also recorded in script. Not a certified continuum wavefront measurement. Largest relative energy deviation across runs 3.279e-13, consistency with midpoint ledger; conservation does not certify continuum phase accuracy.

Finest h=.0125 results, arrival times at r=12,16,24,32:
native f 3.175,7.175,15.180,23.185; a 3.160,7.155,15.155,23.150.
power f 3.175,7.175,15.180,23.185; a 3.150,7.150,15.145,23.135.
random f 3.180,7.175,15.180,23.185; a 3.160,7.155,15.155,23.155.
Maximum absolute error of the adjacent measured delays relative to (4,8,8) across both channels and all fine profiles .010. Maximum normalized numerical precursor before r-9-.15 was .100817 on coarse (power scalar at r32), .008999 on medium, .000549 on fine. These are nonzero numerical artifacts; no claim the implicit FE solver enforces exact causality. Coarse to medium maximum arrival shift across all three thresholds up to 1.59; the coarse low-threshold data are underresolved and cannot establish front arrival. Fixed-resolution R64/R96 native gave identical measured threshold times. Fine assertions for f delay error <.25 and normalized precursor <.003 all passed. No assertions of convergence at an infinitesimal detection threshold. Investigator-selected N, couplings, pulse, material profiles, seed, mesh and thresholds; not fitted. Finite model, linearized trajectories not nonlinear field solutions, no independent replay or laboratory validation or new CI. No arithmetic input or independently emerged logarithmic temporal spectrum. Ordinary causal radial propagation, not fundamental RH-related discovery.

## Reproduction

The following reproduces the local scripts in one file, including the medium/coarse and fine runs; consolidation not separately executed.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from numpy.polynomial.legendre import leggauss
N=3;lam=.7;lo=-9.
c,d=np.random.default_rng(122).uniform(-.3,.3,2)
def mass(x,k):
 z=np.logaddexp(0,2*x)
 return {'native':np.ones_like(x),'power':np.exp(.125*z),'random':np.exp(c*np.sin(z)+d*np.sin(2*z))}[k]
def core(k,R):
 hi=np.log(2*R)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);co=np.cos(f);K=lam*N*N/r2;A=e+K*s*s
  return np.array([v,(e*N*N*s*co+2*e*b*v+2*K*s*s*v-K*s*co*v*v)/A,b,r2*mass(x,k)*a-e*(v*v+N*N*s*s)])
 def bc(l,r):
  A=np.exp(-2*r[2])+lam*N*N*np.exp(-2*hi)*np.sin(r[0])**2
  return [l[0]-np.pi,l[3],A*r[1]+N*r[0],r[2]]
 x=np.linspace(lo,hi,700);u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 z=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=25000);assert z.success,z.message;return z
def assemble(z,k,R,h):
 x=np.r_[np.linspace(lo,np.log(2),int(np.ceil((np.log(2)-lo)/h))+1),np.log(np.linspace(2,R,round((R-2)/h)+1)[1:])];n=len(x)-1;dr=np.diff(x);t,w=leggauss(4);q=x[:-1,None]+dr[:,None]*(t+1)/2;f,v,a,b=z.sol(q.ravel()).reshape(4,n,4);e=np.exp(-2*a);r2=np.exp(2*q);K=lam*N*N/r2;s=np.sin(f);co=np.cos(f);C=np.cos(2*f);A=e+K*s*s
 H=np.zeros((n,4,4,4));H[:,:,0,0]=(K*v*v+e*N*N)*C;H[:,:,0,1]=H[:,:,1,0]=-2*e*N*N*s*co;H[:,:,1,1]=2*e*(v*v+N*N*s*s)+r2*mass(q,k);H[:,:,0,2]=H[:,:,2,0]=2*K*s*co*v;H[:,:,1,2]=H[:,:,2,1]=-2*e*v;H[:,:,2,2]=A;H[:,:,3,3]=1
 B=np.zeros((n,4,4,4));B[:,:,0,0]=B[:,:,1,1]=(1-t)/2;B[:,:,0,2]=B[:,:,1,3]=(1+t)/2;B[:,:,2,0]=B[:,:,3,1]=-1/dr[:,None];B[:,:,2,2]=B[:,:,3,3]=1/dr[:,None]
 W=np.zeros_like(H);W[:,:,0,0]=r2*A;W[:,:,1,1]=r2
 def mat(H):
  el=np.einsum('eqki,eqkl,eqlj,q,e->eij',B,H,B,w/2,dr);idx=2*np.arange(n)[:,None]+np.arange(4);D=2*(n+1)
  return coo_matrix((el.ravel(),(np.broadcast_to(idx[:,:,None],el.shape).ravel(),np.broadcast_to(idx[:,None,:],el.shape).ravel())),shape=(D,D)).tocsc()
 S=mat(H);M=mat(W);ids=np.setdiff1d(np.arange(2*(n+1)),[0,2*n,2*n+1]);return np.exp(x),S[ids,:][:,ids],M[ids,:][:,ids],ids
def run(k,R,h,dt):
 z=core(k,R);r,S,M,ids=assemble(z,k,R,h);p=np.maximum(0,1-((r-8.5)/.5)**2)**4
 V=np.zeros((len(r)*2,2));V[::2,0]=p;V[1::2,1]=p;V=V[ids];V/=np.sqrt(np.sum(V*(M@V),axis=0));U=np.zeros_like(V)
 A=splu(M+dt*dt/4*S);B=M-dt*dt/4*S
 recv=[12.,16.,24.,32.];ix=np.array([np.where(ids==2*np.argmin(abs(r-v)))[0][0] for v in recv]);hist=[];maxE=0.;T=36.
 for j in range(round(T/dt)):
  VN=A.solve(B@V-dt*(S@U));U+=dt*(VN+V)/2;V=VN
  hist.append(np.stack([U[ix],U[ix+1]],axis=1))
  if j%50==0:
   E=np.sum(V*(M@V)+U*(S@U),axis=0);maxE=max(maxE,np.max(abs(E-1)))
 H=np.array(hist);t=dt*np.arange(1,len(H)+1);arr=[];leak=[]
 for j,rr in enumerate(recv):
  a=[];l=[]
  for ch in range(2):
   y=abs(H[:,j,ch,ch]);pk=y.max();a.append([t[np.argmax(y>fr*pk)] for fr in [.001,.01,.05]])
   l.append(y[t<rr-9-.15].max()/pk)
  arr.append(a);leak.append(l)
 print(k,R,h,dt,'energy',maxE,'arrival',np.round(arr,4).tolist(),'prefront',np.round(leak,6).tolist(),flush=True)
 assert maxE<1e-7
 return np.array(arr),np.array(leak),H
rows={}
for k in ['native','power','random']:
 for h,dt in [(.05,.02),(.025,.01)]:
  a,l,H=run(k,64,h,dt);rows[k,h]=(a,l,H)
a,l,H=run('native',96,.05,.02)
print('domain max arrival shift',np.max(abs(a-rows['native',.05][0])),flush=True)
for k in ['native','power','random']:
 a=rows[k,.025][0];b=rows[k,.05][0];print('mesh',k,np.max(abs(a-b)),'travel delays f',np.diff(a[:,0,1]),'scalar',np.diff(a[:,1,1]),flush=True)
for k in ['native','power','random']:
 a,l,H=run(k,64,.0125,.005);print('fine delays',k,np.diff(a[:,0,1]),np.diff(a[:,1,1]));assert np.max(abs(np.diff(a[:,0,1])-[4,8,8]))<.25 and np.max(l)<.003
~~~

RESUME HERE: native radial inertia recovered, not an unknown metric. No arithmetic temporal scaling from radial fronts; do not repeat static stiffness or radial front sweeps. To meet manager's mixed-mode open-traction objective, next derive/test full angle-dependent principal symbol and directional group speed of homogeneous perturbations with no prescribed driving (quartic term can alter angular characteristics even when radial speeds agree). Check existing PG96 and PG97 before claiming new work; compare directional physical transport versus curvature-only/log-time claims. P1/G1 OPEN. No notification warranted.
