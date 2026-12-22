*From [URT_energy_generator.zip](../files/URT_energy_generator.zip), `URT_energy_generator/README.md`.*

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
