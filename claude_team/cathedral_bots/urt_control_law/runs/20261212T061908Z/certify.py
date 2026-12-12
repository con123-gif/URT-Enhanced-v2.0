"""Outgoing sideband enclosure. Python numpy/mpmath; IEEE binary64 intervals.
No target, no measured input. Conditional cubic lead with standing core.
"""
import numpy as np
import mpmath as mp
mp.iv.dps=45
iv=mp.iv
DN=lambda a:np.nextafter(a,-np.inf)
UP=lambda a:np.nextafter(a,np.inf)
class I:
 def __init__(self,l,h=None):self.l=np.asarray(l,dtype=float);self.h=np.asarray(l if h is None else h,dtype=float)
 def __add__(a,b):
  b=asI(b);return I(DN(a.l+b.l),UP(a.h+b.h))
 __radd__=__add__
 def __neg__(a):return I(-a.h,-a.l)
 def __sub__(a,b):return a+-asI(b)
 def __rsub__(a,b):return asI(b)+-a
 def __mul__(a,b):
  b=asI(b);v=np.broadcast_arrays(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h);return I(DN(np.minimum.reduce(v)),UP(np.maximum.reduce(v)))
 __rmul__=__mul__
 def __truediv__(a,b):
  b=asI(b);assert np.all((b.l>0)|(b.h<0));return a*I(DN(1/b.h),UP(1/b.l))
 def __rtruediv__(a,b):return asI(b)/a
 def sq(a):return a.abs()*a.abs()
 def abs(a):return I(np.where(a.l>=0,a.l,np.where(a.h<=0,-a.h,0)),np.maximum(abs(a.l),abs(a.h)))
 def sqrt(a):assert np.all(a.l>=0);return I(DN(np.sqrt(a.l)),UP(np.sqrt(a.h)))
 def inflate(a,e):return I(DN(a.l-e),UP(a.h+e))
 def mid(a):return (a.l+a.h)/2
 def __repr__(a):return f'[{a.l},{a.h}]'
def asI(v):return v if isinstance(v,I) else I(v)
def fromiv(v):return I(DN(float(v.a)),UP(float(v.b)))
def C(a,b=0):return asI(a),asI(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def inv(a):
 q=a[0].sq()+a[1].sq();return a[0]/q,-a[1]/q
def div(a,b):return mul(a,inv(b))
def hull_cond(a,b,x):
 return I(np.where(x.l>=0,a.l,np.where(x.h<0,b.l,np.minimum(a.l,b.l))),np.where(x.l>=0,a.h,np.where(x.h<0,b.h,np.maximum(a.h,b.h))))
def invsqrt(x,y):
 assert y.l>0 or y.h<0
 r=(x.sq()+y.sq()).sqrt();u=((r+x.abs())/2).sqrt();v=y.abs()/(2*u)
 re=hull_cond(u,v,x);im=hull_cond(v,u,x)
 if y.l>0:im=-im
 return re/r,im/r
nodes={}
def grid(N):
 if N not in nodes:
  vals=[fromiv(2*iv.cos(2*iv.pi*i/N)) for i in range(N)]
  nodes[N]=I([v.l for v in vals],[v.h for v in vals])
 return nodes[N]
def isum(a):
 n=a.l.size;err=2*n*2**-52*np.sum(np.maximum(abs(a.l),abs(a.h)))
 return I(DN(np.sum(a.l)-err),UP(np.sum(a.h)+err))
def quadrature(z,N):
 t=grid(N);total=C(0)
 for i in range(0,N,16):
  u=I(t.l[i:i+16,None],t.h[i:i+16,None]);v=I(t.l[None,:],t.h[None,:]);w=z[0]+6-u-v
  a=mul(invsqrt(w-2,z[1]),invsqrt(w+2,z[1]));total=add(total,(isum(a[0]),isum(a[1])))
 return tuple(a/N**2 for a in total)
def green(z,N):
 q=quadrature(z,N)
 im=float(z[1].abs().l);re=max(float(z[0].l),float((-12-z[0]).l),0.)
 if im>=re:
  d=iv.mpf(im);h=iv.ln(iv.mpf('.4')*d+iv.sqrt(1+(iv.mpf('.4')*d)**2))
 else:
  d=iv.mpf(re);x=1+iv.mpf('.4')*d;h=iv.ln(x+iv.sqrt(x*x-1))
 err=UP(float((20/d/(iv.exp(N*h)-1)).b))*1.01
 return tuple(a.inflate(err) for a in q)
Om=fromiv(2*iv.sqrt(6))
def sI(x,y):return fromiv(iv.mpf(x)),fromiv(iv.mpf(y))
def evaluate(x,y,b,M,N):
 s=sI(x,y);g={}
 for n in range(-M-1,M+1):
  z=mul(add(s,C(0,n*Om)),add(s,C(0,n*Om)))
  g[n]=green(z,N if n==0 else 48)
 c=b/2
 def d(n):return add(inv(g[n]),C(b))
 def tail(ns):
  v=d(ns[-1])
  for n in ns[-2::-1]:v=add(d(n),neg(div(C(c*c),v)))
  return v
 p=add(d(0),neg(div(C(c*c),tail(list(range(1,M+1))))))
 q=add(d(-1),neg(div(C(c*c),tail(list(range(-2,-M-2,-1))))))
 F=div(add(mul(p,q),C(-c*c)),C(1+b*b))
 return F,g,p,q
def mod(a):
 v=a[0].sq()+a[1].sq();return I(np.maximum(v.l,0),v.h).sqrt()
def upper(a):return I(a.h)
def lower(a):return I(a.l)
def derivative_bound(x,y,b,M,R,gs):
 c=b/2;d={};s=sI(x,y)
 for n,g in gs.items():
  w=add(s,C(0,n*Om));z=mul(w,w);v=upper(mod(w))
  delta=I(max(float(z[1].abs().l),float(z[0].l),float((-12-z[0]).l)))
  i2=I(min(float((g[1].abs()/z[1].abs()).h),float((I(1)/delta.sq()).h)))
  W=upper((2*v+R)*R);assert W.h<delta.l
  t=lower(1-W/delta);G0=lower(mod(g));L=lower(G0-W*i2/t);assert L.l>0
  G1=upper(2*(v+R)*i2/t.sq());G2=upper(2*i2/t.sq()+8*(v+R).sq()*i2/(delta*t.sq()*t))
  A=mod(add(inv(g),C(b)));V=upper(W*i2/(t*L*G0))
  d[n]=(lower(A-V),upper(G1/L.sq()),upper(2*G1.sq()/(L.sq()*L)+G2/L.sq()),upper(A+V))
 def combine(a,v):
  A,B,Cc,D=a;L,P,Q,U=v;assert L.l>0
  return lower(A-c*c/L),upper(B+c*c*P/L.sq()),upper(Cc+c*c*Q/L.sq()+2*c*c*P.sq()/(L.sq()*L)),upper(D+c*c/L)
 def tail(ns):
  v=d[ns[-1]]
  for n in ns[-2::-1]:v=combine(d[n],v)
  return v
 p=combine(d[0],tail(list(range(1,M+1))));q=combine(d[-1],tail(list(range(-2,-M-2,-1))))
 K=upper((p[2]*q[3]+2*p[1]*q[1]+p[3]*q[2])/(1+b*b))
 return K,p[3],q[3]
def tail_interval(x,y,b,M,R,sign):
 s=sI(x,y);c=b/2
 def diag(n):
  w=lower((s[1]+n*Om).abs()-R);u=upper(s[0].abs()+R)
  return lower(w.sq()-u.sq()-12-b)
 ns=list(range(1,M+2)) if sign==1 else list(range(-2,-M-3,-1))
 B=lower(diag(ns[-1])-c);assert B.l>=c
 err=upper(c*c/B)
 for n in ns[-2::-1]:
  B=lower(diag(n)-c*c/B);assert B.l>0
  err=upper(c*c*err/B.sq())
 return err
if __name__=='__main__':
 from decimal import Decimal
 x='0.01620929240092268';y='1.2957955004093547';b=6.75;M=4;N=2048;R=fromiv(iv.mpf('0.00001'));h=fromiv(iv.mpf('0.000001'))
 F,gs,p,q=evaluate(x,y,b,M,N);print('center F interval',F,'G0',gs[0],flush=True)
 Fp,*_=evaluate(str(Decimal(x)+Decimal('0.000001')),y,b,M,N)
 Fm,*_=evaluate(str(Decimal(x)-Decimal('0.000001')),y,b,M,N)
 diff=tuple((a-b)/(2*h) for a,b in zip(Fp,Fm));print('centered secant interval',diff,flush=True)
 K,P,Q=derivative_bound(x,y,b,M,R,gs);print('Fsecond upper',K,'effective modulus upper',P,Q,flush=True)
 e=tail_interval(x,y,b,M,R,1);f=tail_interval(x,y,b,M,R,-1)
 terr=upper((P*f+Q*e+e*f)/(1+b*b))
 slope=lower(mod(diff)-K*h/2)
 lhs=upper(mod(F)+K*R.sq()/2+terr);rhs=lower(R*slope)
 print('tail errors',e,f,'tail determinant error upper',terr,'slope lower',slope,'Rouche lhs rhs',lhs,rhs,flush=True)
 assert slope.l>0 and lhs.h<rhs.l
