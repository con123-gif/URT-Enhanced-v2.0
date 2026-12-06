# P-G122 — Finite-annulus interior/exterior traction transversality and static interface response
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional variational matching identity; finite numerical experiment executed, not a validated existence theorem. P1/G1 open. Manager handoff only; no substantial fundamental physical discovery.

Preflight: root AGENTS.md, live BOARD tail M122, PG121 exact prior commit 860e308678f226f203e4aabe9d841233ee4d312e and its file PG121_NONLINEAR_EXTERIOR_TRACTION.md, leading excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL read. PG121 established small-data exterior existence and gradient reciprocity; finite core had already been matched at remote radii, without measuring the sum Jacobian. M122 specifically requests open traction. PG120 original filename attempted but not recovered (404); equations recovered verbatim from PG121. Full historical discussion, original PG97 and fresh CI summary not retrieved. No old research, workflows, board, physical gates or schedules edited.

## Derivation
Let x=log(r) in screening-length units, v=f_x,b=a_x, K=lambda N² exp(-2x), e=exp(-2a), A=e+K sin²f. Use PG121 native energy on a finite annulus
 E=1/2 integral [e(v²+N² sin²f)+K sin²f v²+b²+r² M(x)a²] dx + N f(x_right)²/2.
M=1 native; positive M controls. Endpoint conditions f(x_left)=pi, b(x_left)=0, a(x_right)=0, A v(x_right)+N f(x_right)=0. These differ slightly from PG121 finite endpoints: fixed inner f and variational outer Robin chosen so the endpoint first variation vanishes exactly. They are finite-annulus approximations, not claims about the singular origin or infinity.

For interface x_R fix u=(f(x_R),a(x_R)) and independently solve both subinterval Euler–Lagrange problems, retaining the endpoint conditions. Assuming locally differentiable solution branches, the derivative of the sum of stationary subinterval energies W(u) is F(u)=(A v_left-A v_right,b_left-b_right). The energy surface is joined stationary iff F=0: continuity of the fields and their conjugate momenta implies continuity of derivatives since A>0, and the equations then give a smooth joined solution. Its Jacobian J=DF is symmetric, being the Hessian of W. If J is nonsingular at a root, matching is locally transverse and the root is isolated on these branches; for sufficiently small applied interface traction s there is a local smooth response u(s), with du/ds=J^{-1}, from the implicit function theorem. In particular for positive definite J, a local force perturbation has positive incremental work s^T J^{-1}s. This does NOT imply full radial or nonradial stability: the bulk Hessians on fixed-interface variations may themselves have negative/zero modes. More precisely the second variation splits into the sum of two fixed-interface quadratic forms plus delta u^T J delta u, provided differentiable patch branches exist; the cross terms vanish by the linearized stationary equations and homogeneous fixed-interface boundary variations. Thus measuring only the interface Hessian cannot certify global stability.

Discriminating observable: vary the two independently calibrated interface Dirichlet values and measure the summed radial tractions on the two sides. Mixed responses must agree in these conjugate coordinates; their sign need not be fixed by N or scale covariance. Overall physical energy prefactor multiplies all tractions; r measured in screening lengths. This is a static response of a prescribed nonlinear medium; no arithmetic modes are inserted or generated. Generic positive scalar screening controls preserve reciprocity but alter the stiffness.

## Executed finite-annulus experiment
Local Python/SciPy container, OPENBLAS_NUM_THREADS=1 python /tmp/pg122.py. 201 successful BVPs: 3 full cores and 9 interface tests, each 22 independently solved subinterval problems (2 baseline, 8+8 two Jacobian resolutions, 2 perturbed, 2 after one Newton step). N=3 lambda=.7, inner radius exp(-9), outer 64, interfaces 1.5,3,6. Each patch initialized with interpolation of its corresponding full core, not an independent existence search. Random seed 122, c=.19521154619707237,d=-.19462559933204876. M_native=1, M_power=(1+r²)^.125, M_random=exp(c sin(log(1+r²))+d sin(2 log(1+r²))). All programmed assertions passed.
Rows kind R: min,max eigenvalues of symmetrized J; cross J12; residual norm; relative Jacobian asymmetry; refinement discrepancy; Newton residual ratio.
native 1.5: 1.29703032,3.82114414; 1.25045279; 1.0462e-11; 2.5291e-11; 1.3116e-10; .00404879
native 3: .36217306,8.19590024; 1.53669593; 9.1398e-12; 1.9019e-11; 4.4404e-11; .00155997
native 6: .85578625,12.11763986; -2.30853859; 7.9717e-12; 1.9387e-11; 6.1199e-11; .00053494
power 1.5: 1.19500909,4.06697328; 1.43570557; 8.2414e-12; 4.5374e-11; 1.3587e-10; .00405847
power 3: .35450618,9.20443622; 1.44835314; 5.8104e-12; 2.2079e-11; 3.8027e-11; .00132610
power 6: 1.04256825,14.91126813; -2.29292298; 4.2419e-12; 1.8382e-11; 5.8142e-11; .00046604
random 1.5: 2.61315392,5.05315474; .45944201; 1.8733e-11; 2.6737e-12; 1.7357e-10; .00298728
random 3: .82643319,7.38422758; 2.36621682; 4.4284e-12; 5.7582e-11; 1.2634e-10; .00605612
random 6: .19780885,12.50821501; -.97669299; 7.1284e-12; 6.2755e-13; 2.1848e-11; .00040816
All nine finite matching Jacobians numerically positive, smallest sampled eigenvalue .19780885. Max symmetry error 5.7582e-11; max resolution discrepancy 1.7358e-10; one Newton step reduces shifted-data residual by at least factor 165. Cross response reverses sign between R=3 and R=6 for all three profiles, not arithmetic-specific. No interval certification, independent replay, physical lab validation, singular-origin or infinite-radius limit. No proof of patch-branch regularity from finite differences alone. N, coupling, radii, control material profiles, seed, perturbations and tolerances investigator-selected, not fitted. No independent spectrum or physical RH law established.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
rng=np.random.default_rng(122); c,d=rng.uniform(-.3,.3,2)
N=3;lam=.7
lo=-9.;hi=np.log(64.)
def mass(x,kind):
 z=np.logaddexp(0,2*x)
 return {'native':np.ones_like(x),'power':np.exp(.125*z),'random':np.exp(c*np.sin(z)+d*np.sin(2*z))}[kind]
def A(x,f,a):return np.exp(-2*a)+lam*N*N*np.exp(-2*x)*np.sin(f)**2
def fun(x,y,kind):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);co=np.cos(f);k=lam*N*N/r2
 return np.array([v,(e*N*N*s*co+2*e*b*v+2*k*s*s*v-k*s*co*v*v)/A(x,f,a),b,r2*mass(x,kind)*a-e*(v*v+N*N*s*s)])
def left(y):return [y[0]-np.pi,y[3]]
def right(y):return [A(hi,y[0],y[2])*y[1]+N*y[0],y[2]]
def solve(x,y,bc,kind,tol):
 z=solve_bvp(lambda x,y:fun(x,y,kind),bc,x,y,tol=tol,max_nodes=25000);assert z.success,z.message;return z
def core(kind,tol):
 x=np.linspace(lo,hi,600);s=lam**.25*(N/2)**.5;u=x-np.log(s);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 return solve(x,np.array([f,-N*np.sin(f),a,b]),lambda l,r:np.r_[left(l),right(r)],kind,tol)
def traction(z,x,sign):
 f,v,a,b=z.sol(x);return sign*np.array([A(x,f,a)*v,b])
def patches(co,x,u,kind,tol):
 xl=np.linspace(lo,x,400);xr=np.linspace(x,hi,400)
 bc1=lambda l,r:np.r_[left(l),r[[0,2]]-u];bc2=lambda l,r:np.r_[l[[0,2]]-u,right(r)]
 l=solve(xl,co.sol(xl),bc1,kind,tol);r=solve(xr,co.sol(xr),bc2,kind,tol)
 return traction(l,x,1)+traction(r,x,-1)
def jac(co,x,u,kind,tol,h):
 return np.column_stack([(patches(co,x,u+h*e,kind,tol)-patches(co,x,u-h*e,kind,tol))/(2*h) for e in np.eye(2)])
if __name__=='__main__':
 print('seed',c,d)
 for kind in ['native','power','random']:
  co=core(kind,1e-9)
  for R in [1.5,3.,6.]:
   x=np.log(R);u=co.sol(x)[[0,2]];res=patches(co,x,u,kind,1e-8);j=jac(co,x,u,kind,1e-8,2e-5);j2=jac(co,x,u,kind,1e-9,1e-5);eig=np.linalg.eigvalsh((j2+j2.T)/2);sym=np.linalg.norm(j2-j2.T)/np.linalg.norm(j2);ref=np.linalg.norm(j-j2)/np.linalg.norm(j2)
   delta=np.array([.002,-.001]);up=u+delta;rp=patches(co,x,up,kind,1e-9);un=up-np.linalg.solve(j2,rp);rn=patches(co,x,un,kind,1e-9);ratio=np.linalg.norm(rn)/np.linalg.norm(rp)
   print(kind,R,'u',u,'res',np.linalg.norm(res),'J',j2.tolist(),'eig',eig,'sym',sym,'ref',ref,'newton',ratio,flush=True)
   assert np.linalg.norm(res)<1e-5 and sym<1e-4 and ref<1e-4 and eig[0]>0 and ratio<.04
~~~

RESUME HERE: conditional exact Hessian identity and finite-annulus transversality supported, not certified. Next: independent bulk fixed-interface second-variation coercivity or explicit negative direction, preferably via variational Jacobi/Sturm test rather than repeating matching sweeps; full-plane existence still open. P1/G1 OPEN. No user notification warranted.