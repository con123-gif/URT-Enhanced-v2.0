*From [2026-12-20_orientation_and_closure.zip](../files/2026-12-20_orientation_and_closure.zip), `README.md`.*

# 2026-12-20 — Orientation inheritance and the closure of relations

Question: if each copy carries an orientation and inherits it through the relation, does the
trapped energy become mass: a gap, E^2 = m^2 + c^2 p^2, and the same c as the massless waves?

Copy rules (DERIVED): the only linear maps that move a copy to unit distance using nothing but
the relation (invariant under all rotations and reflections about its axis n) are
I (copy), -I (point-reflect), I-2nn (mirror), 2nn-I (screw). Dynamics psi'' = -L psi,
(L psi)_a = sum_b (psi_a - U_ab psi_b). No parameters.

## Results
1. EXECUTED `copy_rules_lattice.py`: exact Bloch spectra. Square and simple cubic: every rule
   gapless. Triangular, FCC, and BCC (mirror, screw): gapped, but the lowest state sits at nonzero
   momentum (zone boundary, several valleys) with direction-dependent speed. FCC mirror: gap 4 at L,
   c^2 in [0.67, 1.67] against massless c0^2 = 2.
2. DERIVED (isotropic medium, dimension D, coordination z): mirror m^2 = 2z/D,
   c_T^2/c0^2 = D/(D+2), c_L^2/c0^2 = (D-4)/(D+2); screw: same speeds with signs swapped,
   m^2 = 2z(D-1)/D. In 3D: 3/5 and -1/5. Checked: triangular lattice exact (0.75, -0.75 with
   c0^2 = 1.5); 3D replication cluster N=8000, exact first moments: 0.57 and -0.18.
3. EXECUTED `copy_rules_cluster.py`, `copy_rules_sqw.py`: replication cluster N=1000-8000,
   bulk gaps from the core density of states: 2.10 (-I), 0.94-1.03 (mirror), 1.64-1.70 (screw);
   the lowest modes sit on the surface. Structure factor: no sharp branch for any rule, the
   massless rule included (line widths comparable to the frequencies). 2D control: sharp.
4. EXECUTED `relation_geometry.py`: in 3D no relation ever closes: E = 3N - 6 exactly at
   N = 1000, 2000, 4000, 8000 (every copy brings exactly 3). The relation graph is a stacked
   3-tree (a tree of tetrahedra). KNOWN: Swierczkowski (Colloq. Math. 7, 1959): face-to-face
   chains of regular tetrahedra never close. 2D: E = 11780 against 2N-3 = 7997 (closures).
5. EXECUTED `tree_dimension.py`: spectral dimension (heat kernel, t 2-50): 3D 1.22-1.24,
   2D control 1.91-1.93. Diagnostic only (a tolerance is an inserted parameter): counting
   separations up to 1+tau as relations, tau = 0.02/0.05/0.10/0.20 gives ds = 1.90/2.40/2.88/3.22.
   Energy kept near a kicked central site: 0.585 (tau 0), 0.28 (tau 0.2), 2D 0.007, so the
   trapping is not explained by the tree alone.
6. EXECUTED `sphere_closure.py`: the same rule on a 3-sphere of radius rho closes relations
   only at rho = sqrt(2/5) (5 copies), 1/sqrt(2) (8 copies) and phi (120 copies, 720 relations,
   12 each: the 600-cell). All 14 other radii tested: E = 3N - 6 exactly, growth jams.

## Verdict
Orientation inheritance gives gaps, not particles, and no common light speed. With exact
relations and no parameters, 3D replication builds either a tree (flat space) or a closed
120-copy sphere of radius phi. Novelty: 4 and 6 restate known geometry (Swierczkowski;
the 600-cell; Sadoc-Mosseri and Nelson's curved-space packing). 2 may be new but is elementary.

## Run
python3 copy_rules_lattice.py; python3 copy_rules_cluster.py 3; python3 copy_rules_sqw.py 3D;
python3 relation_geometry.py; python3 tree_dimension.py; python3 sphere_closure.py
(e1_replication_growth.py is the unchanged growth rule; clusters are cached as cl_*.npz.)

---
