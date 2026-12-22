*From [URT_twin_replay.zip](../files/URT_twin_replay.zip), `README.md`.*

# Two spinning sites that cannot drive their neighbours

22 December 2026 • URT and Cathedral tests • All values are in model units.

## What the calculation establishes

The existing linked Cathedral equations admit a rotating excitation confined forever to a pair of opposite vertices of the 16-cell and the links that touch them. There are four choices of pair. The proof below treats one pair at a time. It requires a prepared difference between the sites and an aligned background. A small tilt on just one of these sites puts half of the initial quadratic energy into the protected linear motion. The finite nonlinear one-site experiment shows partial retention over the measured time.

This is a result within the archived model. It uses its existing spin dynamics and geometry, with no new fit or added interaction. The five-step scalar recurrence alone does not specify these ingredients. A distinct conservative extension of the scalar recurrence helped identify the pairs. Its extra choices and separate tests are given at the end.

## How to reproduce

Unpack into a fresh directory. On Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib and g++ with C++17, run `sh replay.sh`. This rebuilds the native libraries and regenerates the logs, data and figure, replacing the supplied results. The nonlinear runs use up to six workers. To check only the proof against the saved trajectory, run the following from the extracted directory.

```sh
cd joint
export OPENBLAS_NUM_THREADS=1
g++ -O3 -std=c++17 -fPIC -shared faces.cpp -o faces.so
python3 symmetry.py
python3 reduced.py
```

The existing model comes from the user's Cathedral_joint_replay.zip. The joint folder contains the code used for one linked cell. The new tests there are symmetry.py, twin_run.py, outside.py and reduced.py. The original nonlinear force and its accelerated version are compared directly. The root folder holds a separate scalar experiment. Output files are included so the results can be checked without rerunning the long integrations.

## The geometry

graphs.py groups all 1,063 vertices by their complete lists of neighbours, using 12,968 undirected links. The only repeated lists belong to these four nonadjacent pairs in the 16-cell, numbered from zero.

| Pair | Shared neighbours |
|---|---|
| 191, 195 | 0, 1, 4, 5, 192, 193, 194, 196, 197, 198 |
| 192, 196 | 0, 1, 4, 5, 191, 193, 194, 195, 197, 198 |
| 193, 197 | 2, 3, 6, 7, 191, 192, 194, 195, 196, 198 |
| 194, 198 | 2, 3, 6, 7, 191, 192, 193, 195, 196, 197 |

Each swap preserves the graph and the triangle list up to ordering. Triangle orientation drops out of the squared scalar triple product. Neither member appears in a polygon term, an E8 site or the 50 sites coupled to the geometric field. symmetry.py checks these facts. They matter because a matching graph alone would be insufficient if a different interaction distinguished the two sites.

## Proof for the nonlinear model

Use the aligned relative equilibrium in large.py. Background visible spins point along the unit vector e in the z direction and hidden spins along −e. The E8 octonion variables keep their background motion. In particular their two vectors rotate together under −L[2], preserving the aligned bilinear. The geometric and history fields and their velocities start at zero. Use the archived quadratic bridge in model.py. The cell has 11,234 real entries, including 190 complex geometry coordinates and 64 complex histories with their velocities.

Write the first active visible spin as n = (u₁,u₂,w) and its hidden spin as h. Rotate both by π about e to obtain the second site's spins. The visible sum is 2w e. At each common neighbour the transverse drives cancel and the remaining axial change gives zero torque. No triangle contains both sites. Every triangle has at least two parallel spins, so its scalar triple product and the gradient of its square vanish. All other interactions remain on their background solutions. The dynamics at the two active sites are related by the same half-turn. The vector field is therefore tangent to this set of states. Uniqueness keeps the trajectory there, and the unit spheres keep the reduced motion bounded.

Removing terms parallel to n in the cross product gives the exact two-spin equations for one member, with d = 10, η inherited from the archive, ρ = |n + ηe| and r = 1 + η.

    dn/dt = n × [h − (d/2 + η tanh(ρ)/ρ)e]
    dh/dt = h × (n + ηe)

For the demonstration set u = (1/4,0), w₀ = √15/4 and h = −e. The transverse amplitude is a chosen initial condition. No forcing is applied afterwards. The confinement proof works for any initial spins in the stated symmetry. The following extra bounds prove continuing rotation for this launch.

* The axial sum w + h_z = w₀ − 1 is conserved by cancellation of the two cross products. Thus w ≤ w₀ and |u| ≥ 1/4.
* The 20 incident bonds contribute d(1 − w) in total. Each active site's other excess is h·(n + ηe) + r + log cosh(r) − log cosh(ρ), which is nonnegative since r ≥ ρ and h has unit length. The total excess E = 0.4355864132 is conserved since the gradients generate cross products perpendicular to themselves. Thus w ≥ 1 − E/d = 0.95644136 and h_z ≤ −0.98819552.
* The azimuthal speed is d/2 + η tanh(ρ)/ρ − h_z + w(u·h_perp)/|u|². With H = w₀ − 1 − (1 − E/d), it is bounded below by d/2 − H − 4√(1 − H²) > 5.37. The spin therefore keeps turning for all time. This does not require exact repetition after a turn.

## Executed checks

The original and accelerated nonlinear spin derivatives and the reduced equations agree to within 8 × 10⁻¹⁶ in the reported residual norms on 36 states. The full linked trajectory and reduced calculation differ by at most 3.05 × 10⁻⁸ in the four compared coordinates. The reduced trajectory winds 69.1605 times through time 64. All four pairs passed full runs to time 16. The long balanced run has relative energy range 4.35 × 10⁻⁸ or less. The local hidden spins move, while the 64 history amplitudes and all outside transverse spins stay at zero for this exact launch.

The following are minima at output samples, spaced by 0.25 in model time. The first energy column counts both sites and their incident bonds in full. The second assigns half of each outgoing bond to its outside endpoint. In the exact solution this difference represents energy on the same bonds, without any outside spin tilt. Under perturbations, triangle energy uses the archive's per-vertex allocation in both columns. Fractions use the entire initial excess as denominator.

| Visible transverse tilts | End time | Full bonds | Half bonds |
|---|---:|---:|---:|
| +1/4, −1/4 | 64 | 100% within numerical error | 62.78% |
| +1/4, −1/4 + 1/64 | 64 | 99.92% | 62.74% |
| +1/4, 0 | 64 | 65.14% | 39.86% |
| +1/64, 0 | 64 | 65.75% | 40.35% |
| +1/4, −1/4 on 191 and 192, different neighbours | 32 | 7.32% | 3.90% |

The control later rebounds. None of the finite-time minima establishes permanent retention for an imperfect launch. A tenfold tighter tolerance changes the two one-site retention curves by less than 4.60 × 10⁻⁸. See joint/twin.log, outside.log, reduced.log and the matching CSV files.

## Why the earlier disturbance missed it

A pair initially equal remains equal by swap symmetry and uniqueness. The earlier copied geometric launch drove the 16-cell to a visible transverse norm of 0.001011 by the peak sampled through time 8, with the difference norm across all four pairs below 1.64 × 10⁻¹⁸. An exactly symmetric external drive cannot populate this difference.

At linear order (a,0) on the two sites is the sum of (a/2,a/2) and (a/2,−a/2). The two parts evolve separately under swap symmetry. Initially the quadratic energy on visible tilts has equal diagonal coefficients and no direct cross term because the sites are nonadjacent and face terms start at fourth order. Hence the opposite component takes exactly half the quadratic energy. At a = 1/256 the independently measured opposite-launch to single-launch energy ratio is 0.49999855. This split is a small-amplitude statement.

## Mass and inertia

The signed linear frequencies of the isolated pair are 6.78449 and −6.92323 in model time. The exact excitation does not drive the matching sites through which the archived construction links cells. Its location remains fixed. A nonzero rotation frequency alone gives no test of acceleration or translational inertia. Reducing the initial tilt from 1/4 to 1/64 takes the excess from 0.435586 to 0.001674 and the energy continuously approaches zero with amplitude. This mechanism establishes no selected nonzero rest energy. It also gives no spontaneous excitation from the exactly symmetric state.

## Separate scalar experiment

For the five-step rule y + xz = 1, P(x,y) = (1−x)(1−y)(x+y−1)/(xy) is unchanged when the pair advances. Put α = (√5−1)/2 and H = α⁵ − P. invariant.py checks the invariant and its nonnegative decomposition. To construct a spatial extension, choose a graph, sum H over edges, and hold the neighbours y_j fixed while changing a centre b to c. Writing w_j = (1−y_j)/y_j, conservation factors as

    (c−b) Σ w_j [1 − (1−y_j)/(bc)] = 0.

The nonidentity choice therefore has bc = Σ w_j(1−y_j) / Σ w_j. For equal neighbours this recovers URT. The graph, additive energy, nonidentity branch and schedule are extra choices. The five-step recurrence does not force them. In 1,811 legal rational triples the sum was conserved exactly, with 1,638 transferring a nonzero amount between the two edges. In the nine line tests the best 25-link window held less than 7.46% at tick 8,192.

For two nonadjacent sites sharing all neighbours, applying the update to both before any neighbour changes inverts their ratio. Thus the absolute logarithm of their ratio is conserved at sweep boundaries. For initial total H below α⁵, every update stays legal. The new share is positive and below 1 because the weighted mean of 1−y_j is below b. An illegal new edge would alone cost at least α⁵, impossible because every edge has nonnegative H.

Let x,y be the pair shares, c a common neighbour, t = √(1−c), γ = cosh(log(x/y)/2). Using √(xy) + t²/√(xy) ≥ 2t gives

    H(x,c) + H(y,c) ≥ 2(t−α)²(t+α³)/(1+t) + 4t³(γ−1)/(1−t²).

For unequal shares the minimum is positive. Differentiation gives the minimizing root of 1−3γt+2t²+γt³−t⁴ = 0 in (0,α]. The polynomial decreases up to min(3γ/4,1) then increases if that point is interior, with its value at 1 still negative for γ > 1. Multiplying the minimum by ten bounds the pair's incident energy after every complete sweep. For one share raised by 1/16 from the uniform α state, the bound is 49.019% and the observed minimum is 50.060% across 4,096 sweeps. Separating the two updates in the order allows retention as low as 0.902% in the control. This schedule dependence applies to the scalar experiment. The continuous spin calculation above uses no such schedule.

---
