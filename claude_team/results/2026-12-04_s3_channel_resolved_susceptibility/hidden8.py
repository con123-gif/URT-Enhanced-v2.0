"""Exact native hidden-8 source and the chronology family K_c = H + c*Abar, importable by any team lane.

Everything is built from `cathedral_engine` (regression-tested ports of the archived originals); nothing is retyped.

    from hidden8 import build
    d = build()          # dict of exact objects, see keys below

Conventions (archive, 2026-11-10 note and Q82):
  * faces: `geometry.icosahedron()`; Ph = I - C(C^T C)^-1 C^T; P3 = Ph(5 - L)/2, P5 = Ph(L - 3)/2 (Fraction 20x20).
  * codes: s in 0..63 chooses vertex pairs[i][(s >> i) & 1] on axis i; M[s, f] = 1 iff face f lies in the choice.
  * U_h = M Ph / sqrt(2) is an isometry on im Ph. To stay rational we use S_s = M P_s (64x20), so that
    U_h P_s = S_s / sqrt(2) and U_h^T K^+ U_h restricted to the hidden 8 is (1/2) P8 M^T K^+ M P8.
  * H = 15 I - sum_{i<j} X_i X_j (`histories.hbits`), scalar 2k(6-k) on Walsh weight k.
  * A = (I - Q)^T (I - Q), Q = Q2/2 pulled from history to code coordinates through the dictionary D
    (`histories.dictionary_index`), Abar = (1/60) sum_g R_g A R_g^T over the 60 code rotations
    (`histories.a5_on_codes`). We return 240*Abar as an exact integer matrix.
  * D0 = (0, 2, 4, 6, 10, 9) is the Q64-selected class (checked against `histories.selected_orbit()`).
"""
from __future__ import annotations

import pathlib
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import lcm

import numpy as np

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "cathedral_engine").is_dir())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cathedral_engine import geometry, histories  # noqa: E402

N = 64
D0 = (0, 2, 4, 6, 10, 9)


def obj(a):
    """Exact integer (object) array."""
    return np.array(a, dtype=object)


def code_kernel(Xh, D):
    """Pull a history-coordinate kernel into code coordinates through the signed dictionary D (Q82 `code`)."""
    idx = np.array(histories.dictionary_index(D))
    Y = np.zeros((N, N), dtype=np.int64)
    Y[np.ix_(idx, idx)] = Xh
    return Y


def abar240(D=D0):
    """240 * Abar as an exact integer 64x64 matrix (object dtype)."""
    X = code_kernel(histories.Q2(), D)                  # 2Q in code coordinates
    Y2 = obj(2 * np.eye(N, dtype=np.int64) - X)         # 2(I - Q)
    Y = Y2.T.dot(Y2)                                    # 4A
    out = np.zeros((N, N), dtype=object)
    for p in histories.a5_on_codes():
        p = np.array(p)
        out = out + Y[np.ix_(p, p)]
    return out                                          # 4 * 60 * Abar


def walsh_matrix():
    return obj([[histories.walsh(m, y) for m in range(N)] for y in range(N)])


def face_permutations():
    """The 60 rotations acting on the 20 faces (index tuples), and on the 64 codes, in the same order."""
    Fs = geometry.icosahedron()["faces"]
    fidx = {frozenset(f): i for i, f in enumerate(Fs)}
    fperms = tuple(tuple(fidx[frozenset(g[v] for v in f)] for f in Fs) for g, _ in geometry.a5_rotations())
    return fperms, histories.a5_on_codes()


@lru_cache(maxsize=None)
def build(D=D0):
    ico = geometry.icosahedron()
    Ph, P3, P5 = ico["Ph"], ico["P3"], ico["P5"]
    d = lcm(*[x.denominator for P in (Ph, P3, P5) for r in P for x in r])
    P3i, P5i, Phi = (obj([[int(x * d) for x in r] for r in P]) for P in (P3, P5, Ph))   # d * P
    M = obj(histories.M_matrix())                                                        # 64 x 20
    S3, S5 = M.dot(P3i), M.dot(P5i)                                                      # d * M P_s
    return {
        "faces": ico["faces"], "Ph": Ph, "P3": P3, "P5": P5, "d": d, "P3i": P3i, "P5i": P5i, "Phi": Phi,
        "M": M, "S3": S3, "S5": S5, "H": obj(histories.hbits()), "A240": abar240(D), "W": walsh_matrix(), "D": D,
    }
