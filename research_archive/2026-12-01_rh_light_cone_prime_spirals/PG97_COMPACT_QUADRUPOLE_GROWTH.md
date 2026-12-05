# P-G97 — Compact quadrupole release: signed energy escape versus unstable deformation

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite linearized model and exact discrete identities; P1/G1 OPEN. Internal manager handoff only.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; latest CI summary 83336a8b (run 47556503608, 19:15:02 UTC; all physical gates open; predates this run); BOARD a3d5884a, M97. PG96 source read at ed49dff1c05c7d749f2babd83ccd5b8fcf6c4487 (blob 91e9df5e5cae2ab2f9c9cc37b0110a6957791616); includes PG46 action and explicit Q/M angular Hessian. PG95 optimized radial retention is preparation dependent; PG96 negative m2 stiffness direction, no time-domain growth. This run follows PG96 next step; M97 asks mixed-mode free ringdown. No Cathedral gate/queue/registry, old files or schedules changed. Separate project AGENTS path returned 404; incomplete historical transcript and archive retrieval, no novelty priority claim.

## Exact physical discriminator
Use PG96 angular Hessian, N=3, dimensionless time tau=ct/ell. The autonomous linearized equation M u''+K u=0 is not an autonomous nonlinear field integration. M positive definite; K symmetric but may be indefinite. For any symmetric nodal selector P (here diagonal, r<40), define signed local quadratic energy I=1/2(v^T P M v+u^T P K u). Differentiate and cancel P(Ma+Ku)=0 to obtain I'=1/2 v^T([M,P]a+[K,P]u), a=v'. The outward signed energy flux is its negative, supported on matrix cross-boundary entries. This row-split energy is not positive and is not the full nonlinear field energy. Midpoint update with a=(v_new-v_old)/dt and midpoints in flux obeys the identity exactly by polarization; ledger accuracy is a consistency test, not independent continuum validation. Total quadratic energy is conserved even when displacement grows. The physical amplitude observable is M norm, local proxy sqrt(max(0,u^T P M u)); latter is not strictly a positive spatial norm for arbitrary vectors due to cross terms.

New general implication: for zero initial velocity, spectral theorem gives ||u(t)||_M² >= ||u(0)||_M² - t² u(0)^T K u(0) because cos²(sqrt(L)t)>=1-Lt² for L>=0 (sin² x<=x²), and cosh²(sqrt(-L)t)>=1-Lt² for L<0. Thus a negative initial Rayleigh direction forces norm growth without isolated eigenmode preparation, in any finite conservative second-order system; no claim of literature novelty. More generally a normalized negative mode w gives exact coefficient w^T M u(t)=a0 cosh(sqrt(-L)t), and under midpoint the rate is 2 atanh(dt sqrt(-L)/2)/dt when dt sqrt(-L)<2. Zero velocity compact pulse p(x)=max(0,1-((x-log3)/log3)^2)^4 in g only, support 1<r<9, independent of eigenvectors, M-normalized. Its initial quadratic energy is positive, so the Rayleigh bound does not predict its growth; its independently measured nonzero unstable projection does. Physical measurement: release small m2 deformation in fixed texture, measure angular displacement and radial flux separately; compare m1,m3 and coupling 1.4 and scalar pin controls. Linear approximation only while actual amplitude small; normalized factors can be rescaled by arbitrarily small initial perturbation within this linear model.

## Executed numerical receipt
Local Python/NumPy/SciPy container, OPENBLAS_NUM_THREADS=1. Reused PG96 BVP and 2-point quadrature FE Hessian. Outer walls R=192,256; background BVP on [inner-1,log(2R)], inner log radius -8,-10. Fixed wall lies beyond pulse support plus observation time (tau=160) for unit-speed exterior continuum; implicit discretization is not exactly causal, so check radius and mesh numerically rather than assert exact nonreflection. 12 BVP/eigensolver/time integrations (9 initial and 3 refinement). All individual eigensolver and ledger assertions passed. Initial aggregate 4% coarse/refined norm check failed (148.526 vs 159.013 at tau160, relative discrepancy 6.60%); not suppressed. Reran on .00625/.05 and .003125/.025 (dx/dt), preserving original 4% refinement tolerance, which passed (0.425% discrepancy). Fine domain variation 0.0000194% in total norm at tau160. Changing inner -8 to -10 at coarse fixed dx gave 148.526 to 148.523. Max eigen residual 9.90e-13, signed total/local ledger errors 2.42e-9 normalized by E0, negative-mode projection relative error 1.43e-10; all floating point. No CI run for this note. Sampled low positive eigenvalues do not certify full stability; control finite trajectories have no comparable growth in this window.

Summary (lambda,m,pin,R,dx,dt,inner; lowest sampled L; M norm at 160; signed cumulative outward flux/E0 at 160):
- .7,2,none,192,.025,.2,-8: -.0014789641; 148.52645; .62986
- .7,2,none,256,.025,.2,-8: -.0014788828; 148.50011; .18108
- .7,2,none,192,.0125,.1,-10: -.0015109530; 159.01347; .96011
- .7,2,none,192,.025,.2,-10: -.0014789519; 148.52255; .64163
- .7,1,none,192,.025,.2,-8: .0000917839; .56523; .67119
- .7,3,none,192,.025,.2,-8: .0001680592; .70601; .54737
- 1.4,2,none,192,.025,.2,-8: .0000558162; .71628; .46272
- .7,2,power,192,.025,.2,-8: -.0014353615; 135.12686; .62648
- .7,2,random,192,.025,.2,-8: -.0014337427; 134.64215; .62610
- .7,2,none,192,.00625,.05,-10: -.0015189977; 161.74631; .98819
- .7,2,none,256,.00625,.05,-10: -.0015189982; 161.74628; .98993
- .7,2,none,192,.003125,.025,-10: -.0015210102; 162.43613; .99493

Finest M norm at tau40/80/120/160 = 1.665396 / 7.207364 / 34.140497 / 162.436132; absolute initial negative projection .6334344, final 162.435216, rate .03900013 c/ell. Signed local residual fractions .567962/.006287/.000555/.005071. Local amplitude proxy at 160 is 160.910736. Thus large growth coexists with almost all initial *signed perturbation energy* transferred across r40, due to cancellation between positive kinetic and negative stiffness energy; cannot interpret it as 99.5% loss of physical total nonlinear energy. Coarse flux badly underresolved and radius-sensitive (.63 vs .18); fine flux difference between R192/256 .00174; finer mesh shift .00674, so not fully converged. Positive power/random scalar pin controls preserve instability on sampled mesh but were not independently refined. Investigator-selected material coupling, winding, pulse, windows; no arithmetic inputs, no prime or zeta emergence, no independent audit/lab test, no nonlinear saturation or full-plane spectral theorem. The exact matrix identity and projection are not independent of assembly; simulation is an extension of PG96, not a new fundamental discovery.

## Replay
The following consolidates the two executed local scripts; initial failing aggregate assertion is explicitly represented as a receipt (not a success), then the original tolerance applied to refined grids. PG96 code reused verbatim except for extended BVP/grid, pinning and imports.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,splu
def background(N,lam,inner,R):
 x=np.linspace(inner-1,np.log(2*R),1300)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol
def form(N,lam,x,bg,m,Y):
 f,v,a,b=bg;s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);r2=np.exp(2*x);g,gx,j,jx,h,hx=Y;d=jx-v*c/s*j;z=N*s*gx+m*v*j
 Q=e*(gx*gx+m*m*g*g+d*d+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))
 Q+=hx*hx+(m*m+r2)*h*h+lam/r2*(z*z+2*N*v*m*s*(gx*j+g*d)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
 M=(r2*e+lam*N*N*s*s)*g*g+(r2*e+lam*v*v)*j*j+r2*h*h
 return Q,M
def assemble(sol,N,lam,m,R,dx,inner,pin):
 x=np.linspace(inner,np.log(R),int(np.ceil((np.log(R)-inner)/dx))+1);n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy()
 rng=np.random.default_rng(961205);aa,bb=rng.uniform(-.25,.25,2)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;bg=sol.sol(xx);L=np.zeros((6,6,n-1))
  for k in range(3):
   L[2*k,k]=1-t;L[2*k,k+3]=t;L[2*k+1,k]=-1/d;L[2*k+1,k+3]=1/d
  pp=.12*np.exp(2*xx)*(1+(np.exp(xx)/2)**2)**-2
  if pin=='random':pp*=np.exp(aa*np.sin(xx)+bb*np.cos(2*xx))
  if pin=='none':pp*=0
  def ff(Y):
   q,mass=form(N,lam,xx,bg,m,Y);return q+pp*Y[4]**2,mass
  q=[];mass=[]
  for k in range(6):
   a,b=ff(L[:,k]);q.append(a);mass.append(b);K[:,k,k]+=d*a/2;M[:,k,k]+=d*b/2
  for i in range(6):
   for j in range(i):
    a,b=ff(L[:,i]+L[:,j]);K[:,i,j]+=d*(a-q[i]-q[j])/4;M[:,i,j]+=d*(b-mass[i]-mass[j])/4;K[:,j,i]=K[:,i,j];M[:,j,i]=M[:,i,j]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[3:-3,3:-3]
 return x,mat(K),mat(M)

def run(lam,m,R,dx,inner,dt,pin='none',T=160):
 sol=background(3,lam,inner,R);x,K,M=assemble(sol,3,lam,m,R,dx,inner,pin)
 z=(x[1:-1]-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4
 u=np.column_stack((p,np.zeros_like(p),np.zeros_like(p))).ravel();u/=np.sqrt(u@(M@u));v=np.zeros_like(u)
 ev,V=eigsh(K,k=4,M=M,sigma=-.003,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));w=V[:,0];L=ev[0];mw=M@w
 res=np.linalg.norm(K@w-L*mw)/(np.linalg.norm(mw)+1e-30);assert res<1e-6
 a0=mw@u
 A=splu(M+dt*dt/4*K);B=M-dt*dt/4*K
 mask=np.repeat(np.exp(x[1:-1])<40,3).astype(float);P=diags(mask,format='csc');CM=M@P-P@M;CK=K@P-P@K
 def energy(u,v,local=False):
  return .5*(v@((mask if local else 1)*(M@v))+u@((mask if local else 1)*(K@u)))
 E0=energy(u,v);I0=energy(u,v,True);flux=0.;maxE=maxI=maxA=0.;maxnorm=0.;at={}
 for k in range(round(T/dt)):
  vn=A.solve(B@v-dt*(K@u));vm=(vn+v)/2;un=u+dt*vm;um=(u+un)/2;acc=(vn-v)/dt
  flux-=dt*.5*vm@(CM@acc+CK@um)
  u,v=un,vn;t=(k+1)*dt
  if (k+1)%round(10/dt)==0:
   norm=np.sqrt(u@(M@u));maxnorm=max(maxnorm,norm)
   maxE=max(maxE,abs(energy(u,v)-E0)/abs(E0));maxI=max(maxI,abs(energy(u,v,True)+flux-I0)/abs(E0))
   if L<0:
    s=np.sqrt(-L);rate=2*np.arctanh(dt*s/2)/dt;pred=a0*np.cosh(rate*t)
    maxA=max(maxA,abs(mw@u-pred)/max(abs(pred),1e-12))
   at[round(t)]=(norm,mw@u,energy(u,v,True)/E0,flux/E0,np.sqrt(max(0,u@(mask*(M@u)))))
 assert maxE<2e-6 and maxI<2e-6 and maxA<2e-5,(maxE,maxI,maxA)
 print('CASE',lam,m,R,dx,inner,dt,pin,'eig',L,'overlap',a0,'res',res,'ledger',maxE,maxI,'projection error',maxA,'E0',E0,'samples',{t:at[t] for t in [40,80,120,160]},flush=True)
 return L,a0,at,maxE,maxI,maxA

if __name__=='__main__':
 cases=[(.7,2,192,.025,-8,.2,'none'),(.7,2,256,.025,-8,.2,'none'),(.7,2,192,.0125,-10,.1,'none'),(.7,2,192,.025,-10,.2,'none'),(.7,1,192,.025,-8,.2,'none'),(.7,3,192,.025,-8,.2,'none'),(1.4,2,192,.025,-8,.2,'none'),(.7,2,192,.025,-8,.2,'power'),(.7,2,192,.025,-8,.2,'random')]
 results=[run(*c) for c in cases]
 for r in results[:4]:assert r[0]<-.001 and r[2][160][0]>3
 assert abs(results[0][2][160][0]/results[1][2][160][0]-1)<.01
 # Initial 4% coarse/refined comparison FAILED, as recorded. Do not hide it:
 assert abs(results[0][2][160][0]/results[2][2][160][0]-1)>.04
 r=run(.7,2,192,.00625,-10,.05)
 s=run(.7,2,256,.00625,-10,.05)
 t=run(.7,2,192,.003125,-10,.025)
 assert abs(r[2][160][0]/s[2][160][0]-1)<.01
 assert abs(r[2][160][0]/t[2][160][0]-1)<.04
 print('REFINED GROWTH ASSERTIONS PASSED')

~~~

## Manager handoff / RESUME HERE
Accept model-specific compact-pulse growth and the signed energy ledger only. This rules out inference of linear stability from either radial retention or positive initial perturbation energy and outward signed flux. No universal RH inference. Next independently derive nonlinear saturation/shape splitting or test the homogeneous model's nonradial outgoing traction with a genuinely positive physical energy observable; do not repeat source optimization. A nonlinear field solver in Cartesian coordinates would avoid the singular polar chart near the origin; compare infinitesimal perturbations to current growth rate and verify total full action energy with explicit boundary convergence. No user notification warranted: scoped confirmation of prior instability, not a new fundamental law or broad falsification.
