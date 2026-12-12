import sympy as s
from itertools import product
u=s.symbols('u:3', real=True); h,t=s.symbols('h t',real=True)
cut=lambda p,n=4:sum(c*h**m[0] for m,c in s.Poly(s.expand(p),h).terms() if m[0]<=n)
ss=[h*z/4-h**3*z**3/384 for z in u]; cc=[1-h*h*z*z/32+h**4*z**4/6144 for z in u]
Q2=cut(sum((4*ss[i]*cc[i])**2 for i in range(3)))
prodC=cut(s.prod(cut(1-2*z*z) for z in ss))
c2=prodC.coeff(h,2); c4=prodC.coeff(h,4)
r=cut((1+(t*t/2-s.Rational(1,8))*Q2)*(1-c2*h*h+(c2*c2-c4)*h**4))
Z=4*s.eye(3)+(2*t*t-1)*Q2*s.eye(3)/2
for b in product([0,1],repeat=3):
    if not any(b):continue
    lam=cut(4*sum(cut((cc[i] if b[i] else ss[i])**2 for i in range(3)))
    l0,l2,l4=[lam.coeff(h,j) for j in (0,2,4)]
    il=1/l0-l2/l0**2*h*h+(l2*l2/l0**3-l4/l0**2)*h**4
    R=s.Matrix([cut((cc[i] if b[i] else ss[i])*s.prod(ss[j] if b[j] else cc[j] for j in range(3) if j!=i)) for i in range(3)])
    weight=cut(8*(1+(-1)**(sum(b)+1)*r)*il)
    Z-=(R*R.T).applyfunc(lambda z:cut(z*weight))
Z=Z.applyfunc(cut)
Z0=Z.applyfunc(lambda z:z.coeff(h,0));Z2=Z.applyfunc(lambda z:s.factor(z.coeff(h,2))); Z4=Z.applyfunc(lambda z:s.factor(z.coeff(h,4)/2))
print('Z0',Z0,'Z2',Z2)
K=s.Matrix(u); n=sum(z*z for z in u)
P=s.Matrix([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]])
assert Z0==s.zeros(3); assert (P.T*Z2*P).applyfunc(s.expand)==s.zeros(3)
A=t*t/64-s.Rational(5,384);B=s.Rational(1,192);C=s.Rational(1,48)-t*t/32
pred=(A*n*n+B*sum(z**4 for z in u))*s.eye(3)+s.diag(*[C*n*z*z for z in u])
res=(P.T*(Z4-pred)*P).applyfunc(s.expand)
print('exact generic quartic residual',res);assert res==s.zeros(3)
assert (Z2-Z2[0,0]/u[0]**2*K*K.T).applyfunc(s.simplify)==s.zeros(3)
print('Z2 rank-one check passed; symbolic transverse identity exact')
