*From [URT_frustration_tests.zip](../files/URT_frustration_tests.zip), `README.md`.*

# URT and a local failure of closure

## What was tested

The starting point is the 120-site geometry from URT_closure_and_rigidity.zip.
No Cathedral engine is needed. The only scalar equation used is

    x[i] + x[i-1] x[i+1] = 1.

A regular interior trajectory returns after five steps. It can have conserved
dimensionless quantities, for example the product of five consecutive shares.
The equation does not specify which quantity is physical energy, how to evolve
a violated equality or how to assign momentum. At zero the forward extension
can be nonunique. mass.py checks these simple cases.

The existing geometric interpretation identifies a share with
AD BC / (AC BD) on four consecutive outside sites around an edge.
The letters in products are ordinary chord lengths. Using this geometry
already assumes more structure than the scalar rule alone.

## 1. Exact incompatibility test

For each triangular face ABC shared by two tetrahedra ABCD and ABCE,
replace those two cells by ABDE, BCDE, CADE. This is a combinatorial
2-to-3 move. It is imposed externally. It is not an allowed evolution
of the original equal-edge solution. The new DE edge has length φ at
the old positions, and the old edges were unit length.

The central edge has three outside sites A,B,C. Each four-point window
ends where it began, so its numerator vanishes. All three shares are
zero. Their three URT residuals are exactly -1 for every collision-free
placement, even with unequal edges. A penalty depending only on these
three values is constant, with zero positional force. Its persistence
requires keeping the new connectivity. Reversing the move at the
original coordinates restores exact closure.

At the initial positions the three edges of ABC have four outside
sites each. The six edges from ABC to D or E have six sites each.
The remaining 711 pentagons are unchanged. In total 3+3*4+6*6=51
equations fail on ten rings. Their outside vertices involve 17 sites.
The geometry code checks all 1,200 replacements and verifies their
equivalence by exact permutations. It solves no energy equation.

## 2. Can the defect move without affecting the other rings?

No continuous change of its shares is possible from this geometry
with the 711 surviving pentagons held exact and the points distinct.
Here is the reasoning behind the rank calculation in defect_check.py.

On an exact pentagon, multiplying the two neighbouring shares cancels
terms. The equation becomes AC BD = AB CD + AD BC. Inversion at A turns
this equality into triangle equality for the images of the other three
points. The five original points lie on a common circle or line.
Each ring of lifted rows (1,y,y^T K y) then has rank at most three.
Here y is a four-dimensional affine coordinate in the seed basis,
and K is twice the Gram matrix. The differential must obey W dY N=0
for left and right null bases W,N of each rank-three ring matrix Y.
This is the differential of a local Schur complement. There are six
rows per ring and 480 position coordinates.

For the 711 remaining rings the rank is at least 465 by integer
reduction modulo 1009, mapping φ to 383, a root of h²=h+1. The
nonzero pivot minor certifies a nonzero real minor. Null space pivots
lift because the geometric rank is known to be three and the selected
pivot denominators stay nonzero on reduction. The prime is a proof
tool only. rigidity.py independently checks the 15 infinitesimal
Möbius transformations, namely translations, rotations, dilation
and special conformal motions. These preserve all absolute cross
ratios. Therefore the rank is exactly 465. The implicit function
theorem applied to the independent rows leaves a local 15-dimensional
solution manifold completely accounted for by those transformations.

The orbit is relatively closed among distinct finite configurations.
Invert at one marked point. Ratios of distances incident to any common
inverted point are original absolute cross ratios. They determine the
entire inverted distance table up to scale. A collision-free limit
preserves those ratios and is therefore also a common Möbius image.
Local openness transports along the orbit. A continuous collision-free
path cannot leave it. Thus changing the defective shares requires
relaxing further equations or changing connectivity. This is geometric
rigidity, not a recovery force.

## 3. Conditional dynamical experiments

These are explicit alternatives outside the bare rule. Their purpose
is to distinguish a persistent geometry error from moving energy.
No coefficient was fitted. We assign unit inertia to each position
and let r=x[i]+x[i-1]x[i+1]-1. We compare two different energies

    H = sum |v|²/2 + sum r^p/p,    p=2 or p=4.

Both use zero initial velocities. The defect insertion supplies
potential energy. The unmodified regular state stays at rest. We
allow the original unit lengths and mutual exclusion to fail, since
the original geometry is rigid. Sites can come much closer than one.
The triangular contribution 3/p is a constant and is subtracted from
all reported active-energy fractions. This deletion has exactly zero
influence on the trajectories. In particular its arbitrary offset
cannot by itself be identified with a measured particle rest energy.

Free motion uses velocity Verlet. If V depends only on the ratios,
scaling all positions together preserves V. For the squared size I
about the centre of mass, in its rest frame, this gives

    I'' = 4 K + 2 sum y_i · F_i = 4 K.

The unconfined system released from rest must expand without bound
if it ever moves and remains regular for all time. This identity
excludes an entirely bounded recurrent motion of this free system.
It does not by itself exclude a localized subsystem while other sites
escape. The measured patch radius checks that distinction.

The alternative constrains all positions to the sphere of radius φ.
It uses projected half kicks and exact geodesic drift, followed by
roundoff projection. This removes expansion at the cost of a constraint.
Neither dynamics is generated by the scalar equation. The network is
finite. Loss from a region means redistribution, not dissipation.

The 17-site region is defined before simulating, as the union of the
outside sites of the ten changed rings. Kinetic fractions in windows.csv
are the sum of sampled kinetic energy in that region divided by the sum
over all 120 sites in the same time window. No splitting of interaction
energy between sites is needed. The 'patch_active_fraction' column in the
raw files is a different diagnostic which adds the ten rings' variable
potential energy. Do not read it as a kinetic fraction.

Three integration steps 1/128, 1/256 and 1/512 were used for the direct
release. Raw times are dimensionless. Late spherical paths are sensitive
to step size, and close approaches occur. For p=2 the coarsest run
has about 2.38 percent peak active-energy error, falling to 0.102 percent
at the finest step. At p=4 the finest error is below 0.0007 percent.
The late interval fractions should be read as ranges, not asymptotic
limits or evidence of an exact trapped fraction.

## 4. Prepared motion is a different experiment

relax.py minimizes the added potential on the sphere with L-BFGS.
This is offline preparation and removes energy. It does not represent
the natural release. The resulting coordinates are stationary to numerical
precision, with no claim of a global minimum. The squared-error case
has a nearest pair near 0.261, far below the original separation.
The fourth-power case is sensitive to the start and has very close pairs.

modes.py estimates the Hessian at each relaxed configuration by centred
differences of the force at two step sizes and Richardson extrapolation.
On the sphere it includes the curvature correction and restricts to
tangent directions. The highest-frequency mode of the nominal p=2
solution has squared frequency about 13.3044. Its four largest components
carry 81.71 percent of the squared displacement norm. The four sites
are selected by magnitude, not a prescribed original tetrahedron.

prepare.py uses a chosen displacement along that mode, or separately on
one selected site or one tip. All velocities start at zero. Motion still
requires energy from this displacement. The sample amplitudes are initial
conditions, not predictions of the model. For the final 32 time units of
the 1,024-unit tests, 97.52 percent of integrated kinetic energy lies in
the region at displacement 0.001, and 64.44 percent at 0.01. The four
strongest sites account for 80.70 and 52.19 percent respectively.
At 0.01 the two time steps agree within 0.02 percentage points on both
figures. These are finite durations and selected initial conditions.
No lifetime has been inferred. See the long logs and windows.csv.

## 5. Mass test and limits

The rigid geometry supplies no energy scale, clock or particle momentum.
The extra Hamiltonians put the same inertia on each site. In free space
a uniform boost adds exactly 120 |v|²/2 to either resting configuration.
The defect excess is independent of that boost. This is a test of the
entire network, not a dispersion measurement of a travelling defect.
The new edge is fixed to its labels. There is no evolution law here
that moves the connectivity defect through the network. No particle
rest mass follows. The reported nonzero high frequency does not
establish a particle mass gap.

## Reproduce

Use a Linux shell, Python 3 with NumPy, SciPy and Matplotlib, and g++
with C++17. Run bash replay.sh geometry for the closure and rank tests.
Run bash replay.sh for all tests. Full replay regenerates files in this
directory, compiles a local shared library, and can take several minutes.
Assertions must be enabled. The tests have no external service dependency.
Integrator roundoff and numerical minimizers can vary by platform.

* grow.py, probe.py and rigidity.py are from the previous package.
* growth_3.json holds exact affine data. model.py constructs the change.
* faces.csv and defect_check.log cover all 1,200 placements.
* motion.py, sphere.py and force.cpp implement the diagnostics.
* motion and sphere CSV filenames end in steps per model time unit.
* Prepared CSV filenames give type, displacement, steps per unit and duration.
* The .npy files hold numerical coordinates and the high mode.
* The .log files record checks, convergence and sampled measurements.
* windows.csv and URT_trapping.png are the main summary outputs.

---
