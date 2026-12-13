#!/usr/bin/env python3
# Exact rational bounds, conditional 28+8 oscillator, no physical coupling inference.
from fractions import Fraction as F
a=F('0.04532797872910995'); pair00=F('0.01018560434585785'); pairmax=F('0.039'); c20=F(1396,1000000)
assert F(9,4)**2>5 and F(17,12)**2>2
assert sum(F(4,v) for v in [27,19,27,14,22])<1
assert F(7,2)-2*F(17,12)>F(1,12)
H=lambda m:40*(m+2)
def bounds(N):
 k=c20*F(N-1,19); delta=k-a; assert delta>0
 ke=2*pair00*(N-1); km=pairmax*N*(N-1)/2
 tau=delta/(2*k); oldgap=min(tau*ke/2,delta/(2*(1+2*km/ke)))
 gap=max(oldgap,F(45,100000000)*(N-1)/19)
 wP=F(H(N)**2,4); A=F(H(N),2); x=A
 b=F(H(N)*H(N+4),4)
 vX=4*H(N+3)*x
 wX=F(H(N+3)*H(N+7),4)*x
 wxx=F(H(N+3)**2,4)*x*x
 cap=F(1,N+8); r=b+vX+cap*(wX+wP*x)
 C=wxx+wP*x*x+24*r*r
 eps=F(1); p=0
 while not (eps<=cap and eps*eps*wP<=F(1,24) and 4*C*eps*eps<gap):eps/=10;p+=1
 print(N,'gap',gap,'C',C,'eps',eps,'error',float(C*eps**4),'Q/P',float(24*eps*(A+eps*b)),'P leakage',float(2*C*eps*eps/gap),'characters',N%3,(-N)%3)
for n in (618,619,620,622,700,1000,10000):bounds(n)
q=F('0.00007354036458194156545053849836075975602957053316467762044635455317666397')
alo=F('0.04532797872910993');print('N617 variational margin',float(alo-616*q));assert alo-616*q>0
