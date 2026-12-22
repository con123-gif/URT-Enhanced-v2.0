*From [URT_direction_balance_audit.zip](../files/URT_direction_balance_audit.zip), `README.md`.*

# Does URT force direction balance at a failed copy?

## Result

Exact copying conserves the signed balance J. Some incoming histories have no exact continuation. They expose a missing equation for collisions. Continuing after a failure requires choosing which constraint to relax. The calculations below make that choice explicit whenever a continuation is drawn. The unmodified model has persistent travel but supplies no physical mass measurement.

![Three open-line histories](../files/URT_collision_choices.png)

## 1. Scope and the exact identity

The scalar rule is y + xz = 1 on consecutive shares in [0,1]. The spatial line and the copy index come from the earlier two-axis interpretation. Both are kept so the previous experiment can be audited. The scalar equation alone supplies no separate copy clock or spatial motion.

Let a,b,c be consecutive rows on the integer line. Each row satisfies b_i + b_(i−1)b_(i+1)=1 with the same requirement on a and c. Exact copying requires b_i+a_i c_i=1. Define

    q_i(b) = b_i + b_(i+1) − 1
    Q(b) = sum q_i(b)
    J(a,b) = sum a_i [b_(i+1) − b_(i−1)]
    D_i = a_i + c_i − b_(i−1) − b_(i+1)
    e_i = b_i + a_i c_i − 1.

The examples have alternating tails with consecutive rows complementary there. All the displayed sums below have finite support, and boundary terms from summation by parts cancel because each pair of tail positions contains one 0 and one 1.

With exact copying, a_i c_i = b_(i−1)b_(i+1). Also (1−a_i)(1−c_i) = (1−b_(i−1))(1−b_(i+1)) since both sides equal the product of the four corners of the 3 by 3 block. Subtracting yields D_i=0 without division, including at a zero.

For arbitrary spatially legal triples the signed change is exactly

    J(b,c) − J(a,b) = sum [b_(i−1) − b_(i+1)] D_i.

This follows by shifting the index of the first sum and telescoping the difference of squares. The right side vanishes for exact copies. Once exact copying is impossible, the requirement that this weighted sum still vanish is an extra equation. It is not obtained by algebra from the remaining spatial equations. No counterexample here claims to violate conservation while satisfying every original equation.

## 2. An actual collision from an exact past

A binary mark is a link 11. Other sites alternate. At copy t≤0 put the two marks at t and 3−t. The incoming directions are opposite and J=0. At t=0 the previous and current rows on sites 0 through 4 read 10101 and 11011. Exact copying would require c_0=0,c_2=1,c_4=0. The zeros force c_1=c_3=1 by spatial URT. The middle three ones are impossible since 1+1×1=2. Fractional shares elsewhere cannot remedy this.

For a binary repair retaining spatial URT and avoiding vertical 00, the compatible cores are 10101, 01101 and 10110. The surrounding alternating tails are forced by the zeros of b. For t≥1 the three mark pairs are as follows.

| Core | Positions | Outgoing J | Failed copying sites at t=0 |
|---|---|---:|---|
| 10110 | −t, 3−t | −2 | 0 |
| 10101 | −t, 3+t | 0 | 0 and 4 |
| 01101 | t, 3+t | 2 | 4 |

Every failure is +1. In each history all other triples are exact. Beyond the collision each mark translates one step per copy, with alternating background between them. The one-way cases are rigid shifts. In the separating case the two one-mark regions separate and their alternating tails agree. The code checks 1,000 earlier steps, the collision, and 1,000 later steps in each branch, evaluating every triple that can differ from the exactly alternating tails.

A deterministic repair that gives a single answer, treats reflections identically and depends only on the symmetric input pair must choose the middle row of the table. The input is invariant under reflection i → 4−i, which interchanges the other choices. This explains why the symmetric outcome is compelling for this particular event. Equivariance plus existence of a single repair are additional requirements. The symmetry of a relation with no solution cannot supply an output. Even minimising the number of failed equations would favour the two one-way branches here. The calculation neither minimises violations as a law nor assigns any probability to the branches.

## 3. How much freedom is left with a single unit?

A single localised unit Q=1 has a representative row P(L,t) with entries 0,1,1−t,t,1,0 on sites L−1 through L+4 and alternating tails. The link shares are 1−t at L and t at L+2. Thus X=sum i q_i=L+2t. This description is exhaustive for one unit on alternating tails because consecutive zero gaps can only be 010, 0110 or 01s(1−s)10 with 0<s<1. Substitution gives the three forms and their respective link totals 0,1,1.

Consecutive rows must have a_i+b_i≥1 for an exact history. Retain this compatibility when measuring repairs. With b=P(0,t), the neighbouring row on sites 0 through 3 must be u,1−u,1−w,w. Here uw=0, 0≤u≤1−t and 0≤w≤t, from spatial URT and compatibility. The tails are fixed. Its centre is Y=1−2u+2w in [X−1,X+1].

Exact continuation forces Y=X±1. For example, if u>0 the copying equation forces c_0=0, hence c_1=1. The equation at site 1 forces u=1−t. The reflected argument applies if w>0. If u=w=0 the equations force c_1=t and c_2=1−t. Spatial legality of c then requires t(1−t)=0. In every case the next row is the same travelling shift, because D_i=0 fixes c uniquely. Thus a single exact unit travels forever at speed +1 or −1 site per copy. It has no exact rest state in this sector. The direct test tried the unique candidate from D_i=0 on 1,056 rational input pairs. It continued 64 and rejected 992. The proof covers the real intervals.

For a simple blocked pair take a=P(0,1/2), b=P(1,0), c=P(0,r). Both starting centres equal 1 and J(a,b)=0. All compatible outputs are given by 0≤r≤1. Direct substitution gives

    e_1=(1−r)/2,   e_2=r/2,   all other e_i=0
    J(b,c)=2r−1,   sum |e_i|=1/2.

Thus the entire range [−1,1] of outgoing balances has the same total absolute error. Only r=1/2 preserves J. Only r=0 or 1 allows an exact next update. This particular blocked pair cannot itself have been reached by an exact past in the one-unit sector. Section 2 supplies an independent example with an exact past.

## 4. A sharp lower bound for the earlier rest vibration

The following comparison measures departures from the product equation. The sum of absolute errors is a diagnostic, not an energy postulate. The comparison is restricted to compatible one-unit period-two histories on an open line. It does not concern every possible nonperiodic state or multi-unit pattern.

Up to translation and reflection, write the two phases as A=P(0,p) and B=P(−1,1−r), with p,r≥0 and p+r≤1. This covers the two branches in section 3 by reflection. Their consecutive four links read (0,1−p,0,p) and (r,0,1−r,0). Directly,

    J(A,B)=2(1−p)(1−r)−1
    R = [p+r + p²+r² + |(1−p)²−r| + |(1−r)²−p|]/2.

R is the average over the two updates of the sum of the absolute copying errors at all sites. The phases need not initially be mirror images.

**If J is preserved**, antisymmetry gives J=0, hence (1−p)(1−r)=1/2. Set S=(1−p)+(1−r). Replacing the absolute values by their signed arguments gives R≥1−p−r+p²+r²=S²−S. Since S≥√2, this is at least 2−√2. Equality is attained only at p=r=1−1/√2, where the signed arguments are positive. Thus the 29.29% and 70.71% split is the unique minimiser up to the stated symmetries under this extra constraint. At least 0.585786 units of total absolute error per update on average must persist indefinitely. This is a repeated per-copy discrepancy, not a one-off start-up cost.

**Without requiring J**, set T=p+r. Taking the two possible common signs inside the absolute values and using p²+r²≥T²/2 gives

    R ≥ max(1−T+T²/2, 2T−1).

On [0,1] the first term decreases and the second increases. Their intersection is T=3−√5. Equality is achieved uniquely at p=r=(3−√5)/2, yielding R=5−2√5 ≈ 0.527864. J then alternates between ±(√5−2). This split has less total error and still fails exact copying. An independent integer grid evaluated 501,501 pairs, finding the best grid point at p=r=0.382. A separate set of 1,001 exact rational zero-J pairs checked the constrained formula.

## 5. Inertia and mass tests

**Unforced persistence.** Exact one-unit solutions preserve shape and direction, but all have |velocity|=1. The magnitude of J is (1−t)²+t², ranging from 1/2 to 1 at that same speed. No family of near-rest exact solutions exists here to define a response at rest.

**Two local errors between exact waves.** Take rows P(−1,t), P(0,t), P(1,s), P(2,s) with 0≤s<t≤1 and extend as exact rightward waves before and after. The middle two updates each have just one residual at site 2 of size t−s. Direct evaluation gives

    J_after − J_before = 2(t−s)(1−t−s).

The long-run speeds before and after are both +1. The same two residuals can raise, lower or leave J unchanged as the initial split varies. For example, take t−s=1/4 and t=1/4, 5/8 or 1. The respective changes are +3/8, 0 and −3/8. This is a controlled comparison with disturbed copies, never a physical impulse. All 820 pairs on a grid of spacing 1/40 were tested. The formula is exact even for arbitrarily small nonzero changes.

**Matched initial data under two extra rules.** Both extensions are reversible and agree with every exact one-unit update. One keeps J. The other keeps X−Y, the previous displacement, by setting the next centre Z=2X−Y. The latter is also the unique continuation that does not increase distances between previous centres at fixed X, since exact copying exchanges the two endpoints X±1. To calculate the former, at b=P(L,t) the outgoing balance for centre Z is 1−2t+h(Z−L−1) with h=1−t on the left of L+1 and h=t on the right. This is increasing on the allowed interval. Inverting at the incoming J gives the unique equal-J repair.

For the same initial centres Y=3/8 and X=1/2, with L=0 for the current row, J_in=−1/32. The equal-J rule gives Z=7/24, with mean velocity about −0.04511 over 400,000 copies. The other gives Z=5/8 and velocity +1/8 forever. Even the direction depends on the repair. For X=0,Y=−0.001 the respective speeds are approximately 0.001443 and 0.001. The earlier low-speed ratio J/V approaching ln(2) describes one particular extension. Neither a physical impulse nor a physical energy has been derived. The ratio is insufficient to identify mass.

## Reproduction

Use Python 3.10 or later with assertions enabled. Run in the extracted directory. The two tests use only the standard library. The plot requires Matplotlib. The included line.py is the earlier profile and continuation helper. Only its functions are imported.

    python3 collision.py
    python3 test_balance.py
    python3 plot.py

See collision.log and two_patterns.csv for the three branches. test.log, exact.csv, fork.csv, shocks.csv, constrained.csv and extensions.csv cover the other results. In extensions.csv the displacement rule is evaluated analytically. The equal-J mean uses floating-point iteration with a winding count, and the initial states and first steps use exact fractions. The trial values and grid sizes are numerical controls. No coefficients were fitted.

---
