*From [URT_route_interactions.zip](../files/URT_route_interactions.zip), `collisions/README.md`.*

# When two routes meet

The scalar rule gives an exact condition for two binary histories to form one valid combined history. It does not specify a collision outcome. The measured response of the grown network is a separate test documented in network/README.md.

![Two route histories](../files/URT_two_routes.png)

## 1. What follows without a collision rule

Use xᵢ + xᵢ₋₁ xᵢ₊₁ = 1 with x either 0 or 1. A zero has a one on either side. Every one touches at least one zero. These conditions are sufficient as well as necessary. The gaps between zeros are therefore two or three, in any order.

Join an arbitrary past to an arbitrary future at a common zero, taking the preceding and following entries equal to one. The central equation reads 0 + 1 × 1 = 1. The immediate neighbours already have a zero in their products. No condition across that join links the last gap to the next one. In continuations.csv all 256 pairs of four-gap pasts and four-gap futures passed. A previous two-step gap does not select or penalise the next choice. The same holds for a three-step gap.

This argument uses the undivided equation. The divided update encounters 0/0 there. Requiring a repeating five-step sequence separately forces alternating gaps, which removes the freedom to choose other periods but also leaves no independent fast and slow sustained streams on one common sequence.

## 2. Exact test of combining histories

Suppose the histories A and B each obey URT. Test whether their amount-weighted share C=(1−u)A+uB does as well. Here u is the fraction present in B, not a fitted interaction strength. This is a compatibility test for all fractions. Requiring a pooled history to obey the same law in addition to each individual history is an extra condition.

Expansion gives the exact defect

    Cᵢ + Cᵢ₋₁ Cᵢ₊₁ − 1 = −u(1−u)(Aᵢ₋₁−Bᵢ₋₁)(Aᵢ₊₁−Bᵢ₊₁).

For any positive amounts in both histories, disagreements two indices apart are forbidden if the combined history must obey URT. In particular, a sustained two-step stream and a sustained three-step stream violate the equation at one point in every six for every relative phase. All 594 tests across six starting phase combinations and 99 strictly interior fractions confirmed this. At equal amounts the defect is −1/4 at that point. This defect measures incompatibility. It is not an energy or a force.

**A conditional reunion theorem.** Start with a common zero at index 0. If both next gaps agree, the histories have another common zero at 2 or 3. Otherwise they begin 0101… and 0110… . Their combined history begins 0,1,u,1−u. Applying URT at index 3 forces C₄=1, and at index 4 forces C₅=0. Both binary inputs must therefore have a one at 4 and a zero at 5. Up to that common zero the gaps are necessarily (2,3) and (3,2). The histories can never differ by more than one cumulative move between these meetings. They can repeat this with new choices at every common zero.

This proves a compatibility condition without any numerical tuning. The same scalar equation on a single path does not require the individual and combined sequences to coexist. Nor does the theorem say that a meeting initiated an interaction. Prearranged noninteracting paths give the same history.

The exhaustive cyclic check enumerates all valid binary strings for each length 2 through 20. There were 178,355 ordered comparisons, including equal pairs, phase shifts and shorter periods embedded in longer ones. Of the 10,307 compatible comparisons, 9,182 were between distinct strings. Every compatible distinct pair had identical total move counts, a common zero and a maximum separation of one move after starting together. The enumeration tests the exact defect condition by bit operations and then directly checks each common-zero block.

## 3. Can we distinguish a collision from two scheduled motions?

I reran the previous transfer.py unchanged. Its log matched the original. Under that forwarding hypothesis a zero sends the amount to the next copy and a one holds it. All locations use the same share at each update. For binary shares the entire profile translates together. Two separated parts never catch up. Even initially overlapping parts add exactly, as checked in 508 tests. For fractional shares the forwarding map is also linear in amounts.

Giving each stream a separate clock allows a fast stream to catch a slow one. In 216 controls the initial separation varied from 1 to 12 copies, the clock origins took all six phase combinations, and the test amounts were (1,1), (1,7) and (7,1). The unchanged schedules advanced 30 and 20 places in the 60 updates after the first encounter. This is the independent-motion baseline. Its absence of feedback is built into the test. URT alone contains no instruction to exchange or modify either schedule at the encounter.

A more decisive counterexample uses the same measured combined shares (0,1,1/2,1/2,1) in two experiments. In each, one unit starts at position 0.

- Retain the two routes 01011 and 01101 with half a unit each. They separate by one position and reunite at position 2. The final spatial variance is zero.
- Apply the combined shares afresh at every occupied position, as in the preceding transfer code. The final amounts are 1/4, 1/2, 1/4 at positions 1, 2, 3 respectively. The final variance is 1/2.

The total amount, total passed at each step and mean position agree throughout. For arbitrary starting fractions u and 1−u the corresponding final variances are 0 and 2u(1−u). All 101 tested fractions passed. The two mechanisms differ in whether a portion retains its route after a split. Only the first imposes the binary constraint on each individual route. Yesterday's spreading result applies to the second. A combined sequence alone cannot decide between them.

## 4. What the evidence supports

There is an exact way for two different routes to separate and recover their original joint profile. The compatibility condition holds for arbitrarily unequal nonzero shares, so it sets no amount-dependent delay. Neither equation prescribes how the result of a meeting changes the next motion. An internal delay, a sharp profile, or a static response at a distance does not by itself measure inertia or mass. The absence of a mass measurement is not evidence of zero mass.

## Reproduction

Run the following commands in the extracted directory using Python 3, NumPy and Matplotlib. Keep assertions enabled. The scripts overwrite their outputs.

    python3 transfer.py
    python3 interactions.py
    python3 plot.py

replay.log records the earlier transfer run. results.log and the CSV files record the new tests. See network/README.md for the grown-network controls.

---

*From [URT_route_interactions.zip](../files/URT_route_interactions.zip), `collisions/network/README.md`.*

# Independent check of the medium in the supplied summary

I used the saved contact network from URT_replication_routes.zip. The new summary did not specify its source positions, averaging, boundary conditions or exact response operators. The following tests are independent comparisons. I did not reproduce its near-contact or regular-lattice columns. No inference about gravity, an infinite-size limit or a universal constant is made.

## Fixed lengths

The starting tetrahedron has six edges. Every later site has exactly three earlier contacts. The coordinates independently recover 3N−6 unit edges to tolerance 10⁻⁸ at every tested size. Each set of three unit vectors to the earlier neighbours is linearly independent. The smallest absolute determinant over all additions at N=32,000 was 0.131856. The reversed tie order at N=8,000 also passes.

A displacement preserving a contact length to first order must have zero relative component along that contact. Remove the rigid motion of the seed tetrahedron. The first new site then has three independent zero projections and cannot move. Induction fixes all sites. This forbids internal infinitesimal flex with fixed contacts and fixed lengths. A rigid motion of the whole assembly is still possible. For finite continuous motions, a fixed triple of noncollinear earlier neighbours permits at most two intersection points, so no site can move continuously between them with those distances fixed. A model with stretchable contacts, contact changes, or independent variables on the sites has different dynamics.

The global mean degree is 6−12/N and approaches six from below. Higher interior means can arise by counting contacts to the outer layer. counts.csv shows both counts. Such contacts do not by themselves demonstrate extra independent constraints inside a free network.

## Conditional linear-response test

Let B be the edge difference matrix. Let R take the component of each displacement difference along its contact. I used L=BᵀB for scalar response and K=RᵀR for unit linear springs. This introduces a response law. Static inversion solves for a response to an imposed load. It is not a simulation of URT amounts travelling.

Hold all sites within one relation length of the maximum seed radius fixed. Apply a unit scalar source or three separate unit vector loads at site 0. At every site 2.9 to 3.1 lengths away (25 sites), form the norm of the three-column displacement response divided by √3. Divide the mean of those norms by the mean scalar response. Also report the mean signed trace divided by three in the raw tables. For comparison the calculation was repeated with two layers held.

| N | Supplied ratio | One layer | Two layers |
|---|---:|---:|---:|
| 1,000 | 11.0 | 7.95 | 7.13 |
| 4,000 | 13.1 | 12.62 | 11.35 |
| 16,000 | 19.1 | 19.38 | 18.32 |
| 32,000 | 22.9 | 23.15 | 22.22 |

The independently measured finite-size trend is similar. The difference at small sizes matters. The test does not show that the response must diverge. The fixed shell changes as the medium grows.

## Paired response

For separate and combined sources at sites 0 and 139 (distance 2.99682), I solved the two fixed-shell systems independently. Both vector pushes used the first coordinate direction. Across all eight solves of the paired tests, the relative error between the combined field and the sum of the individual fields was below 9 × 10⁻⁹. This is expected for linear operators.

There is nevertheless a cross term in the quadratic work. With fields v₁ and v₂ from loads f₁ and f₂, half the load-field product for the combined system minus the two separate works equals f₁·v₂. In the spring control this rose from 0.02058 to 0.34002 across the tested sizes. No term maps that number back into the next URT gap. The work is defined by the added elastic model.

## Free boundary control

A free network needs balanced loads. This control uses a different observable and cannot be compared point by point to the clamped-source table. Apply equal and opposite forces along the separation between the seed and each of the same 25 receivers. For the scalar graph use a unit source and a unit sink. For each pair calculate compliance (relative displacement per unit load) divided by scalar resistance, then average the ratios.

The mean ratio at 1,000, 4,000, 16,000 and 32,000 was 77.71, 79.38, 79.73 and 79.78. The mechanical compliance of each fixed pair is unchanged by adding any later unloaded site with three independent contact directions. Solve force balance backwards from the newest site. Its three tensions vanish since there is no external load there, and the same holds down to the newest loaded site. Equivalently any parent displacements allow a unique new-site displacement which adds no first-order extension. The scalar resistance for nonadjacent points is bounded below by 1/degree(source)+1/degree(receiver) by the sum of squares of the unit currents at the two endpoints. Unit-separated points with no overlaps have bounded degree, so this free pair ratio is bounded along such extensions. This is a boundary sensitivity control, not a disproof of possible growth for the other observable.

## Replay

The coordinates are included. Run bash run.sh in this directory using NumPy and SciPy. It replaces the logs and tables. Optional grow.sh regenerates the coordinates using the prior unrestricted three-centre C++17 growth implementation. Site IDs start at zero. Reversing the last tie choice changes the generated packing. The linear solvers use numerical tolerances recorded in the scripts. Geometry, force laws, pinning, source choice and shell width in this section are explicit modelling choices, not assumptions used in the scalar proof.

---
