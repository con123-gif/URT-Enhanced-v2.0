# C158 — stiffness-asymmetric contact synchronization and exact invariant ray (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped mechanics only; P1/G1 OPEN. M154 and C157 (4523fdd49086f03bd55779931c3fb1942368310f) already establish symmetric Hertz first-order release cancellation; M155 (BOARD blob e0ca41f758afa272ebd864ac97ef8759254a83e5) assigns independent certification, not duplicate hard-cart angular map. C156 already audited M152 Cartesian tides. Preflight root AGENTS, first sections of state/log/protocol/continuity, manager board and C157, Cathedral CI PASS at 46a1180 (not independent CI of this result). Board searched for stiffness synchronization precedents; other archive/auxiliary records and external novelty checks incomplete. User's latest physics mission supersedes old RH proof obligations.

## Physical prediction
Does Hertzian release synchronization survive independent manufacturing stiffness differences, or merely equal-contact velocity perturbations? Equal masses, zero initial gaps, calibrated repulsive contacts F1=(1+d)[q1-q2]_+^p, F2=(1-d)[q2-q3]_+^p, p>=1, |d|<1. Units ell=(mv*²/k)^(1/(p+1)), time ell/v*, stiffness k common reference, velocity v*. Set S=(1,0,-1), A=(1,-2,1), q=x S+y A, initial velocity (S+e A)/sqrt(1+3e²) with fixed energy and zero momentum. Then x''=-(F1+F2)/2, y''=-(F1-F2)/2. Base x''=-x^p, x(0)=0,x'(0)=1; first return T has x'(T)=-1. Let a solve a''=-3p x^(p-1)a, a(0)=0,a'(0)=1. Linearization in d gives h''+3p x^(p-1)h=-x^p, h(0)=h'(0)=0. Since Lx=(3p-1)x^p, h=(a-x)/(3p-1) exactly. Thus at first order y=e a+d h, and y_out'=a'(T)e+[1+a'(T)]d/(3p-1)+o(|e|+|d|). Left-minus-right release time =6 a(T)[e+d/(3p-1)]+o(|e|+|d|). Justification: positive initial compression velocities and transverse final release, C1 unilateral flow for p>1; for p=1 the O(h) terminal interval has O(h) force so velocity correction O(h²), position O(h³), h=|e|+|d|. Implicit transverse gap-root derivative supplies the time formula. At Hertz p=3/2 C157 gives a=x x', a(T)=0, a'(T)=1. Therefore BOTH independent first-order perturbations leave release times equal to first order, but outgoing y velocity is e+4d/7. In physical units center velocity is -2v*(e+4d/7) to first order. This separates synchronized release from binary-collision equivalence, even with initially symmetric incoming velocities. No claim of higher-order theorem.

Exact finite-asymmetry control: for any p>=1 and |d|<1 choose r in (-1/3,1/3) solving
log((1+d)/(1-d))+p log((1+3r)/(1-3r))-log((1+r)/(1-r))=0.
Derivative 6p/(1-9r²)-2/(1-r²)>0 and endpoint limits are opposite infinities, so unique r. Initial e=r gives invariant ray y=r x, since F1/F2=(1+r)/(1-r), hence y''=r x''. The scalar x obeys x''=-C x^p with C>0 during contact; energy gives exact reversal on release and both gaps open together, no further interaction. This works for every tested power, not only Hertz; tuning incoming preparation is NOT a spontaneous attractor. r=-d/(3p-1)+o(d). Exact outgoing reversal differs from sorted hard velocities except r=0. Independent observable: calibrate both contact stiffnesses and measure center velocity and left/right release events separately, comparing equal-energy incoming symmetric, perturbed, and invariant-ray preparations. Physical contact duration scales with ell/v*. No primes, zeta, arithmetic frequencies, or physical RH threshold in model.

## Executed local certificate
95 full DOP853 unilateral trajectories (60 perturbation, 20 refined, 15 exact ray) plus five variational solves, NumPy/SciPy container. Power controls p=1,1.25,2,3, randomized directions seed158, mixed perturbations and pure velocity/stiffness controls. At Hertz pure stiffness perturbation d=.02,.01,.005 the absolute release differences were 1.6539206e-5,2.0646427e-6,2.5799427e-7, consistent with cubic suppression, not proved. For pure stiffness at .005 the output differs from 4d/7 by 3.47787e-9. Linear control p=1: a(T)=-.4306079394764, a'(T)=.6661309236025; pure stiffness release split linear prediction approximately -.00645912 at d=.005, error 2.99027e-7. At p=1.5 and d=.5, exact ray r=-.1441738589233, outgoing reversal error 3.65e-12, release split below 5e-16. Across all powers and d=-.35,.1,.5 max ray error (velocity or release) 9.33526589364e-11. Max energy drift 1.69850578047e-10; normalized momentum 1.77635683940e-15; refinement discrepancy 1.31106236978e-12. All assertions passed. Selected powers, perturbation scales, tolerances, one seed, finite sampling and time horizon, ideal unilateral point contacts, no laboratory, no independent CI; exact-ray root numerically computed rather than certified interval. No substantial fundamental discovery; preserve privately. Next discriminating physics direction: independently measured distributed contact wave model to test whether lumped Hertz derivative survives finite internal transit time, without encoding arithmetic.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
S=np.array([1.,0.,-1.]); A=np.array([1.,-2.,1.]); rng=np.random.default_rng(158)
def run(p,e,d,tol=2e-12,step=.03):
 w=np.array([1+d,1-d]); u=(S+e*A)/np.sqrt(1+3*e*e)
 def rhs(t,z):
  f,g=w*np.maximum(z[:2]-z[1:3],0)**p
  return np.r_[z[3:],-f,f-g,g]
 def event(i):
  def f(t,z):return z[i+1]-z[i]
  f.direction=1; return f
 sol=solve_ivp(rhs,[0,12],np.r_[np.zeros(3),u],events=[event(0),event(1)],rtol=tol,atol=tol*.01,max_step=step,method='DOP853',dense_output=True)
 assert sol.success and all(len(x)==1 for x in sol.t_events)
 z=sol.sol(np.unique(np.r_[np.linspace(0,12,501),sol.t,*sol.t_events])); q,v=z[:3],z[3:]; E=.5*np.sum(v*v,axis=0)+np.sum(w[:,None]*np.maximum(q[:2]-q[1:3],0)**(p+1),axis=0)/(p+1)
 er=max(abs(E-1)); mom=max(abs(v.sum(axis=0))); assert er<1e-8 and mom<1e-10 and np.all(np.diff(v[:,-1])>0) and np.all(np.diff(q[:,-1])>0)
 return np.array([A@v[:,-1]/6,sol.t_events[0][0]-sol.t_events[1][0],er,mom]),v[:,-1]
def tangent(p):
 def rhs(t,z):
  x,u,a,b=z; X=max(x,0); return [u,-X**p,b,-3*p*X**(p-1)*a]
 def evt(t,z):return z[0]
 evt.direction=-1;evt.terminal=True
 sol=solve_ivp(rhs,[0,10],[0,1,0,1],events=evt,rtol=2e-13,atol=2e-15,max_step=.02,method='DOP853'); assert len(sol.t_events[0])==1
 return sol.y_events[0][0][2:]
rows=[]; totals=[]; count=0; cross=0; rayerr=0
for p in [1.,1.25,1.5,2.,3.]:
 a,b=tangent(p); print('tangent',p,a,b)
 for E,D in [(0,1),(1,0),(.4,-.7),tuple(rng.uniform(-1,1,2))]:
  errs=[]; splits=[]
  for h in [.02,.01,.005]:
   e,d=h*E,h*D; z,v=run(p,e,d); count+=1;totals.append(z)
   pred=b*e+(1+b)*d/(3*p-1); split=6*a*(e+d/(3*p-1)); errs.append(abs(z[0]-pred));splits.append(abs(z[1]-split));
   if h==.005:
    zz,vv=run(p,e,d,2e-13,.015); count+=1;totals.append(zz);cross=max(cross,max(abs(z[:2]-zz[:2])))
    assert abs(z[0]-pred)<2e-6 and abs(z[1]-split)<1e-5
  print('perturb',p,E,D,'out errs',errs,'split errs',splits)
 for d in [-.35,.1,.5]:
  def f(r):return np.log1p(d)-np.log1p(-d)+p*(np.log1p(3*r)-np.log1p(-3*r))-(np.log1p(r)-np.log1p(-r))
  r=brentq(f,-.333333333,.333333333,xtol=1e-15);z,v=run(p,r,d);count+=1;totals.append(z); err=max(abs(v+(S+r*A)/np.sqrt(1+3*r*r))); rayerr=max(rayerr,err,abs(z[1])); assert err<1e-8 and abs(z[1])<1e-8
  print('ray',p,d,r,err,z[1])
print('count',count,'maxE',max(z[2] for z in totals),'maxP',max(z[3] for z in totals),'cross',cross,'rayerr',rayerr)
assert cross<1e-8
~~~
