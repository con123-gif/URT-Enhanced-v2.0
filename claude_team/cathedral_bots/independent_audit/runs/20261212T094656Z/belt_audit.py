import itertools as it
from collections import Counter
import numpy as np
import sympy as s
from scipy.linalg import expm
# Doubled quaternion coordinates in Z[phi], phi^2=phi+1.
Z=(0,0); O=(1,0); T=(2,0); P=(0,1); R=(-1,1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def total(v): return tuple(map(sum,zip(*v)))
def dot(a,b): return total([mul(x,y) for x,y in zip(a,b)])
def qmul(a,b):
 w,x,y,z=a; W,X,Y,Zz=b
 terms=[[(w,W,1),(x,X,-1),(y,Y,-1),(z,Zz,-1)],[(w,X,1),(x,W,1),(y,Zz,1),(z,Y,-1)],[(w,Y,1),(x,Zz,-1),(y,W,1),(z,X,1)],[(w,Zz,1),(x,Y,1),(y,X,-1),(z,W,1)]]
 c=[total([mul(u,v) if sign==1 else neg(mul(u,v)) for u,v,sign in row]) for row in terms]
 assert all(a%2==0 and b%2==0 for a,b in c)
 return tuple((a//2,b//2) for a,b in c)
verts=set()
for i in range(4):
 for sg in (1,-1): verts.add(tuple(T if j==i and sg==1 else neg(T) if j==i else Z for j in range(4)))
for signs in it.product((1,-1),repeat=4): verts.add(tuple(O if a==1 else neg(O) for a in signs))
for perm in it.permutations(range(4)):
 if sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2: continue
 for signs in it.product((1,-1),repeat=3):
  base=[Z]+[x if sg==1 else neg(x) for x,sg in zip((O,P,R),signs)]
  verts.add(tuple(base[i] for i in perm))
verts=sorted(verts); ix={v:i for i,v in enumerate(verts)}; assert len(verts)==120
assert all(dot(v,v)==(4,0) for v in verts)
A=np.array([[dot(v,w)==(0,2) for w in verts] for v in verts],int); assert np.all(A.sum(1)==12)
assert all(qmul(v,w) in ix for v in verts for w in verts)
g=next(v for v in verts if v[0]==P); one=(T,Z,Z,Z); powers=[one]
for k in range(1,11): powers.append(qmul(powers[-1],g))
assert len(set(powers[:10]))==10 and powers[10]==one
unseen=set(verts); orbits=[]
while unseen:
 v=min(unseen); orb=[qmul(v,p) for p in powers[:10]]; orbits.append(orb); unseen.difference_update(orb)
B=np.array([[[A[ix[a[0]],ix[b[j]]] for b in orbits] for a in orbits] for j in range(10)])
for a,b in it.product(range(12),repeat=2):
 for j,k in it.product(range(10),repeat=2): assert A[ix[orbits[a][j]],ix[orbits[b][k]]]==B[(k-j)%10,a,b]
H=B.sum(0); I=np.eye(12,dtype=int); C=(H-2*I)//2
assert np.array_equal(H,2*I+2*C) and np.all(C.sum(1)==5)
anti=[next(j for j in range(12) if j!=i and C[i,j]==0 and (C@C)[i,j]==0) for i in range(12)]
belts=[]
for S0 in it.combinations(range(12),6):
 if any(anti[i] not in S0 for i in S0): continue
 sub=C[np.ix_(S0,S0)]
 if not np.all(sub.sum(1)==2): continue
 order=[S0[0]]
 while len(order)<6:
  nxt=[j for j in S0 if j not in order and C[order[-1],j]]
  if not nxt: break
  order.append(nxt[0])
 if len(order)==6: belts.append(order)
assert len(belts)==10
# Exact lower bounds on complex cyclotomic ranks by evaluation in F_101.
prime=101; root=next(r for r in range(2,prime) if pow(r,10,prime)==1 and pow(r,5,prime)!=1 and pow(r,2,prime)!=1)
assert (root**4-root**3+root**2-root+1)%prime==0
def rankmod(M):
 a=np.array(M,dtype=np.int64)%prime; r=0
 for j in range(a.shape[1]):
  q=next((q for q in range(r,len(a)) if a[q,j]),None)
  if q is None: continue
  a[[r,q]]=a[[q,r]]; a[r]=a[r]*pow(int(a[r,j]),-1,prime)%prime
  for i in range(r+1,len(a)): a[i]=(a[i]-a[i,j]*a[r])%prime
  r+=1
  if r==len(a): break
 return r
frame12=np.zeros((12,12),int); records=[]
for k in range(10):
 hk=sum(pow(root,k*j,prime)*B[j] for j in range(10))%prime
 ranks=[]
 for S in belts:
  out=sorted(set(range(12))-set(S)); L=hk[np.ix_(out,S)]
  ranks.append(rankmod(L))
  if k==0:
   # Two exact real null vectors, spanning 120-degree plane.
   v=np.array([1,-1,0]*2); w=np.array([1,0,-1]*2)
   assert np.all(H[np.ix_(out,S)]@v==0) and np.all(H[np.ix_(out,S)]@w==0)
   assert np.all(H[np.ix_(S,S)]@v==0) and np.all(H[np.ix_(S,S)]@w==0)
   frame12[np.ix_(S,S)]+=np.array([[2 if (i-j)%3==0 else -1 for j in range(6)] for i in range(6)])
  if k==5: assert np.array_equal(sum((-1)**j*B[j] for j in range(10)),-2*I)
 records.append(sorted(set(ranks)))
assert records==[[4],[6],[6],[6],[6],[0],[6],[6],[6],[6]]
# frame12 is 6 times sum of orthogonal plane projectors.
P24=(C-5*I)@(C@C-5*I); assert np.array_equal(4*frame12,4*P24) # sum=4P, P=P24/24
assert np.array_equal(P24@P24,24*P24) and np.trace(P24)==120
print('vertices, cosets, belts, modular root:',len(verts),len(orbits),len(belts),root)
print('exact ranks by winding:',records,'frame projector rank:',np.trace(P24)//24)
# New test: phase coherence readout with partial projective dephasing.
# All states prepared in a dark plane; site dephasing has probability p.
# Exact formula rho_p=(1-p)rho+p diag(rho). Survival P_S=1-p*(1-S_diag(t)).
S=belts[0]; out=sorted(set(range(12))-set(S)); psi=np.zeros(12,complex); psi[S]=np.exp(2j*np.pi*np.arange(6)/3)/np.sqrt(6)
assert np.linalg.norm(H@psi)<1e-12
rho=np.outer(psi,psi.conj()); diag=np.diag(np.diag(rho)); L=H[np.ix_(out,S)]
assert np.trace(L.T@L)==72
print('leakage coefficient after total dephasing:',np.trace(L.T@L)/6)
for t in (.001,.01,.1,.5,1.):
 U=expm(-1j*t*H); ld=np.trace((U@diag@U.conj().T)[np.ix_(out,out)]).real
 vals=[]
 for p in (0,.25,.5,1):
  lp=np.trace((U@((1-p)*rho+p*diag)@U.conj().T)[np.ix_(out,out)]).real
  assert abs(lp-p*ld)<1e-12; vals.append(float(lp))
 print('t, leakage p=0,1/4,1/2,1:',t,vals)
# Exact coefficient of t^4 in total dephased leakage, from integer H powers.
H2=H@H; H3=H2@H; a=H[np.ix_(out,S)]; b=H2[np.ix_(out,S)]; c=H3[np.ix_(out,S)]
coef=s.Rational(int((b*b).sum()),24)-s.Rational(int((a*c).sum()),18)
print('total dephased t^4 coefficient:',coef)
# Distinct coherent dark-plane mixtures can share same site probabilities but different current.
for weight in (0,.25,.5,.75,1):
 state=weight*rho+(1-weight)*rho.conj(); j=2*H[S[0],S[1]]*state[S[1],S[0]].imag
 assert np.max(abs(np.diag(state)-np.diag(rho)))<1e-12
 print('chirality mixture, signed current:',weight,float(j))
print('PASS; no measured data or native kinetic identification')
# Continuous monitoring vs a single dephasing pulse. The generator is
# L(rho)=-i[H,rho]+gamma*(diag(rho)-rho). Rate gamma is diagnostic, not selected.
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import csr_matrix
n=12; I=np.eye(n); project=np.diag(np.eye(n).reshape(-1));
Q=-1j*(np.kron(H,I)-np.kron(I,H.T))
for gamma in (.25,1,4):
 G=Q+gamma*(project-np.eye(n*n)); state=rho.reshape(-1)
 derivatives=[]; d=state.copy()
 for k in range(1,4):
  d=G@d; derivatives.append(np.trace(d.reshape(n,n)[np.ix_(out,out)]).real)
 assert np.allclose(derivatives,[0,0,24*gamma],atol=1e-11)
 for t in (.001,.01,.1):
  u=expm_multiply(csr_matrix(t*G),state).reshape(n,n); leak=np.trace(u[np.ix_(out,out)]).real
  print('continuous rate/time/leak/(4 rate t^3):',gamma,t,leak,leak/(4*gamma*t**3))
print('continuous cubic coefficient = 4*gamma; single pulse quadratic = 12*p')
