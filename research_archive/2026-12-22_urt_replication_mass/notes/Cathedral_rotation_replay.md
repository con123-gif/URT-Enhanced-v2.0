*From Cathedral_rotation_replay.zip · [001](../parts/Cathedral_rotation_replay.zip.001) [002](../parts/Cathedral_rotation_replay.zip.002) [003](../parts/Cathedral_rotation_replay.zip.003), `README.md`.*

# Cathedral | Does a failed copy start a rotation?

Cornelius Lytollis · URT / Newton’s Cathedral · 21 December 2026

**Internal energy can circulate after a release from rest.** In the five-solid model, six of the ten disturbances start with a nonzero rate of circulation. They point along three pairs of opposite axes. The other four have vanishing initial rates to numerical precision. A long run shows reversals. Neither the copying rule on its own nor this internal motion establishes stable particle mass.

![Long run from rest](../files/Cathedral_circulation.png)

## 1. Copying alone leaves a choice

I used the earlier shared-vertex extension of y+xz=1. The spatial solutions are the uniform state and five cube masks. Only the uniform temporal triple is exact. In the binary sector the least sum of absolute temporal errors is six, attained when every consecutive triple contains three different cube labels. I tested the projected errors as unit geometry displacements, exactly as in the packet test. This step is a hypothesis about what a failure does.

The word ABC repeated and the word ABCD repeated each cost six per step. At a time with outer labels i and k the projected error is the vector pᵢₖ. Thus ABC traces an equilateral triangle of three vectors. ABCD only alternates between two vectors. The opposite orientation ACB has the same cost. None of these is an exact nonuniform copy. The copying rule does not require a persistent turn or choose a handedness.

## 2. What the 24-slot action prefers

I then tested a specific selection rule. First require least copying error in the binary sector at every slot. Then minimize the archived Euclidean clock action with one unit projected error per slot, allowing its phase to vary and all 64 histories to relax. This is a constrained ordering test. It supplies no physical time evolution. The number of 24-slot words with a labelled start is the trace of the 24th power of the transition matrix on ordered triples. It is 282,432,661,620. I used bounds to cover that family and directly evaluated the surviving cases.

| Repeating word | Action with real displacements | Action with phases adjusted |
|---|---:|---:|
| 012 | 48.181897172 | 45.385739637 |
| 021 | 48.181897172 | 45.385739637 |
| 0123 | 63.940425320 | 45.385758895 |

The calculation favours a three-step cycle, with 24 tied ordered starts using any three of four cube labels. Reversing the cycle gives the same value. Relaxing the phase reduces the triangle advantage over the displayed two-point oscillation to about 0.00001926. This advantage depends on the history response. The action ranking is conditional on keeping the geometric pulses. Letting their amplitude drop to zero removes the action cost. Allowing larger copying errors also changes the answer. For example, 0011 costs 14 per update but has adjusted action 24.034894.

### How the family was bounded

Consecutive pulse inner products are ±1/3. Absorb the negative sign as a phase offset π. Let δ be the adjusted link phase mismatch, with principal values in [−π,π]. The geometry cost above the link floor is κ Σ(1−cos δ), with κ=(π/e)²/3. The history operator for either quartet is μI plus a nonnegative clock term, μ=18 or 16. Hence its maximum possible saving is the sum of source norms squared divided by 2μ in each channel. Applying these bounds to a candidate at least as good as the triangle gives Σ(1−cos δ)≤0.023034 and |δ|≤0.21505. The monotonic ratio (1−cos x)/x² and Cauchy–Schwarz bound the absolute sum of the signed mismatches by 1.054. The odd parity of negative links would require at least 2.091. Thus parity is even, and the sum is fixed at −1.05045. Convexity then makes the constant mismatch the best possible geometry cost. Even one of the four more expensive directions adds over 0.0002609 after accounting for possible history savings, relative to the triangular trial at its geometry minimum.

The remaining six directions correspond to pairs drawn from four labels. A transition in which two pairs share a label follows a three-step repetition locally. A disjoint transition breaks it. For each quartet the source inner product depends on whether the pairs coincide, share a label or are disjoint. This symmetry was checked numerically. The inverse history kernel on the lifted clock has coefficients t^|j|/s, with s=√[μ(μ+4r²)], t=2r²/(μ+2r²+s), r=π/e. Summing all lifted separations includes all windings. At the same adjusted phases the nearest-neighbour saving for the triangle per disjoint transition exceeds 7.75 × 10⁻⁷. A length-j segment unaffected by a disjoint transition has exactly the triangle correlations. Each bad transition affects at most j segments of length j. The maximum correlation range times Σ for j≥2 of j t^j/s bounds the tail loss by 2.46 × 10⁻⁷, summed over both channels. Thus every disjoint transition costs action. For a triangle, the phase Hessian lower bound κ cos(0.21505) − Σ 4G₀ t(1+t)/[s(1−t)³] exceeds 0.434, where G₀ is the squared source norm. Cyclic symmetry gives a stationary uniform mismatch on the fixed-sum slice. These margins use floating-point matrix data, without interval certification.

## 3. What actually moves from rest

A single pulse starts as a real displacement. Geometry and history velocities and all history positions start at zero. There are no kicks during the run. The time unit is the archived equal-inertia comparison. The pulse is a starting condition, not a fitted amplitude. The local graph springs carry signed edge power. With half spring energy assigned to each endpoint, the sum around an oriented face is

    J_face = ½ Σ_edges (x_i v_j − x_j v_i).

The diagonal terms cancel in the loop. I summed the twelve face currents weighted by their outward unit normals to obtain an internal circulation vector. It measures the dodecahedral spring contribution. Bridges and history interactions can inject and absorb energy locally. This vector is neither total angular momentum nor particle spin.

| Pulse indices | Initial direction of the current derivative |
|---|---|
| 0 and 7 | +y and −y |
| 1 and 5 | +z and −z |
| 2 and 4 | −x and +x |
| 3, 6, 8 and 9 | Numerically zero |

The six nonzero magnitudes are 0.000344462 in model units. Initial currents themselves are zero. A linear stiffness-two vibration has acceleration −2x and its loop derivative vanishes. The difference comes from the nonlinear restoring force. These axes refer to the coordinates of the existing three-dimensional solids. No spatial dimension has been derived.

### Controls and robustness

The tetrahedron is the only solid in the shared moment matrix with a nonzero cross term between the linear and quadratic coordinate functions. I suppressed that cross term in the normalisation while retaining all the raw solid coordinates. The maximum initial axis derivative dropped to 8.16 × 10⁻⁸, over 4,000 times smaller. This is a sensitivity control. I also changed the relative orientation of the dodecahedral input to line up with the icosahedral dual. It still gave a nonzero response, of a different size. Changing the archived gains can reverse the sign. The copying law alone does not set these couplings.

Pulse 0 and the quiet pulse 3 were integrated for 256 bare periods using two adaptive tolerances and independently checked against the full force. A sixth-order symplectic integration extended both to 8,192 periods. The largest axis-current norm was 0.334 for pulse 0 and below 1.3 × 10⁻¹³ for pulse 3. Freezing the history amplitudes at zero while retaining their local quartic source cost gave 0.316 for pulse 0. Dropping equilibrium entropy gave 0.419. A real pulse can produce circulation without dynamical history feedback.

Pulse 0 was then followed to 65,536 bare periods at 64 and 128 steps per period. The higher-resolution sampled energy range was 4.8 × 10⁻¹¹. For the plotted diagnostic, samples at four-period intervals were averaged in 128-period bins. Both resolutions gave nine changes of sign in the y component, with the first near period 8,704. A second diagnostic projecting the full face-current pattern onto its early mean also reversed. Reversals are evidence against a fixed direction over this run. They do not prove loss of confinement or instability of every orbit.

## 4. Opposite phase charges

The earlier prepared rotation carries the conserved complex phase charge Im(z†ż + 2y†ẏ). For real data the equations preserve reality, so every local contribution remains zero. Internal spring circulation can therefore coexist with zero phase charge. This resolves why the earlier phase test missed it.

As a distinct control I took one slot of the optimized triangular clock history and kept its complex hidden amplitudes, with all velocities still zero. The initial imaginary hidden norm was 5.60 × 10⁻⁶. This imports phase information from the whole clock cycle. Over 32 periods the geometry phase charge reached about 4.02 × 10⁻¹² with the opposite total in the histories. Combined charge remained below 1.2 × 10⁻²⁰ in magnitude at tighter tolerance. Reversing cycle order or twist reversed that signal. Empty initial histories gave zero and the untwisted preparation stayed below 5 × 10⁻²¹. These are tiny conditional responses compared with the previous rotating state’s charge of 1.4142.

## Scope and reproduction

The five linked solids and 64 histories use the existing Cathedral potential and its assumed kinetic law. The release test evolves 190+64 complex fields. Long runs exploit the invariant 28+8 active complex modes and real initial data. The complement receives no source, and the lifted acceleration was checked against the full equations. There is no external mass fit, inserted rotational velocity or imposed damping. The separate E₈ and gauge implementations have no shared evolution in this calculation. A physical moving dispersion and an isolated rest energy remain undetermined.

Run `sh replay.sh` in this directory with Python 3, NumPy, SciPy, mpmath, matplotlib and g++ with C++17. Inputs come from URT_packet_replay.zip and Cathedral_stability_replay.zip. Source, numerical logs and sampled arrays are included. cycles.py evaluates the constrained ordering. release.py tests phase charge. flow.py and long.py test spring power. check_long.py runs the extended check. axes.py contains the sensitivity tests, and chart.py regenerates the figure.

---
