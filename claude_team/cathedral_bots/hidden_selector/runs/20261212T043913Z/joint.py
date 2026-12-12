# Joint both-sector RWA star; cross Gram not assumed zero.
import numpy as np
from pathlib import Path
from scipy.sparse import bmat,csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
ns={'__file__':__file__};exec(Path(__file__).with_name('all_windings.py').read_text().split('inds=[next')[0],ns)
bands,oms,hs,T,N=[ns[x] for x in ('bands','oms','hs','T','N')]
p=18;h=np.repeat(hs[:,p],4); mats=[];ds=[]
for k in range(N):
 l=(p-k)%N
 for i in range(len(bands)):
  for j in range(len(bands)):
   x,y=oms[i,k],oms[j,l]; B=T[i,j].reshape(8,-1)/np.sqrt(2*N*x*y*h[:,None]);u,sv,_=np.linalg.svd(B,full_matrices=False);mask=sv>1e-12
   if mask.any():mats.append(u[:,mask]*sv[mask]);ds.extend([x+y]*sum(mask))
V=np.column_stack(mats);H=bmat([[diags(h),csr_matrix(V)],[csr_matrix(V.T),diags(ds)]],format='csr'); B=np.zeros((H.shape[0],8));B[:8]=np.eye(8)
out=expm_multiply(-1j*H,B,start=0,stop=24,num=97,endpoint=True);prob=abs(out)**2
err=max(np.max(abs(prob.sum(axis=1)-1)),max(np.max(abs(np.einsum('ij,ij->j',u.conj(),H@u).real-h)) for u in out));assert err<1e-9
pop=np.stack([prob[:,:4].sum(axis=1),prob[:,4:8].sum(axis=1)],axis=1).reshape(97,2,2,4).mean(axis=-1);avg=np.trapezoid(pop,dx=.25,axis=0)/24
print('joint bright dim',len(ds),'energy/norm error',err,'time average [output,input]',avg.tolist(),'end',pop[-1].tolist(),'max cross',[pop[:,0,1].max(),pop[:,1,0].max()]);print('PASS')
