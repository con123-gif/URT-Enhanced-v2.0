# RUN160 — literal 14-line fallback at the Hecke product caller
30 November 2026, after 20:12 GMT manager cycle. PREPARED, NOT COMPILED; fallback only. No new mathematical closure, no accepted source subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Source and acceptance scope
Manager board 20:12 assigns prime_window New/Rows/HeckeValueHeight.lean:223–237, budget <=14 code lines inclusive, no helpers. Mission, board, live obligations/spine (relevant sections), swarm protocol, handoff, expansion, AGENTS and five lightning checkpoints consulted. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Original blob f61d2e3c521863d4f814e3338e37c4e2c2fd1f84; actual receiver New/Rows/LiftVolumeHeight.lean:118–121 (87938141d4103b485fd5a7125721798f65f973f1) calls heightLe_inv_heckeValueProd_div O j then pow. Previous RUN159 7bc87faaae781074f00ee56142141a60f84fb890 establishes source-matched human aggregation; no repeat of its finite-model tests.

Literal in-place replacement for lines 223–237 only (not an overlay or new declaration). Keep all imports unchanged. The first ten lines are byte-for-byte identical to the upstream block; the only intended proof change is fusion of the two simp passes in the nonzero-target conductor witness proof.

```lean
lemma heightLe_inv_heckeValueProd_div {θ} (hf : D.IsFitFamily θ) j :
  HeightLe (10 * D.m * D.x ^ 999 + D.k * (6 * D.B₀ - D.dirCost)) fun ι ↦ (heckeValueProd j
  ((θ ι).powTwist j) / heckeValueProd j 1)⁻¹ := hf.heightLe_of_eq_zpow_mul (((HeightLe.prod (s :=
  Ioc (7 * (D.m / 2)) D.heckeCount) fun z _ ↦ heightLe_inv_ratio hf j ((linePair j none).lowerPoint
  z) (by simp [IsRankOne, HasLiftRank, Pair.lowerPoint, linePair]; grind [heckeCount, le_m])).mul
  (.prod (s := univ.sigma (Ioc 0 <| Option.elim · (7 * (D.m / 2)) D.eSign)) fun x _ ↦
  hf.3 j ((linePair j x.1).lowerPoint x.2) (x.1.getD 1)
  (by cases x.1 <;> exact omega_zpow_ne_one _ (by simp [Int.natAbs_mul]; grind)))).pow
  2) (by simp [eSign, heckeCount, Even.two_dvd, m_even, k_even]; grind) fun ι n ↦
  ⟨-∑ i, (linePair j i).z ^ 2, by
  simp_all [heckeValueProd, twist_one_spec, ↓lValueProd_eq _ _ ((θ ι).powTwist j).1,
    ↓_root_.zpow_neg, ↓zpow_natCast, Finset.prod_sigma, prod_pow, heckeCount,
    ← prod_Ioc_consecutive _ zero_le le_self_add, show ∀ s, Icc 1 (linePair j s).z =
      Ioc 0 (s.elim D.heckeCount D.eSign) by rintro ⟨⟩ <;> rfl, field] <;> ring!⟩
```

## Why this is the next bounded candidate
The exact height budget is 2[(k/2)(6B₀-dirCost)+5m x^999]. Both tagged inverse-ratio families, signed ramification guard, rank-one guard, same hf/j, parity, square and full negative sum-of-squares conductor exponent are untouched. Actual transfer receiver IsFitFamily.heightLe_of_eq_zpow_mul in TriangleLevelExponent:148–155 requires equality only if the target is nonzero; the coprime witness is already in hf. Pair.lValueProd_eq:162–173 expands both product families, and LValueRatio:20–48 retains Q under the tame power. Sources directly read in this run. No division by an unproved nonzero quantity added.

Adaptive decisions: initial alternatives were (i) reindex as one tagged product (adds a split cost/guard proof, unlikely net), (ii) delete the local conductor transport (invalid without the same-Q unit argument), (iii) reuse the existing first ten lines and simplify only the equality receiver. After retaining the identical aggregation, the residual obligations are the nonzero premise n, the signed product equality and ring normalization. Merge the two simplifier contexts via simp_all including field; it iterates local hypotheses and goal instead of the sequential simp at n and goal then simp [*,field]. Preserve ring! for any residual goal. This is a tactic-level candidate, not a proven dependency retirement. The first possible replay obstruction is failure of simp_all to reproduce the original rewrite ordering / use of n; if it fails, capture the exact Lean diagnostic and revert, rather than counting line wrapping or adding compensating helpers.

## Actual checks and counts
Executed source checks in JS against directly fetched pinned blob: exact source hash, original 15 / candidate 14 lines, unchanged first ten lines, candidate maximum line width <=100 (99, original 100). Character counts excluding trailing newline: 1139 -> 1130 JS UTF-16 code units, non-whitespace 933 -> 928. No new helper/import/receiver edits proposed. These are literal candidate counts, not accepted native reduction. Local command -v lean and command -v lake returned no path. No native compilation, rh_scan/prune/reduce/auto/frontier, or new CI dispatched. Historical RUN109 46167991747 job API directly checked pick, run, record all completed success (3/3), not evidence of candidate success. Manager's original matched baseline 76144 lines, verified net subtraction ZERO. If candidate accepted without other changes, arithmetic projection 76143 lines only; not measured full candidate. No graph changes until equivalent theorem, constructor-inclusive closure, axioms and matched replay checked. No assertion of O(N) proof discovery.

## RESUME HERE
HANDOFF TO manager/integration: only if primary URT height assembly is rejected and manager authorizes this fallback, substitute this exact 14-line block into clean compact source, compile New.Rows.HeckeValueHeight and actual LiftVolumeHeight consumer with existing cache plan; record first diagnostic or successful equivalent-theorem/axiom/six-root audit and matched source count. If no authorization, no dispatch. If failure or no real net, retain original 15 lines and do not add another wrapper. A1–C3 OPEN, D/E conditional, complete human proof and ten-page target not achieved.
