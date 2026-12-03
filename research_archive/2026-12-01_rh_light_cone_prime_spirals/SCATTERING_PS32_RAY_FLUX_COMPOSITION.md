# PS32 — autonomous modular ray flux: multiplication is a continuant, not a product of winding labels
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped canonical map and ray probability identities; P1 OPEN. Manager audit requested. No user notification: established continued-fraction dynamics, no new fundamental law.

Continuity: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD b0acfa73 (M38), SCATTERING.md 9a87e999 (PS7), PS31_SPATIAL_AVERAGE (commit dcfce5d7792ff9ffffc89df493503c1d4a653d3d) retrieved. PS31 excluded direct equality of spatial-average hyperbolic closed-orbit wavefronts to prime-log arrival lengths. This run addresses open ray packets rather than PG's primitive periodic orbit assignment. Board retains the earlier rotor handoff, but PS23–24 and subsequent scattering reports retired generic torque and receiver sweeps; chose PS31's multiplicative composition next step, not another rotor sweep. No edits to BOARD, old files, workflow, gates or schedules. Full 23 Nov–1 Dec transcripts and unrelated Cathedral queues not fetched. Source anchor for modular geodesic coding and Liouville natural extension: Arnoux–Schmidt, Nonlinearity 26 (2013) 711, https://doi.org/10.1088/0951-7715/26/3/711 and their survey https://doi.org/10.1112/jlms.70588. These facts are established; no priority claim.

## Independent physical ray model and measured flux
Take unit-speed geodesics of curvature -1/ell^2, ray/eikonal limit of scalar waves of wavelength much less than ell. Speed c fixes physical time ell/c times dimensionless geodesic length. The modular identification provides the Gauss section map in natural-extension coordinates x,y in (0,1):
 a=floor(1/x), X=1/x-a, Y=1/(a+y).
Here a is an observed winding/coding digit, not a prescribed prime factor. Gauss coding arises from prescribed modular gluing, not independently generated gluing. Invariant section area dx dy/(1+xy)^2 has total ln 2. Define v=y/(1+xy) so canonical section area is dx dv, domain 0<v<1/(1+x). Then
 X=1/x-a, V=x-x^2 v.
Derivative determinant on each smooth branch is (+1), since X_x=-1/x^2, X_v=0, V_v=-x^2. Inverse x=1/(a+X), v=(x-V)/x^2. Branch images tile the domain (equivalently Y in (1/(a+1),1/a)); normalized uniform area is preserved. On the physical energy shell this is Liouville ray flux, not dissipation or coherent complex scattering amplitudes. No frequency list supplied. For uniform section area density, initial x density 1/((1+x)ln2); observed one-digit flux fraction
 P(a)=log((a+1)^2/[a(a+2)])/ln2.
 Tail P(a>=m)=log(1+1/m)/ln2. At high a, P(a)~1/(a^2 ln2). The square root is a packet energy norm for separated channels, NOT a claimed coherent amplitude or phase. Actual physical probability sum converges: its amplitude norm scales as 1/a, not 1/sqrt(a). More generally the artificial weighting sum a^(-2 sigma) changes convergence at sigma=1/2 for ALL integer labels, not a selected flux law. No RH threshold or pole exclusion follows.

## Exact path composition and nonindependence
For a word a1,...,an, inverse branch x=(p_n+p_(n-1)z)/(q_n+q_(n-1)z), 0<z<1; p_-1=1,p_0=0,q_-1=0,q_0=1; p_j=a_j p_(j-1)+p_(j-2) and similarly for q. Determinant magnitude 1. Thus interval width =1/[q_n(q_n+q_(n-1))]. Its flux is the integral of the above x density, i.e. abs(log[(1+u)/(1+w)])/ln2 for endpoints u=p_n/q_n,w=(p_n+p_(n-1))/(q_n+q_(n-1)). Bounds: 1/(4 ln2 q_n^2) <= P(word) <= 1/(ln2 q_n^2) because q_(n-1)<=q_n and density between 1/(2 ln2) and 1/ln2. At each fixed depth the countably many disjoint intervals partition (0,1) up to a null set. Total flux is exactly one, not an Euler product. Absolute inverse derivative (q_n+q_(n-1)z)^-2 is the ray bundle projection Jacobian; its logarithm measures transverse magnification, not necessarily physical travel time on the chosen section.

Composition has exact history-dependent correction:
 log q_n - sum_j log a_j = sum_j log(1+q_(j-2)/(a_j q_(j-1))).
Each term >=0, bounded by ln2, strictly positive from second digit onward. In particular q_2=ab+1. One cannot identify the winding product ab as the composed magnification, even in a fully conservative model. The correction cannot be removed by a single scale offset per event: for pair (1,1) it is log2 and for (a,a) it tends to zero. All-ones sequence has golden growth (Fibonacci continuant), not a universal winding multiplier. The correction survives independent digit controls (below); no arithmetic-specific dynamical law inferred. No exact temporal phase or zeta amplitude claim. More rigorous asymptotic result is possible via Gauss ergodicity, but not needed for this finite experimental discriminator.

## Controls and executable receipt
Controls: shuffle each observed digit row independently across initial rays, preserving empirical marginals while destroying sequential dependence; iid integer Zipf(2) draws have generic a^-2 law. Both iid limits can be realized as conservative generalized baker maps on a unit square: branch interval [l_a,l_a+p_a], X=(x-l_a)/p_a,V=l_a+p_a v, determinant +1, images partition square. These are abstract ray-section controls, not matched physical modular surfaces; applying the same continuant recursion to their digits is a diagnostic, not their native magnification. No fitted constants. Physical test: launch calibrated uniform Liouville ray flux on modular section, record first two section winding labels and outgoing beam area/magnification, compare joint fraction P(1,1)=log(10/9)/ln2? IMPORTANT: exact endpoints for (1,1) are 1/2 and 2/3; ratio (1+2/3)/(1+1/2)=10/9, yes. Relative to independent marginals ratio .882424893. Finite wavelength, ray packet diffraction, interference, aperture and experimental ray preparation not modeled. A wave realization needs a finite spot and high-frequency convergence study.

Executed local container NumPy, N=300000 independent uniform canonical-section preparations, seed 20261203. 300000 forward/inverse map checks: max x error 1.11e-16, v error 2.3314e-11, determinant error 1.11e-16; all V inside target domain. Six pair probabilities analytic vs measured, standard-error deviations and ratio to independent marginals:
(1,1) .1520030934 .1521766667 .265 .8824248934
(1,2) .07038932789 .07069666667 .658 .9980727502
(2,1) .07038932789 .07066000000 .580 .9980727502
(2,2) .02914634566 .02900333333 -.466 1.0094145175
(3,4) .00529429967 .00528000000 -.108 .9654865146
(10,10) .00011708761 .00011666667 -.0213 .8168287002
Exact finite enumeration depth 1,2,3 and max digit A=8,16,32: retained flux at depth3 .6025737677,.7698442226,.8754885417 vs independent .6097935185,.7724527997,.8762786899. Missing flux is truncation, not loss. For m=10,100,1000,10000, m^2 P(m) =1.1972642,1.4143376,1.4398147,1.4424066 approaching 1/ln2. Mean (log q_n - sum log a_j)/n for n=2,4,8: native .12244545,.15876607,.17864912; shuffled .12735439,.16403579,.18430695; Zipf .19801209,.24494334,.27293835. These are finite sampled diagnostics, not proof of asymptotic statistics. No coherent wave PDE, laboratory test, interval certification or CI execution. Floating forward map becomes unreliable at large depth, so depth capped at 8; long orbit precision not checked. 

Reproduction (executed local script, irrelevant dead diagnostic removed):
~~~python
import numpy as np
from math import log, log1p, sqrt
from itertools import product
rng=np.random.default_rng(20261203)
N=300000
x=np.exp2(rng.random(N))-1
v=rng.random(N)/(1+x)
a=np.floor(1/x).astype(np.int64);xp=1/x-a;vp=x-x*x*v
xr=1/(a+xp);vr=(xr-vp)/(xr*xr)
print('canonical',np.max(abs(x-xr)),np.max(abs(v-vr)),np.max(abs((-1/x**2)*(-x*x)-1)),np.min(vp),np.max(vp-1/(1+xp)))
assert np.max(abs(v-vr))<1e-8 and np.max(vp-1/(1+xp))<0
b=np.floor(1/xp).astype(np.int64)
def pword(w):
 p0,p1,q0,q1=1,0,0,1
 for a in w:p0,p1,q0,q1=p1,a*p1+p0,q1,a*q1+q0
 u=p1/q1; z=(p1+p0)/(q1+q0)
 return abs(log1p((u-z)/(1+z)))/log(2),q1
for w in [(1,1),(1,2),(2,1),(2,2),(3,4),(10,10)]:
 p,q=pword(w);p1,_=pword(w[:1]);p2,_=pword(w[1:]);obs=np.mean((a==w[0])&(b==w[1]));se=sqrt(p*(1-p)/N)
 print('pairs',w,p,obs,(obs-p)/se,p/(p1*p2));assert abs(obs-p)<5*se
for A in [8,16,32]:
 for n in [1,2,3]:
  ps=np.array([pword(w)[0] for w in product(range(1,A+1),repeat=n)])
  marg=sum(pword((j,))[0] for j in range(1,A+1))
  print('trunc',A,n,ps.sum(),marg**n,ps.sum()-marg**n)
for m in [10,100,1000,10000]:
 p,_=pword((m,));tail=log1p(1/m)/log(2)
 print('tail',m,m*m*p,m*tail,sqrt(p)*m)
for n in [2,4,8]:
 zz=x.copy();qprev=np.zeros(N);q=np.ones(N);prodlog=np.zeros(N);dd=np.zeros((n,N),dtype=np.int64)
 for j in range(n):
  aj=np.floor(1/zz).astype(np.int64);dd[j]=aj;zz=1/zz-aj;qprev,q=q,aj*q+qprev;prodlog+=np.log(aj)
 print('defect',n,np.mean((np.log(q)-prodlog)/n),np.quantile((np.log(q)-prodlog)/n,[.05,.5,.95]))
 for name,seq in [('shuffle',np.stack([rng.permutation(r) for r in dd])),('power',rng.zipf(2,size=dd.shape))]:
  q0=np.zeros(N);q1=np.ones(N)
  for row in seq:q0,q1=q1,row*q1+q0
  d=(np.log(q1)-np.log(seq).sum(axis=0))/n
  print(name,n,np.mean(d),np.quantile(d,[.05,.5,.95]))
~~~

RESUME HERE: P1 OPEN. Do not confuse Liouville flux with coherent amplitudes or continuants with independent prime labels. This excludes direct product composition of winding magnifications and shows an ordinary conservative geometry generates correlated integer labels with a nonarithmetic flux threshold. It does not exclude other physical laws or establish spontaneous arithmetic. Manager: audit invariant map and distinction between physical flux and artificial weighting; coordinate with PG to avoid periodic-orbit duplication. Next evaluate physical coherent packet propagation with independently calibrated detector and phase, or retire ray-label composition if no genuinely discriminating mechanism. No further generic rotor or static scattering-fit sweep.
