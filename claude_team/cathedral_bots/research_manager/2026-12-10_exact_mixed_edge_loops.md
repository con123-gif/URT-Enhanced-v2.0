# Exact mixed edge loops
Executed NumPy geometry enumeration and SymPy rational projectors on 10 Dec. All 30 edges, all 16 ordered nonidentity exponent pairs (480 loops). Vertices cyclic permutations (0,±1,±phi); edge distance 2; faces edge triangles; A shared-edge adjacency; P0,Pminus2=N(N^TN)^-1 N^T for nullspaces of A and A+2I; H=sum. Rv cycles five incident faces ordered around outward normal and fixes others. C=Ri^k Rj^l Ri^-k Rj^-l. Compute tr(P C^T H C)/4. Exact results identical across edges:
(1,1),(4,4): 5/6,61/90
(1,4),(4,1): 56/75,34/45
(2,2),(3,3): 3/5,23/30
(2,3),(3,2): 173/300,3/4
all eight mixed pairs: 223/300,13/20.
Uniform mean over 16: first=(2*(5/6+56/75+3/5+173/300)+8*223/300)/16; second=(2*(61/90+34/45+23/30+3/4)+8*13/20)/16 . Mixed ratio 223/195. No fitted parameters. Geometry enumeration floating point, subsequent arithmetic exact. Loop and uniform sampling are model choices. Survival ratios not stationary populations. No Delta prediction. Prior a801a3ad9697d41f08b68b1b751caadbc30b5e82.
Replay code:
```python
import numpy as np
import sympy as s
from itertools import product,combinations
p=(1+5**.5)/2
v=np.array([(0,a,b*p) for a,b in product([-1,1],repeat=2)]+[(b*p,0,a) for a,b in product([-1,1],repeat=2)]+[(a,b*p,0) for a,b in product([-1,1],repeat=2)])
e=lambda i,j: abs(np.linalg.norm(v[i]-v[j])-2)<1e-8
f=[t for t in combinations(range(12),3) if all(e(i,j) for i,j in combinations(t,2))]
A=s.Matrix(20,20,lambda i,j:int(len(set(f[i])&set(f[j]))==2)); I=s.eye(20)
P=[]
for l in [0,-2]:
 N=s.Matrix.hstack(*(A-l*I).nullspace()); P.append(N*(N.T*N).inv()*N.T)
H=sum(P,s.zeros(20)); R=[]
for i in range(12):
 ids=[j for j,t in enumerate(f) if i in t]; n=v[i]/np.linalg.norm(v[i]); u=v[list(f[ids[0]])].mean(axis=0);u-=n*np.dot(n,u);u/=np.linalg.norm(u); w=np.cross(n,u)
 ids.sort(key=lambda j:np.arctan2(v[list(f[j])].mean(axis=0)@w,v[list(f[j])].mean(axis=0)@u))
 r=list(range(20))
 for j in range(5):r[ids[j]]=ids[(j+1)%5]
 R.append(s.Matrix(20,20,lambda a,b:int(a==r[b])))
for k,l in product(range(1,5),repeat=2):
 vals=set()
 for i,j in combinations(range(12),2):
  if not e(i,j):continue
  a,b=R[i]**k,R[j]**l; C=a*b*a.T*b.T
  vals.add(tuple(s.trace(q*C.T*H*C)/4 for q in P))
 print(k,l,sorted(vals))
```
