#!/usr/bin/env python3
'''Geometry-only C60 phase tomography. No detector data, physical mapping or fit.'''
import numpy as np, itertools as it
from scipy.linalg import eigh,qr
from math import sqrt
phi=(1+sqrt(5))/2
V=np.array([(0,a,b*phi) for a,b in it.product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in it.product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in it.product((-1,1),repeat=2)])
E=[(i,j) for i,j in it.permutations(range(12),2) if abs(np.linalg.norm(V[i]-V[j])-2)<1e-10];assert len(E)==60
R=np.array([2*V[i]+V[j] for i,j in E]);R/=np.linalg.norm(R[0]);ids={e:i for i,e in enumerate(E)}
f=[x for x in it.combinations(range(12),3) if all((i,j) in ids for i,j in it.combinations(x,2))]
T=V[list(f[0])].T; P4=np.zeros((180,180)); tr=[]
for face in f:
 for p in it.permutations(face):
  G=V[list(p)].T@np.linalg.inv(T)
  if np.linalg.det(G)<0:continue
  perm=np.argmin(np.linalg.norm((V@G.T)[:,None,:]-V[None,:,:],axis=2),axis=1)
  assert np.linalg.norm(V@G.T-V[perm])<1e-10
  gp=[ids[(perm[i],perm[j])] for i,j in E];U=np.kron(np.eye(60)[:,gp],G)
  k=next(k for k in range(1,6) if np.linalg.norm(np.linalg.matrix_power(G,k)-np.eye(3))<1e-9)
  ch={1:4,2:0,3:1,5:-1}[k];P4+=ch*U/15;tr.append(k)
assert len(tr)==60
anti=np.argmin(np.linalg.norm(R[:,None,:]+R[None,:,:],axis=2),axis=1);J=-np.kron(np.eye(60)[:,anti],np.eye(3));assert np.linalg.norm(J@J-np.eye(180))==0
U=[]
for parity in [-1,1]:
 P=P4@(np.eye(180)+parity*J)/2;d,u=eigh((P+P.T)/2);assert np.linalg.norm(P@P-P)<1e-11;u=u[:,d>.5];assert u.shape==(180,24);U.append(u)
print('proper group orders',[(k,tr.count(k)) for k in sorted(set(tr))], 'Gu/Gg ranks', [x.shape[1] for x in U])
import sympy as sp
p=(1+sp.sqrt(5))/2; vv=[(0,a,b*p) for a,b in it.product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in it.product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in it.product((-1,1),repeat=2)]
D=[(1,7,23),(2,11,31),(3,13,41)];assert sp.Matrix(D).det()!=0
for d in D:
 vals=[sp.expand(sum(d[k]*(2*vv[i][k]+vv[j][k]) for k in range(3))) for i,j in E]
 assert len(set(vals))==60 and all(v!=0 for v in vals)
print('exact distinct signed projections',D,'det',sp.Matrix(D).det())
def read(q):
 q=np.asarray(q);return (1j*np.exp(1j*q@R.T)[:,:,None]*q[:,None,:]).reshape(len(q),180)
q=np.concatenate([np.arange(.5,30.,1.)[:,None]*(np.pi/31)*np.array(d)[None,:]/np.linalg.norm(d) for d in D]);M=read(q)
for i,u in enumerate(U):
 X=M@u; pure=X.imag if i==0 else X.real; leakage=X.real if i==0 else X.imag
 print('radial',i,'parity leakage',np.linalg.norm(leakage),'sigma extrema',np.linalg.svd(pure,compute_uv=False)[[0,-1]])
q=np.array([a for a in it.product(range(-6,7),repeat=3) if a!=(0,0,0) and a>tuple(-x for x in a)],float);M=read(q)
for i,u in enumerate(U):
 X=M@u;pure=X.imag if i==0 else X.real;leakage=X.real if i==0 else X.imag
 _,_,piv=qr(pure.T,pivoting=True,mode='economic');sel=piv[:24];sv=np.linalg.svd(pure,compute_uv=False);s24=np.linalg.svd(pure[sel],compute_uv=False)
 print('grid',i,'q count',len(q),'phase leakage',np.linalg.norm(leakage),'sigma full',sv[[0,-1]],'cond',sv[0]/sv[-1],'sigma selected',s24[[0,-1]],'cond24',s24[0]/s24[-1]);print('selected q',q[sel].astype(int).tolist())
 f0=np.exp(1j*q@R.T).sum(1); assert np.max(abs(f0.imag))<1e-12
 a=(M@u@np.ones(24))*1e-3; amplitude=f0+a; ref=2
 I=[abs(amplitude+ref*np.exp(1j*k*np.pi/2))**2 for k in range(4)];est=(I[0]-I[2]+1j*(I[1]-I[3]))/(4*ref)
 assert np.max(abs(est-amplitude))<1e-12
 print('phase recovery synthetic error',np.max(abs(est-amplitude)))
