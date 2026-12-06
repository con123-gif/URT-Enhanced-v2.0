# PSI102 — exact energy–angular momentum accessibility and nonlinear rotating branch
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact model-specific obstruction and relative equilibria). P1/G1 OPEN. Manager handoff; no substantial fundamental discovery.

Preflight: AGENTS.md, RESEARCH_STATE opening 91e1c96f, RESEARCH_LOG opening 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M113 (73f331ab), SPIRAL_INTERACTIONS opening/tail 63cdcb79 and exact PSI101 patch c429f58a1908154b6245ab16f70116959c5310ca read. Recovered conversation summaries 30 Nov–1 Dec and later rotor/saddle work (logarithmic dwell depends on material/preparation; golden tunnel single rotation removable, no special rank in reported controls); full 23 Nov transcripts and raw earlier spiral receipts unavailable. Prior PSI101 found local unstable growth at w=1.7 but no .25 crossing by t=100. This run tests whether H,L alone prohibit such escape, rather than claiming a universal transport bound. This is the separate RH lane, not native Cathedral; no old state, registry, workflow or board changes. No CI receipt or scientific novelty claim.

## Exact sharp accessibility theorem
Use precisely PSI101 dimensionless model a=c=A=1,g=4, x,y in R², velocities u,v, w>0. H=(|u|²+|v|²-|x|²+w²|y|²)/2+|x|⁴/4+2(x·y)². L=x×u+y×v. The circular x=0, |y|=1 orbit has H=w²,L=w. Let q=|x|². Cauchy–Schwarz gives kinetic energy >= L²/[2(q+|y|²)], with equality iff common rigid angular velocity u=Omega Jx,v=Omega Jy. The coupling is nonnegative and vanishes for x perpendicular y. Consequently at fixed q,L=w the exact minimum over all other positions and velocities is
 F(q)= min_{b>=0}[-q/2+q²/4+w² b/2+w²/(2(q+b))]
 = w²-(1+w²)q/2+q²/4 for 0<=q<=1,
 = -q/2+q²/4+w²/(2q) for q>=1.
The minimizing b=|y|²=max(0,1-q), from derivative w²(1-1/(q+b)²)/2 and convexity. At q=0 use b=1. Equality states exist for every q: x=(sqrt(q),0), y=(0,sqrt(b)), Omega=w/(q+b). For 0<=q<=1 the minimum never exceeds w². Arbitrary excess energy can be supplied by radial velocity without changing L (at q=0 use y radial). For q>=1, F is strictly convex, F(1)<w², F tends to infinity, hence exactly one root qmax>1 with F=w²; it solves q³-2q²-4w²q+2w²=0. Thus accessible radii at H=w²,L=w are exactly [0,sqrt(qmax)], even when PSI101 linear transverse spectrum is stable. The same conclusion extends to small kick energy H=w²+epsilon²/2 (outer root moves out). There is no forbidden radial annulus near the reported detector. The minimum states form a continuous configuration path, but not a trajectory; conservation cannot prove that the particular small-kick orbit reaches the outer radius. In fact exact circular orbit never exits, whereas a state at r=.25 on the identical invariant values with outward radial velocity has positive speed and crosses r=.30 numerically in all seven cases. Different initial conditions are essential. This decisively excludes the narrow conservation-only radial exclusion mechanism, not nonlinear invariant tori or RH-as-physics.

## Nonlinear branch and independent physical prediction
Seek rigid co-rotation with x,y parallel, x=(sqrt(q),0), y=(sqrt(b),0) initially, angular speed Omega. Equations give Omega²=w²+4q and b=(1+w²+3q)/4 for q,b>0. Fixed L=w then requires
 sqrt(w²+4q)*(1+w²+7q)/4=w.
The left side is strictly increasing in q>=0, hence unique positive branch iff w²<3. It exists below exactly the PSI101 transverse threshold. Write d=3-w²; dividing by w and expanding gives 1-d/4+(29/12)q+O(d²+q²+dq)=1. Implicit function theorem yields q=3d/29+O(d²), so the relative-equilibrium radius scales as sqrt(3/29)*sqrt(d). This is an exact periodic orbit, not proof of its stability or a bound for PSI101's nearby initial states. The branch energy differs from the original circular orbit; numerical offsets positive at tested values. A physical discriminator is to prepare independently calibrated common angular momentum w and compare the rigid co-rotating radius with detuning of the measured curvature threshold. No prime frequencies, zeta amplitudes or fitting used. The golden and random frequencies are ordinary dimensionless controls, not singled out by the law.

## Executed certificate (container Python/NumPy/SciPy)
Seven configurations, 707 sharp minimum identities, 7070 random feasible competitor states, 14 independent outward-crossing integrations (two timesteps), ten exact branch orbit integrations (five parameter values, two timesteps); all assertions passed. Maximum minimum identity residual 2.6645352591e-15, absolute H drift 3.99680288865e-15, L drift 2.56017429479e-13. Uniform, golden, near 1.7, closer 1.73, power 2, random low/high: accessible radii 1.7567385115,2.0488083132,2.0859938367,2.0994943294,2.2183349026,1.8288160256,2.1736092575; r=.25 to .30 crossing times .1313081642,.0975939968,.0941179731,.0928964333,.0830094189,.1218544015,.0865548267. Branch radii for w=1,phi,1.7,1.73,random_low: .4004017689,.1961540388,.1062926978,.0270952317,.3805248079; energy offsets .0758251269,.00365869888,.000310360079,.00000130303082,.0585688450. Near 1.73 radius/sqrt(d)=.3215612402 vs sqrt(3/29)=.3216337605 approximately. Finite integrations are not interval certified. No failure in executed suite. No stable branch, nonlinear trapping, autonomous prime spectrum or fundamental RH law established.

Replay (executed):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(10206)
phi=(1+np.sqrt(5))/2
J=np.array([[0.,-1.],[1.,0.]])
cases=[('uniform',1.),('golden',phi),('near',1.7),('closer',1.73),('power',2.),('random_low',rng.uniform(1.,1.65)),('random_high',rng.uniform(1.8,2.4))]
def energy(z,w):
 x,u,y,v=np.split(z,4);return (u@u+v@v-x@x+w*w*(y@y))/2+(x@x)**2/4+2*(x@y)**2
def angular(z):
 x,u,y,v=np.split(z,4);return x[0]*u[1]-x[1]*u[0]+y[0]*v[1]-y[1]*v[0]
def rhs(t,z,w):
 x,u,y,v=np.split(z,4);return np.r_[u,x-(x@x)*x-4*(x@y)*y,v,-w*w*y-4*(x@y)*x]
def minstate(q,w):
 r=np.sqrt(q);s=np.sqrt(max(0,1-q));x=np.array([r,0.]);y=np.array([0.,s]);om=w/(q+s*s);return np.r_[x,om*J@x,y,om*J@y]
def f(q,w):return w*w-(1+w*w)*q/2+q*q/4 if q<=1 else -q/2+q*q/4+w*w/(2*q)
maxerr=maxH=maxL=0.; n=0
for name,w in cases:
 for q in np.linspace(0,5,101):
  z=minstate(q,w);err=max(abs(energy(z,w)-f(q,w)),abs(angular(z)-w));maxerr=max(maxerr,err);assert err<1e-12
  for k in range(10):
   s=rng.uniform(0,3);th=rng.uniform(0,2*np.pi);x=np.array([np.sqrt(q),0]);y=s*np.array([np.cos(th),np.sin(th)]);I=q+s*s;om=w/I;vv=rng.normal(size=4);tangent=np.r_[J@x,J@y];vv-=tangent*(vv@tangent)/I;u,v=np.split(vv+om*tangent,2);z=np.r_[x,u,y,v];assert energy(z,w)>=f(q,w)-1e-12
 qmax=brentq(lambda q:f(q,w)-w*w,1,20);assert qmax>1
 q=.25**2;z=minstate(q,w);z[2]+=np.sqrt(2*(w*w-f(q,w)));assert abs(energy(z,w)-w*w)<1e-12 and abs(angular(z)-w)<1e-12
 def ev(t,z):return np.linalg.norm(z[:2])-.3
 ev.terminal=True;ev.direction=1
 for step in [.02,.01]:
  sol=solve_ivp(lambda t,z:rhs(t,z,w),(0,1),z,method='DOP853',rtol=1e-12,atol=1e-14,max_step=step,events=ev);n+=1;assert sol.success and len(sol.t_events[0])==1
  maxH=max(maxH,max(abs(energy(p,w)-w*w) for p in sol.y.T));maxL=max(maxL,max(abs(angular(p)-w) for p in sol.y.T))
 print(name,w,'r_max',np.sqrt(qmax),'outward crossing',sol.t[-1])
 if w*w<3:
  q=brentq(lambda q:np.sqrt(w*w+4*q)*((1+w*w+7*q)/4)-w,0,1)
  om=np.sqrt(w*w+4*q);s=np.sqrt((1+w*w+3*q)/4);x=np.array([np.sqrt(q),0.]);y=np.array([s,0.]);z=np.r_[x,om*J@x,y,om*J@y];pred=np.r_[om*J@x,-om*om*x,om*J@y,-om*om*y];assert max(abs(rhs(0,z,w)-pred))<1e-12 and abs(angular(z)-w)<1e-12
  print(' parallel radius',np.sqrt(q),'energy offset',energy(z,w)-w*w,'ratio to sqrt detuning',np.sqrt(q/(3-w*w)))
  for step in [.04,.02]:
   sol=solve_ivp(lambda t,z:rhs(t,z,w),(0,5),z,method='DOP853',rtol=1e-12,atol=1e-14,max_step=step);n+=1;assert sol.success;assert max(abs(np.linalg.norm(sol.y[:2],axis=0)-np.sqrt(q)))<1e-9
   maxH=max(maxH,max(abs(energy(p,w)-energy(z,w)) for p in sol.y.T));maxL=max(maxL,max(abs(angular(p)-w) for p in sol.y.T))
print('max min identity, H, L, trajectories',maxerr,maxH,maxL,n)
~~~

RESUME HERE: Manager audit exact minimization and branch threshold. The small-kick PSI101 bounded peak cannot be attributed to H,L radial exclusion. Next distinct question: whether a reduced relative-phase barrier or invariant manifold creates measurable escape/return branches at matched H,L; avoid further arbitrary golden frequency sweeps and distinguish actual orbit from allowed configuration. Model coefficients and test controls investigator-selected. Prior research, protected workflows and schedule unchanged. Independent audit and lab validation outstanding.
