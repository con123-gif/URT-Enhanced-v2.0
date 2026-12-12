from fractions import Fraction as F
from math import factorial,isqrt
import mpmath as mp
mp.mp.dps=60
# Independent scalar bound, conditional on manager's native geometry inequalities.
# log-concavity of u^7 exp(-u-u^2/36) => interval min at either endpoint.
def exp_lo(x):
    y=x/64; assert 0<=y<=1
    p=sum((-y)**k/F(factorial(k)) for k in range(12));assert p>0
    return p**64
step=F(1,32); tot=F(0); scale=10**24
prev=0
for k in range(1,1025):
    u=k*step;val=u**7*exp_lo(u+u*u/36)/factorial(7)
    cur=(val.numerator*scale)//val.denominator
    tot+=min(prev,cur)*step/scale;prev=cur
print('rigorous gamma overlap lower',float(tot), 'adaptive',mp.quad(lambda u:u**7*mp.exp(-u-u*u/36)/mp.factorial(7),[0,8,16,32,mp.inf]))
assert tot>F(241,1000)
assert sum(F(143,100)**k/factorial(k) for k in range(12))>F(1000,241)
v=F(1157,1000);rmax=F(289,250);kmin=F(1999,1000)
terms=[v**(2*k)/factorial(2*k) for k in range(9)];tail=terms[-1]*(v*v/(17*18))/(1-v*v/(19*20))
assert sum(terms)+tail<1+kmin/(2*rmax*rmax)
rmin=F(231,200);d=F(1,128);D=F(0)
for i in range(512):
    x=14+i*d;z=x*(x+4*rmin*rmin);lo=isqrt(z.numerator*scale*scale//z.denominator)
    D+=4*d*F(scale,lo)
print('rigorous D upper',float(D),'comparator lower',float(2*v-D));assert 2*v-D>F(36,25)
print('conditional neutral separation > 1/100, scalar inequalities pass')
