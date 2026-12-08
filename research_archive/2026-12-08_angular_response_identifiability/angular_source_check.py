"""Exact angular-susceptibility and identifiability certificate.

Python 3.10+ and SymPy. No input value of delta_star is used.
"""

from collections import Counter
from itertools import product

import sympy as sp

from icosahedron_five_rolls import FACES


def shell_and_spokes():
    edges = sorted({tuple(sorted((face[i], face[(i+1)%3])))
                    for face in FACES for i in range(3)})
    A = sp.zeros(12)
    for i, j in edges:
        A[i,j] = A[j,i] = 1
    z = sp.symbols('z')
    assert sp.factor(A.charpoly(z).as_expr()) == (z-5)*(z+1)**5*(z**2-5)**3
    phi = (1+sp.sqrt(5))/2
    assert sp.simplify((5-sp.sqrt(5))/(5+sp.sqrt(5))-phi**-2)==0
    degeneracies = Counter()
    for sig in product((-1,1), repeat=12):
        e = sum(sig[i]*sig[j] for i,j in edges)
        degeneracies[e, abs(sum(sig))] += 1
    minimum = -6-4*phi
    for e, m in degeneracies:
        if (e,m) != (-6,4):
            assert (e-m*phi-minimum).is_positive
    assert degeneracies[-6,4] == 60
    aligned = (12+4)//2
    return edges, sp.Rational(aligned,12), sp.pi/phi


def check_response(p, theta):
    h = sp.symbols('h',real=True)
    m = 2*p-1
    base = sp.Matrix([p,1-p])
    signs = sp.Matrix([1,-1])
    base_pair = base*base.T
    w = sp.Matrix(2,2,lambda i,j: base_pair[i,j]*sp.exp(h*signs[i]*signs[j]))
    Z = sum(w)
    # Row-normalized local steering has this stationary adjacent-pair law.
    row_sums = w*sp.ones(2,1)
    local = sp.diag(*[1/x for x in row_sums])*w
    assert (row_sums.T*local - row_sums.T).applyfunc(sp.simplify)==sp.zeros(1,2)
    pair_local = w/Z

    # Preserving the two single-spoke populations fixes the off-diagonal
    # pair weight by the same cross odds. Its stochastic realization is
    # P_ij = pair_ij/base_i, since both margins are base.
    off = 2*p*(1-p)/(1+sp.sqrt(1+4*(sp.exp(4*h)-1)*p*(1-p)))
    pair_fixed = sp.Matrix([[p-off,off],[off,1-p-off]])

    def at0(expr):
        return sp.simplify(expr.subs(h,0))

    def slopes(pair):
        moment = (signs.T*pair*sp.ones(2,1))[0]
        bond = (signs.T*pair*signs)[0]
        odds = pair[0,0]*pair[1,1]/(pair[0,1]*pair[1,0])
        assert at0(odds)==1 and at0(sp.diff(sp.log(odds),h))==4
        assert at0(moment)==m and at0(bond)==m**2
        return at0(sp.diff(moment,h)), at0(sp.diff(bond,h))

    local_slopes = slopes(pair_local)
    fixed_slopes = slopes(pair_fixed)
    # Tilt the entire stationary path by the sum of successive bond signs.
    # A second field g probes the mean sign. The largest eigenvalue below
    # belongs to the positive symmetric transfer with entries
    # sqrt(p_i p_j)*exp(h*i*j + g*(i+j)/2).
    g = sp.symbols('g',real=True)
    ha = p*sp.exp(h+g)
    hb = (1-p)*sp.exp(h-g)
    hab = sp.sqrt(p*(1-p))*sp.exp(-h)
    eigen = (ha+hb+sp.sqrt((ha-hb)**2+4*hab**2))/2
    log_eigen = sp.log(eigen)
    path_slopes = tuple(sp.simplify(v.subs({h:0,g:0})) for v in
                        (sp.diff(log_eigen,h,g),sp.diff(log_eigen,h,2)))
    # Independent integrated-covariance calculation for the path tilt.
    assert path_slopes[1] == (1-m**4)+2*(m**2-m**4)
    all_slopes = {'local':local_slopes,'fixed marginal':fixed_slopes,'sustained':path_slopes}
    assert list(all_slopes.values())==[(sp.Rational(8,27),sp.Rational(80,81)),
                                       (0,sp.Rational(64,81)),
                                       (sp.Rational(16,27),sp.Rational(32,27))]

    # Necessary and sufficient identity for any differentiable stationary
    # two-sign pair law with independent baseline and calibrated cross odds.
    q, db, dm = sp.symbols('q db dm',real=True)
    mean = q + h*dm
    bond = q*q + h*db
    odds = ((1+bond)**2-4*mean**2)/(1-bond)**2
    slope = sp.factor(sp.diff(odds,h).subs(h,0))
    assert sp.simplify(slope-4*(db-2*q*dm)/(1-q**2)**2)==0
    for label, (mean_slope,bond_slope) in all_slopes.items():
        assert bond_slope==(1-m**2)**2+2*m*mean_slope
        print(label, 'mean-sign slope',mean_slope, 'pair slope',bond_slope,
              'angular slope',sp.N(theta*bond_slope/13,17))
    return pair_local, pair_fixed, h


def spatial_lift(edges,pair,h):
    # h=log(2)/2 makes exp(2h) rational. Check exact stationarity of the
    # full graph with a remembered departure sign, not just its two-state
    # sign chain. Holding rates are the original unit conductance rates.
    w = pair.subs(h,sp.log(2)/2).applyfunc(sp.simplify)
    stationary = w*sp.ones(2,1)
    mark = sp.diag(*[1/s for s in stationary])*w
    # Use a genuine ground-state layout, so also check the static spin energy.
    layout = next([0 if s==1 else 1 for s in spin]
                  for spin in product((-1,1),repeat=12)
                  if sum(spin)==4 and sum(spin[i]*spin[j] for i,j in edges)==-6)
    counts = Counter(layout)
    H = sp.zeros(26)
    for s in (0,1):
        for v,sign in enumerate(layout):
            H[24+s,2*v+sign]=12*mark[s,sign]/counts[sign]
            H[2*v+s,24+s]=1
        for i,j in edges:
            H[2*i+s,2*j+s]=1
            H[2*j+s,2*i+s]=1
    H -= sp.diag(*[sum(H.row(i)) for i in range(26)])
    center = sp.Matrix([0]*24+[1,1])
    assert (H*center-(sp.ones(26,1)-13*center)).applyfunc(sp.simplify)==sp.zeros(26,1)
    # The 12-site resolvent of (6I - adjacency) provides an exact full
    # stationary vector from the known inflow on each excursion.
    A=sp.zeros(12)
    for i,j in edges:
        A[i,j]=A[j,i]=1
    stat=sp.zeros(26,1)
    for s in (0,1):
        stat[24+s]=stationary[s]/13
        inflow=sp.Matrix([12*stat[24+s]/counts[s] if k==s else 0 for k in layout])
        outer=(6*sp.eye(12)-A).inv()*inflow
        for i in range(12):
            stat[2*i+s]=outer[i]
    assert (H.T*stat).applyfunc(sp.simplify)==sp.zeros(26,1)
    assert sp.simplify(sum(stat)-1)==0 and sp.simplify((center.T*stat)[0])==sp.Rational(1,13)


if __name__=='__main__':
    edges,p,theta = shell_and_spokes()
    print('Ground states 60; spokes 8 aligned, 4 opposed; half-cycle angle pi/phi.')
    local,fixed,h = check_response(p,theta)
    for pair in (local,fixed):
        spatial_lift(edges,pair,h)
    print('Two 26-state spatial lifts: exact stationary centre probability 1/13.')
    print('All exact identities passed.')
