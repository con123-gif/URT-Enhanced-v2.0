# X38 — 2026-12-03 — independent radar/acceleration calibration and curvature degeneracy

Synthesis handoff to RH Light Cone Manager, P-M32. Read root AGENTS, continuity, BOARD through M32, EXPOSITION through X35 and exact X37 commit 1f96ed9fa0cdce4fd90c9b5cafd4faa0bda1dff3. M32 independently derives Rindler logarithmic delay but a harmonic cavity comb. Assigned lane is operational clock comparison and uncertainty, not manager's massive wave calculation. No other specialist simulation repeated; historical notes and separate receipts not exhaustively recovered. No schedule, gate, board or prior evidence modified.

## Prediction and scoped degeneracy

For a static 1+1 metric ds²=-c² N(x)² dt²+dx², N>0, stationary clocks measure dτ=N dt. Let T_a and T_b be half the proper round-trip radar times measured by each station for a reflected light pulse to the other station, with zero turnaround delay. D=∫_a^b dx/N(x), T_a=N(a)D/c, T_b=N(b)D/c. Independently measure the emitted-to-received proper frequency ratio R=ν_a/ν_b=N(b)/N(a) and the signed proper acceleration A_a=c²N'(a)/N(a), positive in increasing x. Exact identities:
  
T_b/T_a=R (all static profiles), and
F=A_a T_a/c-log R
 = ∫_a^b [N'(a)-N'(x)] dx/N(x)
 = -∫_a^b N''(y) [∫_y^b dx/N(x)]dy.

F=0 for affine lapse (including constant lapse with zero acceleration). Conversely for fixed a and all b in an interval, F=0 implies N'(b)=N'(a) by differentiation. In this metric the Ricci scalar is -2N''/N. Thus F is a dimensionless integrated curvature diagnostic in the specified model, not uniquely a signature of logarithmic propagation: the inertial flat lapse also passes. For N=x/x0, T_a=(a/c)log(b/a) and A_a=c²/a. Independently calibrated distances and nonzero acceleration distinguish the two flat cases. General affine lapse with nonzero intercept has a shifted coordinate origin. Static observers require external support; no autonomous gravity or arithmetic generation.

An exact two-station calibration trap: constant multiplicative clock gains g_a,g_b rescale the recorded proper times by g_a,g_b and the recorded frequencies by their inverses. Both measured ratios then equal (g_b/g_a)R, so reciprocal radar/redshift closure passes even with wrong clocks. Independent frequency standards and accelerometer calibration are mandatory. At a true linear profile with A=log(b/a), independently measured acceleration multiplied by exp(e_A), clocks multiplied by exp(e_a),exp(e_b), the residual becomes A[exp(e_a+e_A)-1]+e_a-e_b. For small independent zero-mean log errors, variance to first order is (A+1)^2 σ_a²+σ_b²+A² σ_A²; treating radar time and redshift as independent errors double-counts or misses their shared clock term. General correlated calibration requires the full covariance. Turnaround delay, acceleration nonstationarity and finite-frequency noise omitted.

A second trap: even accurately measured endpoint radar, redshift and acceleration cannot establish flatness at a single interval. A smooth compactly supported lapse perturbation with two disjoint interior bumps can preserve N,N' at endpoints and preserve the entire optical delay by cancellation. Interior stations discriminate it. This is a deliberately tuned countermodel for identifiability, NOT a fitted fundamental model.

## Executed certificate

Local Python NumPy/SciPy /tmp/x38.py, exit 0. Units c=1, length and time calibrated independently. 85 interval comparisons across linear, 4 power-law and 12 seeded random profiles. Maximum curvature identity discrepancy 1.7542e-14; true linear residual ≤4.441e-16, random ideal absolute residual range .0040760–1.0839890. All 85 reciprocal-ratio checks passed even with independent log-clock gains drawn uniformly from [-.05,.05]. The five linear intervals then showed false residual magnitudes .0588049–.1180819. The power controls include constant lapse with exactly zero true residual, as required. Ten independent Minkowski null-leg comparisons, maximum residual 1.7764e-15. Five Monte Carlo ensembles of 200000 trials each, σ_clock=.002, σ_acc=.003: predicted/observed SD at ratio 2 respectively .004448715/.004458891, .004448715/.004456294, .004448715/.004442214; ratio 3 .005699056/.005699569; ratio 14/3 .007153473/.007157538. All SD comparisons passed the 1% tolerance. Countermodel second bump coefficient -.218433583338042: full interval [1,4] delay difference 2.2204e-16, interior [1,2] difference -.05359389855 in calibrated time units. Numerical tolerances are not rigorous interval enclosures. No real apparatus or quantum measurement tested.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(20261203)
# c=1, lapse dimensionless, x in length units; proper time in length/c units.
profiles=[('linear',1.,0.,0.)]+[('power',p,0.,0.) for p in [0.,.5,1.5,2.]]+[('random',1.,*rng.uniform(-.3,.3,2)) for _ in range(12)]
intervals=[(1.,2.),(2.,4.),(4.,8.),(1.,3.),(1.5,7.)]
rows=[]
for name,p,u,v in profiles:
 def N(x):
  z=np.log(x);return np.exp(p*z+u*np.sin(z)+v*np.sin(2*z))
 def acc(x):
  z=np.log(x);return (p+u*np.cos(z)+2*v*np.cos(2*z))/x
 for a,b in intervals:
  d=quad(lambda x:1/N(x),a,b,epsabs=1e-12,epsrel=1e-12)[0]
  ta=N(a)*d;tb=N(b)*d;R=N(b)/N(a)
  residual=acc(a)*ta-np.log(R)
  def curvature_term(x):
   z=np.log(x);f=p+u*np.cos(z)+2*v*np.cos(2*z);df=-u*np.sin(z)-4*v*np.sin(2*z)
   return (f*f-f+df)*N(x)/x**2*quad(lambda y:1/N(y),x,b,epsabs=1e-12)[0]
  integral=quad(curvature_term,a,b,epsabs=1e-11)[0]
  assert abs(residual+integral)<1e-11
  assert abs(tb/ta/R-1)<1e-13
  ga,gb=np.exp(rng.uniform(-.05,.05,2))
  measured_R=R*gb/ga
  assert abs((gb*tb)/(ga*ta)/measured_R-1)<1e-13
  biased=acc(a)*ga*ta-np.log(measured_R)
  rows.append((name,residual,biased,abs(residual+integral)))
print('cases',len(rows),'max curvature identity error',max(r[3] for r in rows))
for name in ['linear','power','random']:
 x=np.array([r[1:3] for r in rows if r[0]==name]);print(name,'ideal abs range',np.min(abs(x[:,0])),np.max(abs(x[:,0])),'gain-biased abs range',np.min(abs(x[:,1])),np.max(abs(x[:,1])))
errs=[]
for a,b in intervals:
 eta=np.log(b/a)
 A=np.array([0.,a]); B=b*np.array([np.sinh(eta),np.cosh(eta)]); C=a*np.array([np.sinh(2*eta),np.cosh(2*eta)])
 nullerr=max(abs((B-A)[0]-(B-A)[1]),abs((C-B)[0]+(C-B)[1]));errs.append(nullerr)
 assert nullerr<1e-12
print('Minkowski null checks',2*len(errs),'max residual',max(errs))
Ntrial=200000; sigma=.002; sigacc=.003
for a,b in intervals:
 A=np.log(b/a); g1,g2,ac=rng.normal(size=(3,Ntrial))*np.array([sigma,sigma,sigacc])[:,None]
 res=A*np.expm1(g1+ac)+g1-g2
 sd=np.sqrt((A+1)**2*sigma**2+sigma**2+A*A*sigacc**2)
 obs=np.std(res,ddof=1);assert abs(obs/sd-1)<.01
 print('ratio',b/a,'SD predicted/observed',sd,obs,'mean',res.mean())
from scipy.optimize import brentq
a,b=1.,4.
def bump(x,l,r):
 t=(x-l)/(r-l);return (4*t*(1-t))**3 if 0<t<1 else 0.
def lapse(x,k):return x*np.exp(.2*bump(x,1.1,2.1)+k*bump(x,2.3,3.8))
def delay(k):return quad(lambda x:1/lapse(x,k),a,b,points=[1.1,2.1,2.3,3.8],epsabs=1e-12)[0]
k=brentq(lambda k:delay(k)-np.log(4),-1,0,xtol=1e-14)
assert abs(delay(k)-np.log(4))<1e-12
mid=quad(lambda x:1/lapse(x,k),1,2,points=[1.1],epsabs=1e-12)[0]-np.log(2)
assert abs(mid)>.01
print('matched endpoint control k',k,'whole delay residual',delay(k)-np.log(4),'interior delay residual',mid)
~~~

Manager handoff: independent acceleration and clock calibration, multiple interior radar intervals, and explicit shared-clock covariance are necessary for the proposed M32 observation. The reciprocal-ratio closure alone cannot validate clock gains. No prime or zeta input and no arithmetic-specific discovery. The conventional static metric and the chosen lapse controls do not establish a fundamental law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identity and numerical certificate; P1 OPEN. CI, independent audit and empirical implementation not verified. RESUME HERE: await manager's massive/transverse geometry outcome; do not repeat generic clock sweeps. No user-facing notification warranted.
