import sympy as s
from itertools import product
x,y,z=s.symbols('x y z', real=True); v=(x,y,z); r2=x*x+y*y+z*z
phi=(1+s.sqrt(5))/2
ico=[(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]
def sm(A): return A.applyfunc(s.simplify) if isinstance(A,s.MatrixBase) else s.simplify(A)
def mons(l):return [x**i*y**j*z**(l-i-j) for i in range(l+1) for j in range(l-i+1)]
def lap(p):return s.expand(sum(s.diff(p,t,2) for t in v))
def coords(p,l):
 p=s.Poly(p,*v);return s.Matrix([p.coeff_monomial(m) for m in mons(l)])
def avg(p):
 ans=0
 for powers,c in s.Poly(s.expand(p),*v).terms():
  if any(k%2 for k in powers):continue
  ans+=c*s.prod(s.factorial2(k-1) if k else 1 for k in powers)/s.factorial2(sum(powers)+1)
 return s.simplify(ans)
def harmonics(l):
 m=mons(l); null=s.Matrix.hstack(*[coords(lap(p),l-2) for p in m]).nullspace(); return [s.expand((s.Matrix(1,len(m),m)*n)[0]) for n in null]
def projected(l,source):
 h=harmonics(l); H=s.Matrix.hstack(*[coords(p,l) for p in h]); G=s.Matrix([[avg(a*b) for b in h] for a in h]); E=sm(s.Matrix([[p.subs(dict(zip(v,u)),simultaneous=True) for p in h] for u in ico])); K=s.Matrix.hstack(*E.nullspace());K=sm(K)
 assert K.cols==4
 R=sm(K.T*G*K); M=sm(R.inv()*K.T*s.Matrix([avg(p*source) for p in h])); f=s.expand((s.Matrix(1,len(h),h)*K*M)[0]);return s.simplify(f),s.factor(avg(f*f)),E.rank()
c=s.symbols('c',real=True); q=x*x-y*y+c*(x*x+y*y-2*z*z)
f,n,rank=projected(3,x*q)
print('l3 eval rank',rank,'Gu polynomial:',s.factor(f,extension=s.sqrt(5)))
print('Gu norm2',s.factor(n,extension=s.sqrt(5)))
print('Gu nulls',s.solve(n,c))
for label,a in [('c1',(2+s.sqrt(5))/3),('c2',s.sqrt(5)-s.Rational(8,3))]:
 vnorm=s.simplify(n.subs(c,a)/(avg(x*x)*avg(q*q).subs(c,a)))
 print(label,'unit DQ Gu amplitude squared:',vnorm,'norm:',s.sqrt(vnorm).evalf(16))
f4,n4,rank4=projected(4,q*q)
print('l4 eval rank',rank4,'Gg polynomial',s.factor(f4,extension=s.sqrt(5)))
print('Gg norm2',s.factor(n4,extension=s.sqrt(5)))
for label,a in [('c1',(2+s.sqrt(5))/3),('c2',s.sqrt(5)-s.Rational(8,3))]:
 vnorm=s.simplify(n4.subs(c,a)/avg(q*q).subs(c,a)**2)
 print(label,'unit QQ Gg amplitude squared:',vnorm,'norm:',s.sqrt(vnorm).evalf(16))
sizes=[1,15,20,12,12]; chars={'A':[1,1,1,1,1],'T1':[3,-1,0,phi,1-phi],'T2':[3,-1,0,1-phi,phi],'G':[4,0,1,-1,-1],'H':[5,1,-1,0,0]}
for label,chi in [('T1*H',[a*b for a,b in zip(chars['T1'],chars['H'])]),('Sym2H',[(a*a+b)/2 for a,b in zip(map(s.sympify,chars['H']),[5,5,-1,0,0])])]:
 print(label,{k:s.simplify(sum(n*a*b for n,a,b in zip(sizes,chi,ch))/60) for k,ch in chars.items()})
pilot=y*z
fe,ne,rank=projected(4,pilot*q)
print('even pilot Gg polynomial',s.factor(fe,extension=s.sqrt(5)))
print('even pilot Gg norm2',s.factor(ne,extension=s.sqrt(5)))
for label,a in [('c1',(2+s.sqrt(5))/3),('c2',s.sqrt(5)-s.Rational(8,3))]:
 norm=s.simplify(ne.subs(c,a)/(avg(pilot*pilot)*avg(q*q).subs(c,a)))
 print(label,'unit even pilot Q Gg norm2',norm,'norm',s.sqrt(norm).evalf(16))
def full_harmonic(l,source):
 h=harmonics(l);G=s.Matrix([[avg(a*b) for b in h] for a in h]);m=G.inv()*s.Matrix([avg(a*source) for a in h]);return s.expand((s.Matrix(1,len(h),h)*m)[0])
def orientation_case(l,src,null,denom):
 fs=[y*s.diff(src,z)-z*s.diff(src,y),z*s.diff(src,x)-x*s.diff(src,z),x*s.diff(src,y)-y*s.diff(src,x)]
 den=s.simplify(denom.subs(c,null)); vs=[projected(l,p.subs(c,null))[0] for p in fs];hess=sm(s.Matrix([[avg(a*b)/den for b in vs] for a in vs]));print('l',l,'null orientation leakage quadratic Gram',hess,'eigenvalues',hess.eigenvals())
 h=full_harmonic(l,src)
 iso=s.factor(s.Rational(4,2*l+1)*avg(h*h)/denom,extension=s.sqrt(5));print('l',l,'isotropic orientation average norm2',iso)
 for label,a in [('c1',(2+s.sqrt(5))/3),('c2',s.sqrt(5)-s.Rational(8,3))]:print(label,'isotropic avg squared',s.simplify(iso.subs(c,a)),iso.subs(c,a).evalf(12))
orientation_case(3,x*q,s.sqrt(5)-s.Rational(8,3),avg(x*x)*avg(q*q))
orientation_case(4,pilot*q,(2+s.sqrt(5))/3,avg(pilot*pilot)*avg(q*q))
