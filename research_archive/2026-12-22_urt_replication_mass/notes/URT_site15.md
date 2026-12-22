*From [URT_site15.zip](../files/URT_site15.zip), `README.md`.*

# Fourteen to fifteen sites

## Result for the original scalar equation

Write six consecutive values at a site as a,b,c,d,e,f. For r_b = b+ac−1 and likewise at the other three centres, direct expansion gives

    abcde − bcdef = be(d r_b − r_c + r_d − c r_e).

Every exact history keeps its five-value product, even through zeros. Thus, if an existing site's history continues to obey the same scalar rule, it cannot donate any of this invariant to a new site. A conserved sum of these products would require zero contribution from the new site. The same argument for the common nonnegative excitation α⁵ minus the product requires zero new excitation. Neither sum is declared physical energy by URT.

The uniform history α=(√5−1)/2 works at every size and on every triple. The regular two-value update F(x,y)=(y,(1−y)/x) returns to its starting point after five steps. exact.py checks the full 30 by 30 Jacobian of 15 regular copies. It is the identity after five steps. A time-independent, single-valued position reconstructed from these states has no five-step drift. A free object of finite inertial mass m with momentum p would give a position response 5/m to a small change of p after five equal ticks at fixed initial position. That response cannot be obtained from the fixed regular copies alone. This is a conditional incompatibility, not a value of m. If positions or routes themselves evolve independently they require dynamics beyond this argument. At singular shares the scalar rule may branch, without selecting a unique continuation.

None of these facts identifies a spin, contact growth law, transfer of physical energy, or rest mass. No new variables were supplied as a way of completing the original rule.

## What changes in the previously saved model

The following separate diagnostic uses the same saved graph growth, spin equations, prior quarter-tilt state and energy convention as URT_conservative_transfer.zip. It tests the earlier claim about a special transition at 15. It does not derive those ingredients from the scalar equation. Vertices are numbered from zero.

At 14 sites the only two vertices with exactly three contacts are 11 and 13. This is the only possible location of the previous intact two-site pattern at its original energy. Its placement is a conditional initial state, not a demonstrated arrival from site 13. The two contact lists are disjoint, {0,4,7} and {9,10,12}. The earlier exact confinement argument needed identical contact lists. Counting contacts alone missed that distinction.

For opposite visible transverse tilts ±a along x, the visible spin gradient at a quiet neighbour receives a transverse contribution ∓a/2. All initial scalar triple products vanish. The on-site terms there are axial. Crossing with the aligned visible spin gives transverse velocities ∓a/2 along y. Thus six neighbours respond immediately, with speed 0.125 for the earlier a=1/4. The squared transverse tilt of each starts as a²t²/4. The two-site pattern changes shape already at size 14 with no redistribution rule. This spreading is not a rigid translation.

dynamics.py integrates the unchanged 14-site equations to model time 64, starting with that unique intact placement. The tighter run conserves excess energy to a relative range of about 1.2 × 10⁻¹² and axial charge to about 2.4 × 10⁻¹³. All 14 visible sites respond. Using half of each bond and a third of each triangle at each endpoint, the original two sites carry about 76.79% of the initial energy and reach a minimum near 7.14%. That is a finite-time observation. No fifteenth site was forced into this trajectory.

## Exact cost of the next contact

The new site touches 11, 12 and 13. Let m be its new visible unit vector, and S the sum of those three old visible spins. If old states are unchanged, the added contact energy is (3−m·S)/2, bounded below by (3−|S|)/2. All new triangle and site terms are nonnegative relative to the aligned reference. The site term vanishes only for visible +z and hidden −z. Consequently a zero-cost addition requires all three old visible contact spins already at +z. This condition is also sufficient with the new site aligned.

For the previous intact pair, S=(1+2√(1−a²))e_z. The lower bound is attained and equals 1−√(1−a²). At a=1/4 this costs exactly 1−√15/4, about 0.03175416 on top of the initial 0.20524892. This minimum also preserves axial charge. In the waiting test the smallest contact-only lower bound found was 0.00230734. The minimum cost just for the bonds of an aligned addition was 0.00627169. Sampling every 0.01 followed by local minimisation detects no free instant. This does not exclude an isolated zero at another time. The exported CSVs are decimated to every eighth sample.

A gradual monotone switch-on of these positive interactions would also require work. For a Hamiltonian H_old + H_site + g(t)V with V the added bonds and triangles, dH/dt = g'(t)V. During a smooth ramp with g' positive on an interval, zero work requires every new bond to have zero difference throughout that interval. With the new site initially at zero excess energy, this would leave it aligned and all three neighbours aligned. The old motion would then be unaffected there. The unmodified finite spin equations are analytic, so those neighbours would have to be aligned throughout the original trajectory, contradicting the launch. This argument covers the stated class of ramps, not models with extra degrees of freedom that supply work.

## Exact small-vibration test at 15 sites

This test treats all initial directions, independent of timing or a guessed replacement pattern. For each vertex i in the saved 14- and 15-site contact graphs, exact.py forms the integer matrix

    [e_i, L e_i, ..., L^(N−1) e_i]

with L the contact Laplacian. All determinants are nonzero. Full rank is verified in integer arithmetic. In particular, no contact eigenvector can have a zero at any site, since such a vector would be orthogonal to every column.

For the spin model about alignment, write u and v for the complex transverse visible and hidden perturbations. With r=1+η and b=1+η tanh(r)/r the linear dynamics are

    u' = i[(L/2 + bI)u + v]
    v' = i[−u − rv].

The triangle gradients have no linear terms about this background. If both spins at i remain quiet, the first equation forces (Lu)_i=0. The second gives (Lv)'_i=−ir(Lv)_i. More directly, the two coupled equations split in the orthonormal eigenbasis of L. Each eigenvalue λ gives two signed frequencies solving (ω−b−λ/2)(ω+r)+1=0. The roots are distinct since b+λ/2+r>2. No root equals −r and a root fixes λ uniquely. Full rank implies distinct Laplacian eigenvalues. Thus every frequency is distinct, every normal mode has nonzero visible amplitude at i, and independence of the exponentials excludes cancellation at that site throughout a time interval. This applies to every i. It still allows approximate localisation with small tails.

There is a local nonlinear consequence. On the unit spheres near alignment use transverse components as coordinates. The visible output at i and its first 2N−1 time derivatives have an invertible real Jacobian at alignment by the same distinct-frequency Vandermonde test. The inverse function theorem therefore excludes any sufficiently small nonzero initial state with that site identically silent. This does not specify the radius of the neighbourhood and is not a global stability proof.

## Is the number 15 inevitable?

The recorded code chooses candidates by most contacts, then smallest distance to the seed, then index. With that final ordering fixed it reproduces the recorded obstacle. orders.py checks the significance of the index convention by allowing all ties before that last choice. It uses the saved numerical geometry tolerances, ignoring duplicates up to congruence about the seed and retaining multiplicities. The results are counts, not probabilities. Of 3,068,712 ordered paths at 15 sites, 668,256 leave just one degree-three vertex, and the others leave two or more. Candidate enumeration is numerical. These counts do not describe an ensemble selected by the scalar rule.

A direct counterexample in exact.py keeps the same first 12 sites, then uses contacts (0,5,9), (10,11,12), (8,11,12). The first of those choices is among five equal placements before the index rule. Both succeeding choices are unique under the first two criteria. The resulting 15-site graph has two degree-three sites, 13 and 14. Equal energy for an intact placement still does not imply that the pair remains dynamically confined.

## Replay

Use Python 3 with NumPy, SciPy and SymPy on Linux. Run `python3 exact.py` for the scalar and matrix certificates and immediate cost. Run `python3 verify.py` for the supplied data checks. Run `sh replay.sh` for the complete calculation. The graph, preparation and spin files are copied from the user's previous calculation. The new files are candidates.py, orders.py, dynamics.py, exact.py, verify.py and the replay script. No network calls or external data are required.

---
