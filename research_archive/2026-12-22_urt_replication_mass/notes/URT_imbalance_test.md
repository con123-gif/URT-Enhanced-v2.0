*From [URT_imbalance_test.zip](../files/URT_imbalance_test.zip), `README.md`.*

# Can the rotation choose its own imbalance?

The model can amplify a slight phase difference into large local differences in rotation. It can also carry unequal leading amplitudes with zero total handedness. It has no unique rule for picking one of those states from exact symmetry. In the spatial test the slow oscillation becomes unstable at long wavelengths. A small frequency by itself would give a misleading estimate of inertia.

## Scope and replay

This is the conservative extension of the five-solid potential used in the preceding slow-mode test. It has 24 internal clock positions, 190 geometric and 64 history components per position. It assumes fixed clock phases and kinetic energy equal to half the sum of squared time derivatives. The five-share scalar recurrence alone specifies neither this time law nor a spatial gradient. The inherited weight is Δ = 3/20 − 80π/(1053φ). No coefficient was adjusted to observations. Amplitudes, perturbations, sample grids, numerical tolerances and integration times are test inputs. All units are internal.

Use Python 3.11 or newer with numpy, scipy and mpmath. Matplotlib is optional for the plot. From this directory run

    python3 verify.py
    python3 branch.py
    python3 momentum.py
    python3 spatial.py
    python3 plot.py

Results go in replay/. Compare with results/ and the supplied logs. For the full operator cross-check, replace the first command with

    python3 verify.py --repo PATH_TO_TRUSTED_CHECKOUT

The two external source files used were [native_urt.py](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/cathedral_core/native_urt.py) and the [joint potential](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py). The loader executes these files. URT_slow_mode.py contains the earlier solver with optional momentum and initial root arguments. No external checkout is needed for the reduced dynamics. The retained rotating subspace is invariant, yet it excludes general initial fields.

## Why exact balance persists

At each position let x+ and x− be two-component complex amplitudes with geometric stiffnesses 2 and 6, on opposite circular patterns. The first lives on the dodecahedron and the second mixes the octahedron and icosahedron. Let y be the excited history component. Define s² = 27/20, j² = 480/2209 and l = (1,s). The projected hidden source is B = j(l·x+)(l·x−). The other hidden projection vanishes on these fields. The code checks these identities from the five solids.

Opposite constant phase shifts of the two rotations leave B unchanged. With the chosen kinetic energy, the conserved difference is

    J = sum over positions Im(x+† dx+/dt − x−† dx−/dt).

The total phase charge Q uses a plus sign and adds twice the corresponding history charge. Conservation follows by differentiating and using phase invariance. J holds on the stated invariant subspace. These quantities describe phase motion, not electric charge.

The equations are smooth and invariant under exchange. If the fields and their velocities agree under exchange, uniqueness keeps them equal. The all-zero initial state is also stationary. A balanced rotating preparation already contains energy. Equal J to zero is a weaker condition than exact exchange symmetry.

## Growth without adding velocity

At winding 9 put α = 2π·9/24 − 2π/φ², r = π/e, w² = 2 + 4r² sin²(α/2) and H = 16 + 4r² sin²α. Let a,b be real leading amplitudes with frequencies p,q. Define

    u = p² − w²,   v = q² − w²,   f(u) = −s u/(4−u),   F(u) = 1+s f(u)
    A = a F(u),   T = b F(v),   B = j A T,   D = H − (p+q)²,   Y = Δ B/D
    t = −log(Δ) Δ² B²/4,   P = Δ² exp(−t)/(1+Δ² exp(−t))
    g = Δ²[(1+P)/2 − 1/D]
    u = g j² F(u) T²,   v = g j² F(v) A².

The higher components have amplitudes a f(u), b f(v). In the equal case the opposite perturbation cancels the linear change of B. Its real and imaginary stiffnesses in the rotating frame are diag(−u,4−u) ∓ g j² A² l lᵀ. Clock harmonics add 2r²[cos α − cos(α ± 2πk/24)] to the two sidebands. onset.py solves the resulting frequency equation including the terms linear in frequency from rotation. Two real roots coincide at a = b = 305.72281997 for k = 1. This is a specific mode threshold. The wider linear system already has a different growing k = 0 mode at 300.

The runs multiply the two rotating fields by exp(±i ε cos(2πn/24)) at clock index n. No velocity is added in the rotating frame. This changes the initial phase and gradient energy. A seed is a disturbance. At a = 400 the predicted growth rate is 0.02574230. The nonlinear run with ε = 10⁻⁶ gives 0.02574495 from the initial growth of the RMS difference. Reducing the seed tenfold delays the 0.1 crossing by 89 units, close to log(10)/0.02574230. The sign-reversed run reverses the pattern. At ε = 0 the signal stays exactly zero. The imbalance later declines.

The six trajectory CSVs contain the signed difference per site divided by the initial geometric charge per position. RMS can exceed one because that denominator is fixed. The ratios monitor energy and Q. The full gradient was checked at 21 times per run after projection back to 24 × 254 complex fields. The largest residual relative to geometry norm was below 8 × 10⁻¹¹. The full active linear check in active.csv includes 49 mean-free vertices and eight coupled histories per clock. The remaining modes decouple. Near a repeated zero, numerical growth of order 10⁻⁷ or smaller is inconclusive.

## How unequal rotations can have zero J

Write C(u) = sqrt(w²+u)[1+f(u)²]. Then J per position is C(u)a² − C(v)b². The two equations for u and v give u a² F(u) = v b² F(v). Thus a nonzero two-wave solution has J = 0 exactly when

    R(u) = R(v),   R(u) = C(u)/[u F(u)].

R turns at u ≈ 0.81046804 on the positive branch. Distinct arguments on the two sides give unequal amplitudes. These branches meet at a = b ≈ 2706.47. Exchanging the two rotations gives a second solution at the same energy. Neither the common charge nor the sign is selected by the scalar rule.

In branches.csv each of 15 unequal solutions lies below its equal counterpart at matched Q and J = 0. This compares two families, without establishing a global minimum. A conservative trajectory must keep any surplus energy. In this range the entropy derivative is exponentially below floating point resolution. The frequency equations were rechecked including entropy with 65-digit arithmetic. stability.csv samples 401 points uniformly in u from 0.001 to the turning point minus 0.0001. Of these 392 show growth above 10⁻⁵ in the rotating subspace. The nine with no detected growth all have beat frequencies above 0.497. Counts depend on the grid. This test cannot certify stability against other fields.

## Spatial test and a general instability criterion

The finite clock provides no physical momentum. For a conditional test add half the squared spatial gradient of each field, with one common speed set to one. A Fourier disturbance adds K² times the identity to both real and imaginary stiffnesses X and Y in the rotating frame. The five coordinates here are the four geometric components and the history component. spatial.py keeps all five dynamical.

The following argument applies to two nonzero components with 0 < u,v < 4/(1+s²), D > 0, g > 0 and g+c > 0, where c = B dg/dB at fixed p,q = −Δ² t P(1−P). These sign conditions were checked in spatial.csv.

At zero spatial momentum eliminate the final history row by a Schur complement, valid for counting stiffness signs because D is positive. In the imaginary sector the result is block diagonal with blocks

    M+ = diag(−u,4−u) + g j² T² l lᵀ
    M− = diag(−v,4−v) + g j² A² l lᵀ.

Each has a null vector (1,f) by the rotating equations, and positive second diagonal, so Y is nonnegative. In the real sector the same blocks receive the following correction on the pair of projections (l·δx+, l·δx−)

    j² times the symmetric matrix with diagonal c T², c A² and off-diagonal (2g+c) A T.

Before multiplication by j² its determinant is −4 g(g+c) A²T². It has one negative and one positive direction. On the two null vectors the projections span both coordinates because F(u) and F(v) are positive. Consequently X has exactly one negative direction. Adding a nonnegative matrix cannot increase the number of negative directions.

For 0 < K² < −min eigenvalue(X), the real dynamical determinant at zero growth rate is det(X+K²I) det(Y+K²I) < 0. At large positive real growth rate it is positive because the acceleration terms dominate the gyroscopic terms. Continuity forces a positive real growth rate. This proves instability in a sufficiently extended medium under the chosen gradient law, even if the internal clock happens to miss the unstable band. For a = 1, b = 0.5 the cutoff is 0.000710556. At half that wave number the growth rate is 7.72 × 10⁻⁸. The test also checks a point above the cutoff. A small finite box can exclude the growing wavelengths.

## Rest frequency and inertia

The neutral signal is the complex product of the conjugate of the first leading amplitude with the second. Its angular frequency is q−p. In the weak limit its magnitude is approximately 1.78391327 × 10⁻⁷ times |a²−b²|. At zero amplitude the observable itself vanishes. beats.csv assigns the same relative momentum in two ways. The backgrounds carry different flows. The finite beat does not specify a unique dispersion from relative momentum alone.

For a sharper test use a single plus rotation at frequency w and an infinitesimal opposite probe. The probe couples to the history. Its laboratory frequency q solves a symmetric three-coordinate pencil. The first two coordinates have stiffness diag(w²,w²+4) plus Δ²(1+P)(a j)² l lᵀ/2, the third has H, and their coupling is −Δ a j l. Add K² I and subtract diag(q²,q²,(q+w)²). Here P = Δ²/(1+Δ²). The lowest positive root is obtained independently by bisection in momentum.py.

For a normalised null vector with history fraction h², differentiation gives

    Ω = q−w,   dΩ/d(K²) = 1/[2(q+w h²)],   dΩ²/d(K²) = Ω/(q+w h²).

Thus the inertial coefficient in Ω(K) = Ω(0) + K²/(2 M) + … is M = q+w h². The common-speed relativistic benchmark Ω² = m² + K² has slope one and M = Ω(0). The neutral probe at unit amplitude has Ω(0) ≈ 1.78391 × 10⁻⁷ and M ≈ 1.415118. As the background vanishes, so does its neutral overlap.

A bound applies at any carrier amplitude. At K = 0 and q = w the history Schur complement is nonnegative. A geometry vector proportional to (s,−1), with zero history, removes the coupling. Its trial stiffness gives q ≤ sqrt(w²+4/(1+s²)) ≈ 1.924756. The pencil decreases with q for q > 0. Therefore the slope for this lowest probe is at most 0.264781. No choice of preparation can make it reach one in this extension. response.csv compares the derivative with independent small-momentum differences and a relativistic control.

The calculation concerns this classical neutral mode. It does not exclude other sectors, different dynamics or a medium with a separately selected preferred state. There is no physical mass calibration here.

---
