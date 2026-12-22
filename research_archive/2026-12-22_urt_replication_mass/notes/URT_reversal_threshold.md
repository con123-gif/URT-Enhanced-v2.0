*From [URT_reversal_threshold.zip](../files/URT_reversal_threshold.zip), `README.md`.*

# A sharp reversal threshold for one three-step gap

## What the result says

Start with the binary URT pattern that alternates everywhere except for one extra 1, giving a single gap of three between zeros. Take two successive copies one position apart, initially moving right. Every spatial profile must obey the original equation exactly. Between copies we measure departures from that equation. We ask how large the largest single departure must be in order to reach a leftward copy pair. The number of intermediate copies is unrestricted. Intermediate shares may be any reals in [0,1].

**The minimum peak error is exactly 1/4** on the infinite line and on each odd periodic ring of size at least 7. No additional constraint on the sum of the shares is needed there. The five-site ring has the same threshold if the total link value is kept at one. Without this extra restriction, the five-site infimum is zero. Perfect copying still cannot turn the initial pattern.

![A reversal with peak error one quarter](../files/URT_turn.png)

The copying geometry is the two-axis interpretation from the earlier direction experiment. The original scalar equation alone does not supply a spatial index, an independent clock, or a law of disturbances. We chose the maximum absolute residual in the original normalization as a diagnostic. A change of normalization would change its numerical value. No parameter was fitted. The result is a mathematical obstruction to reversal in this model. It does not give a force, work, mass, spontaneous turn or a prediction for the irregular three-dimensional network.

## Definitions

For each spatial row b require b(i)+b(i−1)b(i+1)=1. For three successive rows a,b,c define

    e(i) = b(i) + a(i)c(i) − 1.

Take the largest absolute e over sites and transitions. All other rows must remain spatially legal, even during an intervention. The link quantity q(i)=b(i)+b(i+1)−1 is nonnegative because it equals b(i)[1−b(i+2)]. Let Q be its sum. For a finite row of width N, Q=2 sum(b)−N. On the infinite line only finitely many q are nonzero in the histories reached below threshold. The raw infinite sum of the shares is not used.

## 1. The shape of legal profiles

A zero forces a one on both sides. Starting at a zero, the next zero is either two, three or five sites away. The complete blocks including the next zero are

    010          0110          01 s (1−s) 10,    0 < s < 1.

This follows by substitution. The three cases contribute respectively 0, 1, 1 to Q along their links. In the last case the nonzero link values are s and 1−s. Replacing the two fractional entries by the nearer binary pair 01 or 10 preserves legality and Q. A tie at one half can be resolved either way, keeping the two entries complementary.

Every row with zeros and Q=1 therefore consists of a single three-gap or a single fractional five-gap within an alternating background. Write it as F(j,s) with an origin j. The local form from j through j+4 is

    0, 1, s, 1−s, 1

and it continues with 0,1,0,1 on the right and with the alternating sequence before j. On an odd ring the remaining N−5 entries are repetitions of 01. Include 0≤s≤1 to cover binary endpoints. The only potentially nonzero link values are s at j+1 and 1−s at j+3. Rounding the profile as above places the start of its three-gap at j+2 or j.

A spatial row with no zero also has no one. It repeats after five positions by direct iteration of the equation. With initial values a,b the five entries are a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b. Their sum equals 3 plus their product P by substitution. Thus a strictly interior five-site row has Q=1+2P>1. On a ring of size coprime to five, an interior row must be constant, with value r=(√5−1)/2.

## 2. Why the link total stays fixed below the threshold

Consider an infinite line or odd N≥7. Suppose b is F(j,s) and every vertical residual has magnitude less than 1/4. At each of its zero positions a(i)c(i)>3/4. Hence c(i)>3/4.

The next row c must have a zero. Otherwise it is five-periodic. On a ring of size not divisible by five it would be the constant r, which is below 3/4. On the line or a ring of size divisible by five and at least 15, the alternating part of b includes at least five zeros in succession spaced by two positions. These hit all five residues modulo five. All values of c would be greater than 3/4, violating the spatial equation.

Round the fractional blocks of c as in section 1. Its rounded entries at the designated zeros of b must be ones. Each intervening two-step interval forces a zero in the middle to avoid 111. In the exceptional five-step interval from j to j+5 the rounded row must have exactly two interior zeros. One would require a run of three ones and three would force adjacent zeros. The three allowed interior zero position pairs relative to j are (1,3), (1,4) and (2,4). The resulting row has one three-gap, beginning at j+3, j+1 or j−1 respectively. Consequently Q(c)=1 before rounding too. No conservation assumption was made in this argument.

If c is F(k,u), its rounded three-gap begins at k or k+2. Thus its origin shift k−j lies in {−3,−1,1,3}, modulo the ring size when applicable. The initial shifted pair is in this family. Induction covers all subsequent rows with residuals strictly below the threshold. On the five-site ring we impose Q=1 separately and test every possible shift.

## 3. An exact finite certificate for real-valued rows

The next step is a computer-assisted proof using integer bounds. It covers continuous intervals and arbitrary numbers of steps. It does not infer the threshold from a sampled mesh.

Divide the range of s into the four closed intervals [i/4,(i+1)/4], i=0,1,2,3. The endpoints can belong to either box. A pair of profiles is represented by (i,d,j), where i,j specify the two intervals and d is the displacement of the origin. A triple of profiles connects (i,d,j) to (j,h,k). Put the middle origin at zero.

At every spatial position let [a,A],[b,B],[c,C] be bounds on the three shares measured in quarters. Monotonicity of multiplication on nonnegative shares places 16e in

    [ac+4b−16, AC+4B−16].

Reject a transition if any such interval misses the open interval (−4,4). Remaining transitions form an overestimate. Correlations between positions have been discarded, which may add false possibilities but never removes a real one.

On the line, all origins lie from −3 to 3 relative to the middle one. Outside positions −3 through 7 the three alternating sequences automatically obey the vertical equation. On odd rings N≥11 the same 11 positions give identical values to the line since the offsets into any of the three templates range only from −6 to 10. For negative offsets, adding odd N lands on the correct alternating tail. Thus the line test also bounds every such ring. Widths 5, 7 and 9 are independently checked by testing every displacement modulo N and every site.

The four possible initial boxes (i,1,i) include every exact rightward copy of F. A breadth-first search of all retained transitions reaches 14 pair boxes. None is a leftward copy (i,−1,i). In fact the reachable set is disjoint from its time reverse. If an endpoint has multiple representations the test includes all choices. In particular, one can choose matching representations for the first and final exact pairs. A direct one-step turn can likewise choose the shared middle representation consistently. This proves the lower bound for any finite duration. The certificate is in certificate.py, bounds.csv and universal_certificate.csv.

### Persistent direction

On the line assign the two integer labels p and q from potentials.csv to the 14 reachable boxes. These labels are bookkeeping variables separate from the link quantity. For each retained move from state v to w with shift h, the program checks

    2h−1 ≥ p(w)−p(v)       and       3−2h ≥ q(w)−q(v).

Both labels lie between −3 and 0. Summing for T steps bounds the net origin displacement between (T−3)/2 and (3T+3)/2. The centre of the one unit of link value is j+3−2s, so its displacement differs from that of the origin by at most two. Its lower limiting average speed is therefore at least half a site per copy, with upper limiting average at most three halves. These bounds need not be optimal. Temporary backward moves are allowed. Reversing the initial direction reverses the conclusion. The line proof applies to the infinite chain with this one defect, without treating coordinate wraparound as motion.

## 4. A reversal attaining the bound

Use these nine successive rows, with entries shown as (origin, s).

    (0,0), (1,0), (2,1/4), (3,1/2), (4,3/4),
    (3,1/2), (2,1/4), (1,0), (0,0).

The final pair reverses the initial pair. One can attach perfectly translating copies before and after. Every spatial row is exact. The only nonzero vertical residuals, listed by position for the seven middle rows, are at

    {4}, {4,5}, {5,6}, {5,7}, {5,6}, {4,5}, {4}.

Their values are all +1/4 on the line. Indices are reduced modulo N on the rings. Outside the finite region the background alternates exactly. For N≥9 the same local substitution works without interference, and the smaller widths are checked directly. The code also checks 53 finite widths including 1001. The example proves that the peak bound is attained. It does not minimize the sum of squares.

Every successful reversal in the proved class has a sum of squared errors at least 1/16 because at least one error has magnitude 1/4 or larger. The optimal sum of squares has not been determined.

## 5. Why five sites were different

The previous gradual reversal used the legal five-site profile (1−b²,b,1/(1+b),1/(1+b),b) with b increasing from zero to r and then decreasing while the shift direction reverses. At r the total Q rises from 1 to 10r−5 = 1.1803398875. The raw sum of shares rises from 3 to 5r. These are different percentage changes. The earlier calculation for unrestricted five-site profiles remains valid. It cannot be used as a fixed-Q comparison. At fixed Q=1 the interior path is excluded. On the longer one-gap backgrounds the subthreshold argument excludes this path directly.

## Reproduction and scope

Run with Python 3.10+ and assertions enabled. The proof itself needs only the standard library. The numerical exploration and prior control use NumPy. The chart also uses Matplotlib.

    python3 certificate.py
    python3 discovery.py
    python3 compare.py
    python3 chart.py

The CSV tables are included. discovery.py searches five-site fixed-Q grids with Dijkstra's algorithm. Its max score is the square of the peak error, so 1/16 means a peak of 1/4. Its sum score is the total squared residual. Numerical mesh size is a diagnostic. It is not a coupling or an input to the mathematical rule. compare.py uses the prior fade.py for the unrestricted control. Running the scripts regenerates the tables and chart.

The result is for one isolated three-gap in the stated geometry. Interacting defects, free spatial errors, alternative normalizations and physical dynamics are outside the proof.

---
