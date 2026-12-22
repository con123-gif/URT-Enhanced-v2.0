*From [URT_inertia_contact.zip](../files/URT_inertia_contact.zip), `README.md`.*

# URT contact and inertia test

## Outcome

The total link share N is the coefficient connecting a signed copying discrepancy to a change in centre velocity. A disturbance twice as large is needed to reverse twice as much share, in a precise sense given below. For intact finite patterns on the open line, exact copying permits only unit speed in either direction. A stationary or slower centre after a finite intervention implies spreading. The coefficient is dimensionless. The calculation supplies neither a physical impulse nor a rest energy.

![Two ways to track one collision](../files/URT_contact.png)

## Inputs and definitions

The scalar relation y+xz=1 on shares in [0,1] has no separate spatial and temporal variables. This test keeps the previous two-axis interpretation on an open integer line. A spatial row b obeys b_i+b_(i−1)b_(i+1)=1 everywhere. For successive rows a,b,c use

    q_i(b) = b_i+b_(i+1)−1                 link value
    N = sum_i q_i(b)                       total link share
    X(b) = sum_i i q_i(b) / N              centre
    v_in = X(b)−X(a), v_out = X(c)−X(b)    signed velocities
    e_i = b_i+a_i c_i−1                    copying discrepancy
    E = sum_i |e_i|                        absolute error per update.

Use finite, nonempty link support on alternating tails. Exact copying has e_i=0 everywhere. For tests with failures only, retain pair compatibility a_i+b_i≥1 and b_i+c_i≥1. Exact histories already require this. A collision repair is an extra choice. No probability weights or fitted coefficients enter the proof or tests.

## 1. A response coefficient read from local equations

Let m=q_i(b)>0. Since b_i+b_(i+1)≥1 the link weights are nonnegative. A zero forces two adjacent ones. Solving between consecutive zeros gives gaps 010, 0110 or 01s(1−s)10, 0<s<1. The latter two carry one unit, either on one link or on two links two positions apart. Distinct units are separated by at least three positions between nearest active links.

For each active link i one endpoint equals 1, with a zero on its outside. Compatibility at that zero and the neighbouring spatial equations force a_i+a_(i+1)=c_i+c_(i+1)=1. Define the incoming left and right amounts by u_i=a_i+b_i−1 and u_(i+1)=a_(i+1)+b_(i+1)−1, and the outgoing amounts by w_i=b_i+c_i−1 and w_(i+1)=b_(i+1)+c_(i+1)−1. Each pair sums to m. A site with no adjacent active link has zero flow. Applying these statements to both rows of a pair shows that each positive amount moves one link, with N conserved. No unit labels are needed.

At active link i the incoming rightward motion is u_i−u_(i+1) and the outgoing rightward motion is w_(i+1)−w_i. Their difference simplifies to 2(e_(i+1)−e_i). Summation gives

    I = 2 sum_active (e_(i+1)−e_i)
    N (v_out−v_in) = I
    N |v_out−v_in| ≤ 2E.

I can be calculated from local residuals and active link positions without measuring a centre. The bound follows because the site pairs are disjoint. I is a signed mathematical discrepancy. Interpreting it as a physical impulse would be an additional postulate. The appearance of N is also related to normalising a first moment by the total amount.

Over any number of compatible updates the total absolute error to take a right-moving unit-speed train to a left-moving one is at least N. It is attained by returning from a shifted pair a,b directly to a and then translating left. For an unsplit mark the one nonzero error is +1. For a fractionally split unit with link shares 1−t and t the nonzero errors up to reversal of order are (1−t)², −t(1−t), t. Their absolute sum is 1. The intervals for different units do not overlap. The profile is preserved by this externally prescribed reversal. No rule generates the intervention on demand.

## 2. Independent contact test and the ambiguity of identity

Let n marks approach from the left and m from the right, all at speed one. At contact K=n+m marks occupy positions 3j for j from 0 through K−1. At negative integer time t the positions are 3j+t for j<n and 3j−t otherwise. There is no incoming adjustment or spatial wraparound.

At the interface the previous row is 10101 and the current row is 11011. Exact copying would force 0,1,0 at positions 0,2,4 of this core. The two zeros then force a forbidden middle 111 in the next row. This excludes fractional successors too. Thus all proposed outputs below require a repair.

For binary compatible outputs the contact marks are covered by either 10 or 01 in the next site row. All 10 pairs must precede all 01 pairs to avoid 111 across a shared zero. This leaves K+1 outputs. If h marks leave leftwards, their future positions are 3j−t for j<h and 3j+t otherwise. Every triple before and after contact is exact. The count of failed equations at contact and the change in signed motion are

    E = min(n,h) + min(m,K−h)
    I = 2(m−h).

Equal and opposite transfer requires h=m. The original rule has no exact output selecting it. For n>m the least number of failures instead occurs for h=0, with every mark travelling right. For n=m the two extremes tie for that minimum.

Under the h=m repair, track the leftmost n marks and rightmost m marks by position rank. Their centre velocities change by

    Δv_left = −2 min(n,m)/n
    Δv_right = 2 min(n,m)/m.

The contact ratio |Δv_right/Δv_left| is n/m. In particular an incoming one-unit probe changes the centre velocity of the leftmost n marks by −2/n. This uses velocity observations, but equal and opposite transfer was built into the repair.

Now follow shape. For n>1 and m=1, one mark leaves to the left and n marks continue right at speed one. The original leftmost n positions now contain one mark moving left and n−1 moving right. That group spreads. The intact n-mark train continues at speed one, shifted three positions forward from its incoming extrapolation. The single left-moving pulse is shifted 3n positions back from its incoming extrapolation. Nothing in the shares attaches permanent identities to marks. A position-rank velocity change cannot establish recoil of a coherent body.

## 3. Why an intact slower object is excluded

Let M(b)=sum_i i² q_i(b), and let S(b)=M(b)/N−X(b)² be the spatial variance. Every transported amount takes a step of length one. Expand the neighbouring squares at each active link. With I_i=2(e_(i+1)−e_i), this gives

    M(a)+M(c)−2M(b) = 2N + 2 sum_active i I_i
    S(a)+S(c)−2S(b) = 2−v_in²−v_out² + (2/N) sum_active (i−X(b)) I_i.

For exact copying all I_i vanish. The centre velocity v is constant and |v|≤1. Consequently, after exact copying resumes at time zero,

    S(t)=S(0) + t [S(1)−S(0)] + (1−v²)t(t−1).

If |v|<1, variance grows quadratically. At rest its leading coefficient is exactly one. No finite intervention can leave a bounded, stationary or slower freely copying object. At |v|=1 all flow must point the same way and the entire profile translates. This proof concerns the finite-share open-line sector, including arbitrarily many fractional units.

## 4. The cost of keeping a moving pattern together

Take a fixed speed V in [−1,1]. Suppose the occupied links stay within a moving strip of total span B, centred at Vt plus a constant. A physical span here is simply the largest link index minus the smallest allowed one, without counting endpoints twice. For N ordered units define D=B−3(N−1)>0. Then the long-run lower limit of mean absolute copying error satisfies

    mean E ≥ N(1−V²)/D.

For the proof, order the units and subtract 3j from the positions of unit j, with j starting at zero. Adjacent units have at least three links between their nearest occupied indices. The transport preserves rank since transfers are by one link, do not cross, and each unit has total one. This compression leaves every single step unchanged and places the occupied positions inside a strip of span D. Let y_i be a compressed position relative to the moving strip centre at time t and T_t=sum m_i y_i². Expanding the squares for earlier and later copies gives

    T_(t−1)+T_(t+1)−2T_t =
        2N(1+V²)−2VN(v_in+v_out)+2 sum_active y_i I_i.

The left side averages to zero because T is bounded. Both mean velocities tend to V, since the centre remains within a bounded distance of Vt. The last term has magnitude at most 2D E. This proves the inequality. No interpretation of E as energy is needed.

The bound is sharp for a family of moving strips. Move a packed train right for r steps and left for l steps, repeating the schedule, with r,l positive integers. Its measured speed is (r−l)/(r+l). Its compressed moving-frame span is D=2rl/(r+l). Two prescribed reversals per period have average error 2N/(r+l), attaining equality. This is an explicit family of examples. Equality for arbitrary prescribed real speed and span is not claimed. The same coefficient N is recovered from confinement and reversal. Both checks use the same local transport identity. They are not independent evidence of physical mass.

## Replay

Python 3.10+ with assertions enabled. The three numerical scripts use only the standard library and exact integer or rational arithmetic. Matplotlib is optional for the chart.

    python3 contact.py
    python3 response.py
    python3 moving.py
    python3 plot.py

- contact.py enumerates every compatible binary output for 66 packed head-on contacts with 2 through 12 incoming marks, checking the impossibility of an exact continuation independently of the repair. The 638 outputs are in outcomes.csv. probes.csv tests 104 target sizes up to 1,024, with a one-unit probe and separate single-site and rigid reversal checks. The right-moving train has unit speed after every balanced probe in this file.
- response.py uses the earlier states.py generator. It evaluates 690,912 triples on 130 overlapping rational grids. Of 628,574 trials with nonzero signed change, all recovered the exact coefficient N. Of 2,140 triples with exact copying, 444 had subunit centre speed and all had positive variance second difference. Other tests include 632 rigid reversals. response.csv lists counts by grid. Counts include duplicate values across grids and are not independent statistical samples.
- moving.py uses prescribed schedules, then measures speed, range and residuals from reconstructed sites. moving.csv gives 1,183 cases, including 91 stationary schedules. Each returned N from mean E times D divided by 1−V².
- plot.py displays the same balanced four-on-one collision read with different tracking conventions. Colour is an annotation, not a site property.

---
