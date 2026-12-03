# P-G51 — 2026-12-03 — homogeneous subgap modes: the missing open-channel traction

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact matched-boundary test; finite, nonexhaustive numerical screen only. P1/G1 OPEN. Manager M51 board e51ab7890dbf36954d3b71e03f9aacc68937eede explicitly assigns this lane the homogeneous mixed-mode condition, not a repeat of PG50 forced source null. PG50 is the last section of PRIME_GEOMETRY.md blob c633efb86fb11afc81cf054021b7eac90838d17e; manager accepted coercivity and rank-one compliance identity. PG49 commit 64ad86110580c374218976c74bc52e33987d8071 supplies native radial Hessian and vacuum matching. Read AGENTS.md, continuity 61459cfddab270c187cf628ed60b84749d290a0c, research state 88bfe9fecd3daee28fe05b3fb4220c3910a716cf, log b8574ef0cd1f4e5d81b46b662138be12818be99e, protocol ca67d897 and PCT49 (separate discrete ring gcd mechanism). Current user-supplied recovered arithmetic geometry and prior conversation summaries retained; full 23 Nov–1 Dec transcripts and prior raw receipts not independently recovered. No changes to Cathedral gates, old queue, workflows, board or schedules. This separate owned auxiliary note avoids rewriting the nearly 689 kB geometry ledger.

## Exact criterion (matched model, not full infinite-domain texture)

Use PG49 dimensionless x=log r, scalar gap 1, common velocity c, physical frequency omega*c/ell, scalar stiffness e=exp(-2a). A real radial tangent g and scalar h obey symmetric linear variational stiffness K and positive inertia M. Assume an exactly vacuum exterior from R onward for this theorem. At 0<omega<1 the tangent exterior is an angular N massless cylindrical wave; any nonzero homogeneous combination of J_N,Y_N is not square integrable with radial mass r dr. Thus a finite-energy time-harmonic mode must vanish identically outside in the open channel. In contrast the scalar is proportional to K_0(q r/R), q=R sqrt(1-l), l=omega². Its boundary derivative in x is Z_a(l) h(R), Z_a=-q K_1(q)/K_0(q). The full interface requires both g(R)=0 and open traction zero. On the constrained interior space g(R)=0 impose scalar Robin via
A(l)=K_c-l M_c-Z_a(l) e_h e_h^T.
For constrained solution u, extend to U by inserting zero at open boundary b. Define tau=(K-l M)U at b. A(l)u=0 AND tau=0 is necessary and sufficient for the matched-model homogeneous bound state, since scalar traction is already matched. In a continuous weak formulation tau is the omitted boundary functional, including mixed-gradient terms. In FE this is an exact algebraic condition. For any fixed l, if the constrained kernel has dimension d, its radiation-free subspace has dimension d-rank(tau restricted to kernel); rank at most one. In particular a simple constrained eigenvalue with nonzero tau is NOT a BIC, even though the open displacement vanishes. For dimension >=2 at a common l at least d-1 independent dark modes exist under these single-channel assumptions. No assertion of such degeneracy in the native system.

Monotonicity: for fixed h(R)=1, -Z_a(l) is the minimum exterior integral of |h_x|²+(1-l)r²|h|² over x>=log R; integrate its decaying solution by parts. The minimum is nonincreasing in l (strictly decreasing by testing at the earlier minimizer), derivative -integral r²|h_l|² dx where differentiable. Hence A(l2)-A(l1) <= -(l2-l1)M_c for l2>l1, in the form sense. A constrained eigenvalue branch can cross zero at most once when tracked by ordered eigenvalues of A(l); this does NOT make the traction zero nor guarantee degeneracy. Scalar-only subgap state impossible for native PG50 positive scalar form K_h>=M_h. A modified, decoupled scalar attractive well is a positive control outside that premise. Energy is conserved by the full real symmetric quadratic Lagrangian when its complete exterior is included; the spectral calculation does not integrate nonlinear trajectories or separately measure time-domain conservation. For real outgoing driven modes PG50 flux is positive unless the outgoing amplitude vanishes; this eigenmode test instead imposes zero source and checks the missing equation.

## Local executed experiment (Python 3, NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

Five native background/perturbation cases, each at R=12,24 and refinement dx=.04,.02 at R=24, total 15 assemblies. Winding 1,2,4 (including composite 4), positive scalar restoring power-law control eta=.15 at N=2, and seeded random regulator/positive restoring control N=3, lambda=1.1656714387507865, eta=.1664171684859067. The latter two change the quadratic scalar Hessian about the stationary background, not the stationary equations. The background is solved on [-9,log128] with PG49 boundary conditions. Vacuum matching at R is approximate for those profiles. Select constrained eigenvalues near sigma=-.03, start from l=0 Robin values in (.003,.64), iterate nearest generalized eigenvalue to fixed point. This is not a certified exhaustive root count: the seed cutoff, mode tracking, and possibility of missed roots/near degeneracy are explicit limitations. Report frequencies in normalized units. Mass-normalize interior eigenvectors (not total exterior mass); residual norm below is for the constrained equations. Independently compare FE omitted-row traction with one-sided g_x, an approximate vacuum expression (not identical to native traction).

69 sampled native roots (including repeat/refinement evaluations), maximum normalized constrained residual 6.419291498573786e-12, minimum absolute omitted traction .01923993527388399, maximum relative difference from one-sided derivative .0348270791235931. All final assertions passed. No sampled candidate was a dark homogeneous mode. The smallest traction occurs N=4,R=24,dx=.02, omega=.089983; it is not evidence of an arithmetic law. Largest sampled scalar interior mass fraction .05582355295723625. At N=2 baseline, R=12 frequencies .180470,.496789,.779789; R=24 refined .140575,.238946,.379713,.517260,.652731,.786558. Thus discrete cavity spectra depend strongly on aperture. Positive control uses flat decoupled vacuum with scalar Hessian term -1.2 r² exp(-(r/2)²) (deliberately alters constitutive gap locally), yielding a scalar-only mode at .7949782379159951 (R12) and .7949605154704124 (R24 refined), absolute omitted traction 7.248204115159767e-16 and 1.120256919697238e-15, scalar mass fraction 1 to numerical accuracy. This control detects a genuine symmetry-separated candidate in the finite matched model, not proof of exact infinite-domain mode in an arbitrary potential tail. The well has been chosen for discrimination, not fitted to a zeta ordinate. No arithmetic input, no claim of novel physical law. No full-PDE eigenmode or general absence theorem, no nonlinear or laboratory validation, no independent replay. Initial attempt to launch streaming container execution failed before file creation; final ordinary local command succeeded. Numerical certificate below is the final executed script.

## Reproduction

```python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,kve
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def background(N,lam):
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 z=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*z));y=np.array([f,-N*np.sin(f),.7*expit(-2*z),-1.4*expit(2*z)*expit(-2*z)])
 s=solve_bvp(fun,bc,x,y,tol=1e-8,max_nodes=30000);assert s.success;return s

def matrices(sol,N,lam,R,dx,kind,eta):
 x=np.r_[np.linspace(-9,np.log(4),int(np.ceil((np.log(4)+9)/dx))+1),np.log(np.linspace(4,R,int(np.ceil((R-4)/(3*dx)))+1)[1:])];n=len(x);d=np.diff(x);ids=np.array([2*np.arange(n-1),2*np.arange(n-1)+1,2*np.arange(1,n),2*np.arange(1,n)+1]).T
 ke=np.zeros((n-1,4,4));me=np.zeros_like(ke)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;r=np.exp(xx);f,v,a,b=sol.sol(xx) if sol is not None else np.zeros((4,len(xx)));e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
  H=np.zeros_like(ke);H[:,0,0]=N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v;H[:,1,1]=e+k*s*s;H[:,2,2]=r*r+2*e*(v*v+N*N*s*s);H[:,3,3]=1
  H[:,0,1]=H[:,1,0]=2*k*s*c*v;H[:,1,2]=H[:,2,1]=-2*e*v;H[:,0,2]=H[:,2,0]=-2*e*N*N*s*c
  H[:,2,2]+=eta*r*r*(np.exp(-(r/2)**2) if kind=='gaussian' else (1+(r/2)**2)**-2)
  W=np.zeros_like(H);W[:,0,0]=r*r*e+lam*N*N*s*s;W[:,2,2]=r*r
  L=np.broadcast_to(np.array([[1-t,0,t,0],[-1,0,1,0],[0,1-t,0,t],[0,-1,0,1]]),(n-1,4,4)).copy();L[:,1,:]/=d[:,None];L[:,3,:]/=d[:,None]
  for target,S in [(ke,H),(me,W)]:target+=d[:,None,None]/2*(L.transpose(0,2,1)@S@L)
 ii=np.repeat(ids,4,axis=1).ravel();jj=np.tile(ids,(1,4)).ravel()
 def mat(A):return coo_matrix((A.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:,1:]
 return x,mat(ke),mat(me)

def roots(x,K,M,R):
 b=K.shape[0]-2;keep=np.delete(np.arange(K.shape[0]),b);Kc=K[keep,:][:,keep];Mc=M[keep,:][:,keep];m=Kc.shape[0];end=np.zeros(m);end[-1]=1
 def spectrum(l):
  q=R*np.sqrt(1-l);Z=-q*kve(1,q)/kve(0,q);A=Kc-diags(Z*end,format='csc');vals,V=eigsh(A,k=14,M=Mc,sigma=-.03,which='LM',tol=2e-10,v0=np.linspace(1.,2.,m));order=np.argsort(vals);return vals[order],V[:,order],A
 vals,_,_=spectrum(0.);out=[]
 for initial in vals[(vals>.003)&(vals<.64)]:
  l=initial
  for i in range(15):
   vv,V,A=spectrum(l);j=np.argmin(abs(vv-l));new=vv[j];u=V[:,j]
   if abs(new-l)<1e-11:break
   l=new
  else:raise RuntimeError(('fixed point',initial,l))
  res=np.linalg.norm(A@u-l*(Mc@u))/max(1,np.linalg.norm(A@u),np.linalg.norm(l*(Mc@u)));full=np.zeros(K.shape[0]);full[keep]=u;traction=float((K@full-l*(M@full))[b]);derivative=-full[b-2]/(x[-1]-x[-2]);g=full[1::2];h=full[::2];gm=float(g@(M[1::2,:][:,1::2]@g));hm=float(h@(M[::2,:][:,::2]@h));assert res<1e-7 and abs(gm+hm-1)<1e-7
  out.append([np.sqrt(l),abs(traction),abs(derivative),gm,hm,res])
 return np.array(out)

def main():
 rng=np.random.default_rng(511203);cases=[(1,1.,'gaussian',0.),(2,1.,'gaussian',0.),(4,1.,'gaussian',0.),(2,1.,'power',.15),(3,float(rng.uniform(.8,1.2)),'power',float(rng.uniform(.05,.2)))];nroot=0;maxres=0;mind=1e9;maxder=0
 for N,lam,kind,eta in cases:
  sol=background(N,lam)
  for R,dx in [(12,.04),(24,.04),(24,.02)]:
   x,K,M=matrices(sol,N,lam,R,dx,kind,eta);rows=roots(x,K,M,R);nroot+=len(rows);maxres=max(maxres,rows[:,-1].max());mind=min(mind,rows[:,1].min());maxder=max(maxder,np.max(abs(rows[:,1]-rows[:,2])/np.maximum(1e-14,rows[:,1])));print('native',N,lam,kind,eta,R,dx,len(rows),'min traction',rows[:,1].min(),'max scalar',rows[:,4].max(),'rows',rows.tolist(),flush=True)
 for R,dx in [(12,.04),(24,.02)]:
  x,K,M=matrices(None,2,0,R,dx,'gaussian',-1.2);rows=roots(x,K,M,R);print('well',R,dx,rows.tolist(),flush=True);assert np.any((rows[:,1]<1e-8)&(rows[:,4]>.999999))
 print('summary',nroot,maxres,mind,maxder,flush=True);assert mind>1e-6
if __name__=='__main__':main()
```

Physical discriminator: with an independently calibrated reciprocal two-field wave medium, measure free ringdown after switching off the preparation, and both displacement AND generalized traction at the interface, with scalar channel below its independently measured gap. A cavity displacement node with nonzero traction requires a constraint force; removing that force generally radiates. Compare aperture changes, material perturbation and a symmetry-decoupled attractive scalar well control. A truly dark free mode must satisfy both interface conditions and survive an aperture check; nonzero open traction is disqualifying within this model. Exact model identities do not prove a fundamental physical interpretation of RH. Manager handoff: audit monotone scalar exterior form, rank of omitted trace on constrained eigenspace, and distinction between finite root sampling and global exclusion. Next, do not repeat radial cavity sweeps: test nonradial symmetry representations of the native texture for a genuinely closed sector with no open-channel counterpart, or prove that the massless channel supplies every symmetry type. This scoped result is not substantial enough for a notification.
