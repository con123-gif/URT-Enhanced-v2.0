*From Cathedral_pair_test.zip · [001](../parts/Cathedral_pair_test.zip.001) [002](../parts/Cathedral_pair_test.zip.002), `README.md`.*

# What holds when two opposite disturbances meet?

The same five-solid dynamics that reproduced the nine reversals of pulse 0 gives a different result for the three pairs (0,7), (1,5) and (2,4). Their **differences** have an invariant spatial distribution of local spring currents. All signs can change at once. Their **sums** are silent in that observable. The pattern requires particular initial symmetry. The calculations do not establish attraction, two separate bound objects, spin or physical mass.

![Opposite views of the dodecahedron and first 16 periods](../files/Cathedral_pairs.png)

## Conditions

The supplied Cathedral_rotation_replay.zip provides the engine, its unit-inertia time comparator, shared coordinates, entropy, nonlinear gains and ten projected pulses. No model parameter was adjusted. Those inputs, the projection of a copying error into a displacement, and our choice to add or subtract two pulses do not follow uniquely from the scalar equation y + xz = 1. All velocities and history amplitudes start at zero. Displacing the geometry supplies initial potential energy.

The two unit pulses in each pair have inner product 1/3. Each combined launch was normalised to length one to give equal bare harmonic energy. The full initial energies differ slightly (1.000000084 for sums, 1.000451503 for differences). Negating either pulse alone leaves its spring currents unchanged by sign symmetry. The relative sign of two simultaneous pulses changes their dynamics.

## Why there are exactly three groups of four

Write S and A for the normalised sums and differences. The five stiffness-two patterns split into the two-dimensional span of the three sums (they add to zero) and the three orthogonal differences. The active vertex motion on the dodecahedron lies in these five directions plus the three coordinate columns T of the centred solid. The latter are normalised dipole patterns. These eight directions exhaust the dodecahedral projection of the interacting space. This statement applies to the paired releases. Other initial conditions may contain independently moving components.

A half-turn around any coordinate axis permutes the vertices of every solid. It permutes the twenty history source faces as well. The linear stiffness, portal and both quartet projectors respect these permutations. Squaring a field commutes with permutation. The feedback weights use invariant norms. There is also an independent sign symmetry that negates geometry and leaves histories unchanged.

Each S is unchanged under all three half-turns. Its dodecahedral motion therefore stays in the two-dimensional sum space. Every pair of basis vectors in this space has zero antisymmetric face product. All its face currents vanish.

Each A transforms in the same way as one dipole T, respectively y, z and x. For a half-turn that changes its sign, combine the half-turn with the geometry sign symmetry. This fixes the initial state, and uniqueness keeps it fixed under the combined operation. The only allowed dodecahedral motion is therefore

    x(t) = a(t) A + b(t) T.

Let L(x,v) sum half the oriented products x_i v_j − x_j v_i around each face. This is the spring part of the local power circulation. Antisymmetry now gives

    L(x,dx/dt) = (a db/dt − b da/dt) L(A,T).

There is only one time-dependent multiplier. The pulse difference by itself cannot circulate. Coupling to the dipole permits the observed signal. All three half-turns leave the current pattern invariant, so the vector obtained by weighting the currents with outward normals must vanish. The sum of the twelve scalar face currents vanishes for every state by edge cancellation, which is a weaker identity.

To check the ratios, drop common normalisations, take the integer difference of the two pulse12 rows and use the raw coordinate column. Every coordinate is an integer combination of 1 and φ since 1/φ = φ − 1. Twice the oriented product gives exactly four copies each of 8, 8φ and −8(1+φ), up to a common sign. See verify.py and verify.log. The golden ratio is already present in the dodecahedron. The result fixes the spatial ratios for these launches. It does not derive φ from scalar copying alone. The symmetry argument uses the ideal model, with matrix identities checked numerically in symmetry.py. No interval certification is claimed.

## What was measured

* The six signed launches ran 65,536 reference periods of 2π/√2 at 64 integration steps per period. Both signs of (0,7) were repeated at 128 steps. Sums peaked below 3.1 × 10⁻¹⁴ in twelve-face norm. Differences peaked near 0.01191, with net vector norm below 8 × 10⁻¹³. Sampled face patterns had relative residual below 5 × 10⁻¹¹ against the single predicted shape. The higher-resolution difference run had sampled energy range 6.13 × 10⁻¹¹. The signed pattern first reversed between 2.35156 and 2.35938 periods. It continued oscillating. With history coordinates held at zero but the geometry nonlinearity retained, the difference still reached 0.01235.
* Every fourth period was saved for long plots, with separate 128-period means using eight samples per period. The 225 sign changes in coarse averages in trials.log are not a count of instantaneous reversals. Ignore sign counts on roundoff-level sums. The nine earlier reversals of single pulse 0 use the y component averaged as in the original report, not the early face projection.
* A relative imbalance of 1/64 in the difference pair gave a peak net norm of 0.00781 over 65,536 periods. With imbalance 1/4096 the peak was 0.0001211. Four additional random perpendicular perturbations of length 1/64 in the five low modes also broke exact cancellation. Both resolutions are in robust.csv. Small changes produced small responses in the tested cases. This is not a proof of instability or perpetual stability.
* A short direct integration of all 254 real coordinates checks three cases against the reduced evolution. Real initial data remain real. All 190 geometry and 64 history coordinates are accounted for. The interacting space has 28 geometry and eight history directions. The orthogonal complement is unforced and harmonic or free. Random launches include its exact linear evolution. The largest combined position and velocity difference over 16 periods was below 1.3 × 10⁻⁷. The separate gauge and E8 constructions have no shared time equation here.

## Can an unstructured release find this state?

We drew 32 real Gaussian directions across all 190 geometry coordinates with seed 20261221, normalised each to displacement 1/4, and evolved 16,384 periods. These repeat the earlier formation directions with the spring diagnostic and a distinct integrator. There were 64 and 128 steps per period with both quartets and a control at 64 with histories frozen. Samples were taken four times per period. All choices of duration, sampling, launch and diagnostics are test choices.

For each difference A we measured its harmonic energy divided by the harmonic energy of the five low modes, then averaged the fraction in nonoverlapping 128-period blocks. A pure difference state requires 100% in its matching direction whenever the low energy is nonzero. This is a necessary condition only. At 128 steps, the best block of all trials was 92.76% in trial 17, already 92.95% aligned at launch. That trial ended at 55.65% for its best direction. Across all trials the last-block maximum was 65.88% (64.92% at coarser resolution). The entire five-mode space held at most 3.08% of total initial energy at any sample. No substantial capture occurred. Later trajectories are resolution sensitive, so the final percentages describe these calculations only.

In 17 of 32 runs, the five-mode circularity reached 0.99 at least once (18 with histories frozen). This diagnostic is twice the area spanned by √2 times low displacement and low velocity divided by the sum of their squared lengths. It measures motion in a modal plane. A pure paired difference has only one low direction and zero low circularity. These are distinct phenomena.

The paired energy decreases continuously with displacement. At 1, 1/4, 1/16 and 1/64 the initial energies were about 1.00045, 0.06250, 0.003906 and 0.000244. The same geometry permits arbitrarily weak signals. No isolated minimum nonzero energy or response to translation has been derived.

## Replay

Run sh replay.sh from this folder on Linux with Python 3, NumPy, SciPy, mpmath, Matplotlib and g++ with C++17. Use a machine that supports fork and shared libraries. Long runs can differ slightly across systems. The supplied source dependencies are unchanged. Run the new scripts through replay.sh, since unrelated standalone entry points in the original dependencies may expect other files from the original archive.

The paired NPZ files store face averages, every fourth period, energy samples, history maxima, peaks, launches and sparse state snapshots. The final digit is 0 for full and 1 for frozen histories. random_blocks.npz follows random.csv row order. Its last dimension contains twelve mean currents, three pair shares, mean circularity and mean low energy fraction. first16.csv uses 128 samples per period. Logs and CSV files record the numerical checks.

---
