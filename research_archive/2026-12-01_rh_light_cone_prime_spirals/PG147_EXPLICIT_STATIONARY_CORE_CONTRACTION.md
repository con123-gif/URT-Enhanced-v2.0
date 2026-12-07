# P-G147 — Constructive stationary core envelope, including the singular endpoint
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conditional central-trace theorem and local experiment. P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: root AGENTS, leading state/log/protocol/continuity and PRIME_GEOMETRY, BOARD M147, PG137/138/139/140 and exact PG146 9ad4f9b233a51082319dbc737dec392163d0dbb3 read. PG139 gives asymptotic core existence for actual radial stationary profiles, PG140 requires explicit envelopes; PG146 gives conditional exterior errors. CI summary 34d4cf1 reports unrelated PASS at 6e9fe1d, run 47913967392, 21:04:37Z; not validation of this result. Historical full transcripts and unrelated archives/ledgers not exhaustively retrieved. Separate lane; no old gates, queues, registry, workflows or peer files changed. Choice: complete a bounded core-certification step rather than further far-wall sweeps; manager may retire this model as an arithmetic generator.

## Exact local construction with central data, not an assumed sampled envelope

Use PG139 stationary equations, N=3, lambda=.7 (bound below also holds for 0<lambda<=1), dimensionless radius r in screening-length units. Material M(r) continuous positive, bounded by 1.5 on [0,R], R=.02. Set t=r² (not physical time), x=log r, u=pi-f, w=u_x/sin u, z=w-N, a scalar strain, b=a_x. Prescribe central a_c in [0,.35] and 0<c<=.05 where c=lim tan(u/2)/r^N. These are central data, NOT constants fixed by RH or independently certified for the global winding minimizer. Define
 tan(u/2)=c t^(N/2) exp(t Y), z=t Z, a=a_c+t A, b=t B.
Put h=c² t^N exp(2tY), S=4h/(1+h)²=sin²u, d=2h/(1+h)=1-cos u, C=1-d, H=lambda N² S exp(2a)/t (continuous at t=0). Then the exact PG139 equations give
 Y_x=Z-2Y, A_x=B-2A,
 Z_x=-(2N+2)Z+G,
 B_x=-2B+F,
 G=[2N(d+H)Z-C t Z²+2Bw+2(H/t)w(1-Cw)]/(1+H),
 F=M(sqrt(t))a-exp(-2a)(w²+N²)S/t, w=N+tZ.
All quotients at t=0 are extended continuously (N=3). Integrating from the regular endpoint gives a fixed point on continuous vectors (Y,Z,A,B) on [0,T], T=R²:
 Y_new(t)=1/2 int_0^1 Z(ts) ds;
 Z_new(t)=1/2 int_0^1 s^N G(ts) ds;
 A_new(t)=1/2 int_0^1 B(ts) ds;
 B_new(t)=1/2 int_0^1 F(ts) ds.
No imposed finite-radius boundary or numerical integration enters this statement.

Use the closed box of component supremum norms (.2,.3,.15,.3), unweighted maximum metric. On it t<=.0004, |w|<=3.001, S<=.011 t³, d<=.006 t³, H<=.2 t² (lambda<=1, exp(2a)<=exp(.70012)), exp(-2a)<=1.001. Direct triangle bound |G|<1.81, |F|<.526. Thus output bounds (.15,.22625,.15,.263) lie in the box. The source G Jacobian row sum is <6.02: its B derivative is <=6.002, Z derivative is <=6(d+H)+2t*.3+2t*.3+2H(1+2*3.001)<.0005. For Y,A use |d_Y|=tS, |C_Y|=tS, |H_Y|<=2tH, |H_A|=2tH, and |(H/t)_{Y,A}|<=2H, giving each derivative <.00001 by the quotient rule (denominator >=1, numerator magnitude <=1.81(1+H)); d_A=C_A=0. For F, use |S_Y|<=2tS and derivative of exp(-2a) in A: row sum <=1.5t+4t*1.001*(3.001²+9)*.011t²+2t*1.001*3.001*.011t²<.001. Therefore row Lipschitz bounds after integration are .5,6.02/8,.5,.001/2, all <=.76. Banach gives a unique fixed point in the box, and convergence in exact sup norm with a posteriori bound .76/(1-.76) times last iterate difference. Differentiating integrals for t>0 recovers actual stationary equations. The limiting constants are (N M(0)a_c/16,N M(0)a_c/8,M(0)a_c/4,M(0)a_c/2) in the displayed component order; the PG139 asymptotics show any actual profile with these central parameters starts in the box on a sufficiently small interval (all limiting values strictly inside). Restricted fixed-point uniqueness and ordinary local ODE uniqueness for r>0 then show the exact profile equals this constructed one up to R. Thus PG140 core-envelope hypotheses can be supplied by central data bounds rather than sampling: |u|<=.101 r³, |u_x|<=.304 r³, |a-a_c|<=.15 r², |u_x cot u-N|=|w cos u-N|<=.301 r². The last distinction matters: PG140 uses v cot u, not v/sin u; |w cos u-N|<=|z|+3.001 d. No global shooting or central-parameter enclosure has been supplied.

## Executed physical-model experiment

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg147.py, exit 0. Three cases: native constant M, previous PG139 positive power and randomized material laws. Central data taken from PG139 finite BVP values, not fitted to a spectrum; material profiles and c,a_c are selected inputs. Two numerical integral discretizations (257 grid /16 quadrature nodes and 1025/32), each 24 iterations, plus three independent scaled ODE integrations from x=-12 to log R with leading central data. All assertions passed. Fine endpoint Y,Z,A,B:
native .02864514,.05728785,.03819610,.07639411
power .02682630,.05365114,.03577012,.07154177
random .03001774,.06003255,.04002647,.08005464.
Maximum componentwise grid-refinement difference 1.846e-15, maximum sampled integral/ODE difference 5.541e-13, final floating iterate differences zero (not exact error). Native sampled maxima of u/r³, u_x/r³, |A|, |Z|: .04239755,.12719362,.03819610,.05729272; power .03597258,.10791851,.03577012,.05365405; random .04423407,.13270327,.04002647,.06003842. Numerical envelopes report Z, not the slightly different cotangent slope. Quadrature and interpolation not outward-rounded, so these receipts are not rigorous numerical enclosures; the analytic box theorem is independent of those samples. No laboratory data, global BVP proof, central input certification or independent replay. Generic controls obey the same local mechanism. Falsifiable physical prediction: with calibrated N=3, material screening and measured central strain and tilt amplitude in the specified box, the near-core displacement, gradient and strain must obey the above uniform bounds through r=.02 (including at arbitrarily smaller radii). Sensor resolution, radial symmetry and model constitutive law are limitations. Not arithmetic-specific physics.

Executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
N=3;lam=.7;R=.02;T=R*R
rng=np.random.default_rng(139);c0,d0=rng.uniform(-.25,.25,2)
profiles=[('native',.152780578001,.042397064081/2,lambda t:1+0*t),('power',.114461962799,.035972192813/2,lambda t:1+.25/(1+t)**.5),('random',.160516555807,.044233539423/2,lambda t:np.exp(c0*np.exp(-t/16)+d0/(1+t)))]
def sources(t,v,ac,c,M):
 Y,Z,A,B=v; h=c*c*t**3*np.exp(2*t*Y); S=4*h/(1+h)**2; dc=2*h/(1+h); co=1-dc; a=ac+t*A; w=N+t*Z
 st=4*c*c*t**2*np.exp(2*t*Y)/(1+h)**2; ht=lam*N*N*4*c*c*t*np.exp(2*t*Y+2*a)/(1+h)**2; H=t*ht
 gt=(2*N*(dc+H)*Z-co*t*Z*Z+2*B*w+2*ht*w*(1-co*w))/(1+H)
 bt=M(t)*a-np.exp(-2*a)*(w*w+N*N)*st
 return gt,bt
def fp(ac,c,M,n,ng):
 t=np.linspace(0,T,n);x,w=leggauss(ng);s=(x+1)/2;w=w/2;ts=t[:,None]*s;v=np.zeros((4,n));diff=[]
 for i in range(24):
  h=np.array([np.interp(ts,t,vi) for vi in v]);g,b=sources(ts,h,ac,c,M)
  q=np.array([h[1]@w/2,g@(w*s**N)/2,h[3]@w/2,b@w/2]);diff.append(np.max(abs(q-v)));v=q
  assert np.all(np.max(abs(v),axis=1)<=np.array([.2,.3,.15,.3]))
 return t,v,np.array(diff)
for name,ac,c,M in profiles:
 assert 0<ac<=.35 and 0<c<=.05 and np.max(M(np.linspace(0,T,100)))<=1.5
 t,v,d=fp(ac,c,M,257,16);tt,vv,dd=fp(ac,c,M,1025,32)
 init=np.array([N*M(0)*ac/16,N*M(0)*ac/8,M(0)*ac/4,M(0)*ac/2])
 def rhs(x,v):
  Y,Z,A,B=v;g,b=sources(np.exp(2*x),v,ac,c,M);return [Z-2*Y,g-(2*N+2)*Z,B-2*A,b-2*B]
 sol=solve_ivp(rhs,(-12,np.log(R)),init,method='DOP853',rtol=2e-12,atol=2e-14,max_step=.1,dense_output=True);assert sol.success
 grid=np.geomspace(np.exp(-24),T,400);vref=sol.sol(np.log(grid)/2);vfp=np.array([np.interp(grid,tt,h) for h in vv]);err=np.max(abs(vref-vfp),axis=1);refine=np.max(abs(v-np.array([np.interp(t,tt,h) for h in vv])),axis=1)
 assert max(err)<1e-8 and max(refine)<1e-8 and dd[-1]<1e-14
 Y,Z,A,B=vv;rr=np.sqrt(tt[1:]);u=2*np.arctan(c*rr**N*np.exp(tt[1:]*Y[1:]));w=N+tt[1:]*Z[1:];env=[max(u/rr**N),max(w*np.sin(u)/rr**N),max(abs(A)),max(abs(Z))]
 print(name,'center',ac,c,'scaled endpoint',vv[:,-1],'envelope',env,'last',dd[-1],'refinement',refine,'independent',err,'iterations',dd[:8],flush=True)
print('all assertions passed')
~~~

RESUME HERE: exact local construction now bridges central parameters to explicit small-radius envelopes. Global matching remains uncertified: prove central inputs for actual minimizer and bound intermediate annular propagation using a validated residual or boundary shooting argument, not more endpoint sweeps. Generic controls and free material/central parameters still exclude interpreting this as evidence for an arithmetic generator. Manager may redirect physical search; no schedule changes or protected edits.
