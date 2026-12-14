from pathlib import Path
# Reuse exact generation source construction and exact color enumeration.
exec(Path(__file__).with_name('exact_generation.py').read_text().split("for label,state in [('single',a/s.sqrt(a.dot(a)))")[0])
exec(Path(__file__).with_name('color_dark.py').read_text().split('# X is dodecahedral')[1].split('# Exact Q161 source')[0].split('\n',1)[1])
Pvertex5=(s.eye(12)+opp)/2-s.ones(12)/12
source=sm(s.Matrix.vstack(Pvertex5*C.T,P3,P5)*s.Matrix.hstack(*sf));assert source*s.ones(30,1)==s.zeros(source.rows,1)
from sympy.polys.matrices import DomainMatrix
def rank(A):return DomainMatrix.from_Matrix(sm(A),extension=True).rank()
print('exact combined mean source rank',rank(source));B=s.Matrix.hstack(*X.nullspace());assert B.shape==(30,10)
for c,_,_ in orbits:
 Re=s.diag(*[1 if k==0 else -s.Rational(1,2) for k in c]); Im=s.diag(*[0 if k==0 else 1 if k==1 else -1 for k in c])
 J=s.Matrix.hstack(source*Re*B,source*Im*B)
 print('color representative Jacobian rank',rank(J),'CP9 tangent null dim',18-rank(J))
