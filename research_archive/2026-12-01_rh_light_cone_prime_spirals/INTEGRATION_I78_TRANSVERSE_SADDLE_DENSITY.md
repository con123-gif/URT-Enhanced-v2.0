# P-I78 — transverse dynamics regularizes the local logarithmic spectral density (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped phase-volume theorem, executed local Python/SciPy count controls; independent audit requested. P1/G1 OPEN. Integration-owned supplement, not promotion before audit. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD f34bb1bd (M78 audit I77 and assigned multidimensional saddle), manuscript a90c2c7f, obligations f1b44be5, I77 f7d8abd4; unrelated Cathedral CI summary 9733439c PASS run 47454677866. Checked I77 count and prior I74–I76 saddle scopes. Full historical transcripts and exhaustive specialist auxiliary files not recovered. No literature novelty claim; ordinary semiclassical bracketing. All prior research, schedules, gates and protected workflows unchanged.

## Autonomous coupled Hamiltonian

Take physical coordinates X=ell x, Y=ell y, mass M, energy scale V0, L=ell sqrt(2 M V0)/hbar. Domain x in (-1,1) with Dirichlet walls, y in R, H/V0= -L^(-2)(partial_x²+partial_y²)+1-A(|x|)+B(|x|)y². A(u)=u^(2m)(1+a1(1-u²)), m>=1 integer, -1<a1<1; B(u)=1+b u², b>-1. A monotone, 0<=A<=1, A(u)~a²u^(2m), a=sqrt(1+a1). B smooth positive. The actual physical transverse frequency at fixed x is sqrt(2 V0 B/(M ell²)); b!=0 causes reciprocal coupling (classical x force contains -B' y² and transverse force -2B y). No imposed clock, primes, zeta or fitted amplitudes. Positive closed quadratic form, compact resolvent by confinement in y and bounded x; self-adjoint Hamiltonian generates unitary evolution preserving energy and norm. Classical analogue conserves energy, has no general separate transverse action for b!=0. Controls b=0, quartic/sextic, golden, random, flat A=0 and longitudinal free A=1 (transverse remains confined). Model chosen by investigator.

Let N_L(s) count eigenvalues <=1+s, s>=0. Then
    C(s)=lim_(L->infty) N_L(s)/L²
        = (2/(3pi)) int_0^1 (s+A(u))^(3/2)/sqrt(B(u)) du. (I78.1)
Proof: divide the x interval into strips. Impose internal Dirichlet (lower count) or Neumann (upper count), freeze A at strip min/max and B at strip max/min respectively by form order. Each strip of width d has product energies 1-A_i+(pi n/(L d))²+(2j+1)sqrt(B_i)/L, j>=0, n>=1 or >=0. For R=s+A_i>=0, count per strip equals
    (L d/pi) sum_(j>=0) sqrt((R-(2j+1)sqrt(B_i)/L)_+) + O(1+L R/sqrt(B_i))
where only energetically allowed j are counted; equality/zero modes included. Divide by L²; midpoint Riemann sum gives d R^(3/2)/(3pi sqrt(B_i)). Refine fixed strip partition after L limit. Both form bounds give (I78.1). This treats native x-dependent transverse stiffness, not a separability assumption on full H. At fixed L and E=dimensionless total energy -> infinity, the same strip sum divided by E^(3/2) gives L² d/(3pi sqrt(B_i)), since R=E-1+A_i, j count O_L(E), integral approximation error O_L(sqrt(E)) before multiplication. Refining partition after E limit yields N(E)~(2L²/(3pi)) E^(3/2) int_0^1 B^(-1/2). Thus high-energy count is a power law, not t log t under constant conversion from energy to frequency. This scoped obstruction does not encompass arbitrary unbounded geometry, channels or physical nonlinear dispersion.

## Local density versus its derivative

C'(0)=(1/pi) int_0^1 sqrt(A)/sqrt(B) is finite and positive for all m>=1. For s>0,
    C''(s)=(1/(2pi)) int_0^1 [B(u)(s+A(u))]^(-1/2) du.
The quadratic saddle now produces a logarithm in the derivative of spectral density, NOT density itself. For m=1 subtract 1/[sqrt(B(0)) sqrt(s+a²u²)]; differences due to A-a²u²=O(u⁴) and B-B(0)=O(u²) are O(u), uniformly for s>=0, integrable. Hence C''(s)=log(1/s)/(4pi a sqrt(B(0)))+O(1).
    C(s)-C(0)-s C'(0)=s² log(1/s)/(8pi a sqrt(B(0)))+O(s²).
For m>1 rescale u=(s/a²)^(1/(2m))v and apply dominated convergence with majorant C(1+v^(2m))^(-1/2). With d_m=(m-1)/(2m), I_m=int_0^infty (1+v^(2m))^(-1/2)dv,
    C''(s)~a^(-1/m) I_m s^(-d_m)/(2pi sqrt(B(0))),
    C(s)-C(0)-s C'(0)~a^(-1/m) I_m s^(2-d_m)/[2pi sqrt(B(0))(1-d_m)(2-d_m)].
The derivative is locally integrable, justifying double integration including endpoint. Flat A=0 has C(s)=constant*s^(3/2), longitudinal free A=1 has smooth C(s)=constant*(1+s)^(3/2). No numerical inference used in asymptotics. Compared with I77 single-coordinate logarithmic density, adding one native harmonic transverse degree removes divergence of the density itself, even with reciprocal stiffness. The leading logarithmic correction coefficient depends on calibrated local curvature and transverse stiffness. The correct measurable statistic is curvature of the cumulative count after subtracting constant and linear background; under energy-to-frequency unit conversion the derivatives carry the appropriate powers of V0/hbar.

Physical test: calibrate longitudinal barrier and transverse confinement independently, compare closed cavity spectroscopy with transverse motion frozen vs active, use identical x barrier. Measure cumulative mode count including transverse modes, not a single selectively excited channel, over detunings and independently varied L. Test finite smooth density with log curvature versus single-coordinate log density, and compare quartic, sextic and uncoupled controls. Order of limits matters: finite counts are discrete and below a transverse level separation a single channel could behave one-dimensionally; no uniform joint-limit estimate claimed here. The numerical strip bounds below do not resolve the tiny residual in narrow windows. They validate gross count scale only. No laboratory data or independent CI replay.

## Executed controls

Python/SciPy, 8 profiles, 288 strip count evaluations at L=512,2048,8192; s=0,1/16,1/4; K=floor(sqrt(L)) and 2K per half. Intersection of lower/upper counts for two partitions nonempty in every case, all programmed assertions passed. Dirichlet/Neumann potential bounds mathematical; numerical counts floating point, not interval certified. Max width relative to volume count .8178662373 (large at small count); max relative midpoint/phase count error .04374942238; max coarse/fine midpoint difference relative to volume .1643145159. No fine-window quantum-level convergence claim. 64 remainder quadratures, maximum relative tolerance discrepancy 2.70273521e-10. Initial too-tight 1e-16 absolute/relative tolerance produced roundoff warning; rerun with 1e-14 and 1e-13, no warning. At L=8192,s=1/16 bounds vs phase count: uncoupled quadratic [4058114,4520774], 4286911.719; coupled [3541410,3963658],3749924.251; quartic [2055896,2379524],2214816.447; sextic [1467648,1749916],1605565.653; golden [4534902,5011158],4770570.516; random [4589112,5070514],4827350.288; flat [185664,229032],207212.368; longitudinal free [14142576,14903858],14524094.186. Coupled quadratic remainder/(s² log(1/s)) falls .07843984 -> .04937975 from s=2^-4 to 2^-16, limit 1/(8pi)=.03978874. Uncoupled .08135700 -> .05014387. Golden .06861972 -> .04061617 (limit .03127 approximately); random .06993743 -> .04134568. Quartic remainder/s^1.75 .17906663 -> .21878219; sextic remainder/s^(5/3) .17858113 -> .19878767. Flat normalized exactly .19761311 within quadrature precision. Random a1=.5646852203948307,b=.4627266499856352. No fitted physical constants; random is a single smooth profile control, not a disorder ensemble.

Exact replay (Python, NumPy, SciPy):
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(781205)
phi=(1+np.sqrt(5))/2
models=[('quadratic',1,0.,0.),('coupled',1,0.,.5),('quartic',2,0.,.5),('sextic',3,0.,.5),('golden',1,1/phi,1/phi),('random',1,*rng.uniform(-.5,.8,2)),('flat',0,0.,.5),('free',0,1.,.5)]
def A(x,m,a): return x**(2*m)*(1+a*(1-x*x)) if m else np.zeros_like(x)+a
def B(x,b): return 1+b*x*x
def phase(p,s,eps):
 _,m,a,b=p
 def f(x): return (s+A(x,m,a))**1.5/np.sqrt(B(x,b))
 return 2/(3*np.pi)*quad(f,0,1,epsabs=eps,epsrel=eps,limit=300)[0]
def rem(p,s,eps):
 _,m,a,b=p
 def f(x):
  q=np.sqrt(A(x,m,a));r=np.sqrt(s+q*q)
  return (s/(r+q))**2*(r+.5*q)/np.sqrt(B(x,b))
 return 2/(3*np.pi)*quad(f,0,1,epsabs=eps,epsrel=eps,limit=300)[0]
def count(p,L,s,K,upper):
 _,m,a,b=p; x=np.linspace(0,1,K+1);av=A(x,m,a);bv=B(x,b)
 aa=(np.maximum if upper else np.minimum)(av[:-1],av[1:]);bb=(np.minimum if upper else np.maximum)(bv[:-1],bv[1:]);total=0
 for ai,bi in zip(aa,bb):
  e=s+ai;w=np.sqrt(bi)/L;jmax=int(np.floor((e/w-1)/2))
  if jmax<0:continue
  d=e-w*(2*np.arange(jmax+1)+1);n=np.floor(L/(K*np.pi)*np.sqrt(np.maximum(d,0))).astype(np.int64);total+=np.sum(n+int(upper))
 return int(2*total)
rows=[];err=0;maxw=0;maxmid=0;calls=0;quadref=0
for p in models:
 for s in [2.**-4,2.**-8,2.**-12,2.**-16]:
  a=rem(p,s,1e-13);b=rem(p,s,1e-14);quadref=max(quadref,abs(a-b)/b)
  assert b>0
  norm=s**(1.5+1/(2*p[1])) if p[1]>1 else s*s*np.log(1/s) if p[1]==1 else s**1.5 if p[2]==0 else s*s
  rows.append((p[0],s,b,b/norm))
 for L in [512,2048,8192]:
  for s in [0.,1/16,1/4]:
   K=int(np.sqrt(L));lo,hi=count(p,L,s,K,False),count(p,L,s,K,True);ll,hh=count(p,L,s,2*K,False),count(p,L,s,2*K,True);calls+=4
   assert lo<=hi and ll<=hh
   lower=max(lo,ll);upper=min(hi,hh);assert lower<=upper
   v=phase(p,s,1e-12)*L**2
   if v>0:
    width=(upper-lower)/v;mid=(upper+lower)/2
    maxw=max(maxw,width);err=max(err,abs(mid-v)/v);maxmid=max(maxmid,abs((lo+hi-ll-hh)/2)/v)
   else:assert lower==upper==0
   if L==8192 and s==.0625:print('count',p[0],lower,upper,v)
print('models',models,'calls',calls,'maxwidth',maxw,'maxmiderr',err,'maxmeshmid',maxmid,'quadref',quadref)
for r in rows:print(*r)
assert err<.08 and quadref<.01
~~~

Manager handoff: audit strip form order and two-limit theorem, coefficient of the quadratic log remainder and fixed-L high-energy strip estimate. Numerical brackets deliberately broad; independent count replay and single-channel preparation vs full-mode receiver distinction needed. Next step: derive a joint detuning/transverse-spacing crossover for separable control, then distinguish actual spectroscopic channel weights under nonseparable dynamics rather than another density sweep. No independently generated arithmetic spectrum, no new fundamental physical law, no decisive broad falsification; no notification warranted.
