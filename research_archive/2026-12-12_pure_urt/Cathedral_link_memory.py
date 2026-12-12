"""Newton's Cathedral. One-mark growth using only signed links.

Run: python3 -S Cathedral_link_memory.py    (Python 3.9+, assertions enabled)
No packages required. The first section is the complete growth algorithm.
Everything after it verifies the result. No target dimensions, weights,
named graphs, time cutoffs, fitting or physical constants enter growth.

A path contains (A,b) at each step: the current graph and the final proposal.
We enumerate choices to check robustness. A single run only needs the first
tie choice and any one strictly improving flip at a time.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def field(A, b):
    return tuple(dot(row, b) for row in A)


def switch(A, b):
    return tuple(tuple(i*j*a for j, a in zip(b, row)) for i, row in zip(b, A))


def attach(A, b):
    return tuple(row+(s,) for row, s in zip(A, b)) + (b+(0,),)


def flip(b, i):
    return b[:i] + (-b[i],) + b[i+1:]


def votes(A):
    # An undecided site admits both signs.
    choices = [(-1, 1) if sum(r) == 0 else (1,) if sum(r) > 0 else (-1,)
               for r in A]
    return product(*choices)


def settle(A, b):
    # Flip ONE sign if this reduces the squared return. The two-hop sum
    # excludes paths back to the same site. A flip changes the squared
    # return by -4 times 'excess'. Only link messages are required.
    z = field(A, b)
    changed = False
    for i, row in enumerate(A):
        excess = b[i]*dot(row, z) - dot(row, row)
        if excess > 0:
            changed = True
            yield from settle(A, flip(b, i))
    if not changed:
        yield b


def passes(A, b):
    # No receiving site can be farther from +1 than silence is.
    return all(abs(z-1) <= 1 for z in field(A, b))


def grow(A=((0,),), history=()):
    for k,(old,_) in enumerate(history):
        if old == A:
            yield history,k
            return
    for first in votes(A):
        for b in settle(A, first):
            after = attach(A, b) if passes(A, b) else switch(A, b)
            yield from grow(after, history+((A,b),))


# ---------------- Independent reference and proofs ----------------

def old_keep(S=((0,),), x=(1,), history=()):
    # Original growth rule, retained memory. Record its proposal as well
    # as the state so no ambiguity is lost in the sign transformation.
    for k,(M, y, _) in enumerate(history):
        if (M,y)==(S,x):
            yield history,k
            return
    n = len(x)
    trial = {}
    for v in product((-1,1),repeat=n):
        z = field(S,v)
        trial[v] = dot(z,z),2*dot(x,z)

    def less(a,b):
        # a sqrt(n) < b
        return n*a*abs(a) < b*abs(b)

    for v,(q,c) in trial.items():
        if any(dot(v,w)>=n-4 and less(r-q,d-c) for w,(r,d) in trial.items()):
            continue
        h = history+((S,x,v),)
        if less(n-q-1,-c):
            yield from old_keep(S,v,h)
        else:
            yield from old_keep(attach(S,v),x+(1,),h)


def to_links(history):
    return tuple((switch(S,x),tuple(a*b for a,b in zip(x,v))) for S,x,v in history)


def structural_proof(h,k):
    # These are checks on generated paths. No size is supplied to grow().
    assert k==6 and len(h)==8
    assert [len(x) for S,x,v in h]==[1,2,3,4,4,5,6,6]
    (B,u,y),(B2,x,w),(N,v5,v),(S,X,Y),(S1,Y1,X1)=h[3:]
    assert B==B2 and x==y
    assert field(B,x)==w and field(B,w)==x and dot(x,w)==0
    assert all(dot(r,s)==5*(i==j)-x[i]*x[j]-w[i]*w[j]
               for i,r in enumerate(B) for j,s in enumerate(B))
    assert v5==x+(1,) and field(N,v)==(0,)*5
    t=v[-1]
    assert v==tuple(-t*a for a in x)+(t,)
    assert X==x+(1,1) and Y==w+(t,-t)
    assert (S1,Y1,X1)==(S,Y,X)
    assert field(S,X)==tuple(2*b-t*a for a,b in zip(x,w))+(t,-3*t)
    assert field(S,Y)==tuple(2*a+t*b for a,b in zip(x,w))+(3,1)
    assert dot(X,Y)==0
    return N,v5


def transpose(A):
    return list(zip(*A))


def multiply(A,B):
    cols=transpose(B)
    return [list(field(cols,row)) for row in A]


def pivots(rows):
    # Fraction-free elimination for the small integer matrices.
    basis={}
    for row in rows:
        v=list(row)
        while any(v):
            i=next(j for j,t in enumerate(v) if t)
            if i not in basis:
                basis[i]=v
                break
            other=basis[i]
            d=gcd(other[i],v[i])
            a,b=other[i]//d,v[i]//d
            v=[a*t-b*w for t,w in zip(v,other)]
    return basis


def rank(A):
    return len(pivots(A))


def integer(v):
    d=lcm(*(a.denominator for a in v))
    terms=[int(t*d) for t in v]
    g=gcd(*terms) or 1
    return [x//g for x in terms]


def null(A):
    basis=pivots(A)
    out=[]
    for i in range(len(A[0])):
        if i in basis:
            continue
        v=[F(int(j==i)) for j in range(len(A[0]))]
        for j in sorted(basis,reverse=True):
            v[j]=-dot(basis[j],v)/basis[j][j]
        out.append(integer(v))
    return out


def orthogonal(vectors):
    result=[]
    for v in vectors:
        v=list(v)
        for w in result:
            a,b=dot(v,w),dot(w,w)
            v=integer([b*i-a*j for i,j in zip(v,w)])
        if any(v):
            result.append(v)
    return result


def fixed_projection(basis):
    # Return D and Q such that Q/D is the orthogonal projector.
    norms=[dot(b,b) for b in basis]
    d=lcm(*norms)
    Q=multiply(transpose(basis), [[x*(d//m) for x in v] for v,m in zip(basis,norms)])
    return d,Q


def probe_columns(S,words):
    # On each four-site subset, find the signs minimizing its squared return.
    # Each such 4x4 submatrix has four minimizers. Their only contrast
    # invisible in the total and in every single sign is unique up to sign.
    n=len(S)
    idx={s:i for i,s in enumerate(words)}
    columns=[]
    for I in combinations(range(n),4):
        rest=[i for i in range(n) if i not in I]
        B=tuple(tuple(S[i][j] for j in I) for i in I)
        cost={}
        for z in product((-1,1),repeat=len(I)):
            f=field(B,z)
            cost[z]=dot(f,f)
        best=[z for z in cost if cost[z]==min(cost.values())]
        constraints=[[1]*len(best)]+transpose(best)
        contrasts=null(constraints)
        assert len(best)==4 and len(contrasts)==1
        h=contrasts[0]
        assert sorted(h)==[-1,-1,1,1]
        for late in product((-1,1),repeat=len(rest)):
            v=[0]*len(words)
            for z,t in zip(best,h):
                w=[None]*n
                for i,a in zip(I,z):
                    w[i]=a
                for i,a in zip(rest,late):
                    w[i]=a
                v[idx[tuple(w)]]=t
            columns.append(v)
    return columns


@lru_cache(None)
def analyze(S):
    # First construct the contrast space without any faces or target ranks.
    n=len(S)
    W=list(product((-1,1),repeat=n))
    idx={s:i for i,s in enumerate(W)}
    N=len(W)
    assert all(dot(a,b)==(n-1)*(i==j)
               for i,a in enumerate(S) for j,b in enumerate(S))
    U=[idx[tuple(1 if z>0 else -1 for z in field(S,s))] for s in W]
    R=[N-1-j for j in U]  # opposite of the majority vote
    assert all(U[U[i]]==i for i in range(N))
    cols=probe_columns(S,W)
    Z=transpose(cols)
    # H = image Z intersect {h : h(Rs) = -h(s)}.
    tests=[[a+b for a,b in zip(Z[i],Z[j])] for i,j in enumerate(R) if i<=j]
    dim=rank(cols)-rank(tests)
    H=orthogonal([field(Z,v) for v in null(tests)])
    assert len(H)==dim
    G=multiply(Z,cols)
    neighbours=[[idx[flip(w,j)] for j in range(n)] for w in W]
    # Verify equality to the earlier hidden-space definition on words.
    eq=[[int(i==j)-int(U[i]==j)-int(j in row) for j in range(N)]
        for i,row in enumerate(neighbours)]
    assert N-rank(eq)==dim
    assert all(not any(field(eq,h)) for h in H)
    # Direct check of the original face-to-vertex cancellation test.
    V=[i for i in range(N) if U[i]==i]
    edges={p for p in combinations(V,2) if dot(W[p[0]],W[p[1]])==n-4}
    faces=[f for f in combinations(V,3) if all(e in edges for e in combinations(f,2))]
    inc=[[int(i in f) for f in faces] for i in V]
    candidates=[[j for j in range(N) if set(neighbours[j]).intersection(V)==set(f)]
                for f in faces]
    assert all(len(row)==1 for row in candidates)
    fronts=[row[0] for row in candidates]
    on_faces=[[h[j] for j in fronts] for h in H]
    assert rank(on_faces)==len(faces)-rank(inc)==dim
    assert all(not any(field(inc,v)) for v in on_faces)
    # Active edges are single flips that keep both endpoints in mixed orbits.
    active={i for i,j in enumerate(U) if j not in (i,N-1-i)}
    links=[(i,j) for i in active for j in neighbours[i] if j in active and i<j]
    assert all(sum(j in active for j in neighbours[i])==3 for i in active)
    assert all(all(h[i]==0 for i in range(N) if i not in active) for h in H)
    assert {tuple(sorted((U[i],U[j]))) for i,j in links}==set(links)
    data=[]
    for sgn in (+1,-1):
        E=orthogonal([[a+sgn*h[j] for a,j in zip(h,U)] for h in H])
        assert all(all(v[j]==sgn*v[i] for i,j in enumerate(U)) for v in E)
        # Measure eigenvalues of the four-mark response G and of the
        # graph stiffness independently, before comparing the results.
        q=E[0]
        eig=F(dot(q,field(G,q)),dot(q,q))
        for h in E:
            assert field(G,h)==tuple(eig*v for v in h)
            y=[h[j] for j in fronts]
            L=[sum(y[i]-y[j] for j,g in enumerate(faces) if len(set(f)&set(g))==2)
               for i,f in enumerate(faces)]
            assert L==[eig*v for v in y]
            # Projected covariance of all two-endpoint sums has same action.
            g=[0]*N
            for i,j in links:
                g[i]+=h[i]+h[j]
                g[j]+=h[i]+h[j]
            assert g==[eig*v for v in h]
        d,Q=fixed_projection(E)
        single={F(Q[i][i],d) for i in active}
        paired={F(Q[i][i]+Q[j][j]+2*Q[i][j],2*d) for i,j in links}
        contrasts={F(dot(z,field(Q,z)),d*dot(z,z)) for z in cols}
        assert len(single)==len(paired)==len(contrasts)==1
        # Cross-check the lag-one correlation by actual transport of each pair.
        p=paired.pop()
        for i,j in links:
            lag=sum(Q[u][U[v]] for u in (i,j) for v in (i,j))
            assert F(lag,2*d)==sgn*p
        assert all(F(Q[i][U[i]],d)==sgn*next(iter(single)) for i in active)
        data.append((len(E),eig,single.pop(),p,contrasts.pop()))
    assert sum(v[0] for v in data)==dim
    return (len(V),len(edges),len(faces)),(len(cols),rank(cols),rank(tests),dim),len(links),tuple(data)


def check_oscillation(h,k):
    B,u,_=h[3]
    pairs=[(i,j,dot(B[i],B[j])//2) for i,j in combinations(range(4),2)
           if dot(B[i],B[j])]
    assert len(pairs)==2 and len({i for a,b,d in pairs for i in (a,b)})==4
    def contrast(s):
        value=1
        for i,j,d in pairs:
            value*= (s[i]-d*s[j])//2
        return value
    for s in product((-1,1),repeat=4):
        q=dot(field(B,s),field(B,s))
        assert q==12+4*sum(d*s[i]*s[j] for i,j,d in pairs)
        assert (q==4)==(abs(contrast(s))==1)
    S,X,Y=h[k]
    assert contrast(u)==0 and abs(contrast(h[4][1]))==1
    assert contrast(h[4][1])==contrast(X)==-contrast(Y)
    # The same cut flips at both terminal steps. Identify the positive edges.
    (A,b),(M,c)=to_links(h)[k:]
    assert b==c and sum(b)==0 and switch(A,b)==M and switch(M,c)==A
    P=[i for i,v in enumerate(b) if v>0]
    D=[i for i,v in enumerate(b) if v<0]
    for L in (A,M):
        assert all(L[i][j]==1 for i,j in combinations(P,2))
        assert all(L[i][j]==-1 for i,j in combinations(D,2))
        deg={sum(L[i][j]>0 for j in P) for i in D}
        assert deg=={sum(L[i][j]>0 for j in D) for i in P}
        assert deg in ({1},{2})
    assert sorted(sum(t>0 for r in L for t in r)//2 for L in (A,M))==[6,9]


def run():
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled.')
    micro=Counter(grow())
    originals=list(old_keep())
    ref=Counter((to_links(h),k) for h,k in originals)
    assert set(micro)==set(ref) and set(ref.values())=={1}
    graphs={tuple(A for A,b in h) for h,k in micro}
    print("Flip sequences", sum(micro.values()), "| distinct (A,b) records", len(micro),
          "| graph-only paths", len(graphs))
    print("Original Keep paths",len(originals),"| multiplicities", sorted(set(micro.values())))
    print("Exact match of all records and cycle entry times")
    print("Marks   sorted returns                  action")
    h0,k0=next(iter(micro))
    for i in range(len(h0)):
        rows={(len(h[i][0]),tuple(sorted(field(*h[i]))),passes(*h[i])) for h,k in micro}
        assert len(rows)==1
        n,z,ok=rows.pop()
        print(f"{n:>3}     {str(z):<32}"+("attach" if ok else "switch"))
    print("Cycle enters at step",k0+1,"| period",len(h0)-k0)

    groups=defaultdict(list)
    summary=Counter()
    for h,k in originals:
        key=structural_proof(h,k)
        S,X,Y=h[k]
        check_oscillation(h,k)
        groups[key].append((S,X))
        summary[analyze(S)]+=1
    for pair in groups.values():
        assert len(pair)==2
        (S,x),(N,y)=pair
        d=(1,)*(len(S)-1)+(-1,)
        assert N==switch(S,d) and x==y
        other=flip(y,len(y)-1)
        # Align the two actual graphs by changing the last axis. The location
        # at which the branches disagree alternates between the last two sites.
        def step(s):
            return tuple(1 if a>0 else -1 for a in field(S,s))
        v=step(x)
        assert step(other)==flip(v,len(v)-2)
        assert step(step(other))==other and step(v)==x
        assert len({x,other,v,step(other)})==4
        for t in (x,other):
            assert sum(a*b<0 for a,b in zip(t,field(S,t)))==3
    print("Five-mark states with exactly two opposite attachments",len(groups))
    print("Disagreement between the aligned histories alternates 6 -> 5 -> 6")
    print("First failed attachment creates a contrast alternating forever")
    assert len(summary)==1
    (geometry,spaces,edges,data),count=next(iter(summary.items()))
    print("Histories verified",count,"| distinct terminal signed matrices",analyze.cache_info().currsize)
    print("Vertices, edges, faces", geometry)
    print("Four-site probes, rank, rank after adding reversed rows, hidden dimension",spaces)
    print("Active one-sign edges",edges)
    print("Mode count and eigenvalue shared by three constructions")
    for label,r in zip(("Preserving","Reversing"),data):
        print(label,r[0],r[1])
    for i,source in enumerate(("One word","Inherited five signs","Four-site contrast"),2):
        a,b=[r[i] for r in data]
        print(source,"| powers",a,b,"| total",a+b,"| hidden shares",a/(a+b),b/(a+b),
              "| lag-one hidden correlation",(a-b)/(a+b))
    print("All checks passed with integer and rational arithmetic.")
    print("Powers are squared projections for specified signals. No physical population is assumed.")


if __name__=="__main__":
    run()
