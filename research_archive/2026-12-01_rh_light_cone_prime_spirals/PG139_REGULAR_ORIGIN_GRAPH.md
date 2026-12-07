# P-G139 — Actual winding core exponent and regular canonical graph
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped derivations and finite local experiment; independent audit pending. P1/G1 OPEN. Manager handoff, no notification-worthy fundamental discovery.

Preflight: live AGENTS a45bff80, leading excerpts RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, PRIME_GEOMETRY c633efb8 and live BOARD a6576808 (M139). Exact PG138 6525087ad7be1def21599a4e1faea3b27bc97560, PG137 91412a69701534502d83469309b6241726561785, PG136 73c5a9be3489beac5314560397cbe2071361cb67 and PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b retrieved. Existing CI PASS at 2de9b5b, run 47825692509 at 13:23:27Z, predates this result. Prior reports in conversation, not full historical transcripts or exhaustive archive. Separate RH physical project, no other lanes or old gates modified.

## Actual core, not an assumed indicial boundary condition

Use PG136 hypotheses: clipped nontrivial smooth local stationary radial profile with finite energy, N>=2, lambda>0, positive constant M (PG135 subcritical existence), f->pi at origin; or the same assumed profile with bounded positive varying M(r) tending to M0>0. Write x=log r, u=pi-f, v=u_x, e=exp(-2a), k=lambda N²/r², A=e+k sin²u, H=k sin²u/e. PG136 gives a->a_c finite, b=a_x=O(r^(2/3)), and P=A v>=0 on the left tail. Local uniqueness excludes u=0 at finite x; P_x=(e N²+k v²)sin u cos u>0 on that tail, so P>0 there (otherwise P would be negative earlier). Set w=v/sin u>0. The exact tangent equation, by differentiation, is
w_x=[cos u (N²-w²)+2b w+2H w(1-cos u w)]/(1+H).
Also (log tan(u/2))_x=w, hence int_-infty^X w=+infty.

1. Uniform upper bound: for w>=N+1 sufficiently far left, w_x<=-c w² with c>0 independent of H>=0, since cos u tends to 1 and b tends to 0. A point above the barrier forces all earlier points above it, by its strictly negative derivative at the barrier. Backward finite-x blowup contradicts smooth existence. Thus w<=N+1 sufficiently far left.
2. For each 0<epsilon<1, at 0<w<=1-epsilon sufficiently far left, both the H-free term and H term in the numerator give w_x>=c_epsilon w, uniformly in H. A point below that barrier forces all earlier points below; integration yields w(s)<=w(x)exp(c_epsilon(s-x)) for s<x and contradicts divergence of the integral of w. Hence liminf w>=1.
3. At 0<w<=1 the numerator is strictly positive on a sufficiently far left interval (N>=2, b small, cos u near 1). If w(x)<1, it would be increasing throughout the earlier tail below 1, contradicting liminf>=1. Therefore w>=1 there. Integrating the exact log-tangent identity gives u=O(r), so H is bounded. With bounded H, w_x is uniformly positive on [1,1+eta] for some eta>0 sufficiently small and r sufficiently small. The same backward barrier argument now forces w>=1+eta. Thus u=O(r^(1+eta)) and H=O(r^(2eta)) tends to zero.
4. With H->0 and w bounded, the limiting equation is w_x=N²-w²+o(1). For each small epsilon, below N-epsilon (and above 1+eta) the derivative is uniformly positive, and above N+epsilon uniformly negative. Backward integration contradicts the preceding lower or upper bounds. Thus w->N. More quantitatively z=w-N obeys z_x=-(N+w)z+g, g=O(|b|+H+u²)=O(r^alpha) for some alpha>0. The bounded solution has the forward-from-minus-infinity integral z(x)=int_-infty^x exp(-int_s^x (N+w))g(s)ds, hence z=O(r^alpha). Integrability of z in x gives u~C r^N with 0<C<infty and v~NC r^N. C is selected by the full background, not universal.

Now scalar equation b_x=M(r)r² a-e(v²+N² sin²u), b(-infty)=0, implies b/r²->M0 a_c/2 and (a-a_c)/r²->M0 a_c/4. With H=O(r^(2N-2)), repeating the stable integral gives z=O(r²) for N>=2. In particular
lim_(r->0) z/r² = [N M0 a_c + 1_(N=2) 2N(1-N)lambda N² exp(2a_c) C²]/(2N+2).
This follows from z_x+2Nz=2Nb+2H N(1-N)+o(r²), followed by the same integral with s=x-h. No numerical fit. For N>=3 the coefficient is positive if a_c>0; N=2 also retains a quartic-gradient term, so sign need not be positive. This is a local prediction independent of the far-field amplitude. In particular f-pi=O(r^N), f_r=O(r^(N-1)), a_r=O(r), removing the earlier differentiability gap for the stated actual radial profile. No nonradial nonlinear regularity theorem claimed.

## Regular origin canonical space and quantitative graph estimate

For PG131's actual PG126 matrices at threshold omega=1, set 0<m<N integer. Direct substitution of the above bounds gives A->diag(e_c,e_c,1), B->diag(0,-N e_c,0), C->blockdiag(e_c[[m²+N²,-2Nm],[-2Nm,m²+N²]],m²), with deviations O(r²). Indeed v cot f=N+O(r²), all lambda/r² terms are O(r^(2N-2)), tangent-scalar terms O(r^N); the bounded pin controls also enter at O(r²). Here e_c=exp(-2a_c). The canonical K of PG138 has K-K0=O(r²). The eigenvalues of K0 are +/-nu_i, nu=(N-m,N+m,m); eigenvectors have displacement O_i=( (1,1,0)/sqrt2,(1,-1,0)/sqrt2,(0,0,1) ) and traction (+/-nu_i A0+B0)O_i. In particular the eigenbasis W is invertible, even with repeated nu.

In W coordinates write K=D+F(x), D=diag(D_+,D_-), D_+=diag(nu_i), D_-=-D_+, ||F||<=kappa exp(2x) on a sufficiently small left interval x<=X. kappa is a finite but uncomputed background-dependent constant. Put nu0=min nu_i>0. The invariant positive graph G (negative coordinates G times positive coordinates) obeys
G_x=D_-G-GD_++F_-+ +F_--G-GF_++-GF_+-G.
For clarity the last term denotes the product -G F_(+,-) G, not a sum. The integral from -infty to x uses the kernel exp(D_-(x-s)) [nonlinear forcing] exp(-D_+(x-s)). In the weighted supremum norm sup exp(-2x)||G|| use radius A_g=2kappa/(2+2nu0), and choose X so g=A_g exp(2X)<=1/4 and kappa exp(2X)<=nu0/4. The forcing is bounded by kappa exp(2x)(1+g)^2; the weighted kernel norm is 1/(2+2nu0), giving invariance. Its Lipschitz constant is <=kappa exp(2X)(2+2g)/(2+2nu0)<1. Hence a unique graph with G=O(r²). On it positive coordinates obey a system with symmetric part bounded below by nu0-kappa exp(2X)(1+g)>0, so every graph solution decays backwards. Off it the defect h=negative-G positive obeys h_x=(D_-+F_---G F_+-)h, meaning D_-+F_(-,-)-G F_(+,-); its symmetric part is strictly negative uniformly, so any nonzero defect grows unbounded backwards. Thus exactly a three-dimensional space of bounded canonical solutions, all tending to zero. By conserved PG138 pairing it is Lagrangian. This pays the actual regular-origin subspace existence in the stated 0<m<N class; no claim for zero indicial exponent m=N or other angular sectors.

For finite cutoff x0<=X take graph G_h(x0)=0 (the exact limiting positive eigenspace in these coordinates). The same weighted invariant ball holds for the integral from x0, and the difference of the two Riccati equations has dissipative linear part D_- Delta-Delta D_+ plus terms of norm <=kappa exp(2X)(2+2g)||Delta||. Duhamel and Gronwall give
||G_h(x)-G(x)||<=A_g exp(2x0) exp(-nu0 (x-x0)), x0<=x<=X.
The projector gap in canonical coordinates is bounded by 2 cond(W) times this graph difference (compare graph vectors with the same positive coordinates, then bound both directed gaps). This estimate is for the true background and the limiting-eigenbasis initialization; PG138 instead used A(x0),B(x0), adding an O(r0²) initial discrepancy requiring a separately bounded coefficient. Further propagation to a fixed larger interface and finite-background errors still require validated bounds. No explicit X,kappa, propagated projector error or certified mixed-mode separation yet.

## Physical test and executed experiment
Measure small-radius winding tilt and scalar amplitude/gradient in calibrated length units; independently determine M0,lambda,N and central a_c. Compare scalar b/(M0 a_c r²/2) and slope (u_x/sin u-N)/r² with the above coefficient. For N=2 the amplitude C also needs measurement; N>=3 does not. Finite resolution, very small u and differentiation noise, material assumptions and radial symmetry limit this observable. No arithmetic input or independently observed data.

Executed local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg139.py, exit 0. 12 nonlinear BVPs, N=2,3, lambda=.7, three material profiles, two inner cutoffs -5,-7, outer radius 48. Use u directly to avoid cancellation at f=pi. All programmed assertions passed. Fixed random seed 139, c=-.041618748982068576,d=.039035657626288245. Fine r=.02 rows kind,N,a_c,C,slope coefficient,normalized scalar b,normalized slope:
native,2,.327943117654,.396563095053,-.456324354098,.999651607684,.999879786031
power,2,.271928740204,.338504686503,-.255156441988,.999729146926,1.000009133540
random,2,.334379104517,.404223220080,-.484143470111,.999640779030,.999866429473
native,3,.152780578001,.042397064081,.057292716750,1.000049784192,.999914802074
power,3,.114461962799,.035972192813,.053654045062,1.000042235988,.999945601962
random,3,.160516555807,.044233539423,.060038423224,1.000042370125,.999901979895.
At r=.02 maximum fine discrepancy from 1 in either ratio <.00036; coarse-to-fine slope ratio changes <.0015. At r=.16 fine ratios deviate up to .023, consistent with preasymptotic corrections. C estimated at smallest measurement radius, a_c approximated by inner trace; no independent true-core measurements. Left Robin uses leading analytical asymptotic, not an independent test of its exponent; outer wall fixed. These are approximate stationary BVPs, not certified global minimizers. Generic controls reproduce the slope law with their calibrated material M0. No independent replay, fresh CI, interval bounds or laboratory validation. No fundamental arithmetic signature.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
N=3;lam=.7
c,d=np.random.default_rng(139).uniform(-.25,.25,2)
def mat(x,kind):
 r2=np.exp(2*x)
 if kind=='native':return np.ones_like(x)
 if kind=='power':return 1+.25/(1+r2)**.5
 return np.exp(c*np.exp(-r2/16)+d/(1+r2))
def solve(N,kind,L,R,old=None):
 x=np.linspace(-L,np.log(R),900);p=2*N+2
 def fun(x,y):
  u,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(u);cs=np.cos(u);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*cs+2*e*b*v+2*k*s*s*v-k*s*cs*v*v)/A,b,r2*mat(x,kind)*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return [l[1]-N*l[0],l[3]-mat(-L,kind)*np.exp(-2*L)*l[2]/2,r[1]-N*np.sin(r[0]),r[3]+p*r[2]]
 z=x-np.log(lam**.25*(N/2)**.5);u=2*np.arctan(np.exp(N*z));v=N*np.sin(u);a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
 y=np.array([u,v,a,b]) if old is None else old.sol(np.clip(x,old.x[0],old.x[-1]))
 if old is not None:
  lo=x<old.x[0];hi=x>old.x[-1];y[0,lo]=old.y[0,0]*np.exp(N*(x[lo]-old.x[0]));y[1,lo]=N*y[0,lo];y[2,lo]=old.y[2,0];y[3,lo]=mat(x[lo],kind)*np.exp(2*x[lo])*y[2,lo]/2
  z=x[hi]-old.x[-1];y[0,hi]=np.pi+(old.y[0,-1]-np.pi)*np.exp(-N*z);y[1,hi]=N*np.sin(y[0,hi]);y[2,hi]=old.y[2,-1]*np.exp(-p*z);y[3,hi]=-p*y[2,hi]
 sol=solve_bvp(fun,bc,x,y,tol=2e-10,max_nodes=30000);assert sol.success,(N,kind,sol.message);return sol
print('random',c,d,flush=True)
for N in (2,3):
 for kind in ('native','power','random'):
  old=None; rows=[]
  for L in (5,7):
   old=solve(N,kind,L,48,old);rs=np.array([.02,.04,.08,.16]);u,v,a,b=old.sol(np.log(rs));ac=old.y[2,0];M0=mat(-100.,kind);C=u[0]/rs[0]**N
   z=v/np.sin(u)-N;co=(N*M0*ac+(2*N*(1-N)*lam*N*N*np.exp(2*ac)*C*C if N==2 else 0))/(2*N+2)
   row=np.array([u/rs**N,b/(M0*ac*rs**2/2),z/(co*rs**2)]).T;rows.append(row)
   print(N,kind,L,len(old.x),'ac,C,coeff',ac,C,co,'rows',row.tolist(),flush=True)
   assert np.all(np.isfinite(row)) and np.all(u>0) and np.all(v>0)
  assert np.max(abs(rows[-1][0,1:]-1))<.15,(N,kind,rows[-1][0])
  assert np.max(abs(rows[-1][0]/rows[0][0]-1))<.15
print('final assertions passed')
~~~

RESUME HERE: audit core w barriers and graph contraction; derive explicit bound constants for a certified actual background and propagate graph/dark trace errors to one common interface, rather than further unvalidated cutoff sweeps. No broad RH-as-physics discovery or decisive falsification; no user notification. No changes to previous records, protected workflows, physical gates or schedules.
