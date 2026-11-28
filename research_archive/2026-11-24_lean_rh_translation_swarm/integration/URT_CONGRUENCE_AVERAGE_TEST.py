"""Exact finite congruence-average model; not the native theta kernel.
Reproduce: OPENBLAS_NUM_THREADS=1 python URT_CONGRUENCE_AVERAGE_TEST.py
Uses native RH scheduler rank-2 pi/e golden-angle formula with d,b adapted.
"""
import math,json,random
import numpy as np
from math import comb
from fractions import Fraction
PHI=(1+math.sqrt(5))/2; ANGLE=2*math.pi/PHI**2; SCALE=math.pi/math.e
def vp(n,p):
    if n==0:return math.inf
    a=0
    while n%p==0:n//=p;a+=1
    return a
def val(x,p):return vp(x.numerator,p)-vp(x.denominator,p) if x else math.inf
def rank2(d,b,angle=ANGLE):
    i=np.arange(len(d)); U=math.sqrt(SCALE/len(d))*np.stack((np.cos(i*angle),np.sin(i*angle)),axis=1)
    di=1/np.asarray(d,float);b=np.asarray(b,float)
    c=np.linalg.solve(np.eye(2)+U.T@(di[:,None]*U),U.T@(di*b))
    x=di*(b-U@c)
    assert np.max(np.abs(np.asarray(d)*x+U@(U.T@x)-b))<1e-8
    return x
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def reduce(a,f):
    a=list(a); e=len(f)-1
    while len(a)>e:
        k=len(a)-1;c=a.pop()
        if c:
            for j in range(e):a[k-e+j]-=c*f[j]
    return trim(a)
def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return trim(c)
def mulpi(a,f):return reduce([0]+a,f)
def scale(a,k):return trim([k*v for v in a])
def cyclo_pi(p,e):
    return [sum(comb(j*p**(e-1),k) for j in range(p) if j*p**(e-1)>=k) for k in range((p-1)*p**(e-1)+1)]
def vpoly(a,p,h):return min((Fraction(vp(c,p))+Fraction(i,h) for i,c in enumerate(a) if c),default=math.inf)
plain=twisted=direct=exact_regime=0; minslack=None;samples=[]
for p in (2,3,5,7,11):
  for d in range(1,6):
    N=p**d; K=min(128,N-1)
    for k in range(K+1):
      actual=val(Fraction(comb(N,k+1),N),p)
      assert actual==-vp(k+1,p);plain+=1
      if N<=343 and k<=24:
        assert sum(comb(t,k) for t in range(N))==comb(N,k+1);direct+=1
    for e in range(1,d+1):
      h=(p-1)*p**(e-1)
      if h>128:continue
      f=cyclo_pi(p,e); assert f[-1]==1 and vp(f[0],p)==1 and all(v%p==0 for v in f[:-1])
      T=[]; power=[1]; worstloss=Fraction(0)
      for k in range(1,K+1):
        T=add(scale(add(T,mulpi(T,f)),-1),scale(power,comb(N,k)))
        power=mulpi(power,f)
        vv=vpoly(T,p,h)-d-Fraction(k,h) if T else math.inf
        bound=-max(Fraction(vp(j,p))+Fraction(k-j+1,h) for j in range(1,k+1))
        assert vv>=bound
        if k<=h:
          assert vv==bound
          s=vp(max(p**i for i in range(d+1) if p**i<=k),p)
          assert vv==-Fraction(s)-Fraction(k-p**s+1,h)
          exact_regime+=1
        twisted+=1
        if vv!=math.inf:
          sl=vv-bound; minslack=sl if minslack is None else min(minslack,sl)
          worstloss=max(worstloss,-vv)
        if N<=27 and k<=8:
          zp=[1]; total=[]
          for t in range(N):
            total=add(total,scale(zp,comb(t,k)))
            zp=add(zp,mulpi(zp,f))
          for _ in range(k):total=mulpi(total,f)
          assert total==T;direct+=1
      samples.append((p,d,e,K,str(worstloss)))
rng=random.Random(20261128); totals={k:0 for k in ('sequential','random','shallow_score','urt','phase_control','exact_valuation')}; cases=0; wins=ties=losses=0
for p in (2,3,5,7,11):
 for K in (31,63,127,255,511):
  ks=list(range(K+1)); mx=max(vp(k+1,p) for k in ks)
  if mx<2:continue
  for trial in range(20):
   ids=ks.copy();rng.shuffle(ids);N=len(ids); hit=np.array([vp(k+1,p)==mx for k in ids]); b=np.array([1+min(1,vp(k+1,p)) for k in ids]); d=np.ones(N)
   def first(order):return next(i+1 for i,j in enumerate(order) if hit[j])
   orders={'sequential':np.argsort(ids),'random':np.arange(N),'shallow_score':np.argsort(-b,kind='stable'),'urt':np.argsort(-rank2(d,b),kind='stable'),'phase_control':np.argsort(-rank2(d,b,angle=2*math.pi*math.sqrt(2)% (2*math.pi)),kind='stable'),'exact_valuation':np.argsort([-vp(k+1,p) for k in ids],kind='stable')}
   c={name:first(order) for name,order in orders.items()}
   for name,x in c.items():totals[name]+=x
   wins+=c['urt']<c['shallow_score'];ties+=c['urt']==c['shallow_score'];losses+=c['urt']>c['shallow_score'];cases+=1
print(json.dumps(dict(plain_checks=plain,exact_regime_checks=exact_regime,twisted_checks=twisted,independent_direct_checks=direct,minimum_twisted_bound_slack=str(minslack),samples=samples,search_cases=cases,total_candidate_checks=totals,urt_vs_shallow=dict(wins=wins,ties=ties,losses=losses)),indent=2))
