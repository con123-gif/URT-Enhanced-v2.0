# P-U138 REVIEW — finite-core logarithmic winding cutoff
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped turning-bound review; winding asymptotic conditional on simple turning and the stated kernel. P1/G1 remain open. Read AGENTS a45bff80, leading research state/log/protocol/continuity excerpts, BOARD e0ca41f7 through early entries, latest Cathedral CI 47988110904 PASS on ba0f35a (unrelated). U137 7e0ae08 was recovered. Subsequent commit search recovered U65 7d2511c97c8586190cdabc6af5bc6a834416b6b5, U66 0fe3e406905eef386a20135038cc4150e8231afc, PCT126 4a460c5889a205836a7c5cdad1df88968b8b8a24, C139 a1888d7db89522825c9dcdc29c25628c30e67864 and C140 4b85a3af794485e3f460dea4a1c5b8b322940819. IMPORTANT continuity correction: U137 repeats U65's ideal similarity mechanism, and the main turning bound in this run is already U65/C139; C140 already tests profile dependence. Do not count these as new discoveries. This run independently reviews with new golden-pitch matched initial conditions and quantifies winding increments across core size and profile. Historical archive and latest board tail not fully retrieved; no novelty claim. No gates, queue, workflows, prior notes or schedules changed.

## Hypothesis and falsifiable prediction
If the logarithmic winding is a physical clock, finite cores should truncate its phase. Can golden pitch survive as a uniquely selected phase or scale? Use effective 2D Hamiltonian centroid drift z_i'=i sum_j G_j(z_i-z_j)K(d_ij^2)/(2pi), in length L0 and time L0²/Gamma0, G=(1,1,-1/2). Rational K(s)=1/(s+a²), Gaussian K(s)=(1-exp(-s/a²))/s. a is nominal dimensionless core length; rational profile does NOT have finite RMS radius (C140). These are instantaneous effective models, not causal compressible fluids. No arithmetic inputs. With initial z1=-.5,z2=.5,z3=x+i sqrt(.75-x²), invariant I=d12²-(d13²+d23²)/2=0 implies normalized third point q=X+iY satisfies |q|²=.75. Hamiltonian H=-(F(A)-.5F(A(1+X))-.5F(A(1-X)))/(4pi), A=d12², F'=K. For rational F=log(s+a²) gives H=log(1-Q²)/(8pi), Q=X A/(A+a²)=x/(1+a²) on positive X branch. Thus d12 >= a sqrt(Q/(sqrt(.75)-Q)); equality at collinearity. Already U65/C139. Gaussian F=log(s)+E1(s/a²); solve same conserved H at X=sqrt(.75) for the root. This is a bound on pair 12, not on all distances; turning observed numerically, no arbitrary initial-state guarantee.

Distinct phase observable: let N(a) be total turns of pair orientation at first collinearity. For a<<d12<<1 the rational kernel differs fractionally from Euler by O(a²/d12²), Gaussian exponentially; the fixed-shape Euler slope is k=(1.5-x²)/(x sqrt(.75-x²)), so dtheta/dlog(d12)=-k. With fixed x strictly between 0 and sqrt(.75), the energy fixes X=x+O(a²/d12²+a²) in the rational outer region, and a corresponding exponentially small Gaussian correction. Thus the outer slope differs by integrable O(a²/d12²+a²); its accumulated correction is O(1). Rescaling z=a Z and t=a² T in the inner region removes a from the drift. For a simple, finite first turning of the rescaled solution (conditional; numerical evidence here), inner phase has a finite limit; the outer/inner matching yields N(a)=(k/2pi)log(1/a)+C_profile(x)+o(1), and N(a/2)-N(a)->k log(2)/(2pi). The offset is not predicted universal. This asymptotic is a conditional physical prediction, not rigorous uniform turning theorem. Independently calibrate core length and initial circulation and geometry, measure winding increments and profile offsets as core size halves; neither golden nor prime hierarchy is required. The golden pitch k_g=pi/(2log(phi)) only used to choose two comparison initial shapes after other runs; not inserted into evolution.

## Execution
Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. 32 first-batch trajectories (12 rational, 6 Gaussian, 4 softened power-law, 6 random x on I=0, 2 tolerance variants, 2 golden-pitch preparations) plus 18 winding-batch trajectories (6 overlap in parameters), all found first collinearity. Pseudo-time dt/ds=(d12²+a²)^(p/2) preserves the geometric trajectories; printed time is not physical time. All programmed assertions passed. Initial shape x=.7: rational turning lengths a=.04,.01: .081793154604,.020528088348; Gaussian .066943287371,.016735821843. The rational/Gaussian nominal scale comparison is not matched RMS. At a=.02, two golden-pitch initial shapes x=.5480720582 and .8016617974 yield distinct stopping lengths .026244038954 and .070394679236 and 2.26973834 and 1.75669624 turns. They share ideal pitch, not finite-core cutoff; no golden selection. Six randomized shapes yield .01270528 to .06273755 stopping lengths, 1.72382 to 5.46347 turns. Randomness restricted to tuned I=0. Power controls p=1.5 and 2.5 at a=.01 yield .27471190 and .00683909517 stopping lengths and 1.19179 and 3.13477 turns; differing force dimensions normalized at initial unit length. Max first-batch relative root discrepancy 3.77e-8 (power), energy range 4.58e-9 and normalized shape-invariant deviation 1.78e-8; rational/Gaussian event errors substantially smaller. Tolerance refinement at x=.7,a=.01 reproduced L and turns to displayed 10 digits but held max step fixed.

Core halving .005 to .0025, predicted increment vs rational vs Gaussian (turns):
x=.35: .548103140880 / .54801010 / .54810314
x=.7: .312163594197 / .31214780 / .31216359
x=.8: .357567233493 / .35767893 / .35756723
At a=.0025 offsets N-k log(1/a)/(2pi), rational vs Gaussian:
x=.35: .6536729940 vs .7196303146
x=.7: .01555904293 vs .02650188476
x=.8: -.2646553156 vs -.2091818058.
Maximum winding-batch root discrepancy 3.40e-10. Thus slope converges to the initial-shape Euler pitch, profile-dependent offset persists; no autonomous arithmetic spectrum or universal golden clock. Known classical mechanism; no substantial fundamental discovery or decisive broad falsification. No notification.

Limitations: selected strengths, exact I=0, effective fixed core, no true compressibility, no finite signal speed, no deformable cores, one random seed, no matched RMS profiles or independent solver/CI/lab, finite scale range. Historical retrieval late in this run exposed duplication; classify as REVIEW not new closure. No RH/golden tunnel coupling established. Retire this centroid model rather than repeat U65/C139/C140. U66 already covers GP dipole collisions; any next experiment should target a genuinely different physical observable such as quantized multiply-charged triad stability or finite-speed local wave-field phase matching, after checking prior records.

## Executed reproduction
Save as u138.py, run OPENBLAS_NUM_THREADS=1 python u138.py. Then run the winding batch below.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import exp1
from scipy.optimize import brentq
G=np.array([1.,1.,-.5]); m=np.sqrt(.75)
phi=(1+np.sqrt(5))/2; kg=np.pi/(2*np.log(phi))
def vel(z,a,p=2,kind='R'):
 d=z[:,None]-z[None,:]; s=abs(d)**2; np.fill_diagonal(s,np.inf)
 k=(s+a*a)**(-p/2) if kind=='R' else -np.expm1(-s/a**2)/s
 return 1j/(2*np.pi)*np.sum(G[None,:]*d*k,axis=1)
def F(s,a,p,kind):
 if kind=='G': return np.log(s)+exp1(s/a**2)
 if p==2:return np.log(s+a*a)
 return ((s+a*a)**(1-p/2)-1)/(1-p/2)
def h(L,x,a,p,kind):
 s=L**2;return -(F(s,a,p,kind)-.5*F(s*(1+x),a,p,kind)-.5*F(s*(1-x),a,p,kind))/(4*np.pi)
def run(x,a,p=2,kind='R',tol=1e-10):
 z0=np.array([-.5,.5,x+1j*np.sqrt(.75-x*x)],complex)
 def rhs(t,z):return vel(z,a,p,kind)*(abs(z[1]-z[0])**2+a*a)**(p/2)
 def event(t,z):return ((z[2]-(z[0]+z[1])/2)/(z[1]-z[0])).imag
 event.direction=-1;event.terminal=True
 sol=solve_ivp(rhs,[0,1000],z0,rtol=tol,atol=tol*.01,method='DOP853',events=event,dense_output=True,max_step=.5)
 assert sol.success
 if not len(sol.t_events[0]):return None
 z=sol.sol(np.linspace(0,sol.t[-1],4001));d=z[1]-z[0];L=abs(d);q=(z[2]-(z[0]+z[1])/2)/d;ang=np.unwrap(np.angle(d));H=h(L,q.real,a,p,kind)
 target=h(1,x,a,p,kind)
 pred=brentq(lambda ell:h(ell,m,a,p,kind)-target,1e-7,1.00001,xtol=1e-14)
 if p==2 and kind=='R':
  Q=x/(1+a*a);closed=a*np.sqrt(Q/(m-Q));assert abs(pred-closed)<1e-10
 return np.array([L[-1],pred,abs(L[-1]/pred-1),ang[-1]/(2*np.pi),np.ptp(H),np.max(abs(abs(q)**2-.75)),sol.t[-1]])
if __name__=='__main__':
 np.set_printoptions(precision=10); print('columns Lmin predicted relerr turns Hdrift Mnormerr pseudo_time')
 for x in [.35,.7,.8]:
  for a in [.08,.04,.02,.01]:
   r=run(x,a);print('R',x,a,r);assert r is not None and r[2]<1e-6 and r[4]<1e-8 and r[5]<1e-7
 for x in [.35,.7,.8]:
  for a in [.04,.01]:
   r=run(x,a,kind='G');print('G',x,a,r);assert r is not None and r[2]<1e-6 and r[4]<1e-8 and r[5]<1e-7
 for p in [1.5,2.5]:
  for a in [.04,.01]:
   try:print('power',p,a,run(.7,a,p))
   except ValueError:print('power',p,a,'no energy root')
 rng=np.random.default_rng(20261208)
 for x in rng.uniform(.2,.84,6):
  r=run(x,.02); print('random',x,r);assert r is not None and r[2]<1e-6
 for tol in [1e-8,1e-12]:print('refine',tol,run(.7,.01,tol=tol))
 for x in [brentq(lambda x:(1.5-x*x)/(x*np.sqrt(.75-x*x))-kg,.01,np.sqrt(.5)),brentq(lambda x:(1.5-x*x)/(x*np.sqrt(.75-x*x))-kg,np.sqrt(.5),m-1e-6)]:print('gold initial',x,run(x,.02))
~~~
Winding batch:
~~~python
from u138 import *
for x in [.35,.7,.8]:
 k=(1.5-x*x)/(x*np.sqrt(.75-x*x));v=k*np.log(2)/(2*np.pi)
 for kind in ['R','G']:
  rows=[run(x,a,kind=kind) for a in [.01,.005,.0025]]
  print(x,kind,'pred',v,'dN',np.diff([r[3] for r in rows]),'offset', [r[3]-k*np.log(1/a)/(2*np.pi) for a,r in zip([.01,.005,.0025],rows)],'maxerr',max(r[2] for r in rows))
~~~
