*From [Replication_and_D4_checks.zip](../files/Replication_and_D4_checks.zip), `README.md`.*

# Independent review of the replication and Proca claims

## Growth

I independently implemented the written growth rule, starting with a unit regular tetrahedron. Each new candidate comes from the intersection of three unit spheres whose centres can be up to two units apart. I tested both solutions, excluded overlaps and maximized contact count. Ties use smallest radius from the seed rounded to nine decimal places and then generation order. New triples are ordered by newest site, then the two older indices, then the sign of the cross product. Numerical distance tolerance is 1e-9. Every new site had three contacts. No fallback was needed. This is an independent implementation, not a replay of a newer unpublished script.

A fully occupied placement with at least three contacts must be captured by some triple, since a sphere cannot contain three distinct collinear points. The generation and proximity tests therefore cover all such placements up to the stated numerical thresholds. The output was identical at 1e-10 in the main 8,000-site test. Reversing the last tie choice changes the individual coordinates.

The original code required the three centres to be mutually touching. The restricted control had zero exceptions to that condition. In the unrestricted run the 12th site has parents 0, 5 and 7 using zero-based IDs. Parents 5 and 7 are separated by 1.08866211. The induced cycle 11, 5, 1, 7 has neither diagonal. This disproves the stacked 3-tree conclusion even though E=3N-6 still holds. cycles.log includes further witnesses.

| N | E | Additions with nontriangular parents | Core packing fraction at half radius |
|---:|---:|---:|---:|
| 2,000 | 5,994 | 1,977 | 0.64768 |
| 4,000 | 11,994 | 3,976 | 0.63954 |
| 8,000 | 23,994 | 7,972 | 0.63491 |
| 16,000 | 47,994 | 15,964 | 0.62839 |
| 32,000 | 95,994 | 31,952 | 0.62438 |

The packing calculation integrates all radius-1/2 balls clipped to a seed-centred spherical core. The maximum current radius of a site sets the reference radius. Logs show core fractions at 40, 50, 60, 70 and 80 percent of that radius. A single universal density of 0.64 is not established. Three independent contact vectors per site do certify infinitesimal rigidity if edges are permanent fixed-length bars. The determinant check in measure.py checks that independence numerically. Hard spheres with unilateral contacts may separate. No mechanical jamming claim is made.

## Graph and retention

The scalar graph Laplacian uses unit weight on contacts. I followed the earlier heat-trace prescription, subtracting the constant mode and fitting a log slope at 30 points. Results depend on the time interval.

| Sites | First positive eigenvalue | Spectral dimension 2–20 | Spectral dimension 5–50 |
|---:|---:|---:|---:|
| 2,000 | 0.078005 | 3.123 | 3.965 |
| 4,000 | 0.048577 | 2.961 | 3.270 |
| 8,000 | 0.030332 | 2.904 | 2.949 |

These finite samples support approximately three-dimensional behaviour in a construction already embedded in three dimensions. They do not derive a choice of dimension. I did not independently verify sharp propagating wave packets on the disordered 4D growth.

For comparability I used the older tree_dimension.py statistic for site i, the sum over modes of the squared component at i times the summed squared components at i and its neighbours. At N=8,000 the seed gives 0.501. Across the closest 100 sites to the seed the median is 0.0121 and the mean 0.0447. These are modal weights, not a measurement of physical energy with bond energy allocation. They depend strongly on the selected site. A universal 17 percent has not been reproduced. The exact protocol from the newer report would be needed for a matched comparison.

## D4 field

See D4_check.md for the exact negative-weight test. The quadratic Proca form is valid under the stated moment assumptions. The full free inverse mirror kernel fails the positivity requirement in the two time choices checked. This result does not presume that the 4D growth has the same inverse kernel.

## Reproduction

Run bash replay.sh quick to check the dispersion, growth, density and cycle results. Run bash replay.sh to include the dense eigensystems, which can require several minutes and a few GB of memory. Requires Python 3, NumPy, SciPy, SymPy and a C++17 compiler. Each coordinate CSV uses zero-based indices. The final three columns are parent indices or -1 for the initial seed. Retention tables and eigenvalue arrays are included. The review makes no changes to GitHub.

---

*From [Replication_and_D4_checks.zip](../files/Replication_and_D4_checks.zip), `D4_check.md`.*

# What survives the D4 lattice test

## Scope

This checks the mirror rule in the 20 December proposal, as a free Euclidean Gaussian field with covariance given by the inverse of the nearest-neighbour mirror operator. No undisclosed action, projection or counterterm is included. The test is on the regular D4 lattice, not on an unknown disordered 4D cluster.

## Confirmed expansion

Let n range over the 24 signed permutations of (1,1,0,0)/sqrt(2). Write q=a k and U(n)=I-2nn^T. The dimensionless lattice operator is

    L(q)=24 I - sum_n U(n) cos(q·n).

With isotropic second and fourth moments in D dimensions, coordination z and a common bond length, expansion gives

    L(q) = (2z/D) I + z/[2D(D+2)] [D q² I - 4 q q^T] + O(q⁴).

The longitudinal coefficient at this order vanishes only at D=4. The D4 star gives 12 I + 2(q² I - q q^T) at that order. Dividing by 2a² produces the Euclidean Proca kernel with m²=6/a². This is an exact statement about Taylor coefficients, conditional on the moments and the chosen mirror transport. It does not pick spacetime out of the scalar URT equation. Keeping a fixed mass as a goes to zero would require a further mechanism.

## Rest pole and dispersion

Choose x4 as Euclidean time. For spatial momentum (p,0,0), put c=cos(ap/sqrt(2)) and C=cos(ak4/sqrt(2)). In the 1,4 block the diagonal entries are 4(5-2C), 4(5-2c). The off-diagonal is -4 sin(ap/sqrt(2)) sin(ak4/sqrt(2)). The two transverse entries are 4(6-c-C-cC).

Continue k4 to iE. At zero spatial momentum every spatial entry is 20-8 cosh(aE/sqrt(2)). The pole therefore has

    a E0 = sqrt(2) acosh(5/2) = 2.2157887304.

The small-spatial-momentum slope of E² versus p² there is 7 acosh(5/2)/(4 sqrt(21/4)) = 1.196662684. The massless scalar gives 1 in the same units. This compares the exact dispersion near the rest pole, a different expansion from the Taylor series at zero Euclidean four-momentum.

## A negative spectral weight

Set A=(6-c)/(1+c), B=(4-c)/(1-c). The determinant of the 1,4 block is

    16 (1-c²)(A-C)(B-C).

At c=1/2 the longitudinal spatial covariance has the exact decomposition

    G11 = (2/5) [1/(11/3 - C) - 1/(7 - C)].

The second contribution has a negative weight. The sign can be tested without analytical continuation. Let g(t) be the Euclidean time Fourier coefficients, with integer t in slice units a/sqrt(2). The spatial component is even under time reflection. For a positive-norm reconstruction the matrix for times 1 and 2 must be positive semidefinite,

    H = [[g(2), g(3)], [g(3), g(4)]].

For b>1 the Fourier coefficients of 1/(b-cos w) are r^|t|/sqrt(b²-1), r=b-sqrt(b²-1). Thus g(t)=u r^t - v s^t for t>=0 with u,v positive and r,s distinct positive numbers. The determinant is exactly -u v r² s² (r-s)² < 0. The independent numerical inversion of all 24 bonds gives -2.9444067046 × 10^-9 on each of three frequency grids. Its sign is analytical. The violation persists by continuity for a neighbourhood of spatial momenta.

## Time along a bond

Choose e=(0,0,1,1)/sqrt(2), with slice spacing a/2, and zero spatial momentum. Write y=cos(ak_time/2). The parallel eigenvalue is 12+4(y-1)² and the perpendicular eigenvalue is 24-8y-4y². The transverse pole now has a E0=2 acosh(sqrt(7)-1)=2.16553912. The time component's inverse kernel has a two-time determinant of approximately -7.186 × 10^-7. A time-reflection minus sign on this component leaves the two-by-two determinant unchanged. Neither clock choice passes the full test.

The negative determinant rules out the stated positive-norm interpretation of this unmodified Gaussian field using these reflections. It does not rule out a different theory or a lower-energy effective approximation. The full disordered system would need its own covariance and time-reflection construction.

## Context and reproduction

Run python3 poles.py with NumPy and SymPy. It checks the expansion, factorization, direct inverse, both rest poles and both reflection tests. dispersion.csv compares the branches. The second pole at p=0 is left blank because it is absent there.

- Original proposal at the time of this check https://github.com/con123-gif/URT-Enhanced-v2.0/blob/632cdfb3a4972003036bb58ff7135368f756cd9b/claude_team/proposals/2026-12-20_replication_orientation_closure.md
- Reflection positivity in lattice field theory https://www.mdpi.com/1099-4300/27/4/341
- Reflected covariance test https://mgubi.org/docs/teaching/sissa-2026/cqft_lecture_2.html

---
