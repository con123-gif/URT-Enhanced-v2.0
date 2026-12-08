"""Replay the recorded clock exits and test two specified Cathedral laws.

The compressed arrays retain the source experiment's published DC charge labels
losslessly as uint8. Zero is empty, two left and one right. The nine acquisitions
stay separate. Neither physical voltage nor exit fraction sets a model parameter.
"""
import csv
from itertools import product
from math import log
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import betaln, betaincc, expit
import sympy as sp


def geometry():
    edges = set()
    for i in range(5):
        j = (i+1) % 5
        for edge in [(0,i+1),(i+1,j+1),(i+1,i+6),(j+1,i+6),
                     (i+6,j+6),(11,i+6)]:
            edges.add(tuple(sorted(edge)))
    adjacency = sp.zeros(12)
    for i,j in edges:
        adjacency[i,j] = adjacency[j,i] = 1
    assert len(edges) == 30
    lap = 6*sp.eye(12)-adjacency
    kernel = lap.inv()
    layouts = [sp.Matrix(s) for s in product((-1,1),repeat=12) if sum(s)==4 and
               sum(s[i]*s[j] for i,j in edges)==-6]
    assert len(layouts) == 30
    reference = None
    currents = (-11,-9,5,7)
    for signs in layouts:
        field = lap * signs
        assert set(field) == set(currents)
        weights = []
        for old in (1,-1):
            ix = [i for i,s in enumerate(signs) if s == old]
            weights.append(tuple(sum(kernel[i,j] for i in ix for j in range(12)
                                     if field[j] == c)/len(ix) for c in currents))
        if reference is None:
            reference = weights
        assert weights == reference
    r = [sum(row[2:]) for row in reference]
    assert r == [sp.Rational(617,868),sp.Rational(251,434)]
    assert all(sp.Rational(1,2)<x<sp.Rational(3,4) for x in r)
    # For y>=1, l(y)+l(1/y)<=4/3 where l(y)=2y/(1+2y).
    y = sp.Symbol('y',positive=True)
    gap = sp.Rational(4,3) - 2*y/(1+2*y) - 2/(y+2)
    assert sp.factor(gap - 2*(y-1)**2/(3*(y+2)*(2*y+1))) == 0
    return np.asarray(currents),np.asarray(reference,dtype=float)


def model_at(h, currents, weights):
    def pair(u):
        a,c = weights @ expit(np.log(2)+2*u*currents)
        p = c/(1-a+c)
        cross = .25*(log(a)+log(1-c)-log(1-a)-log(c))
        return cross, p*(2*a-1) - (1-p)*(2*c-1)

    # Convert the measured cross-odds to the local branch of the *fixed* model.
    # Neither model is allowed to use the observed single-sign baseline.
    u = brentq(lambda x: pair(x)[0]-h, -.10, .10)
    tanh = np.tanh(h)
    return pair(u)[1], (1/9+tanh)/(1+tanh/9)


def plus_e_log10(k,n,q):
    """Uniform mixture over [q,1] against the predictable bound P(plus)<=q."""
    return (betaln(k+1,n-k+1) + log(betaincc(k+1,n-k+1,q)) -
            log(1-q) - k*log(q) - (n-k)*log(1-q))/log(10)


def main():
    d=Path(__file__).resolve().parent
    currents,weights=geometry()
    with (d/'clock_counts.csv').open() as f:
        runs=list(csv.DictReader(f))
    total=0
    with np.load(d/'clock_states.npz',allow_pickle=False) as archive:
        assert len(archive.files)==len(runs)==9
        print("run, relative_mV, exits, h, observed_b, current_b, stored_b")
        for row in runs:
            states=archive['run'+row['id']]
            assert set(np.unique(states))=={0,1,2}
            assert len(states)==111331
            signs=states[1:][(states[:-1]==0)&(states[1:]!=0)]==2
            mm,mp,pm,pp=np.bincount(2*signs[:-1]+signs[1:].astype(int),minlength=4)
            assert [pp,pm,mp,mm]==[int(row[x]) for x in ('pp','pm','mp','mm')]
            n=len(signs)-1
            total+=n+1
            h=.25*log((float(pp)*mm)/(float(pm)*mp))
            b=(pp+mm-pm-mp)/n
            current,stored=model_at(h,currents,weights)
            print(f"{row['id']}, {row['v_mV']}, {n+1}, {h:.7f}, {b:.7f}, {current:.7f}, {stored:.7f}")
            if row['v_mV']=='0.0':
                assert (pp,pm,mp,mm)==(1255,1806,1806,2668)
                assert abs(current-.1171372)<1e-7 and abs(stored-.1175843)<1e-7
            if row['v_mV']=='0.955':
                # Discard the first sign when applying a transition hypothesis.
                assert (pp,pm,mp,mm)==(9084,1170,1170,124)
                lc=plus_e_log10(pp+mp,n,5/6)
                ls=min(plus_e_log10(pp,pp+pm,2/3),plus_e_log10(mp,mp+mm,2/3))
                # E for either row is valid by conditioning on the observed past.
                assert lc>58 and ls>86
                print(f"Destination left after either sign: {(pp+mp)/n:.7f}; "
                      f"after left: {pp/(pp+pm):.7f}; after right: {mp/(mp+mm):.7f}.")
                print(f"log10 e lower bounds, current and stored: {lc:.6f}, {ls:.6f}.")
    assert total==76626
    print("All 76,626 departures and 76,617 within-acquisition adjacent pairs checked.")


if __name__ == "__main__":
    main()
