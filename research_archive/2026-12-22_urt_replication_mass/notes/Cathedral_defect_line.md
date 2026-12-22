*From [Cathedral_defect_line.zip](../files/Cathedral_defect_line.zip), `README.md`.*

# Does a line defect localise an oriented vibration?

## What ran on 20 December 2026

An independent numerical experiment and a computer-assisted all-time
bound on the 120-site 600-cell. The 600-cell coordinates and adjacency
routine come from con123-gif/URT-Enhanced-v2.0, branch newtons-cathedral,
commit e0b9ce1717c2f714bba1924dcbecb3b5b7e57433. The included MIT source
cathedral_engine/native_600cell.py has Git blob ID
faeb01805bd28625a7d54e9991bfffcffed2dd12. The source was retrieved
unchanged and its hash checked. Its 10-decimal coordinates were snapped
back to the generating golden-ratio alphabet and the graph rechecked.

The user supplied a summary of Claude's results. Claude's ZIP and full
artifact were unavailable. This is a new test of a specified model on
the repository geometry. It does not re-run Claude's growth, history,
mass, or dispersion tests. No production engine file was changed.

## Result in plain language

The normal vibration selected most strongly by the twisted ring has
99.595% of its squared amplitude there. Half of the energy in a link
is counted at each end. With that convention, the energy of this pair
of modes ranges from 49.7478% to 99.595% on the ten sites as kinetic
energy changes into elastic energy. The ring and its first neighbours
together contain 60 of the 120 sites. The corresponding mode energy
on those 60 sites stays above 99.91%. These numbers are numerical.

A simpler launch uses ONLY the ten sites, with alternating transverse
velocities and zero displacements. It does not require initialising
the surrounding sites or using a calculated eigenvector. For the
specified ring and one transverse direction, certify.py establishes
these conservative lower bounds for all real times in this model.

- Ten ring sites alone retain more than 48.73% of total energy.
- The ring plus its 50 neighbours retain more than 99.61%.

The ring is deliberately prepared and the initial velocity supplies
energy. No external drive acts subsequently. This is a finite
conservative linear system. It neither produces energy from zero nor
demonstrates a particle rest mass, a moving defect or an infinite
volume bound state. It is not derived from the scalar five-step URT law.

## Assumptions and controls

Each vertex x is represented by a unit vector in R4, with 12 neighbours.
The Euclidean chord length is 1/phi, so unit chord length would give
radius phi. A field has three real tangent components at each site.
For every undirected edge ij define an orthogonal map U from j to i.
The force is minus the gradient of the summed edge energies

    V_ij = ||q_i - U_ij q_j||^2 / 2
    q'' = -L q
    L_ii = degree(i) times identity, L_ij = -U_ij, U_ji = U_ij^T.

Unit inertia and unit intact bond strength define the model time.
No measured input or fitted coefficient is used. The orientation
rule, defect, wave equation, energy accounting and launch are model
choices. A half turn means 180 degrees on each of ten line edges.
It is an imposed line of changed connections, not a claim that a
lattice disclination forms spontaneously or that it carries a specified
topological flux.

- Exact copying keeps the three components in the quaternion frame
  (xi,xj,xk) fixed, with i,j,k the imaginary quaternion basis.
- Relative copying transports a tangent vector v at y to x by
  v - (v dot x)(x+y)/(1+x dot y), along the shorter great circle.
- Clean uses that rule on every edge. Switch uses the other rule
  on the ring. Cut removes the ten ring bonds but keeps all 100
  ring-to-exterior bonds. Half turn applies the chosen rule then
  rotates by pi about the destination edge tangent. One restored
  returns one of these ten connections to its ordinary value.

The clean exact-copy minimum eigenvalue is zero. For relative copying
the calculated minimum of L is 0.7639320225002, matching 2/phi^2.
This is an eigenvalue, or squared angular frequency under the chosen
wave equation. It is not a measured energy or a rest mass. The strongest
twisted mode is a doublet at 9.98190820756, inside the clean spectral
range. The clean graph is finite and its spectrum is discrete.

For exact copying the clean lattice even admits a compact eigenvector
with eigenvalue 14. Place opposite signs at successive ring sites in
one fixed frame component and zero elsewhere. Each exterior neighbour
sees a cancelling pair. With relative transport the exterior coupling
matrix restricted to the ring instead has numerically full column
rank, smallest singular value 0.2839902. Altering only the internal
ring edges therefore cannot give strictly zero exterior amplitude
within this relative-transport model. The observed tail is small.

## Numerical controls and what stays local

launch.py evolves all 360 components by the complete symmetric
eigendecomposition. Each time sample tests all transverse launch
directions by the extrema of the resulting two-dimensional energy
form. The initial velocities alternate plus and minus a fixed unit
normal to the ring plane in R4, scaled by 1/sqrt(10). This is a tangent
vector at each ring site. The table gives minima over 6,401 samples
from 0 to 400 at spacing 1/16, and over the transverse launch directions.
The bounds in the first section are separate from these sampled values.

| Relative transport | 10 sites | 60 sites |
|---|---:|---:|
| Clean | 0.35% | 6.39% |
| Half turn | 49.16% | 99.68% |
| Cut | 49.16% | 99.68% |
| One restored | 32.74% | 85.37% |

Total energy drift stayed below 5e-15 in the sampled runs. The twisted
and cut results coincide because the twisted internal bonds have zero
strain on the subspace reached by this launch. The effect cannot be
attributed uniquely to a twist. Restoring one edge weakens retention.
A kick at only one ring vertex, averaged over three orthogonal axes,
places only 6.64% of its energy in the most concentrated doublet. This
does not count contributions from other modes.

## All-time certificate

certify.py uses exact Q(sqrt(5)) computations on the ring listed below
and alternating velocities in the fourth ambient coordinate, normal
to its plane. This is one specified polarization. The result for other
rings and polarizations was tested numerically. In ascending, zero-based
repository vertex order, the sites in traversal order are

    0 1 33 75 107 119 118 86 44 12

Write v for the initial velocity and M for the cut operator. Direct
vector arithmetic verifies that v, Mv and M^2v see zero strain on
all twisted ring links, and that the cubic with coefficients printed
in certificate.log annihilates v. Thus the cut and twisted operators
coincide on this invariant subspace. In particular no approximation
by keeping only the dominant mode is necessary.

For the three different positive roots x of the monic cubic p with
coefficients c0,c1,c2, the modal velocity is

    w_x = [M² + (x+c2)M + (x²+c2*x+c1)I] v / p'(x).

The displacement and velocity contributions are sin(sqrt(x)t) w_x /
sqrt(x) and cos(sqrt(x)t) w_x. For the exterior region form kinetic
and elastic Gram matrices K and P on these modal vectors, divided by
||v||². Include the two inverse frequencies in P. For each ordered
pair i,j, its contribution to exterior energy as a fraction of the
total is bounded above by max(abs(K_ij),abs(P_ij)), since the sum of
the absolute cosine products and absolute sine products is at most
one. Sum those bounds and subtract from one. The root brackets use
rational bisection and exact rational interval arithmetic. The
thresholds are checked directly before any decimal interpretation.

## The two- and three-step route comparison

modes.py separately places (0,1,0,1,1) twice along the decagon as
initial velocity coefficients, once in a fixed quaternion frame
and once with the initial direction parallel transported around the
unmodified great circle. This spatial mapping is an explicit probe.
It does not follow from the scalar URT rule. Neither is the alternating
transverse launch used above.

For the relative half-turn case the maximum fraction in the strongest
doublet over initial directions was 17.38% with copied components and
numerically zero with parallel-carried directions. The doublet has
Fourier indices 4 and 6 out of ten in the left quaternion frame.
A five-site repetition alone does not explain the high retention.
The two orientation choices for the launch must be distinguished
from the rule used to propagate the field.

## Replay and files

Run bash replay.sh in this directory. Tested with Python 3.12.16,
NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib. Keep assertions
enabled. The certificate can be run separately with python3 certify.py.

- test_line.py, spectrum.csv and summary.csv give the eight combinations
  of inheritance and defect. Eigenspaces are grouped at 1e-8 numerical
  resolution. Maximal line content is the largest eigenvalue of the
  line projector restricted to each eigenspace. This avoids reliance
  on a solver's arbitrary basis in degenerate spaces. avg_return is
  a separate dephased squared-amplitude diagnostic for exp(-itL),
  not a wave energy fraction.
- modes.py, modes.csv, rings.csv and doublet.csv give all-phase energy
  fractions, route tests, and the 72 equivalent great decagons.
- launch.py and motion_*.csv give the full time traces and controls.
- certify.py and certificate.log give the exact all-time bound.

---
