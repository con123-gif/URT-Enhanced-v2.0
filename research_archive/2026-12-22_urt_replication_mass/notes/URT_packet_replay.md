*From [URT_packet_replay.zip](../files/URT_packet_replay.zip), `README.md`.*

# URT | Five cubes, ten belts and the energy test

Cornelius Lytollis · Newton’s Cathedral · 21 December 2026

**The copying rule alone does not force the rotating vibration into energy packets.** A specific way of applying it across a dodecahedron gives a smallest nonzero geometric mismatch. Its ten shapes recover the ten belt locations exactly. The present equations leave open how a copying failure supplies a rotating excitation with a conserved physical energy and momentum.

![Cube pair and the corresponding belt](../files/Cathedral_cubes.png)

## 1. What follows from the original rule

The scalar rule in the contact archive is y + xz = 1 with shares between 0 and 1. There is no energy, time unit or direction of propagation in that equation. If x and y are consecutive samples with both strictly between zero and one and x+y>1, solving repeatedly gives

    x, y, (1−y)/x, (x+y−1)/(xy), (1−x)/y, x, y, …

Direct substitution verifies the five-step closure. There is a continuum of inputs arbitrarily close to the constant α = (√5−1)/2. Linearisation there gives a phase step of ±4π/5. The period is fixed while the displacement can be arbitrarily small. This is an exact counterexample to a forced amplitude unit from the one-dimensional relation.

For a direct test I took the normalized stiffness-two component of the earlier rotation and used its real parts at phase 0 and 4π/5 as the first two displacements about α. I completed all twenty temporal sequences exactly by the formula above. Reducing input amplitude from 1 to 1/128 changed the magnitude of the corresponding projected harmonic from 0.97290 to 0.0078084. A pure sinusoid fails the nonlinear equation, whose extra harmonics matter. These sequences test the temporal relation only. A nonconstant interior five-cycle cannot also have ordinary period 24 because 5 and 24 are coprime. The archived twisted clock has a different boundary condition.

## 2. Applying the rule to the dodecahedron

I used one shared scalar per vertex and imposed the same rule at every corner of every pentagon, with the two adjacent vertices providing x and z. This symmetry-preserving extension is an explicit modelling decision. The original line equation does not select it uniquely.

At a vertex of value b, the three products of pairs of neighbouring values all equal 1−b. For 0<b<1 all three neighbours must have the same value strictly between 0 and 1. This propagates over the connected graph. Every length-two walk then has equal values at its ends. Odd pentagons force the single uniform solution α.

The remaining solutions are binary. A zero requires two neighbouring ones on each face. A one cannot have two adjacent ones on that face. Every pentagon therefore has exactly two zeros, giving 8 zeros on the whole solid. I checked all 1,048,576 binary assignments against all 60 corner constraints. Exactly five survive. Their zero sets are five inscribed cubes.

Write Zᵢ for the 0/1 indicator of a cube's eight vertices. Distinct cubes share two opposite vertices. Each vertex is in exactly two cubes. The centred masks Zᵢ − 2/5 have rank four and Laplacian eigenvalue 5. Under the dodecahedron–icosahedron dual relabelling they lie in the kernel of the vertex-to-face incidence transpose and span the hidden 4₅ quartet, embedded at history stiffness 16. This is an identity between spaces. A static cube actually has zero source through the archived geometry input map.

## 3. Where the geometric unit appears

For three successive admissible rows a,b,c, the temporal mismatch is e = b + ac − 1, with pointwise multiplication. Across all 216 triples of the six states, only the uniform triple copies exactly. In particular two neighbouring cube masks always overlap, whereas a temporal zero requires both adjacent values to be one. Among the 125 binary triples the least sum of absolute errors is 6, attained by all 60 ordered triples of distinct cubes. This cost counts failures. It is not an energy.

Let P be the orthogonal projector onto the five-dimensional dodecahedral vertex eigenspace of stiffness 2, where the earlier rotation is concentrated. P kills constants and each cube mask. Consequently Pe vanishes unless the two outer rows belong to different cubes i,j. In that case Pe = P(Zᵢ Zⱼ). The middle row drops out. No amplitude normalization is used.

**Result** · 96 triples project to zero and 120 project to one of ten vectors pᵢⱼ, all of norm exactly 1. Their mutual inner products are ±1/3. Integer arithmetic checks the complete projector and Gram identities in geometry.py. With Z the five-row mask matrix and B the ten-row pair-intersection matrix, the identity is

    12P = 6 BᵀB − 2 ZᵀZ + J

where J has every entry equal to one. The right side squares to 12 times itself, has trace 60 and lies in the stiffness-two space. For the ten-row matrix R of the projected vectors, RᵀR = 2P.

**The lower bound even survives arbitrary signed integer addition at a common phase.** For v = Σ nᵢ pᵢ, three times its squared norm is an integer congruent to 3(Σ nᵢ)² modulo 4. This follows from the diagonal 3 and off-diagonal ±1 of 3RRᵀ. The first possible positive value is 3, giving norm at least 1. At equality all ten numbers 3〈v,pᵢ〉 are odd and their squares add to 18 by the frame identity. One must have magnitude 3, forcing v = ±pᵢ. I also checked all 59,049 sums with coefficients −1,0,1.

This gives a minimum for this particular set of real geometric errors. No equation requires physical amplitudes to remain in that set. For example, if coherent sums of independent 24-slot phases are allowed, the three phases π/4, −π/4 and π give a resultant of length √2−1 along the same axis. Repeating the construction with integer counts permits arbitrarily small lengths. This is a sensitivity test, not a new dynamical law.

## 4. Independent comparison with the earlier ten belts

After dual relabelling, applying the incidence transpose to each p gives six entries +1/2 and six entries −1/2. The negative sites match, one for one, the six-vertex supports in the archived patterns.npz. Pulse order maps to zero-based belts 7, 0, 9, 2, 8, 1, 3, 4, 5, 6. No belt data entered the binary search or projector. The matched complex belt has zero inner product with that real mask because its three phases cancel. Matching the occupied sites does not determine the phase progression.

## 5. Energy, hidden response and the mass test

I tested a candidate conversion by placing each projected residual directly into the archived five-solid geometry with zero velocity. This identification is an extra test assumption. There was no fit or rescaling. All 190 complex geometry coordinates and 64 histories were available. The eight driven directions are inside those histories. The real initial data preserve the real subspace exactly. The ten source vectors collectively span both hidden quartets, with numerical rank eight.

| Cases | Bare geometry energy | Full energy with empty histories | Energy after static history relaxation | Lowest 24-slot action per slot |
|---|---:|---:|---:|---:|
| 6 | 1 | 1.000184980 | 1.000174702 | 1.001453911 |
| 4 | 1 | 1.000722437 | 1.000682296 | 1.001961522 |

The common bare energy is ½pᵀLp = 1. Hidden costs split it into two groups. Static relaxation solves all history equations at fixed geometry, with denominators 18 and 16 on the driven subspaces. In a separate calculation I tested all ten shapes at all 24 windings using the original Euclidean action and verified each reduced action against the unreduced expression. Winding 9 was lowest in the scan. Euclidean action per slot is not a measurement of rest energy. Geometry amplitudes were held fixed for that scan.

In the archived real-time comparison I released all ten shapes from rest for 32 bare periods, at two solver tolerances. Both quartets responded. The lowest sampled energy in the stiffness-two sector was 0.998358 of the initial bare unit. Maximum sampled total-energy drift at tighter tolerance was 2.31 × 10⁻¹². This shows persistence in a finite internal sector. It does not establish spatial confinement or long-time stability.

**Why the launches cannot become the entire previous rotation** · The conserved phase charge is Im(z†ż + 2y†ẏ). It vanishes for the real launches, and their equations keep them real. The unit-amplitude target has charge 1.414213666 and energy 2.000000201. A pure target at any nonzero amplitude has nonzero charge. Without a balancing excitation or a new phase-generation rule, full conversion is excluded. I also solved the rotating equations again below the proposed unit. At amplitude 1/64 the force residual was below 6 × 10⁻¹⁷, active fixed-charge curvature was positive and energy was 0.00048828125. Hence the classical field equations admit rotations well below the geometric mismatch unit.

**Motion** · The finite internal geometry lacks a prescribed physical momentum operator for this rotation. I reran the original open-line transport calculation as a separate check. Among 690,912 overlapping grid trials, 2,140 triples copied exactly. All 444 exact cases with subunit centre speed had positive variance acceleration. For finite profiles with alternating tails the exact moment identity gives S(t+1)−2S(t)+S(t−1) = 2(1−v²) for spatial variance S. At rest it spreads. This is a result for the original line sector, not a moving dodecahedron simulation. A physical dispersion curve for the combined object cannot be extracted from the available equations.

**Scope** · The no-fit geometric counting is independent of the Cathedral gains. The energy tests inherit the archived gains, equilibrium entropy, bridges and real-time unit inertia. No joint dynamics for the separate E₈ model and these histories was assumed. A quantum theory could add an energy spectrum. The scalar recurrence does not supply its quantisation law, identify an energy quantum with a copying error, or specify a spatial rest frame for this mode.

## Reproduction

Run `sh replay.sh` from the extracted directory with Python 3, NumPy, SciPy, mpmath and matplotlib. Inputs come from Cathedral_stability_replay.zip, Cathedral_ten_vibrations_replay.zip and URT_inertia_contact.zip in the saved research. The code runs offline. See triples.csv, pulses.csv, clock.csv, rotations.csv, response.csv and dynamics.npz for computed data. geometry.npz contains the integer projector and pulse numerators. The original on-site code is hash-checked by source/basics.py.

---
