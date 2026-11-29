/- RUN121 CORE replay candidate. 28 Nov 2026. Not compiled.
RUN118 actual run 46189661572: status blob 3994841cbd6768bed1b1191f3ffa90e9ca0a55c1;
compiler log blob 3b7f3ca3dbee45355c54614fdcd0c7d4c8fa4392
All FOUR core axiom probes reported only propext, Classical.choice, Quot.sound.
The optional monotonicity alone had sorryAx: doc comment before open ENNReal in
caused parser error; congrArg Subtype.val inferred the wrong subtype for e.
No core compiler errors reported, but whole file failed; no accepted graph.
Dynamic search: after RUN118 full/cut repair, core route has zero reported
mathematical diagnostics; optional monotonicity is independent and not used
by any of four core bodies. Backtrack from optional route, archive intact
at RUN118 blob 51f0c37e988c1a053ab19d920a4a14edbce19841.
Optional repair if needed later: place open before doc comment, and use
congrArg (fun t : Ω' => t.1) e with explicit target subtype. Not tested.
Core four declarations byte-identical to RUN118; only optional declaration,
its axiom guard entry and print removed. Preserve original three complete
statement comparisons, three direct-edge guards, four axiom probes.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
9740bf583d9b0ea854700851f76b41035b6c0d4b; ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e. Five URT checkpoints consulted.
Peer latest 8df02214817ba39fe3f9f31e97311ba68792cd8f Bessel collision,
afb7c6046928e41c832b9f1c9266812f9dd Landau density, unrelated to this replay.
Retain RUN109 and RUN111 terminal graphs; not a global cut.
RESUME HERE: replay the four core declarations and five-root graph on
authenticated cache; inspect actual guard, all four axioms and masks,
then transport to the actual B caller only after local acceptance.
HANDOFF integration / Landau / audit.
-/

import New.Filling.Moments
import Lean

/- RUN118 diagnostic repair, 28 Nov 2026. Actual failure 46183811105,
state branch compute/rh-compact-b3-raw-to-fits-20261128/outputs/run92/Run110RawToFits.log
SHA256 528a925840cb8e1ab11d3c5653f74057947c03e24c7a019b3f7b33de2edd0243.
Original RUN110 blob f8da848413720dd90c85d62f0af07dfdcc075040; Moments ec2cb964ede0d5eeae41a077dc6dbfface9c0444; CrudeEnergy da67bf862a4c5e72ab6a81a7dfb462545cd8833f.
Raw theorem reported only the three standard axioms but whole-file compilation
failed. No new graph or accepted native replacement. Actual energy theorem
in CrudeEnergy explicitly concludes amplitudeSum (sigma := .full).
RUN110 accidentally selected Side.cut in the wrapper statement, then grewrite
failed both there and in the positive-type caller. Remove ONLY that local
instance, retain cut instance for raw link-energy lemma. The separate monotonicity
proof used an unqualified name unknown outside ENNReal; open ENNReal in that
declaration, matching CrudeEnergy's successful use of the same injection lemma.
Dynamic branch choice: raw arithmetic re-derivation is unnecessary given the
raw axiom diagnostic; local instance correction resolves both dependent
contexts with one edit. Optional monotonicity branch remains separate and does
not feed Fits; if it alone fails, backtrack to core four-declaration replay.
Source comparisons executed in connector JS: 3 original headers identical
after renaming, raw body and complete two downstream callers unchanged.
No Lean execution here; exact statement and dependency guards retained.
Mission and latest spine/ledger plus five URT checkpoints reviewed, RUN109
and accepted RUN111 preserved; no claim of O(N) proof discovery.
RESUME HERE: inspect RUN118 native log for the repaired full/cut interface;
if successful inspect all five axiom probes and six-root graph; otherwise
repair first actual diagnostic. No dependency retirement yet.
HANDOFF integration / Landau / audit.
-/

/-!
# RUN110 — actual B3 raw-to-Fits caller transport
28 November 2026. PREPARED; no native replay. Compact source lsernau/grh-lean
@72fead102f663d5c7a407964a13dc0cf9d977207, Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 506b7eff35b209c869626443c054e635c799a3d9,
ledger e517e448ae42f472c3aded1033299db1d18fba82 and five URT checkpoints inspected.
Peer e9ff0d5f (scalar two-stage native audit), 0bcb9830 (gauge repair),
4a50baee (C index), 70309b13 (Bessel trace rank-one) do not duplicate this transport.
Baseline run 46167991747: actual jobs success and terminal audit blob
d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges,
zero missing, three standard axioms, no sorryAx or unsafe/partial nodes.
No new dependency deletion.

## Dynamic search, exact source and changed obligations
RUN109 f96b2a4b isolated the raw link-energy supplier and derived the human
weighted bound from it. Its candidate 4e4a09fe3794841fb3e53329253e23c2cd947b7a was not replayed.
First consider local-good restrictions: the same raw bound suffices for
every subset of the native fixingSet with the SAME labels and SAME link
set, because its summands are squared ENNReal norms. The injection
(c,c',s,Λ) -> (c,c',s,Λ) proves monotonicity without convergence or
new arithmetic assumptions. It does NOT permit restriction of the
rational-term set T inside amplitudeSum: cancellation can make that
monotonicity false (two scalar amplitudes 1 and -1). Keep T fixed.
This removes the need to re-prove the analytic block/cutoff step for
each locally good subset. The monotonicity certificate below is new.

Next consider going directly from RUN109 aggregate inequality to Fits.
It requires formalizing the finite label-tensor induction and exact
normalized crude conversion; not done. Resistance is high because
both the weighted aggregate and the actual caller must be elaborated.
Backtrack to the original max-mass induction, replacing its sole sharp
energy supplier by the raw supplier + original crude conversion. It is
a lower-cost original-type bridge, independent of weighted recurrence
replay. This is an intermediate integration candidate, not a claim
that the shorter human weighted argument is already kernel checked.

The raw proof after simp_rw [linkEnergy,...] is byte-identical to the
pinned source, with the previous RUN109 size context retained (including
hy for now, even though only the crude conversion explicitly uses hy).
The original energy wrapper now ends with a call to the raw lemma.
Moments.sum_le_of_positive_type and Fits.exists_translate_finrank_comap_le
retain their entire original statements and bodies except the renamed
declaration and the one supplier substitution each. Exact round-trip
source comparison succeeded for both; raw tail comparison succeeded.
No generic alternate theorem is silently substituted. Context merge
only on SAME S, Sg, D, Side.cut, admissibility and link cutoff; full
mask uses the empty link set, not an unconstrained all-link estimate.
Actual Fits caller is line 333 with A=empty. Reuse the named trace,
complement-energy, finite Fourier and native arithmetic suppliers.
No proof-body retirement until complete caller and terminal audit.
The original sharp-energy bound has not been removed from global graph.

RESUME HERE: in authenticated warm Moments workspace compile this one
module, inspect first diagnostic if any, exact-type and direct supplier
guards; then constructor-inclusive audit of the actual Fits replacement
and terminal transport. If accepted, integrate RUN109 weighted human
recurrence separately only if it actually shortens the proof. Do not
duplicate cold builds or modify protected workflows. HANDOFF integration /
Landau / audit. Native Lean/lake absent locally, no rh_scan/prune/reduce/
auto/frontier execution or new axiom receipt. All original obligations retained.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Module Classical Complex EuclideanSpace Finset Fint Fintype InnerProductSpace Matrix
  MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling
section Raw
attribute [local instance high] Side.cut

variable {E} [Field E] [CMType E]

/-- Source extraction candidate: raw cut link-energy only. -/
lemma raw_linkEnergy_fixingSet_run110 [WeilData E] {𝔰} {S : Filling E 𝔰}
    [S.IsAdmissible] Sg D :
  linkEnergy (S := S) (Set.univ ∩ {γ | S.termDisc γ ≠ 0}) (fixingSet Sg D)
    {_Λ | Sg ≠ univ} ≤
    ENNReal.ofReal (((1 + (S.b ^ 4)⁻¹) * (S.b ^ (6 * 𝔰.k))⁻¹ ^ #Sg *
      S.mainEnergy) * S.unipCovolume ^ 2) := S.of_size_bounds (by
  intros
  set y : ℝ := (S.b ^ (6 * 𝔰.k))⁻¹ ^ #Sg
  obtain ⟨⟨x, u, e⟩, a, c⟩ := exists_nonneg_add_of_le S.thousand_le_b, S.ϱ_le_k,
    S.card_chosenPlaces 0 ▸ Sg.card_le_univ
  have hy : S.tailScale ^ 20 * S.besselEnergy ≤ y * S.mainEnergy := by
    grw [← IsAdmissible.besselEnergy_le]; simp [y, field]; grw [c, pow_mul _ 4 6,
      tailScale_pow_four]; ring_nf; rfl; bound
  simp_rw [linkEnergy, Set.univ_inter, ← ENNReal.tsum_prod]
  refine (tsum_subtype_support _).ge.trans (ENNReal.summable.tsum_le_of_sum_le fun F ↦ ?_)
  choose t σ n ht L H H' using fun j : F ↦ S.exists_hasSum_cosetAmplitude (j.1.2 ∘ sq_eq_zero_iff.2
    ∘ enorm_eq_zero.2) fun _ ⟨k, r, f⟩ l e ↦ j.1.1.2.2.1.2.2.elim j.1.1.2.2.2.2 fun ⟨w, z⟩ ↦ z l (by
    erw [← r, leadingMinor, submatrix_submatrix, ← map_splitGram_latMiddle (reduceAt _),
      ← Matrix.map_mul, submatrix_map,
      ← RingHom.map_det, Subtype.ext (((Ô E).subtype.map_det _).trans _), map_zero]
    erw [RingHom.mapMatrix_apply, ← submatrix_map, Matrix.map_mul, map_splitGram_latMiddle,
      ← submatrix_submatrix, ← frameGram, congr(frameGram _ ($f).1.1), frameGram_termPosition,
      submatrix_map, ← RingHom.map_det]; simpa)
  simp (disch := bound) only [← ofReal_norm, ← ENNReal.ofReal_pow, ← F.sum_coe_sort,
    ← ENNReal.ofReal_sum_of_nonneg]; gcongr; cases' hk : 𝔰.k with k; omega
  let r := (∏ v, √𝔰.openCellConst * ∏ a : Fin 𝔰.n,
    S.frameScaleSq v a ^ (k + 2 * a.rev)) / Fintype.card S.BesselCoord
  have c0 := 𝔰.openCellConst_pos; choose τ hτ using (Real.range_exp.ge <| S.frameScaleSq_pos · ·)
  refine le_of_tendsto_of_frequently (tendsto_finsetSum _ fun j _ ↦ (H j).norm.pow 2)
    (Filter.frequently_atTop.2 fun A ↦ let T₀ := A.biUnion univ.image ∪ univ.image t
    ⟨univ.map (.arrowCongrRight (.subtype (· ∈ T₀))), fun p h ↦ mem_map.2 ⟨(⟨p ·, by grind⟩),
    by simp, rfl⟩, le_of_mul_le_mul_left (a := r ^ 2) ?_ (by simp [r, ← hτ]; positivity)⟩)
  apply le_of_tendsto_of_frequently ((tendsto_finsetSum _ fun j _ ↦ (tendsto_finsetSum _ fun p _ ↦
    H' j p).norm.pow 2).const_mul _) ((S.exists_places_integralOff T₀).mp (.mono _ _)); rotate_right
  rintro T (o : ∀ i j, _ ∧ _) ⟨_, h₀, g, hT⟩; obtain ⟨P, G, hG⟩ := S.exists_isFillingLevel T
  obtain ⟨Y, hm, K⟩ := hG.exists_finite_sieveSystem Sg D
  apply ((Filter.Eventually.all fun i ↦ hG.sum_blocks_le_topKernel hT (j := {j // t j = t i}) _ (ht
    · |>.1) (fun j ↦ (ht j).2.1.trans congr($(j.2))) (ht i).2.2.1 (fun j ↦ hm (n j) (by simp [ht]))
    (o i · |>.1) ⟨i, rfl⟩ («π» := .cut) _ _ (o i · |>.2)
    ).exists_mem_basis_of_smallSets Metric.nhds_basis_closedBall).elim
  rintro ε ⟨p, M⟩; let V := IsUltrametricDist.closedBall_openAddSubgroup (LocProd T) p
  apply ((mul_le_mul_of_nonneg_left (S.sieve T h₀ g.1 (K V (isCompact_closedBall ..))
    le_sup_right) _).trans _).trans'
  · rw [mul_sum, ← sum_fiberwise_of_maps_to fun i ↦ mem_image_of_mem t, re_sum, mul_sum]
    use sum_le_sum (forall_mem_image.2 fun i _ ↦ by
      simpa only [← sum_subtype_eq_sum_filter, ht, subtype_univ, Subtype.prop (p := (t · = _)),
        sum_map, Nat.not_succ_le_self] using! M i ⟨V.2, isCompact_closedBall .., zero_mem V⟩)
  · unfold packetConst siegelConst; positivity
  · obtain D := ‹0 ≤ S.mainEnergy›, S.besselDegree_pos, volÔ_ne_zero (E := E)
    simp [prod_range]
    grw [← besselDegree, prod_comm, IsAdmissible.packetConst_mul_mass_le, ← sq_sqrt c0.le,
      (?_ : (1 + _) ^ _ ≤ 1 + S.b⁻¹ ^ 9), ← c]
    simp only [y, frameScaleProd, hk, pow_add, prod_mul_distrib, prod_pow, fieldLe, ← e, inv_pow,
      ← hτ, card_univ, prod_const, Fin.val_rev, Nat.succ_sub_succ, pow_mul]
    clear * - u D; rw [← sub_nonneg]; ring_nf; positivity
    grw [add_comm, add_one_le_exp, ← Real.exp_nat_mul, S.f_le_b, Real.exp_bound' _ _ one_pos] <;>
      simp [field] <;> bound
  intro i j l e; ext <;> simp only [ht, by simpa [ht] using e]; swap
  · -- the correlation integrals of the product vector are the products of the local ones
    intro i j; ext
    rw [Finset.prod_congr rfl fun v _ ↦
      (S.besselSys v).band_limits.2 _ ((ht j).1.ratToInf_mem_unitriangularOn v) _ _ ?_ ?_]
    simp_rw [normCorrelation, gram_apply, inner_smul_left_eq_smul, inner_smul_right_eq_smul,
      real_smul]
    simp only [inner, besselFn, besselCorrelation, Pi.mul_apply, Pi.inv_apply, star_def,
      prod_univ_sum, ratToInf_weylElem_mul, prod_mul_distrib, ← map_prod, sum_prod_type,
      ← integral_fintype_prod_volume_eq_prod, ← ofReal_prod]; rfl'
    repeat simp [ht, frameScaleSq, padTuple, unitOrOne, j.2]
  · intro i p
    simp [frameScaleSq.eq_1 S _ 𝔰.ϱ, div_pow, div_mul_eq_mul_div, div_sub_one, -one_div, hk,
      mul_add, unitOrOne, ↓Fin.prod_univ_castSucc, mul_pow, abs_of_pos, pow_add, Fin.rev_castSucc,
      padTuple, prod_pow, prod_range, (S.frameScaleSq_pos ..).ne', Level.headDensity,
      P.md_evalPlaces_rpow_half (h₀ _ (p _).2), @prod_comm (Fin 𝔰.ϱ), prod_eq_zero_iff, field]
    simp [sqrt_eq_rpow, rpow_pow_comm, finsetProd_rpow, ((ht i).2.2.1 _).le, prod_nonneg]
  simp [↓Filter.eventually_all, eventually_isIntegralOff, -Filter.eventually_atTop])

end Raw

section Caller
variable {E} [Field E] [CMType E] {𝔰} {S : Filling E 𝔰} [ok :
  S.IsAdmissible] {V} [NormedAddCommGroup V] [InnerProductSpace ℂ V]


section
lemma energy_fixingSet_le_run110 [WeilData E] {𝔰} {S : Filling E 𝔰} [S.IsAdmissible] Sg D :
  energy (S.amplitudeSum .univ) (fixingSet Sg D) ≤ (1 - (S.b ^ 4)⁻¹) *
  ((1 + 9 / S.b ^ 4) * S.mainEnergy * (S.b ^ (6 * 𝔰.k))⁻¹ ^ #Sg) := S.of_size_bounds (by
  intros; set y : ℝ := _ ^ #Sg
  obtain ⟨⟨x, u, e⟩, a, c⟩ := exists_nonneg_add_of_le S.thousand_le_b, S.ϱ_le_k,
    S.card_chosenPlaces 0 ▸ Sg.card_le_univ
  have hy : S.tailScale ^ 20 * S.besselEnergy ≤ y * S.mainEnergy := by
    grw [← IsAdmissible.besselEnergy_le]; simp [y, field]; grw [c, pow_mul _ 4 6,
      tailScale_pow_four]; ring_nf; rfl; bound
  grw [energy_le_of_linkEnergy_le _ (by tauto) (by tauto) (by simp) (fun s k ↦ ⟨Sg.image
    fun w ↦ (⟨0, w⟩, (D w).1), (prod_image (by simp)).ge, forall_mem_image.2 (⟨_, k.1 · ·⟩)⟩)
    (w := (1 + (S.b ^ 4)⁻¹) * y * S.mainEnergy) _ (by grw [← hy, ← ‹2 ≤ S.tailScale›]; bound)
    {_Λ | Sg ≠ univ} (by
    simp; intro; grw [← le_levelPrime, pow_mul _ 4 3, tailScale_pow_four]; simp [y, field,
      S.card_chosenPlaces, *]
    ring_nf; gcongr; lia), ← e, ← sub_nonneg]; field_simp; ring_nf; any_goals positivity
  simpa only [y] using (raw_linkEnergy_fixingSet_run110 (S := S) Sg D))
end

lemma sum_le_of_positive_type_run110 [WeilData E] {Θ : _ → ℝ} (h0 : ∀ s, 0 ≤ Θ s) (u : _ → V) (hu :
  ∀ a b, ⟪u a, u b⟫_ℂ = Θ (a⁻¹ * b)) A (D : ∀ _, _) (hB : ∀ Ω, ∑ s with s ∈ Ω, Θ s ≤ energy
  (S.amplitudeSum .univ) Ω) (hA : ∀ s, Θ s ≠ 0 → ∀ w ∈ A, s ∈ S.vectorFixer (i := 0) w (D w)) :
  ∑ s, Θ s ≤ (1 + 9 / S.b ^ 4) * S.mainEnergy * (S.b ^ (6 * 𝔰.k))⁻¹ ^ #A := by
  induction' A using WellFoundedGT.induction with A ih generalizing V Θ D
  obtain ⟨hq, q, _⟩ := S.levelPrime_le 0, S.le_levelPrime 0, S.thousand_le_b, univ.sum_nonneg' h0,
    S.ϱ_le_k; by_contra! hK
  apply hK.not_ge
    (le_of_mul_le_mul_left (.trans _ (energy_fixingSet_le_run110 A D)) (by bound [@one_lt_pow₀ ℝ]))
  grw [← hB, one_sub_mul, sub_le_comm, ← sum_sdiff_eq_sub (by simp), ← sum_filter_ne_zero]
  obtain hw | ⟨w, hw⟩ := em' (Exists (· ∉ A))
  · rw [Finset.sum_eq_zero (by simp; grind [fixingSet])]; bound
  choose! L hL using fun s (e : s ∉ S.fixingSet A D) h ↦ by simpa using (e ⟨hA s h, .inr ⟨w, ·⟩⟩)
  grw [← Finset.sum_fiberwise _ L, sum_le_card_nsmul _ _ (3 * univ.sum Θ / S.b ^ 10)
    fun l _ ↦ let F b := frameImage (cond b (S.latMiddle (ResField w.1)).splitGram 1) *
      inclMatrix (ResField w.1) (Fin.castLE l.is_le)
    (le_div_iff₀' (by bound)).2 (.trans ?_ ((card_mul_sum_det_le (.mk' (· 0 w) (by simp)) F h0 hu
    (univ.sum Θ / S.b ^ (6 * 𝔰.k)) (by bound) fun b v hv ↦ by
    grw [sum_filter, ih _ (ssubset_insert hw) _ (fun a ↦
      basisFun _ ℂ (cond b invTransposeGL 1 (a 0 w) • F b *ᵥ v) ⊗ₜ[ℂ] u a) _
      (Function.update D w ⟨b, _, (map_ne_zero_iff _ (inclMatrix_mulVecLin_injective (Fin.castLEEmb
      l.is_le) _)).2 hv⟩) (.trans (by gcongr; bound) <| hB ·), ← hK] <;> simp
      [*, apply_ite ofReal, ite_nonneg, pow_succ, field, inner, smul_smul, ← eq_inv_smul_iff]
    · exact fun s h _ ↦ ⟨by cases b <;> simp [vectorFixer] <;> (repeat erw [mul_smul]) <;>
        simpa [F, ← mul_inclMatrix, ← mulVec_mulVec, inv_smul_eq_iff] using! h.symm, by grind⟩
    tauto).trans ?_))]
  · simp [field]; grw [← le_self_pow₀, ← k_le_b, ← S.ϱ_le_k] <;> push_cast <;> nlinarith
  · gcongr <;> simp [*, sum_nonneg', subset_iff, F, transpose_splitGram, mul_inclMatrix,
      ← inclMatrix.eq_1, card_eq_nat_card, ↓card_resField_eq_levelPrime]; bound
  grw [mul_div_left_comm, div_le_one_of_le₀]; linarith
  grw [← sq_le_sq₀, mul_pow, sq_sqrt, card_eq_nat_card, card_resField_eq_levelPrime, hq, hq]
  simp [← pow_mul, ← pow_add]; repeat bound [l.2]

lemma Fits.exists_translate_finrank_comap_le_run110 [WeilData E] {g c} [Module.Finite ℂ V] {ρ :
  Representation ℂ _ V} (hρ : ∀ s x y, ⟪ρ s x, ρ s y⟫_ℂ = ⟪x, y⟫_ℂ) {Q :
  EuclideanSpace ℂ (_ × _) →ₗ[ℂ] V} (hQ : ∀ s x y, ⟪ρ s (Q (.single y 1)), Q (.single x 1)⟫_ℂ =
  ofReal c * S.amplitudeSum .univ x.1 s y.1 (x.2, y.2)) (hg : ∀ i, IsCentralProj (g i)) (hb : ∀ i,
  ((1 - g i).coeff 1).re ≤ (S.b ^ 8)⁻¹ / 2) (hc : 0 < c) (hD : finrank ℂ (ρ.asAlgebraHom
  (piTensorElem g)).range ≤ Nat.card S.GRes * S.besselDegree * mass E 𝔰.r) : IsSpread
  ((ρ.asAlgebraHom (piTensorElem g)).rangeRestrict ∘ₗ ρ · ∘ₗ Q) (19 / 2 * (S.b ^ 4)⁻¹) := by
  set R := ρ.asAlgebraHom (piTensorElem g); intro F φ; apply S.of_size_bounds; intros
  obtain ⟨⟨t, ht⟩, G, B, o⟩ := (isSquare_iff.2 (mul_pos hc S.unipCovolume_pos).le).inv,
    IsCentralProj.piTensorElem hg, S.amplitudeSum_split .univ (S.ratMiddle E).besselSᶜ,
    (hg · |>.one_sub); let P := t • Q
  have hu a b x y : ⟪ρ b (P (.single y 1)), ρ a (P (.single x 1))⟫_ℂ =
      S.amplitudeSum .univ x.1 (a⁻¹ * b) y.1 (x.2, y.2) / S.unipCovolume := hρ a⁻¹ .. ▸ by
    simp [← End.mul_apply, ← map_mul, P, ← mul_assoc, ← ofReal_mul, ← ht, hQ, field, hc.ne']
  have pr {z} (hz : IsCentralProj z) y : ⟪_, _⟫_ℂ = _ :=
    (hz.self_adjoint ρ 1 (innerₛₗ ℂ) hρ y _).trans congr(⟪y, $(hz.1.map ρ.asAlgebraHom) y⟫_ℂ)
  have hb' i := add_le_add (S.re_trace_besselS_le (o i) (hb i)) ((sum_norm_amplitudeSum_le i
    (o i)).trans' (sum_le_sum fun a _ ↦ (PiLp.norm_apply_le _ a).trans' (re_le_norm _)))
  refine (exists_le_of_sum_le univ_nonempty (g := fun _ ↦ S.columnDim / 2 * (1 + 9 * (S.b ^ 4)⁻¹ +
    φ)) ((sum_le_sum fun s _ ↦ finrank_sub_le_re_inner_dyadSum (stdOrthonormalBasis ..) (ρ s ∘ₗ P)
    (ρ.asAlgebraHom (1 - piTensorElem g)) (F.comap (R.rangeRestrict ∘ₗ ρ s ∘ₗ Q)) (F.map
    R.range.subtype) (Eq.trans_le ?_ (S.sum_norm_amplitudeSum_le 0 (.one_sub ⟨.zero, by simp⟩)))
    fun _ ↦ (⟨_, F.smul_mem t ·, by simp [P, R]⟩)).trans ?_)).imp fun s h ↦ ?_
  · congr! 2; ext; rw [← basisFun_inner]
    simp [inner_sub_right, LinearMap.adjoint_inner_right, inner_single_left, hu,
      amplitudeSum_besselS_one, ite_div, add_div, B, apply_ite, S.unipCovolume_pos.ne',
      Finsupp.single_apply, MonoidAlgebra.one_def]; grind
  · grw [← re_sum, ← sum_inner, re_le_norm, norm_inner_le_norm, ← sq_le_sq₀, mul_pow,
      @norm_sq_eq_re_inner ℂ, inner_sum_sum_eq_card_mul (energy (S.amplitudeSum .univ) {·}) ?H]
    simp [@norm_sq_eq_re_inner ℂ, ↓inner_dyadSum, apply_ite, ← Submodule.coe_inner, mul_pow,
      ← show φ *
      _ = _ from div_mul_cancel_of_imp (mod_cast by bound [F.finrank_le]), orthonormal_iff_ite.1]
    grw [sum_le_of_positive_type_run110 (fun _ ↦ by unfold energy; positivity) _ ?H ∅ (fun _ ↦
      ⟨⊤, 1, by simp⟩) _ nofun, hD, ← four_mul_le_sq_add]
    simp [mainEnergy]; field_simp [mass_pos, besselDegree_pos, ne_of_gt]; any_goals positivity
    repeat norm_num [energy, sum_filter, norm_sq_eq, sum_prod_type, sum_div, hu, div_pow,
      @sum_comm S.Classes _ S.BesselCoord, @sum_comm S.GRes]
  have k := univ.sum_nonneg' fun y ↦ pr (.piTensorElem o) (P (.single y 1)) ▸ inner_self_nonneg
  simp [add_div, show piTensorElem (1 - g ·) = ∑ i,
    piTensorElem (Pi.mulSingle i (1 - g i)) - (1 - piTensorElem g) by
    ext; simp [← map_one piTensorElem, -map_one]; ring, ↓@norm_sq_eq_re_inner ℂ, ↓hρ, columnDim,
    ↓pr G.one_sub, mul_add, mul_sum, @sum_comm (_ × _), asAlgebraHom_piTensorElem_mulSingle, B, (by
    simpa using congr(ρ.asAlgebraHom $(G.2.commute (.single s 1)) ·).symm),
    asAlgebraHom_eq_sum (ρ.comp _), by simpa using (hu · 1)] at *
  linarith

end Caller
end Filling

open Lean in
run_cmd do
  for (a,b) in #[ (``Filling.energy_fixingSet_le,``Filling.energy_fixingSet_le_run110),
      (``Filling.sum_le_of_positive_type,``Filling.sum_le_of_positive_type_run110),
      (``Filling.Fits.exists_translate_finrank_comap_le,``Filling.Fits.exists_translate_finrank_comap_le_run110)] do
    let A ← getConstInfo a
    let B ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq A.type B.type
    unless same && A.levelParams == B.levelParams do
      throwError "RUN110 changed complete original statement {a}"
  for (n,need,avoid) in #[
    (``Filling.energy_fixingSet_le_run110,``Filling.raw_linkEnergy_fixingSet_run110,``Filling.energy_fixingSet_le),
    (``Filling.sum_le_of_positive_type_run110,``Filling.energy_fixingSet_le_run110,``Filling.sum_le_of_positive_type),
    (``Filling.Fits.exists_translate_finrank_comap_le_run110,``Filling.sum_le_of_positive_type_run110,``Filling.Fits.exists_translate_finrank_comap_le)] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) | throwError "missing body {n}"
    let ds := v.getUsedConstants
    unless ds.contains need && !ds.contains avoid do
      throwError "RUN110 direct supplier guard {n}"
  for n in #[``Filling.raw_linkEnergy_fixingSet_run110,
    ``Filling.energy_fixingSet_le_run110,``Filling.sum_le_of_positive_type_run110,
    ``Filling.Fits.exists_translate_finrank_comap_le_run110] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN110 unexpected axiom {n}"
  logInfo "RUN110_B3_FITS_GUARDS_OK"

#print axioms Filling.raw_linkEnergy_fixingSet_run110
#print axioms Filling.energy_fixingSet_le_run110
#print axioms Filling.sum_le_of_positive_type_run110
#print axioms Filling.Fits.exists_translate_finrank_comap_le_run110
