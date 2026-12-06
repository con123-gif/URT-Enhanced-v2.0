# PSI96 — reciprocal dynamical strain: sideband filtering and cubic backreaction
2026-12-06. THEOREM (specified finite coupled-mode Hamiltonian, finite-time susceptibility) / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. Continuation of PSI95 (4bea2d1b6932abb759c9d6bf6b40b7b2366ebbec; exact patch read) and PSI94 (2e844566f8397885708d1d97988c07cc65a9d0e9, via PSI95). Read AGENTS, opening excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SPIRAL_INTERACTIONS, board through M108 (many-channel escape handoff), CI summary 2026-12-06 06:14:34 UTC PASS at b26431c (not a check of this work). Recovered historical conversation excerpts: golden single spiral gauge removable; prime resonator amplitudes prescribed; earlier reciprocal models reported material-dependent spectra. Original historical scripts not recovered or executed; no priority claim. Separate project, no change to gates, workflows, shared board or schedule.

## Reciprocal model and exact finite-time response
Replace frozen strain by canonical mechanical variables f,p and a wave action amplitude a. This is a new, explicitly chosen coupled-mode Hamiltonian, NOT the exact second-order mechanical radiation operator of PSI95. Use dimensionless time and energy (one hopping-frequency unit and one reference wave action). H=a* A a + g sum_j (Gf)_j |a_(2j-1)|² + p^T p/(2M)+f^T K f/2, with real symmetric bipartite A, K=G^T diag(J_j)G>0, fixed endpoints and G the segment gradient. Root chain 2s-1 sites, nearest-neighbor hopping b=.5, independent finite leads on each even site with link .3 and lead hopping 1. A acts on all root and lead amplitudes; D supported on odd root sites with alternating signs and equal modulus 1/sqrt(s), hence AD=0. The equations are i adot=Aa+g diag_odd(Gf)a, fdot=p/M, pdot=-Kf-g G^T |a_odd|². They conserve H and a*a exactly in continuous time by Hamiltonian structure and phase invariance. A positive carrier term omega_c a*a may be added (removable common phase); H bounded below on fixed action by completing the elastic square and bounding a*A a, not claimed globally positive for unbounded action. Coupled-mode approximation would require an independently calibrated carrier, small bandwidth and frequency shift; no lab realization asserted.

Launch a=D, f=f0 a unit eigenvector of K with eigenvalue k, p=0. At g=0, f=f0 cos(Omega t), Omega=sqrt(k/M); frozen control uses Omega=0 by holding f fixed. Define v=diag_odd(Gf0)D. Since sum of strain is zero, D*v=0. For each fixed finite t smooth parameter dependence gives a=D+g a1+O(g²), where a1=-i exp(-iAt)[F_t(A+Omega I)+F_t(A-Omega I)]v/2, F_t(x)=integral_0^t exp(ixu)du with F_t(0)=t. For a normalized A eigenvector u_l of eigenvalue lambda_l the signed sideband amplitudes add before squaring: |u_l*v|² |F_t(lambda_l+Omega)+F_t(lambda_l-Omega)|²/4, including the real cross term. This yields the leading bright action and lead action by squared norm of a1 and its lead projection, respectively. For Omega>||A||, ||a1||<=2||v||/(Omega-||A||), uniformly in t for this first derivative only. No assertion of uniform nonlinear perturbation error at long times. Thus a static strain covariance does not determine actual dynamic radiation: inertia can change the leading transfer while leaving initial elastic energy and displacement fixed. The filtering is conventional sideband physics; the above-band suppression is not proof of permanent trapping.

## Exact order of reciprocal force
Let S be the diagonal bipartition signs with S D=D and S A S=-A. Because v is real and on the same sublattice as D, the first-order response satisfies S conjugate(a1)=-a1 (from the integral, or the linear equation). In particular a1 on odd root sites is purely imaginary, so |a_odd|²=1/s+O(g²) at each fixed time. Since G^T 1=0, the reciprocal force is O(g³), not O(g²). At fixed time and fixed M,K the actual elastic coordinates differ from their free solution by O(g³) via the forced oscillator integral. This is a finite-time result, not a uniform-in-size or large-time result. The auxiliary mechanical energy change may be smaller than this coordinate difference; the present small changes are not resolved against absolute numerical energy drift at all parameters. Bright/lead action is not total mechanical energy, and finite leads are closed with possible recurrences.

## Executed physical-model test
Local container NumPy/SciPy, seed 9601, s=4, 3 leads of length 128, 391 wave degrees of freedom, initial unit action and strain displacement norm one, g=.001, t=40. Four stiffness profiles (uniform, golden binary, smooth quadratic and random); same strain eigenvector and stored energy per profile, changing M to realize Omega=.2,1,4, plus frozen control. These are deliberately selected probe frequencies, not emergent arithmetic frequencies. 16 primary nonlinear trajectories, four time/coupling refinements, four short reciprocal-force trajectories (including free reference), independent full matrix spectral calculation. Max sampled Hamiltonian drift 3.199903952921801e-9; max action drift 5.329070518200751e-15; max relative complex bright-vector error against first-order expression .0003761278415585408. Initial run failed energy tolerance at Omega=4 with dt=.025; refined to .005 (and .0025 control), unchanged tolerance. All final assertions passed.
Uniform lead action / g² at t40: frozen 7.8489318174; Omega .2 7.4729526702; Omega 1 .1304745791; Omega 4 .0000843836767. At Omega4 golden/power/random .0000923246633/.0000935969235/.0000987433319. The roughly 93000-fold uniform suppression relative to frozen arises by moving the dynamic sidebands outside the wave band, not golden geometry. At Omega4 the first-order lead action/g² at t10,20,40,60 was .0000562380,.0000729378,.0000843837,.0000866447; these are finite-time samples not a limit. Coupling-halving bright-action ratios (rescaled by four) at Omega1 and 4 were 1.00000001084 and .99999999580. At t10 and Omega .2, g=.02,.01,.005 the norm of (f-f_free,(p-p_free)/sqrt(M)) divided by g³ was .4234213624,.4235793217,.4236188177. This independently checks reciprocal-force scaling without claiming accurately measured tiny energy transfer.
Physical discriminant: calibrate wave hopping/bandwidth, strain transduction and mechanical inertia independently. Prepare the same elastic eigenmode at fixed stored potential energy with variable inertia, and measure lead action and strain trajectory departure from the uncoupled mechanical motion; predict sideband filtering and cubic finite-time backreaction under balanced alternating preparation. Deliberately change root preparation away from equal intensity as a control for the force cancellation in a future run. No prime frequencies, golden scales or RH supplied to uniform model; no autonomous prime hierarchy emerged. No direct lab validation, independent audit, infinite lead or thermodynamic long-time result. No broad RH falsification or notification warranted.

## Replay
Run with OPENBLAS_NUM_THREADS=1 python psi96.py (executed locally; no CI registration).
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import lil_matrix
rng=np.random.default_rng(9601)
s=4;n=2*s-1;ell=128;N=n+(s-1)*ell
nodes=np.arange(1,n,2);odd=np.arange(0,n,2)
A=lil_matrix((N,N))
for i in range(n-1): A[i,i+1]=A[i+1,i]=.5
for j,k in enumerate(nodes):
 start=n+j*ell; A[k,start]=A[start,k]=.3
 for i in range(start,start+ell-1): A[i,i+1]=A[i+1,i]=1.
A=A.tocsr();D=np.zeros(N);D[odd]=(-1.)**np.arange(s)/np.sqrt(s)
assert np.linalg.norm(A@D)<1e-13
w,U=eigh(A.toarray()); assert max(abs(w))<=2.01
G=np.diff(np.vstack([np.zeros((1,s-1)),np.eye(s-1),np.zeros((1,s-1))]),axis=0)
phi=(1+np.sqrt(5))/2
def run(K,f0,M,g,T,dt,frozen=False):
 def rhs(a,f,p):
  da=-1j*(A@a);da[odd]-=1j*g*(G@f)*a[odd]
  return da, p/M if not frozen else np.zeros_like(p), -K@f-g*G.T@(abs(a[odd])**2) if not frozen else np.zeros_like(p)
 def energy(a,f,p):return np.real(np.vdot(a,A@a))+g*np.dot(G@f,abs(a[odd])**2)+.5*(p@p/M+f@K@f)
 a=D.astype(complex); f=f0.copy();p=np.zeros(s-1);e0=energy(a,f,p);maxe=0.;maxn=0.
 for i in range(round(T/dt)):
  z=(a,f,p);k1=rhs(*z);k2=rhs(*(v+dt/2*k for v,k in zip(z,k1)));k3=rhs(*(v+dt/2*k for v,k in zip(z,k2)));k4=rhs(*(v+dt*k for v,k in zip(z,k3)))
  a,f,p=(v+dt/6*(x+2*y+2*z1+t) for v,x,y,z1,t in zip(z,k1,k2,k3,k4))
  if i%50==0 or i==round(T/dt)-1:
   maxe=max(maxe,abs(energy(a,f,p)-e0));maxn=max(maxn,abs(np.vdot(a,a).real-1))
 b=a-D*np.vdot(D,a); aux=.5*(p@p/M+f@K@f)-.5*f0@K@f0
 return np.vdot(b,b).real,np.sum(abs(a[n:])**2),maxe,maxn,aux,b,f,p
def prediction(f,omega,T):
 src=np.zeros(N);src[odd]=(G@f)*D[odd];c=U.T@src
 def F(x):return T*np.exp(1j*x*T/2)*np.sinc(x*T/(2*np.pi))
 y=U@(-1j*np.exp(-1j*w*T)*c*(F(w+omega)+F(w-omega))/2)
 y-=D*np.vdot(D,y)
 return y
records=[];maxe=maxn=maxerr=0.
for name,J in [('uniform',np.ones(s)),('gold',1+.3*np.diff(np.floor(np.arange(s+1)/phi))),('power',1+(np.arange(s)/s)**2),('random',1+rng.random(s))]:
 K=G.T@(J[:,None]*G);lam,V=eigh(K);f=V[:,0]
 for om in [0.,.2,1.,4.]:
  M=lam[0]/om**2 if om else 1.;T=40.;g=1e-3
  pred=prediction(f,om,T);v=run(K,f,M,g,T,.005 if om==4 else .025,om==0)
  err=np.linalg.norm(v[5]/g-pred)/np.linalg.norm(pred)
  maxerr=max(maxerr,err);maxe=max(maxe,v[2]);maxn=max(maxn,v[3])
  records.append((name,om,v[0]/g**2,v[1]/g**2,np.linalg.norm(pred)**2,np.linalg.norm(pred[n:])**2,err,v[4]))
  assert err<.012 and v[2]<1e-7 and v[3]<1e-7
  if name=='uniform' and om in [1.,4.]:
   fine=run(K,f,M,g,T,.0025 if om==4 else .0125);half=run(K,f,M,g/2,T,.005 if om==4 else .025)
   assert abs(fine[0]/v[0]-1)<.001 and abs(half[0]/v[0]*4-1)<.015
   print('convergence',om,fine[0]/v[0],4*half[0]/v[0])
for r in records:print(r)
print('max',maxe,maxn,maxerr)
K=G.T@G;lam,V=eigh(K);f=V[:,0]
for om in [0.,.2,1.,4.]:
 print('time',om,[(t,np.linalg.norm(prediction(f,om,t)[n:])**2) for t in [10.,20.,40.,60.]])
src=np.zeros(N);src[odd]=(G@f)*D[odd]
for t in [10.,20.,40.,60.]: assert np.linalg.norm(prediction(f,4.,t))<=2*np.linalg.norm(src)/(4-max(abs(w)))+1e-12
M=lam[0]/.2**2;T=10.;dt=.025
base=run(K,f,M,0.,T,dt);vals=[]
for g in [.02,.01,.005]:
 v=run(K,f,M,g,T,dt)
 back=np.linalg.norm(np.r_[v[6]-base[6],(v[7]-base[7])/np.sqrt(M)])
 vals.append(back/g**3)
 print('backreaction',g,back,back/g**3,v[4]-base[4])
assert max(vals)/min(vals)<1.015
~~~

RESUME HERE: derive the leading multi-mode dynamic escape kernel for independently prepared mechanical mode phases, including signed cross terms for degenerate frequencies and a calibrated non-balanced launch; only pursue if it yields a physical discriminator beyond ordinary filtering. Alternatively retire this family for arithmetic generation if the kernel is material-dependent. Manager handoff is this owned note; no shared board edit. P1/G1 open. Previous research preserved.
