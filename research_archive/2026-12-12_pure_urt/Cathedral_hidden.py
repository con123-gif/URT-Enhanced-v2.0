"""Construct the eight-dimensional hidden subspace from one signed mark.
Python 3.9+ standard library. Run with assertions enabled.

Start at four_inputs() for the four-contact rule. At each active memory,
balance its amplitude against the sum of the amplitudes on its return
partner and its active one-sign neighbours. sweep() is a stable local
update. Repeated cycles of these orthogonal corrections converge to
the nearest balanced signal. Directly replacing by the sum may diverge.

turns() gives a second construction of the same space in two hops on
the graph of pairs. It reproduces the earlier October oriented operator
up to a choice of handedness. A coordinate reversal reverses the turn
sign while preserving the selected subspace. No coordinates, dimensions,
couplings or named solids are supplied to either generator.

Why the sweep converges: each correction projects orthogonally onto one
balance equation. All preserve the common solution component. On its
orthogonal complement a complete sweep strictly shortens every nonzero
vector, since equality would mean every equation already held. On the
compact unit sphere this gives a uniform contraction for a fixed order.
The numerical demo below illustrates the limit on a single starting word.

This is a linear amplitude model. The underlying binary motion only
provides a permutation. An initial amplitude is required. The tests
do not assign physical energy, frequency, clock size or sector weights.
"""
from itertools import product, combinations
from functools import reduce
from operator import xor
from collections import Counter, deque
from math import gcd
from fractions import Fraction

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

def sweep(signal,links):
    """Update in place. Here signal is a list of real or complex amplitudes."""
    for i,nb in links.items():
        correction=(signal[i]-sum(signal[j] for j in nb))/(1+len(nb))
        signal[i]-=correction
        for j in nb: signal[j]+=correction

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

def hidden_part(W, signal):
    """Two applications of the turn rule give the exact projection.

    The gain is computed from the generated matrix. Fraction keeps the
    arithmetic exact for integer inputs.
    """
    Q = mul(W, transpose(W))
    gain = Fraction(trace(mul(Q, Q)), trace(Q))
    return tuple(-value / gain for value in echo(W, echo(W, signal)))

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

def sparsest(C,W):
    """Exact minimum support including nonlocal choices of sites.

    If a set of incidence rows is dependent over the reals it is also
    dependent over the rationals, by Gaussian elimination. Clear the
    denominators, divide by the gcd and reduce modulo two. At least one
    coefficient is odd. Thus the rows with odd coefficients must give
    an XOR of zero. Test all subsets up to the size of a turn pulse.
    """
    masks=[sum(b<<i for i,b in enumerate(row)) for row in C]
    pulses={tuple(i for i,a in enumerate(col) if a) for col in transpose(W)}
    m=min(map(len,pulses))
    assert len(pulses)==len(W) and all(len(p)==m for p in pulses)
    for k in range(1,m+1):
        hits={p for p in combinations(range(len(C)),k)
              if reduce(xor,(masks[i] for i in p))==0}
        assert hits==(pulses if k==m else set())
    # Existence and uniqueness over the reals follow from C^t W = 0
    # and independence of each proper subset.
    return m,len(pulses)

def verify(S,arrival,demonstrate=False):
    words,U,flip,links=four_inputs(S)
    assert mul(S,transpose(S))==scale(unit(len(S)),len(S)-1)
    assert Counter((len(x)-dot(x,words[U[i]]))//2 for i,x in enumerate(words))=={0:12,3:40,6:12}
    fixed,front,back,corners,adj=pair_graph(U,flip,links)
    W=turns(corners,adj)
    n=len(front)
    I=unit(n)
    C=[[int(i in f) for i in fixed] for f in corners]
    A=[[int(j in nb) for j in range(n)] for nb in adj]
    K=plus(I,A)
    assert all(U[t]==s for s,t in enumerate(U))
    assert all(len(nb)==4 and all(i in links[t] for t in nb) for i,nb in links.items())
    assert all(A[i][j]==int(len(set(corners[i])&set(corners[j]))==2)
               for i in range(n) for j in range(n))
    assert mul(K,K)==plus(I,mul(C,transpose(C)))
    assert rank(C)==len(fixed)
    assert all(sum(row)==3 for row in C)
    assert all(sum(row)==5 for row in transpose(C))
    assert all(len(set(nb))==3 for nb in adj)
    assert W==scale(transpose(W),-1)
    assert scale(W,-1)==turns(corners,adj,reverse=True)
    assert zero(mul(transpose(C),W))
    size,count=sparsest(C,W)
    if demonstrate:
        print("Minimum nonzero sites per phase:",size,"  Distinct minimal directions:",count)
    # Local minimality for every centre. Include the centre in both tests.
    for i,nb in enumerate(adj):
        ball1={i,*nb}
        ball2=ball1.union(*(set(adj[j]) for j in nb))
        assert rank([C[j] for j in ball1])==len(ball1)
        assert rank([C[j] for j in ball2])==len(ball2)-1
        assert {j for j in range(n) if W[j][i]}==ball2-ball1
        assert Counter(W[i])=={1:3,-1:3,0:14}
    Q=mul(W,transpose(W))
    # The scale is calculated, not prescribed.
    QQ=mul(Q,Q)
    gain=Fraction(trace(QQ),trace(Q))
    assert gain.denominator==1
    g=int(gain)
    assert QQ==scale(Q,g) and Q==scale(mul(W,W),-1)
    assert rank(W)==n-rank(C)==trace(Q)//g
    sample = list(range(n))
    h = hidden_part(W, sample)
    assert not any(echo(transpose(C), h))
    assert hidden_part(W, h) == h
    assert echo(W, sample) == echo(W, h)
    L = plus(scale(I, 3), A, -1)
    for sig in (1, -1):
        modes = plus(W, mul(K,W), sig)
        assert mul(L, modes) == scale(modes, 4 - sig)
    assert mul(K,W)==scale(mul(W,K),-1)
    KW=mul(K,W)
    assert KW==[[-v for v in W[front.index(len(words)-1-s)]] for s in front]
    assert mul(K,KW)==W and mul(KW,KW)==Q
    assert rank(plus(W,KW))==rank(plus(W,KW,-1))==4
    assert trace(mul(K,Q))==0
    # Build the actual 64-coordinate responses with no fitted mixing.
    Z=[[0]*n for _ in words]
    for j in range(n):
        Z[front[j]]=W[j]
        Z[back[j]]=KW[j]
    assert rank(Z)==8
    assert all(Counter(p)=={0:52,1:6,-1:6} for p in transpose(Z))
    # Check the new shorter rule against the older full equation.
    for full in (False,True):
        rule=unit(len(words))
        for i in range(len(words)):
            for j in (flip[i]+[U[i]] if full else links.get(i,())):
                rule[i][j]-=1
        assert zero(mul(rule,Z))
        assert rank(rule)==len(words)-rank(Z)
    # An independent older incidence embedding. A word selects a face if
    # its three fixed corners correspond to the chosen signed coordinates.
    signs={}
    for i in range(len(S)):
        for b in (-1,1):
            v=tuple(b*(r[i]+int(i==j)) for j,r in enumerate(S))
            signs[words.index(v)]=(i,b)
    assert set(signs)==set(fixed)
    M=[[int(all(x[signs[j][0]]==signs[j][1] for j in f)) for f in corners] for x in words]
    assert mul(M,KW)==Z
    # The projector is ZZ^T/(2g) because Z^T Z=2Q.
    assert mul(transpose(Z),Z)==scale(Q,2)
    # Each set of four neighbours gives four independent evaluations.
    reference=[[6,-1,-1,-2],[-1,6,-1,-2],[-1,-1,6,-2],[-2,-2,-2,6]]
    assert rank(reference)==4
    for i,nb in links.items():
        assert [[dot(Z[j],Z[k]) for k in nb] for j in nb]==reference
    # Cross-check old two-sign history stiffness and both return signs.
    UZ=[Z[U[i]] for i in range(len(words))]
    for i,x in enumerate(words):
        two=[j for j,y in enumerate(words) if dot(x,y)==len(x)-4]
        assert all(len(two)*Z[i][k]-sum(Z[j][k] for j in two)==17*Z[i][k]+UZ[i][k]
                   for k in range(n))
    j=words.index(arrival)
    assert j in links
    assert Fraction(dot(Z[j],Z[j]),2*g)==Fraction(1,5)
    assert all(dot(Z[t],UZ[t])==0 and dot(Z[t],Z[t])==6 for t in links)
    assert dot(Z[j],UZ[j])==0
    if demonstrate:
        pulse=[float(i==j) for i in range(len(words))]
        exact=[dot(row,Z[j])/(2*g) for row in Z]
        err=1.0
        sweeps=0
        while err>1e-12 and sweeps<10000:
            sweep(pulse,links)
            err=max(abs(a-b) for a,b in zip(pulse,exact))
            sweeps+=1
        assert err<=1e-12
        print('One actual arrival, sweeps to absolute error <= 1e-12:',sweeps)
        print('Squared norm after balancing:',round(dot(pulse,pulse),12))
        print('A one-centre two-hop pulse on the ordered pairs:',transpose(W)[0])
        print('Exact gain from traces:',g,'   Hidden dimensions:',rank(W))
        print('Neighbour Gram determinant:',Fraction(7**2*(4*6-12), (2*g)**4))
    return (len(words),len(links),n,rank(W),rank(plus(W,KW)),rank(plus(W,KW,-1)),g)

if __name__=='__main__':
    cycles=list(grow(True))
    for cycle in cycles:
        assert len(cycle)==2
        (S,x),(S2,y)=cycle
        assert S==S2 and all(a*b>0 for a,b in zip(echo(S,x),y))
    results=Counter(verify(c[0][0],c[0][1],i==0) for i,c in enumerate(cycles))
    print('(words, active, pairs, hidden, fixed, reversing, gain) -> growth paths')
    print(dict(results))
    assert results=={(64,40,20,8,4,4,15):48}
    print('All checks passed.')
