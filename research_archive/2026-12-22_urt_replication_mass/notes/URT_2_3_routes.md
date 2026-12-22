*From [URT_2_3_routes.zip](../files/URT_2_3_routes.zip), `area_energy/README.md`.*

# Can the area of the URT loop generate and confine energy?

Run `python3 check.py` with Python 3.10 or later in this folder. All
checks use exact integers and fractions in the standard library. The
earlier area proof and functions are included in URT_loop_area.py.
The sample sizes have no role in the mathematical conclusions.

## The area counts completed three-step returns

Use x[i]+x[i-1]x[i+1]=1 and 0 ≤ x[i] ≤ 1. For a cyclic list plot
P[i]=(x[i],x[i+1]). Write A for the absolute value of the signed
polygon area with multiplicity. The shoelace formula gives

    A = (1/4) sum_i (x[i-1] - x[i+1])^2.

This formula follows by expanding the squares and relabelling a cyclic
sum. It measures variation in the record. It contains no mass, time
interval, work, or supplied amount. A coordinate plot is a diagnostic.

At each zero the two neighbours equal 1, so this summand vanishes.
In the two-step excursion 0,1,0 the middle entry has equal neighbours
and contributes zero too. In 0,1,1,0 each of the two middle entries
contributes 1/4. All sequences made by joining such excursions satisfy
the bare rule, since each join has the triple 1,0,1. Therefore

    A = (number of three-step excursions)/2.

This is exact for every closed record of these two routes. A trace of
n successive alternating laps has signed area magnitude n/2 counted
with multiplicity. Its geometric footprint is the same triangle with
ordinary area 1/2. Neither convention implies that energy is building
up. The first counts traversals. The second describes the outline.

## Is that area conserved?

The conditional five-step continuation repeats the same word, so
every individual alternating lap has area 1/2 forever. That is exact.
The bare equation alone also allows any number of alternating laps,
followed by the repeated word 0,1 forever. Each subsequent two-step
loop then has zero area. No later visit to a three-step path is required.

This result does not depend on comparing different record lengths.
Ten steps can contain two alternating laps (area 1 with multiplicity)
or five two-step returns (area 0). They start and end at the same
ordered pair (0,1), and one record can legally follow the other.
Even among individual five-step loops, (0,1,0,1,1) and (0,1,1/2,1/2,1)
can be joined in either order. Their areas are 1/2 and 1/4. A rule
which adds continuous continuation through zero would disallow these
switches. Keeping the distinction between the two rules matters.

## Can the area drive the motion as a conserved energy?

There is a separate obstruction to a continuous interpretation. It
applies if one asks for a continuous path of legal five-share states
with fixed area joining a phase to its shift. Continuity of a physical
interpolation is a test here. The original recurrence is discrete.

At a state with a share equal to 1/2 rotate the indices to put it first.
Let y be the next share. Solving the five equations gives the list

    (1/2, y, 2(1-y), (2y-1)/y, 1/(2y)),     1/2 ≤ y ≤ 1.

The lower bound on y follows from the third entry being at most 1.
This keeps all denominators positive. Substitution gives

    1/4 - A = (1-y)(2y-1)(10y²-3y+5)/(8y²) ≥ 0.

The quadratic factor is strictly positive. In check.py the identity
is also checked at 1,001 rational values. After multiplication by
8y², the difference of the two sides is a polynomial of degree at
most four, so even five distinct checks suffice for that identity.

A phase shift from (0,1,0,1,1) to (1,0,1,1,0) changes the first
coordinate from 0 to 1. Every continuous interpolation through legal
states must therefore visit A ≤ 1/4, while both ends have A = 1/2.
Consequently A alone cannot be the conserved energy driving such a
continuous motion inside the same state space. The argument also
rules out an injective redefinition of A for that purpose. It applies
even away from zero. With the first pair (1/10,99/100), all five
shares are strictly between zero and one. Its area is 800021/2420000
which exceeds 1/4. A one-step shift crosses the same threshold.

The discrete shift can jump between phases without such a path. The
bound does not rule out another energy law, an extra degree of freedom
or a different dynamics outside these exact states.

## Can geometry supply the original transported quantity?

The supplied accounting divides any incoming I into xI and (1-x)I.
On either short route the entire amount exits at the first zero. At
zero input all amounts stay zero even when the area is maximal. Direct
feedback of exits would return exactly I on either route, so any number
of compositions preserves I. That identification is an extra connection
in the accounting. A two-step route alone would do the same with area 0.
The return test is thus independent of whether the area is positive.

As a regular-limit check set z strictly between zero and one. The word
(z,1-z²,z,1/(1+z),1/(1+z)) solves all five equations. As z decreases to
zero its area tends to 1/2, while the fraction continuing through the
whole lap is z²(1-z)/(1+z), which tends to zero. See positive.csv.

These results reject area as a source of positive supply under the
stated split and disprove a general guarantee of indefinitely recurring
nonzero area under the bare rule. A physical interpretation as localised
energy would require a relation between the shares, energy and space.
The bare rule does not identify such a relation.

---

*From [URT_2_3_routes.zip](../files/URT_2_3_routes.zip), `bare_rule_checks/Derivation.md`.*

# What the five-step URT rule can retain

Use only shares in [0,1] obeying

    x_i + x_(i−1) x_(i+1) = 1.

Sections 1–3 use the original chain. Sections 4–5 ask a conditional
question about the earlier spatial interpretation. They impose that
same equation on each coordinate line of a grid, without any clock,
update schedule, potential, kinetic energy or damping.

## 1. The product of five shares is conserved even at zero

Take six successive entries a,b,c,d,e,f. The four interior equations
give ac=1−b, bd=1−c, ce=1−d and df=1−e. Hence

    abcde − bcdef
      = be [d(1−b) − c(1−e)]
      = be [d − (1−c) − c + (1−d)] = 0.

Call this common five-share product H. This polynomial identity works
when division fails. If H is positive every entry is positive, and
cancelling bcde gives a=f. Thus every share repeats after five steps.
A constant solution is included.

## 2. How much of the original unit survives?

Use the original definition S_0=1, S_k=x_1 ... x_k. Grouping in blocks
of five gives S_(5m)=H^m with no reset. For H>0, multiply the five
equations around a period to get product(1−x_i)=H². The geometric
means of the five shares and their five complements are at most their
respective arithmetic means. Adding gives

    H^(1/5) + H^(2/5) ≤ 1.

The positive root g of g+g²=1 is (sqrt(5)−1)/2. Therefore

    0 ≤ H ≤ g^5 = (5 sqrt(5)−11)/2 ≈ 0.09016994375.

Equality at the upper end requires every share equal to g. H=0 also
satisfies the bound. A repeating nonconstant profile retains strictly
less than 9.017% of the incoming amount in the continuation per lap.
For example 3/4, 3/4, 1/3, 8/9, 1/3 repeats exactly. Its continuing
amount is 1/18, then 1/324, then 1/5832. This is a consequence of
multiplying the shares. The recurrence itself does not destroy anything.
The exits S_(k−1)−S_k sum to 1−S_k. The original bookkeeping assigns
no place, lifetime or return path to those exits. H and S are both
dimensionless. Calling either a physical energy requires a separate law.

## 3. A zero isolates a choice of split

In an indefinitely extending history, a zero forces a 1 on either side.
The next share after 0,1 can be any t. For 0<t<1, substitution forces
0,1,t,1−t,1 followed by another zero. The case t=1 gives 0,1,1 followed
by zero. The case t=0 gives 0,1,0 and hence another free choice.
These three block types of lengths 5, 3 and 2 may be joined freely.
In particular changing t in a single five-entry block changes only two
shares with no effect on the exterior. This is a local freedom in a
one-dimensional record. The pair sum remains 1 and the through-product
is zero. No equation makes the pair oscillate, or specifies that either
share is stored energy. The next split may have any value.

In fact any reading computed from a fixed finite window and unchanged
by every single shift on every legal history must give the same reading
on all histories containing zeros. Place any two sampled windows inside
whole blocks, and concatenate those strings of blocks. Since a zero
recurs within five entries in both directions the construction is finite.
The reading must agree at the two windows on that joined history.
This argument concerns a universal invariant of a line, not an arbitrary
choice of dynamics or a nonlocal functional.

## 4. The invariant has exactly one value throughout a connected grid

Assume the relation along each axis as in the earlier spatial tests.
Let x be the centre, L,R its neighbours on one axis, U,V on another.
Then LR=UV=1−x. Also (1−L)(1−R)=(1−U)(1−V) since both sides multiply
the same four diagonal corners, using the transverse equations at
those neighbours. Thus L+R=U+V and the two unordered pairs coincide.

Let A,B be two steps from x on the first axis. For H=ALxRB,

    xH = LR(1−L)(1−R).

The right side is identical on both axes. If x>0 this equates H on the
two lines. If x=0 both five-share products vanish directly. By section 1,
H is constant along each line, so it has one value over the whole grid.
This argument applies to unlimited axes and periodic axes of any size.
In particular any single zero anywhere forces H=0 everywhere.

The conclusion extends to any finite-window invariant as in section 3
that also ignores the reading direction. For H=0 use the block argument.
For H>0 every crossed line is positive, so the centre and a choice of
one neighbour uniquely determine the line in both directions. The
unordered-pair identity makes the two lines identical up to reversal
about that centre. Their invariant readings therefore agree.

## 5. The grid size cannot hide a compact change of the shares

Let d be the difference of any two exactly balanced fields. In an
unlimited two-axis slice the neighbour-sum identity above is linear:

    d(i+1,j)+d(i−1,j)=d(i,j+1)+d(i,j−1).

Summing at centres (a+b+1,a−b) for 0 ≤ a,b < m cancels all interior
terms. For every positive integer m the four remaining terms give

    d(0,0) + d(2m,0) = d(m,m) + d(m,−m).

If the change at the origin has size D>0, at least one of the other
three changes must have size at least D/3, however large m becomes.
These triples are disjoint across positive m. No change with finite
support, no change tending to zero at infinity and no nonzero change
with finite sum of squares can separate two exactly balanced fields.
The same identity holds at any origin and uses no division by a share.

In three dimensions the lower bound grows further. For m=1,...,N pick
one such point in the xy plane. At least half of them either have
distinct x=2m or have distinct y=±m, by keeping the larger of the two
types. In each of these distinct parallel planes of fixed x or fixed y,
repeat the argument with the two remaining axes for sizes 1 through N.
This produces at least N ceil(N/2) distinct points within max-coordinate
distance 4N where the change is at least D/9.

On the earlier five-site periodic grid the same rectangle identity works
modulo 5. In particular any change within only the centre and its three
positive axial neighbours is impossible. For each of those four origins,
take the two-axis rectangle with m=2. Its three other offsets are
(−1,0),(2,2),(2,−2) modulo 5. At the centre either coordinate plane
works. At each neighbour choose the plane perpendicular to its axis.
All three other points then lie outside the four sites.

This is an exact comparison of admissible configurations. It says
nothing about a model that stores energy in violations of the equation.
The original relation supplies no dynamics for such violations.

## Replay

Run python3 URT_bare_rule.py and python3 URT_zero_remainder.py.
Both use the Python standard library. The first tests rational profiles,
joins of blocks of lengths 2, 3 and 5, and the integer cancellation
identity. The periodic profiles are examples, not an exhaustive search.
The second script is the supplied original. The proofs above are
independent of grid samples, test resolutions and floating point.

---
