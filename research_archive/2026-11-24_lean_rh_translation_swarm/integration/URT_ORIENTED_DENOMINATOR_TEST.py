"""Exact orientation test in Q(sqrt(-7)); finite model, not CM jet evaluation."""
from itertools import product
import json
primes=[(11,1,2),(23,3,2),(43,5,2)]
def vpmod(a,p,cap):
    if not a:return cap
    n=0
    while a%p==0:a//=p;n+=1
    return n
checks=0; examples=[]
for p,a,b in primes:
    assert a*a+a*b+2*b*b==p
    roots=[r for r in range(p) if (r*r-r+2)%p==0]
    assert len(roots)==2
    for d,W,C in product(range(1,9),(0,1,2,7,16,31),(1,3,9)):
        cap=d*(2*C+W)+2
        mod=p**cap
        vals=[]
        for r in roots:
            power=p
            for _ in range(1,cap):
                r+=power*((-(r*r-r+2)//power)*pow(2*r-1,-1,p)%p)
                power*=p
            assert (r*r-r+2)%mod==0
            pi=(a+b*r)%mod; bar=(a+b*(1-r))%mod
            assert (pi*bar-p)%mod==0
            vpi=vpmod(pi,p,cap);vb=vpmod(bar,p,cap)
            assert sorted((vpi,vb))==[0,1]
            old=d*(2*C+W)
            new=vpmod((pow(p,d*C,mod)*pow(bar,d*W,mod))%mod,p,cap)
            assert new==d*(C+W*vb)
            assert new<=old
            vals.append(new);checks+=1
        assert sum(vals)==d*(2*C+W)
        if (d,W,C)==(8,31,3):examples.append(dict(p=p,depth=d,weight=W,old_per_embedding=old,new_at_two_embeddings=vals,old_norm_valuation=2*old,new_norm_valuation=sum(vals)))
print(json.dumps(dict(checks=checks,examples=examples),indent=2))
