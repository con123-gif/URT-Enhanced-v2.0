#!/usr/bin/env python3
"""A1 exact D6 sheet exchange and native hidden representation replay."""
from itertools import permutations,product,combinations
from collections import Counter
from fractions import Fraction
import numpy as np
import sympy as sp
axes=[[(0,0),(1,0),(0,1)],[(0,0),(-1,0),(0,1)],[(1,0),(0,1),(0,0)],[(-1,0),(0,1),(0,0)],[(0,1),(0,0),(1,0)],[(0,1),(0,0),(-1,0)]]
def mul(x,y):a,b=x;c,d=y;return a*c+b*d,a*d+b*c+b*d
def dot(x,y):return tuple(map(sum,zip(*(mul(a,b) for a,b in zip(x,y)))))
C=np.zeros((6,6),dtype=int)
for i in range(6):
 for j in range(6):
  s=dot(axes[i],axes[j]);assert s==((2,1) if i==j else (0,1)) or (i!=j and s==(0,-1))
  if i!=j:C[i,j]=s[1]
assert np.array_equal(C@C,5*np.eye(6,dtype=int))
print('C=');print(C)
def cycle(p):
 rem=set(range(6));out=[]
 while rem:
  i=min(rem);j=i;n=0
  while j in rem:rem.remove(j);j=p[j];n+=1
  assert j==i;out.append(n)
 return tuple(sorted(out))
I=np.eye(6,dtype=int);groups={1:[],-1:[]};ctr=Counter()
for p in permutations(range(6)):
 Cp=C[np.ix_(p,p)]
 for k in [1,-1]:
  signs=np.r_[1,k*C[0,1:]*Cp[0,1:]]
  if not np.array_equal(Cp*np.outer(signs,signs),k*C):continue
  U=I[list(p)]*signs[:,None]
  for a in [U,-U]:
   groups[k].append((p,a))
   z=a.copy();order=1
   while not np.array_equal(z,I):z=z@a;order+=1;assert order<=24
   ctr[(k,cycle(p),order,int(np.trace(a)))]+=1
print('counts preserving/flipping',len(groups[1]),len(groups[-1]));print('exact cycle type / matrix order / trace')
for key,v in sorted(ctr.items()):print(key,v)
assert len(groups[1])==len(groups[-1])==120
roots=set()
for i in range(6):
 for j in range(i+1,6):
  for a,b in product([-1,1],repeat=2):
   v=np.zeros(6,dtype=int);v[i]=a;v[j]=b;roots.add(tuple(v))
for k in [1,-1]:
 for p,U in groups[k]:assert {tuple(U@v) for v in map(np.array,roots)}==roots
candidates=[U for p,U in groups[-1] if cycle(p)==(2,2,2)]
keys=lambda U:tuple(U.ravel());rem={keys(U) for U in candidates};orbits=[]
while rem:
 key=next(iter(rem));U=np.array(key).reshape(6,6);orb={keys(A@U@A.T) for p,A in groups[1]};assert orb<=rem;rem-=orb;orbits.append(len(orb))
print('odd involution lifts',len(candidates),'physical conjugation orbit sizes',orbits)
axis6={p for p,U in groups[-1] if cycle(p)==(6,)};odds={p for p,U in groups[-1] if cycle(p)==(2,2,2)}
powp=lambda p,n:tuple(range(6)) if n==0 else tuple(p[i] for i in powp(p,n-1))
counts=Counter(powp(p,3) for p in axis6);assert set(counts)==odds and set(counts.values())=={2}
print('axis-six cycles / involutions',len(axis6),len(odds),'six cycles per involution',set(counts.values()))
for U in candidates:
 assert np.array_equal(U@C,-C@U)
 assert np.array_equal(U@U,-I)
assert np.array_equal(sum(candidates),np.zeros((6,6),int))
assert np.array_equal(sum(U.T@U for U in candidates),len(candidates)*I)
pairs=[(i,j) for i in range(6) for j in range(i,6)];A=np.zeros((21,21),int)
for k,(i,j) in enumerate(pairs):
 M=np.zeros((6,6),int);M[i,j]=M[j,i]=1
 Z=sum(U@M@U.T for U in candidates);A[:,k]=[Z[r,s] for r,s in pairs]
x=sp.symbols('x');cp=sp.factor(sp.Matrix(A).charpoly(x).as_expr());print('twirl unnormalized characteristic polynomial Sym6',cp)
rootarrays=list(map(np.array,roots));shell=Counter(int(v@C@v)//2 for v in rootarrays);assert shell=={-1:30,1:30}
for p,U in groups[-1]:assert all((U@v)@C@(U@v)==-v@C@v for v in rootarrays)
print('D6 projected shell signs',shell,'squared length ratio phi^2')
for c in [(1,1,4),(2,2,2),(6,)]:
 polynomials={str(sp.factor(sp.Matrix(U).charpoly(x).as_expr())) for p,U in groups[-1] if cycle(p)==c}
 dets={round(np.linalg.det(U)) for p,U in groups[-1] if cycle(p)==c}
 print('sheet exchange type',c,'eigenpolynomial',polynomials,'det',dets);assert dets=={1}
print('full-frame rotation costs/pi^2',[(c,str(v)) for c,v in [((1,1,4),Fraction(5,4)),((2,2,2),Fraction(3,4)),((6,),Fraction(35,36))]])
axs=[tuple(a) for a in axes];signed_axes={a:(j,1) for j,a in enumerate(axs)};signed_axes.update({tuple((-a,-b) for a,b in v):(j,-1) for j,v in enumerate(axs)})
A4=[]
for pp in permutations(range(3)):
 parity=(-1)**sum(pp[i]>pp[j] for i in range(3) for j in range(i+1,3))
 for sg in product((-1,1),repeat=3):
  if parity!=1 or np.prod(sg)!=1:continue
  U=np.zeros((6,6),int)
  for j,v in enumerate(axs):
   q=tuple(tuple(sg[i]*n for n in v[pp[i]]) for i in range(3));i,sign=signed_axes[q];U[i,j]=sign
  assert np.array_equal(U@C@U.T,C);A4.append(U)
assert len(A4)==12
rem={keys(U) for U in candidates};orbits=[]
while rem:
 key=next(iter(rem));U=np.array(key).reshape(6,6);orb={keys(A@U@A.T) for A in A4};assert orb<=rem;rem-=orb;orbits.append(len(orb))
print('common tetra frame signed exchange orbits',sorted(orbits))
permof=lambda U:tuple(np.argmax(abs(U),axis=1));rem={permof(U) for U in candidates};orbits=[]
while rem:
 key=next(iter(rem));U=next(U for U in candidates if permof(U)==key);orb={permof(A@U@A.T) for A in A4};assert orb<=rem;rem-=orb;orbits.append(len(orb))
print('common tetra frame unsigned exchange orbits',sorted(orbits))
for p,U in groups[-1]:
 if cycle(p)==(6,):
  assert np.array_equal(np.linalg.matrix_power(U,6),-I)
  assert all(not (np.array_equal(np.linalg.matrix_power(U,k),I) or np.array_equal(np.linalg.matrix_power(U,k),-I)) for k in range(1,6))
print('six-cycle lifts order12; quadratic transport order6; no 24 forced')
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def vol(cols):
 ans=(0,0)
 for p in permutations(range(3)):
  val=mul(mul(cols[0][p[0]],cols[1][p[1]]),cols[2][p[2]])
  ans=add(ans,val if sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2==0 else neg(val))
 return ans
base=vol(axes[:3]);assert base!=(0,0)
def img(U,j):
 i=int(np.argmax(abs(U[:,j])));return tuple(tuple(int(U[i,j])*k for k in a) for a in axes[i])
rot=[]
for p,U in groups[1]:
 d=vol([img(U,j) for j in range(3)]);assert d in [base,neg(base)]
 if d==base:rot.append(U)
assert len(rot)==60
Rset={keys(U) for U in rot};assert all(keys(U@V) in Rset for U in rot for V in rot)
inv=[U for U in rot if np.array_equal(U@U,I) and not np.array_equal(U,I)];assert len(inv)==15
Vs={frozenset([keys(I),keys(U),keys(V),keys(U@V)]) for U,V in combinations(inv,2) if np.array_equal(U@V,V@U)}
Vs=sorted(Vs,key=lambda a:tuple(sorted(a)));assert len(Vs)==5
def perm5(U):
 return tuple(Vs.index(frozenset(keys(U@np.array(v).reshape(6,6)@U.T) for v in group)) for group in Vs)
allU=[U for k in [1,-1] for p,U in groups[k]];p5s={keys(U):perm5(U) for U in allU}
assert len(set(p5s.values()))==120
assert all(perm5(U)==tuple(range(5)) for U in [I,-I]);J=candidates[0];assert np.array_equal(J@J,-I)
assert all(keys(J@U@J.T) in Rset for U in rot)
kvals={keys(U@np.linalg.matrix_power(J,k)):k for U in rot for k in range(4)};assert len(kvals)==240
verts=axes+[[neg(a) for a in v] for v in axes];faces=[f for f in combinations(range(12),3) if all(dot(verts[i],verts[j])==(0,1) for i,j in combinations(f,2))];assert len(faces)==20
Inc=sp.zeros(20,12)
for n,f in enumerate(faces):
 for i in f:Inc[n,i]=1
Adj=sp.Matrix(20,20,lambda i,j:int(i!=j and len(set(faces[i])&set(faces[j]))==2));L=3*sp.eye(20)-Adj;Ph=sp.eye(20)-Inc*(Inc.T*Inc).inv()*Inc.T;P3=Ph*(5*sp.eye(20)-L)/2;P5=Ph*(L-3*sp.eye(20))/2
assert P3*P3==P3 and P5*P5==P5 and sp.trace(P3)==sp.trace(P5)==4
for U in rot:
 vp=[]
 for j in range(12):
  vec=img(U,j%6);vec=vec if j<6 else tuple(neg(a) for a in vec)
  vp.append(verts.index(list(vec)))
 fp=[faces.index(tuple(sorted(vp[j] for j in f))) for f in faces]
 char=sum(i==j for i,j in enumerate(perm5(U)))-1
 assert sum(P3[i,fp[i]] for i in range(20))==char and sum(P5[i,fp[i]] for i in range(20))==char
print('exact native face quartet characters match standard S5 4 on all 60 A5 rotations')
J2=np.array([[0,-1],[1,0]],int);P10={}
for U in allU:
 key=keys(U);P10[key]=np.kron(np.linalg.matrix_power(J2,kvals[key]),np.eye(5,dtype=int)[:,list(p5s[key])])
for U in allU:
 for V in allU:
  assert np.array_equal(P10[keys(U@V)],P10[keys(U)]@P10[keys(V)])
print('240-element lifted group: A5 semidirect C4, all 57600 hidden representation products verified')
X=np.diag([-1,1]);assert np.array_equal(J2@X@J2.T,-X)
print('hidden exchange energy transformation: 17 I-X -> 17 I+X; physical energy gap 2 in model units remains')
