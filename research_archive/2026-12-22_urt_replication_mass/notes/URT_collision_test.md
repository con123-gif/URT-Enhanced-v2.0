*From [URT_collision_test.zip](../files/URT_collision_test.zip), `README.md`.*

# When four links exchange in URT

**The short result.** Exact URT applied across space and between copies forbids a changing two-phase link pattern, even with fractional shares. At a head-on meeting, the original update has no solution. We can extend the update to preserve direction balance in each group that meets. In this binary extension the smallest repeating exchange occupies eight sites. Four links then alternate forever. The larger basic patterns have 14, 20, 26, … sites. The size rule follows from the order of the moving links.

![Two phases of the eight-site pattern and a larger-ring control](../files/URT_collision.png)

## Scope and inputs

The scalar URT rule is x(i) + x(i−1)x(i+1) = 1 for shares between 0 and 1. The earlier direction experiment applied it on two axes, a spatial row and a succession of copies. We keep that interpretation. A ring of N sites imposes periodic boundaries. For three rows a, b, c in order define

    spatial law       b_i + b_(i−1) b_(i+1) = 1     on every row
    copying residual  e_i = b_i + a_i c_i − 1        exact copying requires e_i = 0
    link value        q_i(b) = b_i + b_(i+1) − 1
    link total        Q(b) = sum_i q_i(b)
    direction balance J(a,b) = sum_i a_i [b_(i+1) − b_(i−1)].

Indices start at 0. A binary row is legal precisely when 00 and 111 never occur, including across the boundary. Its marked links are 11 pairs. A compatible pair of binary rows is spatially legal with no common zero. Exact copying requires this condition. We retain it in the extension.

The earlier 1/4 reversal threshold concerned the least possible peak residual in a different experiment with a single moving mark and any number of intermediate rows. A residual is an equation error. It supplies no transferable quantity here. We use no fitted coefficients. The two-axis interpretation, initial rows, binary restriction for the extension, boundary and extra collision condition are explicit choices. No measured energy, time, inertia or mass enters the calculation.

## 1. An exact obstruction, including all real shares in [0,1]

First suppose the site rows alternate a,b,a,b,... under exact copying. Each site obeys b+a² = a+b² = 1. Subtraction gives (a−b)(a+b−1)=0. Thus a=b=(√5−1)/2 or the two entries are 0 and 1 in either order. If one spatial site is the interior value, the product of its neighbours equals the square of that value. Both neighbours must then be the same interior value. Otherwise the two rows are binary complements. Legality of both excludes both 00 and 11, so the links are all zero.

Could the sites have a longer period hidden by the links? For two legal rows x,y giving the same links, d_i=y_i−x_i alternates in sign. If any d_i is nonzero they are all nonzero. Subtraction of the two spatial laws gives

    x_(i−1) + x_(i+1) = 1 + d_i.

Hence x_(i+4)=x_i. In a four-periodic row, sites i and i+2 have the same two neighbours, so the spatial law makes x_(i+2)=x_i. The same holds for y. The only legal two-periodic rows are the constant interior row and the two alternating binary rows, by the calculation above. Only the last two give equal links for distinct rows, and all their links vanish. An alternating binary row forces the next row to be its complement under exact copying, since every zero requires ones above and below and those ones fix all intervening sites.

Therefore any nonconstant period-two link cycle would give a nonconstant period-two site cycle with changing links, which we just excluded. This argument applies to arbitrary ring sizes and to the line. It addresses exact two-phase repetition of the full link profile.

## 2. What happens when two marks meet

Take an even ring N ≥ 8. In the current row b there are marks at 0 and 3 and zeros at −1, 2 and 5. Elsewhere the row alternates. The previous row a has marks at −1 and 4. On sites 0 to 4 the two rows read

    previous a    1 0 1 0 1
    current  b    1 1 0 1 1

Exact copying demands c_0=0, c_2=1, c_4=0. Spatial legality forces c_1=c_3=1 alongside the zeros. The three middle entries would be 111, which violates the spatial law. Fractional shares elsewhere cannot fix this contradiction.

Now allow copying errors at contact while retaining c_i=1 wherever b_i=0. This compatibility condition is necessary for a subsequent exact step and is explicitly imposed even at consecutive collisions. The surrounding alternating tail is fixed. The only possible spatially legal candidates on sites 0 to 4 have the form

    p, 1−p, 1, u, 1−u       with (1−p)u=0 and 0 ≤ p,u ≤ 1.

All have Q=2. Their outgoing J is 2−2p−2u. Keeping the incoming J=0 forces p=1,u=0, hence c=a. This bounce violates copying at 0 and 4 by +1 each. The errors add. There is no cancellation. We have made no claim about the least error if earlier rows can be reshaped.

There is another way to select this same binary bounce. With b fixed there are three possible compatible previous rows and three possible next rows. Two inputs already have different exact outputs, for the two directions of joint travel. A bijection that keeps those outputs must pair the last input with the last output. This forces the same bounce at an isolated two-mark meeting. Keeping Q alone permits all three choices.

## 3. A specific extension to many simultaneous meetings

Consecutive marks have odd separations of at least three. Group marks into maximal blocks separated internally by three, cutting at gaps of five or more. A ring packed entirely at spacing three is a single cyclic block.

In a compatible previous row a, each b zero has a one above it. A single b one flanked by zeros therefore has a zero above it. Each marked pair in b must have either 10 or 01 above it. Write v_i=a_i−a_(i+1) on the marked link i. Then J(a,b) equals the sum of v_i because the coefficient of a_i vanishes away from marked pairs. The signs within a block are a run of pluses followed by a run of minuses. A minus followed by a plus would produce 111 in a. The outgoing signs w_i=c_(i+1)−c_i obey the opposite ordering. A cyclic block at full packing has uniform signs.

**Additional condition.** Preserve the sum of the signs separately for each touching block. The ordering then forces the outgoing list to be the reverse of the incoming list. This rule is unique under that condition. In a mixed block this can require knowing the entire block. No claim of a strictly nearest-neighbour implementation is made.

For uniform signs this is exact copying. In a mixed block exact copying would require w_i=v_i on every marked pair, incompatible with the outgoing order. Reversing the list instead changes 2 min(number of pluses, number of minuses) signs, each giving one residual +1. Every mark moves one link in its outgoing direction. Reversing time exchanges the two lists with their signs negated and reconstructs the incoming row. Thus the extension is reversible and conserves Q and J. On a finite ring reversibility also prevents attraction into the cycle from a different state.

Reversibility alone leaves some larger encounters ambiguous from N=11 onward in the census. Even reversibility plus global J leaves an ambiguity at N=16. The group condition is substantive.

## 4. Why the sizes are 8, 14, 20, 26, …

In a changing two-phase link cycle, each nonzero link profile fixes the site row by section 1. A return c=a therefore requires w=−v. Since w reverses each block, every block must contain as many pluses as minuses. Write its length as 2k with k ≥ 1. Each block splits into halves, the left half moving left and the right half moving right. The central spacing opens from three to five. The gap between neighbouring blocks decreases by two.

For the following phase to return, each new block must also balance. A gap wider than five would remain a break, leaving a half with no opposite half on that side. Thus every gap between blocks must be five. Each new block joins one half from each neighbour. Their sizes must agree for balance, so all blocks have the same k. The distance from one block start to the next is

    d = 3(2k−1) + 5 = 6k + 2.

Conversely, a row made by repeating 110 exactly 2k times then appending 10 has those spacings. Take its other phase by shifting d/2 positions. In the first row the marks begin at 0,3,…,6k−3. In the shifted row they begin one link left of each of the first k positions and one right of each of the last k, modulo d. They therefore implement the required balanced split in both phases. A ring can repeat the same motif r times, so N=r(6k+2).

No mark can stay on the same link between compatible rows, since 11 in both would force a common preceding zero. Thus 4kr links change. Exactly four changing links requires k=r=1 and N=8. The two site rows are 11011010 and 10101101. Six sites change. The link rows are 10010000 and 00001001. Reading the adjacent pairs of links (7,0) and (3,4) gives 0110 and 1001. These are two separated pairs of links. Their four-digit arrangement depends on the displayed order.

With just two marks on a larger even ring the same initial contact sends them apart. They meet around the other side after (N−6)/2 updates. On the infinite line they separate. The ring is essential to the repeated encounters. The family result describes complete two-phase cycles of the binary extension, with no inference of spatial trapping in an open medium.

## 5. Executed checks and reproduction

Run from this directory using Python 3.10 or newer, with assertions enabled. The numerical checks use only the standard library and exact integers. The optional plot uses NumPy and Matplotlib.

    python3 original.py
    python3 dynamics.py
    python3 alternatives.py
    python3 cycle.py
    python3 family.py
    python3 chart.py

- original.py and rings.csv reproduce the earlier exact binary baseline. Counts include translations and repeated patterns.
- dynamics.py and census.csv check 65,234 compatible ordered pairs over N=2 through 26. Of these 35,822 have one exact update and 29,412 have none. The extension matches all exact updates and reverses on every pair. There are 170 isolated head-on inputs. The global_ambiguous column counts choices with the same global J before requiring agreement with any exact transitions.
- repeated.csv checks 14 sizes for 2,500 steps each, including the 26-site history in timeseries.csv. The last column of timeseries.csv counts failed copying equations.
- alternatives.py enumerates legal rows on grids of denominators 1 through 5 for five ring sizes. Of 6,585 candidates counted across grids, 175 pass the compatibility test. Each of the 25 setups has one compatible choice with incoming J preserved and no exact successor. See fractional.csv. The analytic argument covers all real shares. alternatives.csv counts middle rows admitting blocked inputs and tests uniqueness of bijective completions fixing every exact transition.
- cycle.py generates example8.csv and cycles.csv. Read the bit strings as text to preserve leading zeros.
- family.py compares the actual sets of ordered states against the formula for every width 2 through 26, then verifies 500 constructed examples through 3,010 sites. See family.csv and family.log. The large examples are direct checks of predicted cycles, not exhaustive searches.
- chart.py draws URT_collision.png. Its lower panel shows the region around the two marks over six updates of a 26-site ring.

---
