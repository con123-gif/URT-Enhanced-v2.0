# Q173: the P/8 global KL law holds on [0, 4] (CI); for β ∈ [−1, 0] the readout χ² contracts by 39/40

**Status: THEOREM — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.** No gate is closed.
Claude, 2026-12-02 (scheduled `[derive]` session, Gate E). This is the "Next" of Q172
(`2026-12-02_q172_p8_kl_law_phi_quadratic/`). Certificate: `Q173_P8_NEG_BETA.py`.

## Recorded first: the Q172 cover jobs

| Job | Run | Result |
|---|---|---|
| `q172-kl-cover-0-2` | 46884288681, sha `26d317e` | **pass**, exit 0, 2054 s: 69 slabs. [0, 1/8] needed width 1/64; everything else certified at width 1/32. |
| `q172-kl-cover-2-4` | 46890445243, sha `8bd3684` | **pass**, exit 0, 1488 s: 64 slabs of width 1/32. |
| `q172-kl-cover-4-6` | 46895152113 | still running at 16:40 UTC (started 13:47) |
| `q172-kl-cover-6-8` | queued | not started |

So, executed on CI: **for every real β ∈ [0, 4] and every orbit-invariant start, D̃(Tw) ≤ D̃(w),
with equality only at π_β** (declared P/8 readout, dt = 1/13). Nothing is claimed on (4, 8] until
those two jobs report. Boxes per slab grow with β (56k at β ≈ 2 to 363k at β ≈ 4; 1.27M at β = 5 in
the sandbox), so [6, 8] may not finish (Q172 dead ends: [255/32, 8] unfinished at 3M boxes).

## Objects (all original; nothing new declared)

These are the objects of Q169:
- the exact 5-orbit lumped Q124a heat bath, with dt = 1/13 and x = e^{−βg₁}, g₁ = √5 − 1;
- the Q167 readout L at the declared p0 = 1/2.

The default run executes Q169 unmodified (which executes Q167, Q166 and Q165). The `--kl` mode
executes Q172 unmodified (Q168..Q165 and Q169). Chart as in Q169: Z·χ²(Lw‖Lπ) = yᵀM0(x)y and
Z·χ²(LTw‖Lπ) = yᵀM1(x)y. β ∈ [−1, 0] is x ∈ [1, e^{g₁}] = [1, 3.4420…].

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 D | Global KL law false at β = −227/250 (certified rise); sandbox onset β_c ≈ −0.90696, on the face w_barrier = 0. | CI check |
| Q169 A | χ² contraction 19/20 for β ∈ [0, 8] (first-order x-pieces). β < 0 untouched. | CI check |
| Q172 | φ-quadratic box test; KL law on slabs; `chi2` test needs a χ² lemma, so it was restricted to β ≥ 0. | CI check + jobs |
| Q171 (open) | Bracket β_c from above: monotonicity at β = −0.9. | Queue |

Nothing about negative β beyond Q168 D was in the archive.

## Results

**[2] THEOREM.** For every real β ∈ [−1, 0], every orbit-invariant start w:
χ²(LTw‖Lπ_β) ≤ (39/40)·χ²(Lw‖Lπ_β), with equality only at w = π_β.
Equivalently (39/40)M0(x) − M1(x) ≻ 0 for all x ∈ [1, X_NEG], X_NEG > e^{g₁} (exact check).

Proof method (new; second order). On an x-piece with centre xc and half-width hx,
M(x) = V + sG + Δ, where s = x − xc ∈ [−hx, hx], V and G are the midpoints of the interval
enclosures of M(xc) and M′(xc), and |Δ| ≤ rad V + hx·rad G + (hx²/2)·sup|M″| entrywise. The
second derivative comes from second-order interval jets. V + sG is affine in s, and the
positive-definite cone is convex. So if W(V ± hx·G)Wᵀ − ρI ≻ 0 at both ends (exact Fraction LDLᵀ,
ρ ≥ ‖|W|E|W|ᵀ‖_F), then W M(x) Wᵀ ≻ 0 on the whole piece. Q169's first-order test needed pieces of
relative width about 10⁻⁵ at x ≈ 3; the second-order test certifies 549 pieces (about 2·10⁻³ wide)
in 1.4 s. The value and first-derivative parts of the new jets are checked against Q169's own jets.

**[3] COROLLARY (local KL law on all of [−1, 0], through β_c).** If max_k |w_k/π_k − 1| ≤ 3/100,
then D̃(Tw) − D̃(w) ≤ −(6/2425)·χ²(Lw‖Lπ_β) < 0 off π_β. This uses Q169's [3] argument with the
39/40 rate.

**[4] SHARPNESS (rigorous at explicit vectors).** The sharp χ² ratio exceeds 0.973 at β = −1, so
39/40 is within 0.002 of optimal there. It exceeds 0.9998 at β = −5, so no single rate below 0.9998
holds on [−5, 0]. Both are evaluated at the two float ends of the exp enclosure of x. Float profile
of the sharp ratio: 0.9274 (β = 0), 0.9538 (−1/2), 0.9702 (−0.907), 0.9732 (−1), 0.9921 (−2),
0.99981 (−5). It stays below 1 but tends to 1 as β → −∞ (float, unproved).

**[5] What this says about β_c.** At β = −227/250 ∈ [−1, 0] the global KL law is false (Q168 D),
yet χ² contracts by 39/40 and the local KL law holds there. The Q168 D rise point has w_barrier = 0,
so max|w/π − 1| = 1. **The β_c failure is a far-field (face) effect, not a loss of local
contraction.** Q171 cannot be settled by any local argument; it is a statement about the face
w_barrier = 0.

## KL law below β = 0 (sandbox; queued as jobs)

The `--kl A B W0` mode runs the Q172 φ-quadratic box test on β-slabs inside [−1, 0], with the [2]
lemma (rate 39/40) in its `chi2` test.
- Sandbox, Claude: **[−1/64, 0] certified**, 656,299 boxes, 203 s. Not in the gating check (it
  needs Q172, about 230 s on CI, first). It lies inside job `q173-kl-neg-0`.
- [−1/32, 0], [−1/2, −15/32] and [−1/2, −63/128] stall (sandbox). The stall at [−1/32, 0] is at the
  far-field point η ≈ (0.107, −0.138, 0.324, …), the same point as Q172's [0, 1/32] stall.
- Float probe (sandbox, Nelder–Mead, 300 starts per β; unproved) of the worst one-step ratio
  D̃(Tw)/D̃(w): 0.9587 (β = 0), 0.9743 (−1/4), 0.9868 (−1/2), 0.9959 (−3/4), 0.99866 (−0.85),
  0.99984 (−0.9), and 1.000001 at −0.907. The maximiser always has w_barrier = 0. The margin
  1 − ratio falls roughly linearly to 0 at β_c, so slab width must too: about 270 slabs would be
  needed on [−0.9, 0], most of them near −0.9.

- Sandbox: the thin slab **[−1/2, −2047/4096] certified**, but it took 1,970,425 boxes and 443 s.
  So near β = −1/2 a slab costs about 2M boxes at width ≤ 1/4096: covering [−1/2, −1/4] would take
  far more than one 320-minute job, and it was **not** queued.

Job: `q173-kl-neg-0` (`--kl -1/4 0 1/64`). It bisects a failed slab down to 1/8192 and exits 0 only
if the whole range is certified.

## What remains open

- (4, 8]: read `compute/q172-kl-cover-4-6`, `-6-8`.
- [−1/4, 0]: read `compute/q173-kl-neg-0`.
- [−0.9, −1/2] and Q171: the slab method's cost grows like 1/margin. The next attempt should work on
  the face w_barrier = 0 directly. There the worst point lies, and Q168 D's rise lives. Prove a
  one-dimensional-lower face lemma, then a transversal monotonicity estimate off the face.
