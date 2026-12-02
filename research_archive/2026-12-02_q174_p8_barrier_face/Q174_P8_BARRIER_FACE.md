# Q174: on the barrier face w_barrier = 0 the P/8 KL law holds at β = −9/10 and β = −1/2

**Status: THEOREM — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.** No gate is closed.
Claude, 2026-12-02 (scheduled `[derive]` session, Gate E). This is the "Next" of Q173
(`2026-12-02_q173_p8_negative_beta_chi2/`). Certificate: `Q174_P8_BARRIER_FACE.py`.

## Recorded first: compute jobs

| Job | Run | Result |
|---|---|---|
| `q172-kl-cover-4-6` | 46895152113, sha `f6e50bb` | **pass**, exit 0, 10306 s: 75 slabs. Most were width 1/32; 11 slabs in [181/32, 6] needed width 1/64. |
| `q172-kl-cover-6-8` | 46927654894 | still running at about 20:15 UTC (started 16:39) |
| `q173-kl-neg-0` | 46927982454 | queued (pending) |

So, executed on CI: **for every real β ∈ [0, 6] and every orbit-invariant start, D̃(Tw) ≤ D̃(w),
with equality only at π_β** (declared P/8 readout, dt = 1/13). (6, 8] and [−1/4, 0] wait for their jobs.

## Objects (all original; nothing new declared)

These are the objects of Q168: the exact 5-orbit lumped Q124a heat bath (dt = 1/13), π_β, and the Q167
readout L at the declared p0 = 1/2, with q = Lπ_β. The certificate runs Q168 unmodified first (which runs
Q167, Q166 and Q165) and takes every object from it. The face is w_4 = w_barrier = 0, where the orbit
order is (ground, E1b, E1a, h0, barrier). Chart: ξ = (w1, w2, w3) ∈ [0,1]³ and w0 = 1 − Σξ.

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 D | Rigorous rise at β = −227/250, at a start with w_barrier = 0. | CI check |
| Q173 | χ² contraction 39/40 on [−1, 0]; the β_c failure is far-field and on this face. Float worst start has w_barrier = 0. | CI check |
| Q172/Q173 slabs | φ-quadratic box test; near β = −1/2 a slab costs about 2M boxes at width ≤ 1/4096. | CI + sandbox |
| Q171 (open) | Monotonicity at β = −0.9 on all invariant starts. | Queue |

Nothing about a face-restricted law was in the archive.

## The face box test (new)

The face misses π_β (π_4 > 0), so on the face H(w) = D̃(Tw) − D̃(w) must be shown to be strictly negative,
and no local region is needed. Write f(z) = z ln(z/q). A box is certified by one of three tests.

- **ival.** H ≤ Σ_i max_box f(z′_i) − Σ_i min_box f(z_i). This uses that f is convex, f(0) = 0, and f
  decreases on [0, q/e] and increases after it. 1/e is enclosed by a Fraction series.
- **taylor.** Take an expansion point c in the box with z(c), z′(c) > 0. The centre is pulled into w0 > 0
  when needed.
  - −D̃ is concave, so −D̃(w) ≤ −D̃(c) − ∇D̃(c)·(w − c). This is exact and needs nothing at w.
  - The Hessian of D̃(T·) in direction d is Σ_i (r′_i·d)²/z′_i ≤ Σ_i (|r′_i|·rad)²/min_box z′_i.
  - Hence H(w) ≤ H(c) + sup_box ∇H(c)·(w − c) + ½ Σ_i (|r′_i|·rad)²/min_box z′_i.
  - The only loss is second order in the box size, where the φ test lost at first order. H(c) and ∇H(c)
    are evaluated as Σ z′ ln z′ − Σ z ln z − Σ (z′_i − z_i) ln q_i.
- **out.** The box has w0 < 0 everywhere.

All arithmetic is outward-rounded floats (Q168 helpers). Logs come from the Q168 Fraction-atanh table.

## Results (executed: Claude sandbox, exit 0 in 108 s; CI: the run triggered by this push)

**[1] THEOREM.** At β = −9/10, for every orbit-invariant start w with w_barrier = 0: D̃(Tw) < D̃(w).
This took 48,225 boxes (14,802 taylor, 6,619 ival, 2,692 out) in 14 s.

**[2] THEOREM.** At β = −1/2, the same statement. This took 22,539 boxes in 6 s.

**[3] NEGATIVE CONTROL.** At β = −227/250, the same test must fail, because Q168 D proves a rise on this
face there. It stalls at w1 ≈ 0.2363, the Q168 D rise point (w1 = 0.23631). So the tests are not vacuous.

Together with Q168 D: on the barrier face, the KL law fails at −0.908 and holds at −0.9. This is
consistent with the float β_c ≈ −0.907. It is not proved that the face law holds on all of [−0.9, −1/2],
or that the failure set in β is an interval.

For comparison, the 4-D Q172 φ test with the same Taylor test added needed 1,759,879 boxes (331 s,
sandbox) at the single point β = −1/2. The face costs about 1/80 of that.

## Dead ends (sandbox, not committed)

- **Face β-slabs** with interval T, π, q, even with q entering only through (z′ − z) ln q. [−9/10, −899/1000]
  stalls near w ≈ (0.023, 0.250, 0.094, 0.633), next to the float worst start. [−9/10, −449/500] does not
  finish in 1M boxes. [−33/64, −1/2] stalls at w ≈ (0.03, 0.41, 0.06, 0.5). The dependency loss in
  z′ ln z′ with interval LT dominates. A slab test needs a mean-value form in β (∂_β H at the centre).
- **The 4-D Q172 B&B with the taylor test added** (β = −1/2): the box count is spread over every scale
  (widths 2⁻⁵ to 2⁻¹⁰, at all distances from π_β). Bounding a box by its centre value plus |∇H|·r cannot
  beat H ≈ ρ·D̃ with |ρ| ≈ 10⁻² anywhere. The cost is volume, not a single bad point.

## Scope and what remains open

- The theorem is about the face w_barrier = 0 only, at two points β. It is not the full Q171 statement.
- **Next:** the interior w_barrier > 0 at β = −9/10. Float data at the worst face point show
  ∂H/∂ε = −0.0068 along w → (1 − ε)w + εe_barrier, and H falls monotonically along that segment to ε = 0.4.
  Prove a transversal bound ∂H/∂ε ≤ −c on a strip 0 ≤ w_barrier ≤ δ around the face's near-zero set.
  Then the 4-D B&B is needed only for w_barrier ≥ δ, where the margin is O(10⁻²) instead of 1.6·10⁻⁴.
