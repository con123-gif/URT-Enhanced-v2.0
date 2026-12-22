*From [URT_copying_proof.zip](../files/URT_copying_proof.zip), `README.md`.*

# Does copying generate the four-site exchange?

The one-dimensional rule is y + xz = 1 for every consecutive triple, with values in [0,1]. It describes one sequence. To test replication we need to specify how copies share values. We tested two ways of reusing precisely this equation with no fitted coefficients. Neither identification of positions is an axiom of the scalar recurrence.

* On a regular grid, applying the equation along each coordinate axis forces a single profile copied by translation. Its zero layers have up to four diagonal orientations in three dimensions.
* On the saved network, imposing it on every path of two contacts in birth order with one share per site forces every share to equal (√5−1)/2 in the three runs tested.

Neither produces the earlier local exchange. Both restrictions matter. A path-dependent share, a chosen subset of paths or an open finite patch is a different problem.

## 1. Exact proof on a full or periodic grid

![Four diagonal orientations](../files/URT_diagonals.png)

Consider an unbounded square grid or a periodic grid lifted to it. Write L,R,U,D for the four neighbours of the same centre X. The four corners of its 3 by 3 block are shared. Using the equation through the centre gives

    LR = UD = 1−X.

Applying it through each of the four neighbours along the side of this block gives

    (1−L)(1−R) = product of the four corners = (1−U)(1−D).

Expand and cancel to obtain L+R = U+D. Therefore the two pairs have the same sum and product, so they are the same unordered pair, including at zeros and repeated values. No division was used. In particular the previous and current rows determine the next value if a legal extension exists.

    X(i,t+1) = X(i−1,t) + X(i+1,t) − X(i,t−1).

The sum rule alone would allow more histories. The product also has to hold.

### Why local choices cannot turn independently

Set U=X(i,t+1), R=X(i+1,t), L=X(i−1,t) and D=X(i,t−1). Put F(i,t)=R−U and G(i,t)=L−U. The sum identity transports F and G on opposite diagonals.

    F(i,t)=F(i−1,t−1),    G(i,t)=G(i+1,t−1),    F(i,t)G(i,t)=0.

A nonzero F and a nonzero G on the same parity of i+t would meet at a grid point, contradicting their zero product. Hence on one parity at least one of F and G vanishes everywhere. Suppose it is F. At a centre of the other parity the two neighbouring equalities F(i−1,t)=F(i+1,t)=0 say that the horizontal neighbours of R equal the corresponding horizontal neighbours of U. The original equation forces R=U there too. The argument for G is identical. Thus on the whole grid either F vanishes or G vanishes, or both do. The only possibilities are

    X(i,t)=f(i+t)   or   X(i,t)=f(i−t),

where f is any legal one-dimensional sequence. Conversely both constructions work. On an indefinitely continued row of finite periodic width, forward diagonal rays of the same parity also meet by winding around the ring. The same argument applies from row one onward and the sum identity fixes row zero. A finite patch, or a one-sided trajectory of infinite width where rays can separate forever, need not satisfy the global classification.

Taking t as a generation number, the profile advances by one position per generation, preserving every internal spacing. A constant or alternating profile cannot distinguish the two signs. This is a precise form of persistent propagation under the grid hypothesis. It does not specify physical time, a transported energy, or the cost of a change in direction.

### Three dimensions

Take f(x)=X(x,0,0). The plane result applied to the x,z plane at y=0 and then to each x,y plane gives

    X(x,y,z)=f(x + a(z)y + b z),   a(z), b in {−1,+1}.

Each adjacent z slice must differ by a shift of plus or minus one in x at every fixed y. If a changes across a step, the difference of the two arguments is b±2y. Choose y giving 3b. Equality to a shift of plus or minus one would imply a period of 2 or 4 for f. Every period-four URT row already has period two or one because positions two apart have identical neighbours. In those cases signs are immaterial. Otherwise a is constant. This proves the four possible forms f(x±y±z). The orientations cannot mix in a single nondegenerate solution. In the diagram, each shaded section is one representative layer for a profile with f(0)=0. Other layers are omitted.

### Executed checks

rings.py generated every legal binary row at each width from 2 to 26 with labelled positions. Every consecutive row pair with no vertical 00 was tested by searching all possible next rows using the product equation. Iterative pruning removed pairs with no unlimited continuation. Of 65,234 candidates 35,822 extended at least once, and the 12,178 surviving pairs were exactly the shifted ones. The search did not use a preferred direction. Counts include rotations and shorter repeated periods.

axes.py independently stacked legal rows into planes, then planes into periodic cubes, checking the equations before comparing with the prediction. Across side lengths 2 to 9, all 160 binary cubes were diagonal profiles. At side 5 there were 20. Separately, 4,851 rational interior starting pairs gave five-step profiles. All 32 ways of assigning the two neighbour values across the five sites of each profile were tested with exact fractions. Only the two consistent shifts survived, counting distinct outputs. The proof also covers real and boundary values.

The earlier update exchanges the middle two gaps of 322323 or 323223. Digits here count spacing between binary zeros. The two four-site examples have cores 223232322 to 232232232, and 2322332232 to 2232332322. With their original six 3-gaps of padding on each side, neither pair of states is related by any cyclic translation. Skipping a fixed number of copy generations cannot produce the exchange.

## 2. The independently grown contact network

The input CSVs are the prior 32,000-site run and the 8,000-site tight-tolerance and reversed-tie controls. Coordinates and parent indices are included. For every recorded contact from older site i to younger j and then from j to k impose

    x(j) + x(i)x(k) = 1.

Each site carries a single real share regardless of its route. The four initial sites have no incoming paths. No seed-to-seed transfers are included. This is a simultaneous consistency test on the network. The placement code itself contains no such share update. In particular the proof is not a time simulation relaxing to the golden ratio.

### A small certificate of the result

In the standard and tight runs the sites A,B,C,D = 0,4,7,10 form all four ordered triples. Use a,b,c,d for their values. The constraints are

    b+ac=1,   b+ad=1,   c+ad=1,   c+bd=1.

The middle two give b=c. Then b(1+a)=b(1+d)=1, so a=d and b=1/(1+a). Substitution gives a(a²+a−1)=0. In [0,1] there are only two solutions, (0,1,1,0) and (r,r,r,r) with r=(√5−1)/2.

The first solution forces site 11 to zero by the path 4 → 7 → 11. Then the path 0 → 11 → 13 gives 0+0×x(13)=1, impossible. On the reversed run the initial four are 0,4,5,6. The path 4 → 5 → 7 forces 7 to zero on the exceptional branch and 0 → 6 → 7 contradicts it. The surviving value r satisfies the original equation on every triple.

If two positions of a triple equal r the third must be r, since 1−r=r² and r is nonzero. force.py checks the relevant path incidences and propagates this equality. All 32,000 sites were fixed through the 287,856 available two-contact paths. Both 8,000-site controls also closed fully. Each proof CSV records one witness triple per newly fixed site after the initial four. The network result is proved for these particular recorded graphs, not every conceivable growth order.

network.py separately enumerates binary labels in birth order. The first impossible prefix sizes were 14, 14 and 8 for the standard, tight and reversed networks. These are site counts including the four initial sites.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The tests need only the standard library. NumPy and Matplotlib are optional for regenerating the illustration. Run in the extracted folder. The scripts overwrite their respective result tables.

    python3 rings.py
    python3 axes.py
    python3 force.py
    python3 network.py
    python3 visual.py

The associated logs and data are included. The two models test what it means to repeat the rule. They do not identify a unique physical law for how a copy inherits a share.

---
