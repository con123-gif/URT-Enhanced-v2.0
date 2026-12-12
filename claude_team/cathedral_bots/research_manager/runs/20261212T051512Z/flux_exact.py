"""Run after importing hopf.py; exact triangle orientation and parity."""
from hopf import *
def det3(a,b,c):
    return sm(scale(mul(a[p[0]],mul(b[p[1]],c[p[2]])),(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))) for p in it.permutations(range(3)))
def signq(a):
    u,v=a
    lo=u*10**6+min(v*1618033,v*1618034);hi=u*10**6+max(v*1618033,v*1618034)
    assert lo>0 or hi<0
    return 1 if lo>0 else -1
hexps=[]
for i,j,l in it.combinations(range(12),3):
    if not(ico[i,j] and ico[j,l] and ico[l,i]):continue
    if signq(det3(*(H[fib[t,0]][1:] for t in (i,j,l))))<0:j,l=l,j
    starts=[]
    for u,v in ((i,j),(j,l),(l,i)):
        s=set(np.flatnonzero(B[u,v]));starts.append(next(a for a in s if (a+1)%10 in s))
    hexps.append((2*sum(starts)+3)%20)
assert hexps==[1]*20
print('exact outward triangle phase exponent modulo 20:',hexps)
