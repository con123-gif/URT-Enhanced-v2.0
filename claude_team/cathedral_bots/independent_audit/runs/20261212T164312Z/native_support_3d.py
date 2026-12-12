"""Extend exact U1 support witness to a non-degenerate 3x3x3 torus.
No LP, all arithmetic rational multiples of native support delta.
"""
from fractions import Fraction as F
import itertools as it
N=3; sites=list(it.product(range(N),repeat=3)); ss=list(it.product((-1,0),repeat=3)); idx={s:i for i,s in enumerate(ss)}
b=[F(0),F(4,5),F(2,5)];c=[F(19,10),F(21,10),F(17,10)]
u=[[F(v) for v in line.split()] for line in ['0 -3/4 3/4 0 -19/20 -19/20 0 0','-1/5 -19/20 3/4 0 -23/20 -23/20 0 0','-1/5 -1/5 19/20 19/20 0 -3/4 3/4 0']]
def add(x,s):return tuple((a+b)%N for a,b in zip(x,s))
def field(which,x,i):return which[x[0]] if i==1 else F(0)
def U(x,s):return u[x[0]][idx[s]]
res=[];square=[]
for x,i,lo in it.product(sites,range(3),ss):
    if lo[i]!=-1:continue
    hi=list(lo);hi[i]=0;hi=tuple(hi);ei=tuple(int(j==i) for j in range(3))
    res.extend([U(x,hi)-U(add(x,ei),lo)-field(b,x,i),U(x,hi)-U(x,lo)-field(c,add(x,lo),i)])
for x,(i,j),which in it.product(sites,it.combinations(range(3),2),[b,c]):
    ei=tuple(int(k==i) for k in range(3));ej=tuple(int(k==j) for k in range(3))
    square.append(field(which,x,i)+field(which,add(x,ei),j)-field(which,add(x,ej),i)-field(which,x,j))
assert len(res)==648 and max(map(abs,res))==F(19,20)
assert max(map(abs,square))==F(4,5)
# Reverse, fix x=1,z=0,s_x=-1,s_z=0, sum bottom minus top along y-cycle.
# u_minus(x,y+1,z) terms telescope with u_minus(x,y,z), even modulo 2pi.
sep=N*(c[1]-b[0]);budget=2*N
assert sep>budget
print('3x3x3 distinct spatial vertices',len(sites),'triangle residual count',len(res),'max residual',max(map(abs,res)))
print('boundary square checks',len(square),'max flux',max(map(abs,square)))
print('reverse cycle mismatch',sep,'delta; triangle budget',budget,'delta; impossible whenever delta<pi/(63/10)')
print('native asymmetric support extends beyond collapsed 1-site directions')
