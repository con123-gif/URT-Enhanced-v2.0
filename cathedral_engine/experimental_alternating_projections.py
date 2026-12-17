"""Alternating fibre projections of different orders on the 600-cell.

Investigates order-4 (C4 from i), and searches for higher-order cyclic
actions compatible with the vertex set. Computes commutators of the
corresponding averaging projectors. Exploratory; selection rule not derived.
"""
import numpy as np
from cathedral_engine.native_600cell import unit_quaternions_600cell
from cathedral_engine.native_fibre_permutation import fibre_permutation_operator, quat_mult

def averaging_projector(P):
    n = P.shape[0]
    # order of P
    order = 1
    Pk = np.eye(n)
    while order < 20:
        Pk = Pk @ P
        order += 1
        if np.allclose(Pk, np.eye(n), atol=1e-5):
            break
    C = np.zeros((n, n))
    Pk = np.eye(n)
    for _ in range(order):
        C += Pk
        Pk = Pk @ P
    return C / order, order

def main():
    V = unit_quaternions_600cell()
    P4 = fibre_permutation_operator(V)
    C4, ord4 = averaging_projector(P4)
    print(f"Order-4 projector: order={ord4}, C^2=C? {np.allclose(C4@C4, C4)}")

    # Attempt to find an element of higher order by random search among unit quaternions in the set
    rng = np.random.default_rng(0)
    found = {}
    for trial in range(500):
        q = V[rng.integers(0, len(V))]
        # build the cyclic action by left mult
        current = np.array([1.,0,0,0])
        for k in range(1, 13):
            current = quat_mult(q, current)
            dists = np.linalg.norm(V - current, axis=1)
            if dists.min() > 1e-5:
                break
            if np.allclose(current, [1,0,0,0], atol=1e-5):
                order = k
                if order not in found and order > 1:
                    found[order] = q
                break
    print("Cyclic orders found by sampling:", sorted(found.keys()))

    # For any higher order found, build projector and commutator with C4
    for ord_ in sorted(found.keys()):
        if ord_ in (4, 6, 10):
            q = found[ord_]
            n = len(V)
            images = np.array([quat_mult(q, v) for v in V])
            P = np.zeros((n, n))
            for idx, img in enumerate(images):
                j = np.argmin(np.linalg.norm(V - img, axis=1))
                P[j, idx] = 1.0
            C, o = averaging_projector(P)
            comm = np.linalg.norm(C4 @ C - C @ C4)
            print(f"Order {o}: ||[C4, C]|| = {comm:.6f}")

if __name__ == "__main__":
    main()
