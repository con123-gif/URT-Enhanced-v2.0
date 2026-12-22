*From [URT_copy_bridge.zip](../files/URT_copy_bridge.zip), `README.md`.*

# Can the copy itself start a protected turn?

The multiplication in URT can create all five low dodecahedral shapes from products of cube patterns invisible to the Cathedral interaction. This is an algebraic connection. A copy specifies a field value, while the present engine evolves a field and its velocity. Treating a copied row as a new rest displacement is an explicit test, not an energy-conserving evolution law.

## 1. What the copy generates

Let α = (√5−1)/2. Give the two outer rows of the relation y+xz=1 the same value α+d at each vertex. The middle row's exact displacement is

    y − α = −2αd − d².

The square is taken component by component. Equal neighbours are the time-reflection-symmetric case. This choice tests a release without a preferred sense of rotation. It is not a statement that all URT sequences are symmetric.

The five earlier binary cube indicators Zᵢ span a four-dimensional space after centring. Every vertex belongs to two cubes. Fix coefficients with sum zero. The vertex field d = Σ cᵢZᵢ takes the value cᵢ+cⱼ at each of the two opposite vertices shared by cubes i,j. These are real geometry coordinates, distinct from the 64 running history coordinates. The geometry-to-history input F kills d. The active stiffness-two projector P also kills d. However the products P[(5Zᵢ−2)(5Zⱼ−2)] for i different from j are 25 times the ten earlier pulses. They span all five low modes. No transfer strength is fitted.

The projected square has this simple value on edge ij of the five-label complete graph, with Q=Σ cᵢ².

    [P(d²)]ᵢⱼ = (2/3)(cᵢ²+cⱼ²) + 2cᵢcⱼ − Q/6.

Indeed the difference from the raw square is a sum of one-label terms and the result has zero sum on edges incident at each label. These properties define the orthogonal projection. If the projection vanishes then the alternating difference on any four different labels gives (cᵢ−cₗ)(cⱼ−cₖ)=0. This requires all but one coefficient equal. Those are the five single centred cube directions. All other nonzero mixtures produce a low-mode component.

## 2. Which copies lie entirely in the protected plane?

The two shapes are the normalised columns z²−x² and 2y²−x²−z². They vanish on the eight vertices of the aligned cube 4. In the five-dimensional low space, setting the four entries i4 to zero leaves the two-dimensional plane of opposite-edge pair sums. This follows from the zero incident sums on the remaining six edges. Thus each of c₀ through c₃ must satisfy the same quadratic

    4cᵢ² + 12 c₄ cᵢ + 4c₄² − Q = 0.

There are at most two roots. Four equal values give a single cube. With a three-to-one split, the sum of the roots is −3c₄ and the coefficients sum to zero, forcing the repeated root to equal c₄. This too is a single cube. With a two-to-two split these conditions force c₄=0 and opposite roots. The only nonzero pure outputs therefore come from permutations of (1,1,−1,−1,0) with the final zero fixed, up to scale and overall sign. There are three directions. The classification is analytic. algebra.py checks 14,640 integer coefficient vectors and the ten product identities.

The angular momentum L in the supplied energy-bound calculation is defined in the shape plane across the dodecahedron, octahedron and icosahedron. It differs from the previous face power circulation, which vanishes for motion in the two dodecahedral columns alone. In this plane the history interaction depends only on the length of a weighted sum of the three two-component coordinates. For a rest release along one direction, reflection about that line fixes the initial data and the equations. The motion stays on that line. L is exactly zero. The circle requiring nonzero L cannot start this way.

## 3. The energy ceiling for this particular launch

Use d=t u with u=(Z₀+Z₁−Z₂−Z₃)/2 or its two equivalent arrangements. Its largest absolute entry is one and it takes both signs, so shares in [0,1] require |t|≤1−α. With the copied displacement y−α, put all velocities and histories at zero. Retain the whole displacement, including its uniform and inactive parts. The active harmonic energy A is (8/3)t⁴. The independent energy B is 60α²t²+(221/60)t⁴. These expressions follow from ||u||²=6, stiffness 5, ||P(u²)||²=8/3, the raw harmonic energy of u² equal to 127/20, and the vanishing cross term. The energy baseline is the engine field zero. No subtraction of the copied row's mean is made.

The squared weighted history source is k A² with k=120Δ²/47². The entropy free energy lies between zero and the maximum of its two branch energies, here k A²/4. Including the explicit quartic cost gives active energy at most D=A+k A²/2. Hence the fraction available to all interacting coordinates is at most D/(D+B). This increases with t² and is below 1.632% even at the largest allowed amplitude. For the maximum-entry normalisation at t=1/4 the measured fraction was 0.71485%. This bound concerns only the three pure-output launches and the stated displacement convention. It does not constrain all URT states.

The complement is independent and harmonic. For nonzero histories the active energy remains nonnegative by completing the square with history stiffness 16 or 18. Geometry and history kinetic terms and entropy are nonnegative. No internal turn can access energy outside the active sector in the present equations. A pure dark input alone at t=1/4 has rest energy 0.9375. The copied field has rest energy 1.457177. These are two separate initial conditions. A direct replacement would change the ledger. The scalar relation supplies no compensating velocity or reservoir.

## 4. What the tests found

The 64 unstructured tests use random directions in the four-dimensional space of centred cube indicators, not throughout the full geometry. We subtract the mean of five Gaussian coefficients (seed 20261221) and rescale each resulting field to maximum absolute displacement 1/4. We also test 15 unordered choices of two plus and two minus labels with one unused label, including the three aligned cases. The aligned ones were repeated at 1/16 and 1/64. All releases use the whole middle row relative to α. No velocity was supplied in the formation runs. Each of 85 starts ran 16,384 periods twice, at 64 and 128 steps per period.

All 64 random releases developed some internal angular momentum. We measure √2 L divided by initial interacting energy. This quantity is a diagnostic of angular motion in three two-dimensional planes, not a spatial velocity or an energy fraction. Off the invariant subspace it is not conserved. At 128 steps the strongest absolute score in the short sample was 0.04084. The largest interacting share of the whole initial energy was 0.684%. Holding the sign of L at sampling times need not imply a perfect circle or a fixed spatial rotation. Trial 45 (zero-based) was selected for the highest early absolute score. It was not selected in advance.

![Turn in selected trial](../files/URT_turn_test.png)

We followed that case to 1,310,720 periods. The first negative-to-positive crossing in the series saved every 16 periods was near 1,287,609 with 128 steps per period, 1,287,622 at 64 and 1,287,824 at 32. A separate sixth-order scheme with 32 steps gave 1,287,599. These are interpolated sampling estimates. The dodecahedral pair carried about 0.099–0.199% of the entire launch energy in the 128-step record. The five low modes retained at least 99.9996% of the interacting energy at those samples. Keeping energy in five shapes therefore does not guarantee a persistent direction of rotation. The unstructured case starts outside the exactly protected plane.

The aligned 401 launch at amplitude 1/4 remained effectively on a line over 262,144 periods. A positive control supplied the perpendicular velocity √2 times the active radius, giving scaled angular momentum close to one. The controls compare the interacting component alone. The original unit-radius control with a supplied spin reproduces the previously derived retained fraction bound of 99.999990045% inside the invariant space. That bound uses nonzero angular momentum as an input. It does not apply to the release from rest. For the unit-inertia engine the full kinetic curvature is already one along every normalised direction. Direct finite differences at the vacuum and two moving states confirmed this. No response to translating the pattern through physical space is defined. A continuous family of energies exists down to zero, without a selected rest energy in this calculation.

As a separate scalar check we took 64 rational pairs of dark rows around 3/5 with maximum displacement 1/16. Temporal URT was applied independently at each vertex, without asserting spatial corner constraints for these new rows. In 61 cases the projected five-step polygon had a nonzero oriented area. Swapping the two starting rows reversed its sign exactly. With symmetric neighbours all 64 had zero signed area. These comparisons concern discrete shape data only. Enforcing exact spatial corner constraints and temporal URT simultaneously in the earlier shared-vertex construction leaves only the uniform triple.

## Scope and replay

The model is the saved Cathedral_energy_bound.zip and its five-solid real-time comparison. All 190 geometry and 64 history coordinates are accounted for. The 28+8 active real modes evolve nonlinearly and other modes are independent. Real releases remain real under the complex equations. Direct 254-coordinate integrations for 64 periods of trial 45 and case 401 verified the reduction, with combined position and velocity errors below 2.6 × 10⁻¹⁰. No joint real-time dynamics was supplied for the separate spin–octonion hierarchy, clock or gauge action. No extra coupling, damping or mass was fitted. Selecting dark geometry rows, the symmetric copy, the displacement mapping, the equal-inertia evolution and the trial amplitudes are explicit conditions. They do not follow from the scalar identity alone.

Run sh replay.sh on Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib and g++ with OpenMP. This is a multi-minute calculation. Inputs and model dependencies are included. Run the provided replay rather than unrelated standalone entry points in earlier model files. Files with the horizon prefix save every 16th period, stopping after a positive score above 0.02 at a 131,072-period check or after 2,097,152 periods. Array columns give interacting energy, two-mode and five-mode fractions relative to interacting energy, and L. The long integrations restart at block boundaries and re-evaluate the energy denominator per block. Energy drift below 4 × 10⁻⁸ in the three primary long runs makes that distinction negligible here. See crossings.csv for the independent integrator and energy checks. Launches, exact identities, short validations, and positive controls are recorded in launches.csv, algebra.log, exact.log, verify.log and followup.log.

---
