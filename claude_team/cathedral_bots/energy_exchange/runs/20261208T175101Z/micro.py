"""Independent finite integer-occupation neutral collision model.
Uses actual angular kernels, finite multiplicities (internal only; no spatial mode counting).
Conditional reversible quantum occupation coarse graining, not original quantum dynamics.
"""
import collision as c
import numpy as np
from collections import Counter,deque
from math import comb,prod
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
# Same energy shell as coarse computation, exclude inaccessible reactions by total energy.
e,cap,s,S,rx,K,k=c.network(.5,9,12); n=len(e); j=np.rint(2*e).astype(int); g=c.deg[s]; E=18
# Store actual single sign events, and two-sign neutral pair events.
channels=[]
for r,v in enumerate(rx):
    a,b,h,f=v
    if k[r]==0:
        for sign in (0,1):channels.append((Counter([a+sign*n,b+sign*n]),Counter([h+sign*n]),K[r]))
    else:
        if j[a]+j[b]<=E:channels.append((Counter([a,b+n]),Counter([h,f+n]),K[r]))
g=np.tile(g,2); ej=np.tile(j,2); charge=np.r_[np.where(s<2,1,2),-np.where(s<2,1,2)]
# Enumerate all reachable states from P3 and antiparticle at energy 4.5.
seed=np.zeros(2*n,dtype=int); i=np.flatnonzero((s==2)&(j==9))[0];seed[i]=seed[i+n]=1
# Combine repeated channels; construct exact reverse/forward rates with same common denominator.
rxs=[]
for A,B,kappa in channels:
    if sum(ej[i]*v for i,v in A.items())>E:continue
    assert sum(ej[i]*v for i,v in A.items())==sum(ej[i]*v for i,v in B.items())
    assert sum(charge[i]*v for i,v in A.items())==sum(charge[i]*v for i,v in B.items())
    den=prod(prod(range(g[i],g[i]+v)) for Z in (A,B) for i,v in Z.items());
    for u,w in ((A,B),(B,A)):rxs.append((tuple(u.items()),tuple(w.items()),kappa/den))
# Pre-index reactions by one required occupied bin, avoid scans of irrelevant channels.
by={i:[] for i in range(2*n)}
for r in rxs:by[r[0][0][0]].append(r)
key=lambda x:tuple(int(v) for v in x)
start=key(seed); states=[start]; lookup={start:0}; R=[]; C=[]; V=[]; ptr=0
while ptr<len(states):
    x=states[ptr]
    for i,val in enumerate(x):
        if not val:continue
        for A,B,kappa in by[i]:
            if any(x[i]<v for i,v in A):continue
            y=list(x); rate=kappa
            for i,v in A:
                rate*=prod(range(x[i]-v+1,x[i]+1));y[i]-=v
            for i,v in B:
                rate*=prod(range(y[i]+g[i],y[i]+g[i]+v));y[i]+=v
            y=key(y);assert sum(a*b for a,b in zip(y,ej))==E and sum(a*b for a,b in zip(y,charge))==0
            if y not in lookup:lookup[y]=len(states);states.append(y)
            R.append(lookup[y]);C.append(ptr);V.append(rate)
    ptr+=1
    assert len(states)<100000
N=len(states); L=coo_matrix((V,(R,C)),shape=(N,N)).tocsr();L-=diags(np.asarray(L.sum(axis=0)).ravel());
w=np.array([prod(comb(xi+gi-1,xi) for xi,gi in zip(x,g)) for x in states],float);w/=w.sum(); balance=L@diags(w);err=np.max(abs((balance-balance.T).data),initial=0); assert err<1e-16 and np.max(abs(L@w))<1e-16
X=np.array(states); p3=X[:,np.tile(s==2,2)].sum(axis=1);p5=X[:,np.tile(s==3,2)].sum(axis=1); mean=np.array([w@p3,w@p5]);cov=w@(p3*p5)-mean.prod()
# Check both other preparations are in connected component and therefore share attractor.
for kind in [3,0]:
    u=np.zeros(2*n,dtype=int);i=np.flatnonzero((s==kind)&(j==9))[0];u[i]=u[i+n]=1;assert key(u) in lookup
print('microcanonical states, directed edges',N,L.nnz-N,'detailed balance residual',err)
print('means',mean,'P5 among histories',mean[1]/mean.sum(),'exact connected covariance',cov,'probability both sectors present',w@((p3>0)&(p5>0)))
# exact state weights imply unique stationary law in this connected component; no need for numerically fragile gap.
print('ALL MICROCANONICAL ASSERTIONS PASSED')
