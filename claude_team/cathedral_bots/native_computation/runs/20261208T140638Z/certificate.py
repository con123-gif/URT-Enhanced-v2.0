"""Directed binary64 interval certificate of Q161 flat thermodynamic optical gap.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py 96 18
Requires NumPy on IEEE-754 binary64, no fast-math. No hidden multiplier chosen.
"""
import sys, math, json
from fractions import Fraction as Q
import numpy as np
lo=lambda x:np.nextafter(x,-np.inf)
hi=lambda x:np.nextafter(x,np.inf)
class I:
    def __init__(self,a,b=None): self.a=np.asarray(a,dtype=np.float64);self.b=np.asarray(a if b is None else b,dtype=np.float64)
    def __add__(x,y):
        y=asI(y);return I(lo(x.a+y.a),hi(x.b+y.b))
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-asI(y)
    def __rsub__(x,y):return asI(y)+-x
    def __mul__(x,y):
        y=asI(y);a=x.a*y.a;b=x.a*y.b;c=x.b*y.a;d=x.b*y.b
        return I(lo(np.minimum(np.minimum(a,b),np.minimum(c,d))),hi(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(x):
        assert np.all(x.a>0);return I(lo(1/x.b),hi(1/x.a))
    def __truediv__(x,y):return x*asI(y).inv()
    def sq(x):return I(np.maximum(0,lo(np.where((x.a<=0)&(x.b>=0),0,np.minimum(x.a*x.a,x.b*x.b)))),hi(np.maximum(x.a*x.a,x.b*x.b)))
    def sqrt(x):
        assert np.all(x.a>=0);return I(lo(np.sqrt(x.a)),hi(np.sqrt(x.b)))
    def clip(x,a,b):return I(np.maximum(x.a,a),np.minimum(x.b,b))
def asI(x):return x if isinstance(x,I) else I(x)
def rat(x):return I(lo(float(x)),hi(float(x)))
# exact Machin pi enclosure (arctan alternating series).
def atan_bounds(x,n):
    t=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0));v=t+(-1)**n*x**(2*n+1)/Q(2*n+1)
    return min(t,v),max(t,v)
a,b=atan_bounds(Q(1,5),28);c,d=atan_bounds(Q(1,239),12)
pl,ph=16*a-4*d,16*b-4*c
assert Q(3141592653589793238462643383279,10**30)<pl<ph<Q(3141592653589793238462643383280,10**30)
def cos_bounds(x):
    t=sum(((-1)**k*x**(2*k)/math.factorial(2*k) for k in range(23)),Q(0));v=t-x**46/math.factorial(46)
    return v,t
# cos is monotone on [0,pi]; for endpoint n use exact -1 instead of pi upper.
def endpoints(n):
    bounds=[]
    for j in range(n+1):
        if j==0: bounds.append((1.,1.));continue
        if j==n: bounds.append((0.,0.));continue
        l=cos_bounds(ph*j/n)[0];u=cos_bounds(pl*j/n)[1]
        bounds.append((max(0.,lo(float((1+l)/2))),min(1.,hi(float((1+u)/2)))))
    return np.array(bounds)
def sin_sq(c):return (4*c*(1-c)).clip(0,1)
# Native original rationals, no Delta. Bound proof: |sin p_i|>=1/2 gives E>=1/2;
# else all cos>sqrt(3)/2 or <-sqrt(3)/2. If all positive, temporal
# amplitude >=.89 and scalar offset <=.3612; else amplitude <=sqrt(.07)
# and offset >=.851. Thus E^2>=1/4 for every real momentum and m>=0.
r=rat(Q(355508034923519,10**15));a=rat(Q(209059407892876,10**15))
weight=16*888
# Each chunk sum: conservative relative absolute error bound for arbitrary ordering
# of <=n^3 additions: gamma_N=N*u/(1-N*u), plus tiny underflow allowance.
def sum_interval(v,n):
    x,y=np.asarray(v.a),np.asarray(v.b);N=x.size; assert N<=n**3
    # max magnitude bound, not a numerically computed sum of absolute values
    M=max(float(np.max(np.abs(x))),float(np.max(np.abs(y))))
    assert M<1e8 and N<10**8
    err=hi(hi(hi(2.0**-52*N)*N)*M)+1e-250
    return I(lo(np.sum(x)-err),hi(np.sum(y)+err))
def integrate(n,ml,mh):
    ep=endpoints(n);c=I(ep[1:,0],ep[:-1,1]);ms=I(rat(ml).a,rat(mh).b);acc=[I(0) for _ in range(3)]
    for j in range(0,n,4):
        x=I(c.a[j:j+4,None,None],c.b[j:j+4,None,None]);y=I(c.a[None,:,None],c.b[None,:,None]);z=I(c.a[None,None,:],c.b[None,None,:])
        A=a+2*r*(3-x-y-z);A2=A.sq();B=sin_sq(x)+sin_sq(y)+sin_sq(z)+ms;R=x*y*z
        disc=((A2-R).sq()+2*B*(A2+R)+B.sq()).clip(1/16,np.inf).sqrt();L=A2+B+R+disc
        fp=(1+(B+R-A2)/disc).clip(0,2)/L
        fpp=4*A2*B/(disc.sq()*disc*L)-fp.sq()
        for k,rs in enumerate([(1-x)*y*z,(1-x)*(1-y)*z,(1-x)*(1-y)*(1-z)],1):
            v=-2*(2*fp*(rs-R)+(4*fpp*R*rs if k%2 else 0))
            acc[k-1]=acc[k-1]+sum_interval(v,n)
    return [q*rat(Q(weight*(3 if k==0 else 1),8*n**3)) for k,q in enumerate(acc)]
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 96; bins=int(sys.argv[2]) if len(sys.argv)>2 else 18
    rows=[]
    for i in range(bins):
        l=Q(9*i,25*bins);h=Q(9*(i+1),25*bins)
        v=integrate(n,l,h);row={'n':n,'mass_squared_interval':[str(l),str(h)],'lower':[float(t.a) for t in v],'upper':[float(t.b) for t in v]};print(json.dumps(row),flush=True);rows.append(row)
    print('uniform lower',np.min([r['lower'] for r in rows],axis=0).tolist(),flush=True)
    assert min(min(r['lower']) for r in rows)>0
