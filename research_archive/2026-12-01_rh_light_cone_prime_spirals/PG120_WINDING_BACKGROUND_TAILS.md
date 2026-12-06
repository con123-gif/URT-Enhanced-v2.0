# P-G120 — Winding-selected background tails and eventual reciprocal exterior contraction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional asymptotic theorem and finite numerical checks; existence of actual infinite-plane background, fixed-radius certified constants, independent audit and P1/G1 OPEN. Internal manager handoff only.

Preflight: root AGENTS, RESEARCH_STATE/RESEARCH_LOG/RESEARCH_PROTOCOL/CONTINUITY_PROTOCOL excerpts, live BOARD M120 tail, PG97 background and PG117/119 exact commits cf0f56b4c25365a2205d03388dfeb878a6bc8786 / 5ac86b104c4761464071d96122be2fbc463a8fd7 read. CI summary 2026-12-06T18:13:42Z run 47681148617, 87c474b, PASS predates this result. PG117/119 require far-field coefficient envelopes, not previously proved for an infinite background. Full history and exhaustive archive not recovered. Only this new lane file; old project, board, workflows, gates and schedules untouched.

## Conditional theorem from the native radial equations
Let x=log r, N integer >=2, lambda positive fixed. Use PG97 f_x=v, a_x=b,
v_x=(e N² sin f cos f+2 e b v+2 K sin² f v-K sin f cos f v²)/(e+K sin² f),
b_x=r² a-e(v²+N² sin² f), e=exp(-2a), K=lambda N²/r².
Assume a real C² solution on [r1,infinity), f,a ->0 and v bounded there; no assumption of power-law decay, and no assertion of existence of this solution. Define L=1-d²/dr²-r^-1 d/dr and S=e(v²+N² sin² f)/r², so L a=S exactly. Then for some real F and p=2N+2,
f=F r^-N+O(r^-3N), v=-N F r^-N+O(r^-3N),
a=P r^-p(1+p²/r²)+O(r^(-p-4)),
b=-P r^-p[p+(p+2)p²/r²]+O(r^(-p-3)), P=2N² F².
The expansion is additive, valid even if F=0; no nonzero F assertion from asymptotics alone.

Proof. Scalar comparison lemma: if L u=O(r^-q), q>0, u->0, choose large R with L r^-q=(1-q²/r²)r^-q >= r^-q/2. Compare +/-u against C r^-q dominating at R and infinity by the maximum principle (a positive interior maximum contradicts L of the difference <=0). Thus u=O(r^-q). On each unit radial interval the mean-value theorem supplies one point where |u'|<=2 sup|u|; integrate (r u')'=r(u-Lu) from this point, obtaining u'=O(r^-q), also at the interval endpoints. Consequently u_x=O(r^(1-q)). This elementary derivative estimate does not rely on a numerical BVP.

Initially S=O(r^-2), hence a=O(r^-2), b=O(r^-1). The exact f equation now gives bounded v_x for sufficiently large r. Uniform continuity of v and convergence f->0 imply v->0: otherwise an interval of fixed length with v of fixed sign and magnitude contradicts convergence. Write Y=(f,v); Y_x=(A+E(x))Y with A=[[0,1],[N²,0]] and E(x)->0. For example use sin f cos f/f continuously at zero, and put the terms proportional to v into the second column; all differences from A vanish. In eigenbasis of A with stable and unstable eigenvalues -N,N, a bounded solution obeys the forward stable and backward unstable integral equations with fixed stable component at X. For alpha in (0,N), weighted norm sup exp(alpha(x-X))|Y| gives integral-operator norm bounded by a fixed basis constant times sup||E|| times [1/(N-alpha)+1/(N+alpha)]. Choose X large to make this <1 both weighted and unweighted. The weighted fixed point is bounded and hence equals the given bounded solution by uniqueness in the unweighted space. Therefore Y=O(r^-alpha). Take alpha=N-1/4.

Now S=O(r^(-2-2alpha)), a=O(r^(-2-2alpha)), b=O(r^(-1-2alpha)). Taylor of the exact f equation gives f_xx-N² f=O(r^-3alpha): the cubic sine correction, b v, and K-dependent nonlinearities all obey this bound. Since 3alpha>N, stable-coordinate integrating factor yields a finite coefficient at infinity, with remainder O(r^-3alpha); the backward unstable integral has the same order. Thus Y=F(1,-N)r^-N+O(r^-3alpha). Repeat scalar comparison using Y=O(r^-N), then f forcing is O(r^-3N). The same integrating-factor argument gives the stated refined Y with the same F. Consequently S=P r^-p+O(r^(-p-2N)). For N>=2 this remainder is O(r^(-p-4)). Apply L to P(r^-p+p² r^(-p-2)); the r^(-p-2) terms cancel, leaving P r^-p+O(r^(-p-4)). Subtract, apply comparison and the derivative lemma to the remainder; this proves both scalar expansions. Also v_x=O(r^-N), b_x=r²(a-S)=O(r^-p). All asymptotic constants may depend on the solution; no explicit fixed-radius envelope furnished.

For N=m=3 substitute into actual PG117 coefficient formulas: A-I=O(r^-8), B and its x derivative O(r^-3), C massless block O(r^-6), C_hg,C_hj=O(r^-3), C_hh=O(r^-6) in native model (O(r^-2) under the existing bounded scalar pins). Here C is the correction to vacuum, not total C. For k in a fixed compact nonnegative interval the vacuum D0 is O(1+r), uniformly by small/large argument Hankel log-derivative bounds, continuity/no positive-real Hankel zeros. Therefore S of PG117 (distinct from scalar source here) is O(r^-2), J=O(r^-3), I bounded; PG119 derivative assumptions follow. There exist finite envelope constants and some sufficiently large r0 so PG117 ball and contraction inequalities hold (choose M>s0/2, then enlarge r0). Thus the earlier conditional impedance and amplitude limit theorems apply to *any* such decaying native background at a sufficiently distant matching radius. This removes the need to postulate its tail exponents separately; it does not establish that the finite PG97 BVP converges to an infinite-plane solution or that matching at r=24 is nonsingular. No certified finite values of F, r0 or contraction constants.

Physical discriminator: measure f and scalar a on a radial static texture and independently measure the scalar screening length ell (r=physical radius/ell). The coupled equations predict a slope -N for f and -2N-2 for a, and second correction ratio r²[a/(2N²(r^N f)² r^-p)-1] -> p² when F nonzero (N>=2 ensures f error decays faster). This ratio has no fit and is selected by integer winding and ordinary screened elliptic response, not prime arithmetic. Different N and coupling are discriminators; scalar-only forced power/random controls demonstrate that second-order local response is generic to L, not arithmetic. Static background measurement here is a prerequisite for subsequent autonomous radiation experiment, not an autonomous spectrum.

## Executed local numerical check
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, PG97 BVP on [-13,log R] with f_x+Nf=0,a=0 at outer endpoint. Six completed self-consistent BVPs at (N,lambda)=(3,.7),(2,.7),(3,1.4), R768/tol1e-9 and R1536/tol1e-10. Plus two scalar-only controls. Initial 15% derivative check at r>=24 FAILED for native case (ratio 1.18521 at r24); reran with comparison restricted to r>=48, retaining failed point as receipt, not a certified radius. N=4,lambda=.7 BVP failed convergence assertion on attempted sweep; no N4 result. Completed subset all final assertions passed, no claim full sweep passed. Maximum relative F(r) change under outer-radius/tolerance change 1.6552e-9 at sampled r12..192; this is not a proof of BVP convergence. At r192 fine native F=100.84690586, scalar ratio=1.00174083, derivative ratio=1.00217719. Second correction values at r48,96,192:
N3,.7: 66.96734,64.70549,64.17405 (limit prediction 64);
N2,.7: 37.01920,36.24631,36.06100 (prediction 36);
N3,1.4: 66.95286,64.70468,64.17424 (prediction 64).
At r12 native scalar ratio 2.30071, derivative ratio 2.65258: far-field estimate cannot be used indiscriminately in the core. Scalar-only control solves L a=S for S=r^-5 exp(c sin log r+d cos(2log r)); compare (a-S)/(radial Laplacian S), independently calculated. Power c=d=0: ratios at r48,96,192=1.02205747,1.00536403,1.00133284. Seeded random log modulation c=.17687077963779219,d=-.2214650187819303: 1.02158141,1.0047768,1.00136892. These are prescribed static sources, not autonomous nonlinear background or arithmetic ensembles. Couplings, winding, radius, thresholds, seed, tolerances investigator-selected. No laboratory validation, interval certification, independent replay or fundamental RH-related physical discovery. No notification warranted.

## Replay
Local executed final subset (initial failure receipts above); no separate consolidated archive replay.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit

def background(N,lam,R,tol):
 x=np.linspace(-13,np.log(R),1300)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=tol,max_nodes=30000);assert sol.success;return sol

def measure(N,lam,R,tol):
 sol=background(N,lam,R,tol);r=np.array([12.,24.,48.,96.,192.]);f,v,a,b=sol.sol(np.log(r));F=r**N*f;P=2*N*N*F*F
 ratio=a*r**(2*N+2)/P; br=-b*r**(2*N+2)/((2*N+2)*P)
 print('case',N,lam,R,tol,'nodes',len(sol.x),'F',F,'a ratio',ratio,'b ratio',br,'v ratio',-v/(N*f),'scaled correction',(ratio-1)*r*r)
 assert np.max(abs(-v/(N*f)-1))<.02
 assert np.max(abs(ratio[2:]-1))<.15
 assert np.max(abs(br[2:]-1))<.15
 return F,ratio,br

def scalar_control(kind):
 rng=np.random.default_rng(120);c,d=rng.uniform(-.25,.25,2) if kind=='random' else (0.,0.)
 p=5.; x=np.linspace(np.log(12),np.log(384),600)
 def src(x):
  u=-p+c*np.cos(x)-2*d*np.sin(2*x);up=-c*np.sin(x)-4*d*np.cos(2*x)
  S=np.exp(-p*x+c*np.sin(x)+d*np.cos(2*x));D=np.exp(-2*x)*S*(u*u+up)
  return S,D
 def fun(x,y):return np.array([y[1],np.exp(2*x)*(y[0]-src(x)[0])])
 def bc(l,r):return np.array([l[0]-sum(src(x[0])),r[0]-sum(src(x[-1]))])
 S,D=src(x);sol=solve_bvp(fun,bc,x,np.array([S+D,-p*S]),tol=1e-11,max_nodes=30000);assert sol.success
 r=np.array([48.,96.,192.]);S,D=src(np.log(r));a=sol.sol(np.log(r))[0];ratio=(a-S)/D
 print('scalar control',kind,'c,d',c,d,'ratio',ratio);assert np.max(abs(ratio-1))<.04
if __name__=='__main__':
 for N,lam in [(3,.7),(2,.7),(3,1.4)]:
  a=measure(N,lam,768,1e-9);b=measure(N,lam,1536,1e-10)
  print('F relative refinement',np.max(abs(a[0]/b[0]-1)))
  assert np.max(abs(a[0]/b[0]-1))<.002
 for kind in ['power','random']:scalar_control(kind)
~~~

RESUME HERE: manager audit comparison lemma, stable/unstable integral argument and coefficient orders. Remaining obstruction is actual existence/selection of decaying background and interior continuation, not assumed far-field exponents. Next concrete step: derive exterior nonlinear Dirichlet-to-Neumann map for small boundary f,a using fixed-point construction or independently validate a shooting match, rather than another radius sweep. Prioritize physical significance; no general arithmetic conclusion. P1/G1 OPEN.
