*From [URT_balance_replay.zip](../files/URT_balance_replay.zip), `README.md`.*

# Does copying require balance?

The scalar URT equation alone does not specify a solid or a time law. On the shared-vertex dodecahedron every nonuniform exact spatial solution defines three sets of four faces. The extra dynamical conditions needed for balanced currents can be identified explicitly. Some releases exhibit this balance inside the interacting sector while the full face currents are unbalanced.

![Cube edge construction](../files/URT_balance.png)

## 1. What is forced

Take consecutive shares satisfying y + xz = 1. The interior with 0 < a,b < 1 and a+b > 1 has the exact solution

    a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b, a, b, ...

The map after five steps is the identity throughout this open set. A perturbation of the starting shares there persists. At a+b=1 the segment a,1−a,1,0,1 admits any next share c followed by 1−c,1,0,1. Neither a three-dimensional layout nor a restoring choice at zero is forced. selection.py checks 4,851 rational closures and 9,801 joins exactly.

Now use the previous spatial convention of putting one share at each vertex and applying URT at all 60 corners. If a vertex is interior, its three neighbour pair products are equal and strictly positive. All its neighbours are equal and interior. Connectivity and odd cycles propagate equality, so the only interior solution is uniform. In the binary case a zero needs ones on both sides and a one cannot have ones on both sides. Each pentagon has exactly two nonadjacent zeros. Each zero is shared by three faces, giving eight zeros. The exhaustive 2^20 check in geometry.py gives five allowed masks. In each the zeros form an inscribed cube.

Join the two zeros on each face. These are the cube's twelve distinct edges. Parallel edges give three groups of four. Each group has opposite faces in pairs, hence its outward normals sum to zero. With a constant signed current within each group, the net vector vanishes whatever the three values. The scalar sum over all faces cancels edge by edge for any motion. Accordingly group levels would also have to sum to zero. These facts allow many triples. They do not select the ratio 1, φ, −φ². That ratio requires the specific dipole and quadrupole motion in the previous paired calculation. Current is a sum of signed local spring power around each face, excluding power through the other interactions.

## 2. Where the selection occurs

Of 216 spatially exact triples only the uniform triple copies exactly in time. For the binary comparison the minimum absolute error is six when the three labels differ. Define e(a,b,c) = row(b) + row(a) row(c) − 1 with pointwise multiplication. There are 180 ordered four-label words with a minimum at each of the two overlapping triples. We test x = e(b,c,d) − e(a,b,c) as a displacement from rest. Minimum-error selection, the difference as a launch and the archived time evolution are additional choices. Counts describe words, not probabilities.

| Preparation | Three groups of four with nonzero rates | Zero overall vector rate |
|---|---:|---:|
| Raw change | 0 | 0 |
| Change restricted to stiffness 2 | 24 | 36 |

The initial currents themselves vanish at rest. We compare their derivatives using the force. Twelve more projected words give zero vector with four distinct levels. The 24 with three levels are exactly the permutations of 0123. These results use the unscaled amplitudes. Normalising the change to unit length gives the same classification. controls.py also tests sums and changes of masks. The three-level launches are the earlier three differences up to signs and common amplitudes. The invariant shape in each case follows because the half-turns of the aligned cube, combined when necessary with geometry sign reversal, restrict the interacting dodecahedral motion to one quadratic pattern A and a dipole T along the matching axis. For x = aA+bT the face current equals (a b' − b a') times the fixed antisymmetric face product of A and T.

In the archived registration cube 4 contains the tetrahedron's four vertices. The other four cube orientations are equally valid spatial copies. I applied all 60 proper rotations of the dodecahedron to the input registration relative to the other solids. In each, precisely the three disjoint pulse pairs omitting the aligned cube gave three levels. Each cube was selected 12 times. The selection follows the relative alignment. No copying error changed.

## 3. The unfiltered release has two independent parts

A stronger statement holds in the supplied 190+64 model. Write P for the stiffness-two projector, u=Px and w=x−u. In all 180 cases L u=2u and L w=5w, verified by integer arithmetic with 12P. The residual w is in the span of centred cube masks. It is orthogonal to the harmonic dipoles and has zero input through the nonlinear map F. The bridge does not move it to another solid. Thus the complete raw solution is exactly

    full(t) = interacting(t, u) + w cos(√5 t),

with w embedded at the twenty vertices. The additional energy is 5||w||²/2. The interaction never gains or loses that energy. The observed currents have cross terms because they are bilinear. No filter is required to evolve the two parts.

The 120 four-distinct-label cases have squared lengths 4/3 and 20/3 for u,w. The other 60 have 8/3 and 4/3. In 0123 the interacting part has 7.4115% of the total energy. Its net vector magnitude remained below 2.3 × 10⁻¹³ over 4,096 periods and the full vector reached 0.2993. In 0124, equally good by copying error, even the interacting vector reached 0.4088. Direct integration in all 254 real coordinates for the first 32 periods matched the split calculation to better than 3.5 × 10⁻⁷ in combined position and velocity norm. Each run starts with all histories and velocities zero. Real initial data stay real.

## 4. Does the balance repair itself?

The original 28 interacting geometry and eight interacting history modes are an invariant part of the 254 coordinates. The complement is unforced. For pair 0 minus 7 the three signed half-turns give a ten-dimensional fixed subspace inside these 36 directions. The average of the identity and the three transformations is its orthogonal projector. We monitor the harmonic energy perpendicular to that subspace. This positive diagnostic is zero exactly for symmetric positions and velocities in the active space. Interaction energy is not part of this diagnostic.

Release the unit difference from rest. After one period disturb the position while retaining every velocity. Four probes span the other low modes, with one more transverse probe per history quartet. Each was tested at length 1/64 and 1/4096, at 64 and 128 steps per period. A clean restart and misaligned control are included. Across the twelve disturbed runs the last 4,096-period average perpendicular energy divided by its value immediately after disturbance ranged from 0.958 to 3.387 at both resolutions after 32,768 periods. The maximum sampled energy range was 1.28 × 10⁻¹⁰ or less at higher resolution. A fluctuation in the diagnostic is possible and the results do not prove exponential instability. They show persistent departures from exact symmetry.

The active equations also have zero phase-space divergence since the velocity derivative depends only on position and the position derivative only on velocity. Their positive harmonic energy bounds motion because completing the history squares leaves positive source terms and nonnegative entropy. Volume preservation on these bounded energy ranges precludes attraction of an open set to a lower-dimensional symmetry subspace. It permits long-lived near-symmetric motion.

## 5. Inertia and mass

The supplied kinetic term is half the sum of squared velocities. Its curvature is the identity even in the empty state, confirmed by energy differences. All 49 null directions of the full harmonic stiffness are orthogonal to the interaction. Adding a uniform free drift costs exactly half its squared speed independently of the pulse. This is motion in field space and does not translate the pattern on the graph. No physical translation coordinate or momentum law for the pattern follows from this.

For a further check let S be the weighted quadratic source of the eight active histories and μ their stiffnesses. At fixed geometry their potential minimum is h=S/μ. Restricting the kinetic energy to that graph would add Jᵀ diag(μ⁻²) J to the geometry inertia, where J is the derivative of S. This is a diagnostic of a hypothetical instantaneous response, not a rule used to evolve the fields. Its projection along the launch is 1.115 × 10⁻⁵ at amplitude one, falling as amplitude squared. Actual history velocities differ from this instantaneous prescription by a peak of 85% of their peak norm at unit amplitude. Dynamical feedback exists. It provides no fixed extra mass in this test.

The unit difference energy was 1.000452, falling to 0.000244141 at amplitude 1/64. The leading term is amplitude squared. There is no minimum positive classical energy for this family. This alone cannot exclude a frequency gap or other definitions of mass. The present calculations establish neither a stable translating object nor induced physical inertia.

## 6. Independent larger hierarchy

Using the archived small transverse response on the separate 1,063-site spin and octonion model, all three difference shapes started at 66.13% dodecahedral energy and reached minima between 6.51% and 7.06% over 1,025 samples from time 0 to 64. Half of each link energy is assigned to each end. This is redistribution in a closed system, not permanent decay. The model has no specified joint evolution with the 254-coordinate engine. No coupling between them was inserted.

## Replay

Run sh replay.sh from this folder on Linux with Python 3, NumPy, SciPy, mpmath, Matplotlib and g++17. The calculations use the supplied Cathedral_pair_test.zip and Cathedral_reversals.zip model sources included here. restart.cpp changes the integrator to accept initial velocities. No experimental parameter was fitted. Sampling, run times, probe amplitudes, numerical tolerances and the definition of the release are test choices.

See selection.log, choices.csv and cube_edges.csv for the census. raw.csv contains all four preparations. split.log and the two split archives contain the unfiltered comparisons. heal.csv contains eight successive block means and root mean square vector norms. response.csv and inertia.log give the velocity and history checks. hierarchy.csv and spread*.csv give the separate linear response. Use replay.sh for this test, as other entry points in dependency files can refer to their own earlier archives.

---
