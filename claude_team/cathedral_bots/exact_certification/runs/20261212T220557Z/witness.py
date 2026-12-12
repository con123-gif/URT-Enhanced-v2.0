from fractions import Fraction as F
from math import isqrt
class I:
 def __init__(self,a,b=None): self.a=F(a);self.b=F(a if b is None else b);assert self.a<=self.b
 def __add__(s,t):
  if not isinstance(t,I):t=I(t)
  return I(s.a+t.a,s.b+t.b)
 __radd__=__add__
 def __neg__(s):return I(-s.b,-s.a)
 def __sub__(s,t):return s+-t if isinstance(t,I) else s+I(-t)
 def __mul__(s,t):
  if not isinstance(t,I):t=I(t)
  v=[s.a*t.a,s.a*t.b,s.b*t.a,s.b*t.b];return I(min(v),max(v))
 __rmul__=__mul__
 def __truediv__(s,t):
  if not isinstance(t,I):t=I(t)
  assert t.a>0;return s*I(1/t.b,1/t.a)
def logsmall(y):
 z=(y-1)/(y+1);assert 0<=z<=F(1,3)
 s=sum(z**(2*k+1)/F(2*k+1) for k in range(32));return I(2*s,2*(s+z**65/(65*(1-z*z))))
ln2=logsmall(F(2))
def logpt(y):
 e=0
 while y<1:y*=2;e-=1
 while y>=2:y/=2;e+=1
 return logsmall(y)+ln2*e
def log(y):return I(logpt(y.a).a,logpt(y.b).b)
m=10**40;k=isqrt(5*m*m);p=(I(490)+I(k/m if False else F(k,m),F(k+1,m))*F(105,2))/739
L=[[I(1),I(0),I(0),I(0),I(0)],[I(0),I(1),I(1)-p,I(0),I(0)],[I(0),I(0),p,I(0),I(0)],[I(0),I(0),I(0),I(F(1,2)),I(F(3,4))],[I(0),I(0),I(0),I(F(1,2)),I(F(1,4))]]
N=[[0,4,2,0,0],[2,0,0,1,2],[1,0,0,0,2],[0,5,0,1,0],[0,2,2,0,1]];lev=[0,1,1,2,2]
T=[[F(i==j) for j in range(5)] for i in range(5)]
for j in range(5):
 for i in range(5):
  if lev[i]!=lev[j]: t=F(N[j][i],26);T[i][j]+=t;T[j][j]-=t
pi=[F(a,444) for a in [60,120,120,24,120]];w=[F(a,1000) for a in [142,366,154,338,0]]
def mv(M,v):return [sum((a*b for a,b in zip(row,v)),I(0)) for row in M]
q=mv(L,pi);z=mv(L,w);zp=mv(L,[sum(a*b for a,b in zip(row,w)) for row in T]);
def D(z):return sum((a*log(a/b) for a,b in zip(z,q)),I(0))
d0,d1=D(z),D(zp);g=d1-d0*F(95,100);assert g.a>F(56,100000)
print('PASS exact rational atanh witness D0',float(d0.a),float(d0.b),'D1',float(d1.a),float(d1.b),'D1-.95D0',float(g.a),float(g.b))
