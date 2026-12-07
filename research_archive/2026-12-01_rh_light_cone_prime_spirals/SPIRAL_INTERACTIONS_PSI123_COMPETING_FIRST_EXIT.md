# PSI123 — autonomous competing escape: slow-channel first-arrival exponent

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytical asymptotic and locally executed finite certificate. P1/G1 OPEN. Manager handoff. Preflight read AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board through M137 (8939bc66), own main record 63cdcb79, threshold 64f1e0be, and exact PSI122 commit bf668c3f91777588f292d9b90050aeff5c20e263. Board M137 retains distinct many-channel escape assignment; PSI122 flight-selected phase and PSI119 unconstrained expansion are prior evidence, not repeated here. Searched those three main records for tanh escape/saddle, slowest channel, competing escape and first-arrival channel; no identical matching calculation found. Earlier conversation details only as supplied/recovered in existing notes, incomplete full historical retrieval. No claim of literature novelty, native operator or CI verification; no edits to other lanes or physical gates.

## Hamiltonian, detector and derivation

Take three separable unstable coordinates with equal mass m, common physical length R, and independently measurable positive instability rates lambda_i^phys. Use R, 1/lambda_3^phys and m R^2 (lambda_3^phys)^2 as length, time and energy units. Thus lambda_3=1, lambda_1=a>1, lambda_2=b>1. Autonomous conservative Hamiltonian
H = sum_i [p_i^2/2 - lambda_i^2 tanh(q_i)^2/2].
Launch at q=0 with speed e>0, uniform direction on S^2. Thus every launch has total dimensionless energy e^2/2; only directional preparation varies. No subsequent external drive, phase reset or prime input. Each nonzero coordinate velocity retains sign, accelerates outward and ultimately escapes; first detector hit |q_i|=1 is the competing-event observable, not exclusive final dissociation (all generic trajectories ultimately cross all detectors).

For v=|p_i(0)| and w=sqrt(lambda_i^2+v^2), conservation gives qdot^2=v^2+lambda_i^2 tanh(q)^2. With u=sinh(|q|), u(0)=0, udot^2=v^2+w^2 u^2, so u(t)=(v/w)sinh(w t). Exact arrival time is
T_lambda(v)=asinh(sinh(1)*w/v)/w.
It is strictly decreasing in v by the direct flight-time integral; it is infinite at v=0. As v tends to zero,
T_lambda(v)=lambda^-1 log(C lambda/v)+O_lambda(v^2 log(1/v)), C=2 sinh(1).
These are physical flight times, not frequency or zeta modes.

Let x=|p_1|/e, y=|p_2|/e, z=sqrt(1-x^2-y^2). Under isotropic preparation the positive-quadrant projected density is (2/pi)/z. Channel 3 wins when T_a(e x)>T_1(e z) and T_b(e y)>T_1(e z); equalities are a zero-measure boundary. Define A=C a C^(-a)e^(a-1), B=C b C^(-b)e^(b-1). Since T_1(e z)>=T_1(e), monotone inversion of the small-v asymptotic gives x<=A(1+o(1)), y<=B(1+o(1)) uniformly on the winning region. Consequently z=1+o(1) uniformly there. In scaled coordinates x=A X, y=B Y, for fixed positive X,Y, T_a(e A X)-T_1(e z) tends to -(log X)/a, and similarly -(log Y)/b. Thus apart from the zero-measure rectangle boundary, the winning indicator converges to 1_{0<X<1,0<Y<1}. The uniform bounding box and z approaching 1 justify dominated convergence of the scaled density. Hence exactly the asymptotic
P(channel 3 first) ~ (2/pi) a b C^(2-a-b) e^(a+b-2).
In physical launch energy E this is a power with exponent (a+b-2)/2, a continuously tunable sum of the two instability-rate ratios minus one. Equal rates give exactly 1/3 by permutation symmetry, a distinct degenerate regime; the fixed strictly separated rate asymptotic is not uniform near a=1 or b=1. There is no universal half exponent. The golden rate choice (a,b)=(phi,phi^2) gives energy exponent sqrt(5)/2, not a universal critical half. The exponent is independent of common detector radius in the sense that changing to any fixed positive radius replaces C by 2 sinh(radius) and leaves the exponent unchanged.

This is an independently derived, testable phase-space competition effect: simultaneous launch near the unstable equilibrium, determine rates by small-displacement acceleration, measure launch speed and which of three orthogonal displacement detectors triggers first. No fitted exponent; actual materials and preparation symmetry must be independently calibrated. Finite temperature noise, nonseparable forces, finite directional resolution and detector perturbations can invalidate the model. Potential is bounded below and total energy conserved. No logarithmic prime ladder arises; no inference about RH from a geometric threshold. This separable model does not test coupled-mode stability or wave quantization.

## Local numerical execution

Python NumPy/SciPy, /tmp/psi123.py, exit 0. 35 deterministic probability quadratures (7 rate pairs x 5 launch speeds), 4 ensembles of 300000 first-hit comparisons each (same seeded direction set reused), 18 independent one-coordinate Newtonian integrations (six vector launches). All programmed assertions passed. Integrate scaled radial region exactly in radius: for direction d=(cos theta,sin theta), h=(A d1,B d2), Q=|h|^2, each arrival difference strictly decreases with scaled radius r, root unique before z vanishes. Take minimum root. Integral r dr/sqrt(1-Q r^2) = r^2/(1+sqrt(1-Q r^2)) at upper limit, and multiply angular quadrature by 2AB/pi. This avoids direct sampling of vanishing rare-event probabilities. Maximum reported scaled angular quadrature error estimate 3.4168e-11 (not an interval bound). Maximum Newton event-time discrepancy 3.552713678800501e-15, energy discrepancy 6.943813471264881e-15 in stated units. No independent lab/CI replay.

At e=1e-10, measured speed exponents (from last two launch speeds), target, and ratio exact quadrature/asymptotic:
- golden: 2.236067977472323, 2.23606797749979, .9999999999995693
- power: 1.7499999980278218, 1.75, .9999999999082634
- integer: 3.000000000000003, 3, .9999999999999973
- near: .29801698170195573, .3, .9940425727198453
- random0: 1.7883019507581603, 1.7883025435881406, .9999998803080898
- random1: 1.208280445939422, 1.2082804460747418, .9999999999969188
- random2: 2.229000713292857, 2.229000713546407, .9999999999931135
At e=.1, Monte Carlo versus exact angular quadrature: equal .3330933333 vs .3333333333; golden .00236 vs .0022736851; power .0082133333 vs .0080971612; random2 .0022433333 vs .0022451084. These comparisons share a seed, not four independent experiments. Rate pairs and isotropic ensemble investigator selected; golden is a control, not a premise.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad, solve_ivp
from math import sinh, asinh, sqrt, pi
rng=np.random.default_rng(123)
phi=(1+sqrt(5))/2
# Units length R, time 1/lambda_s, common mass; qdet=R for all channels.
C=2*sinh(1)
def T(v,l):
 if v==0:return np.inf
 w=np.hypot(l,v)
 return np.arcsinh(np.sinh(1)*w/v)/w

def prob(e,l1,l2):
 # 3D launch uniform direction; scaled coordinates x_i=A_i y_i, where x_i=v_i/e.
 A=np.array([C*l*(1/C)**l*e**(l-1) for l in (l1,l2)])
 def integrand(th):
  d=np.array([np.cos(th),np.sin(th)])
  h=A*d; Q=h@h
  rmax=1/sqrt(Q)
  def f(r,i):
   z=sqrt(max(0,1-Q*r*r));return T(e*r*h[i],(l1,l2)[i])-T(e*z,1.)
  r=min(brentq(lambda r:f(r,i),1e-12,rmax*(1-1e-14),xtol=1e-13) for i in (0,1))
  return r*r/(1+sqrt(max(0,1-Q*r*r)))
 # integrand kink near pi/4; adaptive quad
 val,err=quad(integrand,0,pi/2,epsabs=2e-10,epsrel=2e-10,points=[pi/4],limit=200)
 return 2/pi*np.prod(A)*val,2/pi*np.prod(A),err

sets=[('golden',phi,phi**2),('power',1.5,2.25),('integer',2.,3.),('near',1.1,1.2),*[(f'random{i}',*sorted(rng.uniform(1.25,3,2))) for i in range(3)]]
for name,a,b in sets:
 rows=[]
 for e in [1e-2,1e-4,1e-6,1e-8,1e-10]:
  p,pred,err=prob(e,a,b);rows.append((e,p,pred,err));assert p>0 and err<1e-7
 exp=a+b-2
 measured=np.log(rows[-1][1]/rows[-2][1])/np.log(rows[-1][0]/rows[-2][0]);ratio=rows[-1][1]/rows[-1][2]
 print(name,a,b,'prob',rows[-1][1],'ratio',ratio,'exponent',measured,'target',exp,'quaderr',max(r[3] for r in rows),flush=True)
 assert abs(measured-exp)<.01 and abs(ratio-1)<.02
# exact symmetry control: equal rates => all directions equally likely, direct random launch
v=rng.normal(size=(300000,3));v/=np.linalg.norm(v,axis=1)[:,None];w=np.abs(v)*.1
for name,a,b in [('equal',1.,1.),('golden',phi,phi**2),('power',1.5,2.25),('random',sets[-1][1],sets[-1][2])]:
 l=np.array([a,b,1.]);om=np.hypot(l,w);ts=np.arcsinh(sinh(1)*om/w)/om;obs=np.mean(np.argmin(ts,axis=1)==2);pred=1/3 if name=='equal' else prob(.1,a,b)[0]
 print('ensemble',name,obs,pred,flush=True);assert abs(obs-pred)<6*sqrt(pred*(1-pred)/len(v))+2/len(v)
# independent Newton integration on 18 launch channels, compare event time and energy
max_t=max_E=0.
for a,b in [(phi,phi**2),(1.5,2.25),(sets[-1][1],sets[-1][2])]:
 for e in [.01,.0001]:
  direction=rng.normal(size=3);direction/=np.linalg.norm(direction)
  for l,vel in zip([a,b,1.],np.abs(direction)*e):
   def rhs(t,z):
    x,u=z;h=np.tanh(x);return [u,l*l*h*(1-h*h)]
   def hit(t,z):return z[0]-1
   hit.terminal=True;hit.direction=1
   s=solve_ivp(rhs,(0,T(vel,l)+1),[0,vel],events=hit,rtol=2e-12,atol=2e-14,max_step=.03,method='DOP853');assert s.success and len(s.t_events[0])==1
   er=abs(s.t[-1]-T(vel,l));en=np.max(abs(.5*s.y[1]**2-.5*l*l*np.tanh(s.y[0])**2-.5*vel**2));max_t=max(max_t,er);max_E=max(max_E,en);assert er<1e-8 and en<1e-10
print('max ODE time/energy',max_t,max_E,'all assertions passed')
~~~

Manager handoff: multiple physical unstable rates generate a sum of rate-ratio deficits in a genuine first-hit probability; the half-power dependence of a single threshold is not universal. This is conventional separable Hamiltonian escape and not a substantial new fundamental physical discovery or broad RH falsification. No notification. Next distinct question: weak reciprocal coupling of these channels with preparation restricted to fixed total energy; determine whether nonlinear forcing of a fast mode destroys the shrinking slow-channel region, and whether rate-only exponent survives. Avoid repeating separable rate sweeps. P1/G1 OPEN. Previous research, protected workflows and schedules unchanged.
