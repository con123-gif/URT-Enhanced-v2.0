# P-G91 — Free release of a constrained radial wave: distinguish true escape from sponge return
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-element energy identity and local numerical experiment. P1/G1 OPEN. Internal manager handoff, not fundamental discovery.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts read, PRIME_GEOMETRY c633efb8 PG50 inspected; PG90 exact commit e329954008bf7468f6c50be12955bb6f74d36aae (full diff read). BOARD current M91 assigns homogeneous mixed-mode open traction/free ringdown. CI summary 8a50c85b at 3dc1728 PASS predates this certificate. Full historical transcripts not recovered; current conversation and PG90 references sufficient for this specific continuation. No protected files or peer records edited.

## Derivation
Use PG90's independently solved stationary radial background and tangent/scalar Hessian, dimensionless time c t/ell, with the same mass and stiffness forms. Prepare a positive-frequency constrained eigenvector at radius R*=24, tangent endpoint fixed to zero, scalar endpoint matched to the subgap vacuum tail; extend tangent by zero and scalar by decaying K0. Release tangent clamp at t=0 with velocity zero, no source. This deliberately prepares a standing mode, not native frequency selection. E= (v^T M v + u^T K u)/2; global M positive and symmetric K. No assumption of global positive definiteness of K needed for algebraic balance; sampled initial energies positive. For damping C positive semidefinite supported outside R*, implicit midpoint with m=(v_next+v)/2, a=(v_next-v)/dt, q=(u_next+u)/2 solves M a + C m + K q=0 on unconstrained DOFs. u_next-u=dt m. Hence E_next-E=-dt m^T C m exactly; fixed clamp does no work. Interior element subassembly M_L,K_L through R* yields E_L,next-E_L=dt m_L^T (M_L a_L+K_L q_L). The residual vanishes at interior DOFs (same global assembly), leaving only two interface force contributions. Define outward flux integral as negative of this interface power. This is a signed, net transported quadratic energy, not a positive instantaneous emission rate; incoming waves can return energy. In continuum units energy is multiplied by the common Hessian energy scale, time by ell/c. Compare same measurement with a retained clamp and reflecting wall. A sponge is not inherently nonreflecting; test large conservative domain before the expected round-trip signal returns, rather than claim an outgoing pole from a finite sponge.

## Executed local experiment
OPENBLAS_NUM_THREADS=1 python /tmp/pg91.py, final exit 0. 24 integrations (three backgrounds x eight configurations) through dimensionless time 120; full finite-element stationary background continued to 128, no artificial vacuum substitution in time-evolution operator. PG90 scalar tail still used for initial data beyond R*, so not an exact eigenstate of full background. Two nested spatial meshes and timesteps, two sponge placements, small reflecting wall, retained tangent clamp, conservative R=100 and R=120 with same coarse mesh and fine R=120. Generic power-law scalar stiffness and seeded random material control. All final assertions passed. Maximum sampled coarse-radius difference between R100 and R120 less than 3.49e-14; expected vacuum return time from R*=24 for R100 is 152 (unit characteristic speed in vacuum). This is an empirical finite observation convergence check, not a theorem of strict discrete causality or infinite-time convergence. Maximum coarse/fine difference in local-energy fraction 0.001465. Maximum global and local energy ledger discrepancies below 6.1e-13; interior residual below 3.1e-14. Ledgers are exact scheme identities, not independent convergence certification; spatial/timestep refinement is a separate observable check.

Fine R120 local energy remaining at t=120: N=1 baseline 0.0000531477328561; N=3 power control 0.868693597933; N=2 random material control 0.0805987124373. Baseline late tiny fraction NOT relatively converged (coarse 0.0000979151850815); absolute depletion robust. Retained clamp gives local energy fraction 1.00000432944, 1.00000002676, 1.00000027998 respectively. R64 sponge release gives 0.127709856115, 0.843699861193, 0.185185577156. Baseline sponge return is visible in E_L rising from about .018 at t70 to .128 at t120, versus fine conservative far wall .00273 to .000053. Max sampled sponge versus far-wall discrepancies .127657, .024994, .104587. Small R32 reflecting control gives .764526, .735277, .916552. Thus reject treating the tested sponge as reflection-free, and reject interpretation of a prepared port node as necessarily free nonradiating. Material and winding controls differ in initial frequency/shape, not a one-factor causal isolation of winding. N3 slow loss is NOT proof of a bound state or lifetime; no single exponential pole fitted. No arithmetic frequencies or prime statistics generated. No claim of literature priority, lab validation, global stability, complete mode exclusion or interval certification.

## Exact final local script
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,kve
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,splu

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

def assemble(sol,N,lam,x,eta,kind,sponge=None):
 n=len(x);d=np.diff(x);ids=np.array([2*np.arange(n-1),2*np.arange(n-1)+1,2*np.arange(1,n),2*np.arange(1,n)+1]).T
 ke=np.zeros((n-1,4,4));me=np.zeros_like(ke);ce=np.zeros_like(ke)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;f,v,a,b=sol.sol(xx);r=np.exp(xx);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
  H=np.zeros_like(ke);H[:,0,0]=N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v;H[:,1,1]=e+k*s*s;H[:,2,2]=r*r+2*e*(v*v+N*N*s*s)+eta*r*r*(np.exp(-(r/2)**2) if kind=='gaussian' else (1+(r/2)**2)**-2);H[:,3,3]=1
  H[:,0,1]=H[:,1,0]=2*k*s*c*v;H[:,1,2]=H[:,2,1]=-2*e*v;H[:,0,2]=H[:,2,0]=-2*e*N*N*s*c
  W=np.zeros_like(H);W[:,0,0]=r*r*e+lam*N*N*s*s;W[:,2,2]=r*r
  L=np.broadcast_to(np.array([[1-t,0,t,0],[-1,0,1,0],[0,1-t,0,t],[0,-1,0,1]]),(n-1,4,4)).copy();L[:,1,:]/=d[:,None];L[:,3,:]/=d[:,None]
  kq=L.transpose(0,2,1)@H@L;mq=L.transpose(0,2,1)@W@L
  ke+=d[:,None,None]/2*kq;me+=d[:,None,None]/2*mq
  if sponge:
   R0,R1,strength=sponge;g=strength*np.clip((r-R0)/(R1-R0),0,1)**2
   ce+=d[:,None,None]/2*mq*g[:,None,None]
 ii=np.repeat(ids,4,axis=1).ravel();jj=np.tile(ids,(1,4)).ravel()
 def mat(A):return coo_matrix((A.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:,1:]
 return tuple(map(mat,[ke,me,ce]))

def prepare(K,M,R):
 n=K.shape[0];p=n-2;ids=np.delete(np.arange(n),p);kc=K[ids,:][:,ids];mc=M[ids,:][:,ids];v=np.zeros(n-1);v[-1]=1;P=diags(v,format='csc');
 l=.2
 for it in range(40):
  q=R*np.sqrt(1-l);za=-q*kve(1,q)/kve(0,q);vals,vs=eigsh(kc-za*P,k=5,M=mc,sigma=.03,which='LM',tol=1e-10,v0=np.ones(n-1));order=np.argsort(vals);vals=vals[order];vs=vs[:,order];j=np.where((vals>.005)&(vals<.9))[0][0];new=vals[j]
  if abs(new-l)<1e-12:break
  l=new
 else:raise RuntimeError('prepare')
 u=np.zeros(n);u[ids]=vs[:,j];u/=np.sqrt(u@(M@u));traction=((K-new*M)@u)[p];return u,new,traction

def run(sol,N,lam,eta,kind,dx,dt,R,sp,clamp=False):
 x=grid(R,dx);r=np.exp(x);j=np.argmin(abs(r-24));assert abs(r[j]-24)<1e-9
 xl=x[:j+1];KL,ML,_=assemble(sol,N,lam,xl,eta,kind);n=KL.shape[0];u0,w2,tr=prepare(KL,ML,r[j]);K,M,C=assemble(sol,N,lam,x,eta,kind,sp)
 u=np.zeros(K.shape[0]);u[:n]=u0;q=np.sqrt(1-w2);u[n+1::2]=u0[-1]*np.exp(-q*(r[j+1:]-r[j]))*kve(0,q*r[j+1:])/kve(0,q*r[j]);v=np.zeros_like(u)
 keep=np.ones(len(u),bool)
 if clamp:keep[n-2]=False
 A=(M+dt/2*C+dt**2/4*K).tocsc();lu=splu(A[keep,:][:,keep]);E=lambda u,v,K,M:.5*(u@(K@u)+v@(M@v));E0=E(u,v,K,M);EL0=E(u[:n],v[:n],KL,ML);assert E0>0 and EL0>0
 diss=0.;flux=0.;err=0.;errL=0.;samples=[];maxforce=0.;probe=[]
 for i in range(round(120/dt)):
  rhs=M@v-dt/2*(K@u);mid=np.zeros_like(v);mid[keep]=lu.solve(rhs[keep]);un=u+dt*mid;vn=2*mid-v;ac=(vn-v)/dt
  diss+=dt*(mid@(C@mid));rr=ML@ac[:n]+KL@((u[:n]+un[:n])/2);fl=-dt*(mid[:n]@rr);flux+=fl
  maxforce=max(maxforce,np.linalg.norm(rr[:-2]))
  err=max(err,abs(E(un,vn,K,M)+diss-E0)/E0);errL=max(errL,abs(E(un[:n],vn[:n],KL,ML)+flux-EL0)/E0)
  u,v=un,vn
  if (i+1)%round(10/dt)==0:samples.append(E(u[:n],v[:n],KL,ML)/EL0)
  probe.append(v[n-2])
 print('case',N,lam,eta,kind,dx,dt,R,sp,clamp,'omega',np.sqrt(w2),'traction',tr,'E ratios',samples,'diss',diss/E0,'ledger',err,errL,'interior residual',maxforce,flush=True)
 assert err<1e-7 and errL<1e-7 and maxforce<1e-6
 return np.array(samples),diss/E0

def main():
 rng=np.random.default_rng(911205);cases=[(1,1.,0.,'gaussian'),(3,1.,.12,'power'),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian')]
 for N,lam,eta,kind in cases:
  sol=background(N,lam);args=(sol,N,lam,eta,kind)
  a=run(*args,.04,.08,64,(44,64,2.));b=run(*args,.02,.04,64,(44,64,2.));c=run(*args,.04,.08,84,(60,84,2.));d=run(*args,.04,.08,32,None);e=run(*args,.04,.08,64,(44,64,2.),True)
  f=run(*args,.04,.08,100,None);h=run(*args,.04,.08,120,None);g=run(*args,.02,.04,120,None);print("open compare",N,"radius",max(abs(f[0]-h[0])),"mesh",max(abs(h[0]-g[0])),g[0][-1],"sponge difference",max(abs(b[0]-g[0])),flush=True);assert max(abs(f[0]-h[0]))<1e-6 and max(abs(h[0]-g[0]))<.003 and max(abs(e[0]-1))<1e-4 and g[0][-1]<.95
  print('compare',N,'mesh',max(abs(a[0]-b[0])),'radius',max(abs(a[0]-c[0])),'clamp',e[0][-1],'release',b[0][-1],'reflect',d[0][-1],flush=True)
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE
Convergent finite-observation local release is demonstrated, but no credible continuum lifetime extraction from the earlier sponge or complex matching. Independent audit should compare energy flux across separated apertures, test a larger background or exact retarded exterior, and only then extract poles or threshold tails. Do not repeat constrained source-null scans. Next lane step: independently excite nonradial symmetry representations (derive the full angular Hessian first; do not invent it from the radial reduction) or compare compact local excitation in distinct independently solved backgrounds against this prepared extended mode. No notification warranted: standard wave energy transport and model-specific rejection, not decisive falsification of fundamental RH physics. Investigator selected geometry, constitutive laws, boundary and preparation; no lab or CI replay, no complete prior transcripts. Previous research and schedules unchanged.
