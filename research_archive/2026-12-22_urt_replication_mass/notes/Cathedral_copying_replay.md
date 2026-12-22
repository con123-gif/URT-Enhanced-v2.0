*From [Cathedral_copying_replay.zip](../files/Cathedral_copying_replay.zip), `Cathedral_copying_replay/README.md`.*

# Does copying start the protected rotation?

**The original rule permits exact copying without rotation.** The saved Cathedral clock calculation favours a particularly strong turning pattern when a nonzero copying error is required. Releasing that pattern from rest does produce motion in the two shapes, but the motion reverses. It does not reach the earlier protected circle. No isolated physical mass was obtained.

![Copying, rotation and energy](../files/Cathedral_copying_test.png)

## 1. What copying forces

For shares between zero and one the equation is $y+xz=1$. The constant $(\sqrt5-1)/2$ satisfies it. There are also nonconstant exact interior sequences. For $0<a,b<1$ with $a+b>1$, iteration gives

$$a,\ b,\ (1-b)/a,\ (a+b-1)/(ab),\ (1-a)/b,\ a,\ b,\ldots$$

Thus even nonconstant copying admits a five-step return with continuously variable displacement. Neither the two dodecahedral shapes nor their velocity is defined by that line equation.

I used the earlier extension with one shared value per dodecahedron vertex, applying the rule to each face corner. An interior value makes all three neighbours equal and interior. Equality propagates along two-edge walks, and the odd pentagons force a single constant. An exhaustive scan of the 1,048,576 binary assignments found five allowed masks. All five project to zero in the protected plane. Testing the six possible spatial rows in all 216 temporal triples leaves just the uniform triple with zero error.

In the binary sector the least total absolute temporal error is six, whenever the three consecutive labels differ. For each triple the stiffness-two projection of its discrepancy is the existing unit pulse associated with its two outer labels. The projection is a modelling step. Two words with equal copying cost illustrate the ambiguity. Repeating 012 traces a triangle in the protected plane. Repeating 0123 stays at one projected point.

## 2. A precise link between the previous two results

Project each unit pulse onto the orthonormalised shapes $z^2-x^2$ and $2y^2-x^2-z^2$. Six project to three distinct points, each occurring twice. The other four project to zero. The exact Gram matrix for the three distinct points is

$$G=I_3-\mathbf{1}\mathbf{1}^{T}/3.$$

Each nonzero point has squared radius $2/3$. Different points have inner product $-1/3$, so the angle between them is 120°. A third of the squared displacement lies outside the plane even in the favourable cases.

For the real projected discrepancies $u_j$, the score $\sqrt3\det(u_j,u_{j+1})$ is exactly −1, 0 or +1. It measures oriented area per discrete step, with no physical time assigned. I counted closed 24-slot words by a transfer matrix on the 60 ordered triples of distinct labels. A transition $(a,b,c)\to(b,c,d)$ contributes its score to the running sum. The trace after 24 steps counts labelled starts. This checks all possibilities without sampling.

| Net score | Number of labelled starts |
|---|---:|
| +24 | 12 |
| −24 | 12 |
| 0 | 58,958,979,564 |
| All scores combined | 282,432,661,620 |

The 24 extreme words are exactly the repeats of ordered triples of distinct labels from 0, 1, 2, 3. I independently reran the archived 24-slot action comparison, which includes the clock twist, phases and relaxation of all 64 histories. **Its 24 winners coincide with the 24 extreme words.** This coincidence concerns the raw geometric discrepancies before the clock phases are applied. The signs give 12 starts each way, with no preferred handedness. These are counts, not probabilities. The archived action ranking uses numerical matrix bounds, reproduced in cycles.log and clock_bounds.md.

The selection is conditional on minimum binary error first and fixed nonzero pulses second. The adjusted action for 012 drops from 45.38574 at unit amplitude to 11.34564 at half amplitude and zero to numerical precision at zero amplitude. The action alone therefore does not pay for a continuing excitation. A Euclidean clock sequence supplies no unique physical starting velocity.

## 3. Why the earlier guarantee cannot start itself

In the invariant plane of the five-solid model, the hidden force depends on the length of a combination of the dodecahedral, octahedral and icosahedral shapes. It is unchanged when the three pairs turn together. Their summed angular momentum in shape space is conserved,

$$L=\sum_{j=D,O,I}(q_{j1}\dot q_{j2}-q_{j2}\dot q_{j1}).$$

A release from rest has $L=0$. In particular, if only one dodecahedral direction is displaced with histories empty, reflection in its line fixes the entire initial state. Uniqueness keeps every responding shape on that line. The earlier bound of 99.999990045% required a perpendicular velocity of $\sqrt2$ at unit radius.

A launch outside the invariant subspace can generate a nonzero projected turn. It cannot enter that exact invariant subspace at finite time, since uniqueness backwards would then put the initial state there too. This still allows approximate capture. I tested for it using the two-shape energy and signed rotation $\sqrt2\,\mathrm{Re}(q_1^*\dot q_2-q_2^*\dot q_1)/E_{initial}$. A prepared circular launch scores almost one. This is an internal measure, distinct from spring flow around faces or complex phase charge.

## 4. Actual releases

I retained the archived equal-inertia dynamics, nonlinear force and equilibrium entropy. All five solids and the 64 histories are accounted for. The 28 interacting geometry and eight interacting history directions form an invariant block. The other 162 geometry and 56 history directions have no source and are initially empty. The code checks the commuting projector, source image, and full compressed initial states. The quartets are inside the 64. The full clock minimisation is separate from the real-time release.

- All ten individual pulses, three opposite sums and three differences were released from rest for 65,536 reference periods at two resolutions. Six single pulses developed a turn that reversed. The other four had negligible projection. The three sums retained over 99.99998% in the two shapes while their signed turn stayed below $4\times10^{-13}$ at 64 steps per period. The differences stayed outside this plane. The prepared circle gave the expected near-unit rotation.
- For all 24 clock winners I released the first geometry field together with its complex history state computed from all 24 slots. All initial velocities were zero. Through 2,048 periods none captured more than 66.66% in the two shapes. I continued opposite words 012 and 021 for 65,536 periods at 32, 64 and 128 steps per period. Both reversed near period 10,140. Their opposite word order did not impose opposite mechanical rotations after release.
- In the 128-step runs, at least 99.927% stayed in the broader five-mode group. Less than 67% was in the protected pair at any recorded period. A separate sixth-order check of 012 at 32 and 64 steps per period also showed the first two reversals. No tested clock release reached 69% in the pair. **Late details are resolution sensitive.** The pair minimum ranged from 34.8% to 62.3% across the fourth- and sixth-order runs. The graph ends the rotation trace after 16,384 periods because agreement is better early. Energy drift alone would miss this sensitivity.

## 5. The 1,063-site test

The other saved implementation has spin dynamics on five solids, six four-dimensional polytopes and 240 E8 roots, with hidden spins, all octonion pairs, 12,968 links, 61,850 triangles and 762 polygons. It has no independent velocity to copy over. I placed the two shapes in its two transverse spin components about the aligned relative equilibrium, in both orientations, with the other fields initially on the reference solution. This is a transmission test of a prepared spatial pattern. It is not a joint evolution with the 64-history system.

An integer check gives a direct reason for transmission. Let $B$ be the adjacency block from the dodecahedron to the 600-cell and let $R$ have two independent integer pair sums as rows. The saved graph gives

$$RB^TBR^T=16RR^T.$$

For every nonzero transverse perturbation $u$ in this plane, $\|Bu\|=4\|u\|$. With only the dodecahedron tilted, the edge gradient on the 600-cell is $-Bu/2$ transversely. Its initial spin speed has norm $2\|u\|$. Neither orientation can cancel this link. Compensating fields elsewhere would be a different preparation.

I integrated all 10,218 real variables with the nonlinear equations and checked the accelerated gradients and energy against the original source. I counted excess energy over the aligned reference, dividing every link equally between its endpoints. Internal polygon and triangle terms remain in their own solids. The bridge already stores energy at launch.

| Orientation and transverse norm | Dodecahedron at start | Lowest sampled share | End at model time 16 |
|---|---:|---:|---:|
| Forward, 1 | 66.14% | 1.35% | 4.40% |
| Reverse, 1 | 66.14% | 1.37% | 4.40% |
| Forward, 1/8 | 66.13% | 3.01% | 7.95% |

At the first row's minimum, model time 14.0625, 67.05% was on the icosahedron and 24.80% on the 600-cell. Tightening relative tolerance from $10^{-8}$ to $10^{-10}$ changed sampled shares by less than $1.8\times10^{-8}$. The small-amplitude linear check independently gave a minimum of 3.04% in the forward case over 64 time units. This is redistribution within the graph. It establishes neither permanent decay nor absence of a wider bound state.

## 6. Physical conclusion and replay

The separate 528-link gauge vacuum has 481 positive transverse Hessian eigenvalues in the supplied matrix. I checked the matrix and relaxed response again. It lacks a reciprocal time-dependent coupling to this launch. No single saved evolution law unites the Euclidean clock, the five-solid dynamics, this gauge response and the spin–octonion hierarchy. Assuming such an interaction would change the test. No coupling or particle mass was fitted. The spatial extension, pulse normalisation, clock action, equal kinetic weights and launch mappings remain assumptions beyond scalar replication.

These results do not select a nonzero energy unit or supply a moving excitation with a measured energy–momentum relation. Long retention in a few internal modes does not establish stable rest mass or physical inertia.

Run `sh replay.sh` on Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib and g++ with OpenMP. The archive contains the pinned model inputs, source, logs and sampled results. Use `python3 graphic.py` for the figure alone. The 24-slot score is in signed_counts.csv, clock comparisons in cycles.log and triangles.csv, real releases in rest.csv and history releases in history.log, refine.log and six.log. The nonlinear site checks are in nonlinear.log. Each nonlinear CSV lists time followed by excess energy fractions by group. The energy bound is checked in exact.py. File names with order6 denote the independent sixth-order time step.

---

*From [Cathedral_copying_replay.zip](../files/Cathedral_copying_replay.zip), `Cathedral_copying_replay/clock_bounds.md`.*

### How the family was bounded

Consecutive pulse inner products are ±1/3. Absorb the negative sign as a phase offset π. Let δ be the adjusted link phase mismatch, with principal values in [−π,π]. The geometry cost above the link floor is κ Σ(1−cos δ), with κ=(π/e)²/3. The history operator for either quartet is μI plus a nonnegative clock term, μ=18 or 16. Hence its maximum possible saving is the sum of source norms squared divided by 2μ in each channel. Applying these bounds to a candidate at least as good as the triangle gives Σ(1−cos δ)≤0.023034 and |δ|≤0.21505. The monotonic ratio (1−cos x)/x² and Cauchy–Schwarz bound the absolute sum of the signed mismatches by 1.054. The odd parity of negative links would require at least 2.091. Thus parity is even, and the sum is fixed at −1.05045. Convexity then makes the constant mismatch the best possible geometry cost. Even one of the four more expensive directions adds over 0.0002609 after accounting for possible history savings, relative to the triangular trial at its geometry minimum.

The remaining six directions correspond to pairs drawn from four labels. A transition in which two pairs share a label follows a three-step repetition locally. A disjoint transition breaks it. For each quartet the source inner product depends on whether the pairs coincide, share a label or are disjoint. This symmetry was checked numerically. The inverse history kernel on the lifted clock has coefficients t^|j|/s, with s=√[μ(μ+4r²)], t=2r²/(μ+2r²+s), r=π/e. Summing all lifted separations includes all windings. At the same adjusted phases the nearest-neighbour saving for the triangle per disjoint transition exceeds 7.75 × 10⁻⁷. A length-j segment unaffected by a disjoint transition has exactly the triangle correlations. Each bad transition affects at most j segments of length j. The maximum correlation range times Σ for j≥2 of j t^j/s bounds the tail loss by 2.46 × 10⁻⁷, summed over both channels. Thus every disjoint transition costs action. For a triangle, the phase Hessian lower bound κ cos(0.21505) − Σ 4G₀ t(1+t)/[s(1−t)³] exceeds 0.434, where G₀ is the squared source norm. Cyclic symmetry gives a stationary uniform mismatch on the fixed-sum slice. These margins use floating-point matrix data, without interval certification.

---
