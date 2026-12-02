# Q169 (partial): uniform-in-β χ² contraction and a uniform local second law for the P/8 readout

**Status: THEOREM (A, B) + INCONCLUSIVE on the full Q169 statement (C).
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.** No gate is closed. Claude, 2026-12-02
(scheduled `[derive]` session, Gate E). This is the "Next" of Q168
(`2026-12-02_q168_p8_second_law_beta3/`).

Certificate: `Q169_P8_SECOND_LAW_UNIFORM.py` (check `research.q169_p8_chi2_uniform_beta`).
- It first runs the Q167 certificate unmodified, which runs Q166 and Q165.
- It ran in the Claude sandbox, exit 0 in about 25 s: about 15 s of certification, the rest
  Q165–Q167. It uses the standard library and numpy.
- A negative control ran in the sandbox and was not committed. With rate 23/25, below the true
  supremum 0.9274, the certificate fails near β = 0 as it must ("failed to converge").

## Objects (all original; nothing new declared)

- The exact 5-orbit lumped Q124a heat bath T from Q166 B. The orbits are ground, E1b, E1a, h0
  and barrier, with:
  - levels 0, 1, 1, 2, 2;
  - sizes 60, 120, 120, 24, 120;
  - dt = 1/13;
  - heat-bath rates 1/(1+x) down and x/(1+x) up, where x = e^{−β(√5−1)}.
- The Q167 readout L at the declared p0 = 1/2, with p = p5(E1a) = 490/739 + 105√5/1478.
- For an invariant start w: z = Lw, z′ = LTw, q = Lπ_β, and D̃ = KL(z‖q).
- β ∈ [0, 8] is the range named in the Q168 Next. No fitted constant enters.

## Chart

Write n_k = size_k·x^{lev_k}, so that π = n/Z. Set w_k = π_k(1 + y_k) for k = 1..4, and
w_0 = π_0 − Σ_k π_k y_k. This chart covers the whole simplex. Then:

- Z(z − q/Z) = P y and Z(z′ − q/Z) = P′ y, where q = Ln,
  P_ik = n_k(L_ik − L_i0) and P′_ik = n_k((LT)_ik − (LT)_i0). All are rational in x.
- Z·χ²(z‖q) = yᵀM0 y and Z·χ²(z′‖q) = yᵀM1 y, where M0 = PᵀQ⁻¹P and M1 = P′ᵀQ⁻¹P′.
- y = 0 is π_β for every x.

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 A | Exact χ² lemma at β = 3: (87/100)M0 − M1 ≻ 0; sharp ratio 0.852708. | CI check `research.q168_p8_second_law_beta3` |
| Q168 B | KL law D̃_{n+1} ≤ (19/20)D̃_n at β = 3 only. | same |
| Q168 C | At β = 3 a hockey-stick divergence rises, so not every f-divergence contracts. | same |
| Q167 D, Q168 D | Rigorous rises at β = −1 and β = −0.908. | CI |

Nothing before Q169 states anything for a β other than isolated points.

## Statements

**A (THEOREM: global χ² contraction, uniform in β).**
- (19/20)·M0(x) − M1(x) is positive definite for every x ∈ [X_END, 1].
- X_END = 5.07528·10⁻⁵ < e^{−8(√5−1)}. This is checked exactly with the Q166 exp enclosure.
- Hence, for every β ∈ [0, 8] and every orbit-invariant start w:

  χ²(LTw ‖ Lπ_β) ≤ (19/20)·χ²(Lw ‖ Lπ_β),

  with equality only at w = π_β.
- So the readout χ² divergence decays at least like (19/20)ⁿ, uniformly in β ∈ [0, 8].

Proof. [X_END, 1] is cut into 6768 pieces: a geometric grid of 2048, refined adaptively over
6 rounds. On each piece:
- M(x) = M(x_c) + (x − x_c)·M′(ξ). M(x_c) and M′ over the piece are enclosed by
  outward-rounded interval jets in x, from the closed forms of n, T, LT, P and P′.
- A float matrix W, read exactly as a Fraction matrix, nearly whitens M0(x_c).
- The perturbation is bounded by ‖W(M(x) − M_c)Wᵀ‖₂ ≤ ‖|W|·E·|W|ᵀ‖_F ≤ ρ, where E bounds the
  entries entrywise and ρ² ≥ F² is checked exactly.
- An exact Fraction LDLᵀ shows W·M_c·Wᵀ − ρI ≻ 0.

**A′ (sharpness, rigorous).** At β = 0 an explicit float y gives
yᵀ(0.927·M0 − M1)y ≤ −9.6·10⁻⁴, evaluated in interval arithmetic. So the best uniform rate on
[0, 8] lies in (0.927, 0.95].

Float profile of the sharp ratio λ(β):

| β | 0 | 0.5 | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|
| λ(β) | 0.92740 | 0.89873 | 0.87513 | 0.85478 | 0.852708 | 0.85300 | 0.85325 | 0.85327 |

The β = 3 value reproduces Q168.

Contrast with Q168 C. On this readout χ² contracts globally at every β ∈ [0, 8], but the
hockey-stick divergence E_t does not (at β = 3). So contraction depends on the divergence.

**B (COROLLARY: local KL second law, uniform in β).** For every β ∈ [0, 8], if
max_k |w_k/π_k − 1| ≤ 7/100 (all five orbits), then

  D̃(Tw) − D̃(w) ≤ −(79/55800)·χ²(Lw ‖ Lπ_β) < 0, unless w = π_β.

Proof:
- z_i/q_i − 1 is a non-negative average of w/π − 1, because L ≥ 0.
- z′_i/q_i − 1 is also a non-negative average of w/π − 1. Here
  (TD_π ỹ)_k = π_k Σ_j (T_kj π_j/π_k) ỹ_j, and the weights sum to 1 because Tπ = π.
- So every |u|, |u′| ≤ 7/100.
- The Taylor bounds t²/2 − |t|³/6 ≤ h(t) ≤ t²/2 + |t|³/(6(1−|t|)), for h(t) = (1+t)ln(1+t) − t,
  then give (19/20)(1/2 + r/(6(1−r))) − (1/2 − r/6) = −79/55800 at r = 7/100.

**C (INCONCLUSIVE: the full Q169, a global KL law uniform in β ∈ [0, 8], is not proved).**

I built a vectorised 5-variable interval branch-and-bound over (x, y1..y4). It is not committed;
its sandbox runs are reported here. It used:
- an equilibrium-adapted homogeneous form H = Σ g(q + P′y; q) − (1−κ) g(q + Py; q), with
  g(z; q) = z ln(z/q) − z + q;
- mean-value forms in all five variables, joint-convexity bounds on faces, and table-enclosed
  logs.

It is correct but far too slow:
- One slab, Δβ = 1/8 at β ≈ 2.5 with κ = 1/50, was still unfinished after 7.56M boxes and 400 s.
- Certified boxes had x-log-widths of about 0.005, i.e. Δβ ≈ 0.004.

The cause is structural:
- In this chart H and ∂_βH are both O(|y|²).
- But a first-order enclosure of ∂_βH over a box has width O(|y|·Δy).
- So the x-direction error scales like Δβ·|y|·Δy, against a margin of only about
  (1 − ratio − κ)·D.
- Covering [0, 8] would take about 2000 β-slices, each a full Q168-size 4-D proof.

## What this settles and what it does not

**Settled:**
- A uniform-in-β ∈ [0, 8] global χ² second law at rate 19/20 for the declared P/8 readout on
  invariant starts.
- A uniform local KL second law in the explicit neighbourhood max|w/π − 1| ≤ 7/100.

**Not settled:**
- The global KL law for β ∈ [0, 8] \ {3}. Float search finds a worst one-step KL ratio of at most
  0.959 on [0, 15] (sandbox, not a proof).
- The upper bracket of β_c (monotonicity at β = −0.9). Its float margin is only 1.6·10⁻⁴.
- General starts, which Q167 E refutes.
- Any physical identification.

## Dead ends recorded

- **First-order (mean-value) 5-D interval branch-and-bound in (x, y)** for the global KL law
  (C). It needs Δβ ≈ 0.004 slices, which is infeasible in-session and doubtful even as a
  330-minute job.
- **Interval positive-definiteness of λM0 − M1 from entrywise interval matrices.** It fails even
  at relative width 10⁻³, because of dependency between M0 and M1.
- **The ‖W‖²_F·‖E‖_F perturbation bound.** It fails, because cond(M0) is about 10⁶ at small x.
  The entrywise bound ‖|W|E|W|ᵀ‖_F works.

## Next

Q170 [derive] (E). Global KL law for β ∈ [0, 8], by reduction to χ² plus a far-field bound
instead of a 5-D branch-and-bound. Use A together with the β-uniform bounds:
- KL(z′‖q) ≤ log(1 + χ²(z′‖q)) ≤ log(1 + (19/20)χ²(z‖q));
- the reverse comparison KL(z‖q) ≥ (Pinsker/Rényi-type lower bound in χ²) on the region where
  max|w/π − 1| ≥ 7/100.

Find the largest region where log(1 + (19/20)χ²) ≤ KL(z‖q) holds uniformly. Cover only the rest
by branch-and-bound in w with β as an interval, where the margin is O(D) rather than
O(|y|·Δy). A second-order (Taylor-model) β-enclosure is the fallback.
