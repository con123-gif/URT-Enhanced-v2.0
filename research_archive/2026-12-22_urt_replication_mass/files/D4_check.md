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
