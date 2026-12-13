#!/usr/bin/env python3
"""s2.gate_a_chronology_automorphisms -- certificate (P2.2, the coupled D-sigma block).  Exits non-zero on failure.

Question (s2 RESUME Next 1, left open by `s2.gate_a_lift_covariance_all_lifts`, whose Part C used only the known group
G_D x <I>): what is the FULL permutation automorphism group

        Aut(S_D) = { g in S_64 : S_D[g h, g k] = S_D[h, k] for all h, k }

of the A5-twirled chronology S_D (engine `twirled_chronology`, integer 64 x 64), for every one of the 768 classes?

Part A  CLASSIFICATION, all 768 classes.  K_D = G_D x <I> (the 60 twirl elements and the complement) consists of 120
        distinct symmetries of S_D (checked entry by entry).  The exact order of Aut(S_D) is computed by
        orbit-stabiliser: |Aut| = |Aut v1| * |Aut_v1|, with Aut v1 squeezed between K_D v1 and the refined colour cell
        of v1, and Aut_v1 enumerated exhaustively by individualisation-refinement.  Result: |Aut(S_D)| = 120 on every
        class, so Aut(S_D) = G_D x <I> exactly.
Part B  Independent enumeration on the seven named Q24 orbits (record base 1, 3, 5, X; the three rho^2-fixed orbits),
        56 classes: the complete search lists every automorphism without using K_D, and the list equals K_D as a set.
        Second method: networkx VF2 (DiGraphMatcher, edge and self-loop weights) counts the automorphisms of S_D on
        the seven minimal classes: 120 each.
Part C  Consequences, all 768 classes.  Every symmetry of S_D is a signed digit map; its digit action is a transitive
        A5 = PSL(2,5) inside A6 (cycle types 1^6, 2^2 1^2, 3^2, 5 1), with kernel <I>.  The URT digraph Q2 has
        Aut(Q2) = {1, I} (enumerated, and VF2), so Aut(S_D) meets Aut(Q2) only in <I>.  No symmetry of any S_D is a
        1-step successor permutation (so no lift of the 2^32 is one: PSL(2,5) has no 6-cycle), and the 2-step
        successor symmetries are exactly (rho^2, 0) on the 24 rho^2-fixed classes and (rho^2, 3) on record orbits
        1, 3, 5: the lift-covariance result's B1-B3 re-derived as group membership, without its successor search.

Exact throughout: the engine's integer S_D, integer colour refinement, every automorphism re-verified on all 4096
entries.  No measured value, no fitted number; delta_star and delta_cl do not enter.
"""
from __future__ import annotations

import contextlib
import io
import os
import runpy
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
NEG = "--negative-control" in sys.argv
NCHK = 0
N = 64


def check(cond, msg):
    global NCHK
    NCHK += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    print("  ok ", msg)


# ------------------------------------------------------------------------------- individualisation-refinement search
def refine(S, ST, c):
    """Canonical colour refinement of the weighted digraph S (out-weights S, in-weights ST) from the colouring c.
    New colours are indices into the SORTED distinct signatures (own colour, sorted out- and in-(weight, colour)
    multisets), so they depend only on isomorphism-invariant data.  Returns the stable colouring and the trace of
    signature tables; two colourings can be matched by an isomorphism only if their traces are equal."""
    trace = []
    ncol = len(np.unique(c))
    while True:
        m = int(c.max()) + 1
        out = np.sort(S * m + c[None, :], axis=1)
        inn = np.sort(ST * m + c[None, :], axis=1)
        sig = np.concatenate([c[:, None], out, inn], axis=1)
        u, inv, cnt = np.unique(sig, axis=0, return_inverse=True, return_counts=True)
        trace.append((u.tobytes(), cnt.tobytes()))
        c2 = inv.reshape(-1).astype(np.int64)
        if len(u) == ncol:
            return c2, b"".join(a + b for a, b in trace)
        c, ncol = c2, len(u)


def target_cell(cd):
    """the cell to individualise next: smallest non-singleton cell, smallest colour among those (canonical)"""
    cnts = Counter(cd.tolist())
    size = min(v for v in cnts.values() if v > 1)
    return min(k for k, v in cnts.items() if v == size)


def search(S, first_images=None, stop_at_first=False):
    """Every automorphism of S, by individualisation-refinement.  The domain path is fixed (first vertex of the target
    cell); the image side branches over the whole matching cell, pruned only by refinement traces (necessary
    conditions).  Every leaf is a candidate permutation, verified on the full matrix.  first_images restricts the
    image of the first individualised vertex (orbit-stabiliser use)."""
    S = np.asarray(S, dtype=np.int64)
    ST = S.T.copy()
    c0, _ = refine(S, ST, np.zeros(N, dtype=np.int64))
    found = []

    def rec(cd, ci, depth):
        if stop_at_first and found:
            return
        if len(np.unique(cd)) == N:
            pos = {int(col): w for w, col in enumerate(ci.tolist())}
            g = tuple(pos[int(col)] for col in cd.tolist())
            if np.array_equal(S[np.ix_(g, g)], S):
                found.append(g)
            return
        col = target_cell(cd)
        v = int(np.flatnonzero(cd == col)[0])
        new = int(cd.max()) + 1
        a = cd.copy()
        a[v] = new
        da, ta = refine(S, ST, a)
        cands = np.flatnonzero(ci == col).tolist()
        if depth == 0 and first_images is not None:
            cands = [w for w in cands if w in first_images]
        for w in cands:
            b = ci.copy()
            b[w] = new
            db, tb = refine(S, ST, b)
            if tb == ta:
                rec(da, db, depth + 1)

    rec(c0, c0.copy(), 0)
    return found


def first_point_and_cell(S):
    S = np.asarray(S, dtype=np.int64)
    c0, _ = refine(S, S.T.copy(), np.zeros(N, dtype=np.int64))
    col = target_cell(c0)
    cell = np.flatnonzero(c0 == col).tolist()
    return cell[0], cell


def aut_order(S, K):
    """|Aut(S)| exactly, by orbit-stabiliser.  K: a list of verified automorphisms.  Aut v1 lies in the refined cell of
    v1 and contains K v1; any cell point outside K v1 gets an exhaustive existence search.  Aut_v1 is enumerated."""
    v1, cell = first_point_and_cell(S)
    orbit = {g[v1] for g in K}
    assert orbit <= set(cell)
    extra = [w for w in cell if w not in orbit and search(S, first_images={w}, stop_at_first=True)]
    stab = search(S, first_images={v1})
    return (len(orbit) + len(extra)) * len(stab), len(cell), len(orbit), len(extra), len(stab)


# ------------------------------------------------------------------------------------------------- digit structure
def signed_digit(pi, s) -> tuple:
    """the history permutation with bit pi(i) of g(h) equal to h_i xor s_{pi(i)}"""
    out = []
    for h in range(N):
        v = 0
        for i in range(6):
            v |= (((h >> i) & 1) << pi[i])
        out.append(v ^ s)
    return tuple(out)


def as_signed_digit(g):
    """(pi, s) if g is a signed digit permutation, else None"""
    s = g[0]
    pi = []
    for i in range(6):
        d = g[1 << i] ^ s
        if bin(d).count("1") != 1:
            return None
        pi.append(d.bit_length() - 1)
    pi = tuple(pi)
    return (pi, s) if signed_digit(pi, s) == tuple(g) else None


def cycle_type(pi) -> tuple:
    seen, ct = set(), []
    for i in range(len(pi)):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = pi[j]
                n += 1
            ct.append(n)
    return tuple(sorted(ct, reverse=True))


def succ_set(h: int, k: int) -> frozenset:
    return frozenset(((h << k) % N) + r for r in range(1 << k))


def main() -> int:
    t0 = time.time()
    from cathedral_engine import histories as H

    C = H.a5_classes()
    S = H.twirled_chronologies()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")
    Ihist = tuple(h ^ 63 for h in range(N))
    ident = tuple(range(N))
    codes = H.a5_on_codes()

    def K_of(D):
        idx = H.dictionary_index(D)
        inv = [0] * N
        for h, c in enumerate(idx):
            inv[c] = h
        G = [tuple(inv[p[idx[h]]] for h in range(N)) for p in codes]
        return G, G + [tuple(Ihist[x] for x in g) for g in G]

    sym = lambda M, g: bool(np.array_equal(M[np.ix_(list(g), list(g))], M))

    # sanity of the search on a known case: the engine's own definition S_D = sum_g P_g^T Q2 P_g
    Q2 = np.asarray(H.Q2(), dtype=np.int64)
    D0 = C[0]
    G0, _ = K_of(D0)
    rebuilt = sum(Q2[np.ix_(list(g), list(g))] for g in G0)
    check(np.array_equal(rebuilt, S[D0]), "S_D = sum over G_D of Q2[g h, g k] (the twirl, in history coordinates), class C[0]")

    # ------------------------------------------------------------------ Part A: all 768 classes, orbit-stabiliser
    print("Part A: |Aut(S_D)| on all 768 classes (orbit-stabiliser; stabiliser enumerated exhaustively)")
    t1 = time.time()
    KD, rows, wide = {}, Counter(), set()
    for D in C:
        G, K = K_of(D)
        if NEG and D == C[0]:          # smuggle the lift sigma_1 into K: the membership check below must fail
            K = K + [H.sigma_lift(H.SIGMA1_BETA)]
        KD[D] = K
        okK = len(set(K)) == 120 and all(sym(S[D], g) for g in K) and Ihist not in G
        if not okK:
            check(False, f"class {D}: K_D = G_D x <I> is 120 distinct symmetries of S_D, I not in G_D")
        order, ncell, norb, nextra, nstab = aut_order(S[D], K)
        rows[(order, ncell, norb, nextra, nstab)] += 1
        if ncell != norb:
            wide.add(D)
    check(True, "every class: K_D = G_D x <I> is 120 distinct symmetries of S_D (all 4096 entries), I not in G_D")
    wide_orbs = sorted({orb_of[D] for D in wide})
    print(f"     classes where colour refinement leaves v1's cell larger than K_D v1 (existence searches needed): "
          f"{len(wide)}, Q24 orbits {wide_orbs}, whole orbits: {all(orbs[i] <= wide for i in wide_orbs)}")
    print(f"     (|Aut|, |cell(v1)|, |K v1|, extra cell points reached, |Aut_v1|) -> classes: {dict(rows)}")
    print(f"     {time.time() - t1:.1f} s")
    check(all(k[3] == 0 for k in rows), "on every class Aut v1 = K_D v1: no point of v1's refined cell outside K_D v1 is reachable")
    check(set(k[0] for k in rows) == {120} and sum(rows.values()) == 768,
          "CLASSIFICATION: |Aut(S_D)| = 120 on all 768 classes, hence Aut(S_D) = G_D x <I> exactly (K_D is inside it)")

    # ------------------------------------------------------------------ the record base, executed
    cwd = os.getcwd()
    os.chdir(ROOT)
    t2 = time.time()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            g65 = runpy.run_path(str(ROOT / Q65))
    except SystemExit as e:
        check(e.code in (0, None), f"archived Q65 certificate exited {e.code}")
    finally:
        os.chdir(cwd)
    print(f"     archived Q65 certificate executed unmodified ({time.time() - t2:.1f} s)")
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    check(all(len(v) == 8 and v <= set(C) for v in O.values()), "Q65 base B: four orbits of 8 engine classes")
    rot = lambda D, k: tuple(D[(j + k) % 6] for j in range(6))
    rho2fixed = frozenset(D for D in C if H.class_of(rot(D, 2)) == D)
    rf_orbs = sorted({orb_of[D] for D in rho2fixed})
    check(len(rho2fixed) == 24 and len(rf_orbs) == 3 and all(orbs[i] <= rho2fixed for i in rf_orbs),
          "the 24 rho^2-fixed classes form three Q24 orbits")

    # ------------------------------------------------------------------ Part B: complete enumeration, 56 classes; VF2
    print("Part B: complete enumeration (no use of K_D) on the seven named Q24 orbits, and networkx VF2")
    t3 = time.time()
    named = sorted(set().union(*O.values()) | rho2fixed)
    check(len(named) == 56, "the seven named orbits: 56 classes")
    for D in named:
        A = search(S[D])
        if not (len(A) == len(set(A)) == 120 and set(A) == set(KD[D])):
            check(False, f"class {D}: the complete search lists exactly the 120 elements of G_D x <I>")
    check(True, "on all 56 classes the complete search returns exactly 120 automorphisms, equal to G_D x <I> as a set")
    print(f"     {time.time() - t3:.1f} s")

    import networkx as nx
    from networkx.algorithms.isomorphism import DiGraphMatcher

    def vf2_count(M):
        G = nx.DiGraph()
        for h in range(N):
            G.add_node(h, d=int(M[h, h]))
        for h in range(N):
            for k in range(N):
                if h != k and M[h, k]:
                    G.add_edge(h, k, w=int(M[h, k]))
        gm = DiGraphMatcher(G, G, node_match=lambda a, b: a["d"] == b["d"], edge_match=lambda a, b: a["w"] == b["w"])
        return sum(1 for _ in gm.isomorphisms_iter())

    t4 = time.time()
    mins = {**{b: min(O[b]) for b in "135X"}, **{f"engine {i}": min(orbs[i]) for i in rf_orbs}}
    vf = {name: vf2_count(S[D]) for name, D in mins.items()}
    print(f"     VF2 automorphism counts on the minimal classes: {vf} ({time.time() - t4:.1f} s)")
    check(all(v == 120 for v in vf.values()), "VF2 (second, independent method): |Aut(S_D)| = 120 on all seven minimal classes")
    aq = search(Q2)
    vq = vf2_count(Q2)
    check(sorted(aq) == sorted([ident, Ihist]) and vq == 2,
          "the URT digraph Q2 (h -> 2h, 2h+1 mod 64): Aut(Q2) = {1, I} (complete search and VF2)")

    # ------------------------------------------------------------------ Part C: consequences on all 768 classes
    print("Part C: structure of Aut(S_D) = G_D x <I> on all 768 classes")
    dig = {D: [as_signed_digit(g) for g in KD[D]] for D in C}
    check(all(all(x is not None for x in dig[D]) for D in C), "every symmetry of every S_D is a signed digit map (in B6)")
    img = {D: {x[0] for x in dig[D]} for D in C}
    check(all(len(img[D]) == 60 for D in C), "its digit action has image of order 60 on every class")
    ker = {D: sorted(x[1] for x in dig[D] if x[0] == tuple(range(6))) for D in C}
    check(all(ker[D] == [0, 63] for D in C), "the kernel of the digit action is <I> = {(id, 0), (id, 63)}")
    ct = {D: Counter(cycle_type(p) for p in img[D]) for D in C}
    want = Counter({(1, 1, 1, 1, 1, 1): 1, (2, 2, 1, 1): 15, (3, 3): 20, (5, 1): 24})
    check(all(ct[D] == want for D in C), "digit image: cycle types 1^6 (1), 2^2 1^2 (15), 3^2 (20), 5 1 (24): a transitive A5 = PSL(2,5) in A6, no 6-cycle")
    check(all(len({p[0] for p in img[D]}) == 6 for D in C), "the digit image is transitive on the six digits")
    check(all(sorted(g for g in KD[D] if sym(Q2, g)) == sorted([ident, Ihist]) for D in C),
          "Aut(S_D) meets Aut(Q2) = {1, I} in exactly <I> on all 768 classes (each of the 120 elements tested on Q2)")
    one = {D: [g for g in KD[D] if all(g[h] in succ_set(h, 1) for h in range(N))] for D in C}
    check(all(not one[D] for D in C), "no symmetry of any S_D is a 1-step successor permutation: no lift of the 2^32 is one")
    two = {D: [as_signed_digit(g) for g in KD[D] if all(g[h] in succ_set(h, 2) for h in range(N))] for D in C}
    rho2 = (2, 3, 4, 5, 0, 1)
    kinds = Counter(x for D in C for x in two[D])
    print("     2-step successor symmetries, (digit map, sign mask) -> number of classes:", dict(kinds))
    check(set(kinds) == {(rho2, 0), (rho2, 3)} and all(len(two[D]) <= 1 for D in C),
          "the 2-step successor symmetries are (rho^2, 0) = sigma_0^2 and (rho^2, 3) = sigma_1^2 only, at most one per class")
    with0 = frozenset(D for D in C if two[D] == [(rho2, 0)])
    with1 = frozenset(D for D in C if two[D] == [(rho2, 3)])
    check(with0 == rho2fixed, "sigma_0^2 is a symmetry of S_D exactly on the 24 rho^2-fixed classes")
    check(with1 == O["1"] | O["3"] | O["5"], "sigma_1^2 is a symmetry of S_D exactly on record orbits 1, 3, 5; X has neither")
    sq2 = {D: [x for x in dig[D] if x[0] == rho2] for D in C}
    check(all(len(sq2[D]) in (0, 2) for D in C) and all(len(sq2[D]) == 2 for D in with0 | with1),
          "rho^2 lies in the digit image exactly with two sign masks (s, s^63) or not at all")
    in_img = frozenset(D for D in C if rho2 in img[D])
    print(f"     classes whose digit image contains rho^2 (FT2): {len(in_img)}; of them sigma_0^2 or sigma_1^2 is a symmetry on {len(with0 | with1)}")
    check(len(in_img) == 384 and (with0 | with1) <= in_img and set().union(*O.values()) <= in_img,
          "rho^2 lies in the digit image on 384 classes (FT2), which contain B and both lift-covariant sets")

    # ------------------------------------------------------------------ Part D: the fibres of D -> S_D
    print("Part D: which classes share S_D; the normaliser of the A5 code action explains every coincidence")
    key = {D: S[D].tobytes() for D in C}
    fib = {}
    for D in C:
        fib.setdefault(key[D], []).append(D)
    check(len(fib) == 192 and all(len(v) == 4 for v in fib.values()),
          "S_D (history coordinates, Q64's S_hist) takes exactly 192 distinct values on the 768 classes, each on exactly 4")
    check(len({frozenset(KD[v[0]]) for v in fib.values()}) == 192 and all(len({frozenset(KD[D]) for D in v}) == 1 for v in fib.values()),
          "Aut(S_D) is constant on each fibre and distinct across fibres: as a subgroup of S_64 it determines S_D")
    # the signed axis permutations (tau, t) acting on codes: bit tau(a) of q(c) is c_a xor t_tau(a)
    qcode = lambda tau, t: tuple(sum((((c >> a) & 1) ^ ((t >> tau[a]) & 1)) << tau[a] for a in range(6)) for c in range(N))
    A5set = set(codes)
    axis_img = {tuple(next(b for b in range(6) if p[1 << a] ^ p[0] in (1 << b,)) for a in range(6)) for p in codes}
    check(len(axis_img) == 60, "the A5 code action is by signed axis permutations, 60 distinct axis images")
    from itertools import permutations as _perms
    comp = lambda x, y: tuple(x[y[i]] for i in range(len(y)))
    nrm_ax = [tau for tau in _perms(range(6)) if {comp(comp(tau, s), tuple(sorted(range(6), key=lambda i: tau[i]))) for s in axis_img} == axis_img]
    check(len(nrm_ax) == 120, "the axis permutations normalising A5's axis image: 120 (PGL(2,5))")
    Nq = []
    for tau in nrm_ax:
        for t in range(64):
            q = qcode(tau, t)
            qi = [0] * N
            for c, x in enumerate(q):
                qi[x] = c
            if {tuple(q[p[qi[c]]] for c in range(N)) for p in codes} == A5set:
                Nq.append((tau, t))
    check(len(Nq) == 240, "the signed axis permutations normalising the A5 code action: exactly 240 = 4 x |A5|")
    nax = Counter(tau for tau, _ in Nq)
    check(set(nax) == set(nrm_ax) and set(nax.values()) == {2} and sum(1 for tau in nax if tau not in axis_img) == 60,
          "their axis parts are all 120 of PGL(2,5), each with exactly 2 sign masks; 120 have axis part in the outer coset "
          "PGL(2,5) minus PSL(2,5), so N/A5 = {1, I, gamma, I gamma} with gamma outer on the axes")
    act = lambda tau, t, D: tuple(2 * tau[x // 2] + ((x & 1) ^ ((t >> tau[x // 2]) & 1)) for x in D)
    orbitN = {D: frozenset(H.class_of(act(tau, t, D)) for tau, t in Nq) for D in C}
    check(all(len(orbitN[D]) == 4 for D in C), "every class has exactly 4 classes in its normaliser orbit (N/A5 has order 4)")
    check(all(orbitN[D] == frozenset(fib[key[D]]) for D in C),
          "the fibre of D -> S_D is exactly the normaliser orbit {D, I.D, gamma.D, I.gamma.D}: no other coincidence")
    Dt = C[5]
    check(all(np.array_equal(H.twirled_chronology(act(tau, t, Dt)), S[Dt]) for tau, t in Nq[::7]),
          "direct: S_{qD} = S_D, the engine's twirled_chronology on the transformed dictionaries themselves (35 of the 240)")
    check(all(H.class_of(tuple(x ^ 1 for x in D)) in fib[key[D]] for D in C), "the complement I.D is always in D's fibre")
    internal = sorted({orb_of[D] for v in fib.values() for D in v if len({orb_of[x] for x in v}) == 1})
    pairs = Counter(tuple(sorted({orb_of[x] for x in v})) for v in fib.values())
    partner = {}
    for k in pairs:
        if len(k) == 2:
            partner.setdefault(k[0], set()).add(k[1])
            partner.setdefault(k[1], set()).add(k[0])
    print(f"     Q24 orbits that are unions of fibres: {len(internal)} {internal}")
    check(len(internal) == 16 and all(len(s) == 1 for s in partner.values()) and len(partner) == 80,
          "16 Q24 orbits are unions of two fibres; the other 80 pair up (40 pairs) with identical chronology sets")
    base_orbs = {b: orb_of[min(O[b])] for b in "135X"}
    check(all(i in internal for i in base_orbs.values()) and all(i in internal for i in rf_orbs),
          "the record base B and the three rho^2-fixed orbits are among the 16: each is two fibres of 4 classes")
    print(f"     engine indices: record base {base_orbs}; rho^2-fixed {rf_orbs}")

    print(f"\ns2.gate_a_chronology_automorphisms: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("CLASSIFICATION: on all 768 classes Aut_S64(S_D) = G_D x <I> (order 120): every permutation symmetry of the")
    print("  twirled chronology is a twirl element or its complement.  It acts on the digits as a transitive PSL(2,5)")
    print("  with kernel <I>, meets the URT graph's Aut(Q2) = {1, I} only in <I>, contains no lift, and its 2-step successor")
    print("  elements are sigma_0^2 (24 rho^2-fixed classes) and sigma_1^2 (record orbits 1, 3, 5) only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
