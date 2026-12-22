*From [URT_five_return_bound.zip](../files/URT_five_return_bound.zip), `README.md`.*

# Can the five independent returns reach the target?

**No, under the stated assumptions.** On a periodic D4 lattice, the equilibrium mean triangle half-trace for five independently composed returns is at most 0.896546 for any admissible URT shares. The comparison simulation at Wilson β = 9.6 gives 0.94545 at side 8. No adjustment of the five shares can close that difference in this model. The argument is in Proof.md.

This excludes a particular replication mechanism. It leaves open correlated returns, other ways of assigning the shares to geometry and other actions. The target β is an input only to the comparison simulations. The calculation does not predict a particle mass or establish a physical mass hierarchy.

## What changed

The earlier model assigned each elementary triangle the probability density from one isolated return. Here we also test what happens when a triangle's density comes from the product of two or five independent return rotations. The links themselves are shared between triangles and interact. The word independent refers only to the draws used to construct one elementary density. Numbers of returns are separate hypotheses. The scalar recurrence alone does not specify any probability on frames.

In a separate check, I rewrote the original density as an exact integral over local Wilson strengths. A new sampler alternates those auxiliary variables with continuous SU(2) heat-bath updates. For one return, on side 8 it measured a mean auxiliary strength of 21.01, with standard deviation 12.57 across triangles and samples. This is a representation of the same probability law. It does not identify an extra physical field. Its unflowed average triangle of 0.97208 reproduces the old result. Snapshot averages of the two inverse Wilson diagnostics are 18.61 and 17.83. Coupling estimates, the auxiliary mean and the slope at perfect alignment are distinct quantities.

## Results

The periodic side-8 lattice contains 2,048 sites and 24,576 links. The mean triangle is the half-trace of the ordered product around each elementary triangle. Perfect alignment has value one. For smoothing we evolve a copy of each configuration under the same Wilson gradient flow. Mismatch is one minus the mean triangle. Entries in the last column divide the mismatch by the control mismatch after the same smoothing.

| Input weight | Triangle before smoothing | Mismatch ratio at flow time 0.5 |
|---|---:|---:|
| One return | 0.97208 | 0.485 |
| Two independent returns | 0.91500 | 1.628 |
| Five independent returns | 0.61759 | 16.702 |
| Wilson β = 9.6 | 0.94545 | 1 |
| Wilson β = 18.6 | 0.97206 | 0.488 |

At side 6 the three return ratios were 0.495, 1.668 and 16.912. Across the measured scales, one return stays much closer to the 18.6 comparison than to 9.6. That comparison was selected from the earlier inverse measurements. Similarity on this observable does not imply equal actions.

### Was the five-step average exactly golden?

The first runs suggested a possible coincidence, so six additional simulations with fresh seeds checked it. They used the same equal shares and the same model with no change in coupling.

| Side | Sites | Mean half-trace | Estimated block error | Mean ordinary rotation trace divided by three |
|---|---:|---:|---:|---:|
| 6 | 648 | 0.617721 | 0.000075 | 0.288728 |
| 8 | 2,048 | 0.617614 | 0.000054 | 0.288585 |
| 10 | 5,000 | 0.617575 | 0.000040 | 0.288553 |

The side-10 difference from 1/φ is −0.000459, about 11.6 estimated standard errors. The exact isolated one-return identity concerned the ordinary rotation trace, which is a different observable. There is no evidence here for exact recovery of 1/φ on the interacting lattice.

## How to check the work

All inputs for the new tests are included. The previous archive is included under previous/ for provenance. Use Python 3, NumPy, SymPy, SciPy, Matplotlib, Bash, xargs and g++ supporting C++17. Keep assertions enabled. Run in this directory.

    python3 independent.py
    python3 symbolic.py
    python3 bound.py
    python3 stats.py
    python3 chart.py

The first command runs both coefficient checks. The third checks the character integrals and enumerates 4,851 exact rational URT loops. The fourth and fifth use the supplied trajectories. To regenerate the trajectories first, run the commands below. They overwrite the corresponding local files.

    bash run.sh
    bash pair.sh
    bash five.sh
    bash holdout.sh

The 28 main chains used two starts for each model and size, 1,200 sweeps, and measurements every 20 sweeps. The final 600 sweeps entered the means. Six additional chains used 8,000, 4,800 and 2,400 sweeps at sides 6, 8 and 10 respectively. We retained every second sweep after the first fifth. The reported standard errors use 16 blocks per start for these six runs and six per start in the main runs. The raw starts are 0 for aligned and 1 for scrambled. Differences between numerical libraries can alter random streams. Block errors do not capture systematic effects such as finite volume or incomplete mixing.

- comparison.png shows the flow curves. flow.csv includes the two start means and block errors. local.csv gives unsmoothed diagnostics. holdout.csv includes alternative block lengths.
- data/ and test/ contain raw measurements. The Gamma moment columns of flow.cpp apply only to return and pair runs. The corresponding columns in numerical Wilson control files are unused.
- checks.csv and pair_checks.csv contain the flow index, baseline energy, gauge transformed energy, half-step energy, quarter-step energy and pure frame energy for single test configurations. Gauge invariance and finite-difference tests are asserted in the code.
- The flow integrates the tangential gradient of the sum of triangle half-traces with a normalised explicit midpoint step of 1/32. At flow time 0.5 the difference between the baseline and quarter-step energy was below 0.5% on both test configurations. At earlier times the difference can approach 2%. The flow time is a numerical smoothing scale. It is not physical time. The test compares the same observable at the same lattice spacing and flow time. No continuum extrapolation or renormalised mass determination is claimed. See [Fodor et al. on gradient flow in finite volume](https://arxiv.org/abs/1208.1051) for background.

---

*From [URT_five_return_bound.zip](../files/URT_five_return_bound.zip), `Proof.md`.*

# A size-independent bound for five independent returns

## Assumptions

Use five cyclic shares in [0,1] satisfying xᵢ + xᵢ₋₁ xᵢ₊₁ = 1. At each step put cᵢ = √(1−xᵢ) and use the relative return F_c(z) = (c+z)/(1+cz), with independent Haar unit quaternions z. This is the lossless return model from the preceding work. It is an assumption beyond the scalar recurrence. Take the density K of the product of the five rotations. The lattice measure is a product of K(t) over unoriented elementary triangles against uniform SU(2) link measures. Here t denotes the triangle half-trace. The bound also allows different admissible sets of shares per triangle if fixed independently of the link variables. Each link of periodic D4 at the sizes considered belongs to eight triangles.

### Step 1. The rotation law

The change of polar angle under F_c has tan(θ′/2) = [(1−c)/(1+c)] tan(θ/2). Changing the uniform spherical measure proportional to sin²θ dθ gives the one-step density [(1−c²)/(1−2ct+c²)]³. Define χ_n(cos θ) = sin((n+1)θ)/sin θ. The elementary generating function is

    P(z,t) = (1−z²)/(1−2zt+z²)² = Σ (n+1) zⁿ χ_n(t).

Apply 1 + [(1−c²)/2] z ∂z to P and set z=c to obtain the one-step density. Consequently its normalised character moment is λ_n = cⁿ(1+n x/2). The expectation of each representation matrix is a scalar times identity because the input law is invariant under conjugation. Independence then multiplies its moments.

For the five steps put Z = ∏cᵢ. The cyclic equations imply Z = ∏xᵢ. Define Λ_n = Zⁿ ∏(1+n xᵢ/2). The density is therefore

    K(t) = Σ (n+1) Λ_n χ_n(t)
         = [∏(1+(xᵢ/2) z ∂z)] P(z,t) evaluated at z=Z.

The xᵢ are held constant when differentiating. If any xᵢ vanishes then Z=0 and K=1, including boundary cases understood as limits.

### Step 2. A uniform bound at alignment

Write r=(√5−1)/2. By arithmetic-geometric means, Z^(2/5) ≤ 1−Z^(1/5), so Z ≤ r⁵. For each n≥0 the logarithm of a single-step consecutive moment ratio is the function

    f(y) = y + log[1+(n+1)x/2] − log[1+n x/2],
    y = log c,  x = 1−exp(2y).

Its derivative is 1−exp(2y)/[(1+(n+1)x/2)(1+n x/2)]. The derivative is nonnegative and decreases with y. Jensen's inequality and the bound on Z show that every Λ_(n+1)/Λ_n is maximised by all shares equal to r.

At t=1 the logarithmic slope K′/K is the weighted mean of n(n+2)/3 with weights (n+1)² Λ_n. This follows by differentiating the character at unity. Relative to the equal-share weights, the ratio of weights is decreasing in n. Therefore its covariance with n(n+2)/3 is nonpositive, and the equal-share case maximises the slope. The series converge absolutely by Z ≤ r⁵.

For equal shares, symbolic.py evaluates the rational densities by repeated differentiation. With d=5√5/2−t the five-step density is

    K(t) = [11d⁴/128 − 75√5 d³/256 + 125235 d²/128
            − 1098075√5 d/64 + 79720245/256] / d⁷.

Its endpoint logarithmic slope B is (225286937703 + 763745364120√5)/1128122232919 ≈ 1.71353194979045. One and two equal-share returns have respective slopes 12+6√5 and 63/8. These are slopes at perfect alignment, not measured Wilson coefficients.

### Step 3. Check the entire interval, including unequal shares

For the size-independent result we need the endpoint slope to dominate the interior. The supplied exact-arithmetic certificate proves this. Let a,b be the first two shares. Set p=(1−a)/(a+b−1) and q=(1−b)/(a+b−1) for the interior. Set A=1+p, B₀=1+q, C=1+p+q. The five shares are B₀/C, A/C, q/B₀, C/(A B₀), p/A. Thus Z=pq/(A B₀ C).

Write D=1+z²−2zt, K=N/D⁷ at z=Z. The logarithmic derivative is (D N_t−7D_t N)/(D N). Substitute t=(u−1)/(u+1) with u≥0. Clear the same positive denominators from both polynomials, calling them G and H. The exact coefficient checks show that G and H have no negative coefficients. The polynomial H ∂uG−G ∂uH also has no negative coefficients. Hence the slope is nonnegative and nondecreasing on the whole interval. Continuity adds t=1.

- convex.py uses powers of z ∂z and packs bivariate integer coefficients into base 2^256. The code checks the coefficient-size bound before multiplying. A stride of 76 separates powers whose indices sum to at most 74. All 11 powers in the derivative check have 3,256 positive coefficients each.
- independent.py multiplies through the five differential factors directly in sparse integer polynomials, differentiates the original generating function first for the numerator, and reproduces G and H exactly. It repeats the sign check with ordinary Python-integer convolutions. The two routes avoid floating-point sign tests. proof.log records the checks.

### Step 4. Transfer the bound to the connected lattice

Fix one link U. For each of the eight two-edge alternate paths let v_j be its unit quaternion. Write t_j = U·v_j, a_j = v_j−t_j U and T=Σt_j. On the unit three-sphere the tangential gradient of T is Σa_j and its Laplacian is −3T. Integration by parts against the conditional density ∏K_j(t_j) yields

    3 ⟨T⟩ = ⟨(Σ a_j) · (Σ b_j a_j)⟩,
    b_j = K_j′(t_j)/K_j(t_j).

By the previous steps 0≤b_j≤B. The right side is bounded by B ⟨(Σ |a_j|)²⟩ ≤ 8B Σ⟨1−t_j²⟩. Average all links, divide by eight and use Jensen's inequality. With M the mean triangle half-trace,

    3M ≤ 8B(1−M²),
    M ≤ [√(9+256 B²)−3]/(16 B) ≈ 0.8965457821.

This is a ceiling, not a predicted equality. A mean of 0.94545 would require a maximum local slope of at least 3.34 within this type of positive bounded-slope action. The inequality imposes no such restriction on general correlated models with additional multi-triangle terms.

## Independent simulation method

The single-return density at r is proportional to (√5/2−t)⁻³. The integral of b² exp[−b(k−t)] over b≥0 equals 2/(k−t)³. Thus an auxiliary variable per triangle has conditional Gamma distribution with shape 3 and rate k−t, k=√5/2. Given these variables the link distribution is Wilson with the vector sum of the alternative paths weighted by their individual b values. Updating the auxiliary variables and then the links preserves the joint density. No coupling is adjusted.

For two independent draws the density is √5(9−t)/(3−2t)⁴. Writing d=3/2−t, this is proportional to d⁻³+(15/2)d⁻⁴. Use the same sampler with Gamma shapes 3 and 4 and conditional probability 15/(15+2d) for shape 4. For five steps we use a Wilson proposal with slope [log K(1)−log K(−1)]/2 followed by the exact Metropolis-Hastings correction. That proposal slope cancels from the equilibrium law. It is not a fitted physical input.

---
