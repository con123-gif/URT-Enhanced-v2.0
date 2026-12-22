*From [Cathedral_stability_replay.zip](../files/Cathedral_stability_replay.zip), `README.md`.*

# Cathedral | Can a rotation hold energy after hidden fields relax?

Cornelius Lytollis · URT / Newton’s Cathedral · 21 December 2026

## Finding

There is numerical evidence for a locally stable, prepared rotation with both hidden quartets active, subject to the conservation laws of the archived real-time comparison. The geometry lies almost entirely on the dodecahedron. The calculation does not establish a stable physical particle, a selected rest mass or a first-principles dynamics for the entire hierarchy.

The most useful result is that the hidden response can give a rotation a preferred shape while leaving its energy dependent on the launch. With the source disconnected the lowest shape curvature is zero to numerical accuracy. With the source connected it is positive on one low-frequency family. A second shape near the same frequency has negative curvature.

![Time trace from the empty-history launch](../files/Cathedral_response.png)

## What changed in this test

I adapted the constrained relaxation and joint curvature checks of De Luca, Silverstein and Torroba, sections 1.2 and 5 of [arXiv 2612.30255](https://arxiv.org/pdf/2612.30255). Their system is an M-theory vacuum. Here the objects are the actual finite Cathedral actions. I used no de Sitter energy, cutoff, field or fitted particle property. Where the internal Hessian D is positive, the relaxed curvature is A − B D⁻¹ Bᵀ for the visible block A and cross block B. Negative D itself prevents a minimum. The numerical results below do not constitute rigorous interval bounds or a proof about quantum field theory.

I found distinct actions in the source material. They have different fields, kinetic laws and symmetries. No common action specifying the reciprocal interaction of every field below was identified. Simply stacking the matrices would assume zero interaction. All results refer to the named action, and no cross-model joint spectrum is claimed.

## 1. Actual five-solid, 64-history, 24-slot action

The archived Nov 7 action contains 190 complex geometry coordinates per slot with 50 vertices, 90 edges and 50 faces. Its literal edge term is curl squared. The active quartets are subspaces of the 64 histories with stiffnesses 18 and 16. Adding a separate set of eight amplitude coordinates would count them twice. The other 56 history directions are included and receive zero direct source under this action.

I diagonalised the vacuum Hessian by exact tensor separation, covering 12,192 real field coordinates at fixed clock links. The smallest eigenvalue with the archived twist was 0.0025584064. Setting the links to identity leaves 98 real flat directions. If links are allowed to vary, the zero-field action has no link dependence. Link flatness cannot be interpreted as a positive gap. The two source populations follow a log-partition free energy. I restored its equivalent full trace-one 8 by 8 density minimisation. All 63 real traceless Hermitian variations per slot have positive entropy curvature, including off-diagonal coherences. Only one population difference couples to the field costs. These are equilibrium variations, with no independent density time law.

I independently solved the complex 1,536 by 1,536 clock-history linear system. The solution agreed with the archive's exact elimination to 1.23 × 10⁻¹³ in norm on a deterministic mixed field. The radial check extends to all amplitudes. After history relaxation, each source contributes at least (1/4 − 1/(2μ)) times its squared weighted norm because the clock Laplacian is nonnegative. The coefficients are 2/9 and 7/32. Geometry costs scale quadratically, these terms quartically and the entropy derivative along increasing amplitude is nonnegative. Shrinking a nonzero positive-cost field therefore lowers the action, even holding links fixed. There is no nonzero positive-cost unconstrained stationary lump in this Euclidean action. This does not exclude excitations of a quantised theory.

## 2. Rotations in the real-time comparison

The archived comparison adds canonical equal inertia to the on-site potential. The 24 Euclidean slots do not supply this law. A rotation has geometry frequency ω and history frequency 2ω. For a prescribed phase charge Q, minimising over velocities adds Q²/(2I) to the potential, with I the sum of squared geometry norm and four times squared history norm for the charge-carrying coordinates.

### Earlier high-frequency rotations

The two representative families from the ten belt searches gave 42 roots. Seven showed no resolved exponential growth at the 10⁻⁸ threshold. All 42 had at least 44 negative fixed-charge curvatures within the coupled sector. The maximum full force residual was below 9 × 10⁻¹⁴. There is a direct reason. For a driven history quartet y at a rotating solution, its source equals (μ − 4ω²)y. Rotating just that quartet through angle α changes the energy at the same charge by

    (μ − 4ω²) ‖y‖² (1 − cos α).

Both coefficients are negative for all 42 roots. Even an arbitrarily small relative phase change lowers energy. This test uses no inactive modes. It excludes an energy minimum and alone does not prove runaway growth.

### Lower-frequency search

I projected the two representative belt directions onto the lowest geometry eigenspace that interacts with histories, at stiffness 2. I optimised the leading quartic then solved the nonlinear stationary equations, retaining independent histories for stability. These are prepared initial data. Seed 0 is a saddle. Seed 2 gives the following results in model units.

| Geometry amplitude | Energy | Frequency | Smallest constrained curvature |
|---:|---:|---:|---:|
| 1/64 | 0.00048828125 | 1.4142135624 | 0.00000006124 |
| 1/2 | 0.500000013 | 1.4142135818 | 0.00005694 |
| 1 | 2.000000201 | 1.4142136399 | 0.00016709 |
| 2 | 8.000003216 | 1.4142138725 | 0.00027965 |
| 16 | 512.013173 | 1.4142334086 | 0.00028491 |

The active Hessian passed at 11 sampled amplitudes. For six amplitudes from 0.5 to 16 I independently differentiated the ambient force in all 508 real field coordinates at two step sizes. The full field residual was below 6 × 10⁻¹³. The 409 remaining directions passed Cholesky in all six cases after separating 98 real free coordinates and the common phase. The smallest-amplitude rows below 0.5 use only the analytic active calculation. No stability interval between samples is asserted.

At unit amplitude the geometry norms for tetrahedron, cube, octahedron, dodecahedron and icosahedron are about 2.58 × 10⁻⁸, 7.09 × 10⁻⁸, 3.24 × 10⁻⁸, 1 and 4.46 × 10⁻⁸. Quartet norms are 3.48 × 10⁻⁷ and 6.76 × 10⁻⁵. This is a strongly dodecahedral solution. The 16 real driven history variations have minimum curvature 7.9999991 before elimination. The minimum after history relaxation is 0.0001670924 in a geometry phase slice.

### Which charge is fixed matters

The spectral subspace reached by the source contains 28 complex geometry directions and 8 complex histories. Its projector commutes with the quadratic stiffness and contains the nonlinear forces. The complement consists of independent free or harmonic coordinates. Rotating only this interacting subspace is an exact symmetry. Its own phase charge is therefore conserved, independently of the rest. It is a mathematical charge with no assigned electrical units.

Fixing that conserved charge gives the local minimum above on the positive subspace. Fixing only total charge allows a lower-energy variation through a free icosahedral edge at curvature 3 − √5 − ω², about −1.23607. That variation transfers charge between sectors which cannot exchange it in these equations. A new interaction could change this conclusion. The unrestricted model also has free coordinates. An initial velocity of 10⁻⁵ along the uniform hidden zero mode produced drift 0.00284344 in 64 turns. This rules out claiming stability of the whole field configuration against arbitrary perturbations. The drifting coordinate does not feed energy back into the rotation.

### Direct runs and controls

The real-time integrator evolves 190 + 64 complex positions and velocities in a rotating frame. At unit amplitude, a mixed disturbance of size 10⁻⁵ in each of position and velocity on the positive subspace produced a maximum phase-aligned position distance of 1.00147 × 10⁻⁵ over 64 turns. A tenfold smaller perturbation reduced the distance by about ten. This is a finite-time test. Slow instabilities are not excluded by it.

A separate launch kept only the stiffness-two geometry, matched the interacting charge and set all 64 history positions and velocities to zero. Both quartets responded. Their peak norms were about 6.98 × 10⁻⁷ and 1.35 × 10⁻⁴. They oscillated around the prepared values. Energy stayed about 1.83 × 10⁻⁸ above the prepared solution. Exact capture of the entire state would violate conservation of that excess energy. The launch was deliberately aligned, so this test says nothing about generic formation.

Removing entropy feedback left positive curvature near 0.0000936. With equal source gains and no entropy, an independent minimisation found a different positive-curvature shape with overlap 0.668. A direct parameter continuation to equal gains failed to converge, so continuity is unknown. Removing the source entirely leaves the stiffness-two eigenspace degenerate. The numerical curvature there was about −3 × 10⁻¹⁰, consistent with zero.

## 3. Checks on the other implementations

- The separate Q153 gauge vacuum uses an archived 481 by 481 transverse matrix from 528 links after removal of 47 gauge directions. I verified the input Git blob, rediagonalised it and reconstructed the four global twist directions. The held spectrum matched the Q154 reference. Allowing the other 477 directions to relax changed the four ordered eigenvalues from 25.86, 171.42, 177.06, 203.28 to 5.33, 54.10, 60.32, 66.84. This is a finite vacuum susceptibility. I did not regenerate the original determinant.
- The 1,063-site implementation includes the five solids, six regular 4D polytopes and E₈ roots. Its original launch has large spin forces. I used the exact constrained ground state of this action. At fixed octonion pair norms and inner product d, minimising their coupling contributes −√(1−d²) per pair, independent of spin orientation. Each pair retains seven flat directions. With local unit spin h opposed to H = n + ηẑ, the remaining on-site energy is −|H| − log(2 cosh |H|). Alignment along +ẑ minimises this and simultaneously makes every edge and polygon cost zero. The 2,126 relaxed spin curvatures range from 1.71411 to 56.94195. The octonions can rotate jointly. These checks describe an aligned background.
- The latter code uses a reduced hidden spin. Restoring fourfold degeneracy in each level of its log-partition term gives an equivalent density minimisation up to a constant. This probes all 63 local density directions but does not create independent hidden dynamics or couple the 64 histories to E₈. It would take an additional law to do that.

## 4. Why this is still short of mass

No measured number was fitted. The original gains, entropy rule, geometry bridges, kinetic assumptions and launch are inputs. The real-time frequency approaches √2 while the classical energy can become very small. There is no selected amplitude or derived quantisation of the conserved charge here. Neither the vacuum curvature nor an internal oscillation frequency gives a physical rest energy on its own. The calculation lacks a common translation and time law identifying energy versus physical momentum for this excitation. A test of a particle mass would require a stable excitation with a defined rest energy above vacuum and a consistent moving dispersion, or a corresponding isolated spectral pole. The missing joint interaction and time law cannot be filled by fitting a mass.

## Reproduce

Run `sh replay.sh` from this directory with Python 3, NumPy, SciPy, mpmath and matplotlib. The run is offline. The CSVs, low-frequency initial data and logs are included. The test and full scripts distinguish the total and active constraints. The E₈ calculation is analytic reduction with numerical checks, not time integration of that model. The time traces come from the five-solid action. No changes were made to GitHub.

Sources in the user's saved archives are Cathedral_ten_vibrations_replay.zip and URT_complete_handover.zip. The original Nov 7 code is pinned in source/basics.py. The gauge matrix is from [the Q153 output](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/q153-full-native-481-transverse-stability/outputs/Q153_full_physical_hessian.npy) with Git blob c91d4a1ccd77233842162cad12f974340bd78d90. The original [Q153 method](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-11-15_q153_full_physical_stability/Q153_FULL_NATIVE_TRANSVERSE_HESSIAN.py) uses a numerical gauge-transverse basis. If another numerical library reproduces a different basis, the script checks the four held stiffnesses before interpreting the relaxation.

---
