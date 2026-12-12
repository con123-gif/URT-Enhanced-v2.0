"""Exact test of hidden weights in the one-mark sign model, standard Python 3.9+.

Run  python3 -S Cathedral_weights.py  with assertions enabled.
This script is standalone. It regenerates the signed graph and both hidden
quartets without loading a stored graph, density or target coefficient.
The older target occurs only in the last function, for comparison.

The source in the bare model is the shortest hidden order contrast. It is
evaluated on possible flip/vote pairs. The undisturbed vote alone only visits
two words. Quartet power means squared Euclidean norm of each projection.

The optional record rule is tested separately. On the 64 words each visit
sends equal fractions to *different* one- and two-flip destinations, repeated
for every past age. Its projected steady measurement is an input response.
It is not the recursion for the undriven, consistently oriented turn matrix.
"""
from itertools import product
from math import gcd
from fractions import Fraction
from collections import Counter, deque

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

def pair_graph(U,flip,links):
    # Name each return pair by its member one flip from a fixed memory.
    fixed=[s for s,t in enumerate(U) if t==s]
    front=[s for s in links if any(t in fixed for t in flip[s])]
    back=[U[s] for s in front]
    assert set(front+back)==set(links) and not set(front)&set(back)
    corners=[tuple(j for j in flip[s] if j in fixed) for s in front]
    adj=[[j for j,t in enumerate(back) if t in flip[s]] for s in front]
    return fixed,front,back,corners,adj

def edge_sign(order,u,v):
    return 1 if order[(order.index(u)+1)%len(order)]==v else -1

def turns(corners,adj,reverse=False):
    """Orient the local triples. Send left +1 and right -1 on the second hop."""
    order=[list(sorted(f)) for f in corners]
    if reverse: order[0].reverse()
    seen={0}
    queue=deque([0])
    while queue:
        i=queue.popleft()
        for j in adj[i]:
            u,v=sorted(set(order[i])&set(order[j]))
            if j not in seen:
                if edge_sign(order[i],u,v)==edge_sign(order[j],u,v):
                    order[j].reverse()
                seen.add(j)
                queue.append(j)
            assert edge_sign(order[i],u,v)==-edge_sign(order[j],u,v)
    assert len(seen)==len(corners)
    # Columns are the responses to all possible single-site inputs.
    W=[[0]*len(adj) for _ in adj]
    for middle,nb in enumerate(adj):
        cyclic=[next(t for t in nb if k not in corners[t]) for k in order[middle]]
        for i,incoming in enumerate(cyclic):
            W[cyclic[(i+1)%len(cyclic)]][incoming]+=1
            W[cyclic[i-1]][incoming]-=1
    return W

def transpose(a):
    return list(map(list,zip(*a)))

def mul(a,b):
    t=transpose(b)
    return [[dot(row,col) for col in t] for row in a]

def plus(a,b,k=1):
    return [[u+k*v for u,v in zip(s,t)] for s,t in zip(a,b)]

def scale(a,k):
    return [[k*v for v in row] for row in a]

def trace(a):
    return sum(row[i] for i,row in enumerate(a))

def zero(a):
    return not any(any(row) for row in a)

def unit(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def rotations(adj,W):
    """A rotation is determined by one directed edge and local cyclic order."""
    n = len(adj)
    first,second = 0,adj[0][0]
    def extend(dest, next_dest):
        f = {first:dest,second:next_dest}
        work = [(first,second),(second,first)]
        while work:
            s,t = work.pop()
            for a in adj[s]:
                # For distinct incident edges a,t the turn sign is +1 or -1.
                choices = [j for j in adj[f[s]] if W[a][t] == W[j][f[t]]]
                assert len(choices) == 1
                b = choices[0]
                if a not in f:
                    work.append((a,s))
                    f[a] = b
                assert f[a] == b
        assert set(f.values()) == set(range(n))
        p = tuple(f[i] for i in range(n))
        assert all({p[t] for t in adj[i]} == set(adj[p[i]]) for i in range(n))
        assert all(W[p[i]][p[j]]==W[i][j] for i in range(n) for j in range(n))
        return p
    G = [extend(i,j) for i in range(n) for j in adj[i]]
    assert len(set(G))==len(G)==60
    def order(p):
        q=tuple(range(n))
        for k in range(1,len(G)+1):
            q=tuple(p[j] for j in q)
            if all(j==t for j,t in enumerate(q)):
                return k
        raise AssertionError
    odd = [p for p in G if order(p)%2]
    # Transitivity via odd-order moves suffices, so any common sign is positive.
    orbit = {0}
    while True:
        larger = {p[i] for i in orbit for p in odd}
        if larger == orbit: break
        orbit = larger
    assert len(orbit)==n
    return G,Counter(order(p) for p in G)



def signed_counts(s, U, flip, links):
    # No external geometric orientation needed for a single pulse.
    # Use cyclic vs reversed order. The opposite convention negates h.
    def f(j,a):
        assert flip[j][a] in links
        return U[flip[j][a]]
    axes = [a for a,v in enumerate(flip[s]) if v in links]
    h = [0]*len(U)
    for a,b in zip(axes,axes[1:]+axes[:1]):
        h[f(f(s,a),b)] += 1
        h[f(f(s,b),a)] -= 1
    return h


def graph_distances(adj):
    n = len(adj)
    D = []
    for i in range(n):
        d = [-1]*n
        d[i] = 0
        todo = [i]
        for t in todo:
            for j in adj[t]:
                if d[j]<0:
                    d[j] = 1+d[t]
                    todo.append(j)
        assert min(d)==0
        D.append(d)
    return D


def flat(M):
    return [a for row in M for a in row]


def symmetry_checks(adj,C,K,W,Q,D):
    # Independent count of every rotation orbit of ordered site pairs.
    # A rotation-invariant operator is constant on each orbit.
    n = len(adj)
    G,orders = rotations(adj,W)
    pairs = set(product(range(n),repeat=2))
    orbits = []
    while pairs:
        a,b = min(pairs)
        orbit = {(p[a],p[b]) for p in G}
        assert orbit <= pairs
        pairs.difference_update(orbit)
        assert {D[i][j] for i,j in orbit} == {D[a][b]}
        M = [[int((i,j) in orbit) for j in range(n)] for i in range(n)]
        orbits.append((D[a][b],M))
    # A hidden-output map obeys C^t M = 0. For each permissible radius,
    # compute the dimension of that kernel inside the orbital matrices.
    dims = []
    for rad in range(max(map(max,D))+1):
        constraints = [flat(mul(transpose(C),M)) for d,M in orbits if d<=rad]
        dims.append(len(constraints)-rank(constraints))
    # Project both sides of all rotation-invariant matrices to hidden.
    # The span dimension applies to complex matrices as well as real ones.
    hidden = [mul(Q,mul(M,Q)) for d,M in orbits]
    def comm(M,R):
        return flat(plus(mul(M,R),mul(R,M),-1))
    dim = rank([flat(M) for M in hidden])
    before = dim-rank([comm(M,K) for M in hidden])
    after = dim-rank([comm(M,K)+comm(M,W) for M in hidden])
    assert before==2 and after==1
    return len(G),len(orbits),tuple(dims),(dim,before,after)


def record_gains(X,U,flip,front,back,W,V):
    # Derive gains on all 64 coordinates, using only actual trial edges.
    n = len(X[0])
    one_two = [[j for j,y in enumerate(X) if dot(x,y) in (n-2,n-4)] for x in X]
    d = len(one_two[0])
    assert all(len(nb)==d for nb in one_two)
    results = []
    for sig in (1,-1):
        E = plus(W,V,sig)
        assert rank(E)==4
        H = [[0]*len(E) for _ in X]
        for i,(s,t) in enumerate(zip(front,back)):
            H[s] = E[i]
            H[t] = [sig*a for a in E[i]]
        # This is a check of the original vote plus single-flip equation.
        assert all([H[U[i]][k]+sum(H[j][k] for j in nb)
                    for k in range(len(E))]==H[i] for i,nb in enumerate(flip))
        # Equal norm projection of every active single event into each quartet.
        rows = [dot(v,v) for v in H]
        assert set(rows)=={0,12}
        # E moves between opposite quartets, so its source and output
        # Gram matrices add to 4Q. Its square vanishes.
        assert zero(mul(E,E))
        assert plus(mul(transpose(E),E),mul(E,transpose(E)))==scale(mul(W,transpose(W)),4)
        assert mul(mul(H,transpose(H)),H)==scale(H,120)
        col = next(c for c in transpose(H) if any(c))
        raw = [sum(col[j] for j in nb) for nb in one_two]
        gain = Fraction(dot(col,raw),d*dot(col,col))
        assert abs(gain)<1
        assert all([sum(H[j][k] for j in nb) for k in range(len(E))]
                   ==[gain*d*v for v in H[i]] for i,nb in enumerate(one_two))
        # Sum positive ages. A reversal of the source contributes sig^age.
        results.append((gain,sig*gain/(1-sig*gain)))
    return tuple(results)


def check(cycle):
    (S,arrival),(S1,other) = cycle
    X,U,flip,links = four_inputs(S)
    assert S==S1 and X.index(arrival) in links and U[X.index(arrival)]==X.index(other)
    fixed,front,back,corners,adj = pair_graph(U,flip,links)
    n = len(front)
    C = [[int(v in face) for v in fixed] for face in corners]
    A = [[int(j in nb) for j in range(n)] for nb in adj]
    K = plus(unit(n),A)
    W = turns(corners,adj)
    V = mul(K,W)
    Q = mul(W,transpose(W))
    D = graph_distances(adj)
    J = [[int(v==max(row)) for v in row] for row in D]
    assert all(sum(row)==1 for row in J)
    assert all(front[row.index(1)]==len(X)-1-front[i] for i,row in enumerate(J))
    assert all(Counter(row)=={0:1,1:3,2:6,3:6,4:3,5:1} for row in D)
    assert rank(W)==n-rank(C)==8 and zero(mul(transpose(C),W))
    gain = Fraction(trace(Q),rank(W))
    assert mul(Q,Q)==scale(Q,gain) and W==scale(transpose(W),-1)
    assert mul(K,V)==W and V==scale(mul(W,K),-1)==scale(mul(J,W),-1)
    assert mul(V,V)==Q and mul(W,W)==scale(Q,-1)
    assert zero(plus(mul(V,W),mul(W,V)))
    assert mul(Q,W)==scale(W,gain) and mul(Q,K)==mul(K,Q)
    assert mul(K,mul(Q,transpose(K)))==Q
    assert zero(plus(mul(W,Q),mul(Q,W),-1))
    assert W==scale(turns(corners,adj,True),-1)
    # All shortest pulses and their time partners, in both word layers.
    for i,(w,v) in enumerate(zip(transpose(W),transpose(V))):
        assert all(abs(x)==int(d==2) for x,d in zip(w,D[i]))
        assert all(abs(x)==int(d==3) for x,d in zip(v,D[i]))
        assert dot(w,v)==0 and dot(w,w)==dot(v,v)>0
        ball = [C[j] for j,d in enumerate(D[i]) if d<=2]
        assert len(ball)-rank(ball)==1
        for layer in (front,back):
            pulse = signed_counts(layer[i],U,flip,links)
            z = [pulse[j] for j in layer]
            assert z==w or z==[-x for x in w]
            assert dot(z,z)==dot(pulse,pulse)
        col = [w,v,list(echo(W,w)),list(echo(K,echo(W,w)))]
        assert all(dot(a,b)==0 for j,a in enumerate(col) for b in col[j+1:])
        assert all(dot(z,echo(K,z))==0 for z in col)
    sym = symmetry_checks(adj,C,K,W,Q,D)
    record = record_gains(X,U,flip,front,back,W,V)
    return n,gain,sym,record


def gap_test(gains):
    # At the earliest contributing age d, both cohorts are launched with
    # equal norm. Each older pre-propagation source in either cohort is
    # bounded in norm by the first. Phases and directions are unrestricted.
    # Sum the norm bounds on the entire tail as geometric series.
    a,b = [abs(x[0]) for x in gains]
    L,H = a/(1-a),b/(1-b)
    q = b/a
    low,high = (1-H)/(1+L),(1+H)/(1-L)
    assert 0<q<1 and 0<high*q<low
    print('Allowed amplitude ratio for an integer first age d:')
    print('   ',low,'*',q,'^d through',high,'*',q,'^d')
    return low,high,q


def run():
    states = Counter(check(cycle) for cycle in grow(True))
    assert len(states)==1
    n,gain,sym,record = next(iter(states))
    print("Identical exact results on all",sum(states.values()),"growth histories")
    print("Pair sites",n,"squared gain",gain)
    print("Rotations, orbits, map dimensions by radius, density dimensions",sym)
    print("Shortest pulse, preserving and reversing shares: 1/2, 1/2")
    print("Trial propagation gain and strictly past response",record)
    c3,c5 = [r[1] for r in record]
    def p(a,b):
        return b*b/(a*a+b*b)
    print("Reversing share, strictly past",p(c3,c5))
    print("Reversing share, including current event",p(1+c3,1+c5))
    print("Equivalent ratio of shell amplitudes for a single response",(c3-c5)/(c3+c5))
    print("All matrix checks passed.")
    return gap_test(record)


def target_comparison(low,high,q):
    # Only this function knows the prior URT proposal. Rigorous bounds
    # for pi follow from Machin's identity and the alternating atan series.
    def atan_bounds(n):
        terms = [Fraction((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(12)]
        return sum(terms),sum(terms[:-1])
    a,b = atan_bounds(5)
    c,d = atan_bounds(239)
    pi_lo,pi_hi = 16*a-4*d,16*b-4*c
    from math import isqrt
    base = 10**18
    z = isqrt(5*base*base)
    phi_lo,phi_hi = (1+Fraction(z,base))/2,(1+Fraction(z+1,base))/2
    bottom = Fraction(3,20)-80*pi_hi/(1053*phi_lo)
    top = Fraction(3,20)-80*pi_lo/(1053*phi_hi)
    assert 0<bottom<top<1
    d = 0
    while low*q**(d+1)>top:
        d += 1
    assert high*q**(d+1)<bottom<top<low*q**d
    print("Exact gap certificate for every integer starting age")
    print("ages <=",d,"need at least",low*q**d)
    print("ages >=",d+1,"allow at most",high*q**(d+1))
    x = (bottom+top)/2
    p = x*x/(1+x*x)
    print("Earlier amplitude and power (decimal displays)",float(x),float(p))
    print("Earlier required antipodal correlation",float(2*p-1))
    print("Earlier required two-shell ratio, smaller branch",float((1-x)/(1+x)))


if __name__=='__main__':
    target_comparison(*run())
