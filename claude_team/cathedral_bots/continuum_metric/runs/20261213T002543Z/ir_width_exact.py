"""Exact quartic coframe and leading scalar-pair cut coefficient."""
from link_response import *
import sympy as s
q=s.Rational;I=s.I
U=s.zeros(11,3);U[1,0]=1
for i,d in enumerate(phys[3:],3):U[i,1+int(d[1]>0)]=q(str(d[2]))
H=[s.zeros(11) for _ in range(5)]
for row in rows:
 for j,sj,mj in row:
  for k,sk,mk in row:
   f= -q(str(mk[0]-mj[0]))+I*q(str(mk[1]-mj[1]))
   for n in range(5):H[n][j,k]+=q(sj*sk,2)*f**n/s.factorial(n)
H=[s.simplify(U.T*h*U) for h in H];a=s.ones(3,1)
assert H[0]*a==s.zeros(3,1) and H[1]==H[3]==s.zeros(3)
assert s.simplify((a.T*H[2]*a)[0])==0
opt=H[0]+a*a.T/3;relax=s.simplify((a.T*H[2]*opt.inv()*H[2]*a)[0])
quartic=s.simplify((a.T*H[4]*a)[0]-relax)
cg=s.simplify(quartic/2)
x=s.symbols('p',real=True);cs=s.symbols('cs');A=2+q(3,2)*(1-s.cos(x));B=2*s.cos(x/2)
cs=s.solve(s.series(B*s.cosh(x+cs*x**3)-A,x,0,6).removeO().coeff(x,4),cs)[0]
print('H0',H[0],'H2',H[2],'H4',H[4]);print('bare projected quartic',(a.T*H[4]*a)[0],'optical relaxation',relax,'effective quartic',quartic,'photon cubic',cg,'scalar cubic',cs)
l=s.symbols('l',real=True);f=s.factor(cg-cs*(l**3+(1-l)**3));lo=s.solve(f,l)[0];hi=s.solve(f,l)[1]
assert 0<float(lo)<.5<float(hi)<1
integral=s.simplify(2*s.integrate(l*(1-l)*f,(l,0,lo)))
coef=s.simplify(55/(4*s.pi)*integral)
print('allowed intervals [0,lo] and [hi,1]',lo,hi,'scaled x threshold',s.simplify(q(1,2)-lo),'integral',integral,'width/e²/p³ exact',coef,'numeric',coef.evalf(16))
