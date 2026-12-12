#!/usr/bin/env python3
# Exact stationary belt law for K (conditional minimal-jump unravelling).
import sympy as s
from itertools import product,combinations
phi=(1+s.sqrt(5))/2
v=list(map(s.Matrix,[(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]))
norm=s.simplify(v[0].dot(v[0])); E={tuple((i,j)) for i,j in combinations(range(12),2) if s.simplify((v[i]-v[j]).dot(v[i]-v[j]))==4}
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]
A=s.Matrix(12,12,lambda i,j:int(tuple(sorted((i,j))) in E));K=5*s.eye(12)-A+s.ones(12)/3+s.Matrix(12,12,lambda i,j:s.simplify(v[i].dot(v[j])/norm))
# Ico block of all-five vertex K: Laplacian plus 4P_const + 4P_dipole.
# Cross-solid bridge couples only constants/dipoles, so check both vanish.
seen=set();w=(-1+s.I*s.sqrt(3))/2
for f in F:
    ax=sum((v[i] for i in f),s.zeros(3,1));values=[s.simplify(ax.dot(x)**2) for x in v];small=min(values,key=float);belt=tuple(i for i,x in enumerate(values) if s.simplify(x-small)==0)
    if belt in seen:continue
    seen.add(belt);assert len(belt)==6
    adj={i:[j for j in belt if A[i,j]] for i in belt};assert all(len(q)==2 for q in adj.values())
    for nxt in adj[belt[0]]:
        cyc=[belt[0],nxt]
        while len(cyc)<6:cyc.append(next(j for j in adj[cyc[-1]] if j!=cyc[-2]))
        z=s.zeros(12,1)
        for k,i in enumerate(cyc):z[i]=s.expand(w**k)/s.sqrt(6)
        assert s.simplify(sum(z))==0 and all(s.simplify(x)==0 for x in sum((z[i]*v[i] for i in range(12)),s.zeros(3,1)))
        assert all(s.simplify(x)==0 for x in K*z-6*z)
        # exact minimal flux from each position; two possible outgoing offsets.
        for k,j in enumerate(cyc):
            current=[s.simplify(12*s.im(s.conjugate(z[cyc[(k+d)%6]])*K[cyc[(k+d)%6],j]*z[j])) for d in range(1,6)]
            rates=[x if x>0 else 0 for x in current]
            expect=[s.sqrt(3)*(s.Rational(2,3)-1/s.sqrt(5)),0,0,s.sqrt(3)*(1/s.sqrt(5)-s.Rational(1,3)),0]
            assert all(s.simplify(x-y)==0 for x,y in zip(rates,expect))
assert len(seen)==10
p=2-3/s.sqrt(5);q=1-p
print('exact all ten axes and both orientations PASS')
print('minimal rate total',s.sqrt(3)/3,'dwell',s.sqrt(3),'next neighbor p=',p,'reverse-two q=',q)
print('numerics',s.N(p,16),s.N(q,16),'six adjacent forward events',s.N(p**6,16))
# At uniform p_i=1/6 add symmetric per-edge traffic b; every directional increment gets b/p_i.
# New nearest forward/reverse normalized ratio, net current unchanged for any b>=0.
b=s.symbols('b',nonnegative=True);total=s.sqrt(3)/3+12*b
print('with reciprocal edge traffic b: nearest forward',s.factor((s.sqrt(3)/3*p+6*b)/total),'nearest reverse',s.factor(6*b/total))
