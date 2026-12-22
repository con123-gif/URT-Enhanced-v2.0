*From [URT_open_line_test.zip](../files/URT_open_line_test.zip), `README.md`.*

# A four-link exchange on an open line

One localized unit can alternate between two mirror arrangements forever under a specific extension of URT. A small nonzero direction balance moves that unit, and reversing the sign reverses the drift. Its two active link values generally vary during travel. The stationary example uses four consecutive links over two phases. The earlier binary example used two separated pairs on an eight-site ring. Keeping the two examples distinct matters.

![Link values and measured centres](../files/URT_open_line.png)

## What is assumed

The scalar rule on consecutive shares is y + xz = 1 with each share in [0,1]. Keep the previous two-axis experiment. Each row b is a spatial copy on the integer line, with b_i+b_(i−1)b_(i+1)=1. A triple of successive rows a,b,c would copy exactly if b_i+a_i c_i=1 everywhere.

Use the link observable q_i(b)=b_i+b_(i+1)−1, its total Q, and its first moment X=sum i q_i when Q=1. Each q_i is nonnegative since q_i=b_i(1−b_(i+2)). Take a single localized unit on alternating tails as the initial sector. For consecutive rows require a_i+b_i≥1, necessary for a past exact copy since 1−b_i is then a_i times a share. We keep this requirement in the extensions. A full pair of rows is the initial condition.

The direction balance is J(a,b)=sum a_i (b_(i+1)−b_(i−1)). This sum has only finitely many nonzero terms on the profiles used here. Interchanging the two rows negates J. For the compatible alternating tails the endpoint terms in summation by parts cancel since the two rows are complementary on both tails.

**Conditional law.** Keep spatial URT exact. Where exact copying has no solution, choose the compatible next row conserving J. Below, existence and uniqueness on the whole single-unit sector follow from the equations. No fitted coefficient is used. Keeping J through a blocked step is an extra principle. The original scalar recurrence alone determines neither the grid nor this completion.

## Why J is relevant

For exact copies, a_i c_i=b_(i−1)b_(i+1). Applying URT to the four sides of a 3 by 3 patch gives (1−a_i)(1−c_i)=(1−b_(i−1))(1−b_(i+1)) since both sides are the product of the four corners. Subtracting gives

    a_i+c_i = b_(i−1)+b_(i+1).

Multiplying by b_(i−1)−b_(i+1) and summing gives J(b,c)−J(a,b)=0. On the line the boundary terms cancel because each alternating tail has the same sum of squares over two consecutive positions. Exact copying thus preserves J. At fixed b it also preserves distances between previous rows, since differences are simply negated. These two properties give independent extensions and need not agree for fractional rows.

## From a spatial row to one coordinate

Starting at a zero, the next zero either gives 010, 0110, or 01s(1−s)10 for 0<s<1. This follows by applying the spatial rule successively. The gaps contribute 0, 1, 1 to Q. Thus a localized single unit has one nontrivial gap. Its sites from L−1 to L+4 are

    0, 1, 1−t, t, 1, 0       with 0 ≤ t ≤ 1.

The tails alternate. Its link values are 1−t at L and t at L+2, so X=L+2t. The parity of L and X together specify the profile. At an endpoint the two choices of L with the same parity give identical rows. Successive rows change parity.

Here is a direct compatibility check. Set L=0 temporarily. At each zero of b the row a must be 1, fixing both alternating tails. Write a_0=u and a_3=w. Spatial legality at 0 and 3 gives a_1=1−u and a_2=1−w. The other two equations require uw=0. Compatibility gives 0≤u≤1−t and 0≤w≤t. Hence the only possible previous or following rows have centre Z=1−2u+2w in [X−1,X+1]. Every point in this interval works. This also proves that the single localized unit remains compact under any spatially legal compatible update. The spatial restrictions already confine it to at most two nonzero links at each instant. This does not test stability to arbitrary extra units or arbitrary corruptions of sites.

## Unique continuation and motion

With b fixed, let F(Z)=J(b,c) for the compatible row at Z. Restoring general L, direct substitution gives

    F(Z) = 1−2t + h (Z−L−1)
    h = 1−t for Z≤L+1, and t for Z≥L+1.

At t=0 or 1 the zero-slope branch has zero length. F is strictly increasing on the allowed interval and ranges from −H to H, where H=(1−t)²+t². Thus for previous centre Y and incoming J, the unique outgoing centre is

    Y=F⁻¹(−J),    Z=F⁻¹(J).

Reversal follows by swapping Y and Z. The endpoints are the two exact travelling shifts. Indeed at sites where b=1 and a,c both have a positive share exact copying would fail. If a_0>0 then c_0=0, so c_1=1. Exact copying at 1 forces a_1=t and a_0=1−t, giving an endpoint. The other end is symmetric. If a_0=a_3=0, exact copying requires c_1=t and c_2=1−t, forcing t(1−t)=0. Again only an endpoint works. The extension agrees with every exact transition in this sector.

When J=0, Z=Y. Applying the result at each step returns the previous row indefinitely. If J is nonzero the sign of Z−Y equals the sign of J. In fact

    |J| ≤ |Z−Y|/2 ≤ min(1,2|J|).

For j=|J| and m=max(t,1−t), if j≤|1−2t| the separation is 2j/m. Otherwise it is (j+1−2t)/(1−t)+(j−1+2t)/t. Subtracting 4j from the latter yields (j−1)(1−2t)²/[t(1−t)]≤0. The lower bound follows because slopes never exceed 1. Thus every nonzero imbalance causes unbounded travel on the line. An initially stationary exchange has no restoring force keeping its position fixed under a change in J. Changing only its initial location or choosing another compatible zero-J pair leaves two-phase repetition.

## The mirror split

Ask for reflection about site 1 to exchange the phases of a stationary unit on links −1,0,1,2. Their four values in order are

    A = (0, 1−p, 0, p)      B = (p, 0, 1−p, 0).

The requirement of mirror-related phases selects a special member of the stationary family. Inserting the corresponding sites gives J(A,B)=2p²−4p+1, where the arguments denote the site rows. Setting this to zero leaves exactly p=1−1/√2 in [0,1]. The centres alternate between 2−√2 and √2−1. Their mean is 1/2. No initial imbalance is necessary for this internal exchange. Two compatible initial rows are still specified, and no attraction or spontaneous formation from a uniform state has been shown.

The unmodified copying equation fails on three sites at each step. Its three residuals b_i+a_i c_i−1, in one order, are

    1−1/√2,    1/√2−1/2,    3/2−√2.

All three are positive. There is no cancellation. No energy or physical mass has been identified.

## Prediction for small imbalances

Let V(J) be the long-run displacement per copy. In this extension

    lim as J→0 of V(J)/J = 1/ln(2).

For |J|<1/2 every centre is admissible since H≥1/2. On a fixed parity layer the next-centre function is continuous, increasing and commutes with translation by two. On its two branches it is L−1+(1+J)/(1−t) or L+3−(1−J)/t. The formulas match at the joint and the neighbouring cells match at their endpoints. Composing two steps gives an increasing lift of period two. For every iterate the supremum and infimum of its displacement differ by at most two by monotonicity and periodicity. The suprema are subadditive and the infima superadditive, so their ratios to the iterate count have a common limit. This gives V, independent of the starting centre.

Here is the small-J estimate. At the middle row put m=max(t,1−t). The previous and following centres satisfy Z−Y=2J/m+O(J²) uniformly. This follows directly from the two separation formulas above, since in the crossing case |1−2t|<|J|. At J=0 the previous centre has its own m_prev=1/(2m), by substituting F⁻¹(0) into the opposite parity profile. For small J this relation changes by O(|J|) uniformly, since the inverse branch used near J=0 has slope bounded independently of t. Thus Z−Y=4J m_prev+O(J²).

On the previous parity layer define W by W'(Y)=1/(2m_prev(Y)). Its derivative is Lipschitz, positive and periodic with period two, and its integral over one period is 2 ln(2). Consequently W(Z)−W(Y)=2J+O(J²) uniformly, and W(Y)−Y ln(2) is bounded. Summing over two-step updates and taking the long-run mean gives V(J) ln(2)=J+O(J²). The logarithm comes from integrating the position-dependent speed. Calling J a physical momentum would require independent justification.

## An independent test of uniqueness

Another possible completion forbids enlarging the sum of absolute site differences between any two inputs with the same current row b. In the single-unit interval that distance is exactly the absolute difference between centres. The exact endpoints exchange. Distances to those two endpoints therefore force Z=2X−Y. This gives constant centre velocity. A stationary mirror exchange then has p=1/4, where the incoming J=1/8 and the outgoing J=−1/8. The two principles disagree. Of the 1,056 rational input pairs tested they produced different answers on 930. The mirror split is conditional on preserving J.

For binary rings, in contrast, nonexpansion alone forces the earlier block balance rule, even with simultaneous collisions. A mark is a pair of adjacent ones. A compatible incoming row has 1 at every current zero, 0 over every isolated one, and 10 or 01 over each mark. Group touching marks spaced three apart. In each block the 10 choices come first because 01 followed by 10 would put 111 across a shared zero. A block of m marks is determined by the count k of leading 10 choices. Full cyclic packing permits only uniform choices. Different separated blocks are independent. Distance is twice the sum of absolute differences of the counts.

Every corner, choosing k=0 or m separately per block, has an exact output that complements each count. For an opposite pair of corners the two distances from any input sum to the corner distance. Nonexpansion and the triangle inequality force equality at both outputs. They also force every coordinate on which the corners agree to stay at its shared output value. Thus even if any spatially legal binary output was allowed it must be compatible. Comparing distances to corners differing in just one block now forces k to become m−k there. This is exactly the earlier block rule. It preserves all distances at fixed b. This proof needs the new condition on blocked transitions. The exact rule by itself gives no output there.

## Replay and audit

Use Python 3.10+ with assertions enabled. Run in this directory. The first two scripts use only the standard library. The symbolic check uses SymPy. The optional plot uses NumPy and Matplotlib.

    python3 binary.py
    python3 line.py
    python3 mirror.py
    python3 chart.py

- binary.py intersects distance bounds around exact outputs, searching all legal binary rows, without imposing J. It then compares the result with the earlier code in dynamics.py and original.py. Widths 2 through 26 cover 65,234 labelled inputs, including rotations, with 29,412 blocked. All 65,234 outputs are unique and match the earlier extension. It also checks 931,426 ordered input comparisons. See binary.csv and binary.log.
- line.py uses rational arithmetic on 1,056 pairs, checks the current directly on sites and searches the indicated rational grid for exact successors and nonexpanding choices. The proof addresses all real inputs. See rational.csv. A further 1,000 trajectory updates use exact fractions. The drift test then uses floating point at twelve J values for 200,000 updates each. See drift.csv and line.log. It reduces coordinates modulo two while counting full turns for precision. The profile lives on an open line. There is no ring.
- mirror.py checks the two profiles and original residuals independently using symbolic algebra. See mirror.log. chart.py uses the inverse rule for 400 updates, changing J through the initial pair with the same current phase. It plots the average centre of consecutive copies.

---
