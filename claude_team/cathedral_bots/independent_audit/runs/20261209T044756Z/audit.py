"""Independent constructive audit, 20261209T044756Z. See REPORT.md.
Run OPENBLAS_NUM_THREADS=1 python audit.py ROOT with native source checkout.
Conditional paired Fock extension only, no gate closure."""
import numpy as np, sys, hashlib, subprocess
from pathlib import Path
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from scipy.optimize import brentq
from itertools import product
root=Path(sys.argv[1]); src=root/'research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
raw=src.read_text().split('# The original 48-site/192-spinor/528-link')[0]
print('source prefix SHA256',hashlib.sha256(raw.encode()).hexdigest(),flush=True)
d={'__file__':str(src),'__name__':'native'}; exec(compile(raw,str(src),'exec'),d)
n=444; H=[np.zeros((n,n),complex) for _ in range(2)]; S=d['S']; axis=d['axis']; eig=np.array([np.linalg.eigh(s)[1][:,1] for s in S])
for i,j,bit in d['links']:
 a,b=d['jfield'][i,j];cur=float(a)+np.sqrt(5)*float(b);U=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axis[i]@axis[j]));z=np.vdot(eig[i],U@eig[j])
 for h,v in zip(H,[1j*cur,1j*cur*z]):h[i,j]=v;h[j,i]=v.conjugate()
f=(np.array(d['fa'],float)+np.sqrt(5)*np.array(d['fb'],float))/d['D']**2; P=np.array(d['P3']+d['P5'],float);rv=np.sum((f@P)**2,axis=1)
E=d['charge']['H'][d['masks']]
gs=[]
for beta in (0.,3.):
 g=rv.copy()
 for i,j,bit in d['links']:
  w=1/(13*(1+np.exp(beta*(E[j]-E[i]))));g[i]+=w*(rv[j]-rv[i]);g[j]+=(1/13-w)*(rv[i]-rv[j])
 gs.append(np.sqrt(g))
print('g ranges',[(min(g),max(g)) for g in gs],flush=True)
# Exact momentum sums (up to eigensolver arithmetic); cubic integer momenta.
# Aggregate all internal transitions for each distinct scalar Laplacian pair.
for N,beta in [(4,0),(6,0),(4,1)]:
 g=gs[beta]; p=np.array(list(product(range(N),repeat=3))); x=2*np.pi*p/N; ell=np.round(6-2*np.cos(x).sum(1),11); L,ix=np.unique(ell,return_inverse=True); m=len(L); V=N**3
 C=np.zeros((m,m)); D0=np.zeros(m); dynamic=[]; ksel=np.array([1,0,0]); qmap={tuple(i):j for j,i in enumerate(p)}; target=np.array([qmap[tuple((i+ksel)%N)] for i in p]); wanted=set(zip(ix,ix[target]))
 for h in H:
  _,labels=connected_components(csr_matrix(abs(h)>1e-10),directed=False); print('N,beta,components',N,beta,np.unique(np.bincount(labels),return_counts=True),flush=True)
  for j in np.unique(labels):
   idx=np.flatnonzero(labels==j); r=len(idx); K=h[np.ix_(idx,idx)]@h[np.ix_(idx,idx)]; G=np.diag(g[idx]); I=np.eye(r); T=np.r_[np.ones(r),-np.ones(r)]; U=[]; es=[]
   for l in L:
    A=K+l*I; ee,uu=eigh(np.block([[A,G],[G,-A]]),check_finite=False,driver='evd'); assert ee[r]>=min(g)-1e-8; U.append(uu);es.append(ee)
   for a in range(m):
    D0[a]+=np.sum(T[:,None]*abs(U[a][:,:r])**2)
    for b in range(a,m):
     den=es[b][r:,None]-es[a][None,:r]; J=abs(U[b][:,r:].conj().T@(T[:,None]*U[a][:,:r]))**2
     val=2*np.sum(J/den); C[a,b]+=val
     if b!=a:C[b,a]+=val
     # +/- pair symmetry follows from anticommutation with sigma_y, test separately
     if b!=a:
      den2=es[a][r:,None]-es[b][None,:r];J2=abs(U[a][:,r:].conj().T@(T[:,None]*U[b][:,:r]))**2
      assert abs(val-2*np.sum(J2/den2))<1e-9
     wt=sum(4*np.sin(x[t,1])**2/V for t in range(V) if (ix[t],ix[target[t]]) in [(a,b),(b,a)])
     if wt>0:dynamic.append((den.ravel(),(2*wt*J/den).ravel()))
 dia=np.einsum('pi,p->i',2*np.cos(x),D0[ix])/V*8
 print('diamagnetic',dia,flush=True)
 eigs=[];ward=[];selected=None
 for k in p:
  sh=2*np.pi*k/N; q=np.array([qmap[tuple((i+k)%N)] for i in p]); w=2*np.sin(x+sh/2); M=np.diag(dia)-8*np.einsum('p,pi,pj->ij',C[ix,ix[q]],w,w)/V; qhat=2*np.sin(sh/2)
  if np.linalg.norm(qhat)>1e-12:
   ward.append(np.linalg.norm(M@qhat)); _,_,vh=np.linalg.svd(qhat[None,:]); v=vh[1:]; eigs.extend(np.linalg.eigvalsh(v@M@v.T))
  else:toron=np.linalg.eigvalsh(M)
  if np.array_equal(k,ksel):selected=M[1,1]
 print('toron eig',toron,'physical nonzero k eig min,max',min(eigs),max(eigs),'Ward max',max(ward),'axis static',selected,flush=True)
 assert max(ward)<1e-8
 den=np.concatenate([a for a,b in dynamic]); coeff=8*np.concatenate([b for a,b in dynamic]);
 # Reconstruct retarded kernel by direct resolvent, not Taylor series.
 kernel=lambda omega:dia[1]-np.sum(coeff/(1-(omega/den)**2))
 assert abs(kernel(0)-selected)<1e-8
 limit=2*min(g)*np.sqrt(.8)
 if kernel(limit)<0<kernel(0):
  omega=brentq(kernel,0,limit); residue=1/np.sum(coeff/den**2/(1-(omega/den)**2)**2);print('pole direct',omega,'residue',residue,flush=True)
 else:print('no bracket',kernel(0),kernel(limit),flush=True)
 assert min(eigs)>0, 'nonzero-momentum instability'
 print('completed',N,beta,flush=True)
