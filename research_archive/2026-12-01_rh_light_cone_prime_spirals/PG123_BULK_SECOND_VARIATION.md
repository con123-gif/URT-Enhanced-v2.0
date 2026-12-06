# P-G123 — Bulk radial second variation and finite-annulus stiffness test
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact second variation and conditional no-gap statement; numerical finite-annulus result, not a certified continuum stability theorem. P1/G1 open. Manager handoff only.

Preflight: read AGENTS.md, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL, live BOARD tail M123, exact prior commit aeca9f1163c83f5a47b857567ba6fdb61d18eb46 and PG122_INTERIOR_TRACTION_MATCH.md. Existing result: PG122's interface Hessian is positive on nine finite samples but does not control fixed-interface interior variations. Latest available Cathedral CI summary 2026-12-06 21:10:26Z, run 47700082166 at 4bd3b34 PASS for its own checks, not this work. Full historical conversations and original PG97 were not retrieved. This separate research lane does not alter the old queue, gates, registry, workflow or manager board.

## Derivation and physical test
Use PG122 energy and exactly its finite endpoints. Write x=log(r), e=exp(-2a), K=lambda*N^2*exp(-2x), s=sin(f), c=cos(f), v=f_x, b=a_x, A=e+Ks^2. Energy is half the integral of A v^2+e N^2 s^2+b^2+r^2 M a^2 plus N f(x_right)^2/2. The conjugate radial force linearization is represented by Q=delta^2 E= integral z^T H z dx + N eta_f(x_right)^2, z=(eta_f,eta_a,eta_f',eta_a'). Direct differentiation gives the symmetric entries:
H11=(K v^2+e N^2)cos(2f); H12=-2e N^2 sc; H22=2e(v^2+N^2s^2)+r^2 M;
H13=2Kscv; H23=-2ev; H33=A; H44=1; remaining entries zero.
Essential conditions eta_f(x_left)=eta_a(x_right)=0; the other endpoint conditions follow naturally from variation. At fixed interface both perturbation values vanish, giving two separate restricted quadratic forms. Full form positivity on a finite space implies its restrictions positive; interface positivity alone does not imply either. Finite-element integration of the actual background is a Rayleigh-Ritz test (not a lower bound on the continuum eigenvalue). Static physical observable is quadratic incremental energy for imposed small radial displacement. No kinetic metric is specified by this energy, so eigenvalues below in the lumped dx norm are NOT frequencies. With a positive energy prefactor, their signs have the usual static meaning, not their magnitudes.

A further exact obstruction to interpreting a finite-annulus eigenvalue as a universal stiffness gap: on a regular singular-origin extension with f->pi, v->0, bounded a, and bounded M near r=0, take eta_f=0 and eta_a compactly supported far left. Q reduces to integral [eta_a'^2+V eta_a^2]dx, V=2e(v^2+N^2s^2)+r^2M ->0 at x->-infinity. For a unit dx-norm smooth bump of width L supported sufficiently far left, Q<=C/L^2+sup V on its support, which tends to zero by choosing first L then the support location. Consequently a positive uniform dx-coercivity constant is impossible in this extension, regardless of finite-interface positivity. This is not negative energy or physical time instability; it depends on the norm, and physical kinetic inertia would need independent derivation. Conversely a positive massless f gradient term with a physical r^2 dx kinetic weight can have arbitrarily small Rayleigh quotient by moving a fixed-width smooth f bump outward, conditional on the PG120 asymptotic envelopes. Neither argument produces prime frequencies or a specific RH threshold.

## Executed experiment
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pg123.py. Three self-consistent finite-annulus BVPs (native, positive power-law and seeded random screening, identical to PG122); three nested piecewise-linear meshes each, six-point Gauss quadrature, interleaved symmetric banded eigensolve for the lowest three full form eigenvalues and lowest fixed-interface eigenvalues on both sides at three approximate node-aligned radii. 63 eigensolves (9 full and 54 restricted), 9 independent central finite difference energy checks. All programmed assertions passed.
Full lowest eigenvalue at n=256,512,1024:
native .02898333,.02897667,.02897498
power .02908338,.02907658,.02907486
random .02945499,.02945214,.02945140.
At n=1024, second/third eigenvalues:
native .23884725,.35538011; power .23926901,.35809587; random .24400098,.27887739.
At n=1024 fixed-interface left/right smallest eigenvalues for R approximately 1.5,3,6:
native (.03050229,.79351857),(.02968679,4.82074259),(.02948782,10.26072413)
power (.03055486,.90878210),(.02981748,5.61466431),(.02960410,10.30549580)
random (.03043929,.31019603),(.02960321,1.39406100),(.02956052,9.59080143).
All sampled full and fixed-interface forms positive in discrete trial spaces. Max central energy difference relative discrepancy 1.042e-7 at eps=1e-3. Finest full minimum changes less than 6e-5 relative from preceding mesh. Largest sampled fixed-interface shifts from coarse to fine arise partly from snapping R to different nodes, so not fixed-boundary convergence. Finite discretization, approximate backgrounds, quadrature and lumping, no interval certification, no independent replay, no fresh CI for this experiment, no nonradial modes, singular-origin/infinite-radius existence or laboratory validation. N, lambda, seed, control profiles, perturbation shapes and tolerances investigator-selected, not fitted. No physical RH discovery. The near-identical smallest dx stiffness for all three profiles is not arithmetic-specific.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.linalg import eig_banded
from scipy.sparse import coo_matrix
from numpy.polynomial.legendre import leggauss
N=3;lam=.7;lo=-9.;hi=np.log(64.)
c,d=np.random.default_rng(122).uniform(-.3,.3,2)
def mass(x,k):
 z=np.logaddexp(0,2*x)
 return {'native':np.ones_like(x),'power':np.exp(.125*z),'random':np.exp(c*np.sin(z)+d*np.sin(2*z))}[k]
def A(x,f,a):return np.exp(-2*a)+lam*N*N*np.exp(-2*x)*np.sin(f)**2
def fun(x,y,k):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);co=np.cos(f);K=lam*N*N/r2
 return np.array([v,(e*N*N*s*co+2*e*b*v+2*K*s*s*v-K*s*co*v*v)/A(x,f,a),b,r2*mass(x,k)*a-e*(v*v+N*N*s*s)])
def core(k):
 x=np.linspace(lo,hi,600);u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 z=solve_bvp(lambda x,y:fun(x,y,k),lambda l,r:[l[0]-np.pi,l[3],A(hi,r[0],r[2])*r[1]+N*r[0],r[2]],x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=25000);assert z.success,z.message;return z
def matrices(z,k,n):
 x=np.linspace(lo,hi,n+1);h=x[1]-x[0];t,w=leggauss(6);q=x[:-1,None]+h*(t+1)/2;f,v,a,b=z.sol(q.ravel()).reshape(4,n,6);e=np.exp(-2*a);K=lam*N*N*np.exp(-2*q);s=np.sin(f);co=np.cos(f);C=np.cos(2*f);aa=e+K*s*s
 H=np.zeros((n,6,4,4));H[:,:,0,0]=(K*v*v+e*N*N)*C;H[:,:,0,1]=H[:,:,1,0]=-2*e*N*N*s*co;H[:,:,1,1]=2*e*(v*v+N*N*s*s)+np.exp(2*q)*mass(q,k);H[:,:,0,2]=H[:,:,2,0]=2*K*s*co*v;H[:,:,1,2]=H[:,:,2,1]=-2*e*v;H[:,:,2,2]=aa;H[:,:,3,3]=1
 B=np.zeros((6,4,4));B[:,0,0]=B[:,1,1]=(1-t)/2;B[:,0,2]=B[:,1,3]=(1+t)/2;B[:,2,0]=B[:,3,1]=-1/h;B[:,2,2]=B[:,3,3]=1/h
 el=np.einsum('qki,eqkl,qlj,q->eij',B,H,B,w*h/2);idx=2*np.arange(n)[:,None]+np.arange(4);D=2*(n+1)
 S=coo_matrix((el.ravel(),(np.broadcast_to(idx[:,:,None],el.shape).ravel(),np.broadcast_to(idx[:,None,:],el.shape).ravel())),shape=(D,D)).tocsr();S[2*n,2*n]+=N
 weight=np.full(D,h);weight[:2]=weight[-2:]=h/2
 def energy(eps,u):
  local=u[idx];du=np.einsum('qij,ej->eqi',B,local);ff=f+eps*du[:,:,0];aaa=a+eps*du[:,:,1];vv=v+eps*du[:,:,2];bb=b+eps*du[:,:,3];ee=np.exp(-2*aaa);ss=np.sin(ff)**2
  return .5*np.sum((ee*(vv*vv+N*N*ss)+K*ss*vv*vv+bb*bb+np.exp(2*q)*mass(q,k)*aaa*aaa)*w*h/2)+.5*N*(z.sol(hi)[0]+eps*u[-2])**2
 return x,S,weight,energy
def low(S,w,ids):
 M=S[ids,:][:,ids].tocoo();a=np.zeros((4,len(ids)));sel=M.row>=M.col;rr=M.row[sel];cc=M.col[sel];assert np.max(rr-cc)<=3;a[rr-cc,cc]=M.data[sel]/np.sqrt(w[ids[rr]]*w[ids[cc]])
 return eig_banded(a,lower=True,eigvals_only=True,select='i',select_range=(0,2))
for k in ['native','power','random']:
 z=core(k)
 for n in [256,512,1024]:
  x,S,w,E=matrices(z,k,n);ids=np.setdiff1d(np.arange(len(w)),[0,len(w)-1]);eig=low(S,w,ids);bulk=[]
  for R in [1.5,3.,6.]:
   j=np.argmin(abs(x-np.log(R)));bulk.append([low(S,w,ids[ids<2*j])[0],low(S,w,ids[ids>2*j+1])[0]])
  u=np.zeros(len(w));u[::2]=np.sin(np.pi*(x-lo)/(hi-lo))*np.exp(-((x-1)/2)**2);u[1::2]=.4*np.sin(np.pi*(x-lo)/(hi-lo))*np.exp(-((x-.5)/2)**2);u[0]=u[-1]=0
  q=u@(S@u);eps=1e-3;fd=(E(eps,u)+E(-eps,u)-2*E(0,u))/eps**2;err=abs(fd/q-1)
  print(k,n,eig,bulk,'Q',q,'fdrel',err,flush=True);assert min(eig)>0 and np.min(bulk)>0 and err<1e-5
~~~

RESUME HERE: do not repeat static stiffness sweeps. Next derive the actual kinetic quadratic form from the archived physical Lagrangian (if available), distinguish continuum zero threshold from discrete localized modes and test an independent time-domain radial excitation against native/power/random controls. If physical kinetic form cannot be recovered, mark nonuniqueness rather than infer frequencies from dx stiffness. P1/G1 OPEN. No user notification warranted.
