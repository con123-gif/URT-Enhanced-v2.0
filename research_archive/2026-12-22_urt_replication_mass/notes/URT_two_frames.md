*From [URT_two_frames.zip](../files/URT_two_frames.zip), `README.md`.*

# Two icosahedral orientations on one 24-cell

**Finding.** If the allowed rotations contain a binary icosahedral group, respect the quarter-turn symmetry specified below, and compose freely, their closure is SU(2). Eight fixed moves suffice. The finite 120-state restriction disappears. The action strength remains free. An equilibrium simulation at a specified coupling cannot predict that coupling or a particle mass.

This is an independent implementation based on the description in the conversation. I did not find the original simulation source. I used D4, the even-sum sublattice of the four-dimensional integer lattice. Its nearest neighbours form a 24-cell. The 24-cell of quaternions is an internal frame set. Identifying its symmetries with spatial ones is an additional choice.

## Exact result

The positive uniform solution of the five-step equation x + x² = 1 is x = 1/φ. This selects a coordinate of the following construction. The scalar recurrence alone does not select the gauge group.

In unit quaternions the common set T consists of eight signed coordinate units and sixteen half-coordinate sign choices. Add the even permutations of (0, ±1, ±φ, ±x)/2 for group A. Use the odd permutations instead for B. The 120-element group is the binary cover of the 60-element rotation group A5. A quarter turn (w,i,j,k) → (w,i,k,−j) preserves T and takes A to B. It fixes the identity and preserves quaternion multiplication. This is a change of orientation available inside the symmetry of the 24-cell.

exact.py uses integer arithmetic with x² = 1−x. Each group closes, their intersection has 24 elements and the 14,400 relative products a b⁻¹ give 600 distinct values. The four nearest nonidentity products together with their inverses are the eight quaternions

    q = (2+3x, ±x, ±x, ±x)/4.

Their SU(2) trace is (2+3x)/2. Its product with its algebraic conjugate is −11/4. The trace therefore cannot be an algebraic integer. A finite-order rotation has eigenvalues that are roots of unity, so its trace would be an algebraic integer. Each of these eight moves has infinite order. Its powers are dense on its rotation circle. Two nonparallel axes give two independent infinitesimal rotations and their commutator gives the third. Hence the closed subgroup is SU(2).

The generated words alone are countable. Their closure is continuous. Keeping just the union of the 120-element sets, switching orientation once globally, or alternating changes of basis that telescope does not give this result. Both orientations must be available on a link with repeated composition. The 24-cell provides the symmetry. Using it for admissible internal operations is a hypothesis.

## Why the coupling remains free

If frames live only on sites and Uij = Fi⁻¹ Fj, every closed product is identity. A random check of 10,000 such triangles agrees to floating point accuracy. Nonzero curvature requires transport that can differ from this simple comparison of site frames.

A second test chooses independent, uniformly weighted nearest mixed moves on links, with inverse transport on reversal. The mean quaternion is the real scalar m = (2+3x)/4. All 512 triangle assignments give mean half-trace m³ ≈ 0.894519. This law has no fitted strength, but disjoint link sets are independent. It supplies no long-range correlations. It is a diagnostic in a chosen frame, without a local gauge-invariance claim.

In the correlated test take the Wilson weight exp(β sum of triangle half-traces), counting each unoriented elementary triangle once. Every β preserves the same symmetries and the same allowed moves. Detailed balance uses the action difference for acceptance and cannot select β. Other actions are also possible. The two β values were taken from the supplied proposal.

For one isolated triangle the angular weight is sin²θ exp(β cos θ), and the mean of cos θ is I₂(β)/I₁(β) by integration. On D4 every link participates in eight triangles. The isolated integral does not compute the interacting average. At β = 3.51 the isolated mean is 0.618378 while the extended SU(2) run gives 0.846315. At 9.6 the corresponding pair is 0.848315 and 0.945477. All are normalised traces, not literal probabilities.

## Lattice normalisation and mass

There are 12 links and 32 triangles per site. The triangle area bivector based on roots u,v with u·v=1 is (u wedge v)/2. Summing its outer product over 192 ordered incident pairs, dividing by six for the orderings and by the primitive volume two gives twice the six-dimensional identity. Hence the tree-level coefficient is twice the hypercubic Wilson coefficient, or 1/g₀² = β/2. Leading Gaussian counting gives 3(12−1) independent quadratic variables per site up to zero modes. Thus the weak-coupling triangle mean starts at 1−33/(64β).

For illustration only, checks.txt gives the bare pure SU(2) two-loop scale exp[−1/(2 b₀ g₀²)] (b₀ g₀²)^(−b₁/(2 b₀²)). This is a scheme-dependent scale in lattice units. Converting it to a physical mass needs an observable, scale matching and a controlled extrapolation. Applying this expression to a finite subgroup at a transition is uncontrolled. The quoted correction and matching to a particle were unavailable. Freezing alone establishes no numerical floor for every mass. There are no quarks in this pure gauge model. Neither loop average measures a proton or a rest mass.

## Executed simulations

Periodic side lengths 4, 6 and 8 give 128, 648 and 2,048 sites. Each combination of size, β, algorithm and start was run for 640 sweeps. Observations every two sweeps after 240 are summarised in summary.csv. Some scrambled starts drift appreciably. Four scrambled L = 8 chains were extended to sweep 2,000 and the last 1,000 sweeps are summarised in extended.csv. Their initial 640 sweeps match the shorter files exactly. Errors are standard errors from ten block means. They do not cover finite-size effects or guarantee equilibration.

| β | Algorithm | Triangle | Eight-link loop |
|---|---|---|---|
| 3.51 | Mixed | 0.846331 ± 0.000055 | 0.486705 ± 0.000687 |
| 3.51 | Continuous | 0.846315 ± 0.000033 | 0.485455 ± 0.000551 |
| 9.6 | Mixed | 0.945519 ± 0.000018 | 0.790722 ± 0.000260 |
| 9.6 | Continuous | 0.945477 ± 0.000013 | 0.790213 ± 0.000302 |

The loop follows two steps along (1,1,0,0), two along (0,0,1,1), then returns along the opposite directions. These comparisons test local and modest-size loops. They cannot establish equivalence of all observables. In the single-group L = 8 run at β = 9.6 the aligned start accepts about 0.00000239 of proposals. The scrambled start retains defects. These are diagnostics of poor sampling or ordering. No precise transition was determined.

The single and mixed algorithms use four symmetric left-multiplication proposals per link from the 12 nearest elements of A or the eight relative moves. Each uses Metropolis acceptance. The continuous reference instead samples the exact conditional distribution using a gamma proposal for 1−cos θ. Aligned starts use identity. Scrambled starts use 60 random products or independent Haar draws for the continuous reference. The sweep count, random seeds and hits are computational choices. The mixed sampler targets a continuous Wilson measure via dense moves. Monte Carlo sweeps do not represent physical time.

## Replay

Use Python 3 with numpy and scipy, a C++17 compiler named g++, and Bash with xargs. Run from this directory. The scripts replace the local run outputs.

    python3 exact.py
    bash run.sh
    bash extend.sh
    python3 audit.py

The original runs used the seeds in the scripts. Different standard libraries can give different random streams. The CSVs include all recorded observations. The binary is built locally.

## Background reading

- [24-cell and 600-cell coordinates, sections 2.3 and 2.4](https://arxiv.org/pdf/1302.4664)
- [Digitising SU(2) Gauge Fields and the Freezing Transition](https://arxiv.org/abs/2201.09625)
- [Improved thermodynamics of SU(2) gauge theory, lattice scaling](https://doi.org/10.1140/epjc/s10052-017-5392-6)

---
