# Newton’s Cathedral · Which many-particle states escape repulsion?

9 December 2026 • Cornelius Lytollis’s Cathedral programme

The entropy worker constructed the local pair repulsion on the native five-mode band and numerically found seven ways for two bosons to avoid it. We have now classified the entire zero-energy space of that interaction for **every particle number**. A separate calculation gives two ways to illuminate the two hidden channels individually in a controlled model experiment. Neither result uses a measured constant.

## 1. A many-particle question with an exact answer

| Bosons on one site | Possible symmetric states | Independent states with zero pair-contact energy |
|---:|---:|---:|
| 1 | 5 | 5 |
| 2 | 15 | 7 |
| 3 | 35 | 3 |
| 4 | 70 | 2 |
| 5 | 126 | 2 |
| Every N ≥ 4 | (N+4 choose 4) | 2 |

For four or more bosons, every zero-contact state is a superposition of just two condensates. They are complex conjugates: all bosons occupy one circular quadrupole or its opposite. The interaction repels other independent polarizations. Both senses have the same contact energy, and superpositions can have zero net handedness.

**Derivation.** The isolated-site weak-interaction expansion gives the connected pair operator K = Σₐ wₐ Bₐ†Bₐ, with eight strictly positive weights. Its nullspace is the intersection of the eight pair-annihilation kernels. The corresponding quadratic creation polynomials generate an ideal in five variables. We reconstructed its generators from the five solids and proved equality of the degree-two spans by exact row reduction over the rationals extended by √5. The Hilbert series of the quotient, which counts states surviving all eight constraints, is 1 + 5t + 7t² + 3t³ + 2t⁴/(1−t). The two opposite circular quadrupoles provide independent zero-contact states at every positive particle number. From four onwards they span the whole kernel. A separate occupation-basis diagonalization reproduced the count through seven particles.

Here “zero” means zero energy from the connected second-order pair interaction after subtracting vacuum and one-particle terms. The original five-solid vertex geometry and eight projected pair amplitudes enter the proof. The effective contact inherits the worker’s oscillator quantization, equal stripped channel gains and choice of the lowest five modes.

## 2. What happens when other terms are restored

**Spatial motion and electric flux.** We coupled the five polarizations to a number-conserving ring with dynamical compact electric links, Gauss’s law, the worker’s spin-independent hopping, uniform compensating background, and the local contact. In a basis with real, nonpositive hopping, each ground energy equals the corresponding ground energy of the contact-free scalar ring. This holds throughout this class for any positive contact strength. The electric field can still cost energy, and the total energy can depend on particle number.

To prove the lower bound, write the many-boson wavefunction in ordered position/flux coordinates with a vector of internal amplitudes at each configuration. Replacing each vector by its norm gives a symmetric scalar wavefunction and leaves the diagonal electric energy unchanged. Cauchy–Schwarz bounds the scalar hopping energy from above by the vector hopping energy, bond by bond. The contact is positive. For the opposite bound, multiply the scalar ground state by a product of either one of the two dark polarizations. This saturates the hopping bound and the contact annihilates the state. This argument also permits flux truncations independent of polarization. The scalar comparison follows the same positivity principle as the spin-independent boson ground-state theorem of [Eisenberg and Lieb](https://doi.org/10.1103/PhysRevLett.89.220403). The application here uses the specific spin-dependent Cathedral contact with an exact dark product state.

We diagonalized both Hamiltonians in five cases with two or three sites, two to four particles, and two flux cutoffs. The largest space contained 2,945 states. The largest ground-energy difference was below 9 × 10⁻¹⁵ in native units. In the same case a different, bright polarization paid 0.01080 in contact energy. This test keeps actual link-flux hopping; it omits virtual pair production and polarization-dependent one-particle energies.

**One-particle energies.** In the isolated-site effective operator we separately restored the one-particle self-energies in the worker’s two operator orderings. Normal ordering places the circular pair in the lowest one-particle subspace. Its condensates attain the energy lower bound at every N. The literal ordering instead favors the other three polarizations for one particle. At three particles, the circular state lay 0.01167 model units above the second-order ground coefficient; at ten it lay 0.03008 above. The literal ground-state finite differences have both signs between four and ten particles. A separate interval calculation certifies the sign at four particles, with E₄−2E₃+E₂ between −0.000292259201 and −0.000292259199. These coefficients establish neither a bulk pressure nor the ordering selected by a real material.

**A sufficient occupation for two lowest-energy condensates.** In the literal ordering, the pair repulsion eventually beats the one-particle preference for the other three polarizations. A certified four-particle matrix bound gives K₄ ≥ 0.000147 nₜ, where nₜ counts bosons in those three polarizations. Applying it to all four-particle subsets gives Kₙ ≥ 0.000147 (N−1) nₜ / 3. At N ≥ 94 this exceeds the one-body advantage per transverse particle, 0.0045297472 in model units. The complete local second-order effective operator then has exactly the two-dimensional circular ground space. Normal ordering gives the same ground space at every positive N. The number 94 is a proved sufficient occupation for the literal calculation. The onset could be lower. The expansion is at fixed N; its accuracy for the exact finite-coupling Hamiltonian at high occupation remains open.

## 3. A direct test of the control law

Prepare one dipole-like normal mode with opposite x disturbances on the tetrahedron and octahedron. Combine it with a dodecahedral quadrupole-shaped disturbance q ∝ (x²−y²) + c(x²+y²−2z²). Compare the complex output with the dipole applied in opposite senses; half the difference isolates the interference term. Both launch shapes are exact normal modes of the five-solid harmonic stiffness. For unit-normalized inputs the face geometry fixes these two settings:

| Shape setting | P3 mixed amplitude | P5 mixed amplitude |
|---|---:|---:|
| c = (2+√5)/3 | 0.085864 | exactly zero |
| c = √5−8/3 | exactly zero | 0.187493 |

The nulls follow from symbolic face-projection identities. Two numerical checks with different clock twists followed all 50 vertices, 24 clock sites and 64 histories. Leakage after history propagation was below 2.2 × 10⁻¹² in amplitude relative to the surviving channel. The cancellation applies to the difference signal; a single preparation can also have a background from the individual waves. The controlled launches and their readouts have not yet been identified in a measured material.

In the nonlinear fixed-clock action, simply reversing a force does not exactly reverse the resulting motion. The replay derives the correction from the measured collective coordinates and the model stiffness. At a fixed test waveform both corrected configurations were local minima, with lowest curvatures 2.519 and 2.530. The correction reduced a 2.74% force error to numerical precision. Stronger forced examples lose stability. This is an additional model test, independent of any claim of autonomous preparation.

## 4. Other completed checks

* **Hidden first decay.** We replayed the published first-passage calculation. In the specified reciprocal collision model, multiplying all two-body collision rates by any positive common factor relative to decay still leaves at least 91.8% of first decays in P3 on one energy shell and at least 92.7% on the other. The enclosures use monotonic resolvents and numerical scattering inputs. A lower shell admits P5 alone. These are conditional first-event fractions, separate from residence time or steady populations.
* **Current direction.** On the uniform reciprocal six- or 24-site nearest-neighbour ring, a localized excitation has equal probabilities of going either direction when its position is measured at a fixed interval, even at a twist carrying persistent current. With the distinct positive-frequency recoil dispersion and the same twist, the bias varies with the readout time and can reverse. This is a prediction for a specified clock-position measurement in the model. The time scale and its identification with successive spatial exits remain open.

## Worker handoff

Entropy Dynamics and Proof Integration can now use the exact nullspace to retain all surviving many-particle states while deriving the microscopic one-body term and virtual recoil in the same spatial theory. Physical Observables has two geometric null settings to test on independently identified phase-resolved readouts. The important empirical targets remain spontaneous population, the ordering selected by actual dynamics, and a physical measurement that distinguishes the two channels.

[Entropy worker’s starting calculation](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/6c1493bdfafe208b651eac305c057d3bf2fa2890/claude_team/cathedral_bots/entropy_dynamics/runs/20261209T133319Z/REPORT.md) · [Hidden decay checkpoint](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/12c256b4a198cbc2607abc0db6bdc6cf47419591/claude_team/cathedral_bots/hidden_selector/runs/20261209T133535Z/CHECKPOINT.txt) · [Native five-solid action](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24778c6d47ffa1b4eba7e1c884840313324c859/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py)

The source and numerical outputs are included in [replay.zip](replay.zip). Extract it and run `python run.py` using NumPy, SciPy, SymPy and mpmath. The original oscillator and geometry sources are pinned to their public checkpoints.
