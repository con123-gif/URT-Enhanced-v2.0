# Q166: the native hidden readout has no second law

**Status: THEOREM (A, B, C) + OBSTRUCTION (D). CLOSED INTERNALLY / PHYSICAL
IDENTIFICATION PENDING.** No gate is closed. Claude, 2026-12-01 (scheduled `[derive]`
session, Gate E). This is the "Next" of Q165
(`2026-12-01_q165_heatbath_hidden_pushforward/`).

Certificate: `Q166_HIDDEN_SECOND_LAW.py` (check `research.q166_hidden_second_law`).
It first executes the Q165 certificate unmodified (all of its assertions) and reuses its
objects. It ran in the Claude sandbox: exit 0 in about 9 s, numpy/stdlib only. The
backflow statements in D are proved with outward-rounded interval arithmetic in
`fractions.Fraction` (√5 enclosed to 10⁻⁶⁰, e^{3(√5−1)} by a Taylor series with a remainder bound),
so they do not rely on floating point.

## Objects (all original; nothing new declared)

- Q124a bath: 444 states, 1032 one-spin links, heat-bath rates 1/(1+e^{βΔH}),
  dt = 1/13, β = 3 as declared (other β used only for scope).
- Q101 face source h_x = P(C Pl s)², and its five exact classes (Q165 A).
- Readout from the Q165 "Next": Γ(π) = Σ_x π(x) σ_x. Here σ_x = ĥ_xĥ_xᵀ for h_x ≠ 0, and
  σ_x = P/8 for the 24 states with h_x = 0. It is a classical-to-quantum preparation
  map, hence CPTP. Where it matters, the h = 0 state is generalised to any isotropic
  aP3 + bP5 with 4_5 weight p0 ∈ [0, 1]; P/8 is p0 = 1/2.
- Hidden relative entropy: D_n = D(Γ(π_n) ‖ Γ(π_β)), with π_β the Gibbs state.

## Prior-work ledger

| Source | Content | Executed |
|---|---|---|
| Q165 | five-class source table; every H-dependent state reads aP3+bP5; Γ not Markov; probe of backflow | CI PASS (orchestrator, 6 passing runs at session start); rerun here |
| Q164 | declared hidden channels unital; KMS not an attractor | CI PASS |
| Q123a | golden persistence mode of the heat bath | cited (its flip-odd nature is certified here) |
| 2026-11-24 H64 Markov / Lyapunov entries | H64 pair-flip chain contracts relative entropy; KMS occupation entropy constant under fixed-z relaxation | cited; different carrier |

## Statements

**A (flip-odd modes are invisible; exact).** The global flip F: (s, c) ↦ (−s, −c) is a
fixed-point-free involution of the 444 states. It preserves H exactly in Q(√5), maps each
spin-k link to a spin-k link, and fixes the face source f = (C Pl s)². Hence
M(β, dt)F = FM(β, dt) for every β and dt, and Γ∘F = Γ. So Γ annihilates every flip-odd
vector, and Γ(π_n) − Γ(π_β) is driven only by the flip-even modes.
At β = 3 (float):
- the Q123 persistence mode 0.999919566 and the triplet 0.999272191 are odd, with
  |Γv| < 10⁻¹¹;
- the first visible eigenvalue is the even triplet 0.999212391.

So the hidden relaxation rate for a generic start is −ln 0.999212391 per step, not the
persistence rate.

**B (exact orbit lumping).** The five source classes are exactly the orbits of
Aut(icosahedron) (120 graph automorphisms) × ⟨F⟩. The bath is strongly lumpable onto
them. The link counts N[c][c′] are the same for every member of an orbit:

| orbit (size, level) | → ground | E1b | E1a | h0 | barrier | p5 of σ |
|---|---|---|---|---|---|---|
| ground (60, 0) | 0 | 4 | 2 | 0 | 0 | 1/4 |
| E1b (120, 1) | 2 | 0 | 0 | 1 | 2 | 0 |
| E1a (120, 1) | 1 | 0 | 0 | 0 | 2 | p5a = 490/739 + 105√5/1478 |
| h0 (24, 2) | 0 | 5 | 0 | 1 | 0 | p0 (1/2 for P/8) |
| barrier (120, 2) | 0 | 2 | 2 | 0 | 1 | 1/4 |

Here level means (H − H_min)/(√5 − 1). Detailed balance size_c N_cc′ = size_c′ N_c′c holds
exactly. For any orbit-invariant start (for example any H-dependent start, or a uniform
orbit), π_n stays invariant and Γ(π_n) = aP3 + bP5. The hidden relative entropy is then
the binary divergence

  D_n = kl(p5_n ‖ p5_β),  p5_n = Σ_c w_c(n) p5_c,

where w(n) = Tⁿw(0) is the exact 5-state lumped chain. Its spectrum at β = 3 is
1, 0.92008058, 0.84369345, 0.69365017, 0.62134001.

**C (data processing).** D(Γπ_n ‖ Γπ_β) ≤ D(π_n ‖ π_β), and the right side is
non-increasing. This is the general CPTP bound. It is checked numerically along every
point-start trajectory (400 steps, 7 values of β).

**D (OBSTRUCTION: no hidden H-theorem).** D_n is not monotone. All three cases below are
rigorous, proved with interval arithmetic:

- (a) **Cooling quench.** Start from the uniform state on the 444 states (β′ = 0) and
  relax in the declared β = 3 bath. With P/8, p5_n − p5_3 > 0 and it strictly increases
  for n = 0..3, so D_n rises: 0.0179540 < 0.0185370 < 0.0190416 < 0.0192485.
  - The n = 0 → 1 rise holds for every p0 ∈ [0, 1/2]. This includes the ground ratio
    1/4; the proof is affine in p0, checked at the endpoints.
  - At p0 = 1 the readout first falls. On a 0.01 grid the quench is monotone for
    p0 ≥ 0.60, so this case depends on the h = 0 convention.
- (b) **Barrier orbit, β = 3.** Start uniform on the 120 barrier states with h ≠ 0.
  - p5 starts at 1/4 < p5_3 = 0.26441, crosses p5_3 and then moves away. D rises from
    n = 2 to n = 3 for **every** p0 ∈ [0, 1], so this case does not depend on the
    convention.
  - Mechanism: from level 1, E1b (pure 4_3) has two downhill links to the ground orbit,
    and E1a (p5a ≈ 0.82) has one. E1b drains twice as fast, which leaves a transient
    excess of 4_5. This is a native kinetic 4_5 overshoot.
- (c) **Barrier orbit, β = 0.** All rates are 1/26 and every datum is exact in Q(√5).
  D rises from n = 10 to n = 11 (1.040e-4 → 1.507e-4). The backflow survives at infinite
  temperature.

**Scope (float, full 444 chain and lumped chain).**
- Point starts: every point on one orbit gives the same D curve, to within 10⁻¹⁰. The
  cumulative backflow max_n [D_n − min_{m≤n} D_m] is:

  | β | ground | E1b | E1a | h0 | barrier |
  |---|---|---|---|---|---|
  | 0 | 0 | 0 | 0 | 3.98e-2 | 0 |
  | 1 | 0 | 0 | 0 | 8.00e-2 | 0 |
  | 2 | 0 | 0 | 0 | 2.26e-1 | 0 |
  | 2.25 | 0 | 7.60e-3 | 0 | 2.74e-1 | 2.26e-3 |
  | 3 | 0 | **1.26e-1** | 0 | 4.03e-1 | 6.68e-2 |
  | 4 | 0 | 2.75e-1 | 8.71e-2 | 5.09e-1 | 1.63e-1 |
  | 8 | 0 | 4.16e-1 | 3.42e-1 | 5.81e-1 | 2.62e-1 |

  - Ground starts are monotone at every β tested.
  - The Q165 probe is reproduced: from one E1b configuration at β = 3, D falls to its
    minimum at n = 7, then climbs back by 0.126 in total. The largest single step is 0.0139.
- Quenches Gibbs(β′) → bath β (lumped, P/8):
  - heating quenches (β′ > β) are monotone on the grid β ∈ {1, 2, 3, 6}, β′ up to 40;
  - cooling quenches from β′ ≤ 0 show backflow (5.8e-4 at β′ = 0 → β = 3).

## What this settles and what it does not

- The native readout's relative entropy is bounded by a monotone quantity (C), but it is
  not itself monotone. There is no hidden second law for Γ, not even for fully symmetric
  starts or at infinite temperature (D). The hidden sector inherits entropy production
  from the bath only through the even, Γ-visible modes (A).
- The backflow is a native kinetic effect, the unequal E1a/E1b drain multiplicities. It is
  not a convention artefact: (b) holds for every h = 0 readout.
- Not shown: whether a finer native readout restores monotonicity. A sandbox probe (float,
  not committed as a result) suggests the **level-resolved** readout
  Γ̃(π) = ⊕_levels Σ_{H(x)=ℓ} π(x)σ_x is monotone on all invariant starts. That is Q167.
- Physical identification of the hidden sector, the Δ² KMS state, and any horizon or
  thermodynamic law remain open. No fitted constant enters. β = 3 and dt = 1/13 are the
  archived Q124a values; other β serve only as scope.
