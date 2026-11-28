"""Exact derivative-ODE and phase-cancellation model; not evaluation of CM torsion points."""
from fractions import Fraction as F
from math import comb
from itertools import product
import json

def mul(a,b,n):
 return [sum((comb(k,i)*a[i]*b[k-i] for i in range(k+1)),F(0)) for k in range(n+1)]
def val(x,p):
 if not x:return float('inf')
 def v(n):
  n=abs(n);k=0
  while n%p==0:n//=p;k+=1
  return k
 return v(x.numerator)-v(x.denominator)
def rec(a,L,r0,s0,K):
 r=[r0,s0];B=[F(0)];G=[F(1)]
 for n in range(K):
  rr=mul(r,r,n)
  rrr=mul(rr,r,n)
  r.append(2*rrr[n]+a*a*r[n]/4)
  B.append(-rr[n]-(L if n==0 else 0))
  G.append(mul(B,G,n)[n])
 return r[:K+1],G

def theta_ode(a,L,x0,y0,A,K):
 x=[x0];y=[y0];B=[A];G=[F(1)]
 for n in range(K):
  xx=mul(x,x,n)
  G.append(mul(B,G,n)[n]);B.append(-x[n]-(L if n==0 else 0))
  x.append(2*y[n]+a*x[n]);y.append(3*xx[n]-a*y[n]+(1 if n==0 else 0))
 return x,y,G

checks=0; phase_checks=0; balance_checks=0; curve_checks=0; examples=[]
for p,depth,r0,K in product((11,23,43),(1,3,7),(0,1,2,3),(8,16)):
 r0=F(r0);a=r0**3;L=F(3);s0=(r0**4+2)/2
 assert s0*s0==r0**4+1+a*a*r0*r0/4
 r,G=rec(a,L,r0,s0,K)
 x0=r0*r0;y0=r0*s0-a*x0/2
 A=F(1,p**depth)
 x,y,H=theta_ode(a,L,x0,y0,A,K)
 _,_,G2=theta_ode(a,L,x0,y0,F(0),K)
 assert G==G2
 checks+=K+1
 assert x==mul(r,r,K)
 curve_checks+=K+1
 assert all(val(v,p)>=0 for v in G+r)
 checks+=2*(K+1)
 assert H==mul([A**i for i in range(K+1)],G,K)
 for k,v in enumerate(H):
  assert val(v,p)==-depth*k
  phase_checks+=1
 R=mul(r,G,K)
 Hminus=mul([(-A)**i for i in range(K+1)],R,K)
 assert mul(H,Hminus,K)==mul(G,R,K)
 balance_checks+=K+1
 assert all(val(v,p)>=0 for v in mul(H,Hminus,K))
 if r0==1 and p==11 and K==16:
  examples.append(dict(p=p,depth=depth,degree=K,uncentered_valuation=val(H[K],p),centered_valuation=val(G[K],p),balanced_min=min(val(v,p) for v in mul(H,Hminus,K))))
print(json.dumps(dict(cases=3*3*4*2,integrality_and_recurrence_checks=checks,curve_checks=curve_checks,phase_valuation_checks=phase_checks,balanced_product_checks=balance_checks,examples=examples),indent=2))
