import numpy as np,sys
from itertools import product
from numba import njit

def build(n):
 s=np.array(list(product((0,1),repeat=3))); k=1-1/(4*1.5**2);t=1/(8*1.5**2);m=10*n-3
 C=np.zeros((n,3,m));V=np.zeros((n,8,m))
 for j in range(1,n): C[j,:,3*(j-1):3*j]=np.eye(3)
 for j in range(n): V[j,1:,3*(n-1)+7*j:3*(n-1)+7*(j+1)]=np.eye(7)
 rows=[]
 for j in range(n):
  for a in range(8):
   for i in range(3):
    if s[a,i]:continue
    b=np.flatnonzero(np.all(s==s[a]+np.eye(3,dtype=int)[i],axis=1))[0]
    row=V[j,b]-V[j,a]; rows.extend([row,row-C[(j+1)%n,i]+C[j,i]])
 R=np.array(rows); A=np.concatenate([np.sqrt(k)*C.reshape(-1,m),np.sqrt(t)*(np.einsum('si,jim->jsm',s-.5,C)+V-V.mean(1,keepdims=True)).reshape(-1,m)])
 U=np.concatenate([np.tile(np.sqrt(k)*np.eye(3),(n,1)),np.tile(np.sqrt(t)*(s-.5),(n,1))]);B=A.T@A-(A.T@U)@np.linalg.solve(U.T@U,U.T@A);B=(B+B.T)/2
 assert np.linalg.eigvalsh(B).min()>0 and np.linalg.matrix_rank(R)==m
 return R,B,(np.roll(C,-1,axis=0)-C).reshape(3*n,m)

@njit
def run(R,B,F,n,seed,sweeps):
 np.random.seed(seed);M=B.shape[0];K=R.shape[0];x=np.random.normal(0,.01,M);rx=R@x;bx=B@x
 ind=np.zeros((M,K),np.int64);counts=np.zeros(M,np.int64)
 for j in range(M):
  for a in range(K):
   if R[a,j]!=0:ind[j,counts[j]]=a;counts[j]+=1
 a=M-94; out=np.empty((sweeps//5,9));z=0
 ks=np.array([0,1,2,n//2]); co=np.cos(2*np.pi*ks.reshape(4,1)*np.arange(n).reshape(1,n)/n); si=np.sin(2*np.pi*ks.reshape(4,1)*np.arange(n).reshape(1,n)/n)
 for it in range(sweeps):
  # Collapsed radial conditional in direction x: density rho^(M-95) prod tents.
  hi=1/np.max(np.abs(rx)); lo=0.;level=np.sum(np.log1p(-np.abs(rx)))+np.log(np.random.random())
  while True:
   rho=lo+(hi-lo)*np.random.random();f=(a-1)*np.log(rho)+np.sum(np.log1p(-rho*np.abs(rx)))
   if f>=level:break
   if rho<1:lo=rho
   else:hi=rho
  x*=rho;rx*=rho;bx*=rho;beta=x@bx
  lam=np.random.gamma(47.)/beta
  for j in np.random.permutation(M):
   low=-1e100;high=1e100; base=0.
   for l in range(counts[j]):
    p=ind[j,l];r=R[p,j];v=rx[p];aa=(-1-v)/r;bb=(1-v)/r;low=max(low,min(aa,bb));high=min(high,max(aa,bb));base+=np.log1p(-abs(v))
   level=base+np.log(np.random.random())
   while True:
    d=low+(high-low)*np.random.random();val=-lam*(2*d*bx[j]+d*d*B[j,j])
    for l in range(counts[j]):
     p=ind[j,l];val+=np.log1p(-abs(rx[p]+d*R[p,j]))
    if val>=level:break
    if d<0:low=d
    else:high=d
   x[j]+=d;beta+=2*d*bx[j]+d*d*B[j,j];bx+=d*B[:,j]
   for l in range(counts[j]):
    p=ind[j,l];rx[p]+=d*R[p,j]
  # refresh exact products to avoid accumulated cancellation
  rx=R@x;bx=B@x
  if it%5==0:
   f=F@x;out[z,0]=np.mean(f*f);out[z,1]=x@bx;out[z,2]=np.max(np.abs(rx));out[z,3]=np.mean(f.reshape(n,3)[0]**2)
   ff=f.reshape(n,3)
   for b in range(4):
    val=0.
    for i in range(3):
     re=np.dot(co[b],ff[:,i]);im=np.dot(si[b],ff[:,i]);val+=re*re+im*im
    out[z,4+b]=val/(3*n)
   out[z,8]=np.sum(np.abs(rx)/(1-np.abs(rx)));z+=1
 return out
if __name__=='__main__':
 n=int(sys.argv[1]);sweeps=int(sys.argv[2]);R,B,F=build(n);print('N',n,'M',len(B),'min B',np.linalg.eigvalsh(B).min(),flush=True)
 for seed in [1753,2753,3753,4753]:
  x=run(R,B,F,n,seed,sweeps)[sweeps//25:];mean=x.mean(0);se=np.array([b.mean(0) for b in np.array_split(x,20)]).std(0,ddof=1)/np.sqrt(20); print(seed,mean.tolist(),se.tolist(),flush=True);np.save(f'shape{n}_{seed}.npy',x)
