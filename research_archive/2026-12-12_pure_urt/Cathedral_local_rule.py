"""One repeated rule on five centred Platonic solids. Python 3.10+ and NumPy.
Run with: python3 Cathedral_local_rule.py
The discrete calculation uses integer arithmetic. The old angular probe is
evaluated separately at the end. No experimental numbers are used.

Choose a centre reference c=+1. Each shell vertex has a sign s_i.
For each face f, form a cell from its corners and the centre. Compare
the local sum to c. The cost is the number of extra equal-sign pairs in
the list [-c, s_i for i on the face] above the most balanced possible list.
Subtracting this constant per cell has no effect on any update.
Test a sign against the incident cells. Flip only for a strict decrease.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import pi, sqrt
import numpy as np


def solids():
    # Purely combinatorial, including the two pentagonal belts. No phi needed.
    tetra = list(combinations(range(4), 3))
    octa = list(product((0, 1), (2, 3), (4, 5)))
    cube = [tuple(i for i in range(8) if (i >> j) & 1 == b)
            for j in range(3) for b in (0, 1)]
    ico = []
    for i in range(5):
        j = (i+1) % 5
        ico += [(10,i,j), (i,j,i+5), (j,i+5,j+5), (11,i+5,j+5)]
    dodeca = [tuple(a for a, f in enumerate(ico) if i in f) for i in range(12)]
    return {'Tetrahedron': (4, tetra), 'Cube': (8, cube),
            'Octahedron': (6, octa), 'Dodecahedron': (20, dodeca),
            'Icosahedron': (12, ico)}


def energies(n, faces, states):
    # Bit 1 is a negative outer sign (opposed to c). A sign appears once
    # per incident cell. Local lookup counts the number of equal pairs
    # minus the minimum, equivalently ((sum_i s_i - c)^2 - parity)/4.
    out = np.zeros(len(states), dtype=np.int16)
    for f in faces:
        k = len(f)
        r = sum(((states >> i) & 1).astype(np.int16) for i in f)
        out += ((k - 2*r - 1)**2 - ((k+1) % 2)) // 4
    return out


def counts(ids):
    return dict(sorted(Counter(int(s).bit_count() for s in ids).items()))


def check_icosa(faces, states, cost, local):
    pairs = Counter(tuple(sorted(e)) for f in faces for e in combinations(f, 2))
    assert len(pairs)==30 and set(pairs.values())=={2}
    assert set(Counter(i for f in faces for i in f).values())=={5}
    k = np.array([int(s).bit_count() for s in states])
    x = sum(((states >> i) & (states >> j) & 1) for i,j in pairs)
    assert np.array_equal(cost, 20 - 5*k + 4*x)
    assert Counter(cost[local].tolist()) == {4:30, 8:15}
    assert np.all(k[local]==4)
    for s in states[local]:
        r = Counter(sum((int(s)>>i)&1 for i in f) for f in faces)
        assert r==({0:2, 1:16, 2:2} if cost[s]==4 else {0:4, 1:12, 2:4})
    # Independently check the best layout set against the old spin energy
    # sum_edges s_i*s_j - phi*sum_i s_i, using integer comparisons.
    shell = sum(1-2*(((states >> i) ^ (states >> j)) & 1) for i,j in pairs)
    mag = 12 - 2*k
    assert np.array_equal(2*shell - 5*mag, 2*cost - 40)
    def positive(a,b):
        # a + b*sqrt(5) > 0 for integers a,b.
        if b==0: return a>0
        if b>0: return a>=0 or 5*b*b>a*a
        return a>0 and a*a>5*b*b
    best = states[cost==cost.min()]
    first = int(best[0])
    for s in states:
        b = int(mag[first]-mag[s])
        a = int(2*(shell[s]-shell[first]))+b
        assert ((a,b)==(0,0) if cost[s]==cost.min() else positive(a,b))
    # Control: count each graph edge once, rather than once per incident cell.
    edge_only = shell - mag
    control = counts(states[edge_only==edge_only.min()])
    assert control == {4:30,5:120,6:72}
    print('Unit-edge control, ground layouts grouped by opposed count',control)
    # Characterise every downhill path by dynamic programming (fixed centre).
    reachable = {}
    longest = {}
    for code in np.argsort(cost):
        s = int(code)
        lower = [s^(1<<i) for i in range(12) if cost[s^(1<<i)]<cost[s]]
        reachable[s] = (set().union(*(reachable[t] for t in lower))
                        if lower else {int(cost[s])})
        longest[s] = 1+max(longest[t] for t in lower) if lower else 0
    print('Possible terminal costs per initial pattern',
          Counter(tuple(sorted(t)) for t in reachable.values()))
    print('Maximum number of strict flips',max(longest.values()))
    # Parallel control at fixed centre. A still state is counted separately.
    step = states.copy()
    for i in range(12):
        step ^= (cost[states^(1<<i)]<cost).astype(np.int32)<<i
    assert step[0]==4095 and step[4095]==0
    periods = Counter()
    for s in states:
        seen = {}
        while s not in seen:
            seen[s] = len(seen)
            s = step[s]
        periods[len(seen)-seen[s]]+=1
    assert periods=={1:165,2:3931}
    assert max(longest.values())==16
    print('Parallel control, starts by eventual period',periods)
    print('Example of best pattern, opposed outer indices',
          [i for i in range(12) if (first>>i)&1])
    return Q(12-2*int(k[first]),12)


def probe(m):
    # Separately assume the 8 December shell clock, residence factor and
    # a calibrated two-sign transition: p(j | i) proportional to p_j exp(h*i*j).
    # Use exact value and derivative p0,d0 at h=0. Start at the unbiased law.
    p = {i:(1+i*m)/2 for i in (-1,1)}
    d = {i:Q(0) for i in p}
    slopes = []
    for _ in range(4):
        follow = {j:Q(0) for j in p}
        slope = Q(0)
        for i,j in product(p,repeat=2):
            joint = d[i]*p[j] + p[i]*p[j]*i*(j-m)
            follow[j] += joint
            slope += i*j*joint
        assert sum(follow.values())==0
        d = follow
        slopes.append(slope)
    assert slopes==[1-m*m]+[1-m**4]*3
    # Every unbiased transition has identical rows p. It sends a zero-sum
    # derivative of the previous distribution to zero. Thus the derivative
    # of the one-site law is constant after the first choice, and the pair
    # derivative is constant after the second. This is a linear response.
    print('Conditional adjacent-product slopes after 1 to 4 transitions',slopes)
    phi = (1+sqrt(5))/2
    print('With archived clock and centre occupancy', float(slopes[-1])*pi/(13*phi))


def main():
    terminal_product = ground_product = 1
    for name,(n,faces) in solids().items():
        assert set(i for f in faces for i in f)==set(range(n))
        states = np.arange(1<<n, dtype=np.int32)
        cost = energies(n, faces, states)
        local = np.ones(len(states),dtype=bool)
        for i in range(n):
            local &= cost <= cost[states ^ (1<<i)]
        free = local & (cost <= cost[::-1])  # centre flip via global sign reversal
        best = cost==cost.min()
        print(name,'patterns',len(states),'min cost',cost.min())
        print('  Opposed count -> layout count, per choice of centre sign')
        print('  Global',counts(states[best]),'terminal',counts(states[local]),
              'centre also stable',counts(states[free]))
        # Exact auxiliary connection test. Identify just the five centres.
        # Every terminal shell configuration also resists a flip of its own
        # centre. At a joint shell minimum the centre cost changes thus sum
        # to a nonnegative value. Conversely, every stable full configuration
        # must be stable under all shell flips, so the product count is exact.
        assert np.array_equal(local,free)
        terminal_product *= int(local.sum())
        ground_product *= int(best.sum())
        if name=='Icosahedron':
            assert np.array_equal(free,local)
            m = check_icosa(faces,states,cost,local)
            probe(m)
    print('Shared-centre network, both orientations, ground and terminal',
          2*ground_product,2*terminal_product)
    assert 2*terminal_product == 504900000


if __name__=='__main__':
    main()
