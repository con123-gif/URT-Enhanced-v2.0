# Q177 — a tilt-chart mean-value β-slab test: the P/8 KL law on the barrier face for every β ∈ [−9/10, −9/10 + 1/256]

Gate E (thermodynamics), Claude, 2026-12-03. It continues the β-slab programme on [−9/10, −1/4] (Q176).
Certificate: `Q177_TILT_SLAB.py`. It runs Q168 unmodified first, which runs Q167, Q166 and Q165. Check: `research.q177_tilt_slab`. Job: `q177-face-cover` (`--face −9/10 −1/4 1/16`).

**Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** (finite, interval-rigorous). No gate is affected.

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| Face point law at β = −9/10, −1/2 (ival + taylor tests) | Q174, `2026-12-02_q174_p8_barrier_face/` | face w₄ = 0, points β | CLOSED INTERNALLY | CI (check `research.q174_p8_barrier_face`) |
| Face β-slabs in the fixed chart with interval T, π, q fail | Q174 .md, dead ends | face, [−9/10, −899/1000] | dead end | sandbox |
| Q171: law at β = −9/10 on every invariant start | Q175 + jobs `q175-rest-a/b` | 4-D, point β | THEOREM on CI | CI |
| T = T₀ + uT₁; tilt chart maps π_{β₀} to π_β | Q176 [1], [1b] | exact | LEMMA | CI |
| H(w, ·) not quasiconvex; endpoint reduction impossible | Q176 [2], [3] | per start | OBSTRUCTION | CI |
| Law for every β ∈ [−1/4, 27/4] | Q172–Q175 jobs | 4-D, β-slabs | THEOREM on CI | CI |

New here: a rigorous β-slab test that works on the face where the fixed-chart slabs failed. Not new: every object (bath, L, π_β, q).

## Setting
- Orbit order (ground, E1b, E1a, h0, barrier), levels ℓ = (0, 1, 1, 2, 2), g₁ = √5 − 1, x = e^{−βg₁}, u = x/(1+x).
- z = Lw, z′ = LTw, q = Lπ_β, D̃(w) = KL(z‖q), H(w, β) = D̃(Tw) − D̃(w). The declared P/8 readout L (Q167, p₀ = 1/2).
- Tilt chart with base β₀: w(s, β)_c = s_c y^{ℓ_c}/Σ_k s_k y^{ℓ_k}, y = e^{−(β−β₀)g₁}. G(s, β) = H(w(s, β), β).
- For each β the tilt is a bijection of the simplex that fixes every face, in particular w₄ = 0. So G < 0 on face × slab is the same as H < 0 on face × slab.

## Results
**[1] LEMMA (β-derivative in the tilt chart; derivation below).** For every s,

dG/dβ = g₁(m′ − m) + g₁ Σ_i (λ_i − m) f_i(z_i) + Σ_i (L dω)_i ln(z′_i/q_i),

where:
- f_i(z) = z ln(z/q_i);
- λ = (0, 1, 1, 2, 2) is the level of readout row i;
- m = ⟨ℓ⟩_w and m′ = ⟨ℓ⟩_{Tw};
- dω = Tv + T_β w, with v_c = −g₁ w_c(ℓ_c − m) and T_β = −g₁u(1−u)T₁ (Q176 [1]).

The certificate checks it against a centred difference of G at six (s, β), in float, to 1.1·10⁻¹⁰. This is a consistency check, not the proof.

Derivation:
- ∂_β w = v (differentiate the tilt). Since L is column-stochastic and Σv = 0, the "+1" terms of ∂(z ln z) vanish.
- Each row of L mixes orbits of one level only (asserted). So (Lv)_i = −g₁(λ_i − m) z_i, and ∂_β ln q_i = −g₁(λ_i − ⟨ℓ⟩_π).
- Hence −Σ(z′_i − z_i) ∂_β ln q_i = g₁ Σ(z′_i − z_i) λ_i = g₁(m′ − m), because Σ(z′ − z) = 0.
- Regularity: |Tv| ≤ 2g₁ Tw and |u(1−u)T₁| ≤ T entrywise (asserted on each slab), so |(L dω)_i| ≤ 3g₁ z′_i. The support of Tw does not depend on β.
- So G(s, ·) is C¹ on every slab, for every s, faces included, and the mean-value theorem applies:

  G(s, β) ≤ H(s, β₀) + (β − β₀)·max(0, sup_{box × slab} dG/dβ).

**[2] THEOREM (face slab).** For every real β ∈ [−9/10, −9/10 + 1/256] and every orbit-invariant start with w_barrier = 0, D̃(Tw) < D̃(w).
- Branch-and-bound over s-boxes in the face chart (s₁, s₂, s₃), with s₀ = 1 − Σ.
- H(s, β₀) is bounded by the Q174 ival and taylor tests, re-implemented verbatim.
- sup dG/dβ is bounded two ways, and the smaller bound is used:
  - (naive) outward interval evaluation over box × slab;
  - (centred) D(c, β₀) at the box centre and the point β₀, plus Σ_k sup|∂_{s_k}D|·r_k + h·sup(∂_β D)⁺. The gradient enclosures come from interval forward-mode differentiation over box × slab, using dy/dβ = −g₁y, du/dβ = −g₁u(1−u) and ∂_β ln q_i = −g₁(λ_i − ⟨ℓ⟩_π). This bound is used only where every z_i and z′_i is bounded away from 0.
- The cost is **52,665 boxes** (sandbox, 65 s), against 48,225 for the Q174 point test at β = −9/10. A slab of width 1/256 costs about one point test.
- In the sandbox the same test also certified width 1/1024 (49,001 boxes) and 1/4096 (50,227 boxes, naive bound only).

**[3] Negative control.** The slab [−227/250, −227/250 + 1/256] contains the Q168 D rise, and the test must not certify it. It does not: the branch-and-bound stalls.

## Why the centred form was needed (dead end recorded)
- With the naive bound alone, width 1/4096 certifies, but 1/256 does not finish.
- Near the near-zero set of H (s ≈ (0.027, 0.243, 0.085, 0.646)), the true dG/dβ ≈ −2.3·10⁻³. The naive enclosure stays at +0.024 even on boxes of width 10⁻⁴.
- The cause is the dependency on the slab parameters y, u and q (each O(1) term carries a relative width ≈ g₁h), not on s.
- A centred form in s alone does not help: +0.047 at width 10⁻⁴.
- A centred form in (s, β) gives −1.2·10⁻³ there.

## Scope and what remains open
- Proved: the **face** w_barrier = 0 only, for β ∈ [−9/10, −9/10 + 1/256]. The 4-D simplex on this slab is not proved. Neither is the rest of (−9/10, −1/4).
- Job `q177-face-cover` runs the adaptive face cover of [−9/10, −1/4]. It starts at width 1/256, doubles after each success up to 1/16, and halves on failure down to 2⁻¹⁴. Exit 0 means THEOREM on the whole face for [−9/10, −1/4].
- Next: lift the same derivative to the 4-D Q175 chart, adding w₄ as a fourth s-coordinate. The derivative formula holds unchanged: rows of L are level-pure on the whole simplex. Use the Q173 [3] cube to close the neighbourhood of π_β, which now moves with β but is fixed in the tilt chart, since the tilt maps π_{β₀} to π_β.
