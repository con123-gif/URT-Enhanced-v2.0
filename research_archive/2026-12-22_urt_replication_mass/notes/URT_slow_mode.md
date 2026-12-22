*From [URT_slow_mode.zip](../files/URT_slow_mode.zip), `URT_slow_mode/README.md`.*

# A slow intensity beat and an energy bound on the dodecahedron

The model admits a pair of oppositely polarised rotating patterns. At unequal amplitudes they make the intensity move repeatedly between three sets of four vertices. The other eight dodecahedron vertices stay at zero on this solution. The equations for the beat are nonlinear and use the archived hidden coupling, including its small weight Δ. The pattern requires preparation. Its frequency depends on the two starting amplitudes.

**What was checked.** The script solves four scalar conditions after elimination, then inserts the fields into the full 24 × (190 + 64) complex equations. Across seven amplitude preparations at 36 relative phases each, the largest norm of the geometry equation residual was 6.2 × 10⁻¹⁴ or smaller. The history residual was below 3 × 10⁻¹⁵. The charge on each group also satisfies its predicted derivative. At amplitudes 1 and ½, the angular frequency difference is 1.33793449 × 10⁻⁷ in model units. The slow period is 46,961,831 time units. The calculation uses a rotating solution and checks phase samples, without integrating through millions of fast oscillations.

**Scope.** This is a result for a conservative extension of the finite five-solid model. It does not derive a new elementary rest mass, a physical time unit, self-excitation from zero or confinement in extended space. The bound below protects the five-dimensional mode space. It allows changes in the shape and timing of the beat.

## Reproduce

Open URT_slow_mode.html locally in a modern browser. The animation evaluates the phase law directly, using a 12-second display cycle. The circles mark squared field amplitudes. They do not measure the complete energy. The slow clock is accelerated.

Run `python3 URT_slow_mode.py` for the reduced equations. Run `python3 URT_slow_mode.py --repo PATH` to reproduce the full checks using a trusted checkout of [02878e5](https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b). Python 3.11 or newer, NumPy, mpmath and SciPy are sufficient. The full run writes three CSVs in a new temporary directory.

- frequencies.csv includes both carrier frequencies and changes to the model as controls. When a carrier is absent the other frequency is the infinitesimal probe limit. A blank period means no observable beat.
- cycle.csv gives 36 phases of the 1 and ½ preparation. Numbers I0 to I2 are intensities for one clock position. Q0 to Q2 are the corresponding group charges. Full energy and charge include all 24 positions.
- retention.csv gives the most conservative bound among the tested impulses for each size.
- checks.txt records the full run. The source scripts are [the November 7 potential](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py) and [the native engine](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/cathedral_core/native_urt.py).

## Assumptions and prior work

The [December 9 dark condensate calculation](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/claude_team/cathedral_bots/hidden_selector/runs/20261209T004456Z/CHECKPOINT.txt) already identified a single dark circular quadrupole and a charge bound with unit coupling. This test uses the same conditional kinetic energy $(\|\dot z\|^2+\|\dot y\|^2)/2$ with **the complete November 7 potential**, including Δ and the entropy term. It retains dynamical histories, unlike the engine's gradient descent. Clock phases are fixed at their archived value. The 24 internal clock positions are distinct from D4 lattice directions. This test does not couple to D4. The time law is an assumption beyond scalar URT.

We solve for two simultaneous circular amplitudes, including their required higher components and the hidden field. Their starting amplitudes are test inputs. No measured particle masses enter. The small number depends on the existing Δ = 3/20 − 80π/(1053φ), whose physical selection is not established here.

## Derivation

Let R be the original 190-to-20 face map before the square. At each zero-coordinate group k = 0, 1, 2 put $d=\exp(2\pi i k/3)/\sqrt{12}$ on all four dodecahedron vertices in that group. All other entries are zero. The conjugate is the opposite rotation. Write $j^2=480/2209$ and $s^2=27/20$. With $h=2P_5|Rd|^2/j$, choose u by $2 R^T((Rd)\, h)=j(d+s u)$. Products of face fields here are entrywise. The script checks

- $d,\bar d,u,\bar u$ are orthonormal. The geometric stiffnesses are 2, 2, 6, 6. The squared norm of u is split 5/9 on the octahedron and 4/9 on the icosahedron.
- $Ru=s Rd$, both hidden projections of $(Rd)^2$ vanish, and $P_3|Rd|^2=0$. The normalised h is a P5 direction with H64 stiffness 16 after the original isometry.
- A single circular pattern therefore has no hidden source. Its product with the opposite polarisation generates the P5 source. P3 is retained in the equations and vanishes by symmetry here.

Let $a,b$ be the two leading amplitudes and $p,q$ their frequencies. Use a geometry phase of winding 9 on the 24-clock ring and history winding 18. Strip these clock factors from the notation. Put

$$z=a(d+f_+ u)e^{ipt}+b(\bar d+f_-\bar u)e^{iqt},\qquad y=Y U_h h e^{i(p+q)t}.$$

Write $c_k=4(\pi/e)^2\sin^2[k(2\pi\cdot9/24-\theta)/2]$, $\omega^2=2+c_1$, $D=16+c_2-(p+q)^2$, $v_+=p^2-\omega^2$ and $v_-=q^2-\omega^2$. In this formula e is Euler's number. Projecting onto the higher components and the history singlet gives

$$f_\pm=-s v_\pm/(4-v_\pm),\quad F_\pm=1+s f_\pm,\quad B=j a b F_+ F_-,\quad Y=\Delta B/D.$$

With $\eta=-\log\Delta$ the entropy derivative gives $p_5=[1+\Delta^{-2}\exp(\eta\Delta^2 B^2/4)]^{-1}$. The remaining equations are

$$g=\Delta^2[(1+p_5)/2-1/D],\quad v_+=g j^2 F_+ (b F_-)^2,\qquad v_-=g j^2 F_- (a F_+)^2.$$

The program solves these two equations at 65-digit working precision and checks the full vector equations in double precision. At small amplitudes the difference is proportional to $\Delta^2(a^2-b^2)$. Unweighted coupling with entropy removed gives 0.0204700 for the reference preparation. Keeping Δ but removing entropy gives 1.33792344 × 10⁻⁷. Turning off the hidden coupling gives zero. Thus the small scale chiefly comes from the inherited coupling. The neutral observable $\overline{(d^\dagger z)}(\bar d^\dagger z)$ oscillates at $q-p$ and is unchanged by a common phase. Each group intensity is

$$I_k=[a^2+b^2+2ab\cos((q-p)t-4\pi k/3)]/3.$$

## All-time energy estimate

Use the invariant space of 49 mean-free vertex coordinates per clock position and the eight-dimensional history image. The orthogonal complement is invisible to the source and remains separate under the quadratic operators. Denote energy in this space by $E_a$ and its conserved phase charge by $Q=\operatorname{Im}(z^\dagger\dot z+2y^\dagger\dot y)$, summed over clock positions. For this section z and y denote the projections onto that space. Let K and A include the geometry and history clock stiffnesses, and $B_h=U_h(h_3+\Delta h_5)$ be the weighted history source. Completing squares gives

$$E_a-\omega Q=\tfrac12\|\dot z-i\omega z\|^2+\tfrac12\|\dot y-2i\omega y\|^2+\tfrac12 z^\dagger(K-\omega^2)z+\tfrac12 y^\dagger(A-2I-4\omega^2)y+\tfrac14\|B_h-2y\|^2+F_{\rm entropy}.$$

Entropy is nonnegative because the two weighted source costs are nonnegative. The five lowest K modes have stiffness $\omega^2=2.0025584064$ and lie entirely on the dodecahedron. The next spacing is $G=0.06068638395$ and $A\ge16I$. With $\epsilon=E_a-\omega Q$ and $u_*^2=2\epsilon/G$, this gives $\|z_\perp\|^2+4\|y\|^2\le u_*^2$ for all times, since $14-4\omega^2>4G$. The perpendicular field excludes the five lowest modes. By Cauchy–Schwarz the charge outside the five modes is at most $\omega u_*^2+u_*\sqrt{2\epsilon}$. The five-mode quadratic energy exceeds or equals ω times its charge. Consequently

$$E_{\rm five}\ge E_a-\epsilon-\omega^2u_*^2-\omega u_*\sqrt{2\epsilon}.$$

Divide by the full conserved energy, including spectator modes, for the reported lower bound. The algebra is time independent. Numerical constants use the archived spectra in floating point. For each test size we changed a single complex vertex velocity at clock site zero in each of four phase directions, testing four locations. The size is relative to the full geometry velocity norm. At 1% the worst bound is 0.9961095. This is a bound for the specified initial data under the assumed conservative dynamics. It does not ensure survival of a particular beat after disturbance or localisation on four sites.

---
