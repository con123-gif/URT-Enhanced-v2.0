# Q168: the declared P/8 level-resolved readout has a second law at β = 3

**Status: THEOREM (A, B) + OBSTRUCTION (C, D). CLOSED INTERNALLY / PHYSICAL IDENTIFICATION
PENDING.** No gate is closed. Claude, 2026-12-02 (scheduled `[derive]` session, Gate E). This
is the "Next" of Q167 (`2026-12-01_q167_level_resolved_second_law/`).

Certificate: `Q168_P8_SECOND_LAW.py` (check `research.q168_p8_second_law_beta3`).
- It first runs the Q167 certificate unmodified. Q167 runs Q166, and Q166 runs Q165, so all
  of their assertions are re-checked.
- It then reuses their objects.
- It ran in the Claude sandbox, exit 0 in 89 s: 79 s of branch-and-bound, the rest Q165–Q167.
  It uses only the standard library and numpy, and numpy only for one informational float
  eigenvalue.

## Objects (all original; nothing new declared)

- The exact 5-orbit lumped Q124a heat bath T from Q166 B. Orbits are (ground, E1b, E1a, h0,
  barrier), with link counts N, levels 0, 1, 1, 2, 2, dt = 1/13 and heat-bath rates.
- The Q167 readout matrix L at the declared p0 = 1/2 (h = 0 ↦ P/8), with
  p = p5(E1a) = 490/739 + 105√5/1478.
- q = Lπ_β. For an invariant start w: z = Lw, z′ = LTw, and D̃ = Φ(z) = KL(z‖q) (Q167 A).
- The declared β = 3. One other value, β = −0.908, is used only to locate a scope edge.
- No fitted constant enters.

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q167 B | For p0 = 1/2, T′ = LTL⁻¹ is not stochastic for any β or dt. No data-processing proof. | CI PASS; re-run here |
| Q167 D | Rigorous rise at β = −1. For β ≥ −1/2, sampling found no rise (unproved). | re-run here |
| Q167 C | Second law for every β at p0 = 1 (dilation). | re-run here |

## Statements

**A (local lemma, exact).** At β = 3, (87/100)·M0 − M1 is positive definite on the tangent
space Σδ = 0. Here:
- M0 is the Gram form of χ²(Lw) = Σ(z−q)²/q, and M1 is the Gram form of χ²(LTw).
- The proof is an exact Fraction LDLᵀ of the interval centre, shifted by 4× the interval
  radius (3.7·10⁻⁵⁷).
- So χ²(z′) ≤ (87/100)·χ²(z) for every w. The sharp ratio is 0.852708 (float).

The Taylor bounds below hold for |t| ≤ r < 1, with h(t) = (1+t)ln(1+t) − t, Φ = Σ q h(t) and
Σ q t = 0:

  t²/2 − |t|³/6 ≤ h(t) ≤ t²/2 + |t|³/(6(1−|t|)).

They give:

  Φ(z′) − (19/20)·Φ(z) ≤ −(17/2700)·χ²(z)

whenever every |z_i/q_i − 1| and every |z′_i/q_i − 1| is at most 1/10.

**B (THEOREM, β = 3).** For every orbit-invariant start w:

  D̃(Tw) ≤ (19/20)·D̃(w),

with equality only at w = π_3. Hence D̃_n ≤ (19/20)ⁿ·D̃_0.

Proof: A covers the local region. A rigorous interval branch-and-bound covers the rest of the
simplex with 230,209 boxes:
- 112,242 boxes have H = Φ(z′) − (19/20)Φ(z) < 0 strictly;
- 2,742 boxes lie inside the local region of A;
- 121 boxes miss the simplex.

How the branch-and-bound bounds H:
- **Coordinates.** It works in the chart w_k = π̂_k(1 + y_k), k = 1..4, which covers the
  whole simplex.
- **Enclosure.** Terms whose z-range is positive share one mean-value form about the box
  centre. Terms that touch z = 0 are bounded naively, using the convexity of x ln(x/q).
- **Rounding.** Every float operation is rounded outward with `math.nextafter`.
- **Logs.** ln x = e₂ ln2 + ln c + ln(1+u), where c = 1 + i/4096 and 0 ≤ u < 1/4096.
  - ln2 and the 4097 values ln c are enclosed by Fraction atanh series.
  - ln(1+u) is enclosed between its 4-term and 3-term alternating partial sums.
  - libm `log` never enters a bound. The table is self-tested against ln 2 and ln 3 to
    20 and 17 digits.

This settles Q168's first half. The declared hidden readout does obey a second law at the
declared temperature, even though Q167 B shows that no stochastic dilation exists. It holds
with a uniform geometric rate.

**C (OBSTRUCTION, exact: the β = 3 law is not data processing, even pointwise).**
- Take w = (46725, 47876, 2291, 3108, 0)/10⁵ and the rational threshold t = 0.513694883…
  (it lies between z_{(1,5)}/q_{(1,5)} and z_0/q_0).
- The hockey-stick divergence E_t(z) = Σ_i (z_i − t q_i)_+ rises: from 0.486307322 to
  0.486376328, a gain of 6.90·10⁻⁵. The intervals are exact and no logs are used.
- So (z, q) does not relatively majorise (z′, q). By Blackwell's theorem, no stochastic M
  (even one depending on w) has Mz = z′ and Mq = q.
- So not every f-divergence contracts, and B is a property of KL specifically.
- Any extension of B (other β, other p0) must also be a KL inequality, not a dilation
  argument.

**D (OBSTRUCTION, rigorous: the invariant-start rise persists up to β = −0.908).**
- Take β = −227/250 and w = (2856, 23631, 8491, 65022, 0)/10⁵.
- Then D̃_0 = 0.0899571402… and D̃_1 = 0.0899592248…, so D̃_1 − D̃_0 ≥ 2.085·10⁻⁶.
- Logs are enclosed by the Q167 atanh routine.
- This tightens Q167 D, which certified the rise at β = −1.

**Threshold (sandbox float, not committed, not a proof).**
- A Nelder–Mead maximisation of D̃_1 − D̃_0 over the barrier-free face, bisected in β,
  puts the onset at β_c ≈ −0.90696:
  - rise +5.2·10⁻⁸ at β = −0.906982;
  - no rise (−4.6·10⁻⁸) at β = −0.906934.
- Every rise found sits on the face w_barrier = 0, near w ≈ (0.0286, 0.2365, 0.0850, 0.6499, 0).
- A full-simplex search finds no rise for β ∈ {−0.9, −0.85, −0.8, −0.75, −0.7, −0.5, 0, 3}.
- Monotonicity for β ∈ (β_c, 3) and β > 3 is **not proved**. Only β = 3 is.

## What this settles and what it does not

- **Settled (B):** at the declared (β, dt, p0) = (3, 1/13, 1/2), the hidden level-resolved
  relative entropy of every orbit-invariant bath trajectory decays at least like (19/20)ⁿ.
- **Not settled:**
  - Every other β. Neither "every β ≥ 0" nor a rigorous β_c is proved.
  - General (non-invariant) starts. Q167 E already refutes these for every β, dt and p0.
  - Any physical identification: the hidden sector, the Δ² KMS state, horizon thermodynamics.
- The second law at β = 3 is a KL-specific inequality (C). The selection p0 = 1 of Q167 C
  (dilation for every β) is therefore not the only route to a second law at the declared
  temperature. The status of P/8 is "second law at β = 3, failure at β ≤ −0.908".

## Dead ends recorded

- **Relative majorisation / Blackwell dilation at β = 3** (C): impossible, even pointwise.
- **Plain mean-value branch-and-bound.** A sandbox prototype is not committed. Its gradient
  is unbounded on the faces z_i = 0, so it stalled on boundary boxes (more than 2.4M boxes
  in 10 min). The hybrid naive/centred enclosure fixes this.
- **κ = 1/10.** It is provable, but only with local radius r = 0.05: about 450k boxes, 2× the
  cost. κ = 0 with r = 0.18 is the fastest (about 129k boxes) but proves only monotonicity.

## Next

Q169 [derive] (E). For the declared P/8 readout on invariant starts:
- Prove D̃_{n+1} ≤ D̃_n uniformly for β ∈ [0, 8]. Use a 5-variable interval branch-and-bound
  over (x = e^{−β(√5−1)}, w); T and π_β are rational in x. Make the local lemma uniform in x
  through an x-interval PSD check.
- Then bracket β_c from above rigorously: a monotonicity proof at β = −0.9 against the
  certified rise at −0.908. The margin vanishes on the barrier-free face near β_c, so this
  needs a face-adapted local bound there.
