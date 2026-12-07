# P-G138 — Pole-free regular/dark subspace matching
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional matching theorem and completed finite numerical cases; P1/G1 OPEN. Manager handoff. No fundamental RH discovery.

Preflight: AGENTS a45bff80; leading sections RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8; BOARD 8509b52a (M138). Latest existing CI PASS at 52dddc4, run 47813251063, 12:05:53Z, predates this work. Exact PG137 91412a69701534502d83469309b6241726561785, PG130 f068fb46aca032abc817f327d54600c5d7f75ca8, PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b recovered; earlier conversation summaries, not full historical records or exhaustive archive. Use same PG126 quadratic coefficients as reproduced in PG131. No old queue, registry, workflow or gate edits.

## Exact pole-free criterion
For real angular displacement u in R^3 and log-radius x, write quadratic form u_x^T A u_x+2u_x^T B u+u^T C u, symmetric A>0 and C. Canonical traction p=A u_x+B u. Then Y=(u,p) evolves by
Y_x = K Y, K=[-A^-1 B, A^-1; C-B^T A^-1 B, B^T A^-1].
With J=[0,I;-I,0], K^T J+J K=0, so symplectic pairings are conserved. Suppose the infinite regular origin solution space L has dimension three and its canonical solutions tend to zero at the origin (true for the strictly positive indicial exponents under a suitable regular-singular construction; not certified here for the actual background). Then pairings vanish at the origin and L is Lagrangian at every finite radius. PG131 conditional theorem supplies a unique nonradiating exterior line spanned by d, no growing scalar mode, no tangent waves, in its specified class. No Dirichlet-to-traction maps, trace invertibility or avoidance of interior Dirichlet poles are needed for the following criterion:
  threshold trap iff Q^T J d=0,
where Q is any orthonormal frame of L and d is a Euclidean unit phase-space vector. Indeed L is Lagrangian, so its symplectic annihilator equals L. J^T Q is an orthonormal frame of the Euclidean orthogonal complement. Thus ||Q^T J d||=||(I-QQ^T)d||, exactly the sine of the principal angle to the regular subspace. The vanishing criterion is independent of interface, although the numerical angle and its units depend on chosen dimensionless phase-space coordinates and radius. No claim of a universal lower bound.

Error certificate: if numerical projector P_h and normalized dark vector d_h satisfy ||P-P_h||<=epsilon_P and ||d-d_h||<=epsilon_d (sign chosen consistently), then true distance differs from ||(I-P_h)d_h|| by <=epsilon_P+epsilon_d, by triangle inequality. This is a direct route to excluding a trap even near an interior Dirichlet pole; it does not require separately bounding D and Z inverses. Bounding epsilon_P and epsilon_d for actual infinite background remains unpaid. QR orthogonalization along regular outward integration preserves its column span exactly in exact arithmetic. Near origin native tangent orders N-m,N+m, with columns (1,1,0)/sqrt2,(1,-1,0)/sqrt2, scalar m; vacuum orders reversed. These follow from f->pi versus f->0, with v cot f -> N versus -N and vanishing other couplings. In the native case this indicial limit assumes differentiable regular core; finite trace initialization below is an approximation, not proof of the required asymptotic class.

## Physical controls and measurements
At omega=1, N=3,m=2,lambda=.7, constant M=1, compute full canonical matching instead of only a traction map at radii 1,2,4,8,12. Vacuum exact distance 2m/(1+m²)=.8. Constructed threshold-trap control uses decoupled scalar h=r^m/(1+r²)^m, giving C_h=m²-4m(m+1)r²/(1+r²)² and exact regular/decaying endpoint logarithmic slopes. This is a detector positive control, deliberately constructed, not a native prediction. Its exact distance is zero. Power/random pins as PG131, fixed seed. Native core BVP uses PG137 asymptotic Robin outer boundary and left leading regular Robin. Laboratory analogue: calibrate physical action scale, mass gap, angular mode and canonical displacement/force units, reconstruct regular subspace from three independent core-compatible drives and compare with exterior nonradiating displacement/traction. A nonzero angle in calibrated coordinates excludes exact matching at that frequency only. Sensor error and finite aperture limit conclusions.

Executed local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. First run was stopped by 120s tool timeout after 11 completed cases (two background BVPs with 7045 and 6302 nodes); all assertions reached in completed cases passed. A second run restarting fine cutoff at tighter tolerance timed out after the BVP and before any new matching case. Preserve both timeouts; planned 20 cases NOT completed. Ten complete cases at (left log cutoff -6, outer radius 64), two integration tolerances 1e-8 and 1e-10; one native case at (-8,128), tolerance 1e-8. Tight first-cutoff rows of distance at R=1,2,4,8,12:
native .600431336883,.670911643920,.797183748710,.617566347631,.755061204125
power .600503799844,.667838956520,.796353791786,.617053452270,.754453082529
random .600485198282,.667957902022,.796730967279,.617162869161,.754524298459
vacuum .8,.8,.8,.8,.8
trap max 4.532e-11 (loose max 5.095e-9).
Fine native loose row .600431151493,.670911620754,.797183753624,.617566364620,.755061137712. Max sampled native cutoff difference <1.86e-7 at same loose tolerance; first-cutoff tolerance change <5.05e-9 across all cases; max Lagrangian defect 5.79e-10; max distance vs symplectic identity difference 5.41e-11. These are observations, not certified errors. No certified convergence of finite background, exact regular core or dark cutoff; no independent replay or laboratory validation. Generic controls reproduce nonmatching. No primes, zeta or RH encoded; no arithmetic signature.

## Reproduction
Use imports numpy as np, solve_bvp and solve_ivp from scipy.integrate, expit from scipy.special; set N=3,m=2,lam=.7. Use PG137 solve(N,lam,'native',l,L) (same stationary equations; original executed variant below used 1100 initial grid points, tol=1e-9, max_nodes=40000; no continuation). Use PG131 mats(x,kind) verbatim with global sol set to this background; add trap branch to vacuum return as shown. PG131 pin seed and coefficients unchanged. This compact replay wrapper is the executed algorithm; run it with the PG131 definitions and PG137 modifications as specified (combined source not separately rerun).
~~~python
J=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
# In mats change vacuum branch to:
# if kind in ('vacuum','trap'):
#   ch=m*m if kind=='vacuum' else m*m-4*m*(m+1)*r2/(1+r2)**2
#   return np.eye(3),np.diag([0,N,0]),np.array([[m*m+N*N-r2,2*N*m,0],[2*N*m,m*m+N*N-r2,0],[0,0,ch]])
def run(kind,l,L,tol):
 x0=-l;x1=np.log(L);targets=np.log([1.,2.,4.,8.,12.])
 def rhs(x,Y):
  A,B,C=mats(x,kind);Y=Y.reshape(6,-1);u,p=Y[:3],Y[3:];v=(p-B@u)/np.diag(A)[:,None];return np.vstack((v,B.T@v+C@u)).ravel()
 native=kind not in ('vacuum','trap')
 O=np.array([[1.,1.,0.],[1.,-1.,0.],[0.,0.,np.sqrt(2)]])/np.sqrt(2)
 nu=np.array([N-m,N+m,m]) if native else np.array([N+m,N-m,m])
 if kind=='trap':nu=nu.astype(float);nu[2]=m*(1-np.exp(2*x0))/(1+np.exp(2*x0))
 A,B,C=mats(x0,kind);Q=np.linalg.qr(np.vstack((O,A@O@np.diag(nu)+B@O)))[0]
 out=[];x=x0;lag=0
 for t in targets:
  for end in np.linspace(x,t,int(np.ceil((t-x)/.2))+1)[1:]:
   z=solve_ivp(rhs,(x,end),Q.ravel(),method='DOP853',rtol=tol,atol=tol*.01);assert z.success
   Q=np.linalg.qr(z.y[:,-1].reshape(6,3))[0];x=end;lag=max(lag,np.linalg.norm(Q.T@J@Q,2))
  out.append(Q.copy())
 u=np.array([0.,0.,1.]);v=-m*u
 if kind=='trap':v=-m*(L*L-1)/(1+L*L)*u
 A,B,C=mats(x1,kind);d=np.r_[u,A@v+B@u];z=solve_ivp(rhs,(x1,targets[0]),d,method='DOP853',rtol=tol,atol=tol*.001,dense_output=True,max_step=.08);assert z.success
 results=[];iderr=0
 for t,Q in zip(targets,out):
  d=z.sol(t);d/=np.linalg.norm(d);a=np.linalg.norm(Q.T@J@d);b=np.linalg.norm(d-Q@(Q.T@d));iderr=max(iderr,abs(a-b));results.append(a)
 assert lag<1e-6 and iderr<1e-6
 if kind=='trap':assert max(results)<1e-6
 else:assert min(results)>.01
 return np.array(results),lag,iderr
# for l,L in [(6,64),(8,128)]:
#   sol=solve(N,lam,'native',l,L)
#   for kind in ('native','power','random','vacuum','trap'):
#     for tol in (1e-8,1e-10):print(l,L,kind,tol,run(kind,l,L,tol),flush=True)
~~~

RESUME HERE: manager audit symplectic criterion and regular-origin hypotheses. Next use analytic regular-singular subspace construction and explicit interval/validated error bounds on projector and exterior dark trace, rather than repeating finite cutoff experiments. No notification-worthy fundamental discovery. No schedules, protected files, previous evidence or other specialists' paths changed.
