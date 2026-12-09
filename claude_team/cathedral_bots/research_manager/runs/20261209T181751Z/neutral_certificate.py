"""Exact interval certificate for conditional full active neutral gap.
Use J1 certify.py and sectors.py (180240Z) beside this file, with pinned nov7.py.
"""
from pathlib import Path
exec(Path(__file__).with_name('certify.py').read_text().split('# Lower r bound maximizes')[0])
import sympy as sp
from math import factorial
# r bounds: Machin pi alternating arctan, e factorial tail.
def atan_bounds(d,n=16):
    x=F(1,d);s=sum((-1)**j*x**(2*j+1)/ (2*j+1) for j in range(n)); t=x**(2*n+1)/(2*n+1);return s,s+t
p,q=atan_bounds(5);a,b=atan_bounds(239);pl,pu=16*p-4*b,16*q-4*a
el=sum(F(1,factorial(j)) for j in range(18));eu=el+F(2,factorial(18));assert F(231,200)<pl/eu<pu/el<F(289,250)
# bound free covariance at rlo=23/20; regularize common null by P0.
rlo=F(23,20); Kp=Kiv+P0; Aiv=Kp@(Kp*I(F(1,4))+eye(50)*I(rlo*rlo))
# exact dyadic SPD proposal via Cholesky product, then congruence residual.
a,O=np.linalg.eigh(mid(Aiv)); Cfloat=(O*(a**-.5))@O.T; L=np.linalg.cholesky((Cfloat+Cfloat.T)/2); Lr=mat([[F(float(x)) for x in row] for row in L]); assert all(Lr[j,j].l>0 for j in range(50)); C=Lr@Lr.T
eps=normup(C@Aiv@C-eye(50));assert eps<F(1,10**10)
# C A C >= (1-eps)I => A^-1 <= C^2/(1-eps); Loewner square root.
D=Riv@C@Riv.T; D=D*I(F(1,1)/(1-eps)).sqrt()
cc=sp.Matrix(ns['C'].astype(int).tolist());pp=sp.eye(20)-cc*(cc.T*cc).inv()*cc.T;Piv=mat([[F(str(x)) for x in row] for row in pp.tolist()]); m0=sum((Piv[i,j]*D[i,j]*D[i,j] for i in range(20) for j in range(20)),I(0))/2
assert F(m0.u,S)<F(221,100);assert 18*(F(289,250)**2+F(18,4))<F(1000,97)**2
assert F(221,100)*F(903,1000)<2
print('covariance congruence residual upper',float(eps),'bare quartic interval',m0,'effective mean < 2')
# All positive vertex eigenvalues >= 1999/1000: prove strict SPD
# after lifting the common null, using interval congruence with a proposed inverse square root.
Klow=Kiv+P0*I(2)-eye(50)*I(F(1999,1000));a,O=np.linalg.eigh(mid(Klow));assert min(a)>0
Zf=(O*(a**-.5))@O.T;Zr=mat([[F(float(x)) for x in row] for row in Zf]);epslow=normup(Zr.T@Klow@Zr-eye(50));assert epslow<F(1,10**8)
# positive congruence implies Zr nonsingular, hence Klow positive definite
print('positive vertex stiffness > 1999/1000, congruence residual',float(epslow))
# comparison threshold 2v-D > 36/25, where D=4 int_14^18 e'(k) dk.
x=F(1157,1000);cs=sum(x**(2*j)/factorial(2*j) for j in range(12))+2*x**24/factorial(24);assert cs<1+F(1999,1000)/(2*F(289,250)**2)
Dupper=sum(I(F(1,100))/ (I(k)*I(k+4*F(231,200)**2)).sqrt() for k in [14+F(j,100) for j in range(400)])*4
assert F(Dupper.u,S)<2*x-F(36,25)
# integer fixed-point exp interval using x/2^n and Taylor, all outward operations.
def exp_pos(x):
    x=F(x); n=0
    while x>1: x/=2;n+=1
    t=I(1);z=I(1)
    for j in range(1,26):t=t*I(x)/j;z=z+t
    z=I(z.l,(z+2*t*I(x)/26).u)
    for _ in range(n):z=z*z
    return z
def exp_neg(x):return 1/exp_pos(x)
def cdf(x):return 1-exp_neg(x)*I(sum(x**j/factorial(j) for j in range(8)))
# Gamma(8,1) intervals. Drop tail and use right endpoint min of exp(-2 u^2/72).
lo=I(0);prev=cdf(F(0));
for j in range(1,513):
    x=F(j,16);cur=cdf(x);lo=lo+(cur-prev)*exp_neg(x*x/36);prev=cur
assert F(lo.l,S)>F(241,1000)
# margin >= 0.01: e^-1.43 < .241 and threshold >1.44.
assert F(exp_neg(F(143,100)).u,S)<F(241,1000)
print('D upper',Dupper,'radial lower enclosure',lo,'exp(-1.43)',exp_neg(F(143,100)))
print('CERTIFIED neutral sector negative-log gap > 1/100 at |g_a|<=1; conditional full positive cyclic model')
