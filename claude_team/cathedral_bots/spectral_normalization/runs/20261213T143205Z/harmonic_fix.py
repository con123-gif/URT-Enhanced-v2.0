from fractions import Fraction as F
from itertools import product
Dphys=[(F(0),F(1),F(0),F(0)),(F(0),F(0),F(1),F(0)),(F(0),F(0),F(0),F(1))]+[(F(1),*b) for b in product((F(1,2),F(-1,2)),repeat=3)]
Gram=[[sum(v[i]*v[j] for v in Dphys) for j in range(4)] for i in range(4)]
assert Gram==[[F(8 if i==0 else 3) if i==j else F(0) for j in range(4)] for i in range(4)]
for ref in Dphys[3:]:
 vals=[sum(v[i]*ref[i]/Gram[i][i] for i in range(4)) for v in Dphys]
 assert sum(abs(x) for x in vals[:3])==F(1,2)
 assert sum(abs(x) for x in vals[3:])==F(5,4)
assert 27+F(212,2)+F(5,4)*27<168
print('Exact harmonic correction: spatial l1=1/2, temporal l1=5/4, projected derivative <168')
code=open('replay.py').read(); assert code.count('center=21*C+27')==1
exec(compile(code.replace('center=21*C+27','center=21*C+168'),'corrected_replay.py','exec'))
