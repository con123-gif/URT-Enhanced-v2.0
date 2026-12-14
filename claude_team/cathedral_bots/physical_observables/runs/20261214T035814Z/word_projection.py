import sympy as s
import numpy as np
from itertools import combinations,product
from collections import Counter
from scipy.spatial import ConvexHull
phi=(1+5**.5)/2
v=np.array([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])
faces=sorted(tuple(sorted(f)) for f in ConvexHull(v).simplices)
edges=sorted(set(e for f in faces for e in combinations(f,2)))
words=[a for a in product((1,-1),repeat=12) if sum(a)==4 and sum(a[i]*a[j] for i,j in edges)==-6];assert len(words)==30
A=s.Matrix(30,30,lambda i,j:int(sum(a!=b for a,b in zip(words[i],words[j]))==2));assert all(sum(A.row(i))==4 for i in range(30))
tri=[t for t in combinations(range(30),3) if all(A[i,j] for i,j in combinations(t,2))];X=s.Matrix([[int(i in t) for i in range(30)] for t in tri]);assert X.shape==(20,30);assert X.T*X==2*s.eye(30)+A
P=s.eye(30)-X.T*(X*X.T).inv()*X;assert P*P==P and P.trace()==10
print('P diagonal',set(P[i,i] for i in range(30)),'P edge offdiagonal',set(P[i,j] for i,j in combinations(range(30),2) if A[i,j]))
print('P entry counts',Counter(P)); print('single canonical state probabilities',Counter(s.factor(3*P[i,0]**2) for i in range(30)))
print('pair spectrum upper/lower counts',Counter((s.Rational(1,3)+abs(P[i,j]),s.Rational(1,3)-abs(P[i,j])) for i,j in combinations(range(30),2)))
i,j=next((i,j) for i,j in combinations(range(30),2) if A[i,j]);a,b=P[:,i],P[:,j];print('first adjacent pair indices',i,j,'overlap',P[i,j]);w=a-b;assert w.dot(w)==1;print('pair optimal probabilities',Counter(x*x for x in w)); print('pair weight',w[i]**2+w[j]**2,'max single weight',max(x*x for x in w)); print('opposite pair probe state',Counter(s.factor(x*x/(a+b).dot(a+b)) for x in a+b));
B=v[list(faces[0])].T; rots=[]
for f in faces:
 for k in range(3):
  from itertools import permutations
  for g in permutations(f):
   R=v[list(g)].T@np.linalg.inv(B)
   if np.linalg.det(R)<.99 or np.linalg.norm(R.T@R-np.eye(3))>1e-8:continue
   perm=tuple(np.argmin(np.linalg.norm(v-x,axis=1)) for x in v@R.T)
   if max(np.linalg.norm(v[perm[k]]-x) for k,x in enumerate(v@R.T))<1e-8 and perm not in rots:rots.append(perm)
assert len(rots)==60
lookup={a:i for i,a in enumerate(words)}; perms=[]
for r in rots:
 inv=np.argsort(r);p=tuple(lookup[tuple(np.asarray(a)[inv])] for a in words);assert P.extract(p,p)==P;perms.append(p)
for label,state in [('single',a),('edgepair',w)]:
 prob=[x*x for x in state]; print(label,'probability stabilizer',sum(all(prob[k]==prob[p[k]] for k in range(30)) for p in perms),'projective stabilizer',sum(state.extract(p,[0]) in (state,-state) for p in perms));
# Q161 raw generation channels; separate quantum expectation of diagonal word operators.
C=np.array([[int(j in f) for j in range(12)] for f in faces],float); L=3*np.eye(20)-np.array([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]);Ph=np.eye(20)-C@np.linalg.inv(C.T@C)@C.T;P3=Ph@(5*np.eye(20)-L)/2;P5=Ph@(L-3*np.eye(20))/2
K=C.T@(P3*P5)@C;vals,U=np.linalg.eigh(K);Ul=U[:,(vals>1e-8)&(vals<.1)];Uh=U[:,vals>.1];O=[]
for f in faces:
 i0,j0,k0=f
 if np.linalg.det(v[list(f)])<0:j0,k0=k0,j0
 m=np.zeros((12,12))
 for a0,b0 in ((i0,j0),(j0,k0),(k0,i0)):m[a0,b0]=1;m[b0,a0]=-1
 O.append(m)
T=np.stack([Ul.T@o@Uh for o in O],axis=2);cen=np.array([v[list(f)].sum(0) for f in faces]);W=np.zeros((20,20))
for i0,f in enumerate(faces):
 for j0,g in enumerate(faces):
  val=sum(v[k]@np.cross(cen[i0],cen[j0]) for k in set(f)&set(g));W[i0,j0]=np.sign(val) if abs(val)>1e-10 else 0
assert np.linalg.norm(W@W+15*Ph)<1e-10
op=np.array([[int(np.linalg.norm(v[i0]+v[j0])<1e-10) for j0 in range(12)] for i0 in range(12)]);Pl=v@np.linalg.inv(v.T@v)@v.T+(np.eye(12)+op)/2-np.ones((12,12))/12
Ys=[]
for word in words:
 f=(C@Pl@np.array(word))**2;Ys.append([Ul.T@np.diag(C.T@f)@Uh,T@(P3@f),T@(W@P5@f)/np.sqrt(15)])
Ys=np.array(Ys);assert np.max(abs(np.sum(Ys**2,axis=(2,3))-np.array([276/125,48/5,16/5])))<1e-10
for label,state in [('single',a/s.sqrt(a.dot(a))),('edgepair',w)]:
 p=np.array([float(k*k) for k in state]);Y=np.einsum('i,iabc->abc',p,Ys);print(label,'mean squared HS norms',np.sum(Y**2,axis=(1,2)))
 aa=np.einsum('i,ijk->jk',np.array([1,1,1j]),Y);bb=np.einsum('i,ijk->jk',np.array([1,-1j,1]),Y)
 ma,Ua=np.linalg.eigh(aa@aa.conj().T);mb,Ub=np.linalg.eigh(bb@bb.conj().T);mix=Ua.conj().T@Ub;J=np.imag(mix[0,0]*mix[1,1]*mix[0,1].conj()*mix[1,0].conj());print(label,'J diagnostic',J,'singular squares',ma,mb,'overlap squared',abs(mix)**2);print('rank-one eigenprojector overlap same ordered poles',np.diag(abs(mix)**2))
