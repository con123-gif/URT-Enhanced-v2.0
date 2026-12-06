# P-G121 — Small-data exterior existence and reciprocal nonlinear static traction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local exterior existence and static traction theorem, with author-only finite numerical check. Whole-plane native solution, quantified small-data radius, P1/G1 and independent audit OPEN. Internal manager handoff; no notification warranted.

Preflight: root AGENTS, excerpts of docs/RESEARCH_STATE, cathedral_arf_runner/RESEARCH_LOG and RESEARCH_PROTOCOL, docs/CONTINUITY_PROTOCOL, live BOARD M121 tail and exact PG120 commit 75baa877dc17381bebea92ca0e3bea7637cbd283 read. PG120 contains PG97 equations/replay and PG117/119 hypotheses, establishes tail asymptotics conditional on decaying background. CI summary 2026-12-06 19:12:34 UTC run 47687268349, 3d1aa51, PASS predates this work. Board requests open traction lane. Full historical archive, 23 Nov primary discussion and PG97 original file not independently recovered this run. No old files, registry, gates, workflows, board or schedule changes; separate lane file.

## Small-data exterior construction
Fix integer N>=2, lambda>0, R>=sqrt(2)(2N+2), dimensionless radius in units of the scalar screening length. Put t=log(r/R), v=f_t, b=a_t, K=lambda N²/r², e=exp(-2a), A=e+K sin²f. Use the exact PG120 native equations (not a new model):
v_t=(e N² sin f cos f+2e b v+2K sin²f v-K sin f cos f v²)/A,
b_t=r²a-e(v²+N² sin²f).
Exterior Dirichlet values f(0)=u, a(0)=w, both fields tending to zero. There exists epsilon(N,lambda,R)>0 such that for |u|+|w|<epsilon there is a unique sufficiently small solution in the following weighted space. This is local uniqueness only, not uniqueness among all decaying solutions, and epsilon is not numerically certified for the measured core data.

Let p=2N+2; norm on f is sup exp(Nt) max(|f|,|f_t|/N); norm on a is sup (r/R)^p max(|a|,|a_r|), with a_r radial derivative. The sum is a Banach norm on continuously differentiable fields with the given weights; the linear inverse maps continuous sources into these spaces. Decompose f_tt-N² f=Q and L a=S, L=1-d_r²-r^-1 d_r. With d=e/A and j=K/A,
Q=d N²(sin f cos f-f)+2d b v+j(2 sin²f v-sin f cos f v²-N² sin²f f),
S=e(v²+N² sin²f)/r².
The scalar source norm sup (r/R)^p|S| is O(||f||²) uniformly on small balls. Since |b|<=R||a||(R/r)^(p-1), and p-1+N>=3N, the norm sup exp(3Nt)|Q| is O(||f||³+||a||||f||). Both nonlinear maps have Lipschitz constants O(delta) on norm balls of radius delta; follows from product bounds, sin Taylor and its derivative, and A bounded below there. In particular the derivatives at zero vanish. Constants may depend on R,N,lambda.

For f use u exp(-Nt) plus the half-line zero-Dirichlet Green inverse of d_t²-N²:
G(t,s)=-(exp(-N|t-s|)-exp(-N(t+s)))/(2N).
Both |G| and |partial_t G|/N <= exp(-N|t-s|)/N. Weighted integral against exp(-3Ns) is <= exp(-Nt)*[1/(2N)+1/(4N)]/N. Hence the inverse norm is <=3/(4N²).

For a use w K0(r)/K0(R) plus zero-Dirichlet L inverse with decay. With W=(R/r)^p, L W=(1-p²/r²)W>=W/2. On finite [R,B] Dirichlet zero at both ends, compare the solution with +/-2||S|| W by the maximum principle. The resulting bound is uniform in B. For a unit interval [r,r+1] within domain, the mean-value theorem gives a point with |a_r|<=2 sup|a|; integrating (r a_r)'=r(a-S) gives at its endpoints and throughout the interval |a_r|<=6 sup|a|+2 sup|S| (r>=1). One can use a forward interval at R and on each fixed compact subset for B sufficiently large. This yields weighted derivative bound <=14||S||; compactness of solutions and their first derivatives on fixed intervals follows from the ODE, then diagonal subsequence yields decaying C² solution. Maximum principle gives uniqueness. Homogeneous K0 solution lies in the same weighted space (or use W barrier and the derivative estimate). Thus the linear inverse is bounded; no reliance on finite BVP convergence of the nonlinear model.

The nonlinear map is the two homogeneous Dirichlet fields plus these inverses applied to Q,S. For sufficiently small delta its Lipschitz constant is <1/2 and its nonlinear image norm <=delta/2; shrink |u|+|w| so homogeneous norm <=delta/2. Banach yields a solution and uniqueness in the ball. ODE regularity yields C². Smooth (indeed analytic in real data locally) dependence follows from the Banach-space implicit function theorem: bounded derivative at fixed point and inverse by Neumann series. Thus PG120 asymptotic theorem applies to this local exterior, removing the exterior existence assumption in the small-data domain. This does NOT establish interior-to-exterior matching at a finite core or a global soliton. No explicit epsilon computed here.

## Independent static observable
The native equations are stationary equations of E_ext=1/2 integral_0^infty [e(v²+N² sin²f)+K sin²f v²+b²+r² a²]dt (common overall angular factor omitted). Integrability follows from the weights, and derivatives of the solution in boundary data obey the same weights; boundary terms at infinity vanish. Hence the exterior energy gradient is the normal traction pair P=(-A v(0),-b(0)); its mixed derivatives are equal. In a controlled static preparation change scalar Dirichlet data independently of texture angle and measure the conjugate boundary forces, not merely profile decay.

A leading coefficient can be predicted independently: H(r)=K0(r)/K0(R), I=int_0^infty H(R exp(t)) exp(-2Nt) dt. Green's identity for scalar equation, multiplying by r H, gives b(0)=R H_r(R) w+int_R^infty r H S dr. At (u,w) near zero, f=u exp(-Nt)+O(|u w|+|u|³) in weighted norm (parity f->-f, smooth dependence, linearization); a=w H+O(u²). Therefore for w=O(u²), partial_u P_a at fixed w = -4N² u I+O(u³), and by symmetry so is partial_w P_f. The error order follows from smooth Taylor expansion, odd dependence on u and w=O(u²), not differentiation of an arbitrary big-O. Vacuum diagonal at zero is diag(N,R K1(R)/K0(R)). For dimensionful tests use dimensionless r=physical radius/screening length; the omitted common energy prefactor multiplies both conjugate forces, so cannot compare uncalibrated absolute forces. No logarithmic spectrum follows. Power and random positive scalar screening profiles preserve the variational reciprocity but change the coefficient, a discriminator against arithmetic specificity.

## Executed numerical experiment
Local container NumPy/SciPy 1.17.0, OPENBLAS_NUM_THREADS=1 python /mnt/data/pg121.py. Three native full finite cores at (N,lambda)=(2,.7),(3,.7),(3,1.4) (Rout=768), and nine independently solved nonlinear exterior patches with f,a supplied by those cores at R=16,24,48. Maximum relative discrepancy in both conjugate tractions 1.11109149e-9; not a certified infinite-domain match, since cores and patches are finite approximations. 72 additional exterior BVPs: finite-difference traction Jacobians at f=.01,.025,.05, R24, N3, lambda .7, a=2N² f²/R²; native, power M=exp(.25 t), seeded random M=exp(c sin t+d sin 2t), c=.07968948529171682,d=-.12125851571846136. M multiplies r²a² in energy and r²a in scalar equation only. These are independently prescribed positive material controls, not autonomous microscopic emergence. Nine Jacobians repeated with finer boundary perturbation, longer exterior and tighter solver tolerance. Completed final sweep 84 BVPs; all final assertions passed. Max relative off-diagonal asymmetry 9.85448837e-11, max relative refinement discrepancy 1.70154072e-10. At u=.05, native cross derivative -0.05748603 vs independently derived leading -0.0575667453755 (ratio .9985979657); power -0.05720358, random -0.05767103. Native ratios at .01 and .025: .9999438940 and .9996493716. No fitting. The initial stricter sweep (fine cross solve tol=1e-10) FAILED maximum mesh-node count at native u=.05, scalar-plus boundary perturbation; reran final cross tol=1e-8/1e-9. This is not interval certification, and small relative numerical discrepancies do not certify the analytical error at infinite radius. Radii, winding, couplings, amplitudes, seed and tolerances selected by investigator. No independent replay, lab validation or physical/arithmetic discovery; generic static nonlinear response. Manager should independently audit weighted inverse and energy-boundary derivation before promotion.

## Executed final replay
~~~python
import numpy as np
from scipy.integrate import solve_bvp, quad
from scipy.special import kve, expit
rng=np.random.default_rng(121)
c,d=rng.uniform(-.3,.3,2)

def fun(x,y,N,lam,mass=lambda x:1.):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);co=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*co+2*e*b*v+2*k*s*s*v-k*s*co*v*v)/A,b,r2*mass(x)*a-e*(v*v+N*N*s*s)])

def core(N,lam,R,tol):
 x=np.linspace(-13,np.log(R),1300);scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 sol=solve_bvp(lambda x,y:fun(x,y,N,lam),bc,x,np.array([f,v,a,b]),tol=tol,max_nodes=30000);assert sol.success,sol.message;return sol

def ext(N,lam,R,f0,a0,kind='native',tol=1e-10,factor=16):
 X=np.log(R);x=X+np.linspace(0,np.log(factor),650);r=np.exp(x);w=np.exp(-N*(x-X));m={'native':lambda x:1.,'power':lambda x:np.exp(.25*(x-X)),'random':lambda x:np.exp(c*np.sin(x-X)+d*np.sin(2*(x-X)))}[kind]
 h=np.exp(R-r)*kve(0,r)/kve(0,R);S=2*N*N*f0*f0*w*w/r**2/m(x);a=S+(a0-S[0])*h;b=-(2*N+2)*S-(a0-S[0])*r*np.exp(R-r)*kve(1,r)/kve(0,R)
 scale=np.array([max(abs(f0),.01),max(abs(f0),.01),max(abs(a0),2*N*N*f0*f0/R**2,1e-6),max(abs(a0),2*N*N*f0*f0/R**2,1e-6)])
 def bc(l,z):return np.array([l[0]-f0/scale[0],l[2]-a0/scale[2],z[1]+N*z[0],z[2]])
 sol=solve_bvp(lambda x,y:fun(x,y*scale[:,None],N,lam,m)/scale[:,None],bc,x,np.array([f0*w,-N*f0*w,a,b])/scale[:,None],tol=tol,max_nodes=30000);assert sol.success,sol.message
 y=sol.y[:,0]*scale;f,v,a,b=y;A=np.exp(-2*a)+lam*N*N/R**2*np.sin(f)**2
 return np.array([-A*v,-b]),y,sol,scale

def cross(N,lam,R,f,a,kind,tol,factor,h):
 F=lambda u,v:ext(N,lam,R,u,v,kind,tol,factor)[0]
 J=np.column_stack(((F(f+h,a)-F(f-h,a))/(2*h),(F(f,a+h)-F(f,a-h))/(2*h)))
 return J

if __name__=='__main__':
 count=0;maxmatch=0;maxsym=0;maxref=0
 for N,lam in [(2,.7),(3,.7),(3,1.4)]:
  co=core(N,lam,768,1e-10);count+=1
  for R in [16.,24.,48.]:
   f,v,a,b=co.sol(np.log(R));P=np.array([-(np.exp(-2*a)+lam*N*N/R**2*np.sin(f)**2)*v,-b]);Q,y,_,_=ext(N,lam,R,f,a);count+=1
   err=np.max(abs((P-Q)/np.maximum(abs(P),1e-13)));maxmatch=max(maxmatch,err)
   print('match',N,lam,R,'boundary',f,a,'core',P,'exterior',Q,'rel',err);assert err<.002
 for kind in ['native','power','random']:
  for f in [.01,.025,.05]:
   R=24.;N=3;lam=.7;a=2*N*N*f*f/R**2
   j=cross(N,lam,R,f,a,kind,1e-8,8,2e-5);z=cross(N,lam,R,f,a,kind,1e-9,16,1e-5);count+=8
   e=abs(z[0,1]-z[1,0])/max(abs(z[1,0]),1e-14);ref=np.max(abs(z-j)/np.maximum(abs(z),1e-14));maxsym=max(maxsym,e);maxref=max(maxref,ref)
   print('jac',kind,f,z,'sym',e,'ref',ref);assert e<.002 and ref<.003
   if kind=='native':
    I=quad(lambda t: np.exp(R-R*np.exp(t)-2*N*t)*kve(0,R*np.exp(t))/kve(0,R),0,np.log(4),epsabs=1e-13)[0]
    pred=-4*N*N*f*I;print('cross prediction',pred,'ratio',z[1,0]/pred);assert abs(z[1,0]/pred-1)<.015
 print('seed coefficients',c,d,'BVPs',count,'maxmatch',maxmatch,'maxsym',maxsym,'maxref',maxref)
~~~

RESUME HERE: small-data exterior solved analytically, numerically matches finite core but no explicit boundary ball or full-plane existence. Next derive an interior regular-core traction map and compare its Jacobian with exterior one, specifically test transversality of the two matching equations before trying a full validated continuation. Do not repeat exterior radius sweeps. P1/G1 OPEN; ordinary static field physics, no RH identification.