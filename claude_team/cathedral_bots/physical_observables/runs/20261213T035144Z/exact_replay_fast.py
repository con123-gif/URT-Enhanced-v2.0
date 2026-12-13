import sympy as s
from itertools import product,combinations
q=s.sqrt(5); j=s.I*s.sqrt(3); F=s.QQ.algebraic_field(q,j); conv=F.from_sympy
p=(1+q)/2; w=(-1+j)/2
v=[(0,a,b*p) for a,b in product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in product((-1,1),repeat=2)]
E=[(i,k) for i,k in combinations(range(12),2) if s.expand(sum((x-y)**2 for x,y in zip(v[i],v[k])))==4]
faces=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]; C=s.Matrix(20,12,lambda i,k:int(k in faces[i])); L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2)); P=s.eye(20)-C*(C.T*C).inv()*C.T; P3=P*(5*s.eye(20)-L)/2; P5=P*(L-3*s.eye(20))/2
vf=[[conv(s.sympify(x)) for x in r] for r in v]; wf=conv(w)
D=[x+wf*y+wf**2*z for x,y,z in vf]; O=[y*z+wf*x*z+wf**2*x*y for x,y,z in vf]; U=[x*x+wf*y*y+wf**2*z*z for x,y,z in vf]
face=lambda x:[sum((x[i] for i in f),F.zero) for f in faces]
D1,O1,U1=map(face,(D,O,U))
def proj(P,x,y):
 v=[a*b for a,b in zip(x,y)]; return [sum((F.convert(P[i,k])*v[k] for k in range(20)),F.zero) for i in range(20)]
H3=[2*x for x in proj(P3,D1,O1)]; H5=proj(P5,O1,O1)
a=conv((23+11*q-(q+1)*j)/(2*(-3*q-6+(2+q)*j))); b=conv(2*(6+3*q+j)/((q+3)*(1+j)))
assert [2*x for x in proj(P3,D1,U1)]==[a*x for x in H3]
assert [2*x for x in proj(P5,O1,U1)]==[b*x for x in H5]
for PP,pairs in [(P3,[(D1,D1),(O1,O1),(O1,U1),(U1,U1)]),(P5,[(D1,D1),(D1,O1),(D1,U1),(U1,U1)])]:
 for x,y in pairs:assert not any(proj(PP,x,y))
def norm(x):return s.simplify(F.to_sympy(sum((u*conv(s.conjugate(F.to_sympy(u))) for u in x),F.zero)))
nd,no,nu=map(norm,(D,O,U)); h3,h5=map(norm,(H3,H5)); assert s.simplify(nd-(30+6*q))==0; assert s.simplify(no-(18+6*q))==0; assert s.simplify(nu-2*no)==0; assert s.simplify(h3-(7776+3456*q)/5)==0; assert s.simplify(h5-(112+48*q))==0
ac=conv(s.conjugate(F.to_sympy(a)));bc=conv(s.conjugate(F.to_sympy(b)))
k2=F.to_sympy(F(2)/(a*ac)); H=F.to_sympy(conv(h5/no**2)*(F.one-b/a)*(F.one-bc/ac)); assert k2==s.Rational(3,4);assert H==s.Rational(8,9)
print('all mixed and zero vector coefficients checked in exact number field; ranks',P3.rank(),P5.rank());print('norms D,O,U,H3,H5:',nd,no,nu,h3,h5);print('k²,H,c:',k2,H,7*H/32)
