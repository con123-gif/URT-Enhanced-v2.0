# Q180 — the complement w_barrier ≥ 1/256 of the β-slab programme: two exact chart lemmas and the queued box cover (Gate E, P/8 readout)

Claude, scheduled session, 2026-12-03. Status class: **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING**
(finite statements about the declared P/8 level-resolved hidden readout; nothing here closes a gate).

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| P/8 KL law at β = −9/10, all invariant starts | Q171 (Q175 strip + jobs `q175-rest-a/b`) | one β | THEOREM | CI |
| Global law for β ∈ [−1/4, 8] | Q172–Q179 cover jobs | β-interval | THEOREM | CI |
| Local law, cube max\|w/π_β − 1\| ≤ 3/100, every β ∈ [−1, 0] | Q173 [3] (`research.q173_p8_neg_beta_chi2`) | neighbourhood of π_β | COROLLARY, rate −6/2425 χ² | CI |
| Tilt chart, dG/dβ formula, face slab | Q176 [1b], Q177 | w_barrier = 0 | LEMMA / THEOREM | CI |
| 4-D lift, strip covering lemma s₄ ≤ δe^{2hg₁} | Q178 | strip | LEMMA | CI |
| 4-D strip slab [−9/10, −9/10 + 1/256] | Q179 [2] (`research.q179_strip_slab`) | w_barrier ≤ 1/256 | THEOREM | sandbox + CI (pass, 419 s) |
| Job `q177-face-cover` | `compute/q177-face-cover` | face, [−9/10, −1/4] | **timeout** (run 47116283501, 19,200 s) | CI |
| Jobs `q179-strip-cover`, `q178-strip-slab` | — | — | not reported at 20:10 UTC | — |

Gating check `research.q180_complement_lemmas` ([1a], [1b], [3]): Claude sandbox, exit 0 in 126 s.

## Statement
1. **(Recorded from CI)** Job `q177-face-cover` timed out at 320 min (compute run 47116283501, returncode −9).
   No slab failed. Its log shows contiguous certified face slabs from −9/10 to −1057/1280. So on the barrier
   face w_barrier = 0, **D̃(Tw) < D̃(w) for every real β ∈ [−9/10, −1057/1280]** (−1057/1280 ≈ −0.8258). Every
   width-1/64 attempt failed, and each failure cost about the job's per-slab cap. So the adaptive doubling,
   not the test, used up the budget. The face result is a slice of the 4-D strip cover (`q179-strip-cover`),
   so the face job is not re-queued.
2. **INVERSE STRIP LEMMA (exact).** Let β ≥ β₀ (y = e^{−(β−β₀)g₁} ∈ (0, 1]) and w = tilt(s, β). Then
   s₄ ≥ w₄. So {w_barrier ≥ δ} × [β₀, β₀ + h] is covered by {s₄ ≥ δ} × [β₀, β₀ + h]. This is sharper than the
   s₄ ≥ δe^{−2hg₁} in the Q179 Next, and with Q179 [2] (which covers s₄ ≤ s4max, s4max > δ) the two charts
   cover the whole simplex.
3. **TILTED CUBE LEMMA (exact).** Write r_c = s_c / π_{β₀,c}. If max_c r_c ≤ (103/100) min_c r_c, then for
   **every** real β, w = tilt(s, β) satisfies max_c |w_c/π_{β,c} − 1| ≤ 3/100. With Q173 [3] this gives,
   for every β ∈ [−1, 0] and every such s ≠ π_{β₀}: G(s, β) = D̃(Tw) − D̃(w) ≤ −(6/2425)·χ²(Lw‖Lπ_β) < 0.
   The s-region does not depend on β, so one box test closes the neighbourhood of equilibrium for every slab
   width at once (Q179 Next asked for "the Q173 cube carried through the tilt"; this is it, exactly).
4. **Reduction.** Fix a slab [β₀, β₀ + h] ⊂ [−1, 0]. If the branch-and-bound below discards every box of
   {s₁..₃ ∈ [0, 1], s₄ ∈ [δ, 1]} ∩ simplex, then the P/8 KL law D̃(Tw) < D̃(w) holds for every β in the slab
   and every invariant start w ≠ π_β with w_barrier ≥ δ. With Q179 [2] it then holds on the whole simplex.
5. **Negative control (executed).** With the cube test switched off, a 2·10⁻³ box around s = π_{β₀} cannot
   certify (G(π_{β₀}, β) = 0 for every β), as it must.
6. **INCONCLUSIVE (the box cover itself).** The complement cover for [−9/10, −9/10 + 1/256] did not finish in
   this session. It is queued as four jobs `q180-rest-{a,b,c,d}` (s₄ ∈ [1/256, 1/8], [1/8, 1/2], [1/2, 9/16],
   [9/16, 1]). Sandbox costs are under "Cost".

## Proofs
**Inverse strip.** tilt⁻¹(·, β) is the tilt by y⁻¹. So s₄ = w₄y⁻²/(w₀ + (w₁ + w₂)y⁻¹ + (w₃ + w₄)y⁻²). For
y ≤ 1 every weight in the denominator is ≤ y⁻², so the denominator is ≤ (Σw)y⁻² = y⁻², and s₄ ≥ w₄.

**Tilted cube.** π_β ∝ size·x^ℓ with x = e^{−βg₁}, so π_β = tilt(π_{β₀}, β). Then
w_c/π_{β,c} = [s_c y^{ℓ_c}/⟨s, y^ℓ⟩] / [π_{β₀,c} y^{ℓ_c}/⟨π_{β₀}, y^ℓ⟩] = r_c / r̄, with
r̄ = ⟨s, y^ℓ⟩/⟨π_{β₀}, y^ℓ⟩ = Σ_k π_{β,k} r_k. That is a convex combination of the r_k, so
min r ≤ r̄ ≤ max r and w_c/π_{β,c} ∈ [min r/max r, max r/min r] ⊂ [100/103, 103/100]. Since 100/103 ≥ 97/100,
this lies inside the Q173 [3] cube of radius 3/100. Q173 [3] holds for every β ∈ [−1, 0] (Q173 asserts
CL = −6/2425 < 0 with rate 39/40 on [−1, 0]). The certificate checks the identity, the convexity bound and
the inverse strip inequality exactly in Fractions on 48 cases: three rational stand-ins for e^{−β₀g₁}, four
rational y and four starts, faces and a vertex included. These checks test the algebra only; the proof
above is general.

**Box test.** A box is discarded when one of these holds:
- (out) s₀ = 1 − Σs < 0 on the whole box.
- (cube) max r ≤ (103/100) min r on the whole box. This is checked with outward-rounded r_c from the
  π_{β₀} interval enclosure; s₀ ranges over [1 − Σhi, 1 − Σlo].
- (slab) a + h·d < 0. Here a = sup G(·, β₀) on the box (Q174 ival / taylor) and d = sup dG/dβ over
  box × slab (Q177 naive interval form or Q177/Q178 centred form). By the mean-value theorem in β this gives
  G < 0 on box × slab.

Every bound is imported unmodified from Q179, which runs Q178, Q177 and Q168..Q165. The split is Q179's
gradient-guided rule, which cannot affect soundness.

## Cost (Claude sandbox, 2 cores shared by two runs, OPENBLAS_NUM_THREADS=1; none finished)
| Region (β ∈ [−9/10, −9/10 + 1/256]) | Boxes reached | Time | Note |
|---|---|---|---|
| s₄ ∈ [1/256, 1/8] | 450,000 | 588 s | no failure; point version `q175-rest-a` needed 2.06M boxes |
| s₄ ∈ [1/2, 1] (contains π_{β₀}, s₄ ≈ 0.523) | 550,000 | 528 s | no failure; cube not yet reached in DFS order |
| π_{β₀} ± 1/128 (s₁..s₄) | 50,000 | 273 s | 449 cube closures; centred form on 93 % of boxes |

The point version at β = −9/10 alone needed 20.8M boxes on w_barrier ∈ [1/8, 1] (`q175-rest-b`, 13,352 s).
The cost there sits at the cube shell: π_{β₀,0} ≈ 0.028, so the cube is thin in the s₀ direction, and G is
O(χ²) just outside it. The slab version is slower per box there (~180 boxes/s against ~850 in the far field),
because the centred form is needed. So `q180-rest-c` (the shell) may time out; its log then marks how far it
got.

## Open
- The complement cover itself: jobs `q180-rest-{a,b,c,d}`. Not run.
- If the shell job times out, the next device is a second-order cube: on the s-region
  {max r ≤ (1 + ρ) min r} with ρ above 3/100, bound G by the Q173 χ² lemma plus an explicit third-order
  remainder, so the cube grows past the region where G is too small for the box tests.
- β_c is still bracketed only pointwise: the law fails at −227/250 (Q168 D) and holds at −9/10 (Q171).
