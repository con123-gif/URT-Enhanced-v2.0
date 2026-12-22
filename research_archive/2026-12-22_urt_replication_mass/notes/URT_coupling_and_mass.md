*From [URT_coupling_and_mass.zip](../files/URT_coupling_and_mass.zip), `README.md`.*

# What fixes the coupling and the mass?

**Finding.** An isolated coherent return gives the same golden share back in the ordinary rotation representation under a specified input distribution. This gives a candidate interaction with no fitted number. It does not determine a Wilson coupling. The candidate fails to reproduce the isolated share on a four-dimensional lattice of overlapping triangles. Perfect five-edge closure has a separate exact consequence. It removes local rotation around every triangle on D4.

## What was assumed

The scalar recurrence x_i + x_(i−1) x_(i+1) = 1 fixes the positive uniform share r = (√5−1)/2. The placement rules fix contact distances, exclusion and choice of new sites by contact count. Assigning all links the identity is consistent with both. So is attaching the same scalar sequence to a lattice equipped with a separate rotation law. The two rules contain no equation equating a share with a probability on rotations or imposing a choice of statistical weight.

The following tests use the previously studied three-channel lossless representation. The statistical test adds a uniformly distributed SU(2) input for the relative return, takes the output distribution as an elementary loop weight and multiplies weights over triangles once each. The closure test instead imposes identity transport around all simple five-edge loops. These are explicitly different extensions. None of the measurements used the target hierarchy to choose a coefficient.

## 1. Two orientations and the five-step rotation

Let c = √(1−x), s = √x. The previous return model uses the following rotation on the three channels.

    U(x) = [[0,c,s],[1,0,0],[0,s,−c]]

For the uniform share c = x = r. The rotation has order five. Its unit quaternion is q = (r,a,a,r)/2 where a = √(1+r). Explicit substitution gives U(r). Keep only this operation and its powers. The result is a five-element group. Copying the scalar rule alone does not force a second orientation.

There is a shorter way to obtain continuous rotations if the three channel roles can be cycled and operations freely composed. Cycle the imaginary components of q to get q′ = (r,r,a,a)/2. The SU(2) trace of q q′⁻¹ is 1 + √r. The algebraic conjugate r → −(1+r) gives a nonreal conjugate of this trace. A finite-order SU(2) element has trace ζ + ζ⁻¹ for a root of unity ζ, with only real conjugates. Thus q q′⁻¹ has infinite order and its powers are dense on a circle. Its axis is not parallel to its cyclic image. The first and third vector components differ by r(a−r)/2, and a three-cycle has no real eigenvalue other than 1. Two such circles generate all three infinitesimal rotation directions, so the closure of the generated group is SU(2).

This conditional construction does not use a second 600-cell. Channel roles in U distinguish the common vertex and the delayed return, so a cyclic relabelling as an additional physical operation needs justification. The earlier two 600-cell construction also needs access to both orientations on a link. Neither follows from position replication.

## 2. Exact local feedback

Starting in channel one, the first-return amplitudes of U are c at length two, then s², −c s², c² s² and so on. Strip the shortest common delay of two steps. For a unit quaternion z assigned to a relative delay, sum all the remaining terms.

    F(z) = c + (1−c²) z/(1+c z) = (c+z)/(1+c z).

The numerator and denominator commute and have equal norm. This map preserves unit norm. It does not generate energy. For an eigenangle θ its output angle θ′ satisfies tan(θ′/2) = [(1−c)/(1+c)] tan(θ/2). At c = r this multiplier equals r³. Repeating the same map produces r^(3N) after N passes. The map has no built-in finite stopping count.

Assume z is uniform under Haar measure on SU(2), whose unit quaternions form a three-sphere. In polar coordinates the probability density of θ is 2 sin²θ/π. Changing variables to θ′ gives the output density with respect to Haar measure, with t = cos θ′.

    K_c(t) = [(1−c²)/(1−2ct+c²)]³.

The spherical distribution is a known Möbius transform of a uniform law. See [Kato and McCullagh](https://arxiv.org/abs/1510.07679). The connection tested here is its derivation from the specified return series.

The normalised average of the (n+1)-dimensional rotation character is exactly

    λ_n = c^n [1 + n(1−c²)/2].

For a direct proof write χ_n(t) = sin((n+1)θ′)/sin θ′. Summing the geometric series gives Σ χ_n c^n = 1/(1−2ct+c²). Differentiating c times this sum with respect to c gives P = Σ (n+1)χ_n c^n = (1−c²)/(1−2ct+c²)². The algebraic identity K_c = P + c(1−c²) ∂P/∂c / 2 gives the answer by orthogonality of the sine functions. analyze.py independently integrates the transformed input for 105 cases.

For the ordinary three-dimensional rotation, λ₂ = c²(2−c²) = 1−x². Demanding that the average rotation, defined as one third of the trace, return the original share x gives precisely x+x² = 1. At r, λ₁ = φ/2 and λ₂ = r. The local self-consistency equation therefore reproduces the uniform five-step equation. This is not proof of dynamic attraction. The derivative of 1−x² at r has magnitude 2r > 1.

The result depends on the relative delay convention. Treating the absolute delay as a physical rotation instead gives z² F(z). The square of this quantity has only positive Fourier powers of order four or higher, whose real parts all integrate to zero with sin²θ. Its average three-dimensional normalised trace is then 1/3. This gives an explicit alternative for the same lossless return amplitudes.

## 3. Why this is not a Wilson β

A Wilson weight has log density constant + βt. The logarithmic derivative of K_c is 6c/(1−2ct+c²), which varies with t. At c = r the local slope at t = 1 is 25.416408. Matching an isolated Wilson average to λ₁ gives β = 7.551628. Matching λ₂ gives β = 8.731682. The latter two follow by integrating exp(β cos θ) against the normalised characters, which gives I_(n+1)(β)/I₁(β). These are three distinct comparisons, with no unique Wilson strength.

At any finite β a Wilson density is strictly positive. It cannot impose exact identity on all five-link loops. Conversely any β is compatible with the scalar and placement rules in the absence of a coupling between them. Symmetry alone provides no normalisation.

## 4. Connected D4 test and mass

We use the even-sum integer lattice with periodic even side length L. Its nearest neighbour directions form the 24-cell. There are L⁴/2 sites and 32 triangles per site. Put a unit quaternion on each link and its inverse on the reversed link. The probability density relative to independent Haar links is proportional to the product over elementary triangles of K_r evaluated at half their SU(2) trace. Since a link belongs to eight triangles, the Metropolis probability uses all eight affected factors. No Wilson β is used. Mixed proposals use the previous eight relative rotations. The control uses the same angle with uniform random axes. Both proposal distributions are inversion symmetric.

The eight chains cover L = 4, 6, both proposals and aligned or scrambled starts. Each used 1,600 sweeps with four proposals per link per sweep. The last 800 sweeps sampled every second sweep were divided into ten blocks. summary.csv reports means, delete-one-block jackknife errors, and two halves. All eight average three-dimensional normalised traces lie between 0.9273 and 0.9277, far from the isolated 0.6180. These finite runs test a chosen extension and do not prove infinite-volume convergence.

For a scalar probe, average one minus the half-trace on triangles contained within each constant fourth-coordinate slice. Subtract the ensemble mean and measure the covariance between slices, averaged over periodic translations. No Monte Carlo sweep is identified with physical time. The last columns of summary.csv give covariance ratios. The four L = 6 nearest-slice ratios range from −0.0302 to 0.0233 and each is within two estimated standard errors of zero. There is no reliable multi-separation mass fit. The operator, volume and statistics could miss a light mode.

Independent steps on a one-dimensional chain would have dimensionless decay rates −log λ₁ = 0.211935 and −log λ₂ = 0.481212. Those rates are not four-dimensional masses. analysis.log includes a deliberately formal insertion of the local slope into the bare two-loop pure-gauge scale formula. It assumes the previous tree-level D4 normalisation 1/g₀² = β/2. The output is neither a measured mass nor an action-matched scale. See the [lattice scaling discussion](https://doi.org/10.1017/9781009402705.006). Resolving a mass ratio of order 10⁻¹⁹ by direct spatial decay would involve correlation lengths of order 10¹⁹ link units, well beyond these runs.

## 5. What exact five-edge closure would enforce

The internal five-step identity does not by itself impose spatial loop closure. Test the strongest interpretation by requiring that the ordered product on every simple five-edge path returning to its origin be identity. Transport reverses by inversion. The following argument works even for noncommuting groups.

For any triangle a,b,e on D4, choose c,d,u,v as in certificates.csv. Each of the following is a simple pentagon.

    a c d b e a
    c d b v u c
    c a b v u c

The final two paths share the same return from b to c, so transport along c d b equals transport along c a b. Substitution in the first pentagon cancels a c a, leaving a b e a equal to identity. checks.py verifies the witnesses for all 192 ordered triangles through the origin. Translation covers the lattice.

Every nearest-neighbour step reduces by triangle identities to steps in a four-vector D4 basis. The basis parallelograms are split by a diagonal or have a common neighbour that gives four triangles. Thus translated basis steps commute as paths and any contractible path closes. Global windings on a torus may remain. If closure is imposed only for ordinary SO(3) rotations, a lift to SU(2) can retain central signs. No action on those signs is supplied by the visible rotations.

## 6. Noncommuting transport on the actual growth graphs

Choose a spanning tree and change frames to set every tree transport to identity. This is always possible recursively. All three graphs start with a five-vertex clique. In that clique the four edges from the first vertex are tree edges. Each ordered path through the other four vertices then has three factors with product identity, by closing the path through the first vertex.

Around an oriented square of those four vertices let the factors be A,B,C,D. The four triples satisfy ABC = BCD = CDA = DAB = I. Hence A = D, B = A, C = B and all are equal with A³ = I. Changing the square ordering can retain the first directed edge and reverse the opposite edge. Thus A = A⁻¹ and A = I. This fixes the entire clique.

Now repeatedly apply the exact rule that if four edges of a pentagon are identity, the last edge is identity. No linearisation is needed. flat.py constructs this deduction directly and checks all remaining relations. A failure to eliminate an edge alone would be inconclusive. Here each residual edge is verified to occur in zero five-cycles and in exactly two four-cycles. Its rotation really is arbitrary.

| Growth input | Sites | Pentagons | Links free after tree and closure |
|---|---:|---:|---:|
| Independent growth | 4,000 | 86,432 | 0 |
| Reversed tie choice | 4,000 | 86,704 | 1 |
| Archived growth | 3,000 | 71,046 | 1 |

The remaining transformation is still subject to common conjugation. A free rotation carries no specified energy or restoring law. In the two exceptional graphs the corresponding four-cycle can have arbitrary transport. Enforcing those four-cycles as well removes the freedom.

## Reproduction

Use Python with NumPy, SciPy and SymPy, Bash, xargs and a C++17 compiler. Run from this directory. Running the simulations again overwrites the local run CSVs.

    python3 checks.py
    python3 flat.py
    bash sweep.sh
    python3 analyze.py

The two independent growth coordinates can be regenerated with growth4.cpp using arguments 4000 and 4000 1. The third input is the earlier local output of [faithful_growth_nd.py](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/25b9e9fec0b23e7684528cfd1c95f577d341ea64/claude_team/proposals/2026-12-20_replication_orientation_closure/faithful_growth_nd.py) with arguments 4 3000. flat.py uses a 10⁻⁹ contact tolerance for the independent coordinates and the saved edge list for the archived growth. The deductions are exact for these discrete edge sets. The supplied raw data and scripts run offline. Random streams can depend on the C++ standard library.

---
