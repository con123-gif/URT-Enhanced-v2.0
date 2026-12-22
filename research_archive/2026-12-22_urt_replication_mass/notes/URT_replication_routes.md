*From [URT_replication_routes.zip](../files/URT_replication_routes.zip), `URT_replication_routes/README.md`.*

# Does copying move a conserved pattern?

A pair of consecutive interior shares carries enough information to reproduce the entire ordered five-step loop. The next pair carries exactly the same pattern shifted by one place. This establishes transmission of information. It does not establish that a finite amount has left one location and arrived at another.

## 1. What follows from the share equation

Write a,b for two successive shares. The local rule y+xz=1, applied to a triple x,y,z, fixes

    T(a,b) = (b,(1−b)/a)
    T⁻¹(a,b) = ((1−a)/b,a).

For 0<a,b<1 with a+b>1 the successive shares are

    a, b, (1−b)/a, (a+b−1)/(ab), (1−a)/b.

The following two are a,b. The maps are mutually inverse on this domain and T⁵ is the identity. Since 5 is prime, a loop has period five unless all its shares equal r=(√5−1)/2. Any adjacent pair recovers the whole loop with its starting phase.

The five-share product can be read from just two shares.

    P(a,b) = (1−a)(1−b)(a+b−1)/(ab)
    P(T(a,b)) = P(a,b).

The previous dimensionless excitation E=r⁵−P therefore has exactly the same value on every neighbouring pair of a valid chain. This fact is independent of the choice of increasing or decreasing function of P. More generally any invariant of T is constant along the chain by definition.

This gives a direct test of localisation. If one adjacent pair is in the equal-share state, every pair connected by the interior recurrence is in that same state, forwards and backwards. A nonuniform interior patch cannot have an edge joining it to a uniform background along that chain. A single run of this recurrence has no separate index for changing the contents of an earlier position. Keeping only the latest pair gives a moving record. Retaining all earlier pairs gives many records of the same information. Adding their E values would count the overlapping records as separate stores without justification.

### Checking the zero boundary

If a chain contains zero, its neighbours are ones. For example, the sequence can continue in blocks (0,1,a,1−a,1), (0,1,b,1−b,1), with arbitrary a,b in [0,1]. More generally a zero forces another zero no more than five places away on either side of a two-sided valid sequence. When the free share is 0 or 1 a nearer zero can appear. Every five consecutive entries on such a sequence have product zero. At (0,1) and (1,0) the product is evaluated from the full block or by continuity, never by division by zero. A change of the free share can be localised to a block, yet the product detects no change, and the equation permits any next free share. A stored pattern can be continued by choice through a zero. The rule does not force its transmission.

### Executed checks

transport.py verifies 4,851 rational starting pairs and 24,255 exact one-step reconstructions. They are test inputs, not necessarily different orbits. It also checks 10,201 pairs of zero blocks, including 10,100 with different free shares. Every checked block pair obeys the local equation and has zero product in every five-entry window.

## 2. What the earlier replication experiment adds

The original placement description is in the header of original_growth.py. R1 keeps unit contact to an origin, R2 excludes overlap and R3 maximises preserved contacts. These are rules for where copies appear. They do not specify a scalar state at a site, how an update is timed, which earlier contact supplied a pattern, or that a source is depleted.

As a separate test I replayed the earlier three-dimensional construction from grow.cpp. The four initial sites form a tetrahedron. All triples capable of a unit-sphere intersection are considered, including triples with no mutual contact. Ties use distance to the seed rounded to nine places, then enumeration order. The alternative run reverses the last tie. The primary tolerance was 10⁻⁹ and the tight check used 10⁻¹⁰. These are implementation choices. Neither a three-dimensional space nor the tie convention is derived from the five-share rule. original_growth.py documents the earlier restricted candidate choice and is not run here.

In the recorded 32,000-site experiment, 95,994 unit contacts were recovered independently from the coordinates. Each added site had three earlier contacts. An earlier contact is a possible route, not proof that any particular site transmitted a share. The three output coordinate files were byte-identical to their respective archived runs. All old locations remain in the graph when a site is added.

## 3. The same graph gives two different answers about phase

Consider testing a transmission from one of the four seed sites. Use the chronological direction on each contact to a later addition. The seed sites begin separately, with no transmissions assumed within the tetrahedron. No weights, propagation speed or mixing are assigned. We count all possible routes and keep their possible phases separately. The three conventions below are alternative interpretations tested for compatibility. The equation alone does not require any one of them.

- By contact, each traversed edge advances the pattern once. A route of length L carries Tᴸ. The phase is L modulo five.
- By birth, each addition anywhere advances the continuing sequence once. Define b(i)=0 on the seed, then 1,2,… on successive new sites. An edge i to j represents b(j)−b(i) updates. Their sum telescopes to the same birth difference on every route.
- By unchanged copying, each site receives exactly what the earlier site held. No phase advances during this copying operation.

For any route all three preserve the entire cyclic pattern and its product. The contact convention gives different answers for the actual ordered pair. For example, the graph contains 0 to 7 and 0 to 4 to 7. A state u would arrive as Tu and T²u. Equality requires u=Tu. More strongly, if the same lossless map F is used on each edge and both routes are required to agree at the same event, F(u)=F(F(u)) and injectivity imply u=F(u). Even choosing a forward or reverse step on each edge cannot solve a triangle for a nonconstant period-five loop. If different arrivals are allowed at different events, this equality is unnecessary.

![Five witnessed routes](../files/URT_routes.png)

At site 33, after 30 additions beyond the four seed sites, routes from site 0 with lengths 2,3,4,5 and 6 realise all five phases. The explicit paths are in standard_witness.csv. Counting births gives the same phase on all five. No physical clock is needed for the arithmetic. Treating births as the clock is an extra convention.

| Run | Sites reached from seed 0, including source | More than one phase by contacts | All five phases by contacts | More than one phase by births |
|---|---:|---:|---:|---:|
| Standard 32,000 | 31,996 | 31,989 | 31,936 | 0 |
| Tighter tolerance 8,000 | 7,996 | 7,989 | 7,936 | 0 |
| Reversed tie 8,000 | 7,996 | 7,993 | 7,987 | 0 |

Each route is counted as a possibility. These numbers do not describe a superposition, a simultaneous collision or an energy measurement. graph.py propagates bit sets of path lengths modulo five from each seed separately. transport.py checks the result by propagating exact pairs from site 0 for six nonuniform inputs, including two with identical P but different internal arrangements. Results for at least one of the four seeds in paths.csv have a different denominator from the seed-0 counts in clocks.csv.

## 4. Movement and resistance to movement

The part of a transfer that can be tested without a force law is whether the original site changes when a new copy receives the pattern. The placement algorithm only adds sites. It contains no source debit, erasure, handoff or redistribution of shares. Even if an existing source keeps applying T, P remains fixed. If all retained copies are credited with a separate full E, the total would increase with their number. Nothing in the rules selects an allocation of one global budget among these copies. This is why preservation of shape along a route does not on its own show transport of a finite localised amount.

Changing the initial product never changes the eligible paths, reachable sites or number of replication steps for the same path. For all six inputs, the greatest minimum path length from site 0 was 24 contacts and the longest directed route was 71 in the standard run. The graph is computed independently of the share data. That independence explains the result and is a limitation of this test. It does not measure zero mass. There is no rule relating a change in direction or a handoff to a change of state or a required cost. Internal response to deforming a loop is a separate question. Neither inertia of a moving pattern nor mass is fixed by the supplied rules.

## Replay

Run from this directory with Python 3, NumPy, SciPy, Matplotlib, Bash and a C++17 compiler. The included CSV files allow skipping the first command. Keep assertions enabled. Replaying replaces the local outputs.

    bash grow.sh
    python3 graph.py
    python3 transport.py
    python3 clocks.py
    python3 display.py

The routes files encode phase sets as five-bit strings. The rightmost bit is phase zero. A set bit means at least one eligible route has that phase. The witnesses use zero-based site numbers. No external repository or network access is needed.

---
