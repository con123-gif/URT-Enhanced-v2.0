*From [URT_exit_supply.zip](../files/URT_exit_supply.zip), `URT_exit_supply/README.md`.*

# Do the exits supply the next copy?

The URT shares determine exactly how much first leaves the original supply and when. Three consecutive exits even carry enough information to recover the complete interior loop and the amount present before those exits. A destination is still unspecified. To separate the two issues, sections 1–4 use only the share rule and the original telescoping accounting. Sections 5–6 test proposed ways of connecting copies.

![Conditional transfer comparison](../files/URT_exit_transfer.png)

## 1. What leaves and what remains

The undivided rule is xᵢ + xᵢ₋₁ xᵢ₊₁ = 1. In the interior, two inputs a,b between 0 and 1 with a+b>1 determine the repeating list

    a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b.

Start with supply S₀=M. During each update the previously unexited amount Sᵢ₋₁ splits into Sᵢ=xᵢ Sᵢ₋₁ and eᵢ=(1−xᵢ)Sᵢ₋₁. Thus every finite prefix accounts for M exactly. This is an accounting of first exits. If exited amounts return later they need a separate routing rule. There is no implied destruction of the source location or its share pattern.

Write P for the product of the five shares and P₀=r⁵ for the product at equal shares r=(√5−1)/2. Multiplying the five original relations gives ∏(1−xᵢ)=P². The arithmetic-geometric mean inequality gives P^(1/5)+P^(2/5)≤1, hence 0<P≤P₀≈0.09016994 in the interior.

    S₅ₙ = M Pⁿ
    eᵢ₊₅ = P eᵢ
    sum of exits through update 5n = M(1−Pⁿ).

At least 90.983% exits in the first five steps and at least 99.186% in ten. No finite interior update empties the unexited account exactly. At a zero share it empties at that step. Every five consecutive entries on a complete singular trajectory contain a zero.

The previous excitation measure E=P₀−P has a direct interpretation. For unit starting supply, it is the extra fraction that leaves during the first five updates compared with the equal-share loop. The cumulative difference after n cycles is P₀ⁿ−Pⁿ, which tends to zero. Both loops eventually release the same initial total. E measures earlier release in this accounting. It is not an additional conserved substance on top of the supply.

## 2. Can the exits themselves be a new survivor sequence?

One exact local relation is eᵢ/Sᵢ₊₁ = xᵢ₋₁/xᵢ in the interior. At equal shares eᵢ=Sᵢ₊₁ for every i. This gives the two-step delay from the input Sᵢ₋₁ without fitting a coefficient. The two amounts are equal in size and are different parts of the accounting.

Test the most literal handoff. Could an entire sequence of positive exits already be successive survivor amounts of another URT run, allowing a different starting amount and phase? Its required shares would be

    yᵢ=eᵢ₊₁/eᵢ=xᵢ(1−xᵢ₊₁)/(1−xᵢ).

Their product is P. For every interior URT loop, substitution gives Σxᵢ=3+P. But

    Σyᵢ−Σxᵢ = Σ[(1−xᵢ₊₁)/(1−xᵢ)]−5 ≥ 0.

Those five positive ratios multiply to one. Equality requires all the xᵢ equal. Consequently only the uniform interior loop can directly reuse every exit in order as a new survivor sequence. At the uniform loop yᵢ=r and the previous excitation E is zero. The exact match does not imply the amounts have been routed there. Other pulse processing would be a different hypothesis.

Of 4,851 rational interior examples, 4,734 already contained an increasing pair of exits. The sum identity also excludes the remaining 117. At a boundary an initial zero releases the entire amount in one pulse. A first zero later than the initial step must be preceded by a share of one, hence a zero exit immediately followed by a positive one. This cannot be a sequence of survivor amounts.

## 3. Three pulses determine the original state

Suppose u,v,w are three consecutive positive exits. Write R for the amount left after u, so the initial supply at that point was R+u. The first two shares are forced to be

    a=R/(R+u),    b=1−v/R.

The original rule fixes the third share. Its exit is

    w=(1−v/R)(R−v−uv/R).

On the physical interior R>(v+√(v²+4uv))/2. The two factors on the right are positive and strictly increasing there. Their product increases from zero to infinity. Exactly one R fits any positive triple, so the source amount and the full five-share pattern can be recovered from the exits. Two amounts alone still leave a continuum of R. Recoverability does not instruct another copy to decode the pulses.

audit.py verifies the polynomial identity and reconstruction with rational arithmetic over 24,255 starting phases, then independently inverts just the three pulse values numerically. Maximum absolute share error or relative supply error was below 5 × 10⁻¹⁶. It also checks 500 distinct cyclic boundary examples. The positive-pulse inverse is not applied to a vanishing pulse.

## 4. A measurable delay within the original accounting

For unit initial supply the mean first-exit index is Σ i eᵢ = Σ Sₖ for i≥1 and k≥0. For a fixed starting phase this equals (1+S₁+S₂+S₃+S₄)/(1−P). The equal average over the five possible starting phases is a diagnostic that avoids choosing a preferred phase. Write V=Σ xᵢ(1−xᵢ). Direct substitution, checked by proof.py, gives

    mean index over phases = (9+2V+6P+P²)/[5(1−P)].

Its minimum limit is 9/5 and its maximum is φ². For the upper bound, use V=Σxᵢ−Σxᵢ² ≤ (3+P)−(3+P)²/5. The resulting numerator increases over the allowed range and the denominator decreases. Equality holds at equal shares. The lower limit follows from P,V≥0 and is reached by a binary five-cycle. A specified starting phase need not satisfy these averaged bounds.

The earlier log-coordinate response L=mean[(1−xᵢ)(xᵢ₋₁+xᵢ₊₁)/xᵢ] satisfies V=P(5L+9+3P) in the interior. Thus two loops with identical P can have different internal delays. The loops beginning (2/23,14/15) and (1/15,23/24) both have P=7/460. Their phase-averaged exit indices are 2.061385 and 2.090162. Changing the starting amount scales all exits proportionally and leaves these normalised delays unchanged.

## 5. Can an intact distribution move?

This section explicitly tests the proposed connection. It is not imposed in the derivation above. Label copies by successor order j starting at zero. Give every copy the same current share xᵢ and let each exit reach the next copy on the following update. Call its amount mⱼ. Then

    mⱼ(new)=xᵢ mⱼ(old)+(1−xᵢ)mⱼ₋₁(old).

The amount before copy zero is zero. This convention conserves the total, debits the source and produces actual transfer across copy labels. The graph of destinations and the common update index are extra choices. The scalar split alone is also consistent with collecting exits in one separate account or returning them to the source.

For any nonnegative initial profile of finite positive total and finite variance, normalise by its total. One step is convolution with weights (xᵢ,1−xᵢ) on (0,1). The centre therefore advances by 1−xᵢ and the variance grows by xᵢ(1−xᵢ). This is an algebraic identity for distributed amounts. No random choices are made. After a five-cycle,

    advance = 2−P = (2−P₀)+E
    increase in variance = V.

These formulas were tested with exact rationals on 4,851 loops. Every nonuniform or uniform interior loop spreads. Even at E=0 the distribution advances. At a boundary (0,1,a,1−a,1) the advance is two and the variance increment is 2a(1−a). Exact translation without spreading at every step is possible precisely when each share is zero or one. A nonzero variance increment can never be undone by a later step of this convention.

## 6. The two- and three-step routes

In a binary sequence a zero must have ones on both sides. A one must have a zero on at least one side. Hence the gaps between zeros are exactly two or three steps. Conversely any concatenation of 01 and 011 satisfies the undivided local equation when continued in both directions. Every zero transfers everything under the tested convention and every one holds everything. The entire profile moves one place at each zero.

The repeating pattern 01011 gives two shifts per five updates. In 1,000 updates it advanced an arbitrary four-entry test profile by 400 positions without changing any value. All 2,046 binary words of one through ten gaps passed the exact test with periodic continuation. The theorem covers any number of gaps. If one insists on a binary period of exactly five, it must contain one gap of each length. The undivided local law alone permits other continuations at 0/0.

The divided recurrence is undefined at the singular step. It cannot choose between the two gaps. Even the unit of advancement is conditional. If each new copy restarts at the initial zero of 01011, the same profile moves 1,000 positions in 1,000 updates. With no forwarding it would not move to another copy. This illustrates the missing specification.

The numerical runs also repeated the same updates with seven times the original amount. Every output was seven times larger with the identical normalised motion. No term makes a pace change depend on the amount, and admissible binary gaps can change without a cost specified by URT. This supplies no independently determined inertia or mass. It does not show that mass is zero.

## Reproduction

Run from the unpacked directory with Python 3, assertions enabled, NumPy, SymPy and Matplotlib. The scripts overwrite their local results.

    python3 proof.py
    python3 audit.py
    python3 transfer.py
    python3 plot.py

The interior grid uses a=i/100, b=j/100 for 1≤i,j≤99 and i+j>100. Some inputs can be different phases of the same loop. The exact logarithmic response and waiting time are tabulated in interior.csv.gz and transfer.csv.gz. The conditional simulation records output every five updates in traces.csv and selected full profiles in distributions.csv. The chart illustrates the common-index hypothesis. Numerical test lengths, input examples and plotting choices are not physical parameters.

---
