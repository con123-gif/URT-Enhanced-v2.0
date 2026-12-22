*From [URT_closure_and_rigidity.zip](../files/URT_closure_and_rigidity.zip), `README.md`.*

# URT closure and rigidity checks

## Start here

The original radius experiment selected a 3-sphere before placing points.
This test asks which geometry can satisfy the local constraints without
supplying the sphere, its radius, the number of neighbours or the total
size. It is independent of the Cathedral engine and needs no input files.

The hypotheses are an ordinary tetrahedral 3-manifold without boundary
placed in Euclidean four-space, unit edges, mutual separation at least
one, and the URT equation applied to the four-site distance ratios around
every edge. A ring around each edge must close, but its length is unknown.
No numerical constant is fitted. These are extra geometric hypotheses
beyond the bare scalar URT equation.

The computer-assisted argument gives exactly five copies around each
edge. The corresponding local construction produces 120 vertices, 720
edges and 600 tetrahedra at radius φ in edge units. The known geometry
is the 600-cell. See Proof.md for the argument, including competing
ring lengths. The growth code uses the algebraic relation h²=h+1
derived in that argument. It does not independently discover that relation.

Motion.md explains the second test. Even if lengths change, moving four
sites alone cannot satisfy every ring. Continuous allowed motions from the
starting geometry leave all shares unchanged. The sharp minimum number
of changed positions is 90 in the relaxed model. This describes geometric
rigidity. No physical time evolution or energy law is assumed or tested.

## Replay

Run bash replay.sh in the extracted folder with Python 3.10+, NumPy and
SciPy. Leave assertions enabled. The two core geometry scripts exclude.py
and grow.py also run independently with the Python standard library.
The shell script reruns all tests, overwriting the included outputs.

| File | Role |
|---|---|
| exclude.py | Interval proof for longer neighbouring rings, with all branches in exclude.log |
| precision120.log | Second calculation with twice the interval precision |
| grow.py | Exact affine growth, adjacency and radius |
| growth_3.json | All sites, edges, cells, rings and growth depths in three dimensions |
| growth_2.json | Triangle comparison with pentagonal links assumed |
| rigidity.py | Rank certificate, independent plane count and local perturbation bound |
| support.py | Exhaustive count of sites in affine hyperplanes |
| fixed_sites.json | A maximal example of 30 stationary sites |
| probe.py | Independent numerical singular value check and a separate scalar field rank diagnostic |
| examples.py | Link topology, convex hull and finite displacements |
| tests.csv | Measured displacements and equation discrepancies |

In the growth JSON, each coordinate pair [a,b] represents a+b h. The
five coordinates in the 3D case are affine weights in a seed comprising
a triangle and two opposite tips. The first three seed vertices form
the triangle. Site labels start at zero. Growth depths measure distance
in the cell adjacency graph, with no interpretation as time. The small
prime in rigidity.py verifies exact ranks. The offset sizes and angles
in examples.py illustrate the bounds and are not inputs to the theory.

These are research checks and a proof draft. Independent review and
a literature assessment are still needed before claiming novelty.

---

*From [URT_closure_and_rigidity.zip](../files/URT_closure_and_rigidity.zip), `Proof.md`.*

# Why five tetrahedra per edge emerge in this model

## Precise claim

Take a connected, face-connected tetrahedral 3-manifold without boundary,
with ordinary spherical vertex links and one finite cycle around each
edge. Use distinct points in Euclidean four-space for its vertices.
Require every edge to have length one, and every pair of different
vertices to have distance at least one. The unit fixes the length scale.
No common sphere, radius, symmetry, total size or number of cells per
edge is specified. The condition on vertex links describes topology,
without assuming the links lie on geometric spheres.

For any edge PQ, list the outside sites in their order A,B,C,... .
The tetrahedra around PQ are PQAB, PQBC, and so on. Use the positive
chord ratio

    X(A,B,C,D) = AD BC / (AC BD).

Here AB denotes a distance. Keep sliding the four-site window around the
cycle, interpreting indices cyclically. Require the resulting shares to
obey the undivided URT equation x[i]+x[i-1]x[i+1]=1 everywhere.
For a triangle the repeated point in the numerator gives zero.

Under these hypotheses every edge has exactly five incident cells, and
the whole structure is congruent to the unit-edge 600-cell. Below is a
computer-assisted proof. The ambient dimension, equal edges, separation,
topology and identification of shares are physical modelling choices.
In particular, closure somewhere around each edge is required. How many
steps it takes is the question. This is a classification of completed
structures. It does not prove that an unconstrained growth process finds one.

## 1. Restrictions at one edge

Moving the midpoint of PQ to the origin puts each outside site in the
three-space perpendicular to PQ, on a sphere of squared radius 3/4,
because its distances to P and Q are one. Consecutive outside sites have
dot product 1/4. The normalized directions have pairwise dot product
at most 1/3 by separation.

The ring length q is at most 10. For normalized directions u_i use

    f(t)=(t+2/3)²(t-1/3)=t³+t²-4/27.

Off-diagonal f values are nonpositive. The sum of the cubed dot products
over ordered pairs is the squared norm of the sum of the third tensor
powers, hence nonnegative. The sum of squared dot products is at least
q²/3, since the second moment matrix has trace q in dimension three.
Thus 5q²/27 <= sum f <= 50q/27. If q=10 all off-diagonal dot products
must be 1/3 or -2/3. The only possible squared distances between ring
sites are then 1 and 5/2.

For q=3 all X vanish, contradicting URT. For q>=4 all are positive
and the equation makes them strictly below one. Starting with a,b,
the following entries are (1-b)/a, (a+b-1)/(ab), (1-a)/b, a, b.
Consequently when q is coprime to five, every share must be the same
number g satisfying g+g²=1. Write h=1/g. Then h²=h+1 and h is positive.

## 2. What four and five would require

At q=4 the two diagonal lengths u,v have uv=h. The differences of
opposite vertices are mutually perpendicular and perpendicular to both
diagonal midpoints, since all four sides are one and vertex norms agree.
The midpoints lie on a common line in the three-space. Their dot product
is 1/4, and their squared norms are (3-u²)/4 and (3-v²)/4. Therefore

    u² v² = h²,     u²+v² = (8+h²)/3.

The two distinct squared lengths are about 1.052939346 and 2.486405317.
Both are allowed by separation. This is a real competing local solution.
For example choose two perpendicular difference directions and place the
midpoints on the positive third axis with the norms just computed.

At q=5 write the ring as A,B,C,D,E. For the share X(A,B,C,D)
the product of its neighbours cancels to AB CD / (AC BD). Hence

    AC BD = AD BC + AB CD.

This is Ptolemy equality. To check the equality case invert around A.
Distances between inverted points are the old distances divided by their
distances to A, one factor per endpoint. Equality becomes equality in
the triangle inequality for the three images, with C between B and D.
Inverting back gives a circle or line. No line contains four distinct
sites of a sphere. Overlapping quadruples share three distinct points,
so the five points lie on one circle in the given order. Equal chords
then make the pentagon regular. Its diagonal satisfies h²=h+1 by the
same equality. In particular every squared diagonal equals h².

## 3. Why a local four cannot spread, and five must spread

Edges in a common triangular face have the same pair of tetrahedral tips
across that face. The distance between these tips is a two-step diagonal
in each of their rings. Thus a four cannot border a five, and neither can
border a ten because its allowed squared distances are different.

What about six through nine? All their shares must be g by section 1.
Start such a ring with three sites A,B,C whose AC is the shared diagonal.
There are only three starting squared distances to try, the two from a
four and the one from a five. For the next site D set k=AC²/h². Its
share equation and unit step force

    D·D=3/4,   D·C=1/4,   D·(A-kB)=(3/4)(1-k).

These are a sphere and two planes. The two planes have independent
normals on every branch encountered. Their intersection line gives at
most two choices of D. The initial triple is fixed up to an orthogonal
map by its Gram matrix. No plane or handedness of the ring is assumed.

Run exclude.py. It branches over both signs at every intersection.
It only rejects when a candidate is certainly less than one unit from
an earlier distinct site. All arithmetic is enclosed by integer interval
endpoints scaled by 10^60. Integer division rounds outwards and square
root uses integer square root with an outward upper bound. Uncertain
separations are retained. Every intersection and nonzero denominator is
checked. No branch reaches six distinct sites. There are four terminal
rejections per quadrilateral start and six for the pentagon start.
The decimal scale regulates proof precision, never the growth law.
See exclude.log for the integer bounds.

A closed triangulated 2-sphere has sum of (6-degree) equal to 12 by
Euler's formula. Apply this to a vertex link. Its degrees are the edge
ring lengths. At least one is at most five, so a four or five exists.
Whichever occurs must propagate across every triangle by the exclusions.
Face-connectedness propagates the result throughout the structure.

If all rings had four sites, label each triangular face by the distance
between its two opposite tips. Within any tetrahedron the product of any
two of these four labels must be h, since the two faces share an edge.
This forces all labels to equal sqrt(h), inconsistent with the two
distinct roots in section 2. Five is the only remaining possibility.

## 4. Generate the geometry from two neighbouring cells

For a cell with vertices v_i let w_i be the tip across the face missing
v_i. For i different from j the ring around the other two vertices reads

    v_i, v_j, w_i, (one further site), w_j.

The regular pentagon gives w_i - w_j = h (v_j - v_i). Once any one
neighbour is known, all the other neighbours are forced by

    w_j = w_i + h (v_i - v_j).

Start with a common unit triangle and its two tips. All distances in this
five-point seed are one except the tip pair at h. The seed exists and is
affinely independent because the tips' height above the triangle is
sqrt(2/3) and 0<h<2 sqrt(2/3). This fixes the seed up to rigid motion.

grow.py uses the five formal affine basis vectors of this seed. Every
new coefficient is a pair of integers representing a+b h. It processes
every face until the queue is empty, with no target count. Every revisit
checks the incoming neighbour. Coincident vertices are identified by
exact coefficient equality. The script verifies all pair distances,
the complete adjacency census, face pairings and pentagonal edge links.
Since distinct vertices cannot coincide, any solution must follow this
same development. There is no room to introduce extra identifications
or a new face-connected component.

The run closes after 600 tetrahedra with 120 sites and 720 edges.
The 1,801 revisits are consistency checks, not independent samples.
examples.py verifies connected spherical vertex links by incidence counts
and gives a numerical convex hull check. The classical regular 600-cell
satisfies all these conditions, so uniqueness identifies the result.

For the radius, w_i + v_i - g times the sum of the three shared vertices
is independent of i and unchanged across that face. Divide this vector
by 2-3g to obtain a common origin O. grow.py independently checks this
origin and every squared radius using exact arithmetic. R²=1+h=h².

Applying the same local pentagon development to triangles gives an
icosahedron with 12 sites. For regular d-simplices the tip distance
cannot exceed twice their height, whose square after doubling is
2+2/d. For d>=4 this is less than h². This dimensional observation
requires pentagonal rings and a Euclidean chord realization. It does
not rule out other models of higher dimension.

## Context

The 600-cell and its incidence counts are classical. The goal here is
to test the implications of the specified share equation and packing
hypotheses. No priority claim is made.

* https://math.ucr.edu/home/baez/week155.html
* https://www.math.brown.edu/tbanchof/Beyond3D.new/chapter5/s5_8.html
* https://math.uchicago.edu/~swan/expo/Ptolemy.pdf
* https://arxiv.org/pdf/1912.11764

---

*From [URT_closure_and_rigidity.zip](../files/URT_closure_and_rigidity.zip), `Motion.md`.*

# Can a few sites move while every URT relation stays exact?

Keep the 720 labelled five-site rings of the derived structure and the
same four-point observable. Now allow arbitrary distinct positions in
Euclidean four-space, even allowing the unit edges and exclusion distances
to change. This relaxation makes a local deformation easier. The following
conclusions apply to exact constraints on that fixed network. They
do not govern paths that break the rule, collide, or change connectivity.

## Seven or fewer displaced sites, any amplitude

Each originally regular ring that still satisfies URT must lie on a
circle or line by the five-point cancellation in Proof.md. Three fixed
ring positions therefore force the old circle. A site belongs to 30
rings and no two sites appear together in more than five. Both counts
are checked directly in rigidity.py.

Suppose a site has moved and at most six others have changed. A ring
through it loses its guaranteed circle only if at least two others move.
At most floor(6 times 5 / 2) = 15 rings can do this. Pick any retained
circle through the site. At least 16 of its 29 partners have planes whose
direction spaces span four dimensions. At least one of these partners
must also be retained. The two planes intersect in just the old point,
so it cannot have moved. This contradiction works even for disconnected
jumps and covers every possible set of four sites.

## Continuous deformations starting at the regular configuration

The following stronger conclusion uses an exact rank certificate.
It applies to continuous paths without collisions. Any allowed motion
preserves every four-point absolute cross ratio, including all URT shares.

Write each position in the affine seed basis, omitting coordinate zero.
Let K be twice its Euclidean Gram matrix. Lift a site x to the row

    Y(x) = (1, x, x^T K x).

On a circle the squared norm is affine in x and the points lie in a
two-plane. On a line the lift also spans at most three dimensions.
Thus each five-row ring matrix F has rank at most three. For the regular
configuration each has rank exactly three. For every smooth motion,
the rank constraint gives W dF N=0, where the rows of W span the left
null space and the columns of N span the right null space. This follows
by differentiating the Schur complement of any nonsingular 3 by 3 block.
The six equations per ring are differentials of smooth local rank
conditions. Directly differentiating the scalar Ptolemy residual would
miss restrictions because its first derivative vanishes at equality.

For a regular pentagon W has rows (1,-h,h,-1,0) and (0,1,-h,h,-1).
These are the two shifts of the polynomial annihilating the constant
and the two first harmonics. rigidity.py constructs the resulting
4320 by 480 matrix. Its rank is at least 465. The program also checks
15 independent infinitesimal transformations preserving circles and
absolute cross ratios. They are four translations, six rotations, one
dilation and four special conformal directions generated by inversion,
translation and inversion. In the seed coordinates the latter fields are

    x -> 2 (x^T K a) x - (x^T K x) a.

The 15 independent directions yield the opposite rank bound. The rank
is exactly 465. Keeping edge lengths fixed as well leaves only the ten
ordinary rigid motions, checked independently with the edge matrix.

### Verification of the rank certificate

All base data have coefficients in Z[h], h²=h+1. Arithmetic is reduced
modulo 1009 with h mapped to 383, a root of the same polynomial. This
prime is just an arithmetic aid. A minor nonzero after reduction was
already nonzero over the real algebraic field. In particular one uses
the same pivot columns for each local null space basis over the real
field as in the finite computation. The denominators of those pivots
are invertible on reduction. The geometric rank bound on F is already
known, so no extra null vectors have been introduced. All numerical
arrays in the certificate use integer arithmetic with reduction before
large products. probe.py is a separate floating point cross-check.

### From linear constraints to actual paths

Select 465 independent scalar rank conditions. Locally their zero set
is a smooth 15-dimensional manifold by the implicit function theorem.
The orbit of the 15 conformal motions is contained in that set and has
full tangent dimension. Therefore a neighbourhood in the solution set
consists entirely of common Möbius transformations. This argument is
independent of the speed or differentiability of the path.

The orbit is also closed relative to distinct finite configurations.
To see this, take a convergent sequence of images with distinct limits.
Invert about the first point of each configuration to send it to
infinity. Distances between the remaining inverted points are their
old distances divided by the distances to the first point at each end.
Their ratios for pairs sharing a point are absolute cross ratios.
They agree with the original inverted configuration. Thus the entire
inverted distance table agrees up to one common scale. This continues
at the limit, with finite positive scale. Congruence after scaling,
followed by inversion back, gives a common Möbius transformation there.
Local openness transports to each image by the inverse map on a
neighbourhood of the finite point set. Hence a continuous collision-free
path cannot leave this orbit.

## The 90-site bound is attained in the relaxed test

If an image fixes five affinely independent original sites, it fixes
every site. Indeed the five determine the same original 3-sphere.
Invert at one fixed site. The sphere becomes a 3-flat, and the other
four fixed points span it. An inverted similarity fixing those four
points fixes the flat pointwise. Inverting back proves the claim.

Therefore all stationary sites in a changed image lie in one affine
3-flat. support.py finds the maximum such intersection exactly. First it
checks transitivity by mapping the five seed points to an adjacent pair
of tetrahedra for each requested first vertex, verifying that the whole
point set is permuted. It then uses a single first vertex and tests all
273,819 triples of additional sites. Of these, 271,400 give independent
directions, and the maximum intersection is 30. Lower dimensional sets
can be extended to such a flat using other sites. Integer arithmetic is
exact. For coefficient bound m the pair multiplication growth is at most
a factor of three per product. A four by four determinant is bounded by
24 times 27 times m^4, here 839808, far below the signed 64-bit limit.

Thus at least 90 of 120 sites differ from the starting configuration
in any changed configuration on a continuous allowed path. To reach
that bound, invert at one of the 30 fixed sites. The other 29 lie on
a two-plane. Rotate its normal plane through a small angle, then invert
back. This fixes exactly the original 30 and changes all other positions.
The tests in examples.py reproduce this at four angles and verify the
shares. It changes edge lengths, so it is only a witness in the relaxed
problem. It is not a free oscillation.

## Interpretation

A rigid set of exact equations does not restore a disturbance. The
equations identify admissible configurations. They provide no energy,
force, time step, damping or rule for a broken constraint. In particular
this argument neither proves nor rules out localized motion in a model
which permits temporary violations and specifies their dynamics.

Background on inversion and absolute cross ratios
https://www.math.stonybrook.edu/~bishop/classes/math401.F09/Rasila.pdf

---
