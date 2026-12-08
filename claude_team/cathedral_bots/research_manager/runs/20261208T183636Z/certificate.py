#!/usr/bin/env python3
"""Native coherent charge-two model, independent ordered-pair construction.
Reproduce: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Requires numpy scipy, git, original source dependencies. No measured or frozen target data.
"""
import numpy as np, sys, subprocess
from pathlib import Path
from scipy.linalg import eigh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in p.read_text().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]);D=s['D'];K=(D@D+s['Cbridge'])[np.ix_(ix,ix)];e,U=eigh(K);R=s['C']@s['Plinear']@U
Q=np.column_stack([eigh(s[x])[1][:,-4:] for x in ('P3','P5')]); N=s['N'];r=s['r'];th=s['theta'];T=np.einsum('fa,fi,fj->aij',Q,R,R,optimize=True); T=T.reshape(8,-1)
# Independent full ordered-label pair columns; symmetric boson embedding is isometric.
# Source annihilates antisymmetric subspace, so these extra directions are dark.
a=(e[:,None]+e).ravel(); j=np.arange(N); tol=1e-9
M0=2*T@T.T
print('native vertex dimension',len(e),'contact Gram eig',np.linalg.eigvalsh(M0))
# Group by equal bare geometry sums first by summing actual ordered tensor columns.
geom=[]
for x in np.unique(np.round(a,9)):
 mask=np.abs(a-x)<tol; G=2*T[:,mask]@T[:,mask].T
 if np.linalg.norm(G)>1e-10: geom.append((a[mask].mean(),G))
assert np.linalg.norm(sum(G for _,G in geom)-M0)<1e-10
print('geometry pair energies',len(geom),'clock',N)

from scipy.sparse.linalg import LinearOperator,expm_multiply
# Exact reciprocal preparation calculation at finite times; no equilibrium assumption.
print('noncommuting Gram control',max(np.linalg.norm(M@L-L@M) for _,M in geom for _,L in geom),'cross',max(np.linalg.norm(M[:4,4:]) for _,M in geom))
def block(m,theta,contact):
 k=2*np.pi*m/N;p=2*np.pi*j/N
 c=2*r*r*(2-np.cos(p-theta)-np.cos(k-p-theta));dc=-2*r*r*(np.sin(p-theta)+np.sin(k-p-theta))/N;dd={};slopes={}
 for g,M in geom:
  for z,dz in zip(c,dc):
   key=round(g+z,9);dd[key]=dd.get(key,0)+M/N;slopes.setdefault(key,[]).append(dz)
 vals=[];Bs=[]
 for x,M in sorted(dd.items()):
  w,V=eigh(M);keep=w>1e-10
  if keep.any():vals.extend([x]*keep.sum());Bs.append(V[:,keep]*np.sqrt(w[keep]))
 d=np.array(vals);B=np.concatenate(Bs,axis=1);assert np.linalg.norm(B@B.T-M0)<1e-7
 h=np.repeat([18.,16.],4)+2*r*r*(1-np.cos(k-2*theta))
 def mm(x):
  a=x[:8];w=x[8:];b=B@w
  return np.vstack([h[:,None]*a-b,d[:,None]*w+B.T@(-a+contact*b)])
 def mv(x):return mm(x.reshape(-1,1)).ravel()
 H=LinearOperator((len(d)+8,)*2,matvec=mv,rmatvec=mv,matmat=mm,rmatmat=mm,dtype=float)
 tr=h.sum()+d.sum()+contact*np.trace(M0)
 X=np.vstack([np.eye(8),np.zeros((len(d),8))]);e0=np.sum(X.conj()*(H@X),axis=0)
 Y=expm_multiply(-1j*H,X,start=0,stop=12,num=49,traceA=-1j*tr)
 norm=max(np.linalg.norm(y.conj().T@y-np.eye(8)) for y in Y);energy=max(np.max(abs(np.sum(y.conj()*(H@y),axis=0)-e0)) for y in Y)
 assert max(norm,energy)<1e-7
 # Since H is real symmetric U(t)^T=U(t), reverse production follows by transposition.
 # Uniform pair mixture includes every dark state; exact fixed momentum symmetric dimension.
 dim=(len(e)**2*N + (len(e)*2 if m%2==0 else 0))//2
 u=np.array([[np.linalg.norm(y[8:,:4])**2,np.linalg.norm(y[8:,4:])**2] for y in Y]); l=np.array([[np.linalg.norm(B@y[8:,:4])**2,np.linalg.norm(B@y[8:,4:])**2] for y in Y]);
 # Independent unitarity relation and direct forward production from source vectors.
 assert max(np.max(abs(v-np.array([4-np.linalg.norm(y[:8,:4])**2,4-np.linalg.norm(y[:8,4:])**2]))) for y,v in zip(Y,u))<1e-8
 initial=np.vstack([np.zeros((8,8)),B.T]); forward=expm_multiply(-1j*H,initial,start=0,stop=12,num=49,traceA=-1j*tr);f=forward[-1];actual=np.array([np.linalg.norm(f[:4])**2,np.linalg.norm(f[4:8])**2]);assert np.max(abs(actual-l[-1]))<1e-8
 # All distinct free-energy shells: finite-time inverse transition weights.
 w=np.stack([np.sum(abs(Y[24:,8:,:4])**2,axis=(0,2)),np.sum(abs(Y[24:,8:,4:])**2,axis=(0,2))],axis=1)/len(Y[24:]);
 shells=[]; deph=np.zeros((len(Y),2))
 for E in np.unique(d):
  sel=d==E; v=w[sel].sum(0)
  # Free-energy pinching of the contact state, removing intershell coherence.
  # Preserve all degenerate-shell coherences. This is not a postulated bath.
  Z=np.einsum("ai,tij->taj",B[:,sel],Y[:,8:,:][:,sel,:],optimize=True)
  deph[:,0]+=np.sum(abs(Z[:,:,:4])**2,axis=(1,2)); deph[:,1]+=np.sum(abs(Z[:,:,4:])**2,axis=(1,2))
  if v.sum()>1e-9:shells.append((float(E),float(v[1]/v.sum()),float(v.sum())))
 assert np.linalg.norm(w.sum(0)-u[24:].mean(0))<1e-8
 print('case',m,round(theta,12),contact,'dim',len(d)+8,'pair_dim',dim,'norm_error',norm,'energy_error',energy,'forward_error',np.max(abs(actual-l[-1])))
 print('tail uniform',u[24:].mean(0)/dim,'conditional5',u[24:,1].sum()/u[24:].sum(),'local',l[24:].mean(0)/np.trace(M0),'conditional5',l[24:,1].sum()/l[24:].sum())
 print('free_energy_pinched_contact',deph[24:].mean(0)/np.trace(M0),'conditional5',deph[24:,1].sum()/deph[24:].sum())
 # Uniform twist derivative is diagonal in this compression when all columns in each
 # coincident bare energy shell have the same slope; verify before using it.
 slope_error=max(np.ptp(v) for v in slopes.values());assert slope_error<1e-9
 J=np.r_[np.repeat(-4*r*r*np.sin(k-2*theta)/N,8),[np.mean(slopes[v]) for v in d]]
 rho=np.sum(abs(forward)**2,axis=2)/np.trace(M0);assert np.max(abs(rho.sum(1)-1))<1e-8
 mean=rho@J;var=rho@(J*J)-mean*mean;assert min(var)>-1e-12
 # Independent conjugate copy has minus mean and same variance at opposite winding.
 # Product preparation: Q_total=0, J_total mean=0, connected variance=2 Var(J).
 # This is an internal holonomy derivative, not the Q161 spacetime current.
 print('local internal twist mean range',mean.min(),mean.max(),'neutral_product_connected_variance_tail',2*var[24:].mean(),'slope_error',slope_error)
 print('all shell min max',min(shells,key=lambda x:x[1]),max(shells,key=lambda x:x[1]),'shell count',len(shells))
 return u,l
m=round(N*(2*th%(2*np.pi))/(2*np.pi))%N
for args in [(m,th,.5),(m,th,0.),(0,0.,.5),((m+12)%N,th,.5)]:block(*args)
print('PASS: finite-time reciprocal production and forward verification')
