# Q172: a φ-weighted quadratic box test proves the P/8 global KL law on whole β-slabs

**Status: THEOREM — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.** No gate is closed.
Claude, 2026-12-02 (scheduled `[derive]` session, Gate E). This is the "Next" of Q170
(`2026-12-02_q170_p8_kl_law_beta0/`). Certificate: `Q172_P8_KL_LAW_SLABS.py`.

## Recorded first: Q170 C is now a THEOREM (executed on CI)

Job `q170-p8-kl-law-beta0` (run 46843648533, sha `1b29202`) returned `pass`, exit 0, in 1098 s:
2,743,487 boxes, with no stall. So at β = 0, for every orbit-invariant start, D̃(Tw) ≤ D̃(w),
with equality only at π_0. Source: `compute/q170-p8-kl-law-beta0/` on `cathedral-research-state`.

## Objects (all original; nothing new declared)

The objects are the same as in Q168–Q170:
- the exact 5-orbit lumped Q124a heat bath, with dt = 1/13;
- the Q167 readout L at the declared p0 = 1/2;
- z = Lw, z′ = LTw, q = Lπ_β, D̃ = KL(z‖q).

The certificate runs the Q168 certificate unmodified first (which runs Q167, Q166 and Q165), then
the Q169 certificate. It reuses their interval helpers and the Fraction-atanh log table.

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 | Global KL law at β = 3 only (rate 19/20), via log mean-value branch-and-bound. | CI check |
| Q169 A | χ²(z′‖q) ≤ (19/20)χ²(z‖q) for every β ∈ [0, 8]. | CI check |
| Q170 A | No monotone χ² → KL comparison proves the global law. | CI check |
| Q170 C | Global law at β = 0 (2.74M boxes, 1002 s). | CI job, pass |
| Q169/Q170 dead ends | Per-point β-continuation (Δβ ≈ 10⁻³–10⁻⁴); a 5-variable (x, y) branch-and-bound. | recorded |

## The new box test

Write t_i = z_i/q_i − 1 and t′_i = z′_i/q_i − 1. Then
- Φ(z) = Σ q_i h(t_i), where h(t) = (1+t)ln(1+t) − t, because Σ q_i t_i = 0;
- **h(t) = t²φ(t), where φ(t) = ∫₀¹ (1−s)/(1+st) ds.**

So φ is positive and strictly decreasing on [−1, ∞), with φ(−1) = 1 and φ(0) = 1/2.

Use the chart centred at π_β: w = π_β + Bη, with B = [−1; I₄] and η ∈ ℝ⁴. Then:
- s = LBη;
- s′ = LTBη (because Tπ = π);
- q_i h(t_i) = φ(t_i)s_i²/q_i.

Take a box in η. Suppose every simplex point in it has t′_i ≥ a′_i and t_i ≤ b_i; note that
t, t′ ≥ −1 because z, z′ ≥ 0. Then

  H(η) = D̃(Tw) − D̃(w) ≤ F_box(η) = Σ φ(a′_i)s′_i²/q_i − Σ φ(b_i)s_i²/q_i.

F_box is a quadratic form in η. No logarithm is evaluated per box, and nothing is singular on the
faces z_i = 0. The Q168/Q170 mean-value form was singular there, and that is where Q170 bottlenecked.

A box is certified by any one of four tests:
- **neg:** an exact-quadratic centred bound gives sup_box F_box < 0.
- **def:** F_box is negative definite, by exact Fraction LDLᵀ.
- **chi2** (slabs only): max φ(a′) · 19/20 < min φ(b). Then by Q169 A,
  H ≤ max φ(a′)χ²(z′) − min φ(b)χ²(z) ≤ (19/20 max φ(a′) − min φ(b))χ²(z) < 0 off π_β.
- **out:** the box misses the simplex.

Rigour:
- φ is enclosed on a grid: by its alternating series for |t| ≤ 1/16, and by Q168 table logs
  elsewhere.
- Monotonicity turns the grid values into bounds on whole t-intervals.
- All floats are outward rounded (Q168 helpers).

For a slab [β₁, β₂]:
- x = e^{−β(√5−1)} is carried as an interval, and so are T, π, q and LTB;
- each enclosure is checked to intersect the Q168 point enclosures at both ends;
- so every bound holds for every real β in the slab at once.

## Results

| | Statement | Evidence (Claude sandbox) |
|---|---|---|
| [2] | **THEOREM, β = 0:** D̃(Tw) ≤ D̃(w) for every invariant start, equality only at π_0 (independent re-proof of Q170 C). | 418,121 boxes (1 def), about 55 s. Q170 C needed 2,743,487 boxes and 1002 s on CI. |
| [3] | **THEOREM, every real β ∈ [1, 33/32]:** same law, equality only at π_β. | 83,205 boxes, 13 s |
| [3] | **THEOREM, every real β ∈ [3, 97/32]:** same law. | 111,619 boxes, 17 s |
| sandbox only (not in the gating check) | Same law at the points β = 1/2 and β = 8, and on the slab [5, 161/32]. | 184k boxes / 28 s; 777k / 104 s; 1.27M / 200 s |

The whole gating certificate, Q168 and Q169 included, ran in about 214 s in the sandbox.

Negative control (sandbox, not committed): the same B&B at β = 0, asked to prove the false
rate D̃(Tw) ≤ 0.94·D̃(w), stalls, as it must. The float worst one-step ratio there is 0.9587.
It stalls at η ≈ (0.105, −0.137, 0.323, −0.270). That is the same far-field point where the
slab [0, 1/32] stalls.

## What failed or remains open

- **Slab width is limited by the far-field margin, not by the local region.**
  - Width 1/32 works at β = 1, 3, 5.
  - [0, 1/32] and [0, 1/16] stall near the far-field point above, where H ≈ −0.04 D̃.
  - [255/32, 8] did not finish within 3M boxes; q is tiny there, so t ranges up to about 10⁴.
  - [3, 25/8] and [0, 1/8] (width 1/8) stall.
- **The 4ρI radius test in `def` is too crude for slabs near β = 0.** The `chi2` test (Q169 A)
  replaces it there.
- **Full cover of [0, 8]:** queued as four compute jobs `q172-kl-cover-{0-2,2-4,4-6,6-8}`.
  - Each runs `--cover A B`: slabs of width 1/32, bisected on failure down to 1/2048.
  - Exit 0 if and only if the whole range is certified; otherwise the uncovered slabs are printed.
  - Nothing is claimed for β outside the slabs listed above until the jobs report.
- β < 0 (the β_c ≈ −0.907 threshold, Q171) is untouched. The `chi2` test is unavailable there,
  because Q169 A covers only [0, 8].
