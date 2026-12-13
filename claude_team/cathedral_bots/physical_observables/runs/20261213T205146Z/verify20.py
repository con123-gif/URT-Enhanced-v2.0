#!/usr/bin/env python3
'''Independent N=20 contact reconstruction and residual lower bound.
mpmath interval encloses algebraic entries; binary64 residual norms use stated IEEE model.
'''
import itertools as it, math, numpy as np, sympy as sp, mpmath as mp
from scipy.linalg import cholesky, solve_triangular
from scipy.sparse import coo_matrix
mp.iv.dps=60
iv=mp.iv.mpf
s2=mp.iv.sqrt(2); s5=mp.iv.sqrt(5); phi=(1+s5)/2
V=[(0,a,b*phi) for a,b in it.product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in it.product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in it.product((-1,1),repeat=2)]
def edge(i,j):
    d=sum((x-y)**2 for x,y in zip(V[i],V[j])); return 4 in d
faces=[f for f in it.combinations(range(12),3) if all(edge(i,j) for i,j in it.combinations(f,2))];assert len(faces)==20
C=sp.Matrix([[int(i in f) for i in range(12)] for f in faces]); A=sp.Matrix([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]); H=sp.eye(20)-C*(C.T*C).inv()*C.T; P3=H*(2*sp.eye(20)+A)/2;P5=-H*A/2
assert P3**2==P3 and P5**2==P5 and P3*P5==sp.zeros(20)
P=P3/5+3*P5/16
G=mp.iv.matrix([[iv(50)/3,4*mp.iv.sqrt(6)/9],[4*mp.iv.sqrt(6)/9,iv(104)/15]])
d=mp.iv.sqrt(iv(3088)/27); W=mp.iv.sqrt(G[0,0]+G[1,1]+2*d)*(G+d*mp.iv.eye(2))**-1
R=1+phi**2;t=W[0,1]/W[1,1]*mp.iv.sqrt(R/5);s=1/(4*(iv(94)/15)*W[1,1]**2);o=mp.iv.sqrt(iv(8)/3)*s5*W[1,1]/(2*R)
B=mp.iv.matrix([[o*sum(v[j] for v in [ [mp.iv.sqrt(s)*(x*x-y*y),mp.iv.sqrt(s/3)*(x*x+y*y-2*z*z),y*z+t*x,x*z+t*y,x*y+t*z] for x,y,z in (V[i] for i in f)]) /mp.iv.sqrt(s2) for j in range(5)] for f in faces])
pairs=list(it.combinations_with_replacement(range(5),2))
X=mp.iv.matrix([[ (s2 if i==j else 2)*B[k,i]*B[k,j] for i,j in pairs] for k in range(20)])
Pi=mp.iv.matrix([[iv(int(P[i,j].p))/int(P[i,j].q) for j in range(20)] for i in range(20)])
K=X.T*Pi*X
mid=np.array([[float(K[i,j].mid) for j in range(15)] for i in range(15)])
width=max(float(K[i,j].delta) for i in range(15) for j in range(15));assert width<1e-53
print("max pair entry",np.max(np.abs(mid))); assert np.max(np.abs(mid))<1
labels=(0,0,1,2,3)
for k in range(2):
 signs=[1 if not (labels[j]>>k)&1 else -1 for j in range(5)]
 xyz=signs[2:]
 perm=[]
 for v in V:
  w=tuple(a*b for a,b in zip(v,xyz)); hits=[i for i,u in enumerate(V) if all(0 in iv(x-y) for x,y in zip(w,u))];assert len(hits)==1;perm+=hits
 perm=[faces.index(tuple(sorted(perm[i] for i in f))) for f in faces]
 assert P3.extract(perm,perm)==P3 and P5.extract(perm,perm)==P5
 for i,j in it.product(range(15),repeat=2):
  if signs[pairs[i][0]]*signs[pairs[i][1]]!=signs[pairs[j][0]]*signs[pairs[j][1]]:
   assert 0 in K[i,j];mid[i,j]=0
print('Kpair eigenvalues',np.linalg.eigvalsh(mid)); print('max interval width',width,'Kpair 00',K[0,0]);print('pair spectral norm upper via abs row sum',np.max(np.sum(abs(mid),axis=1)))
phiS=(1+sp.sqrt(5))/2; VS=[(0,a,b*phiS) for a,b in it.product((-1,1),repeat=2)]+[(a,b*phiS,0) for a,b in it.product((-1,1),repeat=2)]+[(a*phiS,0,b) for a,b in it.product((-1,1),repeat=2)]
assert faces==[f for f in it.combinations(range(12),3) if all(sp.simplify(sum((a-b)**2 for a,b in zip(VS[i],VS[j])))==4 for i,j in it.combinations(f,2))]
assert all(sum(abs(K[i,j]) for j in range(15))<iv(39)/1000 for i in range(15))
D=C*sp.Matrix([[x*x-y*y,x*x+y*y-2*z*z] for x,y,z in VS]);d0,d1=D[:,0],D[:,1]
assert all(sp.simplify(v)==0 for v in H*(3*d0.multiply_elementwise(d0)-d1.multiply_elementwise(d1)))
assert all(sp.simplify(v)==0 for v in H*d0.multiply_elementwise(d1))
def occ(N):return [(a,b,c,d,N-a-b-c-d) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1) for d in range(N-a-b-c+1)]
def label(a):return (a[2]%2)^((a[3]%2)*2)^((a[4]%2)*3)
N=20; c=1396/10**6; out=occ(N-2);oi={a:i for i,a in enumerate(out)}
import sys
for l in ([] if sys.argv[1:]==["--geometry"] else ([int(x) for x in sys.argv[1:]] or range(4))):
 st=[a for a in occ(N) if label(a)==l and a not in ((10,10,0,0,0),(11,9,0,0,0))];n=len(st); maps=[]
 for p,(i,j) in enumerate(pairs):
  r=[];cc=[];vs=[]
  for k,a in enumerate(st):
   b=list(a);f=b[i];b[i]-=1;f*=b[j];b[j]-=1
   if f<=0 or min(b)<0:continue
   r.append(oi[tuple(b)]);cc.append(k);vs.append(math.sqrt(f/(2 if i==j else 1)))
  maps.append(coo_matrix((vs,(r,cc)),shape=(len(out),n)).tocsr())
 Hn=np.zeros((n,n))
 for p,q in it.product(range(15),repeat=2):
  if mid[p,q]!=0:
   z=(maps[p].T@maps[q]).tocoo(); Hn[z.row,z.col]+=mid[p,q]*z.data
 Hn[np.diag_indices(n)]-=c*np.array([sum(a[2:]) for a in st])
 absn=np.zeros((n,n));cnt=np.zeros((n,n),dtype=np.uint16)
 for p,q in it.product(range(15),repeat=2):
  if mid[p,q]!=0:
   z=(maps[p].T@maps[q]).tocoo();absn[z.row,z.col]+=abs(mid[p,q]*z.data);cnt[z.row,z.col]+=1
 absn[np.diag_indices(n)]+=c*np.array([sum(a[2:]) for a in st]);cnt[np.diag_indices(n)]+=1
 u=2**-53; Eerr=(cnt.astype(float)+16)*u*2*absn+1e-45
 Eerr=(Eerr+Eerr.T)/2+2*u*absn; Hn=(Hn+Hn.T)/2
 L=cholesky(Hn,lower=True);Bi=solve_triangular(L,np.eye(n),lower=True)
 gam=16*n*2**-52
 Ierr=np.eye(n)-L@Bi; Ibound=abs(Ierr)+gam*(abs(L)@abs(Bi))+1e-300
 e0=2*math.sqrt(np.linalg.norm(Ibound,1)*np.linalg.norm(Ibound,np.inf)); assert e0<1
 lower=.5*(1-e0)**2/np.sum(Bi*Bi)
 Herr=abs(Hn-L@L.T)+gam*(abs(L)@abs(L.T))+Eerr
 upper=4*math.sqrt(np.linalg.norm(Herr,1)*np.linalg.norm(Herr,np.inf))
 print('block',l,'n',n,'entry err',Eerr.max(),'inverse residual',e0,'lower',lower,'upper',upper,'margin',lower-upper,flush=True);assert lower>upper
print('PASS requested N20 complement blocks under binary64 model')
