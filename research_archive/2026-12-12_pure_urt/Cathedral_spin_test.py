"""Six link signs to a test on a twelve-moment radial icosahedron.
Run with python3 Cathedral_spin_test.py (SymPy, assertions enabled).
Based on the ideal single-cluster geometry in Das et al., Phys. Rev. B
108, 134421 (2023), https://doi.org/10.1103/PhysRevB.108.134421, Eqs. 1-2.
The two-flip preparation and its predicted intensities are hypotheses.
There are no experimental data, external data files or parameter fits here.
"""
from collections import Counter
from itertools import combinations, product
from math import prod
from sympy import Matrix, Rational, diag, eye, ones, radsimp, sqrt, zeros

def sign(t):
    return 1 if t >= 0 else -1

def grow():
    # Same deterministic tie choices as the minimal script.
    S, seen = zeros(1), []
    while S not in seen:
        seen.append(S)
        b = (S * ones(S.rows, 1)).applyfunc(sign)
        while True:
            z = [x*y for x, y in zip(b, S*S*b)]
            if max(z) < S.rows:
                break
            b[z.index(max(z))] *= -1
        if all(0 <= v <= 2 for v in S*b):
            S = S.row_join(b).col_join(b.T.row_join(zeros(1)))
        else:
            S = diag(*b)*S*diag(*b)
    print("Growth", [a.rows for a in seen], "period", len(seen)-seen.index(S))
    return S

def flip(x,i):
    return x[:i] + (-x[i],) + x[i+1:]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def neg(x):
    return tuple(-t for t in x)

def lift(x):
    # The signs describe radial in/out, so opposite signs at antipodes
    # represent parallel physical moments.
    return x+neg(x)

def projector(K):
    return K*(K.T*K).inv()*K.T

def run():
    S = grow()
    n = S.rows
    assert n == 6 and S*S == 5*eye(n)
    axes = eye(n)+S/sqrt(5)
    assert axes.rank() == 3 and (axes*axes-2*axes).expand() == zeros(n)
    W = list(product((-1,1),repeat=n))
    U = {x:tuple(map(sign,S*Matrix(x))) for x in W}
    q = {x:int(dot(x,S*Matrix(x))) for x in W}
    L = [x for x in W if q[x]==-6]
    assert all(U[U[x]]==x for x in W)
    assert all(q[U[x]]==6 for x in L)
    print("Six-sign shells",dict(sorted(Counter(q.values()).items())))
    for x in L:
        a,b = map(Matrix,(x,U[x]))
        # The two moment magnitudes have ratio phi and the same direction.
        assert (axes*(b-(1+sqrt(5))*a/2)).expand() == zeros(n,1)
    # Actual 12-site nearest-neighbour triangles from the signed matrix.
    pts = list(range(2*n))
    pairs = list(combinations(pts,2))
    edges = {(i,j) for i,j in pairs if S[i%n,j%n]==(1 if i//n==j//n else -1)}
    far = {e for e in pairs if e not in edges and e[1]-e[0]!=n}
    def triangles(E):
        return [t for t in combinations(pts,3) if set(combinations(t,2))<=E]
    faces,wide = triangles(edges),triangles(far)
    assert len(edges)==len(far)==30 and len(faces)==len(wide)==20
    def defects(s):
        return sum(s[i]==s[j]==s[k] for i,j,k in faces)
    def same(s):
        return sum(s[i]==s[i+n] for i in range(n))
    states = list(product((-1,1),repeat=2*n))
    energy = {s:sum(s[i]*s[j] for i,j in edges) for s in states}
    assert all(energy[s]==2*defects(s)-10 for s in states)
    ground = {s for s in states if energy[s]==min(energy.values())}
    B = sorted(s for s in ground if same(s)==0)
    C = sorted(s for s in ground if same(s)==2)
    assert (len(ground),len(B),len(C))==(72,12,60)
    print("Independent enumeration",len(states),"ground states",len(ground))
    print("Direct lift at each q, defects and state count",
          sorted(Counter((q[x],defects(lift(x))) for x in W).items()))
    assert {lift(x) for x in W}&ground==set(B)

    # Lower phase of a mixed orbit. Allow one strictly energy-lowering flip
    # on the 12 individual sites at a time. Count all possible orders.
    def moves(s):
        return [t for i in pts if energy[t:=flip(s,i)]<energy[s]]
    paths = []
    for x in L:
        s=lift(x)
        bad=[set(t) for t in faces if len({s[i] for i in t})==1]
        assert len(bad)==2 and not bad[0]&bad[1]
        assert all(tuple(sorted((i,j))) not in edges for i in bad[0] for j in bad[1])
        assert {i%n for i in bad[0]}=={i%n for i in bad[1]}
        first=moves(s)
        assert len(first)==6
        ends=Counter()
        for v in first:
            last=moves(v)
            assert len(last)==3 and all(t in ground for t in last)
            ends.update(last)
        assert len(ends)==9 and set(ends.values())=={2}
        assert set(ends)=={t for t in ground if dot(s,t)==2*n-4}
        paths.append(ends)
    hits=sum(paths,Counter())
    assert set(hits)==ground
    # Each of the two flip orders has the same endpoint.
    R=Matrix([[p[s]//2 for p in paths] for s in B+C])
    assert R[:12,:]*ones(20,1)==5*ones(12,1)
    assert R[12:,:]*ones(20,1)==2*ones(60,1)
    assert R[:12,:].T*ones(12,1)==3*ones(20,1)
    assert R[12:,:].T*ones(60,1)==6*ones(20,1)
    print("Distinct endpoint counts per seed: B = 3, C = 6")
    print("Seeds per endpoint: B = 5, C = 2")
    print("Equal path weighting gives uniform endpoint probabilities?",len(set(hits.values()))==1)
    for desc,weights in [('Independent local choices',R*ones(20,1)),
                         ('Uniform ground states',ones(72,1))]:
        total=sum(weights)
        corr=sum(w*(2*same(s)-n) for w,s in zip(weights,B+C))/(total*n)
        print(desc,"B fraction",sum(weights[:12])/total,"antipodal correlation",corr)

    # Transfer all eight modes by restricting the original 64-word kernel to L.
    p=Matrix([W.index(U[x]) for x in W])
    V=eye(len(W)).extract(list(p),range(len(W)))
    T=Matrix([[int(dot(x,y)==n-2) for x in W] for y in W])
    H=Matrix.hstack(*(eye(len(W))-V-T).nullspace())
    assert H.cols==8
    def observable(tuples):
        return Matrix([[prod(s[i] for i in t) for s in B+C] for t in tuples])*R
    F2,F3=observable(sorted(far)),observable(wide)
    print("Ranks for ordinary edges, faces, distant pairs, distant triples",
          *[(F*H.extract([W.index(x) for x in L],range(8))).rank()
            for F in (observable(sorted(edges)),observable(faces),F2,F3)])
    projected=[]
    for phase in (1,-1):
        K=Matrix.hstack(*(H+phase*V*H).columnspace())
        A=K.extract([W.index(x) for x in L],range(K.cols))
        assert A.rank()==K.cols==4 and K.T*K==2*A.T*A
        assert R[:12,:]*A==zeros(12,4)
        assert observable(sorted(edges))*A==zeros(30,4)
        assert observable(faces)*A==zeros(20,4)
        gains=[]
        for F in (F2,F3):
            g=(F*A)[:,0].dot((F*A)[:,0])/A[:,0].dot(A[:,0])
            assert F.T*F*A==g*A
            gains.append(sqrt(g)/9)
        print("U sign",phase,"measured amplitude gains pairs, triples",gains)
        projected.append((projector(K),projector(A)))
    # All 60 one-bit comparisons between mixed words. The inherited
    # event on 64 words is a signed difference on the 20 lower seeds.
    count=0
    for x in L:
        for i in range(n):
            y=flip(x,i)
            if q[y]!=6:
                continue
            z=neg(U[y])
            a,b=L.index(x),L.index(z)
            assert R[12:,a].dot(R[12:,b])==2
            v=eye(64)[:,W.index(x)]+eye(64)[:,W.index(y)]
            w=eye(20)[:,a]-eye(20)[:,b]
            powers=[]
            for P,Q in projected:
                assert (P*v).extract([W.index(t) for t in L],[0])==Q*w/2
                powers.append(w.dot(Q*w))
            assert powers==[Rational(2,5),Rational(2,3)]
            assert [(F*w).dot(F*w) for F in (F2,F3)]==[704,288]
            count+=1
    print("Checked",count,"comparisons. Conditional shares",
          [p/sum(powers) for p in powers])
    print("Raw squared contrast, distant triples / pairs",Rational(288,704))

    # Single-cluster neutron test. Divide out the magnetic form factor squared.
    # For Q along a fivefold axis the on-axis spins are purely longitudinal.
    # The two other rings have phases +/- i at Q0 and -1 at 2 Q0.
    # The 12 radial unit vectors have Gram matrix [[G,-G],[-G,G]].
    G=axes.row_join(-axes).col_join((-axes).row_join(axes))
    spins=Matrix(B+C)
    def reduced(axis):
        t=G[:,axis]
        perp=G-t*t.T
        d=diag(*[0 if i%n==axis else sign(t[i]) for i in pts])
        return [(spins*part*spins.T).diagonal().T for part in (d*perp*d,perp)]
    # Average over all 6 directions. No sample orientation weights to fit.
    rr=[reduced(i) for i in range(n)]
    low,high=[sum(group,zeros(72,1))/n for group in zip(*rr)]
    for name,weights in [('B',ones(12,1).col_join(zeros(60,1))),
                         ('C',zeros(12,1).col_join(ones(60,1))),
                         ('Local',R*ones(20,1)),('Equal',ones(72,1))]:
        a,b=[radsimp(weights.dot(v)/sum(weights)) for v in (low,high)]
        ratio=radsimp(a/b)
        print(name,'I(Q0), I(2Q0), ratio and decimal',a,b,ratio,float(ratio))
    # For each single configuration all six directions must be averaged
    # before division. This tests the full set, independent of seed labels.
    for i in range(72):
        assert (low[i]-(0 if i<12 else Rational(32,5))).expand()==0
        expect=16-16*sqrt(5)/3 if i<12 else Rational(32,3)-64*sqrt(5)/15
        assert (high[i]-expect).expand()==0
    # The same predicted ratio holds for every independent seed if directions
    # are averaged. Each column here is one seed with nine possible results.
    for j in range(20):
        assert radsimp(R[:,j].dot(low)/R[:,j].dot(high)-(105+39*sqrt(5))/95)==0
    print("All checks passed. This tests a proposed preparation, not measured data.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
