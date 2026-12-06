# PS95 — modular ray return time versus endpoint stretching: distinct exact moment thresholds

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped ray geometry, invariant measure and moment convergence; P1/G1 OPEN. No claim of novel literature theorem, RH proof, wave resonance or laboratory discovery. Manager audit requested. No routine notification.

Preflight: root AGENTS, manager BOARD M104, PS94 at e2553a00cee92ab7867409e5134cc04c685b901d, state 91e1c96f, log 4fccb595 tail, protocol ca67d897, continuity 61459cfd, CI summary 89acc8a1 (2026-12-06 02:21, fa5da4c, unrelated PASS); project AGENTS 404. Searched board for continued fractions, Gauss map, Farey (no hits), exponential wall (prior e26794b3), inverse-square scaling (M5), modular orbit lengths and trace proxies (prior), and Doppler (prior). Recovered Dec 1 07:24 discussion of golden modular matrix A with eigenvalues phi^±2 and length 4log phi, Nov 30 18:57 cusp threshold distinction, Dec 1 13:30 scattering normalization, Dec 1 14:16 golden tunnel phase. These are prior context, not re-certified here; complete historical transcripts and receipts remain missing. Do not conflate this result with PS13 zeta scattering or PS94 deformable funnel. The previously selected golden orbit is not a new finding. Separate RH mission supersedes Cathedral queue; no old files, registry, workflows, gates, board or schedules edited.

## Native conservative model

Use ray optics (geometric-optics limit, no diffraction) on the modular hyperbolic quotient, or the corresponding reflecting billiard with orientation reversal identified. Metric ds²=ell²(dX²+dY²)/Y². Ray speed c fixed, physical time = ell/c times dimensionless hyperbolic arclength. The modular quotient is investigator-selected, not spontaneously produced by mechanics. Geodesic Hamiltonian H=Y²(p_X²+p_Y²)/(2m ell²) is conserved for a massive ray analogue, with energy-preserving isometric identifications. For a light ray, fix speed and use arclength flow instead. No prime energies, zeta frequencies, gain or time-varying forcing enter. Standard cross section and continued-fraction coding: Arnoux–Schmidt, Cross sections for geodesic flows and alpha-continued fractions, https://doi.org/10.1088/0951-7715/26/3/711; Series coding summarized at https://doi.org/10.1112/jlms.70588. The following derivation uses endpoint geometry and explicit invariant measure, not a claimed equality of every conventional suspension roof.

Section endpoints u=-1/y, v=x with 0<x,y<1, forward orientation u to v. Inversion z->-1/z takes endpoints to y and -1/x and the section crossing to (0,sqrt(y/x)). Follow leftward arc to X=-a, a=floor(1/x). Translation by a and reflection give the new section endpoints -1/Y1, X1 with X1=1/x-a, Y1=1/(a+y). Intermediate translated crossings do not qualify: the reflected forward endpoint remains >1. The reflecting billiard identifies the alternating orientation, whereas oriented modular flow toggles its section component. Rational endpoint exceptions have measure zero. On this reduced section the natural extension is F(x,y)=(X1,Y1).

For semicircle endpoints A=-1/x and B=y, hyperbolic arclength difference between two points on it is half the absolute log ratio of (horizontal coordinate-A)/(B-horizontal coordinate). Therefore the physical dimensionless return length is
tau = (1/2) log[1/(x y X1 Y1)] = (1/2) log[(a+X1)(a+y)/(X1 y)].
The two section heights are h0=sqrt(y/x), h1=sqrt(X1(a+y)); independent distance check uses cosh(tau)=1+(a²+(h1-h0)²)/(2 h0 h1).

The forward endpoint derivative observable is instead r=log|dX1/dx|=-2log x. It is dimensionless log stretching, not elapsed time or energy. With D=1+xy, D1=1+X1Y1, D1/D=Y1/x, define B(x,y)=0.5 log(y/x)-log D. Direct substitution gives the exact cohomology
tau = r + B(F(x,y))-B(x,y).
The boundary term B is unbounded. It cannot be discarded for one-flight exponential moments even though it telescopes for finite orbit sums. No assertion of long-time large-deviation equality follows from this identity.

## Two different thresholds in the SAME conservative geometry

Invariant section density dmu=dx dy/[ln2 (1+xy)²]. It integrates to 1; branch Jacobian absolute value Y1²/x² and D1/D=Y1/x give preservation. The branches tile the image by Y1 in (1/(a+1),1/a), so the map is invertible away from branch endpoints. Both coordinate marginals have density 1/[ln2(1+x)]. Thus E r=E tau=pi²/(6 ln2); the latter follows from invariance and integrability of each log. The common mean is NOT equality of distributions.

P(a=n)=ln(1+1/[n(n+2)])/ln2; all positive integers occur. Composite n=6 has probability 0.02974734339405203. The log endpoint stretching exponential moment is E exp(s r)=int_0^1 x^(-2s) dx/[ln2(1+x)], finite iff s<1/2, logarithmically divergent at 1/2.

Change variables x=1/(a+X1), giving dmu=dX1 dy/[ln2 (a+X1+y)²] on each branch. For s>=0,
E exp(s tau) = (1/ln2) sum_(a>=1) int_0^1 int_0^1 [(a+X1)(a+y)/(X1 y)]^(s/2) / (a+X1+y)² dX1 dy.
For fixed 0<=s<2 the a-th term is bounded above and below by positive constants depending only on s times a^(s-2); endpoint integrals int_0^1 z^(-s/2) dz are finite. For s>=2 even a fixed branch diverges; for s<0 both moments bounded by one. Thus flight-length exponential moment finite iff s<1, logarithmically divergent at 1. In physical time its inverse-time threshold is c/ell, whereas r has no physical-time unit. Neither threshold is an energy dissipation rate. The ordinary 1/4 spectral edge of a scalar cusp Laplacian is a separate observable; the ray computation does not establish poles, zeta zero modes, finite-frequency scattering, or RH.

The branch fixed points x=y=1/lambda_a, lambda_a=(a+sqrt(a²+4))/2, yield tau=r=2log lambda_a and forward derivative lambda_a². The a=1 golden orbit is the smallest among these constant-digit branch lengths; in the oriented double-return convention its length is 4log phi, agreeing with prior Dec 1 context. It is unstable in forward endpoint coordinate. The measure of k successive a=1 digits is bounded by cylinder interval length divided by ln2; length=1/(F_(k+1)F_(k+2)) from the determinant of iterated inverse branch x->1/(1+x) (F_1=F_2=1). Hence the golden periodic orbit does not attract a positive-measure stationary population. No claim about all other periodic orbit length ordering beyond constant-digit family. It is geometrically selected by the given quotient, not a universal golden frequency.

Controls: independently randomize branch integer with normalized power law P(a)=a^(-q)/sum a^(-q), q>1, and take X1,y independent uniform; x=1/(a+X1). These are different prepared ensembles of the SAME one-flight geometric rays, NOT stationary invariant measures of the modular flow, and not different autonomous geometries. For stretch moment their critical exponent is (q-1)/2; for actual length it is min(q-1,2), with divergence at equality. This follows by the same comparison, now using a^(2s-q) and a^(s-q), respectively, plus endpoint factors. In particular randomized q=2 has the same two thresholds as the invariant physical section, without its exact deterministic correlations. q=1.5 and 2.5 shift thresholds. No inference of new physics from fitted exponents. No arithmetic input besides the global modular identifications, which are themselves arithmetic geometry.

Falsifiable physical prediction: launch many independently prepared ray pairs into a calibrated negative-curvature billiard realizing the modular triangle, record both forward-endpoint magnification and actual arclength between the indicated section crossings. Measure the endpoint coordinates by geometric extrapolation, use calibrated ell and c, compare sample moment sums truncated by digit with the exact predicted divergence classes. Select invariant section injection, then independently randomized q=1.5,2,2.5 injection as controls; retain equal ray speed, same geometry, no weighting by primes. The common mean and distinct moment singularities are testable separately. Finite cusp height, finite aperture, wave diffraction and loss truncate or invalidate infinite-tail estimates; actual ray instrument and finite-frequency wave system not built. No claim of universal time threshold or new law.

## Local executed receipt

NumPy/SciPy in container, seed 951206; 300000 independent initial pairs drawn from exact invariant density via inverse CDF, one deterministic map application per pair (not a long orbit or a mixing experiment). All assertions passed. Max absolute hyperbolic distance discrepancy 1.77636e-15, cohomology discrepancy 3.10862e-15. Marginal empirical midpoint-CDF discrepancy x,y,X1,Y1 respectively .00170782,.00158126,.00193452,.00074977; mean tau 2.37351880, mean r 2.37573581, theory 2.37313822. Observed digit 6 fraction .0297466667. Means are Monte Carlo estimates, not precision bounds; the geometric identity and moment convergence proved above do not rely on sampling.

12 quadrature sweeps (six s values and two orders 16/32) for native and three random power-law ensembles. Digit cutoffs 100,1000,10000. Endpoint power singularities removed by explicit substitution for tau. Max normalized quadrature order difference 3.31522e-7; not a rigorous quadrature error bound. Native truncated [stretch moment, flight moment] at three cutoffs:
s=.4: [3.546505,2.782327], [4.596549,2.957781], [5.264611,3.002317].
s=.5: [5.672425,3.763038], [8.968667,4.110104], [12.288001,4.220902].
s=.6: [9.683709,5.197487], [20.213715,5.893004], [36.999441,6.172273].
s=.9: [67.017306,15.910782], [446.948197,22.058664], [2851.307606,26.971502].
s=1: [138.597079,24.511026], [1433.726374,37.721508], [14414.662408,51.001436].
s=1.1: [294.732053,39.114431], [4770.555092,68.203989], [75827.487186,104.991837].
At s=.6 and cutoff 10000 control q=1.5 [345.577382,12.565632], q=2 [17.193826,4.157662], q=2.5 [3.444469,3.072982]. The code prints full control table. No empirical exponent fit used. Fixed a=1,2,3,4,5,6,10 checked; derivative at golden point 2.61803399, return length .96242365. The selected quotient, section, random ensemble exponents, cutoff and seed are investigator choices. No finite-frequency scattering, autonomous topology formation, long-time stationary spectrum, independent audit or CI execution.

Replay (executed):
~~~python
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import zeta
rng=np.random.default_rng(951206)
N=300000
x=np.expm1(np.log(2)*rng.random(N)); u=rng.random(N);y=u/(1+x-x*u)
a=np.floor(1/x);X=1/x-a;Y=1/(a+y)
tau=.5*np.log((a+X)*(a+y)/(X*y)); stretch=-2*np.log(x)
D=np.log1p(x*y); DD=np.log1p(X*Y)
B=.5*np.log(y/x)-D; BB=.5*np.log(Y/X)-DD
h0=np.sqrt(y/x);h1=np.sqrt(X*(a+y));geo=np.arccosh(1+(a*a+(h1-h0)**2)/(2*h0*h1))
e1=np.max(abs(tau-geo));e2=np.max(abs(tau-stretch-BB+B))
assert e1<1e-10 and e2<1e-10
cdf=lambda v:np.log1p(v)/np.log(2)
ks=lambda v:np.max(abs(cdf(np.sort(v))-(np.arange(N)+.5)/N))
print('geometry,coboundary',e1,e2,'marginal KS',*[ks(v) for v in [x,y,X,Y]])
print('mean flight and stretch',tau.mean(),stretch.mean(),'theory',np.pi**2/(6*np.log(2)))
for d in [1,2,3,4,5,6,8,10,100]:
 f=np.mean(a==d);p=np.log1p(1/(d*(d+2)))/np.log(2);print('digit',d,f,p)
for s in [.4,.5,.6,.9,1.,1.1]:
 def calc(nq):
  z,w=leggauss(nq);z=(z+1)/2;w=w/2;t=z**(1/(1-s/2));w0=w/(1-s/2)
  cuts=[100,1000,10000];out=[];R=T=0.;C={q:np.zeros(2) for q in [1.5,2.,2.5]}
  for start,end in zip([1,101,1001],cuts):
   for l in range(start,end+1,128):
    d=np.arange(l,min(l+128,end+1),dtype=float)[:,None];U=d+z
    R+=np.sum(w*(U**(2*s-1)/(U+1)))/np.log(2)
    V=d+t;vt=w0*V**(s/2);den=(d[:,:,None]+t[None,:,None]+t[None,None,:])**2
    T+=np.sum(vt[:,:,None]*vt[:,None,:]/den)/np.log(2)
    rr=(w*U**(2*s)).sum(axis=1);tt=vt.sum(axis=1)**2
    for q in C:
     p=d[:,0]**(-q)/zeta(q,1);C[q]+=np.array([p@rr,p@tt])
   out.append([R,T,*np.concatenate([C[q] for q in C])])
  return np.array(out)
 v=calc(16);vv=calc(32);err=np.max(abs(v-vv)/np.maximum(1,abs(vv)));assert err<1e-5,(s,err)
 print('moment',s,'100,1000,10000',vv.tolist(),'ref',err)
 if s==.6:assert vv[-1,0]/vv[-2,0]>1.3 and vv[-1,1]/vv[-2,1]<1.1
 if s==1.1:assert vv[-1,1]/vv[-2,1]>1.1
print('golden and other fixed branches')
for a0 in [1,2,3,4,5,6,10]:
 lam=(a0+np.sqrt(a0*a0+4))/2;z=1/lam;assert abs(1/z-a0-z)<1e-12
 print(a0,2*np.log(lam),lam**2)
print('all assertions passed')
~~~

Note: scipy.special.zeta(q,1) only normalizes the independently chosen power-law probability distribution; it is not evaluated at RH zeros and supplies no dynamical spectrum. The word zeta in this line can equivalently be replaced by the sum over all positive integers. Conventional continued-fraction/geodesic dynamics, not evidence of an arithmetic-specific fundamental law.

Manager audit: verify section orientation convention, physical return length vs log derivative, unbounded coboundary and both moment convergence endpoints, ensemble-vs-dynamics distinction, and earlier golden double return convention. RESUME HERE: next attempt a finite-frequency scalar wave measurement on a truncated modular billiard with calibrated boundary and direct comparison to the independently derived ray flight-time distribution. Do not infer wave poles from ray moments or repeat generic moment sweeps. If exact wave geometry cannot be implemented, derive a falsifiable high-frequency observable with explicit approximation bounds or mark open. No notification threshold met.
