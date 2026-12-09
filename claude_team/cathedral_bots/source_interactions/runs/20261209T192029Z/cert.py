import itertools as it
import numpy as np
import sympy as s
from collections import Counter
phi=(1+np.sqrt(5))/2
# Same 120 icosians, order-ten subgroup and class-12 right hops as Q55.
def qmul(p,q):
 a,u=p[0],p[1:]; b,v=q[0],q[1:]
 return np.r_[a*b-u@v,a*v+b*u+np.cross(u,v)]
G=[]
for i in range(4):
 for sign in (1,-1):
  x=np.zeros(4);x[i]=sign;G.append(x)
for signs in it.product((1,-1),repeat=4):G.append(np.array(signs)/2)
base=[0,1,phi,1/phi]
for p in it.permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 for signs in it.product((1,-1),repeat=3):
  sg=iter(signs);G.append(np.array([0 if base[j]==0 else base[j]*next(sg)/2 for j in p]))
G=np.array(G); key=lambda q:tuple(np.round(q,9)+0.0); index={key(q):i for i,q in enumerate(G)}
assert len(index)==120
M=np.array([[index[key(qmul(a,b))] for b in G] for a in G]); ident=index[key([1.,0,0,0])]
def cyclic(j):
 a=[ident];k=M[ident,j]
 while k!=ident:a.append(k);k=M[k,j]
 return a
z=next(j for j in range(120) if len(cyclic(j))==10); Z=cyclic(z); w=np.exp(2j*np.pi/10)
reps=[];seen=set()
for j in range(120):
 if j not in seen:reps.append(j);seen.update(M[j,Z])
assert len(reps)==12 and len(seen)==120
C=[j for j in range(120) if abs(2*G[j,0]-phi)<1e-10];assert len(C)==12
L=12*np.eye(120)
for j in C:L[np.arange(120),M[:,j]]-=1
assert np.array_equal(L,L.T)
# Exact character arithmetic: scalar x=2 Re(g), SU2 Chebyshev chars; 4=2 times 2prime.
p=(1+s.sqrt(5))/2; vals=[-2,-p,-1,1-p,0,p-1,1,p,2]
counts=Counter(min(range(len(vals)),key=lambda k:abs(float(vals[k])-2*q[0])) for q in G)
assert list(counts[k] for k in range(9))==[1,12,20,12,30,12,20,12,1]
def conj(x):return x.subs(s.sqrt(5),-s.sqrt(5)) if hasattr(x,'subs') else x
def ch(x):
 x=s.sympify(x);y=conj(x)
 return [1,x,y,x*x-1,y*y-1,x*y,x**3-2*x,x**4-3*x*x+1,x**5-4*x**3+3*x]
names=['1','2','2prime','3','3prime','4','4spin','5','6']
chars=s.Matrix([ch(x) for x in vals]); gram=(chars.T*s.diag(*[counts[k] for k in range(9)])*chars/120).applyfunc(s.simplify);assert gram==s.eye(9)
prod=(chars.T*s.diag(*[counts[k] for k in range(9)])*s.Matrix([ch(x)[5]*ch(x)[1] for x in vals])/120).applyfunc(s.simplify)
assert list(prod)==[0,0,1,0,0,0,0,0,1];print('exact 4 tensor 2:',dict(zip(names,map(int,prod))))
# Frobenius reciprocity: multiplicity is dimension of right-Z10 weight n in irrep.
# Compute exact cyclotomic sums as real cosine pair, character values from scalar of subgroup elements.
for n in (1,2,3,4,5):
 a=[]
 for j in range(9):
  v=s.simplify(sum(ch(vals[min(range(9),key=lambda k:abs(float(vals[k])-2*G[g,0]))])[j]*s.cos(s.pi*n*t/5) for t,g in enumerate(Z))/10)
  assert v.is_Integer or isinstance(v,int);a.append(int(v))
 print('exact sheet',n,dict(zip(names,a)))
 if n==1:assert a==[0,1,0,0,0,0,1,0,1]
 if n==3:assert a==[0,0,1,0,0,0,1,0,1]
 if n==5:assert a==[0,0,0,0,0,0,0,0,2]
# Class-12 Casimir energies from characters.
for j in (1,2,6,8):print('exact energy',names[j],s.simplify(12-12*ch(p)[j]/ch(2)[j]))
# Numerical native kinetic and coherent spinor multiplication.
def rep(q):
 a,b,c,d=q;return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
D=np.array([rep(q) for q in G]);assert max(np.linalg.norm(D[M[i]]-D[i]@D) for i in range(120))<1e-12
E={}
for sign in (-1,1):
 _,_,v=np.linalg.svd(D[z]-w**(-sign)*np.eye(2)); E[sign]=v[-1].conj();assert np.linalg.norm(D[z]@E[sign]-w**(-sign)*E[sign])<1e-12
assert abs(np.vdot(E[1],E[-1]))<1e-12
B={};H={}
for n in range(-5,6):
 b=np.zeros((120,12),complex)
 for j,r in enumerate(reps):b[M[r,Z],j]=w**(-n*np.arange(10))/np.sqrt(10)
 B[n]=b;H[n]=b.conj().T@L@b
 assert np.linalg.norm(L@b-b@H[n])<1e-11
for n in (2,-2,4,-4):
 e,u=np.linalg.eigh(H[n]);U=u[:,abs(e-15)<1e-9];assert U.shape==(12,4)
 gram=[];maps={}
 for sign in (-1,1):
  m=n+sign; spin=D@E[sign]; F=B[n]@U
  X=np.einsum('gi,ga->gia',F,spin).reshape(120,8);T=B[m].conj().T@X
  assert np.linalg.norm(X-B[m]@T)<1e-12
  g=T.conj().T@T;gram.append(g);maps[m]=T
  small=(abs(m)==1 or abs(m)==5); target=[0]*2+[2/3]*6 if small else [1/3]*6+[1]*2
  assert np.max(abs(np.linalg.eigvalsh(g)-target))<1e-12
  assert abs(np.trace(g)-4)<1e-12
  print('n,m',n,m,'Gram eig',np.round(np.linalg.eigvalsh(g),12).tolist())
 assert np.linalg.norm(sum(gram)-np.eye(8))<1e-12
 K=sum(T.conj().T@H[m]@T for m,T in maps.items())
 assert np.max(abs(np.linalg.eigvalsh(K)-([14]*6+[12+6/phi]*2)))<1e-11
 print('combined kinetic eig',np.round(np.linalg.eigvalsh(K),12).tolist())
 if n!=2:continue
 T=maps[1];v,u=np.linalg.eigh(T.conj().T@T);V=np.sqrt(1.5)*T@u[:,v>0.5];P=V@V.conj().T
 assert np.linalg.norm(V.conj().T@V-np.eye(6))<1e-12
 assert np.linalg.norm(H[1]@V-14*V)<1e-11
 assert np.max(abs(np.diag(P)-0.5))<1e-12
 leakage=sum(np.linalg.norm((np.eye(12)-P)[:,i,None]@V[i,None,:])**2 for i in range(12));assert abs(leakage-3)<1e-12
 # local charge rotation, both Ward orders and source co-rotation, actual nonzero hopping.
 A=H[1];edges=[(i,j) for i in range(12) for j in range(i+1,12) if abs(A[i,j])>1e-10];assert len(edges)==30
 S=np.zeros((12,30));d1=[];d2=[]
 for k,(i,j) in enumerate(edges):
  S[i,k]=1;S[j,k]=-1;X=np.zeros_like(A);Y=X.copy();X[i,j]=1j*A[i,j];X[j,i]=X[i,j].conj();Y[i,j]=-A[i,j];Y[j,i]=Y[i,j].conj();d1.append(X);d2.append(Y)
 comm=lambda X,Y:X@Y-Y@X
 Q=np.eye(12);err1=err2=0
 for i in range(12):
  qi=np.diag(Q[i]);err1=max(err1,np.linalg.norm(np.einsum('k,kij->ij',S[i],d1)-1j*comm(qi,A)))
  for j in range(12):err2=max(err2,np.linalg.norm(np.einsum('k,kij->ij',S[i]*S[j],d2)+comm(qi,comm(np.diag(Q[j]),A))))
 assert max(err1,err2)<1e-12
 print('unit sheet site projection trace',np.diag(P).real.round(12).tolist(),'summed leakage',leakage,'Ward residuals',err1,err2)
print('ALL ASSERTIONS PASSED')
