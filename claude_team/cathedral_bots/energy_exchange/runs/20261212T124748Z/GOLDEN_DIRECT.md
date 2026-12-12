# Golden K=18 continuation, direct transcript
The previously published REPORT and REPLAY hashes matched the local git blobs. ADDENDUM.md and GOLDEN.tgz.b64 readbacks matched submitted tool text but both reported the same blob, inconsistent with local hashes; do not treat them as verified local artifacts. This direct transcript is an append-only alternative, not an overwrite.

Run the following as golden.py beside replay.py (from the verified main archive), with pinned nov7.py. Uniform static golden angle, positive-frequency sector, no physical clock or collision-event claim. Initial preparations have different energies. No target or fitted coefficient.

```python
from replay import *
from scipy.sparse.linalg import LinearOperator,expm_multiply
k=18;th=theta
w=np.sqrt(L[None,:]+2*r*r*(1-np.cos(th-2*np.pi*np.arange(N)[:,None]/N)))
O=np.sqrt(np.repeat([18.,16.],4)+2*r*r*(1-np.cos(2*th-2*np.pi*k/N)))
es=[];cs=[]
for ka in range(N):
 kb=(k-ka)%N
 for i in range(m):
  for j in range(m):
   a=ka*m+i;b=kb*m+j
   if b<a:continue
   es.append(w[ka,i]+w[kb,j]);cs.append(T[:,i,j]*(np.sqrt(2) if a==b else 2)/np.sqrt(N*w[ka,i]*w[kb,j]))
D=np.array(es);A=np.array(cs).T;G=-A/(2*np.sqrt(O[:,None]));n=len(D)+8;shift=5.
def H(x):
 x=np.asarray(x);a=x[:8];d=x[8:];return np.vstack((O[:,None]*a+G@d,D[:,None]*d+G.T@a+A.T@(A@d)/4))
def f(x):return -1j*(H(x.reshape(n,-1))-shift*x.reshape(n,-1))
def b(x):return -f(x)
op=LinearOperator((n,n),matvec=lambda x:f(x).ravel(),rmatvec=lambda x:b(x).ravel(),matmat=f,rmatmat=b,dtype=complex)
trace=-1j*(O.sum()+D.sum()+np.sum(A*A)/4-n*shift)
X=np.zeros((n,3),complex);X[0,0]=1;X[4,1]=1;ix=np.argmin(abs(D-O[4]));X[8+ix,2]=1
E=np.sum(X.conj()*H(X),axis=0).real;print('golden raw pair count',len(D),'closest detuning',D[ix]-O[4],'A norm pair',np.linalg.norm(A[:,ix]),'initial E',E)
pops=[];ener=[];norm=[]
for chunk in range(10):
 Z=expm_multiply(op,X,start=0,stop=30,num=61,endpoint=True,traceA=trace)
 for u in Z[0 if chunk==0 else 1:]:
  pops.append(np.array([np.sum(abs(u[:4])**2,axis=0),np.sum(abs(u[4:8])**2,axis=0)]));ener.append(np.sum(u.conj()*H(u),axis=0).real);norm.append(np.sum(abs(u)**2,axis=0))
 X=Z[-1]
arr=np.array(pops);print('golden P3/P5 x 3 initial columns final',arr[-1]);print('last half means',arr[300:].mean(0));print('norm error',np.max(abs(np.array(norm)-1)),'energy error',np.max(abs(np.array(ener)-E)))
```
Actual stdout:
```
bright dimension 31 sum tensor sq 22.733126291998975 3.999999999999998
golden raw pair count 11563 closest detuning 6.123496518739557e-07 A norm pair 0.020857937372399014 initial E [4.24384598 4.00127839 4.00138776]
golden P3/P5 x 3 initial columns final [[1.31176128e-01 3.15771910e-04 3.07495544e-05]
 [1.96640795e-04 2.13994842e-01 1.26777931e-01]]
last half means [[9.76584272e-02 1.37775882e-04 2.44139443e-05]
 [9.19281004e-05 2.17816549e-01 9.17640956e-02]]
norm error 5.503375533066901e-13 energy error 2.220446049250313e-12
```
Main verified report and replay commits f1218623eb2aa4aa9b83cbc112da1a295b62bf10, 34cc707fd0d52302bdf647700dba6d3313639814; blobs c3d959373c3c1a7d313f686e284207e72c31b507 and d2078f2771a81533dbf5ee262bfe86111a1005fd. The actual golden replay resolved the earlier dense timeout. Full rotor, time and event identification remain open. No physical breakthrough or schedule change.
