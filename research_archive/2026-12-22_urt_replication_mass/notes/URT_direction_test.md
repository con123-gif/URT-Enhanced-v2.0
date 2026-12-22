*From [URT_direction_test.zip](../files/URT_direction_test.zip), `README.md`.*

# Can URT remember direction?

## Main finding

In the two-axis version of URT there is a signed quantity J computed from two consecutive copies. It stays fixed whenever both axes obey the equation. For a binary pattern moving one position per copy its magnitude counts the three-step gaps between zeros. Each such gap carries one adjacent pair of ones. Opposite directions have opposite signs. The constraint leaves both directions available from a single row.

Reversing a binary pattern with m three-step gaps requires at least m units of total absolute mismatch between copies. One abrupt reversal attains it. This holds for any duration and any intermediate shares in [0,1] as long as each intermediate row satisfies URT. Exact copying alone therefore never turns a pattern with m positive. This is a statement about equations and violations. There is no supplied law turning a violation into physical work, force or mass.

![Reversal example](../files/URT_direction.png)

## Scope

The starting equation is y+xz=1 on consecutive triples of shares. A single chain has no independent copy number. In particular, at the common suffix 0,1 one may continue with s,1−s,1,0 for any s in [0,1]. This one-dimensional equation does not require a choice of spatial direction or a clock.

We use the previous regular-grid interpretation as a conditional test. Positions form a periodic row and successive copies are indexed separately. Impose URT along the row and, for uninterrupted copying, along each column. This is a modelling choice. The irregular network with one value shared between all paths is a different case. No springs, fitted coefficients, time scale or external physics enter the derivation. A row means an entire profile, drawn as a column in the picture. The examples of a turn are prescribed comparisons with perfect copying. They are not spontaneous trajectories.

## A signed record

Let a,b,c be three successive profiles. Use indices modulo the ring length. Define

    J(a,b) = Σᵢ aᵢ (bᵢ₊₁ − bᵢ₋₁)
    H(b)   = ½ Σᵢ (bᵢ₊₁ − bᵢ₋₁)².

Changing the positive direction changes the sign convention. Swapping a and b reverses J by shifting the summation indices. If b is a rightward copy, bᵢ=aᵢ₋₁, the sum is J(a,b)=H(a)=H(b). A leftward copy gives −H(b). The right and left shifts both give exact histories on extending any single legal profile. When H=0 the shifts coincide, so that these data contain no direction. A legal strictly alternating row is an example. The uniform solution is another.

For a binary ring let m count successive zero gaps of length three. Each contains one 11 link. The previous link quantity qᵢ=bᵢ+bᵢ₊₁−1 is 1 there and 0 on all other legal binary links. If N is the length and Z the number of zeros, m=N−2Z. The horizontal law gives bᵢ₋₁ bᵢ₊₁=1−bᵢ. Consequently

    H(b) = Σᵢ bᵢ² − Σᵢ bᵢ₋₁ bᵢ₊₁ = N−2Z = m = Σᵢ qᵢ.

The last equality with H uses binarity. The two candidate shifts disagree at 2m sites, because H is half the sum of their squared differences. Four differing positions when m=2 are a comparison of two proposed copies. They do not establish a four-site oscillator.

## Proof of conservation and the lower bound

All three profiles must satisfy horizontal URT exactly. Let eᵢ=bᵢ+aᵢcᵢ−1 denote the vertical residual at row b. Define fᵢ=bᵢ₋₁−bᵢ₊₁, Pᵢ=aᵢcᵢ, Qᵢ=1−bᵢ, Mᵢ=(Pᵢ+Qᵢ)/2. Then e=P−Q and 0≤Mᵢ≤1. The row equations give two identities

    aᵢ+cᵢ = 1+Pᵢ−Pᵢ₋₁Pᵢ₊₁
    bᵢ₋₁+bᵢ₊₁ = 1+Qᵢ−Qᵢ₋₁Qᵢ₊₁.

For the first, expand (1−aᵢ)(1−cᵢ) using the two outer row equations. The second follows by expanding (1−bᵢ₋₁)(1−bᵢ₊₁). Now J(b,c)−J(a,b)=Σᵢ fᵢ(aᵢ+cᵢ). Subtract the second identity multiplied by fᵢ, whose sum telescopes to zero. The difference of the products at i−1 and i+1 equals eᵢ₋₁Mᵢ₊₁+Mᵢ₋₁eᵢ₊₁. Collecting terms proves the exact balance

    J(b,c)−J(a,b) = Σᵢ eᵢ [ fᵢ − fᵢ₋₁ Mᵢ₋₂ − fᵢ₊₁ Mᵢ₊₂ ].

The last two terms inside the brackets are (bᵢ−bᵢ₋₂)Mᵢ₋₂ and (bᵢ₊₂−bᵢ)Mᵢ₊₂. Their sum is between −1 and 1 because they lie in [bᵢ−1,bᵢ] and [−bᵢ,1−bᵢ]. Also |fᵢ|≤1. Therefore

    |J(b,c)−J(a,b)| ≤ 2 Σᵢ |eᵢ|.

Exact copying makes every e zero. Summing over any finite number of copy steps, a change from +H to −H requires total absolute residual at least H. The profiles in between need not be shifts, binary, or of the same shape. For a binary reversal H=m. Every residual has magnitude at most one, so fewer than m nonzero residuals cannot suffice. For an abrupt turn use c=a with aᵢ=bᵢ₊₁. The residual on a binary profile is bᵢ+bᵢ₊₁−1=qᵢ. This is exactly m violations of size one, proving sharpness. The law also admits the mirror turn. For fractional profiles the bound still holds, but sharpness is not claimed.

## Why the error measure matters

On a five-site ring the following spatial profile is legal for every b from 0 through r=(√5−1)/2.

    f(b) = (1−b², b, 1/(1+b), 1/(1+b), b).

The first profile has one 3-gap and one 2-gap. At r all five values coincide. Over K steps, increase b uniformly from 0 to r while shifting right one position at each step. Retrace those profiles in reverse order. This is the same starting pair reversed at the end. The central profile carries no visible direction. The total row share changes during this test. URT does not itself impose a separate total share constraint.

Each coordinate of f has derivative of magnitude at most 2. In each triple of profiles replace the outer two parameters by the middle one while leaving their shifts unchanged. The vertical equation would then hold exactly, including at the turn because the middle profile is constant there. Each outer entry changes by at most 2r/K. Thus the absolute residual at one location is at most 4r/K. With 5(2K+1) locations, the sum of squared residuals tends to zero as K grows. The total absolute residual stays at least one. This is why a positive minimum physical energy cannot be inferred from the count alone. The original equation supplies no choice of error penalty.

## Executed tests

* The earlier ring calculation was reproduced from original.py and compared with baseline.csv for widths 2 through 26. Of 6,102 labelled legal binary rows, 6,076 gave distinct directions and 26 were alternating. All obeyed the sharp formula. Repeated periods and rotations are included.
* audit.py checked the inequality on 2,714,935 ordered triples of legal rows by exact integer arithmetic with common denominators 1, 2 and 3. Widths ran from 2 through 16, 12 and 11 respectively. Counts cover the three grids and include overlapping cases.
* Dijkstra searches on ordered pairs of consecutive rows used every legal next row from the chosen grid, with no cap on the number of transitions. The target is the reversed starting pair. All 523 binary-target runs met the absolute lower bound, including 177 runs accepting fractional intermediates. For 286 fractional-target runs the best cost equalled the abrupt cost on those grids. No universal optimality claim for fractional endpoints follows.
* sensitivity.py repeats smaller searches changing one convention at a time. Squared errors allowed improvements in 66 of 75 binary-target runs at denominator 3, and 44 of 53 at denominator 4. As a separate finite control, for binary rings of widths 3 through 7 all 18 directional starting rows also attained the same minimum when arbitrary binary intermediates were allowed and horizontal and vertical violations were counted together. The general proof assumes legal horizontal rows.
* fade.py checks one explicit smoother family through K=16,384. At the largest K the total absolute error was about 3.245, the sum of squares about 0.0001013 and the largest single error about 0.0000576. Inputs here are floating point, with the limiting statement established analytically above.

## Replay

Python 3.10+, NumPy and optionally Matplotlib for the figure. Run in the unpacked directory. Assertions must be enabled. Raw outputs are included. Running the scripts regenerates the corresponding tables.

    python3 audit.py
    python3 sensitivity.py
    python3 fade.py
    python3 display.py

In detours.csv and sensitivity.csv, divide cost numerators by the square of the denominator for absolute errors and the fourth power for squared errors. In detours.csv each digit of row_numerators is divided by the listed denominator. In sensitivity.csv start is already binary. In reversal.csv ambiguous_sites counts the differing site values between the two possible shift directions. In smooth.csv the column ramp_steps is K, with 0 indicating an abrupt turn.

---
