# Exact lower-rank certificate for native quadratic portal; run python exact_rank.py
import numpy as np
from itertools import product,combinations
import sympy as s
p=101
r5=next(x for x in range(p) if x*x%p==5)
phi=(1+r5)*pow(2,-1,p)%p
v=np.array([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)],dtype=np.int64)%p
A=np.zeros((12,12),dtype=np.int64)
for i,j in combinations(range(12),2):A[i,j]=A[j,i]=int(sum((v[i]-v[j])**2)%p==4)
assert (A.sum(1)==5).all()
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))];assert len(faces)==20
C=np.zeros((20,12),dtype=np.int64)
for k,f in enumerate(faces):C[k,list(f)]=1
def rref(a):
    a=np.array(a,dtype=np.int64).copy()%p;m,n=a.shape;row=0;pivs=[];prod=1
    for j in range(n):
        ix=np.flatnonzero(a[row:,j])
        if not len(ix):continue
        i=row+ix[0]
        if i!=row:a[[i,row]]=a[[row,i]];prod=-prod
        v=int(a[row,j]);prod=prod*v%p;a[row]=(a[row]*pow(v,-1,p))%p
        idx=np.arange(m)!=row;a[idx]=(a[idx]-a[idx,j,None]*a[row])%p
        pivs.append(j);row+=1
        if row==m:break
    return a,pivs,prod%p
def inv(a):
    n=len(a);b,pv,_=rref(np.column_stack([a,np.eye(n,dtype=np.int64)]));assert pv==list(range(n));return b[:,n:]
Ph=(np.eye(20,dtype=np.int64)-C@inv(C.T@C)@C.T)%p
_,rows,_=rref(Ph.T);assert len(rows)==8
x,y,z=v.T
F=C@np.column_stack([x,y,z,x*x-y*y,x*x+y*y-2*z*z,x*y,x*z,y*z])%p
T=np.einsum('af,fi,fj->aij',Ph[rows],F,F)%p
B=np.eye(64,dtype=np.int64).reshape(64,8,8)
L=np.column_stack([(np.einsum('akj,ki->aij',T,b)+np.einsum('aik,kj->aij',T,b)).ravel() for b in B]+[-np.einsum('ab,bij->aij',b,T).ravel() for b in B])%p
_,cols,_=rref(L);_,rr,_=rref(L[:,cols].T);_,pv,det=rref(L[np.ix_(rr,cols)])
print('prime',p,'sqrt5',r5,'phi',phi,'output rows',rows,'rank',len(cols),'minor det',det)
print('minor row indices',rr);print('minor col indices',cols)
assert len(cols)==126 and len(pv)==126 and det!=0
_,pv,_=rref(T.reshape(8,64));assert len(pv)==8
_,pv,_=rref(T.transpose(0,2,1).reshape(64,8));assert len(pv)==8
q=s.sqrt(5);a=(1+q)/2
ve=[(0,i,j*a) for i,j in product((-1,1),repeat=2)]+[(i,j*a,0) for i,j in product((-1,1),repeat=2)]+[(i*a,0,j) for i,j in product((-1,1),repeat=2)]
for i,j in combinations(range(12),2):assert A[i,j]==int(s.expand(sum((ve[i][k]-ve[j][k])**2 for k in range(3)))==4)
CC=s.Matrix(C);P=s.eye(20)-CC*(CC.T*CC).inv()*CC.T
AF=s.Matrix([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]);LF=3*s.eye(20)-AF
P3=P*(5*s.eye(20)-LF)/2;P5=P*(LF-3*s.eye(20))/2
raw=s.Matrix([[x,y,z,x*x-y*y,x*x+y*y-2*z*z,x*y,x*z,y*z] for x,y,z in ve]);F=CC*raw
for i in range(8):
    for j in range(i,8):
        v=F[:,i].multiply_elementwise(F[:,j])
        if i<3 and j<3:assert all(s.expand(t)==0 for t in P*v)
        elif i<3:assert all(s.expand(t)==0 for t in P5*v)
        else:assert all(s.expand(t)==0 for t in P3*v)
print('exact parity products PASS; full portal rank and no radical certified by mod-p minors')
