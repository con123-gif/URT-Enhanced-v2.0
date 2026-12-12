"""Exact endpoint refinement using certified scalar a > 113/1000.
Inherits manager 191625Z A4 covariance multiplicity and comparator bounds.
"""
from fractions import Fraction as F
from math import isqrt
S=10**12
def sqrthi(x):
    n=(x.numerator*S*S+x.denominator-1)//x.denominator
    z=isqrt(n);return F(z+(z*z<n),S)
def sqrtlo(x):return F(isqrt(x.numerator*S*S//x.denominator),S)
a0=F(113,1000);p=F(420,1000);d=F(315,1000);t=F(313,10000)
b=d*(1+sqrthi((p/a0-1)/2));j=min(p,a0+sqrtlo(a0*(p-a0)/2))
for rho in [F(9,10),F(91,100),F(92,100),F(93,100),F(24,25)]:
    c=t/(rho*a0-t);upper=b*(1+c*(1-j))
    print('rho',str(rho),'rational upper ratio',str(upper),'decimal',float(upper),'pass',upper<rho)
    if rho==F(92,100):assert c<1 and upper<rho
print('neutral excited and abs(q)>=2 comparator ratio upper',float(d*d/a0));assert d*d/a0<F(92,100)
print('full active relative spectral gap > 2/25 via -log(23/25)>2/25; conditional on manager symmetry and scalar a certificate')
