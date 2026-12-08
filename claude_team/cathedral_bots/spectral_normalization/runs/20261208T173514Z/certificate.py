#!/usr/bin/env python3
"""Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT.
ROOT contains native research_archive; prior.py is exact 153301Z certificate.
Conditional momentum-triad and closed-history current experiment; no fit.
"""
from pathlib import Path
exec(compile(Path(__file__).with_name('prior.py').read_text().split('for kap in [0.,1/200]:')[0], 'prior.py','exec'))
from scipy.stats import qmc,norm
# Order-two modes b,c,a=b+c modulo reciprocal lattice.
bmode=np.array([0,1,0,0]);cmode=np.array([3,0,1,0]);assert np.array_equal((bmode+cmode)%shape,mode)
G=np.array([np.zeros(4,int),bmode,cmode,mode]);K=2*np.pi*G/shape
perms=np.array([np.ravel_multi_index(((ids+t)%shape).T,shape) for t in G]).T
reps=np.where(np.arange(V)==perms.min(1))[0];orbit=perms[reps];assert orbit.shape==(12,4) and len(np.unique(orbit))==V
char=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])
assert np.array_equal(char@char.T,4*np.eye(4))
N=[null_space((1-np.rint(np.cos(D@kk)))[None,:]) for kk in K[1:]]
assert all(x.shape==(11,10) for x in N)
# kappa=.005 sibling stable-saddle control, zero is unscaled control. Neither derived.
for kap in [1/200,0.]:
 _,jj=np.unique(np.round(mu*kap*kap,12),return_inverse=True);w=np.bincount(jj);m=np.bincount(jj,weights=mu*kap*kap)/w
 phase=[(q,c,np.exp(1j*(base[orbit]+q*Astar))) for q,c in pairs]
 def act(a,b,c):
  cfg=char@np.stack([np.zeros(11),b,c,a]);out=0.
  for q,mult,z in phase:
   coef=char@np.exp(1j*q*cfg)/4
   H=np.zeros((len(reps),4,4,4,4),complex)
   for rr in range(4):
    for ss in range(4):H[:,rr,:,ss,:]=np.einsum('pj,j,jab->pab',z[:,ss],coef[rr^ss],P)
   H=H.reshape(-1,16,16);H=H+H.conj().transpose(0,2,1)+np.kron(np.eye(4),(3*r+1-M)*g5)
   ev=np.linalg.eigvalsh(H)**2;out-=.5*mult*np.sum(np.log(ev[:,:,None]+m)*w)
  return out
 zero=np.zeros(11);s0=act(zero,zero,zero)
 # Independently compare with direct real-space operator, every charge.
 f=rng.normal(size=(3,11))*.1;profile=np.cos(ids@K[1:].T)@f;direct=0.
 for q,c in pairs:
  h=np.kron(np.eye(V),(3*r+1-M)*g5).astype(complex)
  for l,site in enumerate(ids):
   for j,dd in enumerate(D):
    rawsite=site+dd;tgt=np.ravel_multi_index(tuple(rawsite%shape),shape);ap=(-1.)**(rawsite[0]//shape[0]);t=ap*np.exp(1j*q*(Astar[j]+profile[l,j]))*P[j];h[4*l:4*l+4,4*tgt:4*tgt+4]+=t;h[4*tgt:4*tgt+4,4*l:4*l+4]+=t.conj().T
  ev=np.linalg.eigvalsh(h)**2;direct-=.5*c*np.sum(np.log(ev[:,None]+m)*w)
 err=abs(direct-act(f[2],f[0],f[1]));assert err<1e-6;print('kap',kap,'fold/direct',err,flush=True)
 Hs=[];e=2e-4;eye=np.eye(10)
 for ind in (0,1):
  def one(x):
   args=[zero.copy() for _ in range(3)];args[ind+1]=N[ind]@x;return act(*args)-s0
  H=np.zeros((10,10))
  for i in range(10):
   H[i,i]=(one(e*eye[i])+one(-e*eye[i]))/e**2
   for j in range(i):H[i,j]=H[j,i]=sum(s*t*one(e*(s*eye[i]+t*eye[j])) for s,t in product([-1,1],repeat=2))/(4*e**2)
  eig,U=np.linalg.eigh(H);print('nuisance',ind,'eigenvalues',eig,flush=True);assert eig.min()>0;Hs.append((N[ind]@U)/np.sqrt(eig))
 # Restricted exact-action Gibbs integral, radius 7 fixed in nuisance coordinates.
 dx=2e-4;aa=dx*u;Haa=(act(aa,zero,zero)+act(-aa,zero,zero)-2*s0)/dx**2
 print('bare source curvature',Haa,flush=True)
 for power,seed in [(7,77),(8,81)]:
  X=norm.ppf(qmc.Sobol(20,scramble=True,seed=seed).random_base2(power));R2=(X*X).sum(1);X=X[R2<49];R2=R2[R2<49];b=X[:,:10]@Hs[0].T;c=X[:,10:]@Hs[1].T
  S=np.array([act(zero,v,w)-s0 for v,w in zip(b,c)]);Sp=np.array([act(aa,v,w)-s0 for v,w in zip(b,c)]);Sm=np.array([act(-aa,v,w)-s0 for v,w in zip(b,c)]);lw=-S+R2/2;prob=np.exp(lw-logsumexp(lw));J=(Sp-Sm)/(2*dx);Daa=(Sp+Sm-2*S)/dx**2
  mean=prob@J;var=prob@(J*J);dia=prob@Daa;fd=(-2*logsumexp(np.r_[-Sp+R2/2,-Sm+R2/2])+2*np.log(2)+2*logsumexp(lw))/dx**2
  ctrl=max(abs(act(aa,v,zero)-act(-aa,v,zero))/(2*dx) for v in b[:8]);ctrl=max(ctrl,max(abs(act(aa,zero,w)-act(-aa,zero,w))/(2*dx) for w in c[:8]));assert ctrl<1e-4
  print('triad',power,'n',len(X),'ESS',1/(prob@prob),'Jmean',mean,'Jrange',J.min(),J.max(),'dia',dia,'cov',var,'screened',dia-var,'FD',fd,'single-mode ctrl',ctrl,flush=True)
  assert abs(fd-dia+var)<.001*abs(dia-var)
 # Charge-one rectangle in the joint local chart: two complementary temporal hops,
 # separated by the native spatial x link. Use exact signed link path in each mode.
 paths=[]
 for i0 in np.where(u)[0]:
  j0=lookup[tuple(np.r_[1,-1-D[i0,1:]])];x=np.zeros(4,int);y=x+D[i0]+D[j0];ex=D[0]
  edges=[(x,i0,1),(x+D[i0],j0,1),(y,0,1),(x+ex+D[i0],j0,-1),(x+ex,i0,-1),(x,0,-1)]
  co=np.zeros((3,11))
  for loc,link,sg in edges:co[:,link]+=sg*np.rint(np.cos(K[1:]@loc))
  paths.append(np.r_[co[2]@u/np.sqrt(Haa),co[0]@Hs[0],co[1]@Hs[1]])
 paths=np.array(paths);assert np.allclose(paths[:,0]*np.sqrt(Haa),4.)
 for power,seed in [(7,23),(8,24)]:
  X=norm.ppf(qmc.Sobol(21,scramble=True,seed=seed).random_base2(power));R2=(X*X).sum(1);X=X[R2<49];R2=R2[R2<49]
  en=np.array([act(x[0]*u/np.sqrt(Haa),x[1:11]@Hs[0].T,x[11:]@Hs[1].T)-s0 for x in X]);lw=-en+R2/2;pr=np.exp(lw-logsumexp(lw));loss=pr@(2*np.sin(X@paths.T/2)**2);gauss=-np.expm1(-np.sum(paths*paths,1)/2)
  print('joint Wilson',power,'ESS',1/(pr@pr),'1-Re W',loss,'Gaussian',gauss,'path coordinate variance',V*(row@u)**2*(pr@(X[:,0]**2)-(pr@X[:,0])**2)/Haa,flush=True)
 # Mixed cubic tensor in Gaussian whitened coordinates, Wick covariance ||T||_F^2.
 for eps in [.25,.125]:
  T=np.empty((10,10))
  for i in range(10):
   for j in range(10):
    v=eps*Hs[0][:,i];vv=eps*Hs[1][:,j];T[i,j]=(act(aa,v,vv)-act(-aa,v,vv))/(2*dx*eps**2)
  print('cubic scale',eps,'Gaussian Wick covariance',np.sum(T*T),'max entry',np.max(abs(T)),flush=True)
# Alternative: normalized closed Q124 histories, characteristic function of return loops.
n=444;i,j=np.array([(i,j) for i,j,b in d['links']]).T;J=np.array([float(d['jfield'][x,y][0])+math.sqrt(5)*float(d['jfield'][x,y][1]) for x,y in zip(i,j)]);E=np.asarray(d['charge']['H'])[d['masks']]
for beta in [3.,0.]:
 a=1/(13*(1+np.exp(beta*(E[j]-E[i]))));b=1/(13*(1+np.exp(beta*(E[i]-E[j]))));diag=np.bincount(i,a,minlength=n)+np.bincount(j,b,minlength=n);weight=np.sqrt(a*b)
 def eig(t,J):
  H=np.diag(1-diag).astype(complex);H[i,j]=weight*np.exp(1j*t*J);H[j,i]=H[i,j].conj();return np.linalg.eigvalsh(H)
 D0=np.diag(1-diag);D0[i,j]=D0[j,i]=weight;L1=np.zeros((n,n),complex);L1[i,j]=1j*weight*J;L1[j,i]=L1[i,j].conj();L2=np.zeros((n,n));L2[i,j]=L2[j,i]=-weight*J*J
 e0,U=np.linalg.eigh(D0);A=np.abs(U.T@L1@U)**2;B=np.diag(U.T@L2@U);ts=[.001,.0005];gradient=rng.normal(size=n);es=[eig(t,J) for t in ts];assert np.max(abs(eig(ts[0],J+gradient[i]-gradient[j])-es[0]))<1e-12
 for ell in [2,4,8,24,48,96]:
  Z=np.sum(e0**ell);values=[2*(1-np.sum(ev**ell)/Z)/t**2/ell for ev,t in zip(es,ts)]
  exact=-(B@(e0**(ell-1))+sum((e0**r)@A@(e0**(ell-2-r)) for r in range(ell-1)))/Z
  print('closed-loop beta',beta,'ticks',ell,'variance/tick',values,'derivative',exact,flush=True);assert exact>-1e-9 and abs(values[1]-exact)<.002*max(1,abs(exact))
  if ell==2:assert max(abs(x) for x in values)<1e-7
print('PASS',flush=True)
