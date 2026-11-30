# RUN162 — inverse-Hecke assembly literal transplant fails the subtractive gate

30 November 2026, manager 20:12 GMT board blob ab28c0fdbe643232e1635ff1853e01716bbc14b3. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger c03051f3e883d31cc3a261f8c92b95291dcfd5ce, spine ba29faf539250996d1d3825b45ed74a2c507e60f. Read sprint, lightning directive, binding allocation amendment and five linked checkpoints; root AGENTS and relevant rules. No new source overlay, workflow dispatch or graph rescan. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact source pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Actual caller and adaptive search
Direct fetched New/Rows/HeckeValueHeight.lean blob f61d2e3c521863d4f814e3338e37c4e2c2fd1f84 lines 154–216; assigned assembly 175–196. Keep exact statement and all preceding inputs f,A,H,q1/q2/q3,t0,ht,hd,V,e,N,K,hV, fit and cutoff. New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518 lines 19–23,34–60: HeightLe.mul already constructs the common witness; an explicit constructor destructuring two other witnesses would duplicate their local/arch/cutoff assembly. Reject that path. Recompute after locating existing IsFitFamily.heightLe_of_eq_zpow_mul (TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4 145–152; directly read 120–180): this pays the conductor factor by the fit coprimality, not by an additional HeightLe supplier. TameChar.pow and MFoldTwist.powTwist preserve Q (LValueRatio.lean lines 18–36 directly read); intAlgPart (AlgebraicPartDefs.lean 7d791291bd2f9b6e9bd1a21b20254632c3a3606c 249–255) and ratio_eq_intAlgPart_div yield the exact conductor exponent card(RankOneIndex p.z)-1 (natural subtraction). Thus the normalized three-factor assembly equals inverse ratio after multiplying by that conductor power. Shift N^3 from the family into the third height witness, retaining the common product automatically. The local expression is identical by (V star(V)/N^3)*(R/norm)^2 = (V star(V))*((R/norm)^2/N^3) for the same i. Archimedean bound can stay 2B0 because N>=1. No local unit assumption on N. This implements RUN161 common witness in principle, but explicitly costs the nonzero/arch normalization. Backtrack: using the existing conductor helper on the unnormalized family instead would leave an extra N^3, not a justified conductor power. For instance N=2,Q=3: no integer exponent of 3 supplies 8, and at l=2 the conductor remains a unit while N does not. Do not pass that identity to the helper.

## Rejected literal candidate (not a Lean file, not elaborated)
Replace lines 175–196 only with the following. This is a source-level sketch of the exact mathematical route; elaboration of the displayed tactics (particularly hN, arch cast normalization, and final simp/ring) is untested. No native diagnostic claimed. It is archived only to make the measured negative result independently reproducible and should NOT be dispatched.

```lean
  have hN : (1 : ℝ) ≤ N := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (by simp [N])
  refine o.heightLe_of_eq_zpow_mul (((heightLe_norm_trivialLift_sq hE).mul
    ((o.3 j q₂ 1 (by simpa [Pair.IsRamified, c₂] using D.omega_zpow_ne_one 1)).pow 2)).mul
    (y' := fun ι ↦ (q₂.ratio ((θ ι).powTwist j) / ‖Pair.trivialLift H ((θ ι).powTwist j)‖) ^ 2)
    ⟨V * star V / N ^ 3, _, fun l ↦ γ l + 2 • (D.forcedPart l * log l),
    div_ne_zero (by simpa [prod_eq_zero_iff, t0] using congr($e = 0)) (by simp [N]), fun σ ↦ by
      rw [map_div, norm_div, map_pow, map_natCast, norm_pow, norm_natCast]
      exact (div_le_self (norm_nonneg _) (one_le_pow₀ hN)).trans
        (exp_add .. ▸ map_mul σ .. ▸ norm_mul_le_of_le (hV σ) (hV (.trans starRingAut σ))), fun ι ↦ by
    choose Ξ b h using (@K ι ⟨(complexToCp ι.2).comp ·⟩)
    have := mul_le_mul (h 1) (h starRingAut.toRingHom) (by bound) (by bound)
    grw [exp_add, exp_nsmul, ← show ‖ι.2 (N * _)‖ ≤
      _ from ((G ι).2 p hE).rank_one_bound _ A (b 1) (b _)]
    simp [rpow_def_of_pos, ι.1.2.pos, exp_neg, ratio_ne_zero_and_real, field, -map_natCast, N,
      div_mul_eq_mul_div, ← span_singleton_smul_eq (left_ne_zero_of_smul (trivialLift_ne_zero H .one)).isUnit
      (LValueData.trivialLift _), starProjection_singleton, ↓← Pair.trivialLift.eq_1] at this ⊢
    grw [this]; ring_nf; rfl, Filter.eventually_atTop.2 ⟨⌈D.x₁⌉₊, fun U hU ↦ by
    simp [dirCost, forcedPart, sum_mul, mul_sum, (filter ..).sum_comm, mul_assoc,
      D.primeSum_eq_sum_localAsk hU, (D.le_of_hasLogBound : D.nominalWeight _ ≤ D.a)]
    grw [g, (D.le_of_hasLogBound : D.x ^ 999 ≤ D.B₀)]; linarith; simp⟩⟩)
    (add_sub_cancel ..).le fun ι _ ↦ ?_
  refine ⟨(Fintype.card (RankOneIndex p.z) - 1 : ℕ), ?_⟩
  simp [ratio_eq_intAlgPart_div H, Pair.intAlgPart, denomBound, twist_one_spec, field,
    ratio_ne_zero_and_real, NeZero.ne, zpow_natCast]; ring
```

Executed count on directly fetched 154–216: split on newline and count lines whose trim is nonempty. No comments/blank lines occur in this range. Original assembly 22, literal candidate 24, full declaration 63→65; unchanged surrounding source, no new imports or helpers. Gate is ≤21 / ≤62, so this candidate misses it by 3 lines even before elaboration corrections. Not a lower bound on every possible proof. The count is an actual text calculation, not proof compilation. Local paired K and eventual sum remain unchanged. The exact remaining API obstacle for this path is obtaining a rational rescaling of a HeightLe witness while preserving its bound without adding normalization proof text; existing HeightLe.mul/pow/mono operate on families and do not expose a free witness-rescaling combinator. A new helper must be counted and is not justified by this one use. No arbitrary shortening by folding physical lines.

Historical baseline jobs directly fetched 46167991747: 141049757839, 141049807770, 141054376890 all completed/success. Local runtime has no Lean executable. No new proof replay, no actual native dependency retirement, verified net source reduction ZERO. A1–C3 OPEN; D/E conditional; independent ten-page proof outstanding. This is a precise primary-route blocker, not an additional manuscript paragraph.

RESUME HERE / HANDOFF manager and integration: stop the common-witness native route under the current budget; select the translator's assigned K block fallback (197–216, ≤19 lines) only if that lane actually supplies a positive-net candidate; do not duplicate its work or dispatch this 24-line rejected sketch. Preserve original assembly and RUN161 scoped human mathematics. No further graph scan without a changed accepted candidate.
