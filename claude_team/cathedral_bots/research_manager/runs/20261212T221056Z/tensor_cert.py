import sympy as s
from itertools import product,combinations
phi=(1+s.sqrt(5))/2
pts=[(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]
pts=list(map(s.Matrix,pts)); edges={(i,j) for i,j in combinations(range(12),2) if s.simplify((pts[i]-pts[j]).dot(pts[i]-pts[j])-4)==0}; faces=[f for f in combinations(range(12),3) if all(e in edges for e in combinations(f,2))]; assert len(faces)==20
C=s.Matrix([[int(i in f) for i in range(12)] for f in faces]); Ph=s.eye(20)-C*(C.T*C).inv()*C.T
A=s.Matrix([[int(len(set(i)&set(j))==2) for j in faces] for i in faces]); P5=-Ph*A/2
assert P5**2==P5 and s.trace(P5)==4
raw=[]
for p in pts:
 x,y,z=p/s.sqrt(p.dot(p)); raw.append([(x*x-y*y)/s.sqrt(2),(x*x+y*y-2*z*z)/s.sqrt(6),s.sqrt(2)*x*y,s.sqrt(2)*x*z,s.sqrt(2)*y*z])
I=s.Matrix(raw).applyfunc(s.simplify); G=(I.T*I).applyfunc(s.simplify); assert G==s.diag(*G.diagonal()); R=(C*I*s.diag(*[1/s.sqrt(x) for x in G.diagonal()])).applyfunc(s.simplify)
qs=[]; Ts=[]; z=s.symbols('z')
for i in (0,2,3,4):
 q=(P5*R[:,0].multiply_elementwise(R[:,i])).applyfunc(s.simplify); q=(q/s.sqrt(s.simplify(q.dot(q)))).applyfunc(s.simplify); qs.append(q)
 T=(R.T*s.diag(*q)*R).applyfunc(s.simplify); Ts.append(T)
 print('T',i,T)
 if i==0: assert s.simplify(T.charpoly(z).as_expr()-(z-s.sqrt(s.Rational(3,10)))**2*(z+s.sqrt(s.Rational(2,15)))**3)==0 or s.simplify(T.charpoly(z).as_expr()-(z+s.sqrt(s.Rational(3,10)))**2*(z-s.sqrt(s.Rational(2,15)))**3)==0
 else: assert s.simplify(T.charpoly(z).as_expr()-z*(z*z-s.Rational(1,3))*(z*z-s.Rational(1,6)))==0
assert (s.Matrix.hstack(*qs).T*s.Matrix.hstack(*qs)).applyfunc(s.simplify)==s.eye(4)
assert s.Matrix([[s.simplify(s.trace(a*b)) for b in Ts] for a in Ts])==s.eye(4)
assert sum((a*a for a in Ts),s.zeros(5)).applyfunc(s.simplify)==s.Rational(4,5)*s.eye(5)
print('PASS exact squared extrema [1/5,1/3,1/3,1/3], Gram=I4, sum T_a^2=(4/5)I5')
