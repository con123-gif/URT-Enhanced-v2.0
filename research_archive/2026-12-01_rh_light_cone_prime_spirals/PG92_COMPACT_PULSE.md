# P-G92 — Compact velocity excitation and reciprocal conversion before free escape
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-dimensional Taylor law and local numerical test. P1/G1 OPEN. Internal manager handoff; no fundamental discovery.

Preflight: root AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts inspected. BOARD 0c85c53e (M92) assigns mixed-mode free ringdown; PRIME_GEOMETRY main file tail PG50 read, PG91 full commit 50f2936ba19b8b857edf86db7d07a2ac8c90db75 retrieved. CI summary 02d7a2ee (run 47526277443) predates this experiment; no CI claim. Prior run's prepared constrained mode is not a generic local excitation. Current conversation and PG91 give exact relevant provenance; full historical transcripts and all auxiliary reports not recovered. No changes to old gates, workflows, schedules or peer records.

## Exact short-time conversion law
Reuse PG91 stationary coupled radial texture and Hessian, physical time unit ell/c. Discretize with symmetric stiffness K and positive block-diagonal mass M, tangent g and scalar h. Autonomous equation M u''+K u=0. Start from u=0, v=(v_g,0), smooth compact support in radius; reverse channels for the second preparation. No frequency or standing mode selected. Let A=M^(-1)K. Analytic finite-dimensional evolution gives u=t v -t^3 A v/6+O(t^5), u'=v-t^2 A v/2+O(t^4). For destination h:
   u_h'= -t^2 M_h^(-1) K_hg v_g/2+O(t^4).
   E_h,kin/E_initial = t^4 (K_hg v_g)^T M_h^(-1)(K_hg v_g)/(4 v_g^T M_g v_g) + O(t^6).
The coefficient is nonnegative, zero iff the chosen input lies in the cross-block kernel. For a scaled reciprocal cross-block s K_hg it scales as s^2; zero coupling yields exactly zero transfer for all times. Same formula with g,h swapped, not necessarily same coefficient. This is an exact finite-system derivative prediction, not a universal continuum estimate uniform in mesh or an arithmetic exponent. The destination kinetic energy is independently measurable and does not require an arbitrary partition of cross potential energy. Full total energy conserved; no implication of monotone conversion. Lab test: impulsively launch compact tangent/scalar velocity with no initial displacement, calibrate M and cross stiffness independently, measure initially unexcited component velocity versus time and launch width; compare reciprocal decoupled model and calibrated changes in interaction strength. In physical units coefficient multiplies (ct/ell)^4. Potential detector bandwidth and finite-duration kick matter.

## Executed experiment
Local container, OPENBLAS_NUM_THREADS=1 python /tmp/pg92.py exit 0. Three independent stationary backgrounds (N1 baseline, N3 generic positive power-law scalar restoring perturbation eta=.12, N2 seeded random material lam=1.001147341040682 eta=.10724897535734439); each of two initial velocity sectors and five configurations = 30 free ringdowns to t=100 plus 90 short-time integrations to t=.02,.01,.005 (64 midpoint steps each). Remote fixed wall at R100 or R120; no sponge; sampled coarse R100/R120 local-energy fractions identical in floating point. Mesh/time refinement (.04,.08) to (.02,.04). Local energy and signed interface flux as PG91; initial total energy normalized .5. Compact C-infinity bump sampled on FEM nodes, center 1.6 and support halfwidth .7 or 1.1. Cross coupling disabled only in control (not a new native stationary theory). All final assertions passed.

Maximum sampled coarse/fine local-energy fraction discrepancy .00479066888, maximum narrow-pulse conversion coefficient relative mesh difference .0418796051; max refined coefficient discrepancy for the early-time integration at t=.005 versus exact discrete derivative .000523689173. Maximum global or local energy ledger discrepancy 2.49134047e-13; ledger verifies scheme conservation, not independent continuum accuracy. Largest sampled energy differences from uncoupling and widening the launch .328665801 and .171022850. Destination kinetic energy identically zero in uncoupled short-time controls.

Fine-grid retained local energy fraction at t100 and coefficient (tangent/scalar):
N1 native narrow: .0001464925/.0002204105; .84307993/.78188992.
N3 native narrow: .0011571838/.0026469831; .16967564/.19425779.
N2 native narrow: .0025469045/.0006468099; .66592666/.56074110.
N3 uncoupled narrow: .0001546875/.2811930623; coefficients zero. In PG91 the constrained N3 preparation retained .86869 at t120; the current different compact preparation loses almost all energy already at t100. This contrast is not a matched single-variable experiment (different seed and observation times); demonstrates strong source dependence of observed finite-window retention, not a linewidth or proof of absence of a long-lived eigenmode. All six coupled narrow launches retained <.003 at t100; no interval bound, relative convergence of tiny late energies, global K positivity proof or full nonradial Hessian. Width controls alter overlap and energy distribution. No prime-log spectral statistics measured, no new fundamental law or RH connection. No literature priority or laboratory validation. The observed quartic is ordinary reciprocal local acceleration from a velocity kick, not an arithmetic threshold.

## Exact executed local script
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu

def background(N,lam):
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol

def grid(R,dx):
 return np.r_[np.linspace(-9,np.log(8),int(np.ceil((np.log(8)+9)/dx))+1),np.log(np.arange(8+5*dx,R+2.5*dx,5*dx))]

def assemble(sol,N,lam,x,eta,kind,coupling=1.):
 n=len(x);d=np.diff(x);ids=np.array([2*np.arange(n-1),2*np.arange(n-1)+1,2*np.arange(1,n),2*np.arange(1,n)+1]).T
 ke=np.zeros((n-1,4,4));me=np.zeros_like(ke)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;f,v,a,b=sol.sol(xx);r=np.exp(xx);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
  H=np.zeros_like(ke);H[:,0,0]=N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v;H[:,1,1]=e+k*s*s;H[:,2,2]=r*r+2*e*(v*v+N*N*s*s)+eta*r*r*(np.exp(-(r/2)**2) if kind=='gaussian' else (1+(r/2)**2)**-2);H[:,3,3]=1
  H[:,0,1]=H[:,1,0]=2*k*s*c*v;H[:,1,2]=H[:,2,1]=-2*e*v*coupling;H[:,0,2]=H[:,2,0]=-2*e*N*N*s*c*coupling
  W=np.zeros_like(H);W[:,0,0]=r*r*e+lam*N*N*s*s;W[:,2,2]=r*r
  L=np.broadcast_to(np.array([[1-t,0,t,0],[-1,0,1,0],[0,1-t,0,t],[0,-1,0,1]]),(n-1,4,4)).copy();L[:,1,:]/=d[:,None];L[:,3,:]/=d[:,None]
  ke+=d[:,None,None]/2*(L.transpose(0,2,1)@H@L);me+=d[:,None,None]/2*(L.transpose(0,2,1)@W@L)
 ii=np.repeat(ids,4,axis=1).ravel();jj=np.tile(ids,(1,4)).ravel()
 def mat(A):return coo_matrix((A.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:-2,1:-2]
 # Return both components at the outer endpoint for local subassembly separately below.
 def full(A):return coo_matrix((A.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:,1:]
 return full(ke),full(me)

def experiment(sol,N,lam,eta,kind,dx,dt,R,coupling,channel,width):
 x=grid(R,dx);r=np.exp(x);j=np.argmin(abs(r-24));assert abs(r[j]-24)<1e-9
 Kfull,Mfull=assemble(sol,N,lam,x,eta,kind,coupling);K=Kfull[:-2,:-2].tocsc();M=Mfull[:-2,:-2].tocsc() # fixed remote wall
 KL,ML=assemble(sol,N,lam,x[:j+1],eta,kind,coupling);n=KL.shape[0]
 rcoords=np.repeat(r,2)[1:-2];scalar=(np.arange(K.shape[0])%2==0);source=scalar if channel=='scalar' else ~scalar;dest=~source
 z=(rcoords-1.6)/width;v=np.zeros(K.shape[0]);inside=abs(z)<1;v[inside&source]=np.exp(-1/(1-z[inside&source]**2));v/=np.sqrt(v@(M@v));v0=v.copy();u=np.zeros_like(v)
 assert np.max(abs(v[~source]))==0
 Md=M[dest,:][:,dest].tocsc();Kd=K[dest,:][:,dest].tocsc();cross=(K@v)[dest];a=splu(Md).solve(cross);coef=a@(Md@a)/4 # destination kinetic / initial total E (E0=1/2)
 E=lambda u,v,K,M:.5*(u@(K@u)+v@(M@v));E0=E(u,v,K,M);EL0=E(u[:n],v[:n],KL,ML);assert abs(E0-.5)<1e-12 and abs(EL0-E0)<1e-12
 # separately refine the short-time Taylor prediction without a tiny timestep over whole ringdown
 short=[]
 for T in [.02,.01,.005]:
  h=T/64;lu=splu((M+h*h/4*K).tocsc());uu=u.copy();vv=v.copy()
  for _ in range(64):
   mid=lu.solve(M@vv-h/2*(K@uu));uu+=h*mid;vv=2*mid-vv
  short.append((vv[dest]@(Md@vv[dest]))/T**4)
 lu=splu((M+dt*dt/4*K).tocsc());err=0.;errL=0.;flux=0.;samples=[];autoc=[]
 for i in range(round(100/dt)):
  mid=lu.solve(M@v-dt/2*(K@u));un=u+dt*mid;vn=2*mid-v;acc=(vn-v)/dt
  rr=ML@acc[:n]+KL@((u[:n]+un[:n])/2);flux-=dt*(mid[:n]@rr)
  err=max(err,abs(E(un,vn,K,M)-E0)/E0);errL=max(errL,abs(E(un[:n],vn[:n],KL,ML)+flux-EL0)/E0)
  u,v=un,vn
  if (i+1)%round(10/dt)==0:
   samples.append(E(u[:n],v[:n],KL,ML)/EL0);autoc.append(v0@(M@v))
 assert err<1e-7 and errL<1e-7
 if coupling:assert abs(short[-1]/coef-1)<.015,(short,coef)
 else:assert max(abs(np.array(short)))<1e-14
 print('case',N,lam,eta,kind,dx,dt,R,coupling,channel,width,'coef',coef,'short',short,'local',samples,'autoc',autoc,'ledger',err,errL,flush=True)
 return np.array(samples),coef,np.array(short),max(err,errL)

def main():
 rng=np.random.default_rng(921205);cases=[(1,1.,0.,'gaussian'),(3,1.,.12,'power'),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian')];rows=[]
 for N,lam,eta,kind in cases:
  sol=background(N,lam);args=(sol,N,lam,eta,kind)
  for channel in ['tangent','scalar']:
   a=experiment(*args,.04,.08,100,1.,channel,.7);b=experiment(*args,.04,.08,120,1.,channel,.7);c=experiment(*args,.02,.04,120,1.,channel,.7);d=experiment(*args,.02,.04,120,0.,channel,.7);e=experiment(*args,.02,.04,120,1.,channel,1.1)
   radius=np.max(abs(a[0]-b[0]));mesh=np.max(abs(b[0]-c[0]));coeferr=abs(b[1]/c[1]-1);assert radius<1e-6 and mesh<.04 and coeferr<.06
   rows.append((radius,mesh,coeferr,max(abs(c[0]-d[0])),max(abs(c[0]-e[0])),abs(c[2][-1]/c[1]-1),max(a[3],b[3],c[3],d[3],e[3])))
 print('summary 30 trajectories',np.max(rows,axis=0),flush=True)
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE
The compact-source contrast shows why late retention from a constrained eigenvector is not intrinsic to the medium alone. Audit the cross-block coefficient, then derive the source-independent spectral projector or multi-source impulse response with independently generated backgrounds and separate mode location from excitation weights. To pursue angular protection, derive the full nonradial Hessian from original energy rather than substituting angular orders in radial formulas. No fundamental discovery or decisive broad falsification; no notification. Geometry, constitutive laws, source profiles, coupling controls and wall are investigator-selected. Prior research and schedules preserved.
