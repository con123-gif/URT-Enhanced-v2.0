# Q176 — β-shape of the P/8 KL step: T is affine in u; per-start β-quasiconvexity fails

Gate E (thermodynamics), Claude, 2026-12-03. It feeds Q171 (the law at β = −9/10) and the β-slab programme on [−9/10, −1/4].
Certificate: `Q176_BETA_SHAPE.py`. It runs Q168 unmodified first, which runs Q167, Q166 and Q165. Check: `research.q176_beta_shape`.

**Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** (finite, exact or interval-rigorous). No gate is affected.

## Setting
- The bath is the exact 5-orbit lumped Q124a heat bath (dt = 1/13), with orbit order (ground, E1b, E1a, h0, barrier).
- The readout is the declared P/8 level-resolved readout L (Q167, p0 = 1/2).
- For an orbit-invariant start w: z = Lw, z′ = LTw, q = Lπ_β, D̃(w) = KL(z‖q), and H(w, β) = D̃(Tw) − D̃(w).
- x = e^{−βg₁} with g₁ = √5 − 1, and u = x/(1+x) = 1/(1 + e^{βg₁}).

## Results
**[1] LEMMA (exact).** T(β) = T₀ + u(β)·T₁.
- T₀ and T₁ are rational and independent of β. T₀ is column-stochastic, and T₁ has zero column sums.
- T(u) ≥ 0 entrywise on [0, 1].
- The lemma is checked against the Q168 interval T at β = −1, −9/10, −1/4 and 3.
- Hence, for a fixed start, z′ = LT₀w + u·LT₁w is **affine in u**. Beyond u, H depends on β only through q = Lπ_β.
- Closed forms for a mean-value-in-β bound:
  - ∂_β T = −g₁ u(1−u) T₁.
  - ∂_β ln π_c = −g₁(ℓ_c − ⟨ℓ⟩_{π_β}), with ℓ = (0, 1, 1, 2, 2), so ∂_β q = L ∂_β π.
  - These follow by differentiating u = 1/(1+e^{βg₁}) and π_c ∝ size_c e^{−βg₁ℓ_c}. They are stated here, not executed as a separate check.

**[1b] Tilt chart (interval-checked identity).** tilt_y(s)_c = s_c y^{ℓ_c}/Σ_k s_k y^{ℓ_k}, with y = e^{−(β−β₀)g₁}.
- It fixes every face of the simplex and maps π_{β₀} exactly to π_β, because π_β is the exponential family in ℓ.
- It is checked at (β₀, β) = (−9/10, −1/4), (−9/10, −227/250) and (−1/4, 3).
- In the chart w = tilt_y(s), H(·, β) vanishes to second order at s = π_{β₀} for every β, so ∂_β H at fixed s is also second order there.

**[2] OBSTRUCTION (rigorous intervals).** Take w\* = (2856, 23631, 8491, 65022, 0)/10⁵, the Q168 D start. Then:

| β | H(w\*, β) |
|---|---|
| −1 | −5.436·10⁻⁴ < 0 |
| −19/20 | −6.839·10⁻⁵ < 0 |
| −23/25 | +1.333·10⁻⁵ > 0 |
| −227/250 | +2.085·10⁻⁶ > 0 (Q168 [5]) |
| −9/10 | −1.956·10⁻⁵ < 0 |

So the rise set {β : H(w\*, β) > 0} contains −23/25 and −227/250 but not −1, −19/20 or −9/10. It is **not downward closed**, and β ↦ H(w\*, β) is **not quasiconvex** on [−19/20, −9/10]. In float only (not asserted), the rise set of w\* on [−3, −0.85] is the single window (−0.93169, −0.90700).

**[3] OBSTRUCTION (rigorous intervals).** Take v = (10, 0, 3, 27, 0)/40. Then:
- H(v, −9/10) = −0.33113.
- H(v, −23/40) = −0.31885.
- H(v, −1/4) = −0.33079.

So H(v, −23/40) > max(H(v, −9/10), H(v, −1/4)). Even on [−9/10, −1/4], where the law is expected, a fixed start's endpoint values do not bound its slab interior.

## Consequences (scope)
- A β-slab of the Q171/Q176 programme **cannot be certified from its two endpoint theorems** by any per-start convexity or quasiconvexity in β. Each slab needs a genuine bound in β: either a mean-value form built on [1], or interval T, π, q (the Q172 route, which stalls near −1/2 at width 1/4096).
- The threshold β_c ≈ −0.907 of Q168/Q171 is a property of a **moving** maximiser, not of a fixed start. In float (exploratory, not asserted), sup_w H/D̃ stays positive at β = −3, −2, −1.5, −1.2, −0.95, −0.93, −0.91, −0.907 and turns negative at −0.905. The maximiser slides along the face w_barrier = 0, so the global failure set looks like a half-line (−∞, β_c). w\* itself rises only on a window.
- This does not prove or refute the law at any new β. Q171 still waits on job `q175-rest-b`.

## Planning measurement for the mean-value β-slab test (float, exploratory, NOT asserted)
The quantity measured is the pointwise first-order slab half-width min_w |H(w, β₀)| / |∂_β H(w, β₀)|, taken outside the Q173 local cube max|w/π − 1| ≤ 3/100. It was computed by Nelder–Mead minimisation over the face w_barrier = 0 and the full simplex, plus w\*. Three charts were compared:

| β₀ | fixed w | moving w = π_β + Bη | tilt w = tilt_y(s) |
|---|---|---|---|
| −0.9 | 0.0011 | 0.015 (faces excluded) | **0.0069** |
| −0.85 | 0.0011 | 0.025 | **0.054** |
| −0.75 | 0.0011 | 0.018 | **0.137** |
| −0.6 | 0.0011 | 0.024 | **0.246** |
| −0.45 | 0.0011 | 0.027 | **0.348** |
| −0.3 | 0.0011 | 0.031 | **0.454** |

- **Fixed w.** The width is pinned at the local-cube shell, because π_β moves, which makes ∂_β H first order there.
- **Moving chart.** It leaves the simplex at faces, so face starts were excluded from its column.
- **Tilt chart.** The minimiser lies on the face near the moving Q168 D set, and the width shrinks only as β₀ → β_c.
- The minimisation is heuristic, so each entry is an upper bound on the true minimum: with 12 restarts instead of 40, β₀ = −0.6 gave 0.546 rather than 0.246. `Q176_TILT_PROBE.py` (float, about 7 s, run by the archive sweep) reproduces the fixed and tilt columns at −0.9, −0.6 and −0.3, and the w\* window.
- So, pointwise, about ten tilt-chart slabs would cover [−9/10, −1/4]. That is far fewer than the 1/4096-wide interval slabs of Q172/Q173. Box losses and second-order terms are not yet included.

## Dead ends recorded
- Endpoint reduction of β-slabs by convexity of H(w, ·): float shows that every one of 20,001 sampled starts has negative second differences on [−0.9, −0.25]. Rigorous non-quasiconvexity is [2] and [3].
- Quasiconvexity, i.e. endpoint-max: it fails for 16 % of sampled starts (float) and rigorously at v.

## Prior work (ledger)
- Q168 [5] (rigorous rise at −227/250, w\*) is reused, not re-derived.
- Q174/Q175 prove H(w, −9/10) < 0 on the strip w_barrier ≤ 1/256, which contains w\*; [2] re-evaluates that point independently.
- Q172/Q173 (interval-in-β slabs) are the existing slab route. No earlier record covers convexity in β or the u-affine structure (searched RESEARCH_STATE, RESEARCH_LOG and the 2026-12-0x .md files).

## Where it ran
Claude sandbox: `Q176_BETA_SHAPE.py` exit 0 in 84 s, and `Q176_TILT_PROBE.py` exit 0 in 7 s. CI: the orchestrator run triggered by this push.
