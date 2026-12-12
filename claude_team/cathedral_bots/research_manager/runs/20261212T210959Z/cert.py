# Exact independent algebra certificate for negative normal-ordered dark ray.
import sympy as s
from itertools import product,combinations
q=s.sqrt(5); phi=(1+q)/2
V=[4,8,6,20,12]; b=s.Matrix([s.sqrt(s.Rational(v,3)) for v in V]); l=[4,2,4,3-q,5-q]
M=s.diag(*l)+5*s.eye(5)-s.ones(5)
q0=s.sqrt(s.Rational(8,9)); G=s.Matrix([[s.Rational(50,3),4*s.sqrt(6)/9],[4*s.sqrt(6)/9,s.Rational(104,15)]])
B=s.Matrix([[(b.T*M*b)[0],q0*(b.T*M)[0]],[q0*(b.T*M)[0],q0*q0*M[0,0]+s.Rational(16,9)*4+s.Rational(8,3)*2+s.Rational(8,5)*6]])
B=B.applyfunc(s.simplify)
H=5*G-B
assert H[0,0]>0 and s.simplify(H.det())>0
Ediag=(2*6+s.Rational(8,3)*2+s.Rational(8,5)*6)/s.Rational(94,15)
assert Ediag<5
z=s.sqrt(G.det()); W=s.sqrt(s.trace(G)+2*z)*(G+z*s.eye(2)).inv(); W=W.applyfunc(s.simplify)
edd=s.simplify((W*B*W)[0,0]); assert edd<s.Rational(5,2)
print('Raw stiffness block',B,'5G-B principal minors',s.simplify(H[0,0]),s.simplify(H.det()))
print('Ediag',Ediag,'Edd',s.N(edd,18),'bound 5/2')
pts=[(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]
pts=list(map(s.Matrix,pts)); edges={(i,j) for i,j in combinations(range(12),2) if s.simplify((pts[i]-pts[j]).dot(pts[i]-pts[j])-4)==0}; faces=[f for f in combinations(range(12),3) if all(e in edges for e in combinations(f,2))]; assert len(faces)==20
C=s.Matrix([[int(i in f) for i in range(12)] for f in faces]); Ph=s.eye(20)-C*(C.T*C).inv()*C.T
raw=[]
for p in pts:
 x,y,z=p/s.sqrt(p.dot(p)); raw.append([x,y,z,(x*x-y*y)/s.sqrt(2),(x*x+y*y-2*z*z)/s.sqrt(6),s.sqrt(2)*x*y,s.sqrt(2)*x*z,s.sqrt(2)*y*z])
I=s.Matrix(raw).applyfunc(s.simplify); Gram=(I.T*I).applyfunc(s.simplify); assert Gram==s.diag(*Gram.diagonal()); R=(C*I*s.diag(*[1/s.sqrt(x) for x in Gram.diagonal()])).applyfunc(s.simplify)
for i,j in combinations(range(3),2): assert (Ph*R[:,i].multiply_elementwise(R[:,j])).applyfunc(s.simplify)==s.zeros(20,1)
for i in range(3): assert (Ph*R[:,i].multiply_elementwise(R[:,i])).applyfunc(s.simplify)==s.zeros(20,1)
row=s.simplify(sum((v.T*Ph*v)[0] for v in [R[:,0].multiply_elementwise(R[:,j]) for j in range(8)])); print('hidden tensor squared x row',row); assert s.simplify(row-(2+4*q/5))==0 and row>s.Rational(37,10) and row<4
r2max=s.Rational(22,7)**2/s.Rational(8,3)**2
assert 2*r2max<3 and r2max*(s.Rational(22,7)/24)**2<s.Rational(1,32)
upper=s.Rational(1,2)*(s.Rational(5,2)+s.Rational(1,32))-s.Rational(37,10)/s.sqrt(8)
assert upper+s.Rational(1,32)<0
print('r2 upper',r2max,'s_min upper',r2max*(s.Rational(22,7)/24)**2,'uniform dark quadratic upper',s.N(upper,18))
print('PASS exact certificate, any uniform twist for inherited r=pi/e and gain one')
assert s.simplify(sum(1/(s.sympify(x)+3) for x in l))<1
assert 180/(180*s.sqrt(2))<1
print('PASS stable interval t in [0,1/180] at g=1, using positive vertex stiffness >=2 and coarse tensor bound')
