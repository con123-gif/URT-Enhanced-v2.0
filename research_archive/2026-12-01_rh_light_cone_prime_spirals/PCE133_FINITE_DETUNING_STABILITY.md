# PCE133 — finite detuning destabilizes conservative clock pairs before forward energy is exhausted
2026-12-07. Status: exact conditional mechanical identities; numerical continuation and Floquet instability only; physical identification pending, P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: root AGENTS.md, PCE132_HETEROGENEOUS_CLOCK_SUSCEPTIBILITY.md (previous recorded commit 4798e8695b3fdac792bac1587b5cddd5973f4458, full file read), BOARD.md opening, CONE_ENERGY.md opening (66f5f61a), RESEARCH_STATE.md opening (91e1c96f), research log opening (4fccb595), protocol (ca67d897), continuity (61459cfd), native CI summary (26a22b9a, PASS 2026-12-07 13:42:41 UTC at 57fb0ae, not this certificate). No lane-local AGENTS.md found. Previous transcript summaries supplied in task; full historical reconciliation and board audit not completed. PCE132 tests infinitesimal detuning; present new premise is finite detuning at fixed absolute total energy and full six-dimensional Floquet response. No claim of literature novelty.

## Derivation
Same PCE132 autonomous Hamiltonian H=(p1²+p2²)/2+(1+d)(1-cos q1)+(1-d)(1-cos q2)+Y²+w²y²+eps*y*(2+cos q1+cos q2), where canonical mediator momentum is 2Y. Dimensionless stiffness detuning |d|<1; w in inverse small-angle time. Let Q=(q1+q2)/2, eta=(q1-q2)/2. Exact relative equation eta''=-(1-eps*y)cos Q sin eta-d sin Q cos eta. Define signed instantaneous relative energy R=eta'^2/2+(1-eps*y)cos Q(1-cos eta). Then
R'=[-eps*Y*cos Q-(1-eps*y)*sin Q*Q']*(1-cos eta)-d sin Q cos eta*eta'.
Thus neither total energy conservation nor a small relative angle enforces relative energy conservation. The two independent work channels are parametric modulation and stiffness mismatch. No arithmetic input.
At the common barrier q1=q2=-pi, Y=0, define scale c=eps sqrt(2A), A=2*pi²*w²/sinh²(pi*w/2), y=c X/w, half momentum difference a=c B, and H=4+c² D. Mean momentum p=c sqrt(D-X²-B²). Both momenta positive exactly iff X²+2B²<D. Define margin m=D-X²-2B²: exact necessary and sufficient instantaneous forward accessibility, NOT a global rotation or stability criterion. For fixed w, energy does not change with d. Exchange q1,p1 with q2,p2 maps d→-d, B→-B and conjugates the full fixed-time monodromy, hence identical multipliers.
Periodic preparation found by shooting from common barrier to Q=0 and imposing eta=Y=0. Reversibility then returns both lifted angles by 2pi if the trajectory is an exact root. Along a periodic orbit integrate M'=Df M, M(0)=I. With symplectic form J=diag(J2,J2,2J2), J2=[[0,1],[-1,0]], Df^T J+J Df=0, so M^T J M=J exactly. At a periodic orbit time T, fixed-time multipliers outside unit circle imply linear instability. Symplecticity and energy conservation do not imply unit modulus. Numerically checking radius approximately 1 does not certify elliptic stability or infinite-time nonlinear stability.

## Executed local numerical results
Python NumPy/SciPy DOP853. eps=.001, D=8. Three mediator frequencies: uniform-grid midpoint 1.3, geometric-grid midpoint sqrt(1.2)=1.0954451150103321, seeded random uniform draw 1.9652117754641192. One bracketed synchronous preparation per frequency, scan 31 X points. Eleven detuning values 0 to .32, sequential secant extrapolation. 31 successful full-orbit integrations with variational matrices; two unsuccessful shooting attempts at d=.32 (uniform and geometric) are NOT proof of nonexistence. Max closure 9.486e-11, total-energy drift 2.474e-12, relative symplectic defect 8.590e-11. Three endpoint refinement and three sign-exchange integrations: max radius refinement difference 6.273e-7, max sign-exchange difference 8.078e-9. First exploratory implementation mistakenly allowed the invalid-domain penalty 1000+z to vanish at an invalid root; a full integration rejected that root. Corrected to constant penalty and reran the complete grid. No invalid roots counted.
Fine continuation: 18 additional full variational integrations for geometric/random from .08 to .16 at increment .01, root tolerance 2e-12 and full tolerance 2e-13. Key measured results (d, spectral radius, forward margin m):
geometric .10 1.000000000002 6.4918113; .11 1.06389820 6.2620643; .16 1.23904234 5.0036576.
random .12 1.000000000247 4.1439862; .13 1.30789183 4.0826305; .16 2.08453256 3.8080398.
uniform .16 radius 1.000000000010 and both momenta positive. Random .32 radius 3.65191271 and sampled min momentum .00034988. At geometric .11 sampled min momentum .00454031 and peak |eta|=.07313533; random .13 min momentum .00143045 and peak |eta|=.08655508. Fine-grid closure <8.37e-12, drift <2.94e-13 (rounded bounds), normalized symplectic defect <1.10e-10. Therefore two tested branches display instability while forward energy remains ample; uniform branch lacks observed instability through .16. This is a model-specific falsification of identifying the forward-energy boundary with stability. No first-bifurcation claim (sampling is discrete, no interval certification, no multiplier collision classification). Do not infer a universal detuning threshold from these three frequencies or a positive Lyapunov exponent for all initial conditions. Cross-frequency energy normalization varies; within frequency absolute H fixed. Parameters, preparation grid, controls and tolerances investigator-selected without fitting. No prime hierarchy, golden selection or RH-specific physical law. Independent audit, lab data, fresh CI and exact infinite-time stability not established.

Physical test: prepare a reversible shared-mediator pendulum pair, measure total energy, common-barrier momenta, and perturbation multiplier over one full rotation. At the tested geometric frequency a change from opposite fractional stiffness shifts .10 to .11 should increase measured linear perturbation amplification from near unity to about 1.064 per period while both barrier momenta remain forward. At random control .13 expect 1.308. A stable-looking unperturbed phase trace is insufficient. Contrast uniform midpoint at .16, and calibrate coupling/masses independently. Conditional ordinary mechanics prediction, not a universal law.

## Replay (local container; compact equivalent formatting)
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,root
E=.001; D=8
def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
def section(X,w):
 c=np.sqrt(2*A(w))
 def f(q,z):
  x,Y=z;v=2*np.cos(q/2)**2
  p2=2*(v+E*E*A(w)*(D-x*x-Y*Y)-E*E*c*x*v/w)
  if p2<=0:raise ValueError('turn')
  return np.array([w*Y,-w*x-v/c])/np.sqrt(p2)
 s=solve_ivp(f,(-np.pi,0),[X,0],method='DOP853',rtol=2e-10,atol=1e-11)
 assert s.success
 return s.y[1,-1]
def shoot(w,z,d,full=False,tol=2e-10):
 X,B=z;scale=E*np.sqrt(2*A(w));a=scale*B
 margin=D-X*X-B*B
 if margin<=0:raise ValueError('energy')
 p=np.sqrt(margin)*scale; y=scale*X/w
 z0=np.array([-np.pi,p+a,-np.pi,p-a,y,0.])
 def f(t,z):
  q1,p1,q2,p2,y,Y=z[:6];s1,s2=np.sin([q1,q2]);c1,c2=np.cos([q1,q2]);k1=1+d-E*y;k2=1-d-E*y
  dz=np.array([p1,-k1*s1,p2,-k2*s2,Y,-w*w*y-E*(2+c1+c2)/2])
  if not full:return dz
  J=np.zeros((6,6));J[0,1]=J[2,3]=J[4,5]=1;J[1,0]=-k1*c1;J[3,2]=-k2*c2;J[1,4]=E*s1;J[3,4]=E*s2;J[5,0]=E*s1/2;J[5,2]=E*s2/2;J[5,4]=-w*w
  return np.r_[dz,(J@z[6:].reshape(6,6)).ravel()]
 def ev(t,z):return (z[0]+z[2])/2-(np.pi if full else 0)
 ev.terminal=True;ev.direction=1
 s=solve_ivp(f,(0,100),np.r_[z0,np.eye(6).ravel()] if full else z0,events=ev,method='DOP853',rtol=tol,atol=tol*.05,dense_output=full)
 if not s.success or len(s.t_events[0])!=1:raise ValueError('no crossing')
 q=s.y[:6,-1]; T=s.t[-1]
 if not full:return np.array([(q[0]-q[2])/2/scale,q[-1]/scale])
 zz=s.sol(np.linspace(0,T,501))[:6];q1,p1,q2,p2,y,Y=zz
 h=(p1*p1+p2*p2)/2+(1+d)*(1-np.cos(q1))+(1-d)*(1-np.cos(q2))+Y*Y+w*w*y*y+E*y*(2+np.cos(q1)+np.cos(q2))
 M=s.y[6:,-1].reshape(6,6);evs=np.linalg.eigvals(M);J=np.zeros((6,6));J[0,1]=J[2,3]=1;J[4,5]=2;J=J-J.T
 close=np.linalg.norm(q-z0-[2*np.pi,0,2*np.pi,0,0,0]);sym=np.linalg.norm(M.T@J@M-J)/max(1,np.linalg.norm(M)**2)
 return [margin,min(p1.min(),p2.min()),np.max(abs(q1-q2))/2,max(abs(evs)),close,np.max(abs(h-h[0])),sym,T]
def run():
 rng=np.random.default_rng(133);ws=[('uniform',1.3),('geometric',np.sqrt(.6*2)),('random',rng.uniform(.6,2))]
 ds=[0,1e-5,1e-4,.001,.003,.01,.02,.04,.08,.16,.32]
 records=[];fails=[]
 for name,w in ws:
  xs=np.linspace(-.94*np.sqrt(D),.94*np.sqrt(D),31);ys=[section(x,w) for x in xs];roots=[brentq(lambda x:section(x,w),l,r,xtol=1e-12) for l,r,u,v in zip(xs[:-1],xs[1:],ys[:-1],ys[1:]) if u*v<0]
  for idx,X in enumerate(roots):
   z=np.array([X,0.]);old=z.copy();last=0
   for d in ds:
    guess=z.copy() if d==0 or last==0 else z+(z-old)*(d-last)/(last-prev)
    def fn(v):
     try:return shoot(w,v,d)
     except ValueError:return np.array([1e3,1e3])
    sol=root(fn,guess,tol=1e-9);res=np.linalg.norm(fn(sol.x))
    if res>1e-6:
     fails.append((name,w,idx,d,res,last));print('FAIL',fails[-1],flush=True);break
    try:r=shoot(w,sol.x,d,True,2e-12)
    except ValueError as exc:print('FULL_FAIL',name,w,idx,d,str(exc),flush=True);break
    if r[4]>1e-6 or r[5]>1e-8:print('BAD',name,w,idx,d,r,flush=True);break
    records.append((name,w,idx,d,*sol.x,r));print('OK',name,w,idx,d,*sol.x,*r,flush=True)
    old,z=z,sol.x;prev,last=last,d
 print('SUMMARY',len(records),len(fails),np.max(np.array([r[-1][4:7] for r in records]),axis=0),flush=True)
 groups={}
 for r in records:groups[r[:3]]=r
 for name,w,idx,d,X,B,r in groups.values():
  rp=shoot(w,[X,B],d,True,2e-13);rm=shoot(w,[X,-B],-d,True,2e-13)
  print('CHECK',name,w,idx,d,abs(rp[3]-rm[3]),abs(rp[3]-r[3]),rp[4],rp[5],flush=True)
 assert max(r[-1][4] for r in records)<1e-6
 assert max(r[-1][5] for r in records)<1e-8
 assert max(r[-1][6] for r in records)<1e-9
 # executed separately as second invocation
 for w,X,B in [(np.sqrt(1.2),-.50144,-.64718),(1.9652117754641192,1.72810,-.60035)]:
  z=np.array([X,B])
  for d in [.08,.09,.10,.11,.12,.13,.14,.15,.16]:
   s=root(lambda z:shoot(w,z,d,tol=2e-12),z,tol=1e-10);z=s.x
   assert np.linalg.norm(shoot(w,z,d,tol=2e-12))<1e-7
   r=shoot(w,z,d,True,2e-13)
   print('fine',w,d,*z,8-z[0]**2-2*z[1]**2,*r)
if __name__=='__main__':run()
```
RESUME HERE: classify the destabilization by extracting the nontrivial four-dimensional symplectic return map and tracking eigenvalue collisions, then move to a physically discriminating collective-wave model rather than indefinitely refining these conventional oscillator examples. No old project, manager board, workflow, physical gate or schedule edits.
