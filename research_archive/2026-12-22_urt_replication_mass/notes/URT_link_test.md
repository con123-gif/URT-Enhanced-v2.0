*From [URT_link_test.zip](../files/URT_link_test.zip), `README.md`.*

# Can a relationship carry the URT value?

The original equation is y + xz = 1 on consecutive triples of shares in [0,1]. There is no time index independent of the sequence index. The calculation below separates an observable of a link, a replacement for the site share and an independent share attached to each network contact. Only the first calculation needs just the chain equation.

## A split on the links

![Exact link split and the two pairs](../files/URT_link_split.png)

The neighbours of a zero must both equal one. Fix zeros five positions apart and permit additional zeros inside. The interval has the form 0,1,s,t,1,0. Applying the equation to either middle site gives s+t=1. Every s from 0 to 1 works. Changing it does not change any constraints outside. The two endpoints s=0 and s=1 give zero gaps 2 then 3 or 3 then 2.

There is an exact way to read the split on the links. The amount by which adjacent shares sum to more than one is

    q(i) = x(i)+x(i+1)−1
         = x(i+1)[1−x(i−1)]
         = x(i)[1−x(i+2)].

The last two expressions follow from the equations at opposite ends of the same link. They prove q lies in [0,1], even at zeros. On our five links the values are

    0, s, 0, 1−s, 0.

This is an observable of the original sequence. The choice to look at the excess is a definition. The original equation does not say it is an independent energy or a fundamental stored quantity. The sum is fixed for this interval with these endpoints. No general time evolution or global energy conservation has been assumed.

## Exact four-site tests

Gap notation uses 2 for 01 and 3 for 011. The following states are from the preceding exchange search. Add six 3-gaps on each side and join the ends. Indices start at the first zero of the unpadded core.

| Example | A | B | Four changing site indices | Links with q=1 in the core |
|---|---|---|---|---|
| Close | 223232322 | 232232232 | 4,5 and 16,17 | 5,10,15 → 3,10,17 |
| Wide | 2322332232 | 2232332322 | 4,5 and 19,20 | 3,10,13,20 → 5,10,13,18 |

Each changing pair is flanked by 0,1 on the left and 1,0 on the right. The pairs do not share a constraint. Holding every other site fixed, their joint space is exactly (u,1−u,v,1−v) with u and v independently in [0,1]. This square follows by substitution. At the four binary corners the fillings are 0101, 0110, 1001, 1010. The earlier time update selected the alternation 0110 ↔ 1001. The chain equation also admits holding the state fixed and changing only one pair. This statement concerns allowed configurations. It does not assign transition probabilities.

The verification enumerated all 16 binary fillings per case and the 101 by 101 rational grid of splits per case with exact arithmetic. The integer 100 is test resolution only. Every point passed. The positions of q change as shown above and the sum of the four changing link values is exactly two in either example. The unchanged links account for the rest of the full ring sums of 15 and 16. The observable q itself fails the URT share equation on these two rings.

## Could a single number read from each link replace the original share?

Consider the same function F on every ordered adjacent pair, with output in [0,1]. Require its outputs to satisfy URT on every legal binary input. This requirement is a test of whether the observable could itself be another URT sequence. It is stronger than simply recording two sites together.

Write a=F(0,1), b=F(1,0), c=F(1,1). Input 00 never occurs. The repeating 01 gives a+b²=b+a²=1. Subtraction gives (a−b)(1−a−b)=0. Either a=b=r=(√5−1)/2, or a+b=1 and a,b are 0 and 1 in some order. The repeating 011 gives c=1−ab. The only three possible tables (a,b,c) are

    (0,1,1)    read the left endpoint
    (1,0,1)    read the right endpoint
    (r,r,r)    return the constant fixed point.

All three work on all binary inputs. If the link function is unchanged by reversing its endpoints, only the constant case remains. The conclusion is about binary inputs and a universal scalar function of just two endpoints. It does not rule out vector memories, additional history, wider contexts or other output laws.

## Independent shares on the contact network

The saved CSVs contain the earlier chronological contact lists. The standard file is the 32,000-site growth run. The two 8,000-site controls tighten the numerical tolerance or reverse the final tie choice. The i,j,k columns give the earlier contacts. The four seed sites have no incoming transmissions. The six internal seed contacts are excluded throughout.

Test one independent variable per directed contact, with its value shared by every path traversing it. Require the original equation on the three link values of each path i→j→k→l. This placement and sharing convention is an additional hypothesis. It is not a consequence of the one-dimensional rule. The test concerns consistency of simultaneous assignments rather than a dynamical relaxation.

### Step 1. A pair property that passes along a route

Call a pair (a,b) regular here if 0<a,b<1 and a+b>1. For any valid triple a,b,c,

    a+b−1 = a(1−c),    b+c−1 = c(1−a).

Thus (a,b) is regular exactly when a,b,c are all strictly interior, and this is also exactly when (b,c) is regular. This equivalence uses no division.

Make a vertex for each consecutive pair of links and join pairs that overlap as a valid three-link path. The property is equal along each such connection in both directions. Union-find in network.py proves that all these pairs belong to one connected component in each run. Every link occurs in at least one pair. The only cases to check are therefore all regular or all nonregular. This is not an assumption of physical backward travel.

### Step 2. Checking zeros and endpoints

Suppose no pair is regular. Then no valid path triple can have three interior values. Classify each number as 0, I (strictly interior) or 1. The only possible patterns are

    010  011  01I  101  110  1II  I10  II1

These tests are necessary, even without testing exact compatibility between different interior magnitudes. If this relaxed problem has no solution, neither does the original nonregular case. A finite contradiction uses 30 path triples in base_core.csv, also present in the tight run, and 16 in reverse_core.csv. Each line names four sites, hence three link variables. network.py checks the paths exist, removes unsupported domain values and tries every remaining value of a selected unresolved link recursively. Neither core admits a class assignment.

Before the first contradiction, explicit binary assignments exist for the first 50 sites of the standard and tight runs and the first 11 of the reversed run. These are supplied as CSVs. The cores occur by sites 51 and 12 respectively, counting the four seeds. The earlier site-share test failed at sizes 14 and 8 respectively. The prefix result concerns binary assignments. The full graph proof additionally covers arbitrary fractional values.

### Step 3. Two paths impose a fixed point

On regular pairs the original rule determines the invertible update

    T(a,b) = (b,(1−b)/a),    inverse T(a,b) = ((1−a)/b,a).

The standard and tight networks both contain

    0 → 6 → 12 → 14 → 34 → 45
    0 → 6 → 12 → 13 → 14 → 34 → 45.

Both start and finish with the very same pairs of links. The difference is one update. For a starting pair U the ending pair must equal both T³(U) and T⁴(U). Hence it is fixed by T. Its two entries coincide at r and r+r²=1. Invertibility and connectedness propagate (r,r) to every pair. The constant assignment actually solves every equation. On the reverse run the paths are 0→4→5→7→8→9 and 0→4→5→6→7→8→9.

| Run | Directed links | Consecutive pairs | Three-link paths | Components |
|---|---:|---:|---:|---:|
| Standard | 95,988 | 287,856 | 862,947 | 1 |
| Tighter tolerance | 23,988 | 71,856 | 214,947 | 1 |
| Reversed tie | 23,988 | 71,883 | 215,148 | 1 |

No nonconstant link configuration, hence no four-site exchange, satisfies this all-path interpretation on these graphs. This conclusion does not apply if the same contact can carry different values for different incoming histories.

## Replay

Run in the extracted directory with Python 3.10 or later and assertions enabled. The first two commands use only the standard library. Matplotlib is optional for the figure. Results and the small contradiction certificates are already included. The scripts overwrite the generated CSVs and image.

    python3 exchange.py
    python3 network.py
    python3 plot.py

The rational interior check uses 4,851 samples, all of which return after five updates and give distinct results at updates three and four. The fixed point is irrational and not on that sample grid. The algebra, rather than those samples, proves the fixed-point result.

---
