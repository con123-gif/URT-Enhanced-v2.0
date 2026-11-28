"""Exact finite graph-square conductor restriction, cyclic prime-power rings.
Toy split summand charts, not native theta evaluation.
"""
from itertools import product
from math import gcd
import random,json

def reduce_cyclo(c,p,d):
    N=p**d; m=N//p
    c=list(c)
    for i in range(N-1,N-m-1,-1):
        a=c[i]
        for j in range(p-1):c[i-(p-1-j)*m]-=a
        c[i]=0
    return c[:N-m]

def mats(p,d,a):
    N=p**d
    for H in product(range(N),repeat=a*a):
        det=H[0] if a==1 else H[0]*H[3]-H[1]*H[2]
        if det%p:yield H,det

def chi(det,p):
    return 1 if p==2 or pow(det%p,(p-1)//2,p)==1 else -1

def check(p,h,s,a,n,seed):
    N=p**h; L=p**s; lift=p**(h-s); b=1
    rng=random.Random(seed)
    high=list(mats(p,h,a)); low=list(mats(p,s,a))
    F={(H,k):rng.randrange(-3,4) for H,_ in low for k in product(range(L),repeat=n)}
    cases=[tuple(rng.randrange(N) for _ in range(n)),tuple(lift*rng.randrange(L) for _ in range(n)),(0,)*n]
    for u in cases:
        lhs=[0]*N;rhs=[0]*N
        for H,det in high:
            H0=tuple(x%L for x in H);c=chi(det,p)
            for k in product(range(N),repeat=n):
                lhs[sum(x*y for x,y in zip(k,u))%N]+=c*F[H0,tuple(x%L for x in k)]
        if all(x%lift==0 for x in u):
            u0=tuple(x//lift for x in u)
            for H,det in low:
                c=chi(det,p)
                for k in product(range(L),repeat=n):
                    rhs[lift*(sum(x*y for x,y in zip(k,u0))%L)]+=c*F[H,k]*lift**(a*a+n)
        assert reduce_cyclo(lhs,p,h)==reduce_cyclo(rhs,p,h),(p,h,s,a,n,u)
    return len(cases),len(high)*N**n

checks=0; operations=0; cases=[]
for p,h,s,a,n in [(p,h,s,1,n) for p in (2,3,5,7) for h in range(2,5) for s in range(1,h) for n in (1,2) if p**(h*(1+n))<=500000]+[(2,2,1,2,1),(2,3,1,2,1),(2,3,2,2,1),(3,2,1,2,1)]:
    c,o=check(p,h,s,a,n,20261128+100*p+10*h+s+a+n)
    checks+=c;operations+=c*o;cases.append([p,h,s,a,n,c,o])
print(json.dumps({'exact_checks':checks,'direct_terms':operations,'parameter_sets':len(cases),'failures':0,'cases':cases},indent=2))
