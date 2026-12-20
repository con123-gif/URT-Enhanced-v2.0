"""Exact checks of D4 continuum matching and the repaired axial propagator."""
from tri import *
import sympy as sy
from math import acosh, sqrt
U=dirs
assert np.array_equal(U.T@U,6*E)
D=np.zeros((32,12),dtype=np.int64)
D[np.arange(32)[:,None],ids]=sign
L=D.T@D
assert np.array_equal(L,12*np.eye(12,dtype=int)-2*U@U.T)
for q in [*E,*[a+b for a,b in it.combinations(E,2)]]:
    B=np.zeros_like(D)
    B[np.arange(32)[:,None],ids]=sign*((2*mid).astype(int)@q)
    R=B@U # projected leading derivative times sqrt(48), up to i
    assert not (D.T@R).any()
    assert np.array_equal(R.T@R,16*((q@q)*E-np.outer(q,q)))
print('Integer coefficient tests passed. Spectrum at zero for D^T D is 0 x 4 and 12 x 8.')
c,C=sy.symbols('c C')
x,y,u,v=(1+c)/2,(1+C)/2,(1-c)/2,(1-C)/2
a=6-sy.Rational(16,5)*y;b=6-sy.Rational(16,5)*x
det=a*b-16*u*v
assert sy.expand(det-4*(96-19*c-(19+9*c)*C)/25)==0
G=sy.factor(((x*y+u*v)/10+(b*2*x*(1+2*y/5)**2+a*8*x*u*v/25-sy.Rational(32,5)*x*u*v*(1+2*y/5))/det)/9)
A=(96-19*c)/(19+9*c)
W=12005*(1+c)*(11-4*c)/(18*(19+9*c)**3)
contact=C*(9*c**2+c-10)/(36*(9*c+19))+(162*c**3+1089*c**2-1250*c-2157)/(36*(9*c+19)**2)
assert sy.cancel(G-W/(A-C)-contact)==0
print('G11',G)
print('at c=1/2, contact and pole coefficient, pole',*[sy.factor(i.subs(c,sy.Rational(1,2))) for i in (contact,W,A)])
print('Ea at rest',sqrt(2)*acosh(11/4),'d(Ea)^2/d(pa)^2',float(-A.diff(c).subs(c,1))*acosh(11/4)/sqrt((11/4)**2-1))
# Check the full reduced matrix in midpoint conventions.
for i,j in it.product(np.linspace(-3,3,11),repeat=2):
    t=E[0]*i+E[3]*j
    def pair(h,k):return np.array([n[h] if n[k] else 0 for n in dirs])/np.sqrt(2)
    X=(pair(0,1)+pair(0,2))/sqrt(2);Y=pair(0,3)
    T=(pair(3,1)+pair(3,2))/sqrt(2);Z=pair(3,0)
    Q=np.array([X,Y,T,Z]).T
    xx,yy=np.cos([i/2,j/2]);sz=np.sin(i/2)*np.sin(j/2)
    F=np.diag([6.,10.,6.,10.])
    F[0,1]=F[1,0]=-4*sqrt(2)*yy
    F[2,3]=F[3,2]=-4*sqrt(2)*xx
    F[0,2]=F[2,0]=-4*sz
    assert np.allclose(K(t)@Q,Q@F)
    assert np.allclose(obs(t)[0],Q@np.array([sqrt(2)*xx,xx*yy,0,-sz])/3)
print('Reduced block and readout checked at 121 momenta')
