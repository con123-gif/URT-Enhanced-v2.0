# Exact one-parent/RWA two-daughter star, with full 24 windings, 28 active modes.
# Independent reduced bright-channel construction. No vacuum reset or decay fit.
import sys, numpy as np
from pathlib import Path
from scipy.sparse import bmat,csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
ns={'__file__':__file__};exec(Path(__file__).with_name('all_windings.py').read_text().split('inds=[next')[0],ns)
bands,oms,hs,T,N=[ns[x] for x in ('bands','oms','hs','T','N')]
# Ordered daughter representation with 1/sqrt(2) factor. Redundant antisymmetric subspace is dark.
for s,p in [(0,18),(1,18)]:
 h=hs[s,p];sl=slice(4*s,4*s+4); mats=[]; ds=[]; closest=(np.inf,None,None)
 for k in range(N):
  l=(p-k)%N
  for i in range(len(bands)):
   for j in range(len(bands)):
    x,y=oms[i,k],oms[j,l]; B=T[i,j][sl].reshape(4,-1)/np.sqrt(2*N*h*x*y);d=x+y
    u,sv,_=np.linalg.svd(B,full_matrices=False);mask=sv>1e-12
    if not mask.any():continue
    # Compress each energy block to its bright subspace, without removing interference.
    mats.append(u[:,mask]*sv[mask]);ds.extend([d]*sum(mask))
    if abs(h-d)<closest[0]:closest=(abs(h-d),(i,j,k,l),sv[mask])
 V=np.column_stack(mats); ds=np.array(ds);H=bmat([[diags([h]*4),csr_matrix(V)],[csr_matrix(V.T),diags(ds)]],format='csr');B=np.zeros((H.shape[0],4));B[:4]=np.eye(4)
 print('RWA',s,'p',p,'bright dim',len(ds),'closest',closest,'coupling/detuning',closest[2]/closest[0],flush=True)
 # Closed Hermitian reversible evolution, no switching. Integrate over predetermined interval.
 out=expm_multiply(-1j*H,B,start=0,stop=24,num=97,endpoint=True);prob=abs(out)**2;surv=prob[:,:4].sum(axis=1).mean(axis=1)
 err=max(np.max(abs(prob.sum(axis=1)-1)),max(np.max(abs(np.einsum('ij,ij->j',u.conj(),H@u).real-h)) for u in out));assert err<1e-9
 print('RWA norm/energy residual',err,'survival min/max/end/time avg',surv.min(),surv.max(),surv[-1],np.trapezoid(surv,dx=.25)/24,flush=True)
print('PASS')
