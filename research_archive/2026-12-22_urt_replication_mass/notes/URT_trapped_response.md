*From [URT_trapped_response.zip](../files/URT_trapped_response.zip), `URT_trapped_response/README.md`.*

# Does a trapped URT loop acquire inertia?

The bare equation determines how changes propagate between shares. A change in one share has a larger average fractional effect on the next share when the conserved product is smaller. This is an exact effect of the original rule. There is no position of the whole loop in this equation. Changing its internal shares and accelerating the entire loop are different experiments.

![Two internal response tests](../files/URT_response.png)

## 1. What was measured

Indices are cyclic. Start with xᵢ + xᵢ₋₁ xᵢ₊₁ = 1 and interior shares. Put a=x₀, b=x₁, with a,b in (0,1) and a+b>1. The five successive values are

    a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b.

The following two values are a,b. Let P denote their five-share product. As in the previous experiment take E=P₀−P with P₀=r⁵ and r=(√5−1)/2. The maximum product occurs only at uniform shares r. E is a dimensionless measure of excitation. Trapped here means the internal pattern returns indefinitely on the isolated orbit. There is no neighbouring region in this equation where leakage could be measured.

The two tests compare allowed initial data. They do not add an impulse or change the update. A test displacement is a probe, not a fitted constant of the model.

## 2. The response fixed exactly by energy

Hold x fixed. Replace its successor y by y(1+δ), staying inside the allowed region. The next share w=(1−y)/x changes by

    (w_new−w)/w = −[y/(1−y)] δ.

This is exact even for finite changes. The effect reverses sign. Average the magnitude of the fractional response per unit fractional change over all five possible starting phases. Substitution of the five shares, verified symbolically in proof.py, gives

    G = (1/5) Σ xᵢ/(1−xᵢ) = (1/P−3)/5
    G − φ = E/[5 P₀ (P₀−E)].

Thus the loop becomes more sensitive to fractional changes as E increases. For the earlier release from rest (3/4,1/2) the gain is 1.8 versus φ at the stationary loop. A 1% change in a share would produce an average 1.8% change of the opposite sign at the next step for that loop. The inputs must remain admissible. This is an average of five separate comparisons. It is not a multiplier to compound at every update. The full five-step map returns its initial state exactly. The gain can be large near a zero denominator.

## 3. The internal energy cost

Keep x fixed and compare the two loops starting at (x,y±h). Average the changes in E to remove the linear term. Define curvature D by dividing that average by h²/2 in the small-h limit. Direct substitution gives

    [E(x,y+h)+E(x,y−h)−2E(x,y)]/h² = D/[1−(h/y)²]
    D = 2(1−x)²/(xy³) = 2z²/(xy),   z=x_previous.

This measures the energy curvature of an internal deformation. An individual one-sided change can lower E. No measured work or mechanical force has been supplied. The product of the five D values is exactly 2⁵. Their arithmetic mean must be at least 2. Equality requires every D to equal 2, forcing all shares equal because a maximal z must then have x=y=z. The reverse order gives the same bound. C denotes the average over all five phases and both directions. This averaging is a diagnostic choice to remove a preferred starting site or direction.

**Near equilibrium the excess cost is proportional to E to leading order.**

    C = 2 + (8+10φ) E + o(E).

For a proof write dᵢ=log(xᵢ/r). The identities Σxᵢ=3+P and Σdᵢ=log(P/P₀) give Σdᵢ² = 2(φ⁵−φ)E + o(E) by Taylor expansion. Linearizing the original rule gives dᵢ₋₁+φdᵢ+dᵢ₊₁=0 to first order. Thus the leading deviations lie in the two real harmonic directions with angle 144°. Put Lᵢ=2dᵢ₋₁−dᵢ−dᵢ₊₁. Its sum vanishes and its squared harmonic multiplier is 8−φ. Expanding Dᵢ=2 exp(Lᵢ) gives the displayed slope. The reversed order has the same multiplier.

## 4. Does E uniquely determine that cost?

Two exact examples have the same P=7/460 and E≈0.07495255.

| Initial shares | G | C | Log-coordinate cost | Normalised generator cost |
|---|---:|---:|---:|---:|
| 2/23, 14/15 | 12.54286 | 8.41581 | 5.14703 | 18.65024 |
| 1/15, 23/24 | 12.54286 | 9.27940 | 6.07815 | 19.00858 |

Even after averaging, the internal cost retains information about the arrangement. The log-coordinate test uses q=−log x and p=(log z−log y)/2 from the previous study. Its mean curvature at fixed q is

    L = mean[(1−x)(y+z)/x] = (2Σ1/x−12−4P)/5.

By the arithmetic-geometric mean inequality this is at least 2P^(−1/5)−12/5−4P/5, strictly above 2r² for nonuniform loops. Expanding Σ1/x around r gives slope 6φ+22/5 at small E.

As a further check, the previous continuous generator was H=2S(E)/5, with S the phase area and T=dS/dE. See Previous_generator.md for that construction. For a comparison at equal equilibrium curvature, divide H by H′(0). The measured cost is then

    [T(E) C + T′(E) mean((∂E/∂y)²)] / T(0).

The derivative is z(y−z)/x and the mean includes both orientations. hcheck.py differentiates T using the turning-point roots and complete elliptic integrals. It independently compares five examples against finite differences of area quadrature. Every sampled loop had a generator cost above its baseline. The calculation is a test of the previously chosen interpolation.

One control shows why conservation alone is insufficient. The increasing function F=(P₀²−P²)/(2P₀) is equally conserved and has the same baseline and initial energy slope as E. Its curvature is (P C−mean((∂E/∂y)²))/P₀. The mean squared gradient is 2E+o(E), from the squared multiplier 3−φ of the neighbour difference and the expansion above. The new slope is −4−10φ. All 4,851 sampled loops fell below the baseline for F. This control is not the previous Hamiltonian. Its role is to show how a change in the choice of energy affects the interpretation while leaving all shares fixed.

## 5. Why the experiment does not measure translational inertia

A mass test needs a way to change the motion of the whole excitation while retaining its internal state. For the internal centred change pᵢ=(qᵢ₊₁−qᵢ₋₁)/2 the five entries sum to zero by telescoping. A common increment v to all of them would give a sum of 5v, so this proposed uniform motion is impossible for v≠0. In fact the mean of the five shares is (3+P)/5 and is stationary at fixed P. Neither statement forbids a physical extension with spatial motion. They show why those particular internal quantities cannot provide centre-of-mass velocity. The original scalar rule supplies no independent spatial coordinate, force on the whole pattern or dispersion relation. It determines an internal response law. Physical mass remains undetermined.

## Replay

Use Python 3 with mpmath, NumPy, SciPy, SymPy and Matplotlib. Run from the unpacked directory with assertions enabled. These commands replace the local results.

    python3 proof.py > proof.log
    python3 response.py > run.log
    python3 hcheck.py > check.log
    python3 chart.py

The grid consists of the 4,851 interior pairs (i/100,j/100) with i,j from 1 to 99 and i+j>100. Each pair is tested at five phases in both directions for 48,510 symmetric comparisons. They need not be distinct orbits. Exact rational arithmetic checks the gain, finite differences and the curvature bounds in share coordinates. The displacement for the finite check is half the nearest admissibility margin. limits.csv records five directions down to displacement 10⁻³⁰ at 100 decimal digits. grid.csv.gz and H.csv.gz contain the full results. The chart uses logarithmic vertical axes. The increase of G is a fractional sensitivity, not runaway growth or a test of stability against energy loss to an environment.

---

*From [URT_trapped_response.zip](../files/URT_trapped_response.zip), `URT_trapped_response/Previous_generator.md`.*

# URT as a conservative oscillator

The five-step equation admits a positive, conserved quantity with an exact split into stored and moving parts. Its level sets also give a continuous Hamiltonian description whose unit steps reproduce the full nonlinear recurrence. The phase between observations, the energy unit and the interpretation as a physical particle remain undetermined.

![A release from rest and two possible motions](../files/URT_exchange.png)

## 1. An exact exchange directly from the shares

Write z, x, y for the preceding, current and following shares. Work in the interior, with x,y in (0,1) and x+y>1. The rule gives zy=1−x. The other two shares are (1−y)/x and (1−z)/x. Hence the product P of the five shares satisfies

    P = (1−x)(2−x−y−z)/x.

The update shifts the same five shares cyclically, so P is conserved. How much of the product can change at fixed x? Since zy=1−x, the smallest possible y+z is 2√(1−x), attained when y=z. The maximum product at a given x is therefore

    B(x) = (1−x)(1−√(1−x))²/x.

Putting u=√(1−x) gives B=u²(1−u)/(1+u). Its only interior maximum occurs at u²+u=1, hence u=x=r=(√5−1)/2 and max B=r⁵. This gives an exact decomposition by subtracting and adding the conditional maximum.

    E = r⁵ − P = V + K
    V = r⁵ − B(x)
    K = B(x) − P = (1−x)(√y−√z)²/x.

Both terms are nonnegative. V vanishes only at the equilibrium value of the current share. K vanishes exactly at a time-symmetric sample with equal previous and next shares. Both vanish together only on the stationary loop. The split needs no force constant or adjustable weight. The names potential and kinetic describe this mathematical behaviour. Neither quantity has been measured in joules. The choice of the product deficit as the energy coordinate is natural for the previous survival calculation and is not unique.

For the release test, z=y=1/2 forces x=3/4. This is a test input. The five successive shares are 3/4, 1/2, 2/3, 2/3, 1/2. They have P=1/12. The total E is 0.00683661041614. K/E runs through 0%, 35.88%, 87.52%, 87.52%, 35.88% and back to zero, up to rounding. The imbalance supplies the initial stored quantity. Starting with all shares equal would keep them equal. The recurrence preserves an excitation indefinitely in the isolated loop. It has no external sites into which that excitation could leak.

## 2. A restoring force and a discrete action

Use q=−log x so that multiplication becomes addition. The scalar rule becomes

    q_next − 2q + q_previous = −log(1−exp(−q)) − 2q.

The right side is strictly decreasing with a unique zero at q=−log r. It is a restoring force in these coordinates. With f(q)=−log(1−exp(−q)), define W by W′(q)=2q−f(q). One primitive is q²+Li₂(exp(−q)), where Li₂(t)=Σ tⁿ/n² for n≥1. Varying the discrete sum

    Σ [(q_next−q)²/2 − W(q)]

at each interior point gives the original update exactly. W governs the discrete force. It differs from V in the conserved split. The usual continuum sum of velocity squared over two plus W need not be conserved by a sampled map. Multiplying this whole action by any positive constant leaves its stationary paths unchanged. The action normalisation is therefore undetermined.

## 3. Generating the observed steps

Choose p=(q_next−q_previous)/2=log(z/y)/2. The state (q,p) determines both shares. Its update is

    q′ = f(q)/2 + p
    p′ = f(q′)/2 − q.

Its Jacobian determinant is one. The area dq dp corresponds to dx dy/(xy). In these variables the product deficit is

    E = r⁵ − C(x) + M(x) cosh p
    C(x)=(1−x)(2−x)/x
    M(x)=2(1−x)^(3/2)/x.

For each 0<E<r⁵, the two solutions of B(x)=P bound a single closed contour. It consists of the positive and negative branches of p meeting at two turning points. The only critical point is the centre. Let S(E) be the area enclosed. For the Hamiltonian equations dq/dt=∂E/∂p and dp/dt=−∂E/∂q, the speed satisfies

    (dx/dt)² = [(1−x)(2−x)−Px]² − 4(1−x)³ = D(x).

Write a<b for the turning points. Then

    S(E) = 2 ∫[a,b] acosh((C−P)/M) dx/x
    T(E) = 2 ∫[a,b] dx/√D(x) = dS/dE.

Differentiation gives the last equality because the boundary momenta vanish. The code factors D=x(x−a)(b−x)(c−x), where c=2+2P−a−b. The third positive root lies between b and 1 since D is negative just beyond b and D(1)>0. The substitution x=a+(b−a)sin² t removes the endpoint singularities.

The update preserves both E and area. By the chain rule it carries the Hamiltonian vector field of E into itself. Thus on each closed contour it acts by translation through a fixed fraction of the period. The fifth iterate is the identity, so the fraction is a multiple of 1/5. Continuity makes it the same on all the interior contours. At the centre the linearized map has diagonal entries −φ/2 and upper-right entry +1, giving the forward angle 4π/5 in the direction of the E flow. This selects 2/5 of a period modulo one whole turn.

Consequently H₀=(2/5)S(E) generates exactly one update per unit of its time. Its vector field multiplies that of E by (2/5)T(E). The factor depends on the state through its conserved E. It is calculated by quadrature with no fitted clock rate. E by itself gives a different speed. In the 171 test cases, using E directly for one time unit gave a median maximum component error of 0.410.

At the upper limit the total area equals ∫₀¹ −log(1−x) dx/x=π²/6, so H₀ tends to π²/15 in this normalization. At P=0 the log coordinates may be singular. The argument does not assert unique evolution through a zero.

## 4. What can be determined about mass?

A test of uniqueness uses H₁=(7/5)S(E). This produces one extra full revolution per update. The same construction works for Hₖ=(2/5+k)S(E) with integer k≥0. These are alternative explanations of the same data, not parameters tuned to reach a target.

With θ=4π/5 and s=sin θ, the linearized update in displacement Q=q+log r and p has rows (cos θ,1) and (−s²,cos θ). Near the centre,

    Hₖ = (θ+2πk)(p²+s²Q²)/(2s) + higher terms.

This follows by using the elliptical area of the quadratic part of E, whose two second derivatives at the centre have ratio s². The coefficient convention H=p²/(2μ)+… gives μ=s/(θ+2πk). Even in the same coordinates with the same phase area, the inferred oscillator inertias are 0.23387232 and 0.06682066 for k=0,1. Both produce exactly the same observed step. Neither is a particle rest mass. The absolute scale of a physical action and a time interval would also be needed to give a Hamiltonian physical energy units.

A separate two-route test takes A as the product of two successive shares and B as the remaining three. Then ((A+B)/2)²−((A−B)/2)²=P. This is an algebraic identity for any two numbers. Across all 4,851 rational loops the half-sum varied as the starting site moved. It cannot serve as the conserved energy of this isolated update. The proposed mass √P can approach zero continuously and depends on the initial loop. No momentum associated with spatial translation or dispersion relation follows from the scalar rule.

## 5. Reproduction

Run from this directory with Python 3, NumPy, SciPy and Matplotlib. Keep assertions enabled. The scripts overwrite their local outputs.

    python3 generator.py > generator.log
    python3 inertia.py > inertia.log
    python3 plot.py

The rational grid has a=i/100, b=j/100 for 1≤i,j≤99 and i+j>100. The continuous tests use the analogous grid with denominator 20. Integration and finite-difference tolerances are numerical settings. The analytic identities do not depend on them.

- generator.log and flow.csv contain the step tests. Both generators were integrated separately. The largest errors were 1.47 × 10⁻¹² and 5.79 × 10⁻¹².
- exchange.csv uses an independent asymmetric example, x=0.7 and y=0.8.
- inertia.log records the release test and 4,851 checks of the discrete force and split. inertia.csv compares the curvature calculation with the analytic coefficient.
- paths.csv and URT_exchange.png show two continuous motions through the same samples. The extra curves illustrate non-uniqueness. Only the sampled states are required by the scalar rule.

---
