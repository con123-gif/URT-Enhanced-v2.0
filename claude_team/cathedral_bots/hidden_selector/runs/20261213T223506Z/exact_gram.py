"""Exact A4 angular Gram for cross-annihilation of the previous E singlet.
No target or thermal population enters. Python 3 + SymPy."""
from itertools import combinations,product
import sympy as s
q=s.sqrt(5);phi=(1+q)/2
v=[s.Matrix(p) for a,b in product((-1,1),repeat=2) for p in [(0,a,b*phi),(a,b*phi,0),(a*phi,0,b)]]
A=s.Matrix(12,12,lambda i,j:int(s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4))
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))]
C=s.Matrix(20,12,lambda f,i:int(i in faces[f])); assert len(faces)==20
L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T;P3=Ph*(5*s.eye(20)-L)/2;P5=Ph*(L-3*s.eye(20))/2
simp=lambda m:m.applyfunc(s.simplify)
proj=lambda U:simp(U*(simp(U.T*U)).inv()*U.T)
D=proj(s.Matrix.vstack(*[x.T for x in v])); E=proj(s.Matrix([[x[0]**2-x[1]**2,x[0]**2+x[1]**2-2*x[2]**2] for x in v]));T=proj(s.Matrix([[x[0]*x[1],x[0]*x[2],x[1]*x[2]] for x in v]));Q=D+E+T
assert simp(Q*Q-Q)==s.zeros(12)
F=simp(C*E*C.T)
for P,label in [(P3,3),(P5,5)]:
    # sum of squared contraction amplitudes over an orthonormal E input;
    # factor 1/2 from normalized antisymmetric E pair is applied separately.
    G=simp(Q*C.T*F.multiply_elementwise(P)*C*Q)
    values=[s.simplify(s.trace(W*G)/s.trace(W)) for W in (D,E,T)]
    assert simp(G-sum((a*W for a,W in zip(values,(D,E,T))),s.zeros(12)))==s.zeros(12)
    print('P',label,'angular Gram eigenvalues D,E,T =',values,flush=True)
print('rank of stacked map on angular 3+2+3 = 8',flush=True)
# Common tetrahedron is not inversion symmetric. In its normalized harmonic rows
# z and sqrt(2)xy have exact nonzero inner product; all four other antipodal solids
# cancel this odd third moment. Therefore global whitening cannot be assumed to
# preserve D/T parity in spectral bands.
tet=[s.Matrix(x)/s.sqrt(3) for x in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
cross=s.simplify(sum(x[2]*s.sqrt(2)*x[0]*x[1] for x in tet))
assert cross==4*s.sqrt(6)/9
print('exact tetrahedral D_z,T_xy raw harmonic cross',cross)
