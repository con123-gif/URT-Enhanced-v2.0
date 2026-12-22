*From [Flat_replication_checks.zip](../files/Flat_replication_checks.zip), `README.md`.*

# Independent replication experiment | 20 December 2026

This experiment starts from a regular tetrahedron, using no Cathedral engine.
The reported orientation_and_closure.zip was unavailable. This is an
independent construction and check, not a reproduction of those simulations.

## What changed

The proposed original growth operation was reflection in a triangular face.
Here a new copy is made by point inversion at the midpoint of an edge.
The two endpoints exchange places. Every edge is used, with coincident
sites and links identified exactly. No metric tolerance or energy fit is
used. This is a change of rule. The original scalar URT equation does
not require it. The original non-closure theorem still stands.

This change gives an infinite face-centred cubic (FCC) contact network.
The copied tetrahedra leave regular octahedral holes. The network has no
edge-length error, yet adding the original scalar relation to every
straight line forces the same value at every site. No zeros survive.
As a separate test, the four vector transport rules on the new graph
have sharp Fourier modes. The three with positive gaps fail the speed
test against the massless mode. There is no demonstrated particle.

## Reproduce

Run bash replay.sh in an extracted copy with Python 3, NumPy, SymPy and
Matplotlib. Leave assertions enabled. growth.py uses the standard library.
The .log files and CSV tables record the checks. The proof details below
explain exactly what finite samples establish. Samples do not prove infinite
claims. The algebra applies to an unbounded lattice.

## 1. Geometry and growth

Inversion at the midpoint of vertices i and j sends a position x to
v_i+v_j-x. Inverting the resulting copy about its corresponding j,k edge
produces a translation of the first tetrahedron by v_i-v_k. Every ordered
edge displacement is therefore generated after two steps. The same proof
works for a regular simplex in any dimension D at least 2, since we can
always choose a third vertex j. It generates the A_D translation lattice.
This does not select D=3.

In three dimensions choose the four integer vertices 000, 011, 101, 110.
All have even coordinate sum. Inversion about the edge midpoint preserves
integer coordinates and even sum. The three edges from the origin have
absolute determinant 2 and hence generate this entire index-two sublattice.
All translates appear. Their edges include every offset obtained by
permuting (±1,±1,0). Every edge has length sqrt(2) and every site eventually
has 12 neighbours. Units can of course be rescaled to unit edge.

Each unit cube has four even-sum corners, a tetrahedron in the construction.
Each odd-sum integer point has six nearest even-sum neighbours forming an
octahedron. Each tetrahedral dihedral angle is arccos(1/3), each octahedral
one arccos(-1/3). Two of each exactly close the turn around a shared edge.
The resulting tiling is established geometry. The octahedra describe spaces
between the copies. There is no second growth template.

growth.csv counts unique copied tetrahedra, sites and links and ordinary
graph cycle rank E-N+1. The 16-generation cluster has boundary sites.
The number E=3N-6 quoted for a different growth rule would itself give
2N-5 independent graph cycles if connected. A tree of tetrahedra describes
cell adjacency. Its sites and bonds do not form a tree.

## 2. Exact obstruction to applying bare scalar URT everywhere

Here the extra spatial hypothesis is explicit. On an infinite FCC lattice
impose x + x_left*x_right = 1 on each of the six opposite neighbour pairs
at every site, with all values in [0,1]. There is no division by a share.

Take any two axes u,v. Their pairs around a site have the same product.
They also have the same product of complements. Indeed multiply the
equations at the two u-neighbours, solved for their complements using
direction v. This gives the product of all four corners ±u±v. The two
v-neighbours using direction u give the same four factors. Expanding the
two complement products thus shows the two pair sums agree.

Write T_0=1 and T_1,T_2,T_3 for shifts along the three primitive vectors
011,101,110. The six directions are their pairwise differences. Define
M_ij = T_i/T_j + T_j/T_i with inverse shifts for division. All operators
commute. On the field x, every off-diagonal entry has the same action
S = T_1 + 1/T_1. Diagonal entries are 2. This substitution is valid in
polynomials acting on x because all shifts commute.

M is a sum of two outer products, so all three-row minors vanish identically.
With rows 0,1,2 and columns 0,1,2 or 1,2,3, substitution gives respectively

    2(S-2)^2 (S+1) x = 0,      S(S-2)^2 x = 0.

Half the first minus the second gives (S-2)^2 x=0. Multiplication by T_1^2
gives the fourth difference (T_1-1)^4 x=0. The argument holds for each
primitive direction. Values along a line must be polynomial in the integer
position, of degree at most three. Boundedness forces each polynomial
to be constant. The primitive directions connect the whole lattice.
The sole constant in [0,1] satisfying g+g²=1 is (sqrt(5)-1)/2.

scalar.py checks the operator identities and all 278,784 frequency labels
for periodic primitive side lengths 1 through 32 by integer residues.
This theorem does not cover finite open boundaries, sparse subsets of
constraints, non-straight histories, or the original one-dimensional rule
taken alone.

## 3. Separate wave model and a general speed bound

This part adds a linear wave law. It is not deduced from scalar URT.
Take unit inertia and unit edge stiffness and sum the bond costs
||v_i - U_b v_j||²/2. For one representative b from each opposite pair,
U_b is a real orthogonal transformation, with transpose on the reverse.
For the four trials use I, -I, I-2nn^T and 2nn^T-I for unit bond vector n.
The last is a half turn around the edge in 3D. This is our interpretation
of the report's fourth option. We make no claim these exhaust all possible
orientation laws. The four wave operators are applied on the same network
independently of the operation used to create new tetrahedra.

Squared frequencies are eigenvalues of

    L(k) = 12I - sum_b [ exp(i k.b) U_b + exp(-i k.b) U_b^T ].

Let f(k) be its smallest eigenvalue. For copy, f(h e_j)=8(1-cos h),
so the small-momentum reference squared speed is 4 in these units.
Take a unit lowest eigenvector at k as a trial vector at k±h e_j.
The average over the six shifts of exp(i k.b) is multiplied by
(1+2 cos h)/3 for every bond, since two coordinates have magnitude one.
The Rayleigh variational principle therefore gives the finite inequality

    average_j,± [f(k±h e_j)-f(k)] <= (1-f(k)/12) 8(1-cos h).

At a minimum with gap G=f(k)>0, the mean quadratic coefficient divided
by 4 is at most 1-G/12 < 1. Thus the lowest band cannot rise at the
plain-copy speed in every direction, even when its true minimum lies
away from k=0. The inequality needs no differentiability. It precludes
the proposed common-speed expansion whenever such an expansion is claimed.
It does not exclude different interactions, on-site terms, other bands,
or renormalisation of the reference dynamics.

## 4. Spectra and checks

| Rule | Value at zero | Minimum of squared frequency | One minimizer divided by pi | Three directional coefficients divided by 4 |
|---|---:|---:|---|---|
| Copy | 0 | 0 | (0,0,0) | 1,1,1 |
| Point inversion | 24 | 8 | (1,0,0) | 1,0,0 |
| Mirror | 8 | 4 | (1/2,1/2,1/2) | 1/3,5/6,5/6 |
| Half turn | 16 | 7 | (2/3,2/3,0) | 3/8,3/8,1/4 |

The minima have analytical checks below. Directional coefficients were
tested by symmetric differences at six decreasing offsets in curvature.csv.
The axes are Cartesian for the first two rows. In the third row they
are [111], [1,-1,0], [1,1,-2]. In the fourth they are [110], [1,-1,0],
[001]. Each is normalised. Coefficients are those of the change in squared
frequency, not group velocities at the minimum. The half-turn coefficients
are numerical checks against the stated fractions.

Put c_i=cos k_i and s_i=sin k_i. Point inversion gives
12+4(c_1 c_2+c_2 c_3+c_3 c_1). A multilinear expression on a box attains
its minimum at a corner. The minimum here is 8. For mirror and half turn
the matrices are 12I minus and plus 4B respectively, where
B_ii=c_j c_k and B_ij=s_i s_j for different indices.
For mirror, 2 s_i s_j v_i v_j <= s_j² v_i² + s_i² v_j², hence
v^T B v <= sum_i (c_j c_k + s_j² + s_k²) v_i² <= 2 ||v||².
Equality occurs at (pi/2,pi/2,pi/2) for v parallel to (1,1,1).
There the first derivatives of B vanish. Expanding to quadratic order
with offset q gives a rise (8/3) sum q_i² - (4/3) sum_(i<j) q_i q_j,
which yields the two listed positive but unequal coefficients.

For half turn we check 5I+4B is positive semidefinite. It equals 4ss^T
plus a diagonal matrix with entries 1+4(c_i²+c_j c_k).
If the cosines all have the same sign the claim is immediate. Otherwise
use permutations and simultaneous sign reversal to take c=(x,y,-z)
with 0<=x<=y<=1, 0<=z<=1. The last two diagonal remainders are
1+4(y²-xz) >= (2y-1)² and 1+4(z²+xy) >= 1. The lower two-by-two block
after adding 4ss^T is positive definite even in the equality case
y=1/2, because then s_2 is nonzero. It remains to check the determinant.
det.py expands it in exact arithmetic. On the entire unit cube it has
degree at most three in each variable. Convert the power coefficients
to the Bernstein basis and subdivide each axis once at its midpoint.
All 512 resulting rational coefficients are nonnegative. Bernstein basis
functions are nonnegative on the unit interval, proving the determinant
bound throughout. See bernstein.csv for the certificate. The stated
minimizer gives equality, with an eigenvector (1,-1,0).

The D/(D+2) and (D-4)/(D+2) coefficients in the supplied summary hold for
a mirror expansion at zero with isotropic fourth moments. With unit bond
n and momentum direction e, the normalised matrix in that case is
I - 2 E[n n^T (n.e)^2] / E[(n.e)^2] = I - 2(I+2ee^T)/(D+2).
FCC bond fourth moments are cubic, not isotropic. Also, the lowest
mirror frequency occurs at nonzero momentum. A negative coefficient at
zero alone cannot settle the behaviour near the minimum.

## Sources for the geometric background

- S. Świerczkowski, On chains of regular tetrahedra (1959).
  https://doi.org/10.4064/cm-7-1-9-10
- Wolfram MathWorld, Tetrahedral-Octahedral Honeycomb.
  https://mathworld.wolfram.com/Tetrahedral-OctahedralHoneycomb.html
- Wolfram MathWorld, Cubic Close Packing.
  https://mathworld.wolfram.com/CubicClosePacking.html

---
