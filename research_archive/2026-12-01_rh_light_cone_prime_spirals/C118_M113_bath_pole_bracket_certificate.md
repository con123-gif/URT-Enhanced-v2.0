# C118 — M113 independent bath pole and discretization certificate
2026-12-06 | Exact Certification lane | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytical identities); P1/G1 OPEN.
Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 73f331ab M113, prior C117, and OBLIGATIONS tail read. Latest Cathedral CI summary run 47644880337 PASS predates this certificate; not a replay. Manager specifically requests residue sum rules and discretization stability, not repeated trajectories. M113 and PA113 concern the continuum edge; this adds finite-cell one-sided enclosures and moment checks, not a claim of new bath physics. Full historical search incomplete. No protected files changed.

## Physical hypothesis and exact discriminator
A collective line just below a broadband bath may be genuine or an artifact of finite sampling near the band edge. Consider M113 mass-normalized autonomous oscillator stiffness matrix H with H00=A, Hjj=1+xj, H0j=-sqrt(G wj), positive normalized weights. A and squared frequencies have units time^-2, G time^-4 before nondimensionalization. Energy conserved by symmetric positive stiffness. Let Zj=|<e0,vj>|² (sum over multiplicity if degenerate). Spectral theorem gives exact sum Zj=1, sum zj Zj=A, sum zj² Zj=A²+G and sum Zj/zj=1/[A-G sum wj/(1+xj)] by Schur complement. These hold regardless of mesh, including when the physical pole is unresolved. The same statements hold for continuum spectral measure (bounded stiffness operator and positive lower bound). They test calibration of local response, not bath energy fraction. No arithmetic input.

For continuum normalized positive density on x in [0,1], let I_j(d)=integral rho(x)/(x+d)^j dx, d>0. F(d)=A-1+d-G I_1(d) strictly increases. For cell [l,r], mass w and centroid c, convexity of f(x)=(x+d)^(-j) gives w f(c)<=integral_cell rho f<=w[(r-c)f(l)+(c-l)f(r)]/(r-l). Sum bounds L_j,U_j. Root of A-1+d-G L_1(d) supplies lower bracket dL; root with U_1 supplies upper bracket dU. If lower root is not positive use zero, which does not rule out a continuum pole. If upper function already positive at a small positive cutoff, that cutoff bounds any positive root above. For known existing pole and dL>0, Z=[1+G I_2(d)]^-1 is enclosed by [1/(1+G U_2(dL)),1/(1+G L_2(dU))]. With dL=0 use conservative [0,1]. These are exact real-arithmetic inequalities given exact cell data and roots. Numerical evaluations below are floating point, not outward-rounded interval certificates. For fixed d>0, chord and Jensen gap is bounded by sup f'' times cell width² /8 (linear interpolation remainder); hence max mesh width ->0 ensures convergence, but f'' grows near edge. Uniform-in-d convergence is not asserted. Upper chord includes artificial point mass at x=0, so even an absent continuum pole can have a positive upper-root bound; analytic I_1(0) or a separate integrable-edge estimate is necessary to exclude it.

Physical prediction: at fixed bath bandwidth and integrated coupling, near a depleted edge a genuine weak collective line requires increasingly fine edge frequency resolution; low spectral moment agreement alone does not distinguish it. Independently calibrate density and measure central velocity impulse spectrum. Lower bracket confirms isolated line if positive; failure to resolve is not evidence of absence. This is a numerical diagnostic for ordinary linear bath physics, not an arithmetic spectrum or RH-related law.

## Executed local certificate
Python NumPy/SciPy in container, 56 cell brackets (7 profiles/couplings x 2 grids x 4 sizes), 28 independent finite symmetric eigensolves, six positive-pole reference adaptive quadratures/root solves and one analytic no-pole control. Density profiles flat beta(1,3), half beta(1.5,3), generic power beta(3,3), seeded mixture of beta(a,3), a=1,1.5,2,4. A=1.5,G=.1; half also G=(.5/7)(1+eps) with eps=.1,.01,.001. Grid boundaries x=(i/N)^p, p=1,2. Seed 118. Cell masses and first moments from incomplete beta functions; centroids clipped only for floating endpoint roundoff. No arithmetic data. All final assertions passed; maximum absolute moment discrepancy 5.329070518200751e-15, inverse moment discrepancy 3.774758283725532e-15. Positive-pole reference d,Z:
flat .048606899749048624,.17124708020597695
half .011894785681626871,.1324607805974341
power no pole (I0=2.5, G I0=.25<.5)
random .02450023516832745,.13349832558518435
half eps=.1 .0010177845933823624,.04203903239664734
half eps=.01 1.1379011811025025e-5,.004567248103032219
half eps=.001 1.1513034287009858e-7,.00046068053932530326
Random weights approximately [.51869898,.23240488,.00437852,.24451763].
At N=2048 relative widths (d bracket,Z bracket) for uniform / quadratic grid:
flat (1.223e-5,3.728e-5)/(1.687e-6,3.825e-6)
half (.0001244,.0002666)/(1.146e-5,1.536e-5)
random (4.490e-5,.0001301)/(4.032e-6,8.075e-6)
half eps=.1 (.01516,.03091)/(.0001623,.0001790)
half eps=.01 (7.939,218.95)/(.01555,.01569); uniform lower=0, graded d=[1.1319982216079e-5,1.1496953781144e-5], Z=[.00453125985937,.00460294044626].
half eps=.001 (630.71,2170.70)/(1.3505,1.1857); graded d=[6.2564409805e-8,2.18045817494e-7], Z=[.00015579133567,.00070200828170]. Still poorly resolved.
Power uniform upper root at N=2048 ~1.16e-10 despite exact no-pole control. Graded upper bound <=1e-13 (cutoff). Thus tiny apparent edge roots can be discretization artifacts. Finite eigensolves only N<=128; larger sizes are cell bounds, not diagonalizations. No independent interval arithmetic, lab, trajectory integration, or CI replay. Parameters, profiles, mesh, cutoff, tolerances and seed investigator-selected. Initial harmless placeholder removed before execution; after first successful run, changed upper cutoff fallback from zero to 1e-13 to correctly enclose unresolved tiny roots, then reran all assertions. No novelty claim.

Replay (final executed Python):
```python
import numpy as np
from scipy.special import betainc,beta
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import eigh
A=1.5
rng=np.random.default_rng(118)
rw=rng.dirichlet(np.ones(4))
profiles={'flat':[(1,3,1)],'half':[(1.5,3,1)],'power':[(3,3,1)],'random':[(a,3,w) for a,w in zip([1,1.5,2,4],rw)]}
def density(x,parts): return sum(w*x**(a-1)*(1-x)**(b-1)/beta(a,b) for a,b,w in parts)
def cells(parts,N,p):
 e=np.linspace(0,1,N+1)**p;l=e[:-1];r=e[1:]
 w=sum(t*np.diff(betainc(a,b,e)) for a,b,t in parts)
 m=sum(t*a/(a+b)*np.diff(betainc(a+1,b,e)) for a,b,t in parts)
 assert np.all(w>0)
 c=np.clip(m/w,l,r);s=(c-l)/(r-l)
 return l,r,w,c,s
def bounds(cell,d,j):
 l,r,w,c,s=cell
 return np.sum(w/(c+d)**j),np.sum(w*((1-s)/(l+d)**j+s/(r+d)**j))
def root_bracket(cell,G):
 lo=lambda d:A-1+d-G*bounds(cell,d,1)[0]
 hi=lambda d:A-1+d-G*bounds(cell,d,1)[1]
 low=brentq(lo,1e-13,1,xtol=5e-16) if lo(1e-13)<0 else 0.
 up=brentq(hi,1e-13,1,xtol=5e-16) if hi(1e-13)<0 else 1e-13
 if low==0:return low,up,0.,1.
 return low,up,1/(1+G*bounds(cell,low,2)[1]),1/(1+G*bounds(cell,up,2)[0])
def ref(parts,G):
 I0=sum(w*(a+b-1)/(a-1) if a>1 else np.inf for a,b,w in parts)
 if G*I0<=A-1:return None
 def I(d,j):
  return quad(lambda u:2*u*density(u*u,parts)/(u*u+d)**j,0,1,epsabs=1e-10,epsrel=1e-11,points=[min(1,np.sqrt(d)),min(1,10*np.sqrt(d))],limit=400)[0]
 d=brentq(lambda d:A-1+d-G*I(d,1),1e-13,1,xtol=5e-16)
 return d,1/(1+G*I(d,2))
print('random weights',rw)
maxmom=0;maxinv=0;n=0
cases=[(k,.1) for k in profiles]+[('half',.5/7*(1+eps)) for eps in [.1,.01,.001]]
for k,G in cases:
 parts=profiles[k]; ans=ref(parts,G);print('reference',k,G,ans)
 for p in [1,2]:
  for N in [32,128,512,2048]:
   cell=cells(parts,N,p);l,r,w,c,s=cell
   b0,b1=bounds(cell,1,1)
   assert A-G*b1>0
   if N<=128:
    H=np.diag(np.r_[A,1+c]);H[0,1:]=-np.sqrt(G*w);H[1:,0]=H[0,1:]
    e,V=eigh(H);Z=V[0]**2
    err=max(abs(Z.sum()-1),abs(Z@e-A),abs(Z@(e*e)-(A*A+G)))
    inv=abs(Z@(1/e)-1/(A-G*b0));maxmom=max(maxmom,err);maxinv=max(maxinv,inv)
    assert err<1e-11 and inv<1e-11
   B=root_bracket(cell,G);n+=1
   if ans:
    d,z=ans;assert B[0]-1e-12<=d<=B[1]+1e-12 and B[2]-1e-10<=z<=B[3]+1e-10,(k,G,p,N,B,ans)
    if N in [32,2048]:print('bracket',p,N,B,'relative widths',(B[1]-B[0])/d,(B[3]-B[2])/z)
   else:
    assert B[0]==0
    if N==2048:print('no pole lower/upper',p,B[:2])
print('counts',n,'max moments',maxmom,'max inverse',maxinv)
```

RESUME HERE / manager handoff: accept M113 moment normalization and use independent cell bounds rather than moments alone for resolving a near-edge line. Do not repeat linear bath sweeps. Next certify nonlinear reciprocal bath spectral transfer if the manager supplies that model; separately test the meaning of modal population versus energy, time and size convergence. No substantial fundamental discovery or broad decisive falsification; no notification. Schedules and earlier work preserved.
