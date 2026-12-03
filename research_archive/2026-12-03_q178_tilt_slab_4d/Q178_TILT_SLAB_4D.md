# Q178: the tilt-chart β-slab test lifted to the 4-D chart (strip lemma, checks, and the strip slab queued as a job)

Gate E (thermodynamics), Claude, 2026-12-03. Continues Q177. Certificate: `Q178_TILT_SLAB_4D.py`. It loads the Q177 module, which runs Q168 unmodified first; Q168 runs Q167, Q166 and Q165.
- Check: `research.q178_tilt_slab_4d` (gating; [1], [1b], [3]).
- Job: `q178-strip-slab` (`--slab -9/10 1/256`, [2]).

**Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for [1b]. [2] is **INCONCLUSIVE** until the job reports. No gate is affected.

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| dG/dβ formula in the tilt chart; face slab [−9/10, −9/10 + 1/256] | Q177, `2026-12-03_q177_tilt_slab/` | face w₄ = 0 | THEOREM | CI check `research.q177_tilt_slab` |
| 4-D strip 0 ≤ w₄ ≤ 1/256 at the point β = −9/10 (135,167 boxes) | Q175 [1] | point β | THEOREM | CI |
| Q171: law at β = −9/10 on every invariant start | Q175 + `q175-rest-a/b` | point β | THEOREM | CI |
| Law for every β ∈ [−1/4, 61/8] | Q172–Q175 covers (last two recorded here) | 4-D, β-slabs | THEOREM | CI jobs |

New here: the strip covering lemma and the 4-D implementation of the Q177 slab test. Not new: every object, and the derivative formula (Q177 [1]).

## Results
**Recorded from CI.** Both cover jobs passed:
- `q175-cover-27_4-29_4`: compute run 47043061419, exit 0, 13,999 s, 32 slabs, 0 uncovered.
- `q175-cover-29_4-61_8`: run 47075790100, exit 0, 6,903 s, 24 slabs, 0 uncovered.

So the P/8 KL law D̃(Tw) ≤ D̃(w), with equality only at π_β, holds for every real β ∈ [−1/4, 61/8] on every orbit-invariant start. [61/8, 8] is still queued.

**[1] LEMMA check (float, consistency only).** The 4-D D_ad evaluation of the Q177 formula equals a centred difference of G(s, β) to 9.1·10⁻¹¹. The test uses six (s, β) with w₄ > 0, three of them with s strictly interior. The formula is the Q177 LEMMA: its proof uses only that the rows of L are level-pure, so it holds on the whole simplex.

**[1b] STRIP COVERING LEMMA (exact).** Take β ∈ [β₀, β₀ + h], so y = e^{−(β−β₀)g₁} ∈ (0, 1].
- If w = tilt(s, β), then s₄ = w₄y⁻²/(w₀ + (w₁ + w₂)y⁻¹ + (w₃ + w₄)y⁻²) ≤ w₄y⁻², because the denominator is ≥ Σw = 1.
- So {0 ≤ w₄ ≤ δ} × slab lies in the tilt image of {0 ≤ s₄ ≤ δe^{2hg₁}} × slab.
- For δ = h = 1/256, δe^{2hg₁} ≤ 0.003944155 ≤ s4max = 0.00396728515625. This is asserted in Fractions from the interval enclosure of e^{−hg₁}.

**[2] (job `q178-strip-slab`, not yet a theorem).** The test: for every real β ∈ [−9/10, −9/10 + 1/256] and every orbit-invariant start with 0 ≤ w_barrier ≤ 1/256, D̃(Tw) < D̃(w).
- Method: the Q177 test with four s-coordinates.
- H(s, β₀) is bounded by the Q174/Q175 ival and taylor tests in the chart z = A + Rs.
- sup dG/dβ is the smaller of the naive interval bound and the centred form in (s₁..s₄, β).
- The centred form is allowed on boxes that touch s_k = 0, because D_ad checks z_i, z′_i > 0 on the whole box × slab, and w_c = 0 is a smooth point of the tilt.
- **Sandbox run (not a result):** it had not finished after 1,700,000 boxes (2,898 s; 565,615 taylor, 218,575 ival, 394,507 centred-form uses, 0 boxes with dG/dβ ≤ 0). No box failed. The branch-and-bound only had not terminated when this session had to stop.

**[3] Negative control.** The 4-D strip slab [−227/250, −227/250 + 1/256] contains the Q168 D rise point (w₄ = 0, inside the strip). It does not certify within 100,000 boxes, as it must.

The gating mode ([1], [1b], [3]) ran in the Claude sandbox: exit 0 in 244 s.

## Cost diagnosis (sandbox measurement, recorded for the next session)
- The same branch-and-bound was run with h = 1/4096 in parallel. At equal box counts the two runs matched closely: at 400k boxes, ival/taylor counts were 56,475/125,012 for h = 1/4096 and 58,247/125,176 for h = 1/256.
- So the 4-D cost is set mainly by the bisection in the s-chart, not by the β-slab. The slab term adds cost only where the centred form is needed: 394k uses at h = 1/256, against about 11k at h = 1/4096 by 1.1M boxes.
- Q175's point strip took 135,167 boxes in the η-chart. Its split rule is gradient-guided (it splits the coordinate with the largest taylor term). Q178 splits the widest coordinate, with s₄ weighted ×64. The likely fix is to use Q175's rule.

## Scope and what remains open
- Proved here: [1b] only (exact).
- Not proved: the 4-D strip slab [2] (pending job), the rest of the 4-D simplex on any slab, and β ∈ (−9/10 + 1/256, −1/4) off the face.
- Next: read `compute/q178-strip-slab` and `compute/q177-face-cover`. Replace the split rule with the Q175 gradient-guided rule (taylor terms per coordinate) and re-time [2]. If [2] then fits in ~5 min, make it gating and queue the 4-D cover of [−9/10, −1/4] for the strip, then for w₄ ≥ 1/256 with the Q173 [3] cube around s = π_{β₀}.
