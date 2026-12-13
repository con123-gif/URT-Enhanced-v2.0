import sympy as s
import mpmath as mp
mp.mp.dps=50
# integrals over real t, I_p=Beta(1/2,p-1/2).
def I(p,k=0):return s.simplify(s.beta(s.Rational(1,2)+k,p-s.Rational(1,2)-k).rewrite(s.gamma))
p=s.Integer(49)
ratio=s.simplify(I(p+2,1)/I(p))
var=s.simplify(I(p,1)/I(p))
relative=s.simplify(94*4*ratio)
common=s.simplify(98**2*ratio)
assert var==s.Rational(1,95)
assert relative==s.Rational(4559,1225)
assert common==s.Rational(4753,50)
small=s.simplify(1504*s.Rational(1,4)*(1-I(3)/I(2)))
large=s.simplify(1504*(1-I(48)/I(47)))
assert small==94 and large==16
print('c=2 exact beta ratios',ratio,'variance',var,'relative',relative,'common contact/cov',common)
print('c->0 relative limit',small,'c->infty c^2 relative limit',large)
for c in map(mp.mpf,['.001','.01','.1','1','2','10','100','1000']):
    # rescale by min(c,1) to resolve the peak as c tends to zero.
    a=min(c,1)
    def p(t):return (1+(a*t)**2)**(-47)*(1+4*(a*t/c)**2)**(-2)
    def ab(t):
        u=a*t;return 1504*u*u/((1+u*u)*(c*c+4*u*u))
    q=mp.quad(lambda t:p(t)*ab(t),[0,.1,1,10,mp.inf])/mp.quad(p,[0,.1,1,10,mp.inf])
    print('c',float(c),'relative',float(q),'c^2 relative',float(c*c*q))
