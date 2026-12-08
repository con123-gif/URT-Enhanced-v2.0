"""Exact finite-field departure-path tests. Run with Python 3 and SymPy."""
from itertools import product
from math import comb
import sympy as sp


def make_shell():
    A = sp.zeros(12)
    for i in range(5):
        j = (i+1) % 5
        for a,b in ((0,i+1),(i+1,j+1),(i+1,i+6),(j+1,i+6),
                    (i+6,j+6),(11,i+6)):
            A[a,b] = A[b,a] = 1
    L = 6*sp.eye(12) - A
    K = L.inv()
    assert A*sp.ones(12,1) == 5*sp.ones(12,1)
    assert min(K) > 0 and K*sp.ones(12,1) == sp.ones(12,1)
    return A, L, K


def transition(s,r):
    plus = [i for i in range(12) if s[i]==1]
    minus = [i for i in range(12) if s[i]==-1]
    a = sum(r[i] for i in plus)/len(plus)
    c = sum(r[i] for i in minus)/len(minus)
    mass = c/(1-a+c)
    pi = sp.Matrix([mass/8 if x==1 else (1-mass)/4 for x in s])
    D = sp.Matrix(12,12,lambda i,j:r[i]/8 if s[j]==1 else (1-r[i])/4)
    assert pi.T*D == pi.T
    return D, sp.diag(*pi)*D


def check_layout(s,L,K):
    f = L*s
    v = K*f.applyfunc(lambda x: x*x)
    squared = {-11:sp.Rational(439,7), -9:sp.Rational(407,7),
               5:sp.Rational(351,7), 7:sp.Rational(383,7)}
    assert set(f) == set(squared)
    assert all(v[i] == squared[f[i]] for i in range(12))
    i = next(i for i in range(12) if f[i]==5)
    j = next(j for j in range(12) if f[j]==7)
    k = next(k for k in range(12) if s[k]==-1)
    # l(uf)=2/3+4uf/9−4u²f²/27+O(u³). The first derivatives
    # of the two r's agree, so only their second-order difference enters.
    delta = -sp.Rational(4,27)*(v[i]-v[j])
    assert delta / sp.Rational(2,9) == sp.Rational(64,21)
    assert delta / 96 == sp.Rational(4,567)
    for z in (sp.Rational(3,4),sp.S.One,sp.Rational(4,3)):
        # z = exp(2u). No observed statistic sets this model check.
        def positive(x):
            return 2*z**x/(1+2*z**x)
        for law in ("current","stored"):
            r = K*f.applyfunc(positive) if law=="current" else s.applyfunc(positive)
            D,F = transition(s,r)
            if law=="stored" or z==1:
                assert F == F.T
            else:
                assert F != F.T
            if law=="current":
                inverse= L*r
                assert all(inverse[a]/(1-inverse[a])/2 == z**f[a] for a in range(12))
            else:
                assert all(r[a]/(1-r[a])/2 == z**s[a] for a in range(12))
            # Inputs and destinations are fully labelled ports; no arrival labels enter.
            ratio = D[i,j]*D[j,k]*D[k,i]/(D[i,k]*D[k,j]*D[j,i])
            assert ratio == r[i]*(1-r[j])/(r[j]*(1-r[i]))
            if law == "stored" or z==1:
                assert ratio == 1
            assert len(set(tuple(D[:,a]) for a in range(12))) == (1 if z==1 else 2)


def complete_excursions(word, reference):
    """Drop the incomplete prefix and suffix from a fixed event-count word."""
    hits = [i for i,x in enumerate(word) if x==reference]
    return [tuple(word[a:b+1]) for a,b in zip(hits,hits[1:])]


def triangle_test(word,i,j,k):
    """Equal-tail exact test conditional on the total number of the two motifs."""
    forward = (i,j,k,i)
    reverse = forward[::-1]
    excursions = complete_excursions(word,i)
    a = excursions.count(forward)
    b = excursions.count(reverse)
    n = a+b
    p = min(sp.S.One,2*sum(comb(n,t) for t in range(min(a,b)+1))/sp.Integer(2**n))
    return a,b,p


def main():
    A,L,K = make_shell()
    layouts=[]
    edges=[(i,j) for i in range(12) for j in range(i) if A[i,j]]
    for spin in product((-1,1),repeat=12):
        if sum(spin)==4 and sum(spin[i]*spin[j] for i,j in edges)==-6:
            layouts.append(sp.Matrix(spin))
    assert len(layouts)==30
    for s in layouts:
        check_layout(s,L,K)
    # Known categoric examples: incomplete episodes and loops outside either motif
    # have no influence on this conditional count. This is a code check, not data.
    assert triangle_test([5,0,1,2,0,2,1,0,3,0,1],0,1,2)==(1,1,1)
    assert triangle_test([0]+[x for _ in range(6) for x in (1,2,0)],0,1,2)==(6,0,sp.Rational(1,32))
    print("30 ground layouts; exact excursion, stationary flux and outward transition checks pass.")
    print("Stored steering: symmetric stationary outward-pair flux. Current at test z!=1: asymmetric.")
    print("A +5,+7,- triangle: calibrated log cycle odds = (64/21) h² + O(h³).")
    print("Its +5 -> +7 pair flux minus the reverse = (4/567) h² + O(h³).")
    print("Complete excursion reversal test passes deterministic control cases.")

if __name__=="__main__":
    main()
