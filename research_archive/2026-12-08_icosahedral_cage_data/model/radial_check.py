"""Test competing routing laws from *successive departure distances* alone.

Python 3 / SymPy. Constructs the radial kernels in every ground layout before
performing exact rational-function gcd and Taylor calculations on their common
coefficients. No time-series data or measured curvature are used here.
"""
from itertools import product
import sympy as sp
from verify import make_shell

FVAL = (-11,-9,5,7)
ND = (1,5,5,1)  # Number of possible destinations by graph distance from any port


def radial_coefficients(s,L,K,groups):
    rf = list(L*s)
    # B[i,c] is the probability to return at current class c after leaving via i.
    B = sp.Matrix(12,4,lambda i,c:sum(K[i,j] for j in range(12) if rf[j]==FVAL[c]))
    # The last four entries describe the coefficient of each class routing probability.
    rows=[]
    for pairs in groups:
        coeff=[[sp.S.Zero]*5 for _ in range(2)]
        for i,j in pairs:
            source=0 if s[i]==1 else 1
            scale=sp.Rational(144,len(pairs)*(8 if source==0 else 4))
            if s[j]==1:
                slope=scale/8
            else:
                coeff[source][0] += scale/4
                slope=-scale/4
            for c in range(4):
                coeff[source][1+c]+=slope*B[i,c]
        rows.append(tuple(tuple(x) for x in coeff))
    sums=[]
    for a in (1,-1):
        origin=[i for i in range(12) if s[i]==a]
        sums.append(tuple(sum(B[i,c] for i in origin)/len(origin) for c in range(4)))
    return tuple(rows),tuple(sums)


def main():
    A,L,K=make_shell()
    A2=A*A
    groups=[[] for _ in ND]
    for i,j in product(range(12),repeat=2):
        dist=0 if i==j else 1 if A[i,j] else 2 if A2[i,j] else 3
        groups[dist].append((i,j))
    assert tuple(len(a)//12 for a in groups)==ND
    edges=[(i,j) for i in range(12) for j in range(i) if A[i,j]]
    reference=None
    layouts=0
    for values in product((-1,1),repeat=12):
        if sum(values)!=4 or sum(values[i]*values[j] for i,j in edges)!=-6:
            continue
        layouts+=1
        s=sp.Matrix(values)
        dist_sign=tuple(sp.Rational(sum(s[i]*s[j] for i,j in g),len(g)) for g in groups)
        assert dist_sign==(1,-sp.Rational(1,5),sp.Rational(1,3),-sp.Rational(1,3))
        summary=radial_coefficients(s,L,K,groups)
        if reference is None:
            reference=summary
        assert summary==reference
    assert layouts==30
    radial,sums=reference
    q=sp.symbols('q:4')
    probabilities=sp.Matrix(q)
    a,c=(sp.Matrix(w).dot(probabilities) for w in sums)
    positive_mass=c/(1-a+c)
    R=[]
    for rp,rn in radial:
        fplus=rp[0]+sp.Matrix(rp[1:]).dot(probabilities)
        fminus=rn[0]+sp.Matrix(rn[1:]).dot(probabilities)
        R.append(positive_mass*fplus+(1-positive_mass)*fminus)
    E=[R[0]+R[3]-2*R[2], 5*R[1]-R[2]-4*R[3]]
    z=sp.Symbol("z",positive=True)
    map_field={v:2*z**f/(1+2*z**f) for v,f in zip(q,FVAL)}
    E=[sp.cancel(sp.factor(e).subs(map_field)) for e in E]
    numerators=[sp.Poly(sp.fraction(e)[0],z,domain=sp.QQ).monic() for e in E]
    gcd=sp.factor(sp.gcd(*numerators).as_expr())
    assert sp.expand(gcd-(z-1)**2*(z+1)**2)==0
    # z=e^(2u) and calibrated h=u+O(u²). For a function vanishing to
    # order two, the h² coefficient is twice its second z derivative at one.
    coeff=[2*sp.diff(e,z,2).subs(z,1) for e in E]
    assert coeff==[sp.Rational(128,315),-sp.Rational(256,315)]
    contrast=sp.cancel(sp.factor(R[0]-R[3]).subs(map_field))
    slope=2*sp.diff(contrast,z).subs(z,1)
    assert slope==sp.Rational(4,3) and coeff[0]/slope**2==sp.Rational(8,35)
    print("30 layouts give identical distance coefficients over all 144 ordered port pairs.")
    print("Stored steering: R0+R3-2R2 = 5R1-R2-4R3 = 0 at every field.")
    print("Current: reduced numerator degrees",*[n.degree() for n in numerators])
    print("Monic gcd:",gcd)
    print("Only physical common root is z=1, or u=0.")
    print("Curvature coefficients of E1 and E2:", *coeff)
    print("Weak-field internal ratio E1/(R0-R3)^2 tends to",coeff[0]/slope**2)


if __name__=="__main__":
    main()
