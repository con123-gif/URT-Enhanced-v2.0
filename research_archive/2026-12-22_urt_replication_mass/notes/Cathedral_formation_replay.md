*From Cathedral_formation_replay.zip · [001](../parts/Cathedral_formation_replay.zip.001) [002](../parts/Cathedral_formation_replay.zip.002) [003](../parts/Cathedral_formation_replay.zip.003), `README.md`.*

# Can a small disturbance form a dodecahedral rotation?

**Finding.** A real random displacement released from rest can develop nearly circular internal motion in the five lowest coupled dodecahedral modes. A checked example later became elliptical and changed orientation. Removing the interaction with the 64 history coordinates still gave near-circles. The earlier prepared rotation carries nonzero phase charge. An initially uncharged state cannot convert wholly into that rotation. No physical rest mass was established.

![One example from rest](../files/Cathedral_from_rest.png)

## 1. What the experiment used

This is a test of the user's saved Cathedral_stability_replay.zip real-time comparator. The Hamiltonian and gains were held fixed, with no fitted parameters, added damping, continuing drive or new interaction. The original scalar replication equation alone does not determine that Hamiltonian, its equal kinetic weights, entropy term, real-time law or the conversion of a disturbance into field data. Those assumptions are inherited. The amplitudes, sampling, random seed, trial durations and circularity cutoffs are test choices. Releasing a displacement supplies potential energy, even when velocity vanishes.

All 190 complex geometry coordinates and 64 complex histories of the five-solid real-time action are accounted for. The code verifies that the orthogonal projector onto 28 geometry and eight history directions commutes with the harmonic operator and contains the entire nonlinear force. The other 162 geometry and 56 history directions evolve independently as linear oscillators or free coordinates. They are included through exact separation and energy accounting. A uniform-velocity free coordinate can drift. It cannot feed the coupled modes. Seven direct full 254-complex-coordinate integrations check this separation. The entropy population is evaluated at every force step. It is an equilibrium response without a separate evolution equation. The saved 24-slot Euclidean action, Q153 gauge matrix and 1,063-site E8 hierarchy have no specified shared time evolution with this action. They were not glued onto the model.

## 2. Launches and diagnostics

One reference period is 2π/√2 in model time. An amplitude is the Euclidean norm of the initial displacement. The 384 broad trials consist of 32 independent directions in each of four groups, each reused at 1/64, 1/16 and 1/4. Real and complex displacements in the 190 geometry coordinates from rest give 192 cases. Another 96 have independent complex geometry displacements and velocities. The last 96 have complex displacements and velocities across geometry and histories. For noisy velocity tests the norm of the velocity is √2 times the displacement norm. Directions are normalised Gaussian samples. The reproducibility seed is 20261221.

Extra controls use 96 random complex shapes already restricted to the dodecahedral stiffness-two space released from rest, and another 96 in that space with a circular launch velocity. Three prepared positive controls use the archived seed-2 solutions. The main runs span 256 periods. The first four directions in each group were continued to 2,048 periods in separate runs. A separate census displaces each of the 254 coordinates alone at 1/16 from rest. All nonprepared ensemble trials were repeated with dynamic history coupling disconnected in both directions, retaining the original geometry self-interaction and its instantaneous entropy. This tests the need for dynamic histories specifically. It does not remove every nonlinear term. With all nonlinear terms absent a rest release in the degenerate low modes is exactly a straight cosine.

**Two distinct kinds of rotation matter.**

1. Let x and p be the position and velocity in the five stiffness-two modes, and ω=√2. Regard complex entries as real components in twice the dimension. The circularity C is

       C = 2ω sqrt(||x||² ||p||² − Re(x†p)²) / (ω² ||x||² + ||p||²).

   C is zero for collinear motion and one for orthogonal position and velocity with matching scaled norms. A high instantaneous score alone does not demonstrate sustained rotation. We track C over time, the normalised oriented area in the real five-dimensional runs, and actual one-period trajectories. The figure projects each of the three cycles onto its own local plane, rescales its largest radius to one and displays all 201 samples. The first plane uses the leading transverse direction since velocity is zero. These are internal modal coordinates, not an object moving through physical space.

2. The archived orbit is a common complex phase rotation. Its energy in a single phase sense within the five low modes is diagnosed by the larger of

       E± = ||ωx ∓ i p||² / 4.

   We also project those two amplitudes onto the saved normalised low-mode shape and its complex conjugate, taking the largest squared overlap. This is the shape score. The sense score allows every shape, including symmetries not represented by that particular template. The two scores are normalised to initial interacting energy unless marked total. Neither identifies a physical particle.

## 3. Results

In the main 384 broad trials both history quartets were active, but the largest sampled energy in any single low-mode phase sense was 17.19% of the interacting energy, or at most 2.67% of the full initial energy. The strongest saved-shape score was 6.786% of interacting energy, or 1.051% of the initial total. The maximum increase in that shape score was 0.270 percentage points of initial total energy. The prepared controls retained over 99.99999% of their interacting energy in the shape score. The one-coordinate census gave a maximum increase of 0.00221 percentage points of total energy in the entire low space. None of this excludes small transient components.

The long real-displacement check revisited 32 geometry-only directions, all from rest at 1/4. The same directions were used with and without the dynamic histories. Each was examined for 16,384 reference periods. Counts are descriptive for this sample, not probabilities of formation.

| Peak C reached at least | Full coupling | Dynamic histories disconnected |
|---|---:|---:|
| 0.90 | 28/32 | 26/32 |
| 0.95 | 22/32 | 25/32 |
| 0.99 | 17/32 | 18/32 |

Twelve directions passed 0.99 in both cases. Five passed only with the history coupling, six only with it disconnected. This does not establish that the coupling favours or suppresses formation. All three step resolutions give the same marginal counts. Some late trajectories are sensitive to numerical resolution, so individual timings across the full ensemble should not be treated as converged.

**Selected example.** Index 1 was chosen for detailed follow-up after looking at the first four long cases. The low space held 2.8915% of total energy initially and 2.8889% at period 2,700. Thus its motion reorganised with little change in its energy. C reached 0.999967 there. Direct integration over the next cycle gave minimum divided by maximum radius 0.991395 and a maximum relative distance from its local plane below 0.00068. The longest run of C≥0.99 was 878 consecutive once-per-period samples. At 5,373 periods C was 0.42163 and the radius ratio was 0.22169. By period 11,759 its normalised oriented area projected onto the earlier plane with signed value −0.8642. The plane and direction were not locked. With dynamic histories disconnected, the same launch gave C=0.999993 near period 2,468.

**Smaller disturbances.** A quadratic history source and cubic leading geometry correction motivate checking times proportional to the inverse squared amplitude. The following are predetermined rescaled checkpoints after selecting the first example. They are not independent discoveries of peak times or a proof of scaling.

| Amplitude | Checkpoint in reference periods | C | Radius ratio over next cycle |
|---:|---:|---:|---:|
| 1/4 | 2,700 | 0.999967 | 0.991395 |
| 1/16 | 43,200 | 0.999862 | 0.983513 |
| 1/64 | 691,200 | 0.999882 | 0.984726 |

## 4. What conservation settles beyond the simulations

Let z,y be active geometry and histories, with velocities u,v. The exact phase symmetry has conserved charge Q=Im(z†u+2y†v). The isolated 36-complex-coordinate sector has its own charge because it does not exchange with its complement. Starting from rest gives Q=0. Real initial data stay real. A real elliptical motion can have a nonzero oriented area in two geometry components while its complex phase charge remains zero.

A stronger constraint follows from the actual energy. For either sign σ=±1 complete squares in E−σωQ. The velocity terms become half the squared norms of u−iσωz and v−2iσωy. The geometry potential remaining is half the sum of (λ−2)|z|², with all active λ≥2. Write S for the weighted eight-component history source, including the original gain on the second quartet. For each history with stiffness μ=16 or 18 the remaining terms are

    (μ−8)/2 |y−S/(μ−8)|² + [1/4 − 1/(2(μ−8))] |S|².

Both terms are nonnegative. The entropy contribution is also nonnegative since it is minus the log of a weighted average of exponentials of nonpositive arguments, divided by positive η. It follows that E≥ω|Q|. The low-mode kinetic square alone further implies

    E± ≤ (E ± ωQ)/2.

So a rest launch can never put more than half the interacting energy into either phase sense. This holds at every time and allows oppositely rotating components. For the particular 384 broad launches, the largest of these theoretical one-sense ceilings was 56.90% of the interacting energy. This rules out complete conversion at the measured energies into the prepared nearly single-sense orbit. It does not exclude a smaller rotating component with compensating charge elsewhere.

**Mass.** The three prepared energies were 0.000488281250012, 0.00781250000307 and 0.125000000785 in archived units. Their scale follows the launch amplitude. The classical equations allow continuous amplitudes. No preferred nonzero rest energy or energy-versus-spatial-momentum relation was obtained. This internal motion cannot establish physical mass or the stability of a travelling object.

## 5. Numerical checks and replay

Run `sh replay.sh` from the extracted directory with Python 3, NumPy, SciPy, mpmath, Matplotlib and g++ with OpenMP on Linux. Regeneration needs about 1 GB of temporary space. Only fast harmonic motion is solved exactly in the split integration. The active nonlinear update uses fourth-order symmetric splitting. The C++ follow-up implements the same split on the invariant real subspace and matches the Python circularity calculation within 3e-14 over the first 256 periods at identical step counts. The main scan uses 32 steps per period and samples four times per period. A subset was repeated at 64 steps. The long real ensemble uses 32, 64 and 128 steps per period, sampled once each period. Selected one-period orbits use an adaptive DOP853 integrator at 201 times.

- Seven full-coordinate DOP853 checks cover 32 periods. At 64 split steps per period the largest difference in the monitored low, sense and shape energy fractions across those checks was below 6e-9. See direct.csv.
- In the broad 256-period scan the maximum relative interacting energy drift was 5.43e-7 and maximum scaled charge drift 2.61e-12. The 128-step long real ensemble had maximum relative energy drift below 1.3e-9. In the selected example the largest C difference over 16,384 periods between 64 and 128 steps was below 4.2e-5. Across all 32 directions the worst pointwise difference was 0.567 with feedback and 0.837 without it. The peak differences were at most 0.026 and 0.000019, respectively. At the 691,200 checkpoint the 32-step and 64-step C values differed by less than 7e-7.
- The archive contains source code, initial solutions, summary logs, per-trial CSVs and sampled traces. Full-resolution intermediate arrays are regenerated by replay.sh. In stats files, low, sense, shape and hidden are energy fractions, and area is C times the low energy fraction. An off suffix refers to the matched control. In sample_real files the ratios columns are C, low energy fraction and relative energy error, and coeff gives the ten signed area components. The ordering in trace files is E, Q, low, sense, shape, bare driven-history energy, area numerator in energy units, Y3 norm, Y5 norm. See simulate.py and summary.py for details. Long run timings can depend on numerical libraries and eigenvector bases.

---
