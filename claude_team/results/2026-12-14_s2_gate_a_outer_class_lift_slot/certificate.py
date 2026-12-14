#!/usr/bin/env python3
"""s2.gate_a_outer_class_lift_slot -- certificate (P2.2, the dictionary slot of M).  Exits non-zero on failure.

Question (s2 RESUME Next 1 of 2026-12-13 23:35): the hidden carrier P8_D = proj im U_h (history coordinates) separates D
from gamma.D (gamma = any outer element of N), yet the overlap Tr(P_s X_D P_s^T X_D), X = P8 or its 4_3 part H3, is
gamma-blind for the two lifts s = sigma_0, sigma_1.  Is it gamma-blind for every lift of the 2^32?  Why?

Part A  MECHANISM (exact).  Every one of the 120 outer elements q of N acts on the 4_3 carrier as the code-parity sign:
        q^-1 H3 q = K H3 K, K = diag((-1)^|c|); H5 is fixed by all 240.  In history coordinates this reads
        H3_{gamma D} = K H3_D K, K = diag((-1)^|h|), on all 768 classes, and P8_{gamma D} = K H3_D K + H5_D.
        For a lift s_beta (s(i + 32e) = 2i + (e xor beta_i)): |s(h)| = |h| + beta_{h mod 32} mod 2, so
        K P_s K = P_s E_beta, E_beta = diag((-1)^{beta_{h mod 32}}).
Part B  THEOREM (why sigma_0, sigma_1 are blind).  E_beta = +-1 exactly for the constant words beta = 0 (sigma_0) and
        beta = 2^32 - 1 (sigma_1).  H3 lies in Walsh degree 3, H5 in degree 2, and every signed axis permutation preserves
        Walsh degree and satisfies K Pi K = +-Pi.  Hence Tr(Pi X Pi^T X) is gamma-blind for every signed axis permutation
        Pi (all 46080 checked directly in code coordinates), and sigma_0, sigma_1 transport to signed axis permutations
        under every dictionary.
Part C  CLASSIFICATION (the whole lift slot, all 768 classes).  O_D(beta) = Tr(P_s X_D P_s^T X_D) is a quadratic
        pseudo-Boolean function of the 32 lift bits (each term reads at most two bits).  Its multilinear coefficients
        (1 + 32 + 496, exact integers x 4 den^2) are computed for every class, validated against direct evaluation, and
        compared between D and gamma.D.  O_D == O_{gamma D} as functions on all 2^32 lifts holds EXACTLY on the 8
        classes of Q65's orbit 1 (engine Q24 orbit 5), for X = P8 and for X = H3; on the other 760 some lift separates.
Part D  The lift-free native functional.  Q = P_{sigma_0} + P_{sigma_1} (the original two-successor transfer), so
        Tr(Q H3_{gD} Q^T H3_{gD}) - Tr(Q H3_D Q^T H3_D) = -4 Tr(P_{sigma_0} H3_D P_{sigma_1}^T H3_D).  The transfer overlap
        separates D from gamma.D on exactly 400 classes (50 Q24 orbits), the same set as the uniform lift average.

Exact throughout: integer matrices (projectors x 60), Python integers, integer combinatorics.  No measured value, no
fitted number; delta_star and delta_cl do not enter.  --negative-control replaces gamma by the inner element I: then
every overlap is blind and the run must exit 1.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import permutations
from math import gcd
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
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


def main() -> int:
    t0 = time.time()
    from cathedral_engine import histories as H

    C = H.a5_classes()
    orbs = H.q24_orbits()
    orb_of = {D: i for i, o in enumerate(orbs) for D in o}
    check(len(C) == 768 and len(orbs) == 96, "768 proper-A5 classes, 96 Q24 orbits (engine)")
    ORB1, B = 5, {"1": 5, "3": 57, "5": 82, "X": 10}     # Q65 names -> engine Q24 orbit indices (fibre-audit notation)

    # ------------------------------------------------------------------ N, its outer half, gamma (rebuilt as in the fibre audit)
    codes = H.a5_on_codes()
    A5set = set(codes)
    qcode = lambda tau, t: tuple(sum((((c >> a) & 1) ^ ((t >> tau[a]) & 1)) << tau[a] for a in range(6)) for c in range(N))
    axis_img = {tuple(next(b for b in range(6) if p[1 << a] ^ p[0] in (1 << b,)) for a in range(6)) for p in codes}
    comp = lambda x, y: tuple(x[y[i]] for i in range(len(y)))
    inv6 = lambda tau: tuple(sorted(range(6), key=lambda i: tau[i]))
    nrm_ax = [tau for tau in permutations(range(6)) if {comp(comp(tau, s), inv6(tau)) for s in axis_img} == axis_img]
    Nq = []
    for tau in nrm_ax:
        for t in range(64):
            q = qcode(tau, t)
            qi = [0] * N
            for c, x in enumerate(q):
                qi[x] = c
            if {tuple(q[p[qi[c]]] for c in range(N)) for p in codes} == A5set:
                Nq.append((tau, t, q))
    inner = [x for x in Nq if x[0] in axis_img]
    outer = [x for x in Nq if x[0] not in axis_img]
    check(len(Nq) == 240 and len(inner) == 120 and len(outer) == 120, "N: 240 signed axis permutations normalising A5 (120 inner, 120 outer)")
    act = lambda tau, t, D: tuple(2 * tau[x // 2] + ((x & 1) ^ ((t >> tau[x // 2]) & 1)) for x in D)
    Icl = {D: H.class_of(tuple(x ^ 1 for x in D)) for D in C}
    tau_g, t_g, _ = outer[0]
    gam = {D: H.class_of(act(tau_g, t_g, D)) for D in C}
    if NEG:   # an inner element in place of gamma: nothing can be separated, so Part C's count must fail
        gam = dict(Icl)

    # ------------------------------------------------------------------ carriers, exact integers
    CP = H.carrier_projectors()
    den = 1
    for nm in ("P8", "H3", "H5"):
        for row in CP[nm]:
            for x in row:
                den = den * x.denominator // gcd(den, x.denominator)
    Pint = {nm: np.array([[int(x * den) for x in row] for row in CP[nm]], dtype=np.int64) for nm in ("P8", "H3", "H5")}
    check(den == 60 and np.array_equal(Pint["P8"], Pint["H3"] + Pint["H5"]), "P8 = H3 + H5 exactly (common denominator 60)")
    idx = {D: np.array(H.dictionary_index(D)) for D in C}
    pull = lambda nm, D: Pint[nm][np.ix_(idx[D], idx[D])]

    # ------------------------------------------------------------------ Part A: the outer class acts on H3 as the parity sign
    print("Part A: every outer element acts on the 4_3 carrier as the code-parity sign K")
    parc = np.array([(-1) ** bin(c).count("1") for c in range(N)], dtype=np.int64)
    KH3K = Pint["H3"] * np.outer(parc, parc)
    conj = lambda X, q: X[np.ix_(np.array(q), np.array(q))]
    check(all(np.array_equal(conj(Pint["H3"], q), KH3K) for _, _, q in outer)
          and all(np.array_equal(conj(Pint["H3"], q), Pint["H3"]) for _, _, q in inner),
          "q^-1 H3 q = K H3 K for all 120 outer q, = H3 for all 120 inner q  (K = diag((-1)^|c|), code coordinates)")
    check(all(np.array_equal(conj(Pint["H5"], q), Pint["H5"]) for _, _, q in Nq) and not np.array_equal(KH3K, Pint["H3"]),
          "H5 is fixed by all 240; K H3 K != H3 (so P8 is not N-stable, as in the fibre audit)")
    parh = np.array([(-1) ** bin(h).count("1") for h in range(N)], dtype=np.int64)
    Kh = np.outer(parh, parh)
    H3D = {D: pull("H3", D) for D in C}
    H5D = {D: pull("H5", D) for D in C}
    if not NEG:
        check(all(np.array_equal(pull("H3", gam[D]), H3D[D] * Kh) and np.array_equal(H5D[gam[D]], H5D[D]) for D in C),
              "history coordinates, all 768 classes: H3_{gamma D} = K H3_D K (K = diag((-1)^|h|), D-independent), H5_{gamma D} = H5_D")
    lift_par = all(bin(((2 * h) % 64) | (((h >> 5) & 1) ^ b)).count("1") % 2 == (bin(h).count("1") + b) % 2
                   for h in range(N) for b in (0, 1))
    check(lift_par, "every lift s_beta: |s(h)| = |h| + beta_{h mod 32} (mod 2), so K P_s K = P_s E_beta, E_beta = diag((-1)^{beta_{h mod 32}})")

    # ------------------------------------------------------------------ Part B: signed axis permutations are blind
    print("Part B: Walsh degrees and the signed axis permutations (why sigma_0, sigma_1 are blind)")
    Wal = np.array([[(-1) ** bin(S & c).count("1") for c in range(N)] for S in range(N)], dtype=np.int64)
    deg = np.array([bin(S).count("1") for S in range(N)])
    supp_deg = lambda X: sorted({(int(deg[a]), int(deg[b])) for a, b in zip(*np.nonzero(Wal @ X @ Wal.T))})
    check(supp_deg(Pint["H3"]) == [(3, 3)] and supp_deg(Pint["H5"]) == [(2, 2)],
          "H3 lies in Walsh degree 3 (the 20-dim W_3), H5 in Walsh degree 2 (W_2)")
    B6 = [np.array(qcode(tau, t)) for tau in permutations(range(6)) for t in range(64)]
    q_g = np.array(outer[0][2])
    P8 = Pint["P8"]
    P8g = conj(P8, q_g)
    blindB6 = all(int(np.trace(P8[np.ix_(pi, pi)] @ P8)) == int(np.trace(P8g[np.ix_(pi, pi)] @ P8g)) for pi in B6)
    check(len(B6) == 46080 and blindB6,
          "Tr(Pi P8 Pi^T P8) is gamma-blind for ALL 46080 signed axis permutations Pi (direct, code coordinates)")
    sig0, sig1 = np.array(H.sigma_lift(H.SIGMA0_BETA)), np.array(H.sigma_lift(H.SIGMA1_BETA))
    affine = lambda s: all(s[a ^ b] == s[a] ^ s[b] ^ s[0] for a in range(N) for b in range(N))
    check(affine(sig0) and affine(sig1) and sorted(int(sig0[1 << i]) ^ int(sig0[0]) for i in range(6)) == [1 << i for i in range(6)]
          and sorted(int(sig1[1 << i]) ^ int(sig1[0]) for i in range(6)) == [1 << i for i in range(6)],
          "sigma_0 and sigma_1 are signed coordinate permutations of the history bits, so under every dictionary they "
          "transport to signed axis permutations: Part B covers them on all 768 classes")

    # ------------------------------------------------------------------ Part C: the whole lift slot
    print("Part C: O_D(beta) on all 2^32 lifts, as an exact quadratic pseudo-Boolean function, all 768 classes")
    Rb = [np.array([[2 * i + (e ^ b) for e in (0, 1)] for i in range(32)]) for b in (0, 1)]
    Hs = np.array([[i + 32 * e for e in (0, 1)] for i in range(32)])
    sg = (1, -1)

    def coeffs(A):
        """4 x the multilinear expansion of Tr(P_s A P_s^T A) in x_i = (-1)^beta_i: (const, lin, quad upper triangle)."""
        A2 = A[Hs[:, :, None, None], Hs[None, None, :, :]]
        T = [[np.einsum('iejf,iejf->ij', A[Rb[b][:, :, None, None], Rb[bp][None, None, :, :]], A2).tolist()
              for bp in (0, 1)] for b in (0, 1)]
        c0, lin, quad = 0, [0] * 32, [[0] * 32 for _ in range(32)]
        for i in range(32):
            g0, g1 = T[0][0][i][i], T[1][1][i][i]
            c0 += 2 * (g0 + g1)
            lin[i] += 2 * (g0 - g1)
            for j in range(32):
                if i == j:
                    continue
                f = [[T[b][bp][i][j] for bp in (0, 1)] for b in (0, 1)]
                c0 += sum(f[b][bp] for b in (0, 1) for bp in (0, 1))
                lin[i] += sum(sg[b] * f[b][bp] for b in (0, 1) for bp in (0, 1))
                lin[j] += sum(sg[bp] * f[b][bp] for b in (0, 1) for bp in (0, 1))
                quad[min(i, j)][max(i, j)] += sum(sg[b] * sg[bp] * f[b][bp] for b in (0, 1) for bp in (0, 1))
        return c0, tuple(lin), tuple(tuple(r) for r in quad)

    def evalc(cf, beta):
        c0, lin, quad = cf
        x = [1 - 2 * ((beta >> i) & 1) for i in range(32)]
        return c0 + sum(lin[i] * x[i] for i in range(32)) + sum(quad[i][j] * x[i] * x[j] for i in range(32) for j in range(i + 1, 32))

    def overlap(A, beta):
        s = np.array(H.sigma_lift(beta))
        return int(np.trace(A[np.ix_(s, s)] @ A))

    tests = [0, (1 << 32) - 1, 0x55555555, 0x33333333, 0x0F0F0F0F, 0x00FF00FF, 0x0000FFFF] + [1 << i for i in range(32)]
    cf = {}
    for nm in ("P8", "H3"):
        for D in C:
            cf[(nm, D)] = coeffs(pull(nm, D))
    probe = [min(orbs[o]) for o in (ORB1, B["3"], B["5"], B["X"], 0, 40, 95)]
    check(all(evalc(cf[(nm, D)], b) == 4 * overlap(pull(nm, D), b) for nm in ("P8", "H3") for D in probe for b in tests),
          "the expansion reproduces the direct overlap exactly (7 classes incl. B, 39 lifts incl. sigma_0, sigma_1 and all one-bit lifts)")
    for nm in ("P8", "H3"):
        blind = frozenset(D for D in C if cf[(nm, D)] == cf[(nm, gam[D])])
        print(f"     {nm}: O_D == O_(gamma D) on all 2^32 lifts for {len(blind)} classes, Q24 orbits {sorted({orb_of[D] for D in blind})}")
        check(blind == frozenset(orbs[ORB1]),
              f"{nm}: O_D == O_(gamma D) for EVERY lift exactly on the 8 classes of Q65's orbit 1 (engine orbit {ORB1}); "
              f"on each of the other 760 classes some lift separates D from gamma.D")
        first = Counter(("const" if a[0] != b[0] else "lin" if a[1] != b[1] else "quad" if a[2] != b[2] else "none")
                        for D in C for a, b in [(cf[(nm, D)], cf[(nm, gam[D])])])
        check(first == Counter({"const": 400, "lin": 200, "quad": 160, "none": 8}),
              f"{nm}: first differing order: constant (the uniform lift average) on 400 classes, linear on 200, quadratic only on 160")
        for b, o in B.items():
            print(f"     {nm}, base orbit {b}: blind for every lift on {sum(1 for D in orbs[o] if D in blind)} of 8 classes")
    check(all(cf[(nm, D)] == cf[(nm, Icl[D])] for nm in ("P8", "H3") for D in C), "every coefficient is equal on D and I.D (so the blind set is a union of fibres)")
    one_bit = sum(1 for D in C if any(evalc(cf[("P8", D)], 1 << i) != evalc(cf[("P8", gam[D])], 1 << i) for i in range(32)))
    check(one_bit == 600, "600 classes are already separated by a one-bit lift beta = 2^i (P8)")
    check(all(evalc(cf[(nm, D)], b) == evalc(cf[(nm, gam[D])], b) for nm in ("P8", "H3") for D in C for b in (0, (1 << 32) - 1)),
          "consistent with Part B: sigma_0 and sigma_1 are blind on all 768 classes")

    # ------------------------------------------------------------------ Part D: the transfer Q itself
    print("Part D: the lift-free functional Tr(Q X_D Q^T X_D) of the original two-successor transfer Q")
    Q = H.Q2()
    Pm = lambda s: np.eye(N, dtype=np.int64)[s].T          # Pm(s)[s[h], h] = 1
    P0 = np.zeros((N, N), dtype=np.int64)
    P1 = np.zeros((N, N), dtype=np.int64)
    P0[np.arange(N), sig0] = 1
    P1[np.arange(N), sig1] = 1
    check(np.array_equal(Q, P0 + P1), "Q = P_sigma_0 + P_sigma_1 (row h of Q marks the two successors sigma_0(h), sigma_1(h))")
    trQ = lambda X: int(np.trace(Q @ X @ Q.T @ X))
    cross = {D: int(np.trace(P0 @ H3D[D] @ P1.T @ H3D[D])) for D in C}
    if not NEG:
        check(all(trQ(pull("H3", gam[D])) - trQ(H3D[D]) == -4 * cross[D] for D in C),
              "Tr(Q H3_{gD} Q^T H3_{gD}) - Tr(Q H3_D Q^T H3_D) = -4 Tr(P_sigma_0 H3_D P_sigma_1^T H3_D) on all 768 classes")
    for nm in ("P8", "H3"):
        sepQ = frozenset(D for D in C if trQ(pull(nm, D)) != trQ(pull(nm, gam[D])))
        sepAvg = frozenset(D for D in C if cf[(nm, D)][0] != cf[(nm, gam[D])][0])
        sep_orbs = {orb_of[D] for D in sepQ}
        check(len(sepQ) == 400 and sepQ == sepAvg and all(set(orbs[o]) <= sepQ for o in sep_orbs) and len(sep_orbs) == 50,
              f"{nm}: the transfer overlap separates D from gamma.D on exactly 400 classes (50 whole Q24 orbits), the same set "
              f"as the uniform lift average")
        print(f"     {nm}: base orbits separated by the transfer overlap: {[b for b, o in B.items() if o in sep_orbs]}")
    check(frozenset(D for D in C if cross[D] != 0) == frozenset(D for D in C if trQ(pull("H3", D)) != trQ(pull("H3", gam[D]))),
          "so the transfer sees the outer class exactly where the mixed overlap Tr(P_sigma_0 H3_D P_sigma_1^T H3_D) is non-zero")

    # ------------------------------------------------------------------ Part E: where the separation sits on the D slot
    print("Part E: the separation by Q24 orbit; self-paired orbits (B among them) are reached only by non-uniform lifts")
    S = H.twirled_chronologies()
    fb = {}
    for D in C:
        fb.setdefault(S[D].tobytes(), []).append(D)
    fib_of = {D: frozenset(f) for f in fb.values() for D in f}
    selfp = frozenset(i for i, o in enumerate(orbs) if all(fib_of[D] <= o for D in o))
    gstable = frozenset(i for i, o in enumerate(orbs) if all(gam[D] in o for D in o))
    check(len(fb) == 192 and len(selfp) == 16 and (NEG or gstable == selfp) and all(o in selfp for o in B.values()),
          "the 16 self-paired Q24 orbits (unions of S_D-fibres, as in the fibre audit) are exactly the gamma-stable orbits; B lies among them")
    for nm in ("P8", "H3"):
        vq = {D: trQ(pull(nm, D)) for D in C}
        check(all(len({vq[D] for D in o}) == 1 and len({cf[(nm, D)][0] for D in o}) == 1 for o in orbs),
              f"{nm}: the transfer overlap and the lift average are constant on all 96 Q24 orbits (values only), so on a "
              f"self-paired orbit (gamma.D in the same Q24 orbit) neither can separate D from gamma.D")
    cat = {}
    for D in C:
        a, b = cf[("P8", D)], cf[("P8", gam[D])]
        cat[D] = "const" if a[0] != b[0] else "lin" if a[1] != b[1] else "quad" if a[2] != b[2] else "none"
    check(all(len({cat[D] for D in o}) == 1 for o in orbs), "the first differing order is constant on every Q24 orbit")
    ocat = {i: cat[min(o)] for i, o in enumerate(orbs)}
    sp = Counter(ocat[i] for i in selfp)
    nsp = Counter(ocat[i] for i in range(96) if i not in selfp)
    print(f"     self-paired orbits by first differing order: {dict(sp)}; the other 80: {dict(nsp)}")
    print(f"     base orbits: {{{', '.join(f'{b}: {ocat[o]}' for b, o in B.items())}}}")
    check(sp == Counter({"lin": 9, "quad": 6, "none": 1}) and nsp == Counter({"const": 50, "lin": 16, "quad": 14}),
          "self-paired: 9 orbits first separated at linear order, 6 only at quadratic order, 1 never (orbit 1); the other 80: "
          "50 by the lift average / transfer (25 partner pairs), 16 at linear order, 14 at quadratic order")
    constO = [i for i in range(96) if ocat[i] == "const"]
    gpart = {i: {orb_of[gam[D]] for D in orbs[i]} for i in constO}
    check(all(len(p) == 1 for p in gpart.values()) and all(ocat[next(iter(p))] == "const" and next(iter(p)) != i for i, p in gpart.items())
          and len({frozenset({i, next(iter(p))}) for i, p in gpart.items()}) == 25,
          "gamma maps each of the 50 lift-average-separated orbits onto a different one of them: 25 partner pairs")
    check(ocat[B["1"]] == "none" and all(ocat[B[b]] == "lin" for b in "35X"),
          "on B: orbit 1 is never separated; orbits 3, 5, X are separated by lifts with a non-zero linear term, never by the average")

    print(f"\ns2.gate_a_outer_class_lift_slot: all {NCHK} checks passed in {time.time() - t0:.1f} s")
    print("CLASSIFICATION: the outer class acts on the hidden 4_3 carrier as the parity sign K (H3_gD = K H3_D K, H5 fixed).")
    print("  Signed-permutation lifts (sigma_0, sigma_1) commute with K up to sign, so they are blind; the lift slot as a")
    print("  whole is not: Tr(P_s X_D P_s^T X_D) is gamma-blind for all 2^32 lifts exactly on Q65's orbit 1 (8 classes) and")
    print("  separates D from gamma.D somewhere on the lift slot for the other 760 classes; the lift-free transfer overlap")
    print("  Tr(Q X_D Q^T X_D) already separates them on 400 classes (50 Q24 orbits).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
