# P-G134 — Certified small-trace nonlinear exterior for screened winding texture

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exterior theorem and finite tests; P1/G1 OPEN. Manager handoff: no fundamental arithmetic identification.

Preflight: live AGENTS a45bff80, state 91e1c96f (opening section), log 4fccb595 (opening 100 lines), protocol ca67d897, continuity 61459cfd, latest board ec422494 (M134 retains mixed-mode traction lane), summary a1ba3b22 (PASS for 1c20671, not this work). Exact PG133 commit 83c95a4d7ef200a267dbea3d3984a83cb0ebb3f7 and its original PG132 ODE recovered, plus current conversation summaries of PG130–133. Full historical transcript, exhaustive archive/registry and all unrelated Cathedral ledgers not read. Separate redirected project; no Cathedral gate, queue, registry or workflow modifications.

## Nonlinear half-line existence and local uniqueness, with explicit constants

Use the original PG133/PG132 stationary ODE. Set R=32 screening lengths, N in {2,3,4}, material coupling 0<=lambda<=5, p=2N+2, t=p-1, q=R/r, x=log(r/R). Prescribe U(R)=u0 with 0<u0<=.002, a(R)=a0 with |a0|<=1e-5. These are selected boundary/material test ranges, not fitted physical constants. Let U=tan(f/2)=u0 q^N exp(y), y(0)=0, z=y_x=f_x/sin(f)+N, w=z-N, b=r a', e=exp(-2a), k=lambda N²/r². Original equations:
  L0 a=S=e(w²+N²)sin²(f)/r², L0=-d_r²-r^-1 d_r+1,
  z_x=c0 z+g, c0=cos(f)(2N-z)/(1+H),
  H=k sin²(f) exp(2a), g=(2bw+2Hw-2H cos(f)w²)/(1+H).
 
Define ||v||_j=sup_(r>=R) |v|/q^j. Closed complete ball B in continuous (z,a) with ||z||_t<=.01, ||a||_p<=.001, metric D=max of the two unscaled weighted differences. Given input:
1. integrate y(x)=int_0^x z(s)ds, form U,f,S from the INPUT z,a.
2. Solve L0 A=S, A(R)=a0, A(infty)=0, and put B_r=r A'. (Uppercase A,B_r are output fields, not the original gradient coefficient.)
3. In c0,g use input z,f but OUTPUT A,B_r in H,b. Form F=(c0-2N)z+g. Set Z(x)=-int_x^infty exp[-2N(s-x)] F(s) ds. Map (z,a)->(Z,A). A fixed point solves the actual equations; no linearization in this argument.

Scalar inverse: L0 q^p=(1-p²/r²)q^p>=q^p/2 because p<=10,R=32. Comparison with (|a0|+2||S||_p)q^p yields ||A||_p<=|a0|+2||S||_p. Existence follows by solving Dirichlet problems with outer zero on finite intervals, same comparison, local derivative bounds and subsequential C² convergence (continuous S, ODE); uniqueness follows from max principle and decay. For any r, mean value on [r,r+1] yields a point with |A'|<=2||A||_p q(r)^p. Integrate (r A')'=r(A-S) back to r; using (r+1)/r<=2 obtains
  |A'(r)|<=2(3||A||_p+||S||_p) q(r)^p,
  ||B_r||_t<=64(3||A||_p+||S||_p).
Same estimates for differences with identical a0.

Explicit ball bounds: |y|<=.01/t<=.002, U<=.003 q^N, |sin f|<=.006 q^N, |cos f-1|<=.000018 q^(2N), |w|<=5, e<=1.003. Therefore ||S||_p<=1.5e-6, ||A||_p<=1.3e-5, ||B_r||_t<=.0026. Output H<=3e-6 q^p (k<=.079 q²), |c0-2N|<=.011, ||g||_t<=.02618, ||F||_t<=.02629. Backward integral divides the weighted norm by 2N+t>=9. Thus ||Z||_t<=.002922, well inside B.

Explicit Lipschitz bounds for two inputs distance D: |delta y|<=D/t, |delta U|<=.0006 D q^N, |delta sin f|<=.0012 D q^N, |delta cos f|<=7.2e-6 D q^(2N), |delta e|<=2.006 D q^p. The difference in S is bounded by [2.006*41*36e-6 + 1.003*(10*36e-6+41*1.44e-5)] D q^p/1024 <4e-6 D q^p. Scalar inverse gives ||delta A||_p<=8e-6 D, ||delta B_r||_t<=.001792 D. Hence |delta H|<=1.2e-6 D q^p from k<=.079q², exp(2A)<=1.003 and |delta sin² f|<=1.44e-5 D q^(2N). Direct product differences give |delta c0|<=1.001 D. For g, its numerator difference in ||.||_t is at most
  10*.001792 + 2*.0026 + 60*1.2e-6 + 3e-6*(2+20+50*7.2e-6)
times D. Division by 1+H adds at most .02618*1.2e-6 D. Total <.024 D. Thus ||delta F||_t<(.011+.01*1.001+.024)D, ||delta Z||_t<.006 D. The scalar difference bound is smaller. Banach gives existence and uniqueness IN THIS BALL, with contraction factor .006 and a posteriori iteration error <=.006/(1-.006) times successive iterate difference. Does not prove global uniqueness outside the ball, or that a core reaches this trace.

Bootstrap: fixed point smooth by the ODE, z,z_x=O(r^-t), y tends to finite y_inf, U=C r^-N(1+O(r^-t)), C=u0 R^N exp(y_inf)>0. S'=O(r^(-p-1)) follows by differentiating its actual expression, using z_x,b=O(r^-t), f_x=w sin f. L1 A'=S', L1=L0+r^-2. The already established A' decay and comparison to r^(-p-1) for sufficiently large radius, plus decaying homogeneous K1 correction or a larger power-barrier boundary coefficient, give A'=O(r^(-p-1)). Then b=O(r^-p), c0-2N=O(r^-2N)+O(z), g=O(r^-p), and F=O(r^-p) since t+2N>=p and 2t>=p. Backward integral gives z,z_x=O(r^-p), y-y_inf=O(r^-p). Thus the asymptotic hypotheses on these fields in PG133 hold for this constructed exterior, and its material slope cancellation can be applied here without presuming exterior existence. PG133 coefficients not independently rederived this run.

Physical prediction: fixed weak texture and screened field at a circle determine a unique small stationary exterior and a unique two-component inward matching datum (z(R),b(R)) in the stated class, in screening-length units. Calibrate material lambda and winding independently; measure the tangent and screened scalar at R and both radial derivatives, compare with the fixed-point solution. No independently measured parameters used here. A core cannot freely choose the two slopes while retaining this exterior. No assertion that this matches the true nonlinear core, nor that the stationary branch is dynamically stable. The finite-wall slope data below quantify one practical systematic error, not certified error estimates for the infinite map.

## Executed finite tests

24 exact nonlinear ODE BVP solves in local Python/SciPy (/tmp/pg134.py, exit 0), eight traces with three outer radii 64,128,256. Zero initial guess in all four scaled variables (no imposed predicted slope). All converged, 1334–2348 adaptive mesh nodes. On 3000 samples each, maximum weighted z,a,b norms respectively 8.83e-8, 6.61e-8, 2.26e-6, below the ball bounds. Largest absolute change in either scaled interface slope between L=128 and 256 is 1.261e-4 (between 64 and 256: .13401). Scaled slopes at L=256 (z,b divided by d0=u0²/R²):
 N lambda trace-factor    z/d0         b/d0
 2 .7 1                  -62.28726495 -162.69893091
 2 4 1                     1.07262830 -162.69895092
 3 .7 1                 -197.11075269 -464.36016963
 3 4 1                     6.54638984 -464.36016971
 4 5 1                   165.71064988 -983.98186533
 2 0 1                   -75.72724292 -162.69892667
 2 4 1.00426288657         .58515002 -167.13363982
 3 4 1.28011868857       -95.99641486 -1119.76146689
Last two use independent seeded random boundary amplitudes u0=.00143405516014 and .0000318660105337. Power-law tangent amplitudes R^-N for first six, lambda=0 is removed gradient-stiffness control. Randomized traces, not random media. Finite BVP uses z(L)=a(L)=0, not infinite fixed-point iteration; its sampled ball membership does not prove infinite-domain convergence or certified core matching. No independent replay, lab validation or fresh result-specific CI. No autonomous prime-log frequencies or fundamental RH law.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
R=32.;rng=np.random.default_rng(134)
cases=[(2,.7,R**-2,1.),(2,4.,R**-2,1.),(3,.7,R**-3,1.),(3,4.,R**-3,1.),(4,5.,R**-4,1.),(2,0.,R**-2,1.),(2,4.,float(rng.uniform(.5,1.5))*R**-2,float(rng.uniform(.5,1.5))),(3,4.,float(rng.uniform(.5,1.5))*R**-3,float(rng.uniform(.5,1.5)))]
for N,lam,u,fac in cases:
 p=2*N+2;d0=u*u/R**2;a0=8*N*N*d0*fac
 assert u<=.002 and a0<=1e-5
 vals=[]
 for L in [64.,128.,256.]:
  def fun(x,Y):
   y,Z,A,B=Y;r=R*np.exp(x);q=R/r;d=d0*q**p;f=2*np.arctan(u*q**N*np.exp(y));s=np.sin(f);c=np.cos(f);z=d*Z;w=z-N;a=d*A;b=d*B;e=np.exp(-2*a);k=lam*N*N/r**2;den=e+k*s*s
   c0=e*c*(2*N-z)/den;ks=k*s*s/d;g=(2*e*B*w+2*ks*w-2*ks*c*w*w)/den
   return np.array([z,(p+c0)*Z+g,p*A+B,p*B+r*r*A-e*(w*w+N*N)*s*s/d])
  def bc(l,h):return [l[0],l[2]-a0/d0,h[1],h[2]]
  x=np.linspace(0,np.log(L/R),500);Y=np.zeros((4,len(x)));sol=solve_bvp(fun,bc,x,Y,tol=1e-7,max_nodes=30000);assert sol.success,sol.message
  x=np.linspace(0,np.log(L/R),3000);y,Z,A,B=sol.sol(x);q=np.exp(-x);d=d0*q**p
  norms=[np.max(abs(d*Z/q**(p-1))),np.max(abs(d*A/q**p)),np.max(abs(d*B/q**(p-1)))]
  assert norms[0]<.01 and norms[1]<.001 and norms[2]<.0026
  vals.append(sol.sol(0)[[1,3]])
  print(N,lam,u,fac,L,len(sol.x),'norms',norms,'scaled slopes',vals[-1],flush=True)
 print('cutoff diff',np.max(abs(vals[0]-vals[2])),np.max(abs(vals[1]-vals[2])),flush=True)
~~~

RESUME HERE: certify an actual core-to-exterior match using the small-trace exterior map, with independent bounds on its slopes and the core residual. Then return to mixed-mode threshold traction. Manager: audit explicit contraction constants and distinction between local stationary uniqueness and nontrapping. Previous research, protected workflows, schedules unchanged.
