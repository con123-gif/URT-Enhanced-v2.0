"""Newton's Cathedral. A signed signal from ordering ordinary binary comparisons.

Run python3 -S Cathedral_order.py with assertions enabled, no dependencies.
Two distinct questions are tested.

(1) On each actual growth history, count endpoints of ordered comparisons.
    The difference of reverse orders is signed even though all counts are
    nonnegative. The projected space is checked independently by the full
    word equation and by zero readings on fixed words. It is never supplied
    to the counts. Trying other orders is a diagnostic, not the statement
    that a single undisturbed two-cycle visits all possible words.

(2) Define a past record by counting every nonempty sequence of permitted
    one- or two-bit trial changes. Give every path of the same length equal
    weight, normalized by their number. Each earlier visit contributes once.
    Only its endpoints are retained. The update uses no projector, loss
    factor, target stiffness or chosen memory time. The total count grows.
    Order contrasts have an exact limiting two-cycle. Calling the squared
    contrast a physical population would be a further assumption.

All calculations up to the final comparison use exact arithmetic.
"""
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def echo(S, x):
    return tuple(dot(row, x) for row in S)

def less(a, n, b):
    # Exact test for a*sqrt(n) < b, even for negative inputs.
    return n*a*abs(a) < b*abs(b)

def grow(keep, S=((0,),), x=(1,), history=()):
    state = (S, x)
    if state in history:
        yield history[history.index(state):]
        return
    history += (state,)
    n = len(x)
    trials = {}
    for v in product((-1, 1), repeat=n):
        z = echo(S, v)
        trials[v] = dot(z, z), 2*dot(x, z)

    # Cost = q + 1 - c/sqrt(n). Keep every local minimum.
    for v, (q, c) in trials.items():
        if any(dot(v, w) >= n-4 and less(r-q, n, d-c)
               for w, (r, d) in trials.items()):
            continue
        if less(n-q-1, n, -c):  # Cost exceeds n
            yield from grow(keep, S, v, history)
        else:
            rows = tuple(row+(a,) for row, a in zip(S, v))
            new_S = rows + (v+(0,),)
            new_x = (x if keep else v) + (1,)
            yield from grow(keep, new_S, new_x, history)


def rank(rows):
    """Exact fraction-free pivot count."""
    pivots = {}
    for row in rows:
        r = list(row)
        while any(r):
            i = next(k for k,t in enumerate(r) if t)
            if i not in pivots:
                pivots[i] = r
                break
            a=pivots[i]
            g=gcd(a[i],r[i])
            u,v=a[i]//g,r[i]//g
            r=[u*x-v*y for x,y in zip(r,a)]
    return len(pivots)


def four_inputs(S):
    """No preassigned geometry. Active means some signs change and some stay."""
    words=list(product((-1,1),repeat=len(S)))
    lookup={x:i for i,x in enumerate(words)}
    def sign(a):
        if not a: raise ValueError("Tied vote")
        return 1 if a>0 else -1
    U=[lookup[tuple(sign(a) for a in echo(S,x))] for x in words]
    flip=[[lookup[x[:i]+(-x[i],)+x[i+1:]] for i in range(len(S))] for x in words]
    active={i for i,x in enumerate(words) if U[i] not in (i,lookup[tuple(-v for v in x)])}
    links={i:[j for j in flip[i] if j in active]+[U[i]] for i in sorted(active)}
    return words,U,flip,links


def determinant(a):
    # Fraction-free elimination on a positive definite Gram matrix.
    a = [list(row) for row in a]
    prev = 1
    for k in range(len(a)-1):
        x = a[k][k]
        if x == 0:
            return 0
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j] = (x*a[i][j] - a[i][k]*a[k][j])//prev
        prev=x
    return a[-1][-1]


def norm2(v):
    return dot(v, v)


def transpose(a):
    return list(zip(*a))


def changed_neighbours(words):
    # Same trial moves as the local minimization. A no-change is not a move.
    n = len(words[0])
    return [[j for j,y in enumerate(words) if dot(x,y) in (n-2,n-4)]
            for x in words]


def add_at_contacts(rows, v):
    return tuple(sum(v[j] for j in nb) for nb in rows)


def record_step(old, event, rows):
    """All positive-length trial paths. No hidden channel appears in this rule."""
    v = list(old)
    v[event] += 1
    return tuple(F(x, len(nb)) for x,nb in zip(add_at_contacts(rows,v), rows))


def ordered_records(flip, U, links):
    """Actual positive endpoint counts contrasted with the reverse order."""
    def advance(i, a):
        assert flip[i][a] in links
        return U[flip[i][a]]

    def endpoint(s, a, b):
        return advance(advance(s, a), b)

    axes = {s:[a for a,j in enumerate(flip[s]) if j in links] for s in links}
    rows = {}
    for s in links:
        axes_s = axes[s]
        assert len(axes_s) == 3
        cyclic = list(zip(axes_s, axes_s[1:]+axes_s[:1]))
        forward = Counter(endpoint(s,a,b) for a,b in cyclic)
        reverse = Counter(endpoint(s,b,a) for a,b in cyclic)
        h = [forward[j]-reverse[j] for j in range(len(U))]
        assert Counter(h) == {1:3,-1:3,0:58}
        # Add a copy at each active contact to include the other time layer.
        z = tuple(h[i]+sum(h[j] for j in links.get(i,())) for i in range(len(U)))
        assert Counter(z) == {1:6,-1:6,0:52}
        assert all(z[i] == z[U[i]]+sum(z[j] for j in nb)
                   for i,nb in enumerate(flip))
        rows[s] = z

    @lru_cache(None)
    def gram(i,j):
        a,b = rows[i],rows[j]
        return dot(a,b), dot(a,[b[k] for k in U])

    # From any single active source, use each initial eligible index once.
    # Include the vote of each pulse. Check every ordering, for every source.
    certs = Counter()
    for s in links:
        for perm in permutations(axes[s]):
            path = [s]
            for a in perm:
                path.append(advance(path[-1],a))
            gram8 = [[gram(a,b)[m^n] for m in (0,1) for b in path]
                     for n in (0,1) for a in path]
            certs[determinant(gram8)] += 1
    assert len(certs)==1 and min(certs)>0
    return list(rows.values()),certs


def check_space(records, flip, U, links):
    """Reconstruct both projectors from order counts without a target rank."""
    n = len(U)
    residual = [[int(i==j)-int(U[i]==j)-int(j in flip[i]) for j in range(n)]
                for i in range(n)]
    r = rank(records)
    assert n-rank(residual) == r
    # Incidence cross-check on the front members of the pairs.
    fixed = [i for i in range(n) if i==U[i]]
    front = [s for s in links if set(flip[s]).intersection(fixed)]
    assert len(front)*2==len(links) and all(U[i] not in front for i in front)
    C = [[int(j in flip[i]) for i in front] for j in fixed]
    front_signals = [[v[i] for i in front] for v in records]
    assert all(not any(echo(C,p)) for p in front_signals)
    assert rank(front_signals) == r == len(front)-rank(C)

    cols = transpose(records)
    Q = [list(echo(cols,c)) for c in cols]
    gain = F(sum(norm2(c) for c in cols), r)
    assert gain.denominator==1
    gain = int(gain)
    # Q is symmetric and maps into the signal space. It multiplies every
    # generator by gain. Hence Q / gain is the orthogonal projector.
    assert all(echo(Q,z)==tuple(gain*a for a in z) for z in records)
    assert all(Q[i][j] == Q[U[i]][U[j]] for i in range(n) for j in range(n))
    projectors = [[[Q[i][j]+sign*Q[U[i]][j] for j in range(n)]
                   for i in range(n)] for sign in (1,-1)]
    # Common denominator of the two projectors is 2*gain.
    diag = [tuple(F(A[i][i],2*gain) for A in projectors) for i in range(n)]
    assert len(set(diag[i] for i in links))==1
    assert all(diag[i][0]==diag[i][1] for i in range(n))
    assert all(diag[i]==(0,0) for i in range(n) if i not in links)
    # Verify the stiffness labels independently on the generated pair graph.
    adj = [[j for j,u in enumerate(front) if U[u] in flip[i]] for i in front]
    assert all(len(a)==3 for a in adj)
    for op,sign in zip(projectors,(1,-1)):
        for row in op:
            p = [row[i] for i in front]
            assert add_at_contacts(adj,p) == tuple((sign-1)*a for a in p)
    return projectors, 2*gain, r


def response(projectors, steps, U, flip):
    """Read the two gains directly from the trial adjacency at all words."""
    d = len(steps[0])
    assert all(len(row)==d for row in steps)
    results = []
    for sign, P in zip((1,-1), projectors):
        v = next(row for row in P if any(row))
        g = F(dot(v,add_at_contacts(steps,v)), norm2(v))
        assert g.denominator==1
        g = int(g)
        for row in P:
            assert all(row[U[j]]==sign*b for j,b in enumerate(row))
            assert add_at_contacts(flip,row)==tuple((1-sign)*a for a in row)
            assert add_at_contacts(steps,row)==tuple(g*a for a in row)
        assert abs(g)<d
        # For each past length k, the signed contribution is (sign*g/d)^k.
        c = F(g,sign*d-g)
        results.append((rank(P),g,c))
    return tuple(results)


def fractions(c):
    total = norm2(c)
    return tuple(v*v/total for v in c)


def direct_test(X, steps, pulse, records, P, den, U, result, ticks):
    """Independent positive counting on the full word graph; no hidden filter."""
    d = len(steps[0])
    event = pulse
    raw = (F(0),)*len(X)
    history = []
    for t in range(1,ticks+1):
        raw = record_step(raw,event,steps)
        event = U[event]
        assert sum(raw)==t and min(raw)>=0
        # The first few lengths can also be enumerated as literal paths.
        if t<=3:
            literal = [F(0)]*len(X)
            for k in range(1,t+1):
                start = U[event] if k%2 else event
                for route in product(range(d),repeat=k):
                    end = start
                    for j in route:
                        end = steps[end][j]
                    literal[end] += F(1,d**k)
            assert tuple(literal)==raw
        # For every count contrast, compare the raw measurement with the
        # analytic geometric sum. These are 40 direct comparisons,
        # though the contrast vectors themselves have rank eight.
        c = [c0*(1-F(s*g,d)**t) for s,(_,g,c0) in zip((1,-1),result)]
        expected = [sum(v*p[event][j] for v,p in zip(c,P))/den
                    for j in range(len(X))]
        assert echo(records,raw)==echo(records,expected)
        # No averaging of amplitudes over signs of the two channels here.
        measured = []
        for s in (1,-1):
            w = [(a+s*raw[U[i]])/2 for i,a in enumerate(raw)]
            measured.append(norm2(echo(records,w)))
        assert tuple(v/sum(measured) for v in measured)==fractions(c)
        history.append(fractions(c))
    return history

def parity_test(X, J):
    # Appending the product of all signs represents each trial change
    # equally as a pair of flips in the enlarged even-parity space.
    from math import prod
    Y = [x+(prod(x),) for x in X]
    n = len(Y[0])
    assert all(prod(y)==1 for y in Y)
    assert len(set(Y))==2**(n-1)
    assert J==[[j for j,z in enumerate(Y) if dot(y,z)==n-4] for y in Y]


def run():
    paths = list(grow(True))
    tally = Counter()
    for k,cycle in enumerate(paths):
        assert len(cycle)==2
        (S,x),(S1,y) = cycle
        assert S==S1
        X,U,flip,links = four_inputs(S)
        assert all(dot(r,t) == (len(S)-1)*(i==j)
                   for i,r in enumerate(S) for j,t in enumerate(S))
        i = X.index(x)
        assert i in links and X[U[i]]==y
        assert all(U[v]==j for j,v in enumerate(U))
        records,certs = ordered_records(flip,U,links)
        P,den,r = check_space(records,flip,U,links)
        J = changed_neighbours(X)
        d = len(J[0])
        response_data = response(P,J,U,flip)
        shares = fractions([row[2] for row in response_data])
        diag = tuple(F(A[i][i],den) for A in P)
        if k==0:
            parity_test(X,J)
            h = direct_test(X,J,i,records,P,den,U,response_data,12)
            print("First nonnegative count experiment")
            print("Initial six signs", x, "return", y)
            print("Contrasts measured after sending. Reversing fraction by tick")
            for tick in (1,2,3,6,12):
                print(tick, float(h[tick-1][1]))
            print("Squared count multiplier", den//2, " hidden dimension", r)
            print("Powers from one event",tuple(map(str,diag)))
            print("Trial neighbours", d)
            print("Rank, raw gain, response coefficient", response_data)
            print("Fractions in the limiting two-cycle",tuple(map(str,shares)))
            print("Control including the current event",tuple(map(str,fractions(
                [a+1 for _,_,a in response_data]))))
            with_self = [row+[j] for j,row in enumerate(J)]
            alternative = response(P,with_self,U,flip)
            print("Control including the unchanged word as a destination",
                  tuple(map(str,fractions([a for _,_,a in alternative]))))
        tally[(len(X),len(links),tuple(certs.items()),r,diag,d,response_data,shares)]+=1
    assert len(tally)==1 and len(paths)>0
    print("Growth histories",len(paths), "distinct outcomes",len(tally))
    print("All orders over all active words",
          sum(certs.values())*len(paths),"Gram determinant", next(iter(certs)))
    print("All exact checks passed.")
    return shares


def comparison(shares):
    # The archived formula appears only here. It has no role in generation.
    from math import sqrt,pi
    phi = (1+sqrt(5))/2
    gap = 3/20 - 80*pi/(1053*phi)
    old = gap**2/(1+gap**2)
    print("Comparison with the earlier URT proposal")
    print("Earlier reversing fraction",format(old,'.12g'))
    print("Past-record fraction",format(float(shares[1]),'.12g'))
    print("Ratio",format(float(shares[1])/old,'.11g'))


if __name__ == "__main__":
    comparison(run())
