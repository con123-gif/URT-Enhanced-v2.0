"""Independent shortest-route selection tests on same native incidence graph."""
import replay as r
import numpy as np
from fractions import Fraction as F
from collections import Counter
n=190;sg=[0]*n;sg[0]=1;fw=[F(0)]*n;fw[0]=F(1);bw=fw.copy()
for i in r.order[1:]:
 sg[i]=sum(sg[j]*int(r.D[i,j] if r.D[i,j] else 1) for j,*_ in r.parents[i]);fw[i]=sum(fw[j]/len(r.adj[j]) for j,*_ in r.parents[i]);bw[i]=sum(bw[j]/len(r.adj[i]) for j,*_ in r.parents[i])
TV=[]
for i in r.order[1:]:
 p=[F(r.counts[j],r.counts[i]) for j,*_ in r.parents[i]];q=[fw[j]/len(r.adj[j])/fw[i] for j,*_ in r.parents[i]];s=[bw[j]/len(r.adj[i])/bw[i] for j,*_ in r.parents[i]]
 TV.append((sum(abs(a-b) for a,b in zip(p,q))/2,sum(abs(a-b) for a,b in zip(p,s))/2,i))
print('signed cancellation total',sum(x==0 for x in sg),'vertex',sum(sg[i]==0 for i in r.verts));print('dodeca signed sums', [sg[i] for i in r.sites]); print('signed path ratio histogram',Counter(str(F(sg[i],r.counts[i])) for i in range(n)))
print('parent conditional forward differs',sum(x>0 for x,y,i in TV),'reverse differs',sum(y>0 for x,y,i in TV));print('max forward',max(TV,key=lambda x:x[0]),'max reverse',max(TV,key=lambda x:x[1]))
G=np.zeros((n,n),dtype=object);A=np.zeros((n,n),dtype=object)
for i,j in r.links:A[i,j]=A[j,i]=1;G[i,j]=G[j,i]=int(r.D[i,j]) if r.D[i,j] else 1
Q=A.copy()
for i in range(n):Q[i,i]=-len(r.adj[i])
v=np.zeros(n,dtype=object);v[0]=1;x=v.copy();y=v.copy()
for d in range(max(r.dist)+1):
 for i in range(n):
  if r.dist[i]==d: assert x[i]==r.counts[i] and y[i]==sg[i]
 x=Q@x;y=G@y
print('integer power certificate distances',max(r.dist),'all nodes',n)
