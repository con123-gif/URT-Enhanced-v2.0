# Uses the geometry prefix of reservoir.py; same normalization, no target inputs.
import sys, numpy as np
from pathlib import Path
ns0={}; exec(Path(__file__).with_name('reservoir.py').read_text().split('# A4 rotations')[0],ns0)
bands,Q,N,r,theta,k,t=[ns0[x] for x in ('bands','Q','N','r','theta','k','t')]; n=np.arange(N)
oms=np.sqrt(np.array([l for l,b in bands])[:,None]+2*r*r*(1-np.cos(theta-2*np.pi*n/N)))
hs=np.sqrt(np.array([18.,16.])[:,None]+2*r*r*(1-np.cos(2*theta-2*np.pi*n/N)))
T={(i,j):np.einsum('fa,fi,fj->aij',Q,a,b) for i,(_,a) in enumerate(bands) for j,(_,b) in enumerate(bands)}
# Two exact time orderings, for the initial normalized pair sum_a c_a† d_a†/2.
def pair(s,p,ks,inds):
 h=hs[s,p]; S=slice(4*s,4*s+4); norm2=0.; short2=0.; mind=np.inf
 for k in ks:
  l=(p-k)%N
  for i in inds:
   x=oms[i,k]
   for j in inds:
    y=oms[j,k]; M=np.zeros((bands[i][1].shape[1],bands[j][1].shape[1])); M0=M.copy()
    for c in inds:
     z=oms[c,l]; B=np.einsum('aic,ajc->ij',T[i,c][S],T[j,c][S])/(2*N*h*np.sqrt(x*y)*z)
     if np.linalg.norm(B)<1e-13:continue
     d1=h-x-z; d2=h-y-z; mind=min(mind,abs(d1),abs(d2)); M0+=2*B; M+=B*(1/d1+1/d2)
    norm2+=np.sum(M*M);short2+=np.sum(M0*M0)
 return np.sqrt(norm2),np.sqrt(short2),mind
inds=[next(i for i,(l,b) in enumerate(bands) if b.shape[1]==d) for d in (3,5)]
for s,ref in enumerate([.011614719311913786,.0013034319803698388]):
 a,b,d=pair(s,t,[k],inds); print('single winding check',s,a,b,d); assert abs(a-ref)<1e-11
for s in range(2):
 out=np.array([pair(s,p,n,range(len(bands))) for p in n]); print('full winding',s,'resolvent range',out[:,0].min(),out[:,0].max(),'short amplitude range',out[:,1].min(),out[:,1].max(),'min detuning',out[:,2].min(),'p18',out[18]); assert np.isfinite(out).all()
print('PASS')
