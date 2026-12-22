*From [URT_closure_audit.zip](../files/URT_closure_audit.zip), `README.md`.*

# Five-step closure audit

Open Five_steps.png for the comparison and proof.md for the algebra, including
the hypotheses behind the choice of share. This package works independently
of the Cathedral engine. All geometry here uses the face-based placement
routine in the uploaded 2026-12-20_orientation_and_closure.zip. Inverting
a tetrahedron through an edge midpoint is a different construction.

## Reading the checks

* closure.csv records a census of all triangular and tetrahedral cliques
  on all 17 original spherical samples. The original log labels any halt
  CLOSED. Only three runs pair every face. For those three the tetrahedra
  are precisely the facets of the convex hull and the origin lies inside.
  Their radial projections cover the sphere. This extra check uses SciPy.
* rings.csv lists the 720 ordered pentagons at radius φ, one per edge,
  and all five measured shares. Vertex labels start at zero. The regular
  rings give a constant share, so they do not exercise an oscillation.
* verify.log includes separate exact tests on 19,701 interior inputs and
  199 boundary inputs using rational arithmetic. These are abstract
  five-point configurations, independent of equal-edge packing.
* flat.csv counts unit contacts and ordinary graph cycles. For the flat
  3D runs every post-seed site has three earlier contacts forming a
  triangle. No surplus contacts arise. The site graph has cycles even
  though its tetrahedra are attached in a tree. In particular, an apex
  already present is not evidence for a new loop around an edge.
* local.csv tests the same formula for a share on actual four-point paths.
  The first two predicted columns describe a uniform continuation. Blank
  measurements indicate that a window of the required length was absent.
* returns.csv tests the position of the proposed next vertex. Each row
  counts paths up to reversal of the first five positions. A,B,C,D,E are
  present, then the original apex function computes F on the opposite
  side from D. Never count the rejected point as an accepted vertex.
  When the ring is closed, five starting positions give five checks per
  edge. Sample sizes are nested, so do not add their path counts.
* lattice.log is a separate check of the published lattice gap table.
  All 24 minima of squared frequency agree within 1e-12. The optimiser
  can return different minimizers and sampled curvatures. No new wave,
  energy retention, spectral dimension or particle claims are made here.
  The archive's cluster spectra and heat kernel tests were outside this audit.

## Replay

Run bash replay.sh with Python 3, NumPy, SciPy and Matplotlib. Leave Python
assertions enabled. The recorded run used Python 3.12, NumPy 2.3.5, SciPy
1.17.0 and Matplotlib 3.10.8. The cached coordinates and edges are included.
Move the cl_*.npz files out of this folder to regenerate them. Regrowing
the largest clusters can take several minutes. No web services are used.

sphere_closure.py, e1_replication_growth.py, copy_rules_cluster.py,
copy_rules_lattice.py and relation_geometry.py are unchanged input files.
The original relation_geometry.py fails on JSON serialization of a NumPy
integer after printing its measurements. The original log in this folder
records stdout only. relation_fixed.py converts the bin label to a Python
integer at construction. The exported relation_geometry.json comes from
that repaired copy. The sphere JSON matched the original byte for byte.
Floating point tolerances in the original code are unchanged. The proof
is independent of those numerical tolerances. No fitting to observed data
is involved.

---

*From [URT_closure_audit.zip](../files/URT_closure_audit.zip), `proof.md`.*

# When does a five-step return happen?

## What the test measures

Look along the edge shared by a chain of regular tetrahedra.
The successive outside vertices A,B,C,D,E,F lie on a circle. A step goes
from one outside vertex to the next. F is the proposed fifth step, whether
or not the growth algorithm accepts it. All lengths below are chords.

For four consecutive positions define the share

    X(A,B,C,D) = AD BC / (AC BD).

This dimensionless ratio lies between zero and one for four distinct
points in cyclic order. Ptolemy gives AC BD = AB CD + AD BC. Thus X is
one of the two fractions in that identity. Using this as a URT share is
a modelling choice. The last section proves a conditional uniqueness result.

Put u = X(A,B,C,D), v = X(B,C,D,E), w = X(C,D,E,F). For the three
four-point windows in cyclic order,

    |v + u w - 1| = (BC CD DE / (AC BD CE DF)) AF.              (1)

To see this, 1-v = BC DE / (BD CE), so the signed discrepancy equals

    BC DE / (BD CE) times (AD CF / (AC DF) - 1).

The absolute value of AD CF - AC DF is AF CD in this ordering, including
a small overshoot past A before B. More generally the formula with signed
brackets [ij] is an identity for six projective points with all
denominators nonzero. Write [ij] = det(p_i,p_j) for two-component
homogeneous coordinates. Use [AD][CF]-[AC][DF]=[AF][CD].
On the circle use p_i=(cos(t_i/2),sin(t_i/2)), so absolute brackets
are proportional to chords. When all three windows are positively
ordered, the ratios agree with unsigned chord ratios. Do not extend the
unsigned formula to arbitrary scrambled orderings.

All factors multiplying AF in (1) are positive in a nondegenerate path.
So the URT equality holds exactly when F is A. This is a test for
closure. It supplies no force, preferred direction, or time evolution.

## Why one ninth in flat space

Let the common edge and all consecutive chords have length 1.
Write c for the cosine of the step angle on the outside circle.
A chord spanning two steps has squared length L²=2+2c. For
angles at most 120 degrees, the three-step chord is 1+2c.
Hence every four-point share equals x=(1+2c)/(2+2c).
The predicted discrepancy of a uniform continuation is x+x²-1.
For a five-step path of the kind tested in (1), AF=L⁴ |x+x²-1|.

In flat space the outside circle has radius sqrt(3)/2 from the
altitude of a unit equilateral triangle. Thus c=1/3, L²=8/3,
x=5/8, x+x²-1=1/64 and AF=1/9. The proposed F is a new
point much closer than one unit to A. The exclusion rule rejects it.

## Why the golden ratio in the curved construction

The uploaded code puts the sites on a 3-sphere in four Euclidean
coordinates. Let y=R². For the two ends P,Q of the central unit edge
and any outside point A, P·Q=P·A=Q·A=y-1/2. Project A onto the span
of P,Q. Its projection is (y-1/2)(P+Q)/(2y-1/2). Subtract the squared
length of that projection from y. The outside circle has squared radius
(3y-1)/(4y-1). Consequently c=(2y-1)/(6y-2). In the range y>=2/5,

    x = (5y-2)/(8y-3)
    x+x²-1 = (y²-3y+1)/(8y-3)².

Only the root y=(3+sqrt(5))/2 lies in this range. Thus R/edge=φ.
This solves a conditional inverse problem. We imposed the same URT
identity on the local geometric shares. The uploaded simulation supplied
R as an input and never used the URT equation.

For a complete regular single turn, q times the step angle equals 360
degrees. Over nondegenerate spherical tetrahedra the step angle lies
strictly between arccos(1/3) and 180 degrees. This permits just q=3,4,5.
The associated radii are sqrt(2/5), 1/sqrt(2) and φ. The first two
return in three or four steps. Their uniform four-point expressions
do not satisfy the five-step test. No valid six-point window is
claimed there. These statements concern regular single turns, without
overlap. They do not classify partial closures or other growth rules.

## The entire positive five-share family and its zero

For 0<a,b<1 and a+b>=1 use five projective points

    (1,0), (0,1), (a,1), (1,1), (ab,a+b-1).

Take absolute determinants in place of chords. This is equivalent to
putting the points on a circle because the individual normalization
factors cancel in each ratio. The five consecutive X values are

    a, b, (1-b)/a, (a+b-1)/(ab), (1-a)/b.

At a+b=1 the last point coincides with the first. The five values become
(a,1-a,1,0,1). The four remaining distinct positions retain the split a.
Here two adjacent positions coalesce within the starting pentagon.
This differs from the ordinary fifth step F returning to A with all
five positions distinct. In the regular 600-cell all shares are 1/φ.
The exclusion rule prevents this adjacent collision between distinct
sites. No rule for continuing through a zero was added.

## Conditional uniqueness of the measurement

Assume one continuous rotation-invariant share f(A,B,C,D) in (0,1) for
cyclically ordered distinct points on a circle. Assume it tends to zero
when the middle two coalesce with the other two fixed, and obeys URT for
every ordered pentagon, including irregular ones. These are additional
assumptions. Under them X above is forced. Here is a proof.

For cyclic A,B,C,D,E the equation is

    f(B,C,D,E) + f(A,B,C,D) f(C,D,E,A) = 1.

As B approaches C the product vanishes because the second factor
is bounded and the first tends to zero. This gives the first-pair
collision limit f(B,C,D,E) → 1. Now take A to B. This yields
f(B,C,D,E)+f(C,D,E,B)=1. Two cyclic shifts therefore leave f unchanged.
Substitution into the equation gives a subdivision rule

    f(E,B,C,D) = f(E,A,C,D) f(A,B,C,D).

The same holds for subdivision of the second pair by shifting twice.

On any finite cyclic grid mark one point O and order the remaining ones
after it. Put B(a,b,c)=f(O,a,b,c) for a<b<c. Subdivision gives

    B(a,b,d)=B(a,b,c) B(a,c,d),
    1-B(a,c,d)=(1-B(a,b,d))(1-B(b,c,d)).

Let m and n be the first and last finite grid points. Assign coordinates
t_m=0, t_n=1, t_b=B(m,b,n). These are strictly increasing. The first
identity gives B(m,b,c)=t_b/t_c. The second then gives
B(a,b,c)=(t_b-t_a)/(t_c-t_a). For four finite points, split
f(d,a,b,c)=1-f(a,b,c,d) at O. It equals (1-B(b,c,d))B(a,b,c).
Thus every share on the grid is exactly X in these projective
coordinates with O at infinity.

Take a regular N-point grid, N>=5. A shift by one preserves all f.
There is a unique projective map sending any three positions to their
shifted images. The cross ratios with that triple determine every other
position, so this map shifts the entire grid. It preserves cyclic order.
Represent it by a determinant-one real matrix M. Then M^N=±I because
the projective map has order N. The positive definite form

    H = sum of (M^j)^T M^j for j=0,...,N-1

satisfies M^T H M=H. In an oriented orthonormal basis for H the map
is a rotation. Its orbit consists of equally spaced projective points
visited in cyclic order. The determinant ratios are invariant under
the basis change, so the grid shares agree with X on the original
regular grid. Such grids approximate every ordered quadruple. Continuity
finishes the proof. Conversely X has the required limits and satisfies
the equation by (1).

Dropping the collision condition already admits the constant 1/φ.
The bare scalar equation does not demand a circle or a four-point
measurement. No claim of priority for these identities is intended.

## Background

The five-point cross-ratio equations and their boundaries are established
mathematics. See equations (3)–(5) and the discussion of n=5 at
https://arxiv.org/pdf/1912.11764 . For the geometry and counts see
https://mathworld.wolfram.com/600-Cell.html .

---
