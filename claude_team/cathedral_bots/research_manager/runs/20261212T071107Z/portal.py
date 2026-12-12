"""Exact reduced cubic portal and charge-one composite; no target data.
Run from directory containing pinned nov7.py. SymPy, NumPy, SciPy.
"""
import sympy as s
import numpy as np
from pathlib import Path
from itertools import combinations
src=Path('nov7.py').read_text().split('# The same 64 histories')[0]
exec('\n'.join(x for x in src.splitlines() if not x.startswith(('Delta=','eta='))))
import sympy as s
# Exact icosahedral incidence and exact vertex projectors. For coordinates
# in Q(sqrt5), the normalized coordinate Gram has scalar denominator.
C=s.Matrix(C.astype(int)); L=s.Matrix(Lface.astype(int)); I=s.eye(12)
H=s.eye(20)-C*(C.T*C).inv()*C.T
P={3:H*(5*s.eye(20)-L)/2,5:H*(L-3*s.eye(20))/2}
q=(1+s.sqrt(5))/2
X=s.Matrix([[0,a,b*q] for a,b in product((-1,1),repeat=2)]+[[a,b*q,0] for a,b in product((-1,1),repeat=2)]+[[a*q,0,b] for a,b in product((-1,1),repeat=2)])
simp=lambda A:A.applyfunc(s.simplify)
D=simp(X*(X.T*X).inv()*X.T)
J=s.zeros(12)
for i,j in pairs:J[i,j]=J[j,i]=1
V={1:D,2:(I+J)/2-s.ones(12)/12}
assert simp(V[1]*V[2])==s.zeros(12)
for a in V: assert simp(V[a]*V[a]-V[a])==s.zeros(12)
print('ranks', {a:v.trace() for a,v in V.items()})
# derivative of h=z^T C^T P C z; stripped factor 2. Gram over hidden
# quartet and input harmonic is output projection of C^T [P_h hadamard C P_b C^T] C.
for h in P:
 for b in V:
  for a in V:
   G=simp(V[a]*C.T*P[h].multiply_elementwise(simp(C*V[b]*C.T))*C*V[a])
   lam=s.simplify(s.trace(G)/s.trace(V[a]));assert simp(G-lam*V[a])==s.zeros(12)
   print('hidden',h,'input',b,'output',a,'lambda',lam,'total',s.trace(G))
# Full 12-site complementary harmonics; source to 3-prime or uniform?
V[0]=s.ones(12)/12;V[3]=(I-J)/2-V[1]
for h in P:
 for b in (1,2):
  for a in (0,3):
   G=simp(V[a]*C.T*P[h].multiply_elementwise(simp(C*V[b]*C.T))*C*V[a]);lam=s.simplify(s.trace(G)/s.trace(V[a]));assert simp(G-lam*V[a])==s.zeros(12)
   print('unprojected hidden',h,'input',b,'output',a,'lambda',lam)
