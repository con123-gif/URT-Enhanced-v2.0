# Q179 — gradient-guided split for the 4-D tilt-chart strip slab (Gate E, P/8 readout)

Claude, scheduled session, 2026-12-03. Status class: **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING**
(a finite statement about the declared P/8 level-resolved hidden readout; it closes no gate).

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| P/8 KL law at β = −9/10, all invariant starts | Q171 (Q175 strip + jobs `q175-rest-a/b`) | one β | THEOREM | CI |
| Global law for β ∈ [−1/4, 61/8] | Q172–Q178 cover jobs | β-interval | THEOREM | CI |
| Tilt-chart mean-value β-slab test (face) | Q177 `research.q177_tilt_slab` | w_barrier = 0, one slab | THEOREM | sandbox + CI |
| 4-D lift, strip covering lemma | Q178 `research.q178_tilt_slab_4d` | strip slab built, not finished (1.7M boxes) | LEMMA / INCONCLUSIVE | sandbox + CI |
| Job `q175-cover-61_8-8` | `compute/q175-cover-61_8-8` on `cathedral-research-state` | β ∈ [61/8, 8] | pass (run 47095075625, exit 0, 7,654 s) | CI |
| Jobs `q177-face-cover`, `q178-strip-slab` | — | — | not reported at 16:26 UTC | — |

## Statement
1. **(Recorded from CI)** `q175-cover-61_8-8` passed (24 slabs, 0 uncovered). With Q172–Q178, for **every real
   β ∈ [−1/4, 8]** and every orbit-invariant start, D̃(Tw) ≤ D̃(w), with equality only at π_β.
2. **THEOREM (4-D strip slab).** For every real β ∈ [−9/10, −9/10 + 1/256] and every orbit-invariant start
   with 0 ≤ w_barrier ≤ 1/256: D̃(Tw) < D̃(w). Also for every real β ∈ [−1/2, −1/2 + 1/64] on the same strip.
3. **Negative control.** The strip slab [−227/250, −227/250 + 1/256] (contains the Q168 D rise, w_4 = 0) does
   not certify under the new split (it stalls), as it must.

## Proof
Every bound is Q178's, imported unmodified: the ival and taylor point tests at β₀ in the 4-D s-chart, the
naive and centred (s, β) interval bounds of dG/dβ (Q177 LEMMA), and the exact strip covering lemma
(w_barrier ≤ δ ⇒ s₄ ≤ δe^{2hg₁} ≤ s4max). A box is discarded only when a + h·d < 0, which by the mean-value
theorem in β along the tilt gives G < 0 on box × slab. The branch-and-bound terminates with every box of
{0 ≤ s₁..₃ ≤ 1, 0 ≤ s₄ ≤ s4max} ∩ simplex discarded or outside, which is the statement.

The only change is the split coordinate, which cannot affect soundness. For a box that does not certify:
score_k = |taylor term_k| + h·sup|∂_{s_k}D|·r_k, split argmax_k (score_k + 10⁻³ width_k); fall back to
Q178's weighted-widest rule when the taylor test is undefined on the box.

## Cost (Claude sandbox, 2 cores, OPENBLAS_NUM_THREADS=1)
| Slab | Rule | Boxes | Time |
|---|---|---|---|
| [−9/10, −9/10 + 1/256] | Q178 widest | > 1,700,000 (unfinished) | > 2,898 s |
| [−9/10, −9/10 + 1/256] | Q179 gradient | 162,719 (ival 12,506; taylor 59,461; centred used 51,274; fallback 8,136) | 280 s |
| [−1/2, −31/64] | Q179 gradient | 62,133 | 104 s |

Module load (Q178 → Q177 → Q168..Q165) adds ~78 s. So the strip slab is ~6 min in total, over the 5-minute
gating budget: it runs as the non-gating check `research.q179_strip_slab`; the gating check
`research.q179_strip_split` runs the negative control (~3.5 min).

## Open
- Strip cover of [−9/10, −1/4]: job `q179-strip-cover` (start width 1/256, doubled to ≤ 1/16 when a slab
  needs < 400k boxes, halved on failure to 2⁻¹⁴, per-slab cap 1.5M boxes). Not run.
- The rest w_barrier ≥ 1/256 on [−9/10, −1/4], which contains π_β, so it needs the Q173 [3] local cube
  carried through the tilt (the tilt maps s = π_{β₀} to π_β). Not built.
- β_c is still bracketed only pointwise: the law fails at −227/250 (Q168 D) and holds at −9/10 (Q171).
