#!/usr/bin/env python3
'''Independent numerical one-body literal/normal contraction on all 28 bright modes.'''
import numpy as np,itertools as it
from scipy.linalg import eigh
from math import sqrt
p=(1+sqrt(5))/2
V=[np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]),np.array(list(it.product((-1,1),repeat=3))),np.r_[np.eye(3),-np.eye(3)],np.array(list(it.product((-1,1),repeat=3))+[(0,a/p,b*p) for a,b in it.product((-1,1),repeat=2)]+[(a/p,b*p,0) for a,b in it.product((-1,1),repeat=2)]+[(a*p,0,b/p) for a,b in it.product((-1,1),repeat=2)]),np.array([(0,a,b*p) for a,b in it.product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in it.product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in it.product((-1,1),repeat=2)])]
def white(a):
 d,u=eigh(a.T@a);return a@(u/np.sqrt(d))@u.T
def raw(a):
 x,y,z=(a/np.linalg.norm(a,axis=1)[:,None]).T;return np.array([x,y,z,(x*x-y*y)/sqrt(2),(x*x+y*y-2*z*z)/sqrt(6),sqrt(2)*x*y,sqrt(2)*x*z,sqrt(2)*y*z]).T
K=np.zeros((50,50));U=np.zeros((50,5));D=np.zeros((50,15));i=0
for s,a in enumerate(V):
 n=len(a);dist=np.linalg.norm(a[:,None]-a[None,:],axis=2);adj=np.isclose(dist,dist[dist>0].min()); sl=slice(i,i+n);K[sl,sl]=np.diag(adj.sum(1))-adj;U[sl,s]=1/sqrt(n);D[sl,3*s:3*s+3]=white(a);i+=n
B=5*np.eye(5)-np.ones((5,5));K+=U@B@U.T+D@np.kron(B,np.eye(3))@D.T
A=V[-1];faces=[f for f in it.combinations(range(12),3) if all(abs(np.linalg.norm(A[i]-A[j])-2)<1e-12 for i,j in it.combinations(f,2))];C=np.array([[int(i in f) for i in range(12)] for f in faces]);Af=np.array([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]);Ph=np.eye(20)-C@np.linalg.inv(C.T@C)@C.T;P3=Ph@(2*np.eye(20)+Af)/2;P5=-Ph@Af/2
F=C@white(raw(A))@white(np.vstack([raw(a) for a in V])).T
l,u=eigh(K);fs=[];ls=[]
for x in np.unique(np.round(l,10)):
 f=F@u[:,abs(l-x)<1e-8];b,s,_=np.linalg.svd(f,full_matrices=False);r=np.count_nonzero(s>1e-9);fs.extend((b[:,:r]*s[:r]).T);ls.extend([x]*r)
F=np.array(fs).T;w=np.sqrt(ls);assert len(w)==28 and np.count_nonzero(w==sqrt(2))==5
print('bright frequencies',w,'gap',w[5]-w[0]);print('source row norm² / omega',np.sum(F*F/w[None,:],axis=1))
X=F/np.sqrt(w);L=np.zeros((5,5));N=L.copy()
for P,om in [(P3,sqrt(18)),(P5,4)]:
 q=eigh(P)[1][:,-4:]
 for v in q.T:
  m=X[:,:5].T@(v[:,None]*X);b=(1/(om+w-w[0])+1/(om+w+w[0]))/om
  L+=(m*(1-b))@m.T;N-=(m*b)@m.T
for name,H in [('literal',L),('normal',N)]:
 e=eigh(H)[0];print(name,'onebody eigenvalues',e,'E minus T',e[-1]-e[0]);assert abs(e[-1]-e[0]-(.04532797872910994 if name=='literal' else .00436687910646978))<1e-12
