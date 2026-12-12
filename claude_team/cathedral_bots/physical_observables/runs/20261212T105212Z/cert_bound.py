# Exact rational interval global lower bound on Q161/v61 scalar Euclidean poles.
from fractions import Fraction as F
from functools import lru_cache
import math
r=F(355508034923519,10**15); s0=1-F(790940592107124,10**15)
@lru_cache(None)
def bounds(a,b,high):
 si=lambda x: 2*x/(1+x*x)
 co=lambda x: (1-x*x)/(1+x*x)
 sa,sb=si(a),si(b)
 cmin=min(co(a),co(b)); cmax=F(1) if a<=0<=b else max(co(a),co(b))
 clo,chi=(-cmax,-cmin) if high else (cmin,cmax)
 sslo=F(0) if sa<=0<=sb else min(sa*sa,sb*sb)
 sshi=max(sa*sa,sb*sb)
 return clo,chi,sslo,sshi,(1+sa)/2,(1+sb)/2

def prove(C,flat=False):
 target=C*C-1; seen=0; leaves=0; maxdepth=0
 for n_high in range(4):
  stack=[(((F(-1),F(1)),)*3,0)]
  while stack:
   box,depth=stack.pop(); seen+=1; maxdepth=max(maxdepth,depth)
   b=[bounds(*x,i<n_high) for i,x in enumerate(box)]
   slo=s0+r*(3-sum(t[1] for t in b)); shi=s0+r*(3-sum(t[0] for t in b)); Slo=sum(t[2] for t in b)
   hlo=math.prod((1+t[0])/2 if flat else t[4] for t in b); hhi=math.prod((1+t[1])/2 if flat else t[5] for t in b)
   gap=max(F(0),slo*slo-hhi,hlo-shi*shi)
   den=4*shi*shi*hhi
   if den==0 or gap*gap+2*Slo*(slo*slo+hlo)+Slo*Slo >= target*den:
    leaves+=1;continue
   if (slo*slo+hlo+Slo)**2 >= 4*C*C*shi*shi*hhi:
    leaves+=1;continue
   if depth>=72:raise RuntimeError((n_high,box,depth))
   i=max(range(3),key=lambda i:box[i][1]-box[i][0]); a,b=box[i]; m=(a+b)/2
   for q in ((a,m),(m,b)):
    z=list(box);z[i]=q;stack.append((tuple(z),depth+1))
  print('chart high cosine count',n_high,'cumulative boxes',seen,'leaves',leaves,'maxdepth',maxdepth,flush=True)
 print('exact bound cosh E >=',C,'E >=',math.acosh(float(C)),'boxes',seen,'leaves',leaves,'depth',maxdepth)
prove(F(9,8))
prove(F(2),True)
u=F(-1,100); si=2*u/(1+u*u); co=(1-u*u)/(1+u*u)
s=s0+3*r*(1-co); H=((1+si)/2)**3; S=3*si*si
upper=(s*s+H+S)**2/(4*s*s*H); assert upper<F(1133,1000)**2
sm=s0+6*r; C2=(sm*sm+1)/(2*sm); assert F(1133,1000)<C2<F(2)
print("exact ordered cosh bounds for zero internal eigenvalue:",F(9,8),"<= q1,1/3 <",F(1133,1000),"< q2/3 =",float(C2),"< q0 >=",2)
