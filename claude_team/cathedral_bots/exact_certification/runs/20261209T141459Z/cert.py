from fractions import Fraction as F
from math import comb,isqrt
# Native Q168 (Q167,Q166,Q165 provenance) exact lumped matrices.
N=[[0,4,2,0,0],[2,0,0,1,2],[1,0,0,0,2],[0,5,0,1,0],[0,2,2,0,1]]
lev=[0,1,1,2,2]; size=[60,120,120,24,120]
A=[[0]*5 for _ in range(5)]; B=[[0]*5 for _ in range(5)]
for i in range(5):
 for j in range(5):
  if lev[j]<lev[i]: A[j][i]=N[i][j]
  if lev[j]>lev[i]: B[j][i]=N[i][j]
 A[i][i]=13-sum(A[j][i] for j in range(5)); B[i][i]=13-sum(B[j][i] for j in range(5))
assert all(sum(M[j][i] for j in range(5))==13 for M in (A,B) for i in range(5))
assert all(size[i]*N[i][j]==size[j]*N[j][i] for i in range(5) for j in range(5) if lev[i]!=lev[j])
# Exact endpoint enclosure for p by integer square roots.
D=10**24;s=isqrt(5*D*D); assert s*s<5*D*D<(s+1)**2
p0=F(490,739)+F(105*s,1478*D); p1=F(490,739)+F(105*(s+1),1478*D)
assert 0<p0<p1<1
# L and p L^-1 in interval arithmetic; multiply each integer polynomial coefficient by interval scalars.
def I(x): return (F(x),F(x))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v),max(v)
p=(p0,p1);q=(1-p1,1-p0); Z=I(0); O=I(1)
L=[[O,Z,Z,Z,Z],[Z,O,q,Z,Z],[Z,Z,p,Z,Z],[Z,Z,Z,I(F(1,2)),I(F(3,4))],[Z,Z,Z,I(F(1,2)),I(F(1,4))]]
R=[[p,Z,Z,Z,Z],[Z,p,(-q[1],-q[0]),Z,Z],[Z,Z,O,Z,Z],[Z,Z,Z,mul(I(-1),p),mul(I(3),p)],[Z,Z,Z,mul(I(2),p),mul(I(-2),p)]]
# generate polynomial coefficient matrices of (A+xB)^k by exact integer recurrence.
def mm(a,b):return [[sum(a[i][h]*b[h][j] for h in range(5)) for j in range(5)] for i in range(5)]
def plus(a,b):return [[a[i][j]+b[i][j] for j in range(5)] for i in range(5)]
zero=[[0]*5 for _ in range(5)]
def power(k):
 P=[[[int(i==j) for j in range(5)] for i in range(5)]]
 for _ in range(k):
  P=[plus(mm(A,P[d]) if d<len(P) else zero, mm(B,P[d-1]) if d else zero) for d in range(len(P)+1)]
 return P
# coefficient lower bounds of L P R, common denominator; exact all x>=0.
def lower(P):
 from math import lcm
 C=[[[] for _ in range(5)] for _ in range(5)]
 W=[[[[(mul(L[i][h],R[l][j])) for l in range(5)] for h in range(5)] for j in range(5)] for i in range(5)]
 denom=lcm(*(v[0].denominator for a in W for b in a for c in b for v in c)) # P nonnegative, lower endpoints only
 Wi=[[[[int(v[0]*denom) for v in c] for c in b] for b in a] for a in W]
 for M in P:
  for i in range(5):
   for j in range(5): C[i][j].append(sum(Wi[i][j][h][l]*M[h][l] for h in range(5) for l in range(5)))
 return C,denom
# Interval [a/d,b/d]: transform x=(a+b*t)/(d*(1+t)); all coefficients positive => polynomial >0.
# Homogeneous Horner; use integer coefficients of powers (1+t)^j.
def transformed(c,a,b,d):
 n=len(c)-1; v=[c[-1]];dp=1
 for r in range(1,n+1):
  dp*=d; s=c[n-r]*dp
  u=[0]*(r+1)
  for j,w in enumerate(v):u[j]+=a*w;u[j+1]+=b*w
  for j in range(r+1):u[j]+=s*comb(r,j)
  v=u
 return v
if __name__=='__main__':
 import sys
 k=int(sys.argv[1]) if len(sys.argv)>1 else 128
 P=power(k); C,DEN=lower(P)
 print('k',k,'p enclosure',p0,p1,'integer lower polynomial coefficients',len(C)*len(C[0])*(k+1),flush=True)
 for a,b,d in [(1,20000,20000),(1,7,2)]: # [0.00005,1], [0.5,3.5]
  failures=[];minsign=1
  for i in range(5):
   for j in range(5):
    v=transformed(C[i][j],a,b,d)
    if min(v)<=0:failures.append((i,j,sum(w<=0 for w in v)))
  print('interval',F(a,d),F(b,d),'failures',failures,flush=True)
  assert not failures
 print('ALL EXACT POSITIVITY CHECKS PASSED')
 # Bound x for beta in [-1,8] without trusting floating point exponentials.
 def exp_upper(x,n=100):
  t=F(1);s=t
  for j in range(1,n+1):t=t*x/j;s+=t
  r=x/(n+2);assert r<1
  return s+(t*x/(n+1))/(1-r)
 g_hi=F(1237,1000) # fixed rational bound sqrt(5)-1
 assert (1+g_hi)**2>5
 assert exp_upper(8*g_hi)<20000 and exp_upper(g_hi)<F(7,2)
 print('beta [-1,8] contained in x slabs by exact exponential bounds')
 # Stronger Doeblin minorization M_ij >= eps*q_i. q=L*pi, pi=weights/Z.
 # Numerators q upper bounded coefficientwise, since x>=0.
 def conv(a,b):
  v=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):v[i+j]+=x*y
  return v
 from math import lcm
 z=[sum(size[j] for j in range(5) if lev[j]==i) for i in range(3)]
 Q=[[sum(L[i][j][1]*size[j] for j in range(5) if lev[j]==l) for l in range(3)] for i in range(5)]
 den=[13**k*comb(k,j) for j in range(k+1)]
 # C/DEN <= p L (A+xB)^k L^-1. compare C*Z/DEN to eps*p1*qnum*(13(1+x))^k.
 for eps in [F(1,2),F(1,4),F(1,8),F(1,16),F(1,32)]:
  fail=0
  for i in range(5):
   rhs=conv(den,[eps*p1*v for v in Q[i]])
   scale=lcm(DEN,*(v.denominator for v in rhs))
   for j in range(5):
    lhs=conv(C[i][j],z); poly=[int(x*(scale//DEN)-y*scale) for x,y in zip(lhs,rhs)]
    for a,b,d in [(1,20000,20000),(1,7,2)]:
     if min(transformed(poly,a,b,d))<0:fail+=1
  print('minorization epsilon',eps,'failed entry/slabs',fail,flush=True)
  if fail==0:break
 assert fail==0
 print('Uniform Doeblin KL contraction factor',1-eps,'per',k,'native bath steps')
