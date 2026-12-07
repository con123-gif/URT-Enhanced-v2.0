# P-G144 — Trace-dependent infinite-exterior amplitude enclosure
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conditional derivation and finite computation. P1/G1 OPEN. Manager handoff; no fundamental arithmetic discovery or notification.

Preflight: root AGENTS; leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, PRIME_GEOMETRY opening; BOARD tail M144; exact PG134 c9e81e962ea156794bcf17b45fcb6f8919d050b1, PG137 91412a69701534502d83469309b6241726561785, PG141 c254a1913b86159de2fc801b1b3b2842b934e642, PG143 b44092fcca8c2d1a8b21892380d9afe5abbf26dc. Latest existing CI PASS 5670637, run 47886457440 at 2026-12-07 18:25:52Z, predates this work. Full historical transcripts, unrelated archives and registry not exhaustively recovered. Separate redirected lane; preserve all older gates, queues and workflows.

## Exact conditional inequalities
Use PG134's constructed infinite exterior, constant screening M=1, R=32, N=3, p=2N+2=8, t=p-1, q=R/r, x=log(r/R), 0<u0<=.002, |a0|<=1e-5, 0<=lambda<=5. Define U=tan(f/2)=u0 q^N exp(y), y_x=z, w=z-N, b=r a', H=lambda N² sin²(f) exp(2a)/r². The exact stationary equations are L0 a=S=exp(-2a)(w²+N²)sin²(f)/r², z_x=c0 z+g, c0=cos(f)(2N-z)/(1+H), g=(2bw+2Hw-2H cos(f)w²)/(1+H). L0=-d_r²-r^-1 d_r+1. A prime on a or S here denotes radial derivative, not a prime number.

Starting bounds |a|<=A q^p, |z|<=Z q^t are A=.000013, Z=.002922 from PG134 (within its fixed-point class). The following positive expressions transform any valid such pair into a new pair:
  U*=u0 exp(Z/t), W=N+Z,
  S*=exp(2A)(W²+N²)4U*²/R²,
  A1=|a0|+S*/(1-p²/R²),
  Bt=2R(3A1+S*),
  H*=lambda N² 4U*² exp(2A1)/R²,
  cm=(1-2U*²)(2N-Z)/(1+H*),
  G=2W Bt+2H* W(1+W),
  Z1=G/(cm+t).
Proof: integral y is bounded by Z/t. Thus |sin f|<=2U*q^N, cos f>=1-2U*², |w|<=W and |S|<=S*q^p. Scalar maximum comparison with A1 q^p, using L0 q^p>=(1-p²/R²)q^p, gives A1. PG134's unit-interval derivative bound gives |b|<=Bt q^t. Hence H<=H*q^p, c0>=cm>0 (for the considered domain), |g|<=G q^t. The actual bounded z solves the integrating-factor formula with no growing homogeneous term: z(x)=-int_x^infty exp(-int_x^s c0)g(s)ds. This gives Z1. Iteration retains valid upper bounds without sampling. We performed five passes in the examples below.

Upgrade the derivative to exponent p without an uncomputed tail constant. In one such pass use its input U*, W and Z, and output A1,Z1,Bt,H*,G,cm. Then |z_x|<=Zx q^t, Zx=(2N+Z1)Z1+G (use 0<c0<=2N+Z1). Direct differentiation of S gives
  |S_x|<=Sx q^p,
  Sx=exp(2A1)4U*²/R² [2(1+Bt+W)(W²+N²)+2W Zx].
Therefore |S'|<=Sx/R q^(p+1). L1 a'=S', L1=L0+r^-2, and L1 q^(p+1)>=[1-p(p+2)/R²]q^(p+1). At R, |a'(R)|<=Bt/R. At infinity a' tends to zero from the earlier derivative bound. Comparing with both signs of the power barrier gives
  Bp=max(Bt,Sx/[1-p(p+2)/R²]), |b|<=Bp q^p.
A second use of the exact integrating factor now gives
  Zp=[2W Bp+2H* W(1+W)]/(cm+p), |z|<=Zp q^p.
All these inequalities are uniform over the half-line of the constructed solution, and coefficients are explicit functions of the exact trace data; no numerical sampling is used in their derivation. This does NOT prove that an unknown infinite global core has these traces and belongs to PG134's class at R=32. PG137 establishes only eventual membership at sufficiently large radius.

## Physical prediction: calibrated amplitude, not fitted asymptotics
Define C=lim r^N f(r)>0, C_r=2r^N tan(f(r)/2). Integrating z from any r to infinity gives the exact envelope
  |log(C/C_r)| <= Zp/p (R/r)^p.
The same inequality bounds the relative uncertainty by exp(Zp/p (R/r)^p)-1. This encloses the amplitude used in PG143's dark-mode seed independently of a finite-wall asymptotic fit, provided exact stationary trace data and exterior membership are available. R, r are measured in screening lengths, f is dimensionless. If a measured trace has independent measurement error, propagate it through tan and these majorants; do not treat a measured amplitude as exact. This is a conventional screened material prediction and not an arithmetic constant. It is useful to eliminate one specific source of uncertainty in a future traction certificate, not to claim nontrapping.

## Executed tests
Local container Python SciPy/NumPy, OPENBLAS_NUM_THREADS=1, /tmp/pg144.py. First attempt (outer a=0, tol 1e-8) converged at L64 then exceeded 30000 mesh nodes at L128. Preserved failure; revised to asymptotic scalar Robin and tol 1e-6 for finite experiments. Analytical envelopes unchanged. Final exit 0, nine nonlinear exterior BVPs plus one finite full-core BVP, all programmed assertions passed. Control traces and stiffness selected, not fitted; power/random controls are boundary trace controls, NOT spatially varying materials. Three sets at L64,128,256. At L256 the rows are name; u0,a0; A1,Bp,Zp from five iterations; sampled weighted maxima a,b,z; exp(y_wall)-1:
native .00154,1.7e-7; 3.478740725e-7,7.746426626e-5,3.329957699e-5; 1.75462252e-7,1.41354923e-6,5.03664520e-7; -6.19815310e-8.
power .001,7.03125e-8; 1.453132191e-7,3.240018122e-5,1.394615725e-5; 7.38834745e-8,5.95127831e-7,1.93923610e-7; -2.36659288e-8.
random .0016565119401592955,1.0808811138804775e-7; 3.138949121e-7,7.261623116e-5,3.123750764e-5; 2.01304495e-7,1.62021829e-6,5.76513550e-7; -5.81917697e-8.
Native conditional relative amplitude radius at R32 4.16246e-6; power 1.74327e-6; random 3.90470e-6. Core BVP lambda=.7, log inner=-7, outer=200, 6684 nodes, tolerance 1e-9: at r32 u0=.0015388017069556427, a0=1.7809613506538726e-7. Calculated A1,Bp,Zp=(3.556935813e-7,7.894901438e-5,3.393576185e-5); sampled maxima r32..160 (1.78096135e-7,1.45084550e-6,5.14793698e-7). C32=100.846908667045, C160=100.84690225366738, relative difference -6.35951831e-8. Conditional bound at R32 approximately 4.25 ppm. All numerical evaluations of expressions ordinary floating point, NOT outward-rounded interval certificates; the inequalities themselves are exact. BVP finite boundary and sampled measurements do not certify actual infinite core membership, interval trace errors, or global propagation. No independent replay or laboratory data, no arithmetic spectrum emerged.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
R=32.; N=3;p=8;t=7
def bounds(u,a0,lam):
    Z=.002922; A=1.3e-5
    for _ in range(5):
        U=u*np.exp(Z/t); W=N+Z; S=np.exp(2*A)*(W*W+N*N)*4*U*U/R**2
        A1=abs(a0)+S/(1-p*p/R**2)
        Bt=2*R*(3*A1+S)
        H=lam*N*N/R**2*4*U*U*np.exp(2*A1)
        cm=(1-2*U*U)*(2*N-Z)/(1+H)
        G=2*W*Bt+2*H*W*(1+W)
        Z1=G/(cm+t)
        assert Z1<=Z and A1<=A
        Z,A=Z1,A1
    Zx=(2*N+Z)*Z+G
    Sx=np.exp(2*A)*4*U*U/R**2*(2*(1+Bt+W)*(W*W+N*N)+2*W*Zx)
    Bp=max(Bt,Sx/(1-p*(p+2)/R**2))
    Zp=(2*W*Bp+2*H*W*(1+W))/(cm+p)
    return A,Bp,Zp,Sx
rng=np.random.default_rng(144)
cases=[('native-trace',.7,.00154,1.7e-7),('power-trace',1.,.001,8*N*N*.001**2/R**2),('random-trace',.7,.00154*rng.uniform(.6,1.2),1.7e-7*rng.uniform(.6,1.2))]
for name,lam,u,a0 in cases:
    A,B,Z,Sx=bounds(u,a0,lam); print(name,'trace',u,a0,'bounds',A,B,Z,Sx,'C relative',np.expm1(Z/p))
    d0=u*u/R**2
    for L in [64.,128.,256.]:
        def fun(x,Y):
            y,z0,a,b=Y;r=R*np.exp(x);q=np.exp(-x);d=d0*q**p;f=2*np.arctan(u*q**N*np.exp(y));s=np.sin(f);c=np.cos(f);z=d*z0;w=z-N;e=np.exp(-2*d*a);k=lam*N*N/r**2;den=e+k*s*s
            c0=e*c*(2*N-z)/den;ks=k*s*s/d;g=(2*e*b*w+2*ks*w-2*ks*c*w*w)/den
            return np.array([z,(p+c0)*z0+g,p*a+b,p*b+r*r*a-e*(w*w+N*N)*s*s/d])
        def bc(l,h):return [l[0],l[2]-a0/d0,h[1],h[3]+p*h[2]]
        x=np.linspace(0,np.log(L/R),500);sol=solve_bvp(fun,bc,x,np.zeros((4,len(x))),tol=1e-6,max_nodes=30000);assert sol.success,sol.message
        x=np.linspace(0,np.log(L/R),3000);y,z,a,b=sol.sol(x)
        obs=d0*np.array([max(abs(a)),max(abs(b)),max(abs(z))]);assert np.all(obs<=np.array([A,B,Z]))
        assert np.all(abs(y)<=Z/p*(1-np.exp(-p*x))+1e-12)
        print('  ',L,len(sol.x),obs,'relative C estimate',np.expm1(y[-1]))
lam=.7
x=np.linspace(-7,np.log(200),1200)
def corefun(x,y):
    f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);cs=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
    return np.array([v,(e*N*N*s*cs+2*e*b*v+2*k*s*s*v-k*s*cs*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def corebc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*np.sin(r[0]),r[3]+p*r[2]])
scale=lam**.25*(N/2)**.5;z=x-np.log(scale);f=2*np.arctan(np.exp(-N*z));v=-N*np.sin(f);a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
sol=solve_bvp(corefun,corebc,x,np.array([f,v,a,b]),tol=1e-9,max_nodes=50000);assert sol.success
f,v,a,b=sol.sol(np.log(R));u=np.tan(f/2)
A,B,Z,Sx=bounds(u,a,lam)
rs=np.geomspace(R,160,1000);ff,vv,aa,bb=sol.sol(np.log(rs));q=R/rs
obs=np.array([max(abs(aa)/q**p),max(abs(bb)/q**p),max(abs(vv/np.sin(ff)+N)/q**p)])
assert np.all(obs<=np.array([A,B,Z])); C0=2*u*R**N;C160=2*np.tan(ff[-1]/2)*160**N
assert abs(np.log(C160/C0))<=Z/p
print('core',len(sol.x),'traces',u,a,'bound',A,B,Z,'obs',obs,'C0,C160, rel',C0,C160,C160/C0-1)
~~~

RESUME HERE: manager audit derivative barrier and trace-to-C inequality. Next use these exact exterior envelopes to majorize the normalized PG131 dynamic coefficients with explicit rational/trigonometric inequalities, and include trace uncertainty and matching membership in the traction budget. Do not repeat finite radius sweeps or claim a universal law; the generic trace controls reproduce the mechanism. No schedule changes, no user notification.
