"""Exact fixed-spoke predictions for the November 14 Q101 moving-contact operator.

Run with the path to the archived MOVING_ARF_DERIVATION.py file as argument.
The matrix coefficients use the original 190-cochain portal's 12-site reduction.
Changing h here means changing the original oriented move bias. The argument
of a later centre-departure sign product is a different source.
"""
import argparse
import hashlib
from itertools import permutations
from pathlib import Path

import sympy as sp


ORIGINAL_BLOB = "3e6f695bb0c115e139845d4affeb733eff2cddeb"


def native_states_and_current(path):
    raw = path.read_bytes()
    digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if digest != ORIGINAL_BLOB:
        raise ValueError(f"Unexpected Q101 source blob {digest}")
    prefix, split, _ = raw.decode().partition("# Original eight-dimensional source h3/h5")
    if not split:
        raise ValueError("Q101 geometry source boundary missing")
    env = {"__file__": str(path), "__name__": "q101_geometry"}
    exec(compile(prefix, str(path), "exec"), env)
    states = [(mask, spin) for mask, spin, _, m in env["minima"] if m > 0]
    assert len(states) == 30
    # The sign in the observable is measured relative to the centre.
    # The globally flipped second component has the same signs and current.
    flips = {tuple(-s for s in spin) for _,spin in states}
    assert flips == {spin for _,spin,_,m in env["minima"] if m < 0}
    C, Pl, P3, P5, W = (env[name] for name in ("C", "Pl", "P3", "P5", "W"))
    left, right = [], []
    for _, spin in states:
        y = (C * Pl * sp.Matrix(spin)).applyfunc(sp.expand)
        f = y.applyfunc(lambda x: sp.expand(x*x))
        left.append((P3*f).applyfunc(sp.expand))
        right.append((W*P5*f).applyfunc(sp.expand))
    B = sp.zeros(len(states))
    for i, (u, _) in enumerate(states):
        for j, (v, _) in enumerate(states):
            if (u ^ v).bit_count() == 2:
                B[i,j] = sp.expand(left[i].dot(right[j])) / 8
                assert B[i,j] in {-1,1}
    return sp.Matrix([spin for _, spin in states]), B, env["faces"], env["v"]


def verify_correlations(S, B, faces, vertices):
    N = B.rows
    A = B.applyfunc(abs)
    ones = sp.ones(N,1)
    assert B.T == -B and B * ones == sp.zeros(N,1)
    assert A * ones == 4 * ones
    t = sp.Symbol("t", real=True)  # t = tanh h
    Q = (A + t*B)/4
    assert Q.T == Q.subs(t,-t)
    assert (Q * ones).applyfunc(sp.expand) == ones
    assert sp.expand(sum(Q.multiply_elementwise(B))/N) == t
    target = [1, sp.Rational(2,3), (7-t*t)/12, (11+t*t)/24]
    cols = S
    for lag, value in enumerate(target):
        for i in range(12):
            assert sp.expand(S[:,i].dot(cols[:,i])/N - value) == 0
        print(f"C_{lag}(h) = {value} on all twelve labelled spokes")
        cols = (Q*cols).applyfunc(sp.expand)
    assert sp.expand(2*target[3]+target[2]) == sp.Rational(3,2)
    # A three-visit measurement around a geometrically oriented triangular
    # face detects the sign erased by two-point same-spoke correlations.
    # E[s_i(0)s_j(1)s_k(2)] = sum_s (Q.T S_i)_s S_sj (Q S_k)_s / N.
    # In the difference under i <-> k the even terms cancel, leaving
    # t/(8N) times sum_s [(AS)_si(BS)_sk - (BS)_si(AS)_sk] S_sj.
    AS, BS = A*S, B*S
    for face in faces:
        for i, j, k in permutations(face):
            determinant = vertices[[i,j,k], :].det()
            orientation = sp.sign(sp.simplify(determinant))
            oriented_difference = sum(
                (AS[s,i]*BS[s,k] - BS[s,i]*AS[s,k])*S[s,j]
                for s in range(N)
            ) / (8*N)
            assert oriented_difference == orientation / 15
    D = t/15
    assert sp.expand(12*target[2] + 225*D**2) == 7
    assert sp.expand(24*target[3] - 225*D**2) == 11
    # Uniform, freshly sampled labels have the same distribution in every
    # state. Conditional on any spin-state path the sampled signs are iid.
    assert S * sp.ones(12,1) == 4*ones
    print("t = tanh(h) is the mean oriented move. 2 C_3 + C_2 = 3/2.")
    print("On all 20 outward oriented faces D = tanh(h)/15.")
    print("12 C_2 + 225 D^2 = 7 and 24 C_3 - 225 D^2 = 11, with no field calibration.")
    print("Fresh independent uniform spoke choices yield adjacent product 1/9 at every h.")


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("original", type=Path, nargs="?",
                      default=Path(__file__).resolve().parents[1] /
                      "2026-11-14_q101_moving_arf" / "MOVING_ARF_DERIVATION.py")
    source = args.parse_args().original
    verify_correlations(*native_states_and_current(source))
