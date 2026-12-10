# Native face leakage interference — 2026-12-10
Reconstruction: icosahedron vertices cyclic permutations of (0,±1,±phi); edges distance 2; faces all edge triangles. Face adjacency A joins faces sharing two vertices. Exact characteristic polynomial l^4(l-3)(l-1)^5(l+2)^4(l²-5)^3. P0 and Pminus2 are orthogonal nullspace projectors of A and A+2I, H=P0+Pminus2, Q=I-H. At each vertex order five incident faces cyclically with outward normal. G1 and G2 are oriented unit-weight skew cycle matrices with steps 1 and 2 respectively. Cj=Q Gj H. Sum over 12 vertices.
Exact rational matrix calculation (geometry enumerated numerically, subsequent matrices exact): K1=sum C1^T C1=5 P0+7/3 Pminus2; K2=3 P0+13/3 Pminus2; L=sum(C1^T C2+C2^T C1)=4 P0-4 Pminus2. Each block multiplicity four, remaining twelve zero. Traces 88/3,88/3,0. Kplus=12 P0+8/3 Pminus2; Kminus=4 P0+32/3 Pminus2. General K(a,b)=(5a²+4ab+3b²)P0+(7a²/3-4ab+13b²/3)Pminus2. No fitted parameters used; a,b symbolic, equal sum/difference illustrative, not physical selection. Interference redistributes leakage without changing trace at fixed a²+b². Does not derive Delta or charge. Quadratic leakage is not a stationary population. Need native action to select weights and dynamics.
Replay Python (numpy, sympy):
```python
import sympy as s
import numpy as np
from itertools import product,combinations
p=(1+5**.5)/2
v=np.array([(0,a,b*p) for a,b in product([-1,1],repeat=2)]+[(b*p,0,a) for a,b in product([-1,1],repeat=2)]+[(a,b*p,0) for a,b in product([-1,1],repeat=2)])
e=lambda i,j: abs(np.linalg.norm(v[i]-v[j])-2)<1e-8
f=[t for t in combinations(range(12),3) if all(e(i,j) for i,j in combinations(t,2))]
A=s.Matrix(20,20,lambda i,j:int(len(set(f[i])&set(f[j]))==2))
I=s.eye(20)
P=[]
for l in [0,-2]:
 N=s.Matrix.hstack(*(A-l*I).nullspace()); P.append(N*(N.T*N).inv()*N.T)
H=sum(P,s.zeros(20)); Q=I-H
K=[s.zeros(20) for _ in range(3)]
for i in range(12):
 ids=[j for j,t in enumerate(f) if i in t]; n=v[i]/np.linalg.norm(v[i]); u=v[list(f[ids[0]])].mean(axis=0);u-=n*np.dot(n,u);u/=np.linalg.norm(u); w=np.cross(n,u)
 ids.sort(key=lambda j:np.arctan2(v[list(f[j])].mean(axis=0)@w,v[list(f[j])].mean(axis=0)@u))
 G=[]
 for step in [1,2]:
  g=s.zeros(20)
  for j in range(5):
   a,b=ids[j],ids[(j+step)%5];g[b,a]=1;g[a,b]=-1
  G.append(Q*g*H)
 a,b=G;K[0]+=a.T*a;K[1]+=b.T*b;K[2]+=a.T*b+b.T*a
for k in K+[K[0]+K[1]+K[2],K[0]+K[1]-K[2]]:
 print(k.charpoly().as_expr().factor(),s.trace(k),[s.trace(q*k)/4 for q in P])
```
Prior checkpoint 52f3f704f90577192bbf22e06c4ebfcf85efdc98. Preserve all historical work.
