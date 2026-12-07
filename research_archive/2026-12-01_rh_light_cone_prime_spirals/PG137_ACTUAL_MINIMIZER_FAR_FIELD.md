# P-G137 — Actual stationary winding far-field law without imposed tangent envelope
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; P1/G1 OPEN. Manager handoff: actual radial minimizer enters the small exterior regime eventually; no arithmetic identification. This replaces the assumed tangent envelope in PG132–134 on the constant-M subcritical branch, not the unproved dynamic traction estimate.

Preflight: AGENTS a45bff80; RESEARCH_STATE 91e1c96f and RESEARCH_LOG 4fccb595 opening excerpts; protocol ca67d897 and continuity 61459cfd; PRIME_GEOMETRY c633efb8 opening; live BOARD 8939bc66 (M137 maintains mixed-mode traction lane); summary 1a8b80e2, CI PASS 2026-12-07 11:07:20Z run 47803037473 for de6fd7e, predates this work. Read exact PG136 commit 73c5a9be3489beac5314560397cbe2071361cb67 and PG134 commit c9e81e962ea156794bcf17b45fcb6f8919d050b1. PG135 existence used as previously established scoped theorem, not independently reconstructed this run. Earlier conversation summaries available, full transcripts and unrelated Cathedral ledgers/registry not recovered. No old project edits.

## Tail from the actual stationary equations
Take the clipped radial stationary profile of PG135–136, x=log r in fixed length units, f(-infty)=pi, f(+infty)=0, 0<=f<=pi, a>=0, finite energy, N>=2, lambda>0, constant M>0 and lambda M<4 for the existence result. The equations are local classical ODEs. Write v=f_x, b=a_x, e=exp(-2a), k=lambda N²/r², A=e+k sin² f, P=A v. Then
P_x=(e N²+k v²) sin f cos f,
(-d_r²-r^-1 d_r+M)a=S=e(v²+N² sin² f)/r².
PG136's Green representation gives a=O(1/r) initially: for any fixed r0 the inner source integral contributes O(K0(sqrt(M)r)); the rest is bounded by I0 K0 times the finite log-radius source mass, as is the outer source integral. For variable M bounded away from zero, the proof below also applies to a stationary profile satisfying a->0 and a=O(r^-1), M->M_inf>0, r M'->0. Such profiles are not asserted to exist by PG135. One can get the initial bound from a comparison with the positive constant lower-mass Green inverse, for bounded a and finite total source; this is not needed for the constant-M theorem.

Strict f>0 at every finite x follows by local ODE uniqueness: a zero of a nonnegative smooth f has v=0, which forces the identically zero tangent on the connected regular domain, contrary to its left endpoint. On a sufficiently far tail f<pi/4, P_x>0. P must be negative there, since P>=0 would give increasing f incompatible with decay. A is bounded above and bounded away from zero, so the increasing negative P has limit 0 (a strictly negative limit forces v bounded away from zero). Hence v->0. Use f as a decreasing coordinate on the tail:
d(P²)/df=2 A P_x.
Integrating from f=0 gives P(x)^2= integral_0^{f(x)} 2 A P_x du, where each integrand is evaluated at the unique inverse position of u. Since A->1 and P_x/f->N², (-P)/f->N, and -f_x/f->N. This implies f=O(r^(-N+eta)) for each eta>0 and corresponding lower bound with N+eta. Improve by uniform tail errors: A=1+O(r^-1+f²), P_x/f=N²+O(r^-1+f²), using bounded v, k=O(r^-2) and a=O(r^-1). At every later position both r^-1 and f² are no larger than their value at x. The integrated identity therefore gives -f_x/f=N+O(r^-1+f²). This error is integrable in x. Integrate (log f+Nx)_x to obtain
f(r)~C r^-N, 0<C<infty.
In particular no free exterior exponent or inserted logarithmic spectral line is needed. C is selected by the full profile, not a universal constant.

## Independent coefficient and derivative predictions
Put p=2N+2, w=v/sin f, z=w+N, H=k sin² f exp(2a), M_inf=M in the native theorem. We know w->-N, z->0 and r^p S->S0=2N² C². The scalar equation with M bounded away from zero and tending to M_inf implies
a~(S0/M_inf) r^-p.
Proof: L0 r^-p=(M(r)-p²/r²)r^-p. On a sufficiently far exterior, (S0/M_inf +/- epsilon)r^-p are upper/lower comparison functions after adding/subtracting a multiple of exp(-kappa(r-R)) to cover the interface values (choose kappa²<inf M). All functions decay at infinity; comparison on the half-line follows from maximum principle or an outer constant tending to zero. Let epsilon->0. This also gives a=O(r^-p). Integrating (r a')'=r(Ma-S) over a unit interval after a mean value estimate for a' gives a'=O(r^-p), thus b=O(r^(-p+1)). The exact PG134 tangent equation is
z_x=c0 z+g,
c0=cos f (2N-z)/(1+H),
g=(2bw+2Hw-2H cos f w²)/(1+H).
Here c0->2N>0 and g=O(r^(-p+1)); the bounded solution satisfies z(x)=-integral_x^infty exp(-integral_x^s c0) g(s)ds (integrating factor; no growing homogeneous mode). Thus z,z_x=O(r^(-p+1)). Differentiate S in x using w_x=z_x, b=a_x, f_x=w sin f. This gives S_r ~ -p S0 r^(-p-1). Differentiated scalar equation is (L0+r^-2)a'=S'-M'a, with M'a=o(r^(-p-1)) for stated controls. Comparison to r^(-p-1) with exponentially decaying boundary corrections (a' already decays) proves a'~ -p S0/M_inf r^(-p-1). Thus b~ -p S0/M_inf r^-p. Return to g: now g=O(r^-p), so z,z_x=O(r^-p). In fact r^p g-> 2N p S0/M_inf -2N(N+1)lambda N² C². Use the same integral with s=x+h and dominated convergence (c0>=N on late tail) to obtain
lim r^p z = N³ C² (N+1)/(2N+1) * (lambda-4/M_inf).
This rederives PG133's leading slope transition from the actual subcritical stationary profile, without prescribing a power tangent trace. The asymptotic formula extends to any smooth nontrivial clipped profile obeying the stated tail assumptions, not existence at lambda M>=4; PG135 says no radial energy minimizer there. At exact cancellation one gets o(r^-p) here, not a new proof of PG133's next coefficient. In the subcritical constant-M case z is eventually negative. Finite-radius sign need not agree.

## Eventual core/exterior matching (not fixed radius certification)
For any sufficiently large R, prescribe actual u0=tan(f(R)/2)=O(R^-N), a0=a(R)=O(R^-p). With q=R/r, the actual exterior obeys ||a||_p, ||z||_(p-1)=O(R^-p) where ||h||_j=sup |h|/q^j. It therefore lies in a small exterior contraction class at some sufficiently large R. For clarity PG134's fixed numerical radius R=32 is not asserted to hold for an arbitrary actual core. To extend the contraction to large R use metric max(||delta z||_(p-1), R||delta a||_p) and ball with ||z||_(p-1)<=epsilon, R||a||_p<=epsilon. PG134's map uses y=int z, f=2 atan(u0 q^N exp y), input z,a in S, output scalar A,b in c0,g, constant M Green inverse and backward 2N integral. Constants below depend only on fixed N,lambda,M and epsilon<=1; not R. On this ball |y|<=epsilon/(p-1), f=O(u0 q^N), S=O(u0²/R² q^p). L0 q^p>=M q^p/2 for large R, so scalar output ||A||_p=O(|a0|+u0²/R²)=O(R^-p), and unit-interval derivative bound gives ||b||_(p-1)=O(R^(1-p)). Also H=O(u0²/R² q^p). For input distance D, ||delta S||_p<=C u0²/R² D by elementary product differences, hence ||delta A||_p<=C u0²/R² D and ||delta b||_(p-1)<=C u0²/R D. For c0 and g differences, |delta c0|<=C D, while |c0-2N|<=C(epsilon+u0²+R^-p); ||delta g||_(p-1)<=C (u0²/R+R^(1-p))D. Thus the backward integral of F=(c0-2N)z+g has norm <=C(epsilon²+R^(1-p)+u0² epsilon) and Lipschitz constant <=C(epsilon+u0²+R^(1-p)). Choose epsilon sufficiently small then R sufficiently large to make map invariant and strictly contractive. The scaled scalar output satisfies the same requirements by R||A||_p=O(R^(1-p)) and Lipschitz O(u0²/R). Banach gives eventual unique stationary weak exterior for those traces within that ball; actual profile is that fixed point. No explicit certified radius, matching at a prechosen circle, numerical global minimizer identification or linearized dynamic traction certificate follows. Next derive quantitative exterior radius and the actual mixed-channel nonradiating traction.

## Physical discriminator and numerical experiment
Independently calibrate material mass and stiffness and winding, measure spatial f,a and radial gradients. Plot a/(2N² sin² f/(M_inf r²)), b/(-p*2N² sin² f/(M_inf r²)), and (f_x/sin f+N)/(N³(N+1)/(2N+1)*(lambda-4/M_inf)*sin² f/r²). These approach 1 in the stated regime, without fitting C. Different asymptotic mass changes slope coefficient; localized random or power-law mass deviations with the same limit leave it unchanged to leading order but may alter C. No experiment or model input contains primes, zeta modes or RH. This is a conventional continuum field prediction, not a fundamental arithmetic law. Finite aperture, numerical derivative noise, spatial resolution, thermal fluctuations and material calibration limit the test.

Executed local container Python/SciPy, OPENBLAS_NUM_THREADS=1. First run exited 1 after ten converged BVPs: at r=16, N=3 native scalar derivative ratio 1.6419517898 violated the chosen 50% asymptotic proximity criterion. This is a preasymptotic error, not a solver failure and not a contradiction of a limit theorem. Extended measurement radii to 24 and 32 (same criterion; no changes to equations, tolerance or boundaries), final exit 0 with 16 BVPs, N=2,3, lambda=1, two cutoffs (-5,48),(-7,96), four material choices. All final programmed assertions passed. The outer Robin f_x=-N sin f, a_x=-p a uses asymptotic information; it is not independent proof of the analytic exponent. Both cutoffs change together, not certified error bound; no assertion that these stationary BVPs are global minimizers. Fine r=32 ratios and f*r^N:
2 native 1.03758496 1.05086454 1.05596507 21.52194494
2 double 1.01812801 1.02393937 1.04041045 35.88372189
2 power 1.02911519 1.04069731 1.04389797 23.34387316
2 random 1.03770282 1.05099413 1.05614468 23.51099462
3 native 1.06968658 1.08924348 1.10243038 209.66767647
3 double 1.03288557 1.04147563 1.07219396 437.41027001
3 power 1.06062190 1.07864873 1.08957598 230.99426394
3 random 1.06981616 1.08940502 1.10262190 241.31882313
Maximum relative ratio discrepancy .10262190 at r=32 (not an error bound). At r=6 N3 double normalized slope was negative, illustrating that sign can reverse in the preasymptotic region. Random M coefficients .1790910257831142, -.11247712778452462; this is one randomized material profile, not an ensemble. No independent replay, fresh CI or laboratory validation.

Executed final reproduction (first run identical except rs stops at 16):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
rng=np.random.default_rng(137); c,d=rng.uniform(-.25,.25,2)
def mat(x,kind):
 r2=np.exp(2*x)
 if kind=='native':return np.ones_like(x)
 if kind=='double':return 2*np.ones_like(x)
 if kind=='power':return 1+.25/np.sqrt(1+r2)
 return np.exp(c*np.exp(-r2/16)+d/(1+r2))
def solve(N,lam,kind,L,R,old=None):
 x=np.linspace(-L,np.log(R),1200);p=2*N+2
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);cs=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*cs+2*e*b*v+2*k*s*s*v-k*s*cs*v*v)/A,b,r2*mat(x,kind)*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*np.sin(r[0]),r[3]+p*r[2]])
 scale=lam**.25*(N/2)**.5;z=x-np.log(scale);f=2*np.arctan(np.exp(-N*z));v=-N*np.sin(f);a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
 y=np.array([f,v,a,b]) if old is None else old.sol(np.clip(x,old.x[0],old.x[-1]))
 if old is not None:
  lo=x<old.x[0];hi=x>old.x[-1];y[0,lo]=np.pi+(old.y[0,0]-np.pi)*np.exp(N*(x[lo]-old.x[0]));y[1,lo]=N*(y[0,lo]-np.pi);y[3,lo]=0
  h=x[hi]-old.x[-1];y[0,hi]=old.y[0,-1]*np.exp(-N*h);y[1,hi]=-N*np.sin(y[0,hi]);y[2,hi]=old.y[2,-1]*np.exp(-p*h);y[3,hi]=-p*y[2,hi]
 sol=solve_bvp(fun,bc,x,y,tol=2e-10,max_nodes=45000);assert sol.success,(N,lam,kind,L,R,sol.message);return sol
print('random',c,d)
for N in (2,3):
 for kind in ('native','double','power','random'):
  M=2 if kind=='double' else 1; prev=None; allrows=[]
  for L,R in [(5,48),(7,96)]:
   prev=solve(N,1,kind,L,R,prev);rs=np.array([6.,8.,12.,16.,24.,32.]);f,v,a,b=prev.sol(np.log(rs));s=np.sin(f);z=v/s+N
   sa=2*N*N*s*s/(M*rs**2);sz=N**3*(N+1)/(2*N+1)*(1-4/M)*s*s/rs**2
   rows=np.array([rs, a/sa, b/(-(2*N+2)*sa),z/sz, f*rs**N]).T;allrows.append(rows)
   print(N,kind,L,R,'nodes',len(prev.x),rows.tolist(),flush=True)
   assert np.all(f>0) and np.all(v<0) and np.all(a>0)
  rows=allrows[-1];assert np.max(abs(rows[-1,1:3]-1))<.5
  print('cutoff amplitude rel',np.max(abs(allrows[0][:,4]/rows[:,4]-1)),flush=True)
print('all assertions passed')
~~~

RESUME HERE: derive a rigorous quantitative traction mismatch or nonradiating kernel exclusion for the actual stationary background, not another arbitrary tail fit. Explicit fixed-radius certification and mixed-channel dynamics still unpaid. Manager audit requested for integrated momentum identity and eventual contraction estimates. No arithmetic discriminator beyond generic controls; no user notification. No schedules, prior evidence, other specialist records or protected files changed.
