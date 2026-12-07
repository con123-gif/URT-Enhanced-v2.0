# P-G133 — Screened texture: leading slope cancellation at a material coupling

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional asymptotic prediction and finite numerical test. P1/G1 OPEN. Manager handoff; not a fundamental arithmetic discovery.

Preflight: read live AGENTS, state 91e1c96f, log 4fccb595, research protocol ca67d897, continuity 61459cfd, board 525ad66e (M133 retains mixed-mode traction lane). Native CI summary d9491a05 reports PASS for ed082d4, unrelated to this calculation. Exact previous PG132 commit 8400b0c7ba346565695d27339cfea1ca0ea9ad86 recovered including its ODE and replay. Earlier PG131 conditional uniqueness and PG130 discrete matching are historical, not re-executed here. Full historic conversation and exhaustive archive not recovered. No edits outside specialist path.

## Derivation and independent physical prediction

Use the actual PG132 radial stationary model, x=log r, v=f_x, b=a_x, e=exp(-2a), k=lambda N^2/r^2, A=e+k sin^2 f:
v_x=(e N^2 sin f cos f+2e b v+2k sin^2 f v-k sin f cos f v^2)/A,
b_x=r^2 a-e(v^2+N^2 sin^2 f).
Radius in screening lengths; lambda is the dimensionless material coupling in those units, N integer winding >=2. Assume a smooth decaying exterior satisfying PG132's explicit tangent and small slope envelopes. Do NOT assert global core existence. Let p=2N+2, C=lim r^N tan(f/2)>0, z=v/sin f+N. PG132 implies z,z_x,a,b=O(r^-p), tan(f/2)=C r^-N (1+O(r^-p)). Thus the physical scalar source S=e(v^2+N^2 sin^2 f)/r^2 satisfies
S=M r^-p + O(r^(-p-2N)), S'= -p M r^(-p-1)+O(r^(-p-2N-1)), M=8N^2 C^2.
The derivative estimate uses w=z-N, w_x=O(r^-p), f_x=w sin f, a_x=b; no differentiation of a bare big-O is used.

L0=-d_r^2-r^-1 d_r+1, L1=L0+r^-2. L0 a=S, L1 a'=S'. For r^-j, L0 r^-j=(1-j^2/r^2)r^-j; L1 r^-j=(1-(j^2-1)/r^2)r^-j. Subtract a_trial=M(r^-p+p^2 r^(-p-2)) and d_trial=-M[p r^(-p-1)+(p+2)p^2 r^(-p-3)] from a and a' respectively. Because 2N>=4, their residual sources are O(r^(-p-4)) and O(r^(-p-5)). For sufficiently large fixed R, each residual is bounded by a positive constant times the corresponding power (L_j on that power has positive leading coefficient) plus the decaying homogeneous K_j(r)/K_j(R) boundary correction, by the maximum principle applied to both signs and the decaying boundary. Hence
a=M[r^-p+p^2 r^(-p-2)]+O(r^(-p-4)),
b=-M[p r^-p+(p+2)p^2 r^(-p-2)]+O(r^(-p-4)).

The exact PG132 backward Riccati equation is z_x=c0 z+g,
c0=e cos f (2N-z)/A,
g=(2e b w+2k sin^2 f w-2k sin^2 f cos f w^2)/A.
Here c0=2N+O(r^-2N), k sin^2 f/e=4 lambda N^2 C^2 r^-p+O(r^(-p-2N)).
Insert into z_x-2N z and absorb (c0-2N)z into O(r^(-p-4)):
z_x-2N z=G0 r^-p+G2 r^(-p-2)+O(r^(-p-4)),
G0=8 N^3 C^2 [2p-lambda(N+1)],
G2=16 N^3 C^2 (p+2)p^2.
The bounded solution is the backward integral against exp(-2N(s-x)); integrating each power yields
z/C^2 = -8 N^3 [2p-lambda(N+1)] r^-p/(p+2N)
        -16 N^3 (p+2)p^2 r^(-p-2)/(p+2+2N)
        + O(r^(-p-4)).
In particular the leading coefficient vanishes for lambda=4 (since p=2N+2), for EVERY winding N>=2. It is negative for lambda<4 and positive for lambda>4. At lambda=4 the next coefficient is strictly negative: faster slope convergence is not an exact Bogomolny profile or a vanishing field. This is cancellation between scalar screening and gradient stiffness in the same native ODE; not fitted to a spectrum. The material value 4 is not derived as nature's coupling, the previous native example used .7, and the asymptotic hypotheses are still conditional.

Concrete physical observable: independently measure screening length and dimensionless gradient coupling, winding N, and far-field tangent amplitude C; measure d log tan(f/2)/d log r +N. Predict a sign reversal in the leading normalized slope across coupling 4 and suppression by two further inverse powers at coupling 4, with explicit second coefficient. Neither RH nor a prime or golden frequency enters. The amplitude C is set by the texture trace, not universal. Finite walls, discretization, and physical realizability constrain the measurement.

## Executed experiment

Eight nonlinear exterior BVPs with prescribed inner trace (not a certified infinite exterior). Directly solve exact ODE in scaled variables y=log(r^N tan(f/2)/C0), Z=z r^p/C0^2, Abar=a r^p/C0^2, B=b r^p/C0^2, with C0 the chosen inner amplitude, not the unknown limit C. R=12, L=128; y(R)=0, Abar(R)=8N^2*trace_factor, Z(L)=Abar(L)=0. The zero outer conditions do not impose predicted slope coefficient; the initial guess does, so independent initialization is desirable in a future check. At intermediate radii use C_local=C0 exp(y); equals C up to O(r^-p) under the infinite hypotheses, not certified for finite profiles. Power-law controls with couplings .7 and 5, N=2,3, and winding controls N=2,3,4 at 4. Randomized inner amplitude and scalar trace at 4 (seed 133); not a random medium or an independent material law. No primes or zeta input. Results, normalized slope z r^p/C_local^2 for lambda !=4, and z r^(p+2)/C_local^2 for lambda=4, at r=20,32,48:

N lambda predicted measured
2 .7 -63.36 -72.70789181 -66.58524148 -64.73872021
2 4 -3072 -3739.37595507 -3302.81367 -3184.64783429
2 5 19.2 9.85137803 15.97454583 17.81671205
3 .7 -203.657142857 -263.62494593 -222.62166828 -211.52970966
3 4 -17280 -23987.12134435 -19419.67510924 -18138.90427438
3 5 61.714285714 1.74648198 42.74975892 53.84143028
4 4 -61440 -102210.10925105 -73199.16722295 -65925.10498306
3 4 (random trace) -17280 -24012.65411784 -19419.68968861 -18138.90425471

All eight BVPs converged, 2972–3426 nodes, and all programmed assertions passed in local Python/SciPy. Worst r=48 relative discrepancy approximately 12.76% (N=3, lambda=5); lambda=4 discrepancy still 7.30% at N=4. Finite-domain sign may differ near core: e.g. lambda=4 inner slope defect positive under these traces, whereas far-field sign negative. No exact infinite-domain fit or proof from finite data. No core matching, interval certificate, independent replay, lab validation or fresh CI for this specific result. No new fundamental physical law or arithmetic mode.

Executed replay (same operations, local container):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
rng=np.random.default_rng(133)
R=12.; L=128.
for N,lam,C,trace_factor in [(2,.7,1,1),(2,4,1,1),(2,5,1,1),(3,.7,1,1),(3,4,1,1),(3,5,1,1),(4,4,1,1),(3,4,float(rng.uniform(.5,1.5)),float(rng.uniform(.5,1.5)))]:
 p=2*N+2
 def fun(x,Y):
  y,Z,A,B=Y; r=R*np.exp(x); d=C*C*r**(-p); f=2*np.arctan(C*np.exp(y)*r**(-N)); s=np.sin(f); c=np.cos(f); z=d*Z; w=z-N; a=d*A;b=d*B;e=np.exp(-2*a);k=lam*N*N/r**2;den=e+k*s*s
  c0=e*c*(2*N-z)/den; ks=k*s*s/d; g=(2*e*B*w+2*ks*w-2*ks*c*w*w)/den
  return np.array([z,(p+c0)*Z+g,p*A+B,p*B+r*r*A-e*(w*w+N*N)*s*s/d])
 def bc(l,h):return [l[0],l[2]-8*N*N*trace_factor,h[1],h[2]]
 x=np.linspace(0,np.log(L/R),600);r=R*np.exp(x); a=8*N*N*(1+p*p/r**2); b=-8*N*N*(p+(p+2)*p*p/r**2); lead=-8*N**3*(2*p-lam*(N+1))/(p+2*N); second=-16*N**3*(p+2)*p*p/(p+2+2*N)
 Y=np.array([np.zeros_like(r),lead+second/r**2,a,b]);sol=solve_bvp(fun,bc,x,Y,tol=2e-8,max_nodes=30000);assert sol.success,sol.message
 r=np.array([20.,32.,48.]);y,Z,A,B=sol.sol(np.log(r/R));scale=np.exp(2*y);norm=Z/scale
 if lam==4:
  measured=norm*r*r;pred=second;rel=np.max(abs(measured[1:]/pred-1));assert rel<.23
 else:
  measured=norm;pred=lead;rel=abs(measured[-1]/pred-1);assert rel<.2
 print(N,lam,C,trace_factor,'nodes',len(sol.x),'pred',pred,'measure',measured,'rel',rel,'A ratio',A/(8*N*N*scale),'z at R',sol.sol(0)[1]*C*C*R**(-p))
~~~

RESUME HERE: derive a genuine nonlinear exterior contraction with inner trace, using the newly explicit asymptotic corrections to bound its Dirichlet-to-Neumann map, then match to the core and return to mixed-mode traction. This cycle extracted a falsifiable material prediction rather than claiming that contraction or matching is solved. Manager: audit coefficient signs and two-term maximum-principle residuals; no arithmetic identification. Previous research, protected workflows and schedules untouched.
