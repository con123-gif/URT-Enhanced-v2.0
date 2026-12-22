*From [URT_inherited_memory.zip](../files/URT_inherited_memory.zip), `README.md`.*

# What changes if a return remembers the previous rotation?

The five single-step distributions are identical across the tests. The change is whether a neighbouring step can use the inverse of a stored rotation. The previous ceiling of 0.896546 assumed independent steps. The simulations with memory exceed that ceiling. Traversing the same memory in a different order changes the outcome.

## Model choices

The original share equation fixes r = (√5−1)/2 for a uniform cycle. Each fresh step has the earlier distribution K₁(t) = (√5−2t)⁻³ relative to uniform SU(2), where t is the real component of the unit quaternion, equal to its half-trace. It is obtained by applying F(z) = (r+z)/(1+rz) to a uniform quaternion z. This is the earlier wave representation, not an implication of the scalar recurrence alone.

I introduced a specific memory hypothesis. Cover a ring of five labelled sites with single steps and nonoverlapping nearest-neighbour pairs. Give each single step weight r and each pair weight 1−r. Because 1−r = r², every cover has weight r⁵. Normalising over closed covers gives one fully independent cover, five with one pair and five with two pairs, all equally probable. These are weights on covers of a labelled ring, not a rule for stopping an open chain.

For each pair give one site a fresh rotation A and its clockwise partner A⁻¹. Other sites use independent fresh rotations. Inversion leaves K₁ invariant. Thus each site still has precisely the original marginal law. Pairing and inverse memory are additional choices. The model introduces no fitted probability or alignment coefficient. The network uses one copy of the resulting product density per elementary triangle against uniform link measure. This applies the prior lattice convention and averages the possible histories locally.

## Why order matters

In ordinary order each adjacent pair cancels. In star order (1, 3, 5, 2, 4), two disjoint pairs always alternate when the unmatched site is deleted. The four paired factors leave A B A⁻¹ B⁻¹ up to conventions. This is the commutator. A single isolated pair interspersed with independent steps can be removed in distribution by conjugating the steps between the pair. The unmatched factor in the two-pair case can likewise be moved to the end in distribution. These statements use invariance under rotations of the axis. A pair crossing the starting point can be handled by cyclic invariance of the trace.

Let Kₙ denote the product density of n independent fresh rotations. Kc is the product density of the commutator and one independent rotation. The two local laws are

    ordinary = (K₅ + 5 K₃ + 5 K₁)/11
    star     = (K₅ + 5 K₃ + 5 Kc)/11.

For a control treating all 120 permutations equally, the two-pair term is (2 K₁ + Kc)/3. controls.py enumerates this. This mixes probability densities before running the lattice. There is no interpolation of measured lattice outputs.

The real component of the commutator is 1−2 sin²α sin²β (1−u²), with α, β quaternion angles and u the dot product of their independent uniform axes. It equals one for commuting rotations. Using the isolated ordinary rotation moment r gives E[sin²α] = 3(1−r)/4. Since E[u²] = 1/3, the exact mean half-trace of the commutator is 1−3(1−r)²/4. Multiplication by the unmatched step multiplies this by (1+r)/2. This is 0.72049150 versus 0.80901699 for the adjacent case.

## Numerical checks

kernels.py integrates the commutator characters, multiplies the moments by the fresh-step moments and reconstructs the density. validate.py checks a finer quadrature and directly draws 400,000 five-site histories. The initial and refined densities agree to within 3 × 10⁻¹² relative on the verification grid. Independently sampled powers 1 to 6 pass the stated check in validation.csv. The lattice implementation uses linear interpolation over 65,536 equal subintervals. Only the labelled Wilson comparison uses β = 9.6 in the physical weight.

The main results use local/ on periodic D4 lattices of sides 6 and 8 with 648 and 2,048 sites. Each run uses 2,000 sweeps, three local proposals per link, and a rotation of the earlier golden angle magnitude with a uniform independent axis. The symmetric proposal is corrected by Metropolis acceptance. Both aligned and scrambled starts were used. Samples every fifth sweep after sweep 1,000 enter results.csv. Block errors use ten blocks. The two estimates labelled beta are Wilson consistency diagnostics described in the prior archive. They are not two physical parameters. The four- and eight-link loops use square paths of side one and two links, respectively.

The preliminary runs under data/ use a different, independence-proposal Metropolis sampler. Its proposal coefficients 8 and 12 are removed by the explicit acceptance ratio. It has poor mixing from scrambled starts in the ordinary model. At side 8 its scrambled-start triangle mean of about 0.944 disagreed with its aligned-start value of about 0.963. This is why the comparison uses local moves with both starts. Do not pool the preliminary chains with the main runs. The independent reference in independent_baseline.csv is the earlier, higher-statistics five-step run. Full prior sources and traces are included in previous/.

## Interpretation

The extra memory assumption makes strong alignment possible. Neither the ordinary nor the star sequence is selected by this calculation. Matching a single triangle average would not suffice for the physical coupling or mass. For example every isolated five-site product in this pairing model contains at least one independent unmatched rotation. Its mean half-trace is at most (1+r)/2 = 0.809017, since integrating out that rotation multiplies the remaining mean by (1+r)/2. The isolated Wilson weight at 9.6 has mean 0.848315. No reweighting of these coverings by order alone gives that exact local weight. This bound on an isolated density differs from an interacting lattice mean.

## Reproduction

Use Bash, xargs, a C++17 compiler, Python 3, NumPy and SciPy. From this directory run the following commands in order. They replace the local run files. The included CSVs and logs can also be read without running any code.

    bash run.sh
    bash controls.sh
    bash local.sh
    OPENBLAS_NUM_THREADS=1 python3 validate.py
    python3 report.py

The first two scripts build the density tables and preliminary samplers. The third executes all 16 local chains. Filenames label side length, model, start (0 aligned, 1 scrambled) and, for preliminary runs, proposal coefficient. Random streams may differ across C++ standard libraries. Statistical errors do not include finite-volume or sampler systematics.

---
