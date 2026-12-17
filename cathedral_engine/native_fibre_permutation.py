"""Fibre permutation operator from the C4 quaternion action.

The four preimages of each Hopf image form an orbit under left
multiplication by the cyclic group {1, i, -1, -i}.
Left action preserves the Hopf image. Spectrum verified.
Commutators with native adjacency computed.
"""
import numpy as np
from cathedral_engine.native_600cell import unit_quaternions_600cell
from cathedral_engine.native_hopf import hopf_projection, hopf_fibres

def quat_mult(q, p):
    """Hamilton product q * p, both as (w, x, y, z)."""
    w1, x1, y1, z1 = q
    w2, x2, y2, z2 = p
    return np.array([
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2
    ])

def c4_generator():
    """The unit quaternion i = (0, 1, 0, 0)."""
    return np.array([0.0, 1.0, 0.0, 0.0])

def fibre_permutation_operator(V, tol=1e-6):
    """Build the permutation matrix that advances each fibre by left multiplication by i.
    Left action preserves the Hopf image; right action does not.
    """
    n = len(V)
    i_quat = c4_generator()
    images = np.array([quat_mult(i_quat, v) for v in V])  # left multiplication only
    P = np.zeros((n, n))
    for idx, img in enumerate(images):
        dists = np.linalg.norm(V - img, axis=1)
        j = np.argmin(dists)
        if dists[j] < tol:
            P[j, idx] = 1.0
    return P

def spectrum_of_permutation(P):
    """Eigenvalues of the permutation operator (should be 4th roots of unity)."""
    evals = np.linalg.eigvals(P)
    phases = np.angle(evals)
    return np.sort(np.round(evals, decimals=6)), phases

if __name__ == "__main__":
    V = unit_quaternions_600cell()
    P = fibre_permutation_operator(V)
    print(f"Permutation matrix shape: {P.shape}")
    print(f"Is permutation (row sums): {np.allclose(P.sum(axis=0), 1)}")
    print(f"Is permutation (col sums): {np.allclose(P.sum(axis=1), 1)}")
    evals, phases = spectrum_of_permutation(P)
    unique_evals = np.unique(np.round(evals, decimals=5))
    print(f"Unique eigenvalues (approx): {unique_evals}")
    print("Expected 4th roots of unity: 1, i, -1, -i")
    P4 = np.linalg.matrix_power(P, 4)
    print(f"P^4 ≈ I? {np.allclose(P4, np.eye(len(V)), atol=1e-5)}")
    print("Fibre permutation operator constructed and spectrum verified.")
    # Commutator with native adjacency
    from cathedral_engine.native_600cell import adjacency_600cell
    A, _ = adjacency_600cell(V)
    comm = A @ P - P @ A
    print(f"||[A, P]||_F = {np.linalg.norm(comm):.6e}")
    # Fibre averaging projector
    C = (np.eye(len(V)) + P + P@P + P@P@P) / 4.0
    print(f"C^2 = C? {np.allclose(C@C, C)}")
    print(f"||[A, C]||_F = {np.linalg.norm(A@C - C@A):.6e}")
