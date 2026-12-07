# P-G131 — Backward Volterra construction of the actual threshold dark mode

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional exterior result and local finite-cutoff certificate. P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: live AGENTS a45bff80; leading state/log/protocol/continuity and BOARD 3525a638 (M131 keeps Prime Geometry on mixed-mode traction); latest existing CI 47752817152 at 9e45f79 predates this result. Exact PG130 f068fb46aca032abc817f327d54600c5d7f75ca8, PG128 e34f6dae3452f9e34d02c383ce22d5992386f3ff, PG126 d671295285df8b6fef0548ee690c17c4624b1086 recovered. Full historical conversations/exhaustive archive not recovered. No protected changes.

## Conditional theorem: one-dimensional real dark space

At omega=1 take actual PG126 quadratic action, N=3,m=2, y=sqrt(r) O^T u as PG128. Assume the infinite background hypotheses of PG128, including bounded v cot(f) and its log derivative, differentiable decay as stated there. Let a=m-1/2=3/2 (not the background field a). The normalized ODE is vacuum diagonal plus S=P y'+L y. In block notation t=two tangent channels, h=scalar, direct expansion of PG126 gives the following pointwise majorants, where |Y| means |y|+|y'| of the indicated block:
|S_t| <= C (r^-2 |Y_t| + r^-4 |Y_h|),
|S_h| <= C (r^-4 |Y_t| + (r^-8 + r^-s) |Y_h|).
Omit r^-s for native, s=4 for PG126 pin controls. Explanation: the tangent derivative matrix is diagonal, no mixed kinetic or mass entries with scalar; tangent-scalar B,C are proportional to v,sin(f) with bounded factors, and their normalized r-derivatives are O(r^-4) or smaller. Scalar diagonal derivative exactly vacuum; its remaining potential is 2 exp(-2a_bg)(v²+N² sin²(f))/r² plus pin. All tangent self terms satisfy PG128 estimates. Constants here are not computed or interval-enclosed.

For a vacuum channel use real independent solutions J,H of the vacuum equation in y coordinates with constant Wronskian W=J H'-J' H. Define K(r,t)=[J(r) H(t)-H(r) J(t)]/W for t>=r. Its value at t=r is zero, its r derivative there is -1, so integral from r to infinity of K times source has the correct positive source. Tangent pair: sqrt(r) times Bessel J_nu(r), Y_nu(r); K and its r derivative uniformly bounded for r>=R>=1. Scalar pair J=r^(m+1/2), H=r^-a, W=-2m. Thus |K|<=C r^-a t^(a+1), |K_r|<=C r^(-a-1) t^(a+1) when t>=r. Unlike PG128, this kernel suppresses BOTH free tangent waves, not just incoming waves.

On weighted C^1 space with norm sup r^a max(|y|,|y'|), solve
y(r)=e_h r^-a + integral_r^infty diag(K_i(r,t)) S(t) dt.
Tangent rows have weighted bound C/R. Scalar rows have bound C [R^-2+R^(2-s)] for s=4, since integrand after extracting r^-a is bounded by C t^(1) (t^-4+t^-8+t^-s). Derivative bound no worse. Consequently the map is a strict contraction for all sufficiently large R, and defines a unique real normalized solution with no incoming or outgoing tangent amplitude. Its scalar asymptotic coefficient is 1. Differentiation is valid by dominated convergence and the kernel jump argument; the solution satisfies the full ODE.

Improve the tangent bound: starting with |Y_t|=O(r^-a), the integral improves to O(r^-a-1), then O(r^-a-2), then O(r^-a-3), since the scalar drives O(r^-a-4). Thus y_t,y_t'=O(r^-a-3). In physical displacement u, tangent amplitude O(r^-5) and tangent/scalar ratio O(r^-3); this is a conservative upper bound, not an equality. In scalar row the tangent term now O(r^-a-7), scalar native term O(r^-a-8), so y_h=r^-a[1+O(r^-5)] native, with derivative correction O(r^-a-6). For s=4 controls the relative scalar correction is O(r^-2). The canonical traction includes B u, not just the radial derivative.

Conversely, in the PG128 bounded C^1 outgoing Green class, zero outgoing tangent amplitudes imply backward tangent integral representation (integrable source), so Y_t=O(r^-1). Scalar source O(r^-4) initially even with only bounded Y; the scalar backward kernel is integrable at infinity since a+1-4=-1.5. Variation of constants, boundedness eliminating the growing scalar solution, gives y_h=c r^-a+O(r^-2) and analogous differentiated bound. Tangent integral now improves Y_t to O(r^-2). Thus all such solutions enter the weighted class, and the same contraction with scalar seed c implies they lie in the one-dimensional real span (complex span for complex amplitudes). This pays the actual dark-mode dimension in the specified infinite-exterior class, conditional on background assumptions; does not certify interior matching or all outgoing trace basis existence. No use of RH.

Cutoff certificate: set normalized ODE perturbation to zero for t>L and use exact vacuum scalar seed at L (u and derivative matched). For R sufficiently large both full and truncated operators have norm <=kappa<1. Apply resolvent identity to the exact infinite solution and use the improved rates just derived. For r<=L the tangent tail weighted norm <= C L^-3, scalar tail <= C L^-5 native or C L^-2 pinned; for r>=L use same estimates with lower bound r. Thus cutoff error in weighted C^1 norm <= C/(1-kappa) times L^-3 native or L^-2 pinned. This is an asymptotic bound, not a computed constant at R12. It applies to normalized ODE truncation, not automatically to physical traction discontinuities at L; the latter are tested separately. With explicit background/coefficient bounds and a certified interior Z, this could close PG130's dark-line matching error, since trace and traction are bounded maps at fixed R and the trace is nonzero for sufficiently large R. No certified mismatch yet.

Physical diagnostic: prepare the normalized nonradiating threshold displacement and measure the tangent/scalar interface displacement ratio as the interface radius increases, alongside canonical force (which includes background derivative coupling). Prediction for dimensionless r sufficiently large is at least inverse-cube suppression of that ratio in this model, native and pin controls. At physical gap c/ell, radius r=R_phys/ell, absolute force needs action scale. No independently generated logarithmic or prime spectrum; the decay powers follow imposed winding and angular orders.

## Executed local experiment

One native stationary BVP (5548 nodes, lambda=.7, background wall 128); extracted explicit A,B,C at threshold and independently tested quadratic form on 360 seeded directions, maximum scaled discrepancy 4.100791240940143e-15. Then integrated canonical first-order equations in x=log r backwards, 48 trajectories: native, same PG126 power and seeded random pins, vacuum; L=48,96,120; DOP853 tolerance 1e-9 and 1e-11; vacuum scalar u(L)=L^-m e3 with either smooth derivative or vacuum traction. Measured at R=12,24,36, total 144 trace/traction records. All assertions passed in local container. Max tolerance refinement discrepancy 1.7152557672817093e-10 in normalized trace, traction and r^m h; vacuum exact error 5.517808432387028e-13.

Native smooth L120:
R12 normalized displacement (.00377906,-.00376319,.99998578), traction (.32471188,.01351106,-2.01134146), r^m h=1.00192991.
R24 displacement (.000140795929,-.000140784424,.999999980), traction (.0428038806,.000543352641,-2.00018745), r^m h=1.00003141.
R36 displacement (.0000193197965,-.0000193196464,1.00000000), traction (.0128348718,.0000761468119,-2.00001665), r^m h=1.00000278.
Native smooth L96->120 maximum component differences at R12,24,36 respectively 4.80e-8,5.13e-8,5.78e-7; smooth-vs-vacuum-traction difference at L120 max 9.80e-6. Power and randomized controls reproduce the mechanism with L96->120 changes up to 9.68e-6. Native vacuum-traction L96 R12 normalized trace (.00377935,-.00376315,.99998578) agrees with PG130 independent FE flux-null vector to displayed ~1e-8. The agreement is at matched finite cutoff, not an infinite theorem. No independent replay, fresh CI, certified finite-wall background convergence or laboratory validation. Selected winding, coupling, domain, pins, random seed, tolerances. No fundamental law.

## Reproduction

Same PG126 core and form, with threshold mass cancellation performed analytically. Compact replay below uses identical numerical operations and grids; the reformatted wrapper has not separately been executed.

~~~python
import numpy as np
from scipy.integrate import solve_bvp,solve_ivp
from scipy.special import expit
N=3;m=2;lam=.7
x=np.linspace(-9,np.log(128),1000)
def fun(x,y):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=30000);assert sol.success
A0,B0=np.random.default_rng(126).uniform(-.25,.25,2)
def mats(x,kind):
 r2=np.exp(2*x)
 if kind=='vacuum':
  return np.eye(3),np.diag([0,N,0]),np.array([[m*m+N*N-r2,2*N*m,0],[2*N*m,m*m+N*N-r2,0],[0,0,m*m]])
 f,v,a,b=sol.sol(x);s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);ratio=v*c/s;k=lam/r2
 A=np.diag([e+k*N*N*s*s,e,1.]);B=np.zeros((3,3));B[0,0]=2*k*c*N*N*v*s;B[0,1]=2*k*N*v*m*s;B[1,0]=k*N*v*m*s;B[1,1]=-e*ratio;B[0,2]=-2*e*v
 C=np.zeros((3,3));C[0,0]=e*(m*m+N*N*np.cos(2*f)-r2)-lam*N*N*s*s+k*np.cos(2*f)*N*N*v*v
 C[1,1]=e*(ratio*ratio+m*m-r2)-lam*v*v+k*m*m*v*v
 C[0,1]=2*e*N*c*m+k*(-N*v*m*s*ratio+2*c*N*m*v*v)
 C[0,2]=-2*e*N*N*s*c;C[1,2]=-2*e*N*s*m
 C[2,2]=m*m+2*e*(v*v+N*N*s*s)
 if kind!='native':
  pin=(1+r2/4)**-2
  if kind=='random':pin*=np.exp(A0*np.sin(x)+B0*np.cos(2*x))
  C[2,2]+=.12*r2*pin
 return A,B,C+np.triu(C,1).T
def form(x,kind,Y):
 g,j,h,gx,jx,hx=Y;r2=np.exp(2*x)
 if kind=='vacuum':return gx*gx+(jx+N*j)**2+(m*m+N*N-r2)*g*g+(m*m-r2)*j*j+4*N*m*g*j+hx*hx+m*m*h*h
 f,v,a,b=sol.sol(x);s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);d=jx-v*c/s*j;z=N*s*gx+m*v*j
 Q=e*(gx*gx+(m*m-r2)*g*g+d*d+(m*m-r2)*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))+hx*hx+m*m*h*h+lam/r2*(z*z+2*N*v*m*s*(gx*j+g*d)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)-lam*(N*N*s*s*g*g+v*v*j*j)
 if kind!='native':
  pin=(1+r2/4)**-2
  if kind=='random':pin*=np.exp(A0*np.sin(x)+B0*np.cos(2*x))
  Q+=.12*r2*pin*h*h
 return Q
rng=np.random.default_rng(131);err=0
for kind in ['native','power','random','vacuum']:
 for xx in np.linspace(-6,np.log(96),30):
  A,B,C=mats(xx,kind)
  for _ in range(3):
   Y=rng.normal(size=6);u,v=Y[:3],Y[3:];z=v@A@v+2*v@B@u+u@C@u;z0=form(xx,kind,Y);err=max(err,abs(z-z0)/max(1,abs(z0)))
assert err<1e-10
print('nodes',len(sol.x),'form err',err)
def dark(kind,L,tol,bc_type):
 def rhs(x,Y):
  A,B,C=mats(x,kind);u,p=Y[:3],Y[3:];v=(p-B@u)/np.diag(A);return np.r_[v,B.T@v+C@u]
 u=np.array([0.,0.,L**(-m)]);v=-m*u;A,B,C=mats(np.log(L),kind);p=A@v+B@u if bc_type=='smooth' else v
 z=solve_ivp(rhs,(np.log(L),np.log(12)),np.r_[u,p],method='DOP853',rtol=tol,atol=tol*1e-5,max_step=.08,dense_output=True);assert z.success
 return z
out={};maxvac=0
for kind in ['native','power','random','vacuum']:
 for L in [48.,96.,120.]:
  for tol in [1e-9,1e-11]:
   for bc_type in ['smooth','traction']:
    z=dark(kind,L,tol,bc_type)
    for R in [12.,24.,36.]:
     Y=z.sol(np.log(R));u,p=Y[:3],Y[3:];v=u/np.linalg.norm(u);normp=p/np.linalg.norm(u);out[kind,L,tol,bc_type,R]=np.r_[v,normp,u[2]*R**m]
     if kind=='vacuum':maxvac=max(maxvac,np.max(abs(out[kind,L,tol,bc_type,R]-[0,0,1,0,0,-m,1])))
assert maxvac<1e-8
maxref=max(np.max(abs(v-out[k,l,1e-11,b,r])) for (k,l,t,b,r),v in out.items() if t==1e-9);assert maxref<1e-6
print('maxvac',maxvac,'maxref',maxref,'trajectories',len(out)//3)
for kind in ['native','power','random','vacuum']:
 for R in [12.,24.,36.]:
  v=out[kind,120.,1e-11,'smooth',R];d48=np.max(abs(v-out[kind,48.,1e-11,'smooth',R]));d96=np.max(abs(v-out[kind,96.,1e-11,'smooth',R]));bcerr=np.max(abs(v-out[kind,120.,1e-11,'traction',R]));print(kind,R,v,d48,d96,bcerr)
~~~

RESUME HERE: audit the backward scalar kernel, class bootstrap and cutoff powers; next independently bound the infinite background's tail coefficients, then use explicit constants and certified interior map to exclude threshold trapping, or redirect to an observable with arithmetic specificity if the constants cannot be obtained. No repeated numerical radius sweep. Previous research and schedules preserved.