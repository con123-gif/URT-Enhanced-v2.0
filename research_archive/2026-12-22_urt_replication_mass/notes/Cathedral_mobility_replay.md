*From [Cathedral_mobility_replay.zip](../files/Cathedral_mobility_replay.zip), `README.md`.*

# Can the trapped rotation move?

The saved Cathedral model has an independent exchange symmetry at each of four pairs in every cell. This pins the location of a rotation defined by the difference of two spins. The same equations support a calculable change in its internal turning speed with conserved axial charge. The tests do not establish translational inertia, rest mass or general nonlinear stability.

## Reproduce

Run `python3 verify.py` for the supplied data checks with NumPy. Run `sh replay.sh` to rebuild and overwrite the numerical outputs on Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib and g++ supporting C++17. Up to six processes run concurrently. The package includes the model sources from URT_spatial_replay.zip and the paired-spin setup and symmetry test from URT_twin_replay.zip. New scripts are move.py, rotor.py, spincheck.py, verify.py and plot.py. The numerical results are provided as CSVs and logs.

## What stays fixed

A state difference D is the Euclidean norm of the difference between the two visible spins together with the difference between the two local hidden spins. A previously identified compact rotation has D positive. An unexcited aligned pair has D zero.

Let S exchange both kinds of spin at one opposite pair of the 16-cell, in just one cell. The sites are (191,195), (192,196), (193,197) and (194,198) in zero-based numbering. symmetry.py verifies identical bond lists and preservation of the triangle set under each swap. Triple products occur squared. Neither member touches the polygon interactions, E8 octonions or the 50 matched vertices. The intercell springs and gauge links involve only matched geometric coordinates. The vector field therefore obeys F(SX) = S F(X), even if neighbouring cells differ or move.

If S fixes X at any one time, the original and swapped solutions coincide then. Uniqueness in both time directions makes them identical throughout the solution. Hence **the set of pairs with D nonzero is fixed for all finite times**. This includes all 192 pairs of the 48-cell network. The magnitude D may change. The argument does not bound it away from zero, prove robustness to arbitrary disturbances, or forbid redistribution among already unequal pairs. It does exclude exact transfer of this difference to a previously equal pair. It also excludes exact disappearance of a nonzero difference at finite time. In linear response around the aligned background the sector odd under this one swap has support only on this pair, so even infinitesimal transport of the odd component is absent there.

## Energy transport test

The seven-cell periodic line uses the archived joint quadratic bridge and unit intercell springs at 50 geometric vertices. Each cell evolves 11,234 real entries including all 64 complex history coordinates and velocities. The right launch superposes the archived whole dodecahedral geometric pulse and the original balanced visible tilts +1/4, −1/4 on pair 191,195 with aligned hidden spins. Opposite initial geometric velocities in the two immediate neighbours give a directional current. The pulse displacement is centred on cell 0. The prepared current and half-spring bookkeeping put 13.43% of the total outside it at time zero. The left case reverses those neighbour velocities. There is no ongoing drive. The ring size, times and preparations are test choices. No coefficients in the equations were fitted.

Over 129 samples to time 8 the outside share rose to 66.47% at the end. The peak signed energy preference for one neighbour over the other was +0.30308446 in one direction and −0.30308446 in the other. The largest D in any remote pair stayed below 7 × 10⁻¹⁹ in both runs. Remote 16-cell visible spins tilted by up to 0.000205 in a transverse component and remote history amplitudes reached 0.000131. The receivers were dynamically active.

The outside energy in the right run differed from the pulse-only control by at most 1.71 × 10⁻⁹ in absolute model units across all recorded times. This compares energies directly since the denominators differ. Reducing the integration tolerance from 10⁻⁷ to 10⁻⁹ changed the outside energy by less than 2.6 × 10⁻¹². The single-site experiment also failed to excite a remote spin difference. With a destination already tilted by ±1/4096, adding the source rotation changed the measured destination D by at most 1.1 × 10⁻¹⁴ in the tested interval. This is a finite comparison of norms, not an all-time bound or a comparison of every spin phase.

The separate 48-cell network uses 528 gauge links and 481 gauge coordinates with velocities, totalling 540,194 entries. netpure starts the original pair only. netmix adds the whole pulse in cell 0 without the neighbouring velocity preparation. In netmix through time 2 the outside fraction rose from 27.27% to 35.45%, and the largest remote D was 4.62 × 10⁻²⁰. The netpure remote visible 16-cell tilts and history amplitudes were zero. Its energy drift was about 8.83 × 10⁻⁷, so tiny computed energy residuals there should be treated as integration error. The eight-state free energy and gauge kinetic convention are inherited from the archive.

## A different measure of inertia inside a cell

For a pure steady rotation, prepare both visible and hidden spins in the rotating solution. This is a separate family from the original release, in which the hidden spin begins aligned. Take n = (a,0,w) and h = (ay,0,z) at the first site and their half-turns at the partner. Here w = √(1−a²), z = −√(1−a²y²), ρ = √(1+η²+2ηw) and η is inherited unchanged from the model. All other spins stay on the aligned background. A common angular speed Ω about the z axis solves the exact equations when

    Ω = 5 + η tanh(ρ)/ρ − z + wy = z/y − w − η.

The 5 is half the common degree. rotor.py solves for the negative small-ratio branch y near −0.073. The pair's axial charge relative to the background is Q = −2(w+z). Its excess energy is

    E = 10(1−w) + 2[a²y + z(w+η) + r + log(cosh(r)/cosh(ρ))],    r = 1+η.

At a uniform rotation the constrained energy gradient on each unit sphere equals the gradient of ΩQ with Ω held fixed, by the cross-product equations. Thus along the branch dE/dQ = Ω. The local slope I = dQ/dΩ describes how much additional axial charge is associated with a small increase in internal speed. This is a differential rotational response in the model's conventions. No torque or translational force has been applied to infer it.

At a = 1/4 the frequency is 6.78985781, the charge 0.06317802, the energy 0.42879987 and the slope 11.71081265. Independent single-cell integrations at amplitudes 0.2499 and 0.2501 gave 11.71081262 from measured angles over 12 time units. The slope varies with amplitude. The small-amplitude limit is 11.82100250. The energy tends continuously to zero. These values use a pair, not a single spin.

The six phase windings along the six-position direction of the 48-cell network all gave the same total energy 20.5823938194. rotor.py checks the full equations directly for all six and for an inhomogeneous assignment of amplitudes, phases and pair indices. Maximum component residual was below 9 × 10⁻¹⁶. Each pure pair leaves the matched fields zero, so any relative phase between cells is allowed without intercell energy flow. A moving pattern of phases can be prepared this way while each cell's energy remains fixed. This flat frequency branch supplies no finite translational mass measurement.

The five-step scalar URT rule by itself specifies neither these spins nor these links. The claims above refer to the archived coupled model. A derivation of translation for this particular rotation would have to explain how a receiving cell could distinguish its two sites, or show substantial transport on a background with pre-existing differences. No such interaction was inserted here.

---
