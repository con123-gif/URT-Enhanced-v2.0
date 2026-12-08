# C162 — independent crossing-flux return-clock certificate (2026-12-08)

Manager handoff; P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped integrable Hamiltonian result and finite numerical tests. C161 (6278c129bc5582cf3a2f28fc763d49008f8717e0) recommended pivot from contacts. M159 BOARD blob 540f00d5a92bdc23b5b7cf36534560470833cac8 provides coupled saddle Floquet law and measured recurrence, not the stationary flux distribution below. Reviewed AGENTS a45bff80, opening state 91e1c96f, opening log 4fccb595, protocol ca67d897, continuity 61459cfd, latest unrelated Cathedral CI 48031914948 PASS before this work. Searched full manager board for microcanonical, crossing flux, return-time distribution, length-biased and flattened saddle. M129/M130 collision event ensembles and M141 crossing geometry differ; no claim of historical or literature novelty, auxiliary and prior full conversation retrieval incomplete. Dedicated RH lane; no native Cathedral operator, gates, protected files or schedules changed.

Hypothesis: a conservative near-saddle clock produces an apparent statistical temporal scale without arithmetic input; test whether logarithmic periods and energy conservation uniquely determine the event spectrum. Independently audit M159 uncoupled rotation periods and extend to generic saddle powers, stationary flux preparation and IID random-gap null. No primes or zeta amplitudes enter dynamics. This is a new statistical observable, not another coupled pendulum sweep.

Take autonomous nondimensional H=p^2/2+J^2/2-W(q), W=(1-cos q)^r[1+b(1-cos q)], r>=1,b>=0; q,theta are angles, J conjugate to cyclic theta. Physical energy unit V0 and equal chosen inertias I imply physical time unit sqrt(I/V0). Force qddot=W'(q), theta'=J; energy and rotor momentum conserved. At fixed total H=h>0, choose positive rotations d=h-J^2/2>0. Microcanonical section q=pi,p>0 has Liouville crossing flux p delta(H-h) dp dJ dtheta. Integration over positive p gives exactly dJ dtheta, since dH/dp=p. Conditional on rotating orbits, J uniform on (-sqrt(2h),sqrt(2h)) and theta uniform. Hence for 0<x<h,
F_d(x)=P(d<=x)=1-sqrt(1-x/h) ~ x/(2h).
This is a stationary event ensemble, NOT arbitrary-time or ergodic sampling along a single trajectory. For fixed d each return gap is deterministic, equal to T(d)=sqrt(2) int_0^pi dq/sqrt(d+W(q)). T strictly decreases in d; therefore P(T>=T(x))=F_d(x) exactly. Arbitrary-time weighting of this ensemble instead weights each orbit by T(d), so one must not conflate event and residence statistics. M159 uncoupled formula is recovered at r=1,b=0: T=2K(m)/sqrt(1+d/2), m=1/(1+d/2) in the SciPy parameter convention.

For r=1,b=0, K(m)=log(4/sqrt(1-m))+o(1) as m approaches one, or directly split the endpoint integral; T=log(32/d)+o(1). Thus the stationary crossing survival is (16/h) exp(-T)(1+o(1)). For b>0,r=1, the difference T_b-T_0 tends to a finite constant D_b: the difference of inverse square roots is bounded by O(q) near zero (W_b-W_0=O(q^4), W_0 comparable to q^2) and bounded away from zero, so dominated convergence. This changes prefactor by exp(D_b) but not unit exponent. In physical units exponential rate is sqrt(V0/I), not a universal dimensional constant.

For r>1, set q=sqrt(2) d^(1/(2r)) x and nu=(r-1)/(2r)>0. W(q)~(q^2/2)^r near zero. Then d^nu T(d) -> 2 int_0^infty dx/sqrt(1+x^(2r)) = C_r=Beta(1/(2r),1/2-1/(2r))/r. Justification: 1-cos q >= 2 q^2/pi^2 on [0,pi], so rescaled integrand bounded by constant*(1+x^(2r))^-1/2, integrable for r>1, extend integrand by zero past rescaled upper limit. Pointwise limit and dominated convergence apply. Consequently P(T>t) ~ C_r^(1/nu)/(2h) t^(-1/nu) in nondimensional time. Survival exponent = 2r/(r-1), tunable by local saddle shape; b changes subleading terms only. No spectral lines selected by this pooled law; a fixed orbit still has one period and harmonic comb. A broad ensemble gap histogram does not imply a broad single-trajectory spectrum. This is an exact counterexample to universality from energy conservation and generic recurrence alone, not a falsification of all RH-as-physics mechanisms.

Bench discriminator: calibrated conservative torsional pendulum plus free rotor at fixed total energy; sample angular momentum uniformly over rotating section flux, measure first return intervals at q=pi, compare ordinary quadratic and flattened saddle potentials. Change inertia at fixed potential to check time scaling. Repeat within each launch to distinguish ensemble tail from temporal noise. Real damping, nonanalytic/fractional idealized potentials, section preparation and near-saddle finite-time censoring matter.

Executed local Python NumPy/SciPy, /tmp/c162.py, OPENBLAS_NUM_THREADS=1. Six potentials, 30 near-saddle quadratures, 24 final independent velocity-Verlet trajectories (three returns each), 400000 seeded flux preparations and 60000 IID exponential-gap controls. Initial coarse integration for r=3 exceeded preselected .01 period-difference threshold; reduced both time steps globally from .005/.0025 to .00125/.000625 without relaxing assertions. All final assertions passed. Max fine period absolute error .00110741454463, max fine energy error 7.66480688186e-6; max coarse energy error 3.06593169948e-5. Fine within-orbit gap CV <=4.38e-12 (not an enclosure; correlated numerical error can shift every period). At r=1,b=0 the small-d normalized crossing tail F_d(d) exp(T) tends to 18.93491124 =16/.845; at b=.7 it tends to 7.88954635, with both final log slopes numerically 1.00000000. For r=1.5,2,3 and random r=1.3147484922901118,b=.31002745181390684, final d^nu*T/C ratios .99640734,.99999989,1.00009585,.97762016 and final finite-d survival exponents 5.96756918,3.99999643,3.00055797,8.10465564 versus exact limits 6,4,3,8.35427984. The fractional random potential converges slowly; no fine finite-d equality claimed. Flux thresholds d=.001,.01,.1,.4 predicted .000591891,.005934771,.061034183,.274309144 vs measured .00055,.0059775,.060845,.2742175; standardized deviations -1.0893,.3518,-.4998,-.1299. These tests use exact flux preparation, not evidence of spontaneous ergodicity. Random IID matched-mean gaps have CV .98036..1.00656, unlike the fixed autonomous orbit. No coupled recurrence tested this cycle; the uncoupled result is an independent controlled null for M159, not an audit of its long coupled trajectories. No measured arithmetic spectrum, no laboratory or independent CI validation. One RNG seed, selected nondimensional H and material potentials, finite precision, no rigorous numerical enclosures. No substantial fundamental discovery or decisive broad falsification; no notification.

Replay (executed, final):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import beta,ellipk
H=.845
rng=np.random.default_rng(162)
models=[(1.,0.),(1.,.7),(1.5,0.),(2.,0.),(3.,0.),(rng.uniform(1.2,2.8),rng.uniform(.1,1.))]
def w(q):return 2*np.sin(q/2)**2
def W(q,r,b):return w(q)**r*(1+b*w(q))
def force(q,r,b):return np.sin(q)*(r*w(q)**(r-1)+b*(r+1)*w(q)**r)
def period(d,r,b):
 scale=np.sqrt(2)*d**(1/(2*r))
 def integr(u):
  q=scale*np.expm1(u)
  return np.sqrt(2)*scale*np.exp(u)/np.sqrt(d+W(q,r,b))
 return quad(integr,0,np.log1p(np.pi/scale),epsabs=1e-10,epsrel=2e-12)[0]
def tail(d):return (d/H)/(1+np.sqrt(1-d/H))
def orbit(d,r,b,h):
 q=np.pi;p=np.sqrt(2*(d+W(q,r,b)));J=np.sqrt(2*(H-d));t=0.;prev=0.;ts=[];maxE=0.;target=q+2*np.pi
 while len(ts)<3:
  ph=p+.5*h*force(q,r,b);qn=q+h*ph;pn=ph+.5*h*force(qn,r,b)
  if qn>=target:
   ts.append(t+h*(target-q)/(qn-q));target+=2*np.pi
  q,p=qn,pn;t+=h
  maxE=max(maxE,abs(.5*(p*p+J*J)-W(q,r,b)-H))
  assert t<10000 and p>0
 return np.diff([0]+ts),maxE
J=rng.uniform(-np.sqrt(2*H),np.sqrt(2*H),400000);ds=H-J*J/2
for r,b in models:
 dvals=np.array([1e-4,1e-6,1e-8,1e-10,1e-12]);T=np.array([period(d,r,b) for d in dvals])
 if r==1:
  from scipy.special import ellipkm1
  if b==0:
   ref=2*ellipkm1(dvals/(2+dvals))/np.sqrt(1+dvals/2);assert max(abs(T-ref))<1e-8
  slope=np.diff(T)/np.log(100);assert abs(slope[-1]-1)<1e-6
  print('log',r,b,'T',T,'increments',slope,'tail_times_exp',tail(dvals)*np.exp(T))
 else:
  nu=(r-1)/(2*r);C=beta(1/(2*r),.5-1/(2*r))/r
  ratio=T*dvals**nu/C
  slopes=-np.diff(np.log(tail(dvals)))/np.diff(np.log(T))
  print('power',r,b,'expected exponent',1/nu,'C',C,'ratio',ratio,'measured exponent',slopes)
  assert abs(ratio[-1]-1)<.12
 for d in [.02,.08]:
  ref=period(d,r,b);co,e=orbit(d,r,b,.00125);fi,ef=orbit(d,r,b,.000625)
  err=max(abs(fi-ref));assert err<.01 and ef<.001 and max(abs(fi-co))<.01
  print('orbit',r,b,d,'ref',ref,'err coarse/fine',max(abs(co-ref)),err,'energy',e,ef,'CV',np.std(fi)/np.mean(fi))
for d in [.001,.01,.1,.4]:
 expected=tail(d);actual=np.mean(ds<=d);z=(actual-expected)/np.sqrt(expected*(1-expected)/len(ds));assert abs(z)<5
 print('flux',d,expected,actual,z)
for r,b in models:
 ref=period(.02,r,b);g=rng.exponential(ref,10000);print('random gaps',r,b,'CV',np.std(g)/np.mean(g))
print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: M159 and C162 separate local saddle exponent, ensemble event survival and individual temporal spectral lines. Do not repeat uncoupled saddle sweeps. For manager's next scale-symmetry mechanism, independently certify physical spectral scale and verify boundary/regularization dependence; compare against the same crossing-versus-time-sampling distinction if relevant.