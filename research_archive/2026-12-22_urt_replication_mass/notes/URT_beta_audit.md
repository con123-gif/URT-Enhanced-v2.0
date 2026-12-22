*From [URT_beta_audit.zip](../files/URT_beta_audit.zip), `README.md`.*

# Does replication select a Wilson coupling?

**Result.** The eight golden moves fix a possible set of changes. They leave the statistical price of a mismatch unspecified. The preceding return model supplies a particular price, but its measured distribution is incompatible with a single Wilson coefficient at the link scale. The hierarchy of particle masses has not been derived.

This archive includes the two preceding archives under previous/. The new tests can run without unpacking those. The earlier archives include the growth networks and proofs. All code and outputs are local. No connection to a repository is needed.

## The missing relation

On even-sum D4 sites put a unit quaternion U on each edge, using its inverse in reverse. Let P be the real part of the ordered product around a triangle, equivalently half its SU(2) trace. The Wilson probability density relative to uniform link measures is proportional to exp(β sum P), one term for each unoriented triangle.

Suppose the four golden changes and their inverses can be applied equally often as proposals. Their angle is determined by the geometry. For a move with change Δ in the sum of triangle values, accept with probability min(1, exp(b Δ)). The forward and backward transition rates then have ratio exp(b Δ). This satisfies detailed balance for **each** real b, with exactly the same geometry, share sequence, possible products and proposal symmetries. Restricting to positive b still leaves infinitely many choices. This constructs a family of counterexamples to unique selection. If every independent proposal is accepted, the uniform distribution is stationary. If copying means only frame comparison Uij = Fi⁻¹ Fj, every loop telescopes instead.

For a microscopic law to yield a reversible Wilson update it must explain the ratio of forward and reverse probabilities. The ratio must be exp(β Δ) after symmetric proposals. With asymmetric proposals their probabilities must be included. Position replication does not specify these probabilities. A Monte Carlo proposal angle alone does not encode a temperature or coupling.

## Direct inverse measurement

At a link let S be the quaternion sum of the eight alternative two-edge paths from its start to its end. The local sum of triangle values is T = U·S in four real components. Write A = |S|²−T². On the unit three-sphere, the tangential gradient of T is S−TU, its squared norm is A, and the Laplacian of T is −3T. Also grad A = −2T grad T.

In the conditional Wilson distribution the density of U is proportional to exp(β T). Integrating the divergence of exp(β T) grad T, and then of exp(β T) A grad T, over the closed sphere gives

    β₁ = 3 ⟨T⟩ / ⟨A⟩
    β₂ = 5 ⟨T A⟩ / ⟨A²⟩.

Both must equal the same β. These are two consistency conditions on the same data, so their errors are correlated. They apply to a continuous equilibrium distribution. Agreement alone is not sufficient to prove a Wilson law. For the finite 216-state control the sphere derivation does not apply. No coupling is inferred there.

The baseline at β = 9.6 gave 9.59966 and 9.59957 from pooled ratios. Controls at 10.2, 10.5, 10.8 and 11.1 are in conditional.csv. The return model used the previous local weight [(1−r²)/(1−2rP+r²)]³ with r = (√5−1)/2 on every triangle, with no Wilson coefficient. Across four L = 6 chains its first estimate ranged from 18.615 to 18.678 and the second from 17.828 to 17.885. Their within-chain difference of 0.779 to 0.812 is large against estimated block errors of 0.008 to 0.012. These are diagnostics of the failure of a one-coefficient description. They are not two physical couplings.

The local difference can also be seen algebraically. At perfectly aligned surroundings the conditional log density is −24 log(1−2rU₀+r²) plus a constant. For a Wilson law it would be 8β U₀ plus a constant, linear in the real part U₀. The two shapes cannot agree on an interval.

## Full finite union

The 216 rotations are equally weighted in the base measure. Each update samples any of the 216 values from its exact conditional probabilities. In an otherwise aligned environment the probability of leaving identity is

    1 − 1 / sum_q exp[8β (q₀−1)].

At 9.6 this gives 0.0000102375 for that one update. A chain can subsequently contain neighbouring defects. On L = 6 the aligned-start change rate in the second half was 0.00002443. From a scrambled start it was 0.1090 and the triangle mean was 0.99021. These chains remain start-dependent. The 216-point union is not closed under multiplication. The eight-move process permits products outside it. At finite word length the reachable set from identity is finite, all words together give a countable set and its closure is SU(2). Neither slow sampling nor strong alignment establishes a quantitative bound on a physical mass.

## Could a single mixed step define a copy?

This is a separate, optional hypothesis. Suppose a parent and a copy are independent draws in the same fixed environment, and their mean relative half-trace must equal the value m = (2+3r)/4 of a nearest mixed move. In a Wilson ensemble the conditional means point along S with magnitude I₂(β|S|)/I₁(β|S|). This follows by differentiating the uniform-sphere angular integral of exp(z cos θ) sin²θ, proportional to I₁(z)/z. The mean relative half-trace is the square of that magnitude. Its increase with z follows from the positive variance of cos θ. Because |S| ≤ 8, at 9.6 this is at most 0.9614453, below m = 0.9635255. Under this hypothesis β must be at least 10.15479.

The measured mean for the control at 9.6 is 0.960063. Interpolating the trial grid to match the mean alone gives about 10.49. Matching the normalised ordinary-rotation trace (4m²−1)/3 instead gives 10.36. No finite β can reproduce the entire fixed-angle distribution since its conditional spread is nonzero. These interpolations are diagnostic matches, not predictions. An ordinary parent-child update need not be independent and the nearest angle need not describe a physical step.

## Longer loops

On L = 8, triangles and squares of side 1, 2, 3 and 4 links were averaged over all sites and three coordinate permutations. Mean values averaged across two starts are shown below.

| Loop | Wilson 9.6 | Return model |
|---|---:|---:|
| Triangle, 3 links | 0.94556 | 0.97215 |
| Square, 8 links | 0.79062 | 0.88899 |
| Triangle, 12 links | 0.70685 | 0.84034 |
| Square, 16 links | 0.59636 | 0.77319 |

The discrepancy persists on these finite paths at equal lattice spacing. No renormalised coupling, continuum extrapolation or physical particle mass follows from these small volumes. The choice of β = 9.6 as a comparison comes from the supplied assessment. It is not independently calibrated to a mass here.

## Rerun

Use Bash with xargs, a C++17 compiler named g++, Python 3, NumPy and SciPy. Commands run in this directory and overwrite output CSV files.

    bash run.sh
    bash replay.sh
    python3 infer.py
    bash longer.sh
    python3 profiles.py
    python3 read_links.py --test

The finite runs use 2,500 sweeps at L = 4 and 1,200 at L = 6. Wilson controls use 1,200 sweeps at L = 6. audit.cpp samples conditional statistics before each single-link replacement. measure.cpp replays the prior eight return runs for 1,600 sweeps each and measures the identities after whole sweeps. The original six columns of every replay matched the archived trajectories in this environment. The aggregate statistics use the final half, observed every second sweep. Errors are delete-one-block jackknife estimates using ten time blocks. They do not include all possible equilibration and finite-size errors. Filenames ending in 0 and 1 indicate aligned and scrambled starts. The conditional transition tests use adjacent pre- and post-update links in the continuous heat bath. The longer-loop simulations are separate L = 8 runs for 1,400 and 2,200 sweeps with every tenth sweep observed. profiles.csv gives ten-block errors and early and late comparisons. Fixed seeds reproduce runs on the same numerical platform. Sweeps count computational work, not physical time.

To assess independently generated frames, use python3 read_links.py samples.npz. Its header documents the required arrays. The check uses the graph's triangles and needs no β input. Self-tests check gauge invariance, edge reversal and pure site frames.

Background on finite-group freezing is available in [Hartung et al.](https://arxiv.org/abs/2201.09625). The finite-union data above are from the included code.

---
