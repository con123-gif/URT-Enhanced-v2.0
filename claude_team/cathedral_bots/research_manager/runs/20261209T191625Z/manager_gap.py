"""R1: grid-free charge-one separation; exact rational inequalities.
Inputs from independently replayed J1 185628Z trace_tail.py: bare Wick <2.181,
radial mean <1.97, radial integral >.24675, v_min>1.157636,
D<.869484; geometry prefix only. No target or measured input.
Run python manager_gap.py. All inequalities use Fraction except printed values.
"""
from fractions import Fraction as F
from math import isqrt,factorial

def sb(x):
    D=10**15;j=isqrt(x.numerator*D*D//x.denominator)
    return F(j,D),F(j+1,D)

def exp_lo(x,n=30):return sum((x**j/factorial(j) for j in range(n+1)),F(0))
def exp_hi(x,n=30):return exp_lo(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))
rL,rU=F(231,200),F(289,250)
bs=[(sb(k*(rL*rL+F(k,4)))[0],sb(k*(rU*rU+F(k,4)))[1]) for k in (14,16)]
pL=(bs[0][0]/(1+bs[0][0])*bs[1][0]/(1+bs[1][0]))**4
pU=(bs[0][1]/(1+bs[0][1])*bs[1][1]/(1+bs[1][1]))**4
assert pL>F(418,1000) and pU<F(420,1000)
assert bs[1][1]/(1+bs[1][1])<F(903,1000)
assert F(2181,1000)*F(903,1000)<F(197,100)
a0=F(1031,10000); p=F(420,1000)
assert pL*F(24675,100000)>a0
v=F(1157,1000);d=F(315,1000);t=F(313,10000)
assert 1/exp_lo(v)<d and 1/exp_lo(3*v)<t
assert 1+7/rU**2>(exp_hi(2*v)+1)/2
# Charge-one compression: compare M <= d*a*(1+sqrt((p/a-1)/2)).
# b(a)=d*(1+sqrt((p/a-1)/2)) decreases; j(a)=a*b(a)/d is
# concave and >= min(j(a0),j(p)). Bound all a in [a0,p] by endpoints.
rho=F(24,25);c=t/(rho*a0-t);slo,shi=sb((p/a0-1)/2)
b=d*(1+shi);jlo=min(a0*(1+slo),p)
assert c<1 and jlo>0 and jlo<1
ratio=b*(1+c*(1-jlo));assert ratio<rho
# All |q|>=2 and excited neutral: independent J1 comparison, relative
# to free ground, with trial shift <1.4 and softened comparator shift D.
other=2*F(1157636,10**6)-F(869484,10**6)-F(14,10)
assert other>F(4,100) and exp_hi(F(4,100))<1/rho
print('p bounds',float(pL),float(pU),'neutral comparator trial lower',float(pL*F(24675,100000)))
print('charge one Schur endpoint upper ratio',float(ratio),'chosen bound',float(rho),'margin',float(rho-ratio))
print('other sector negative-log gap lower',float(other),'full gap >',float(F(4,100)))
# Exact tetrahedral common signed-permutation symmetry: trace-free symmetric
# tensor q in basis xx-yy, xx+yy-2zz, xy, xz, yz. A fixed vector vanishes
# under the three even sign flips. Fixed tensor off-diagonal entries vanish;
# the 3-cycle forces equal diagonal entries and tracelessness forces zero.
# Verify this algebra on the eight polynomial basis using sympy.
import sympy as S
x,y,z=S.symbols('x y z');vars=(x,y,z);basis=[x,y,z,x*x-y*y,x*x+y*y-2*z*z,x*y,x*z,y*z]
cols=S.symbols('a:8');poly=sum(a*b for a,b in zip(cols,basis));constraints=[]
for action in [(x,-y,-z),(-x,y,-z),(y,z,x)]:
    diff=S.Poly(poly.xreplace(dict(zip(vars,action)))-poly,*vars)
    constraints.extend(diff.coeffs())
mat,_=S.linear_eq_to_matrix(constraints,cols)
assert mat.rank()==8
print('common tetrahedral fixed-space dimension',8-mat.rank())
print('PASS: conditional full active transfer gap; not a physical mass or charge normalization')
