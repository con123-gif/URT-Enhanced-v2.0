*From [URT_confinement_test.zip](../files/URT_confinement_test.zip), `README.md`.*

# URT on the open line | A sharp cost of confinement

The earlier golden split minimised the copying error among two-phase stationary exchanges of one unit. Remove the period restriction and a different result appears. Confinement to four consecutive links costs at least 1/3 per update on long-run average. A six-step return attains the bound. Free travel can have zero error. The proof permits real shares, irregular motion and arbitrarily long histories.

![A six-step return and comparison of costs](../files/URT_confinement.png)

## What is measured

Use the previous two-axis reading of URT on an integer line. The scalar rule alone does not identify an independent copy index. The site shares b_i in each row satisfy b_i+b_(i−1)b_(i+1)=1, exactly, with each share in [0,1]. Three consecutive copies a,b,c define

    q_i(b) = b_i+b_(i+1)−1
    e_i = b_i+a_i c_i−1
    E = sum_i |e_i|.

Here q is a link value, nonnegative since q_i=b_i(1−b_(i+2)). E measures departures from exact copying. Choosing absolute values is a diagnostic carried forward from the earlier audit. No physical work, energy, mass or probability law is assumed. The theorem bounds every history in the specified class. A separate test of minimising E does not imply nature selects a minimum.

Take rows with alternating tails. A finite error sum requires opposite phases on successive tails. There is no periodic spatial boundary. Saying the pattern remains inside W consecutive links constrains where q may be nonzero. It supplies no walls, reflections or external force.

## 1. A single unit at any width

Let sum q=1 at every copy, with all nonzero q in links 0 through D=W−1, D≥1. Then

    liminf over T→∞ of (E_1+...+E_T)/T ≥ 1/D.

This result needs no bound on the shift between successive rows, no binary restriction, no extra direction balance and no assumption of a repeating cycle.

**Shape of one row.** A zero forces ones on both sides. Applying spatial URT gives three possible gaps up to and including the next zero, namely 010, 0110 and 01s(1−s)10 for 0<s<1. They contribute link totals 0, 1 and 1. A one-unit profile P(L,t) therefore has sites 0,1,1−t,t,1,0 from L−1 through L+4 and alternating tails. Its two possible link positions are L and L+2 with values 1−t and t. Both have the same parity. Opposite tail phases on consecutive rows imply opposite link parities.

**The second moment.** Define M(b)=sum_i (i−D/2)² q_i(b). It includes both the location and internal spread of the pattern. For each link i of the current parity define d_i=e_(i+1)−e_i. Then

    M(a)+M(c)−2M(b) = 2 + 2 sum_i (2i−D) d_i.             (1)

The sum on the right uses all indices of that parity. This is exact even for incompatible jumps between the three rows.

To see it, let F_b(j) be the cumulative link share up to j, inclusive. For i of the current parity,

    b_i=1−F_b(i−2),    b_(i+1)=F_b(i),
    a_i=F_a(i−1),      a_(i+1)=1−F_a(i−1),

and likewise for c. Substitution cancels the product terms and gives

    d_i=F_b(i−2)+F_b(i)−F_a(i−1)−F_c(i−1).

The first two terms are the cumulative shares through i−1 of two copies of b shifted left and right. Thus d_i is their cumulative difference from a and c. Passing from cumulative sums to point values uses the difference between the squared distances at i+1 and i−1, equal to 2(2i−D). The two shifted copies have total second moment 2M(b)+2. Subtracting yields (1). The same argument with the first moment X=sum_i i q_i gives X(a)+X(c)−2X(b)=2 sum_i d_i.

All d_i outside 0 through D vanish. The pairs (i,i+1) in the sum are disjoint, so sum |d_i| ≤ E. Consequently

    M(a)+M(c)−2M(b) ≥ 2−2D E.

Sum over T updates. The second differences telescope to two end differences. M lies between 0 and D²/4. Division by 2DT proves the bound, with a finite-time correction of at most D/(4T). Equivalently, if every update were exact, the second difference would be 2 forever, impossible for bounded M. Even a finite total of initial errors cannot keep this pattern confined indefinitely.

**Attainment.** Set one binary mark at positions 0,1,…,D,D−1,…,1 and repeat. Spatial sites are given by P(position,0). At each turn exactly one original copying equation fails by +1. Every other update is exact. There are two turns per 2D updates. This proves sharpness. A repeated six-step return on four links is an example of the minimiser. The theorem does not select a particular width, create a wall or force the motion to reverse.

## 2. Several units and crowding

For N units take the same alternating tails and require compatibility a_i+b_i≥1 on each consecutive pair at every site, including during disturbed steps. This is necessary for exact copying, and is an additional restriction on the permitted repairs. It was unnecessary in section 1. For D=W−1−3(N−1)≥1 the sharp long-run lower bound in this class is

    N/D.

**Why the units can be tracked.** Each nontrivial gap is one unit with one or two occupied links, internally spaced two apart. The next unit's nearest occupied link is at least three links away. For consecutive rows define v_i=a_i+b_i−1. At any active link i of b with m=q_i(b), one end site equals 1, the other m. The outside zero beside that 1 forces a 1 there in a, hence a_i+a_(i+1)=1 by spatial URT. Thus v_i+v_(i+1)=m. A site with no active adjacent link contributes no v, since it is a zero or an isolated 1. These facts apply with a and b interchanged. Each positive v joins one occupied link of a to an adjacent occupied link of b. It cannot join the same link because a_i+a_(i+1)=1 there. The order is preserved since there is no crossing of these one-link transfers. Each unit has total one in both rows, so matching by cumulative order gives the same unit rank throughout.

For the current link i define incoming shares v_i from the left and v_(i+1) from the right, and outgoing shares w_i=b_i+c_i−1 to the left and w_(i+1) to the right. Direct substitution gives

    e_(i+1)−e_i = m−v_i−w_i.

Twice this difference is outgoing signed motion minus incoming signed motion on that link. The minimum amount that must change direction there is its absolute value. Hence the total forced to reverse is bounded above by E. This is a bookkeeping consequence of the compatibility and spatial equations, without declaring a physical momentum.

**The space available.** Subtract 3j from every occupied position of the unit of rank j, with j starting at zero. Each shifted position lies between 0 and D. Each transfer still moves one link. In these coordinates sum the squared distances from D/2, weighted by q. Expanding the two adjacent squared distances gives

    M(a)+M(c)−2M(b) = 2N + 2 sum_active (2(i−3j)−D)(e_(i+1)−e_i).

Active site pairs are disjoint. The same telescoping argument applies with 0≤M≤ND²/4 and yields N/D. A binary train at positions x,x+3,…,x+3(N−1) with x travelling back and forth between 0 and D costs N errors per turn, attaining the result. If D=0 the fully packed arrangement has no compatible next move inside the window.

For contrast, the prior direction balance J(a,b)=sum_i a_i(b_(i+1)−b_(i−1)) weights each signed incoming motion by m. Indeed the difference between sum m(v_i−v_(i+1)) and J is sum q_i(b)(b_i−b_(i+1)), which telescopes to zero. Therefore

    J(b,c)−J(a,b) = 2 sum_active q_i(b)(e_(i+1)−e_i).

This identifies the exact extra cancellation needed to preserve J at a failure. The scalar equations do not make that cancellation compulsory.

## 3. Release the golden exchange

Start with the earlier phases a=P(0,g), b=P(−1,1−g) with g=(3−√5)/2. Seek a spatially legal next row compatible with b, without imposing a rhythm or a confining region. At every zero of b the next row must equal one. The alternating tails fix the exterior. On the four sites between the two zeros around the profile, the row must take the form u,1−u,1−w,w with uw=0 as follows from spatial URT. Thus the complete choices are

- P(0,t), 0≤t≤1−g, in the original four links. The nonzero candidate residuals are g, (1−g)(1−t)−g, gt. The first one alone costs g. The total is minimised at t=g where the middle term vanishes, giving 5−2√5 on every repeated update.
- P(−2,1−t), 0≤t≤g, allowing a share outside the region. The candidate residuals are g−t and 1−2g. Their sum is uniquely minimised at t=g and equals √5−2. This next row is b shifted left one step. Repeating the shift gives zero further error forever.

Since √5−2 < g, the least absolute error for the next step uniquely favours release. The first branch includes the phase predicted by optimisation within the original two-copy family. The second shows why a restricted optimum cannot be read as an independent trapping mechanism. A six-step binary motion inside the box uses different starting data from the golden exchange.

## 4. Verification and replay

Run in this directory with Python 3.10 or newer and assertions enabled.

    python3 audit.py
    python3 release.py
    python3 plot.py

The main audit uses only the standard library. The release calculation uses SymPy. Plotting uses Matplotlib.

- states.py constructs open-line rows and reconstructs the sites from the link values. A state for the graph search is a pair of rows, with all permitted next rows considered. Complementary tails are checked even if both boundary sites are ones in the finite window.
- audit.py verifies the moment identities in integer arithmetic and tests the conjectured minimum by an independent graph calculation. Each edge is assigned integer weight D times the scaled error minus N times the squared grid denominator. The program searches for a negative cycle without assuming any period. Once distances stabilise it checks the potential inequality on every edge, excluding cheaper cycles of any length on that grid. A separate binary construction attains the bound. See grids.csv and audit.log for 183 grid tests with 617,930 triple checks. The grids overlap. They cover one through four units. All-real claims use the proof above.
- cycles.csv contains 114 explicit examples through 16 units and 174 links. Read link and site rows as strings to retain leading zeros. For one unit the grids with require_compatibility=0 permit arbitrary internal jumps between opposite tail phases. Multiple-unit tests require compatibility.
- release.py verifies the golden equations symbolically and records the first ten steps in release.csv and release.log. The continuation after release is an exact translation.
- The calculations address dimensionless copying discrepancies. They establish neither physical energy nor inertial mass, and supply no spontaneous formation mechanism.

---
