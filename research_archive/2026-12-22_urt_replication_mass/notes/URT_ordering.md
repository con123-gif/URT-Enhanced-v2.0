*From [URT_ordering.zip](../files/URT_ordering.zip), `ordering/README.md`.*

# Which order does URT select?

The rule fixes the order of the shares. Its response to a change has a star pattern. These are two consequences of the same equation. Multiplying physical rotations in either order would require a further rule connecting rotations to shares.

Figure in the source archive — order.png

## 1. Derivation from the scalar rule alone

Number the shares modulo five. Start in the interior with 0 < a,b < 1 and a+b > 1. The law is xᵢ + xᵢ₋₁ xᵢ₊₁ = 1. Substitution gives

    T(a,b) = (b, (1−b)/a)
    x = (a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b).

The following two entries are a,b. Thus T⁵ is the identity on the entire interior. A starting index and which direction to call forward are conventions. Once the input is the ordered pair (a,b), the next step is unique.

**Which permutations work for every interior loop?** A shift or reversal preserves the neighbours and hence the law. For a complete exclusion of every other permutation it suffices to use one counterexample for each. The same rational loop (7/10, 4/5, 2/7, 25/28, 3/8) serves for all 110 exclusions. See orders.csv. For the actual forward derivative

    Jᵢ = [[0,1], [−xᵢ₊₂/xᵢ, −1/xᵢ]]

the chain rule gives J₄ J₃ J₂ J₁ J₀ = I and cyclic variants. The exact witness leaves only these five forward products. Running backwards would use inverse derivatives. This is a universal statement about the rule. A special state can have extra symmetries. For equal shares r = (√5−1)/2 all permutations of the scalar values coincide. At a+b=1 the sequence ends in 1,0,1 and the next divided update is 0/0. A unique continuation through zero does not follow from the local equation.

**Why a star appears.** In the input coordinates (log a, log b), let gᵢ be the gradient of log xᵢ. This records how a share responds to each of the two possible input changes. Differentiating the rule gives

    gᵢ₊₂ = −gᵢ − [xᵢ₊₁/(1−xᵢ₊₁)] gᵢ₊₁.

Starting with g₀=(1,0) and g₁=(0,1), this proves by induction

    det(gᵢ,gᵢ₊₁) = 1
    det(gᵢ,gᵢ₊₂) = −xᵢ₊₁/(1−xᵢ₊₁) < 0.

The first identity preserves oriented area in logarithmic coordinates. The second places every second response on the opposite side of the first ray. Around g₀ the rays g₃,g₁ are in the upper half-plane in that order and g₄,g₂ are in the lower half-plane in that order. This gives 1,4,2,5,3 around the circle in one-based labels. Reversing gives 1,3,5,2,4. The chronological path is a star for every interior input. This fixes cyclic order without choosing angles.

At equal shares the linearized recurrence is δᵢ₊₂ + φ δᵢ₊₁ + δᵢ = 0 with φ=1/r. Its characteristic roots are exp(±4πi/5). In a cosine and sine basis the response advances 144° per step. The figure uses this basis. This angle describes the linear response around equal shares.

There is also a finite change test. Subtraction gives xᵢ₊₂−xᵢ = xᵢ₊₁(xᵢ₋₁−xᵢ₊₃). Sum squares and use xᵢ₊₁ < 1. The sum of squared differences two steps apart is strictly smaller than the nearest-neighbour sum for every nonuniform interior cycle. In a five-point Fourier decomposition those sums weight the two frequencies by 4 sin²(πkh/5) for separation h and frequency k. Their weights interchange from h=1 to h=2. Hence the 144° component has more power than the 72° component even away from equal shares.

The earlier three-channel wave representation closes in star order. URT_return_modes.py supplies its matrix proof. Its product for y closes exactly when yᵢ + yᵢ₋₂ yᵢ₊₂ = 1. This is the closes_wave_U column. The added matrices have a different role from the derivative of T.

## 2. What the rule can determine about a hierarchy

For any two allowed interior inputs, their difference returns exactly after five updates. Both eigenvalues of the five-step derivative are 1. Repetition cannot progressively shrink that difference. Following only the surviving fraction of a separate amount would instead introduce a loss convention, a cycle count and a mapping to mass.

Neither a rotation variable nor a probability for rotations occurs in T. For example, one can append independent link variables with density proportional to exp(b Σ t) for any b on a finite network, where t is a triangle half-trace. Integrating out the normalized link law leaves exactly the same shares, derivatives and response order for all b. This is a non-uniqueness proof. No choice of b was used in section 1. The scalar rule also has no energy or momentum observable from which a particle mass could be measured.

## 3. Separate test using the previous rotation model

This section retains the earlier hypotheses for comparison. They include SU(2) links, the D4 lattice, a specific law for fresh rotations, and adjacent inverse pairs on a five-site ring. These choices are additional to the scalar equation. β = 9.6 enters only in the Wilson control. No coefficients were adjusted to approach that control.

A fresh unit quaternion has density K₁(t) = (√5−2t)⁻³ relative to uniform measure, where t is its real part. A single site has weight r, an inverse pair has weight 1−r = r². All 11 nonoverlapping coverings have weight r⁵. There is one covering without pairs, five with one pair and five with two pairs. In a two-pair covering delete the unmatched site and inspect the order. Alternating pairs leave a commutator ABA⁻¹B⁻¹. The other orders cancel the pairs. Independent intervening rotations can be conjugated without changing their isotropic laws.

Let m count alternating coverings. Let Kₙ be the product density for n independent rotations and Kc the density of a commutator followed by one independent rotation. Then

    Kₘᵢₓ(t) = [K₅ + 5K₃ + (5−m)K₁ + mKc]/11.

Exhaustive enumeration gives only m = 0,1,2,5. A choice between m=2 and m=5 cannot be filled in by another fixed permutation. The two middle classes are controls that reorder factors freely. They do not preserve the scalar adjacency law in general.

| Order | Count | Slope at alignment | Mean triangle, L=8 | β test 1 | β test 2 |
|---|---:|---:|---:|---:|---:|
| Ordinary, m=0 | 10 | 23.1081 | 0.96265 | 13.972 | 12.895 |
| m=1 | 50 | 21.9432 | 0.95878 | 12.679 | 11.652 |
| m=2 | 50 | 20.4897 | 0.95355 | 11.274 | 10.331 |
| Star, m=5 | 10 | 12.6916 | 0.92524 | 7.075 | 6.602 |
| Wilson control | — | 9.6000 | 0.94549 | 9.600 | 9.602 |

The slope is d log K/dt at t=1. It measures the cost of a very small rotation because t = cos θ = 1−θ²/2+… . A Wilson weight exp(βt) has this slope everywhere. For the other weights the slope changes with t. The two measured β tests are distinct identities applied to correlated data. Neither represents a unique physical β for those weights.

**All fixed mixtures are covered.** For a nonnegative mixture Σ wᵢKᵢ with constant weights the log slope at 1 is the weighted mean of the individual slopes with weights proportional to wᵢKᵢ(1). The smallest possible slope exceeds 12.69155724. This excludes an exact local Wilson weight at 9.6 even after mixing the orders. On the lattice, fixing all neighbouring links to identity gives a one-link conditional density proportional to K(t)⁸, so the same discrepancy persists in the joint law by continuity. The bound concerns the microscopic weight. It does not bound a coupling after coarse graining or apply to a new state-dependent memory model.

## 4. How to verify the bound

certify.py works in exact pairs of rational numbers representing a + br with r²=1−r. It bounds the omitted series and encloses the answer by integer square roots. No simulated inputs enter it.

Write Uⱼ(cos θ) = sin((j+1)θ)/sin θ. They are orthonormal under uniform quaternion measure by sine orthogonality. The generating series for 1/(a−2t) has coefficients z^(j+1) where z + 1/z = a and 0 < z < 1. Differentiating twice in a and dividing by two at a = √5 gives the fresh moments E Uⱼ = (j+1)rʲ(1+jr/2). For independent isotropic factors the moments multiply and divide by j+1. This follows by integrating Uⱼ(cos α cos β − u sin α sin β) over uniform u in [−1,1], using the sine formula.

For the commutator the real part is 1−2Y, with Y = (1−s²)(1−t²)(1−u²) for two independent fresh real parts s,t and the uniform dot product u. Use

    Uⱼ(1−2Y) = Σₗ binomial(j+l+1,2l+1)(−4Y)ˡ   for l from 0 to j.

The recurrence for Uⱼ proves the polynomial identity. The factors of E Yˡ separate. For s,t use 4(1−t²)Uⱼ = 2Uⱼ−Uⱼ₊₂−Uⱼ₋₂ with U₋₂=−1. For u integrate by parts to get the successive factor 2l/(2l+1). Finally include the unmatched fresh rotation.

Every component contains a fresh factor and |Uⱼ| ≤ j+1. With Uⱼ(1)=j+1 and U′ⱼ(1)=j(j+1)(j+2)/3, the omitted terms starting at j=100 for either value or derivative are bounded by the sum of

    (j+1)² (1+j/2) (0.62)ʲ j(j+2)/3.

The ratio is at most 0.62(1+1/100)⁵. The tail is below 8.81 × 10⁻¹². The rational upper bound is used before dividing the intervals. See stiffness.csv.

## 5. Simulation and mass test

The main experiment has 20 chains from two even lattice sides L=6,8 with 648 and 2,048 sites, five models and two starts. Each chain uses 2,000 sweeps with three symmetric local proposals per link, accepted by the density ratio. Measurements every five sweeps after the first 1,000 supply 200 configurations per chain. Block jackknife errors use groups of 20 configurations. They do not include finite volume or long autocorrelations. The largest L=8 difference between starts in the mean triangle was 0.000151 for m=2. Four additional chains with new seeds gave 0.953514 to 0.953581. See repeat.log. The main table keeps its original sample.

For a link quaternion q, let S be the sum of its eight alternative two-edge paths. Define T=q·S and A=|S|²−T². Integration of the divergences of exp(βT) grad T and exp(βT) A grad T over the unit three-sphere gives the two Wilson tests 3⟨T⟩/⟨A⟩ and 5⟨TA⟩/⟨A²⟩. This uses ΔT=−3T and grad A=−2T grad T. Both should recover β for a Wilson density. No such equality is assumed in sampling.

For a scalar mass diagnostic I assigned the fourth lattice coordinate as Euclidean time and averaged 1−t over the 4L³ spatial triangles in each slice. I subtracted the ensemble mean, multiplied fluctuation pairs at each slice separation and averaged over starting slices and configurations, dividing by the zero-separation variance. At L=8 for ordinary order, C(1)=0.0134 ± 0.0159 and C(2)=0.0040 ± 0.0139. For the Wilson control C(1)=0.0168 ± 0.0133 and C(2)=−0.0129 ± 0.0127. There is no reliable sequence for a mass fit. The observable and volumes cannot resolve a 10⁻¹⁹ hierarchy. Even a pure exponential of that mass in slice units would change by at most 4 × 10⁻¹⁹ over four steps. No bound on the existence of lighter states follows.

For background on extracting a mass from a Euclidean correlator see [Approximate dual representation for Yang–Mills SU(2) gauge theory, Eqs. 53–56](https://doi.org/10.1140/epjc/s10052-018-6101-9). That example uses its own lattice and operator. All numbers above are from this experiment.

## Replay

From the unpacked ordering directory run the commands below. The two exact checks need only Python 3. The simulation uses Bash, xargs, a C++17 compiler, NumPy and SciPy. Plotting uses Matplotlib. The random streams can differ across standard libraries. Make a spare copy before rerunning to retain the archived outputs.

    python3 verify_order.py
    python3 certify.py
    OPENBLAS_NUM_THREADS=1 python3 kernels.py
    bash run.sh
    python3 stats.py
    bash replicate.sh
    python3 plot.py

The included cross.txt supplies the quadrature coefficients if you skip kernels.py. The simulation interpolates over 65,536 intervals. The exact bound uses its own calculation. The raw/ and repeat/ folders contain the measurements with headers. The earlier URT_inherited_memory.zip is supplied as background and need not be unpacked.

---
