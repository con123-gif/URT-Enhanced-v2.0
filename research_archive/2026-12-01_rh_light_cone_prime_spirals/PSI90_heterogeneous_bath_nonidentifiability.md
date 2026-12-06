# PSI90 — matched collective resonance, inequivalent escape channels
2026-12-06. Manager handoff M102 (many-channel residence/escape joint law). Scoped THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit requested. No fundamental RH-specific discovery. Prior-work ledger: PSI89 exact commit 9da2a05795a3bf09e9bb684fcda0d0c95a424574 (rare high band; local execution recorded there, not rerun); PSI88 homogeneous threshold at 28376fce5f13b6077c7d6660f05857ed3a855d59. Read AGENTS.md, opening excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SPIRAL_INTERACTIONS and manager BOARD opening and M102 tail. Recovered conversation search returned earlier density-only bath threshold nonuniqueness, engineered prime optical delay model, two-spiral phase results and recent PSI87–89, but no exact matched resonance/marked escape construction. Full archives/transcripts and current Cathedral CI not retrieved this session; no native CI or novelty claim. Independent project and all gates/workflows/old files untouched.

## Physical law and scaling
Use PSI89's positive quadratic Hamiltonian: root and semi-infinite lead masses m, independent internal lead stiffnesses b_i*k0, equal attachments c*k0 with c=4/M, fixed total root stiffness 4*k0, initial root velocity v0 and zero other velocities/displacements. Time unit sqrt(m/k0), frequency unit sqrt(k0/m), initial energy m v0²/2. No arithmetic frequency or zeta amplitudes. Let b_i lie in a fixed compact interval [b_min,b_max] subset of (0,infty); for sufficiently large M, c<=b_min. Assume empirical measure nu_M=(1/M)sum delta_b_i converges weakly to nu. Write S=16/M and lambda=omega² in dimensionless units. The exact surface and root resolvents, with the upper-half-plane square-root branch from PSI89, are
 g_b(lambda)=[lambda/2-c+sqrt(lambda(lambda-4b))/2]^(-1),
 R(lambda)=[lambda-4-S integral g_b(lambda) dnu_M(b)]^(-1).
The channel densities of normalized root impulse spectral energy are rho_i=c²*(-Im g_b_i)*|R|²/pi, as in PSI89. On each propagating lead, these equal the frequency-resolved net outgoing energy density by outgoing-wave flux/Parseval; alternatively their integral is the spectral channel fraction. The energy remaining in atoms, if present, is not counted as escape. No assumption about complete escape at finite M needed for the limit.

At lambda=4 set G(b)=1/[2+2 sqrt(1-b)] (positive real sqrt below b=1; positive imaginary above). Define a=integral Re G dnu, d=integral (-Im G) dnu. For b>1, -Im G=sqrt(b-1)/(2b); for b<=1 it is zero. Assume d>0. The limiting rate is independently specified by calibrated bath dispersion, not by any arithmetic. For each fixed real y, g_b(4+S*y) converges uniformly in b to G(b), by uniform continuity of the square root on the real lip and denominator bounded away from zero there. Weak convergence of nu_M then implies
 S*rho(4+S*y) -> d/[pi*((y-a)²+d²)].
For a bounded nonnegative continuous mark f(b), the same argument gives the scaled marked density limit
 S*sum f(b_i) rho_i(4+S*y) -> integral f(b)*(-Im G(b)) dnu(b) / [pi*((y-a)²+d²)].
Extend densities by zero below lambda=0. The unmarked integral is <=1 by the normalized positive spectral measure; the limiting density integrates to 1. Fatou plus Scheffe gives L1 convergence of unmarked densities and vanishing possible atomic or other missing mass. The marked densities are bounded above by ||f|| times the unmarked density, so their integrals converge and they converge in L1 (e.g. subtract from ||f|| times the unmarked density and use Fatou on both). This proves joint weak convergence in y,b to a product: the Cauchy frequency law and a loss-biased mark law (-Im G)dnu/d. No claim of joint total variation for continuous nu, because the finite mark measure is discrete. The leading scaled line shape and channel identity are independent in this limit. For root return U(t)=integral exp(-i sqrt(lambda)t)dmu(lambda), on t=tau/S, tightness and uniform Taylor approximation on bounded y give exp(2it)U(t) -> exp(-i a*tau/4-d*|tau|/4). Thus a and d specify only two aggregate moments, while energy destination is an entire independent marked distribution. Root lifetime 4/(S*d), physical units multiply by sqrt(m/k0); squared-frequency shift S*a and half-width S*d. This is a single Cauchy resonance, not a logarithmically spaced spectrum; no claim of a late-time exact exponential for finite M.

## Exact matched-control counterexample (no fitted constants)
Take b=1+r², r=0,1/3,2/3,1; then G=(1-i*r)/(2(1+r²)). For M divisible by 16 let A populations be (0,10,0,6)/16 and B populations (3,0,13,0)/16 in those four bands. These are rational solutions of the three linear equalities for normalization, Re G and Im G (null vector (-3,10,-13,6)); deliberately chosen as an identifiability control, not a prediction of preferred physical populations. Exact fractions give both a=3/8,d=3/16. Root observables therefore share the entire scaled line shape, frequency shift 3S/32, and amplitude e-fold time 64/(3S), despite disjoint receiving materials. The marked escape law for A is exactly 1/2 to b=10/9, 1/2 to b=2 in the limit; for B it is all to b=13/9 and zero to b=1. Thus a root response that looks identical at arbitrarily large M cannot identify the underlying radiation structure, even in fully conservative independently calibrated media. A detector at each lead can distinguish them. This directly falsifies uniqueness of reconstructing the channel law from leading collective ringdown; it does not falsify RH-as-physics or all inverse spectral methods (subleading finite-M features differ). It is conventional linear wave scattering, not a new fundamental law.

For a smooth comparison, uniform r in [0,1] gives a=pi/8 and d=log(2)/4 by elementary integration; golden rotation and independent uniform random r converge to the same uniform distribution. A power-law r=u² changes the two moments, and a mixed-band b=.5+1.5*u includes a subpopulation closed at the limiting root frequency. No privileged golden value emerges. All distributions are external physical hypotheses, not autonomously generated topology.

## Executed local numerical receipt
Python NumPy/SciPy, seed 9001. 28 configurations at M=64,256,1024,4096: matched A/B plus uniform, golden, random, power and mixed. Exact rational matched moments and mark weights checked with Fraction. Eight A/B full spectral quadratures, maximum |sum channel fractions-1|=3.664191172703113e-9 (quadrature consistency, not interval-certified error); all final assertions passed. At M=4096 A actual channel fractions .4997307313335475/.5002692723306436; B .0023238967163277755/.9976761033096626. At M=64 A .479281264018/.520718735977; B .018733858420/.981266141580. Initial whole-window 384-node Gauss quadrature over [-20,20] under-resolved some narrow peaks and gave apparent mass >1; discarded that central diagnostic and reran all 28 with separate localized 128-node panels. Full A/B adaptive quadrature was unaffected. Final central-window mass <=.9992168060716314 across all configurations. At M=4096 the central-window L1 errors against own limiting Cauchy for A/B/uniform/golden/random/power/mixed are .0015517072/.0078637232/.0033107388/.0033080960/.0033735425/.0121076019/.0009506950. Corresponding A/B central masses .9940308867/.9936279028; exact limiting central mass .9940297659. Golden and random sample variation is not an ensemble confidence interval. No direct time-domain ringdown or lab execution; no measured linewidth claimed beyond derived limit and numerical spectral density. Continuous control central-window diagnostics do not verify total energy independently. No numerical result treated as proof.

Replay (final executed calculation; initial broad-panel diagnostic omitted, exact Fraction check separately executed):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from fractions import Fraction as F
r=[F(i,3) for i in range(4)]
a=[1/(2*(1+x*x)) for x in r]; d=[x/(2*(1+x*x)) for x in r]
wA=[F(0),F(10,16),F(0),F(6,16)]; wB=[F(3,16),F(0),F(13,16),F(0)]
mom=lambda w,v:sum(x*y for x,y in zip(w,v))
print(mom(wA,a),mom(wA,d),mom(wB,a),mom(wB,d))
print([mom(w,[x if i==j else 0 for i,x in enumerate(d)])/mom(w,d) for w in [wA,wB] for j in range(4)])
phi=(1+np.sqrt(5))/2
def setup(b):
 M=len(b); c=4/M; S=M*c*c
 v,cnt=np.unique(b,return_counts=True); w=cnt/M
 G=1/(2+np.sqrt((4*(4-4*v)).astype(complex))/2)
 A=np.dot(w,G.real); B=-np.dot(w,G.imag)
 def f(y):
  z=4+S*y
  if z<=0:return np.zeros(len(v))
  g=1/(z/2-c+np.sqrt((z*(z-4*v)).astype(complex))/2)
  D=y-np.dot(w,g)
  return w*(-g.imag)/(np.pi*abs(D)**2)
 return S,v,w,A,B,f
def pair(M,which):
 return np.repeat(np.array([1,10/9,13/9,2]),np.array([0,10,0,6] if which=='A' else [3,0,13,0])*(M//16))
def full(S,v,f):
 pts=sorted(set([-4/S]+list((4*v-4)/S)+[-10,-1,0,.375,1,10]))
 pts=[p for p in pts if -4/S<=p<=(4*max(v)-4)/S]
 return np.array([sum(quad(lambda y:f(y)[j],a,b,epsabs=1e-9,limit=200)[0] for a,b in zip(pts,pts[1:])) for j in range(len(v))])
def central(A,B,f):
 def pred(y):return B/(np.pi*((y-A)**2+B*B))
 points=[-10,-2,-1,0,A-2*B,A-B,A,A+B,A+2*B,1,2,10]
 pts=sorted(set([-20]+[x for x in points if -20<x<20]+[20]))
 v=[];q=[]
 for a,b in zip(pts,pts[1:]):
  x,w=roots_legendre(128);y=(b+a)/2+(b-a)/2*x;w=w*(b-a)/2
  calc=np.array([sum(f(t)) for t in y]);target=pred(y)
  v.append(np.dot(w,abs(calc-target)));q.append(np.dot(w,calc))
 return sum(v),sum(q),(np.arctan((20-A)/B)-np.arctan((-20-A)/B))/np.pi
rng=np.random.default_rng(9001);rows=[];norm=[]
for M in [64,256,1024,4096]:
 for kind in ['A','B','uniform','golden','random','power','mixed']:
  if kind in ['A','B']:b=pair(M,kind)
  else:
   j=np.arange(M)+.5
   u={'uniform':lambda:j/M,'golden':lambda:np.mod(j/phi**2,1),'random':lambda:rng.uniform(0,1,M),'power':lambda:j/M,'mixed':lambda:j/M}[kind]()
   b=.5+1.5*u if kind=='mixed' else 1+u**(4 if kind=='power' else 2)
  S,v,wgt,A,B,f=setup(b)
  if kind in ['A','B']:
   vals=full(S,v,f);norm.append(abs(sum(vals)-1))
   assert norm[-1]<2e-7 and abs(A-.375)<1e-14 and abs(B-.1875)<1e-14
   print(kind,M,'full',vals,norm[-1])
  e,cm,pm=central(A,B,f)
  assert cm<=1.00002 and B>0 and (M!=4096 or e<.035)
  rows.append((kind,M,A,B,e,cm,pm));print(rows[-1])
print('max central mass',max(t[5] for t in rows),'max norm error',max(norm))
~~~

## Resume
The many-channel independent static bath yields a single collective resonance and a loss-biased channel law, with exact non-identifiability of escape from leading root ringdown. Not a decisive falsification of broad RH-as-physics, no user notification. Do not repeat static band-distribution sweeps. Next: multiple independent junction resonances with conservative inter-root coupling, using matrix-valued self-energy and energy-resolved cross-channel interference; determine whether the scalar loss bias survives when noncommuting frequency and damping matrices create dark states, and whether a genuinely emergent frequency hierarchy exists without encoding it. Use independently calibrated physical controls and distinguish preparation from dynamics. Manager independent audit requested. Board owned by manager; old research and schedules unchanged.
