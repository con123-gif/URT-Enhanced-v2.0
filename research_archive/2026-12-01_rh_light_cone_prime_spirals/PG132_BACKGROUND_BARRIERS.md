# P-G132 — Explicit screened-background barriers and logarithmic-slope correction

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional estimates and sampled finite certificate. P1/G1 OPEN. Manager handoff; not a fundamental physical discovery.

Preflight: live AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 89d05835 (M132 retains mixed-mode traction lane); latest existing CI 47759645375 PASS at da9a93e, unrelated to this test. Recovered exact PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b, PG130 f068fb46aca032abc817f327d54600c5d7f75ca8, PG128 e34f6dae3452f9e34d02c383ce22d5992386f3ff. PG131 conditional exterior uniqueness and PG130 discrete matching are not rederived. Full historical transcripts and exhaustive archive not recovered. No edits outside specialist directory.

## Analytic result: explicit scalar background and derivative bounds

Use native PG131 stationary equations in x=log r, v=f_x, b=a_x, e=exp(-2a), k=lambda N^2/r^2, A=e+k sin^2 f. They are v_x=(e N^2 sin f cos f+2e b v+2k sin^2 f v-k sin f cos f v^2)/A and b_x=r^2 a-e(v^2+N^2 sin^2 f). Radius in screening lengths; a,f dimensionless. Assume lambda>=0, N>=2, smooth decaying infinite exterior, a(R)>=0, R>=p+1 where p=2N+2, and |f|<=F r^-N, |v|<=V r^-N, |v_x|<=U r^-N on r>=R. These are explicit hypotheses, NOT certified for an infinite native core here.

Write L0=-d_r^2-r^-1 d_r+1. Then L0 a=S=e(v^2+N^2 sin^2 f)/r^2>=0. With a(R)>=0 and a(infinity)=0, maximum principle gives a>=0, so S<=C r^-p, C=V^2+N^2 F^2. L0 r^-p=(1-p^2/r^2)r^-p. The positive homogeneous decaying solution is K0(r). Consequently

0<=a(r)<=A0 r^-p+a(R) K0(r)/K0(R), A0=C/(1-p^2/R^2).

The integral representation of K_nu gives K_nu(r)/K_nu(R)<=exp(-(r-R)) for nu=0,1. Since R>=p+1, r^p exp(-(r-R))<=R^p. Thus a<=Astar r^-p, Astar=A0+a(R)R^p.

To avoid assuming the required derivative decay, apply the mean value theorem on [r,r+1]: some t has |a'(t)|<=Astar r^-p. Integrate (r a')'=r(a-S) from r to t. It follows |b(r)|<=2(2Astar+C)r^(1-p) for r>=R>=1. In particular a' tends to zero and |b|<=B=2(2Astar+C)R^(1-p). Differentiate S exactly:
S_x=-(2b+2)S+2e(v v_x+N^2 sin f cos f v)/r^2.
Hence |S'|<=C1 r^(-p-1), C1=(2B+2)C+2VU+2N^2FV. With L1=L0+r^-2, differentiation gives L1 a'=S'. L1 r^(-p-1)=[1-((p+1)^2-1)/r^2] r^(-p-1). Apply comparison to both signs of a' with K1:
|a'|<=D0 r^(-p-1)+|a'(R)|K1(r)/K1(R),
D0=C1/[1-((p+1)^2-1)/R^2].
Therefore |b|<=Dstar r^-p, Dstar=D0+|a'(R)|R^(p+1).
This derives the scalar decay including derivative used as an assumption in PG128 from explicit tangent envelope constants. No unknown asymptotic constants in these particular inequalities. Does not establish the tangent envelope or the infinite background existence.

On a finite annulus [R,L] the same comparisons apply with the additional positive endpoint terms |a(L)| I0(r)/I0(L), |a'(L)| I1(r)/I1(L). For the derivative use any independently bounded B>=sup|b| on the finite annulus (the preceding infinite half-line MVT estimate is not claimed at a finite wall). These terms distinguish physical screening from artificial boundary flux. Comparison remains conditional on the source envelopes throughout the annulus.

## Logarithmic-slope refinement

For 0<f<pi/3 define w=v/sin f=(log tan(f/2))_x, z=w+N. Assume |z|<=N/2 on the exterior. Exact differentiation gives
z_x=c0 z+g,
c0=e cos f (2N-z)/A,
g=[2e b w+2k sin^2 f w-2k sin^2 f cos f w^2]/A.
Let K=lambda N^2 F^2 exp(2 Astar R^-p), then k sin^2 f/e<=K r^-p. Thus c0>=cmin=3N/[4(1+K R^-p)]>0 and c0<=5N/2. With J=3N Dstar+2K(3N/2+9N^2/4), |g|<=J r^-p. Integrate the unstable Riccati equation backwards. The bounded terminal z at infinity is killed by exp(-integral c0), giving |z|<=J r^-p/(p+cmin). Its x derivative is bounded by [J+(5N/2)J/(p+cmin)]r^-p. The finite-wall version retains |z(log L)|(r/L)^cmin and truncates the forcing integral; use finite coefficient/forcing bounds there. Thus the finite Robin condition v=-N f is not equivalent to the infinite corrected logarithmic slope, and r^p z need not converge uniformly toward a finite wall.

Integrate (log tan(f/2)+N x)_x=z. There is a strictly positive finite amplitude C_f (fixed by interior matching) with
|log(r^N tan(f/2)/C_f)|<=J r^-p/[p(p+cmin)].
Also v cot f=w cos f differs from -N by at most J r^-p/(p+cmin)+(N/2)F^2 r^-2N; its x derivative is O(r^-2N) with explicit bounds from z_x and |v|. This sharpens PG128's bounded frame-ratio assumption conditionally. It does not derive N, lambda, F,V,U or the small slope defect hypothesis from first principles. The normalized scalar/tangent coefficient estimates can now be sharpened without assuming a constant frame ratio, but actual interior matching and certified global backgrounds remain unpaid.

Physical prediction in this ideal texture: independently measure the winding N and screening length ell; outside the core measure the deviation of the logarithmic slope of tan(f/2) from -N, and the screened scalar field and its radial gradient. Under the stated envelope assumptions their departures are bounded by powers r^(-2N-2), r=Rphys/ell, with the explicit scalar wall correction above. This is a material/winding prediction, not a prime signature. No measured constants or RH used.

## Executed finite experiment (local Python, SciPy)

Three actual native nonlinear stationary BVPs, N=3 lambda=.7 inner x=-9, outer L=48,96,128, 5679/5606/5548 nodes. Native comparison R=16, 4001 geometrically spaced sample points per profile. Sampled envelopes F,V,U and B deliberately doubled; not interval-certified maxima. Checked scalar and derivative barriers including actual endpoint terms; maximum scalar ratio .230279, derivative ratio .745021. Exact Riccati identity checked against independent differentiated ODE, max absolute discrepancy 6.224e-15. At L128 sampled F,V,U=201.6938116,605.0814348,1815.244302, B=.00121342737. Sampled r^p a between 183939 and 280492 on r<=L-12. r^p z varied from -2.1582e7 to -5.3245e5 in that region, so DO NOT infer uniform asymptotic coefficient or claim finite-wall convergence of slope correction. Three further linear scalar BVP controls (vacuum, prescribed power-law source, seeded log-modulated power source, not self-consistent textures) verified the source comparison; nonzero control max scalar ratio .853965, derivative .921204; vacuum exact zero. Six solves, all assertions passed. Source coefficients/coupling, domains, tolerances, doubled sample bounds and control profiles selected by investigator. No interval certification, independent replay or laboratory validation. No physical arithmetic law established.

Executed replay (the following text retains the executed operations; not independently replayed):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,kve,ive
N=3;lam=.7;p=2*N+2;R=16.
def fun(x,y):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
def core(L):
 x=np.linspace(-9,np.log(L),1000);u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=30000);assert sol.success;return sol
for L in [48.,96.,128.]:
 sol=core(L);r=np.geomspace(R,L,4001);x=np.log(r);f,v,a,b=sol.sol(x);vx=fun(x,sol.sol(x))[1];F,V,U=2*np.max(np.abs(np.array([f,v,vx]))*r**N,axis=1);B=2*np.max(abs(b));C=V*V+N*N*F*F;C1=(2*B+2)*C+2*V*U+2*N*N*F*V
 def kr(n):return np.exp(R-r)*kve(n,r)/kve(n,R)
 def ir(n):return np.exp(r-L)*ive(n,r)/ive(n,L)
 A=C/(1-p*p/R**2);D=C1/(1-((p+1)**2-1)/R**2)
 ba=A*r**(-p)+abs(a[0])*kr(0)+abs(a[-1])*ir(0)
 bd=D*r**(-p-1)+abs(b[0]/R)*kr(1)+abs(b[-1]/L)*ir(1)
 z=v/np.sin(f)+N;k=lam*N*N/r**2;e=np.exp(-2*a);coef=e*np.cos(f)*(2*N-z)/(e+k*np.sin(f)**2)
 forcing=(2*e*b*(z-N)+2*k*np.sin(f)**2*(z-N)-2*k*np.sin(f)**2*np.cos(f)*(z-N)**2)/(e+k*np.sin(f)**2)
 zx=vx/np.sin(f)-np.cos(f)*(v/np.sin(f))**2
 err=np.max(abs(zx-coef*z-forcing)); assert err<1e-10
 assert np.min(a)>-1e-12 and np.max(abs(a)/ba)<=1.00001 and np.max(abs(b/r)/bd)<=1.00001
 mask=r<=L-12;print('native',L,'nodes',len(sol.x),'F,V,U,B',F,V,U,B,'A,D',A,D,'barrier ratios',np.max(abs(a)/ba),np.max(abs(b/r)/bd),'riccati err',err,'r^p z range',np.min((z*r**p)[mask]),np.max((z*r**p)[mask]),'r^p a range',np.min((a*r**p)[mask]),np.max((a*r**p)[mask]))
rng=np.random.default_rng(132);j=float(rng.uniform(-.25,.25));L=128.;r=np.linspace(R,L,4001)
for name,amp,mod in [('vacuum',0.,0.),('power',1.,0.),('random',1.,j)]:
 def source(t):return amp*t**(-p)*np.exp(mod*np.sin(np.log(t/R)))
 def eq(t,y):return np.array([y[1],y[0]-y[1]/t-source(t)])
 sol=solve_bvp(eq,lambda l,h:[l[1],h[0]],r,np.zeros((2,len(r))),tol=1e-13,max_nodes=20000);assert sol.success
 a,d=sol.sol(r);C=amp*np.exp(abs(mod));C1=C*(p+abs(mod));A=C/(1-p*p/R**2);D=C1/(1-((p+1)**2-1)/R**2)
 ba=A*r**(-p)+abs(a[0])*np.exp(R-r)*kve(0,r)/kve(0,R)+abs(a[-1])*np.exp(r-L)*ive(0,r)/ive(0,L)
 bd=D*r**(-p-1)+abs(d[0])*np.exp(R-r)*kve(1,r)/kve(1,R)+abs(d[-1])*np.exp(r-L)*ive(1,r)/ive(1,L)
 if amp:assert np.max(abs(a)/ba)<1.00001 and np.max(abs(d)/bd)<1.00001;print(name,'mod',mod,'max ratios',np.max(abs(a)/ba),np.max(abs(d)/bd))
 else:assert np.max(abs(a))+np.max(abs(d))==0;print(name,'zero exact')
~~~

RESUME HERE: derive a finite-radius nonlinear exterior fixed point for f,a with independently prescribed trace and corrected slope (including the scalar homogeneous decaying part), then quantify the residual of matching to the core. Avoid more radius sweeps. Manager: audit the two maximum-principle applications and backward Riccati assumptions; no arithmetic identification. Previous evidence and schedules preserved.
