#!/usr/bin/env python3
"""Conditional compact transverse screening in native Q161, no target input.
Run OPENBLAS_NUM_THREADS=1 python certificate.py ROOT (ROOT has research_archive).
"""
import sys,runpy,hashlib,math
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import eigh,null_space
from scipy.optimize import minimize,minimize_scalar
from scipy.special import roots_legendre,logsumexp
root=Path(sys.argv[1]); src=next(root.rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
# Same original operator definitions as sibling gauge_pole. Skip only independent tail test.
raw=src.read_text(); d={'__file__':str(src),'__name__':'__main__'}; exec(compile(raw.split('H0=hw(np.zeros(528))')[0],str(src),'exec'),d)
S=np.asarray(d['S']); axis=d['axis']; eig=np.array([np.linalg.eigh(x)[1][:,1] for x in S]); HR=np.zeros((444,444),complex); HL=HR.copy()
for i,j,_ in d['links']:
 a,b=d['jfield'][i,j]; w=float(a)+math.sqrt(5)*float(b); u=(np.eye(2)+S[i]@S[j])/math.sqrt(2*(1+axis[i]@axis[j])); HR[i,j]=1j*w; HL[i,j]=1j*w*np.vdot(eig[i],u@eig[j]); HR[j,i]=HR[i,j].conjugate(); HL[j,i]=HL[i,j].conjugate()
mu=np.r_[eigh(HR,eigvals_only=True),eigh(HL,eigvals_only=True)]**2
assert len(mu)==888 and sum(mu<1e-12)==196
v=d['v61']; g,g5=v.gamma_matrices(); D=np.asarray(v.DIRECTIONS); r=float(v.R_EXACT); M=float(v.M_EXACT); I=np.eye(4); F=np.array([(g[j+1]-r*I)/2 if j<3 else (g[0]-I)/16 for j in range(11)]); B=F.conj() # unused; backward below
P=g5@F; Q=P.conj().transpose(0,2,1); assert np.max(abs(Q-g5@np.array([(-g[j+1]-r*I)/2 if j<3 else (-g[0]-I)/16 for j in range(11)])))<1e-14
pairs=[(1.,6),(2/3,18),(1/3,18)]
shape=np.array([6,2,2,2]); ids=np.array(list(np.ndindex(*shape))); V=len(ids); p=2*np.pi*(ids+[.5,0,0,0])/shape; base=p@D.T
mode=np.array([3,1,1,0]); k=2*np.pi*mode/shape; signs=np.rint(np.cos(D@k)).astype(int); assert np.max(abs(np.sin(D@k)))<1e-14
idx=np.ravel_multi_index(((ids+mode)%shape).T,shape); ix=np.where(np.arange(V)<idx)[0]; iy=idx[ix]; assert len(ix)==V//2
# Physical static coordinate: k0=(kx+ky+kz)/2, and exact two-step path conservation.
assert k[0]==sum(k[1:])/2
row=np.zeros(11); lookup={tuple(x):i for i,x in enumerate(D)}
for i in range(3,11):
 j=lookup[tuple(np.r_[1,-1-D[i,1:]])]; row[i]+=1/16;row[j]+=signs[i]/16
u=np.rint(8*row).astype(int); assert np.allclose(u/8,row) and row@(1-signs)==0
assert np.count_nonzero(u)==4
print('source hashes',hashlib.sha256(src.read_bytes()).hexdigest(),hashlib.sha256(next(root.rglob('Newton_Cathedral_Full_v61.py')).read_bytes()).hexdigest());print('static k',k,'Wilson row',row,'integer source direction',u,'history sum squares',sum(mu),flush=True)
Astar=np.pi*np.array([.75,.75,.75,-.25,.5,.5,1.25,.5,1.25,1.25,2.]); rng=np.random.default_rng(20261208)
# Each parity-modulated integer direction has compact period 6pi in A, since q_min=1/3.
# h in paired momentum sectors: onsite plus forward hopping at p, reverse at p+k.
# Fourier coefficients of exp(i q [A_j+(-1)^(mode dot x) f_j]): cos(qf), i sin(qf).
# For our operator orientation original forward phase e^{ipD}, backward adjoint.
for kap in [0.,1/200]:
 tag,jj=np.unique(np.round(mu*kap*kap,12),return_inverse=True); w=np.bincount(jj); m=np.bincount(jj,weights=mu*kap*kap)/w
 def obj(A):
  out=0.; grad=np.zeros(11)
  for q,c in pairs:
   t=base+q*A; co=np.cos(t); si=np.sin(t); s=3*r+1-M-r*co[:,:3].sum(1)-co[:,3:].mean(1); T=si[:,3:].mean(1); E=s*s+(si[:,:3]**2).sum(1)+T*T; den=E[:,None]+m
   out-=2*c*np.sum(np.log(den)*w)/V
   de=np.c_[2*s[:,None]*r*si[:,:3]+2*si[:,:3]*co[:,:3],(2*s[:,None]*si[:,3:]+2*T[:,None]*co[:,3:])/8]
   grad-=2*c*q*((1/den)@w)@de/V
  return out,grad
 sols=[]
 for a in [Astar,-Astar,np.zeros(11),*[rng.uniform(-3*np.pi,3*np.pi,11) for _ in range(5)]]:
  z=minimize(lambda a:(obj(a)[0]/1e4,obj(a)[1]/1e4),a,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':400});sols.append((obj(z.x)[0],z.x,np.linalg.norm(obj(z.x)[1])))
 sols.sort(key=lambda x:x[0]); val,A,grad=sols[0]; print('kappa',kap,'uniform candidates',[(float(a),float(g)) for a,_,g in sols],'best A/pi',A/np.pi,flush=True)
 # Batch diagonalization of folded 8x8 spinor blocks.
 phases=[(q,c,np.exp(1j*(base[ix]+q*A)),np.exp(1j*(base[iy]+q*A))) for q,c in pairs]
 def act(f):
  out=0.
  for q,c,x,y in phases:
   co=np.cos(q*f); si=1j*np.sin(q*f)
   def forward(z,t):return np.einsum('pj,j,jab->pab',z,t,P)
   def diag(z):
    t=forward(z,co);return (3*r+1-M)*g5+t+t.conj().transpose(0,2,1)
   a=diag(x); b=diag(y); off=forward(y,si)+forward(x,si).conj().transpose(0,2,1)
   h=np.concatenate([np.concatenate([a,off],axis=2),np.concatenate([off.conj().transpose(0,2,1),b],axis=2)],axis=1)
   ev=np.linalg.eigvalsh(h)**2
   out-=.5*c*np.sum(np.log(np.maximum(ev[:,:,None]+m,1e-300))*w)
  return out
 zero=np.zeros(11); s0=act(zero);assert abs(s0-V*val)<1e-6
 # Independent real-space operator check at one randomly modulated configuration, for all charges.
 f=rng.normal(size=11)*.21; parity=(-1.)**(ids@mode%2) # actually mode parity? k dot coordinate /pi = [1,1,1,0]
 parity=np.rint(np.cos(ids@k)); direct=0.
 for q,c in pairs:
  h=np.kron(np.eye(V),(3*r+1-M)*g5).astype(complex)
  for l,site in enumerate(ids):
   for j,dd in enumerate(D):
    rawsite=site+dd; target=np.ravel_multi_index(tuple(rawsite%shape),shape); ap=(-1.)**(rawsite[0]//shape[0]); t=ap*np.exp(1j*q*(A[j]+parity[l]*f[j]))*P[j]; h[4*l:4*l+4,4*target:4*target+4]+=t;h[4*target:4*target+4,4*l:4*l+4]+=t.conj().T
  ev=np.linalg.eigvalsh(h)**2;direct-=.5*c*np.sum(np.log(np.maximum(ev[:,None]+m,1e-300))*w)
 err=abs(direct-act(f)); print('folded/direct error',err,flush=True); assert err<1e-6
 # Full 10-dimensional transverse Hessian at this k, finite differences in exact action.
 e=2e-4; eye=np.eye(11); Hess=np.empty((11,11));
 for i in range(11):
  Hess[i,i]=(act(e*eye[i])+act(-e*eye[i])-2*s0)/e**2
  for j in range(i):
   Hess[i,j]=Hess[j,i]=(act(e*(eye[i]+eye[j]))+act(-e*(eye[i]+eye[j]))-act(e*(eye[i]-eye[j]))-act(-e*(eye[i]-eye[j])))/(4*e**2)
 N=null_space((1-signs)[None,:]); hh=N.T@Hess@N; es=np.linalg.eigvalsh(hh); print('finite extensive Hessian eigenvalues',es,'ward relative',np.linalg.norm(Hess@(1-signs))/np.linalg.norm(Hess),flush=True)
 if es.min()<=0: print('unstable at chosen mode; no local Gaussian interpretation',flush=True);continue
 # Choose compact dynamical link direction by largest predicted screening, exclude source overlap and gauge component.
 cand=[]
 for t in eye:
  if abs(t@u)>0 or abs(t@(1-signs))>0:continue
  a=u@Hess@u;b=t@Hess@t;c=u@Hess@t;cand.append((c*c/b,t,a,b,c))
 # Include integer differences orthogonal to both: enlarge native link candidates, not target optimized.
 for i,j in product(range(11),repeat=2):
  if i>=j:continue
  for sg in [-1,1]:
   t=eye[i]+sg*eye[j]
   if abs(t@u)>0 or abs(t@(1-signs))>0:continue
   a=u@Hess@u;b=t@Hess@t;c=u@Hess@t
   if b>0:cand.append((c*c/b,t,a,b,c))
 red,t,a,b,c=max(cand,key=lambda x:x[0]);print('candidate compact direction',t,'Haa Hbb Hab',a,b,c,'Gaussian reduction',red,'fraction',red/a,flush=True)
 # Normalized local conditional compact Gibbs chart: integrate over +/- 10 sigma;
 # fixed interval chosen by curvature, check edge weight and local-vs-broad minima. No claim full Haar.
 sig=1/np.sqrt(b); radius=min(10*sig,3*np.pi); coarse=np.linspace(-3*np.pi,3*np.pi,65); vals=np.array([act(x*t)-s0 for x in coarse]);print('compact coarse minimum',vals.min(),'at',coarse[vals.argmin()],'local radius',radius,'edge costs',act(radius*t)-s0,act(-radius*t)-s0,flush=True)
 def integr(n,dx):
  nodes,weights=roots_legendre(n); bs=nodes*radius; weights=weights*radius; energies=np.array([act(y*t)-s0 for y in bs]); lw=np.log(weights)-energies; norm=logsumexp(lw); pr=np.exp(lw-norm)
  plus=np.array([act(dx*u+y*t)-s0 for y in bs]); minus=np.array([act(-dx*u+y*t)-s0 for y in bs]); J=(plus-minus)/(2*dx); dia=(plus+minus-2*energies)/dx**2; cov=pr@(J*J)-(pr@J)**2; diam=pr@dia; curvature=diam-cov
  fd=(-logsumexp(np.log(weights)-plus)-logsumexp(np.log(weights)-minus)+2*norm)/dx**2
  return dict(n=n,dx=dx,meanJ=pr@J,diam=diam,cov=cov,curvature=curvature,fd=fd,var_b=pr@(bs*bs)-(pr@bs)**2)
 for n,dx in [(32,2e-4),(64,1e-4)]:
  res=integr(n,dx);print('conditional connected response',res,'relative covariance vs Gaussian',res['cov']/red if red>0 else None,flush=True);assert abs(res['fd']-res['curvature'])<max(2.,.001*abs(res['curvature']))
 # Second construction: Gaussian full physical transverse response (all native link modes at chosen k),
 # compare two-mode screened response to exact full linear Schur. No continuum inference.
 # Physical source j=row, normalized Fourier coordinate with extensive Hessian /V.
 pot=V*row@N@np.linalg.solve(hh,N.T@row); two=V*(row@u)**2/(a-red); fixed=V*(row@u)**2/a
 print('charge-one path correlator Gaussian fixed/two/full',fixed,two,pot,'two/full',two/pot,'finite k^2 C',float((k[1:]@k[1:])*pot),flush=True)
 assert pot+1e-8>=two>=fixed-1e-8
 # Independent nonlinear Wilson loop calculation: rectangle formed by two-step paths
 # at x and x+e_x, joined at both ends by spatial e_x links. Their parity is opposite.
 # Restriction to these two coordinates leaves spatial links frozen (t has only temporal entries).
 if np.any(t[:3]): print('skip explicit rectangle: selected direction contains spatial links',flush=True);continue
 paths=[]
 for i in np.where(u)[0]:
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])]; assert u[j]==1 and signs[i]==signs[j]==1
  paths.append(np.array([2*(u[i]+u[j]),2*(t[i]+t[j])]))
 print('charge-one rectangle coefficients',np.array(paths).tolist(),flush=True)
 H2=np.array([[a,c],[c,b]]); H2inv=np.linalg.inv(H2)
 # Joint normalized exact action in local chart. Its width is fixed from the covariance of
 # the quadratic action, not a target. Compare actual closed-loop character to Gaussian.
 ra=8*np.sqrt(H2inv[0,0]);rb=8*np.sqrt(H2inv[1,1]); prev=None
 for n in [20,40]:
  nodes,ww=roots_legendre(n); aa,bb=np.meshgrid(ra*nodes,rb*nodes,indexing='ij'); ab=np.c_[aa.ravel(),bb.ravel()]; wt=(ww[:,None]*ww[None,:]).ravel()*ra*rb
  de=np.array([act(x*u+y*t)-s0 for x,y in ab]); lw=np.log(wt)-de; prob=np.exp(lw-logsumexp(lw)); covab=(ab.T*prob)@ab-np.outer(prob@ab,prob@ab)
  # 1-Re <W> evaluated as 2 sin^2(theta/2) to avoid cancellation.
  loss=np.array([prob@(2*np.sin(ab@path/2)**2) for path in paths]); gauss=np.array([-np.expm1(-.5*path@H2inv@path) for path in paths]); out=np.r_[loss,covab.ravel()]
  print('nonlinear joint charge-one Wilson rectangle',n,'1-Re W',loss,'Gaussian',gauss,'relative difference',loss/gauss-1,'coordinate covariance',covab.tolist(),flush=True)
  if prev is not None: assert np.max(abs(out-prev))<1e-6
  prev=out
 # Direct full compact conditional integration along t: composite intervals bracket sampled
 # minima; use 16-point Gauss-Legendre in each of 256 uniform bins plus a refined local chart.
 # No globally rigorous enclosure; periodic endpoints and grid minima are checked.
 for n in [128,256]:
  grid=np.linspace(-3*np.pi,3*np.pi,n+1); x,wg=roots_legendre(12); half=np.diff(grid)/2; mid=(grid[1:]+grid[:-1])/2; bs=(mid[:,None]+half[:,None]*x).ravel(); wt=(half[:,None]*wg).ravel(); E=np.array([act(y*t)-s0 for y in bs]); lz=logsumexp(np.log(wt)-E); pr=np.exp(np.log(wt)-E-lz); print('full compact b quadrature',n,'logZ',lz,'minimum sampled energy',E.min(),'outside local mass',pr[abs(bs)>radius].sum(),flush=True)
print('PASS conditional construction; no physical gate closure',flush=True)
