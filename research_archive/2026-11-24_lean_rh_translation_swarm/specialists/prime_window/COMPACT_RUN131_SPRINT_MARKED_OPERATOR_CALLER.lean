import New.Columns.TwistedHeckeType
import Run126Caller
import Lean

/-!
RUN131 A1 sprint — 29 November 2026, downstream caller intake, PREPARED ONLY.
Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Pinned New/Columns/TwistedHeckeType.lean blob ccae44b8b21d1bface80bc3c8b10370a48c8ea48, original
Columns.hasType_markOperator lines 146 onward; parent COMPACT_RUN126_ACTUAL_HECKE_CALLER.lean
blob 0cb5d90fad3fce1ac86e3eb8c92ccffb85b61575, RUN130 replay continuation commit
258074f01f9733a00e4a0ebd8891786450b0fb6d. Read live mission, ledger, spine,
manager board and five URT checkpoints. Frozen RUN109 actual status
b79fa2f7645c9a43ba4568bea712d13dbb1a847c PASS; shared nested RUN132
46271124743 persisted status 1298b0b10fc93f049adf76735464c8d6aecb285a
ERROR/rc1, not a Hecke acceptance. Current spine 1cf60df7786e96edd19e06a5081897de24908a91
reports typed-binder continuation pending. No shared dispatch by this lane.

Exact source-level bridge, conditional on parent native acceptance: the only
mathematical theorem substitution in the copied actual downstream caller is
T.hasType_twisted_hecke -> T.run126_hasType_twisted_hecke. The parent
certificate requires complete type and universe equality. The consumer keeps
the same T, p, prime/place instances, marked set and l, hW, hp, e, t, hS,
hc, hA, HeckeSizes, s and actual column module; no re-choice of local data.
All congruence, double-coset, free-level equivalence, intertwining and
integrality arguments remain. Original bound (z+x*s+y)*dim(Column) unchanged.
This is a stage for the actual consumer, NOT an alternative index lemma.
The canonical spine paragraph on the index witness may use the weaker exact
consumed budget: d_i=a on good, a*p^m on bad, det W=a^D0*p^(m*l);
do not claim the stronger exponent in this native candidate. With w^2=p,
the same composite budget sV+A0D0+ml follows from the two depth factors
and l<=kappa D0. All marked-frame, projector, excess count and depth
suppliers stay OPEN. D1/E1 analytic criterion unchanged.

Executed source checks via connector: exact pinned blobs; each of six
context anchors unique; original theorem and old call anchors unique,
new names absent; after reversing two substitutions, theorem source
byte-for-byte identical; parent declaration and guard marker present.
No Lean process, native engine, or dependency graph executed here.
Standalone import/attribute/elaboration compatibility still requires replay.
No O(N) general proof-search or dependency deletion claim.

Adaptive route: RUN130 removed stale pin obstruction; next actual
consumer has exactly one direct replacement site. Reuse same theorem
type and caller context rather than construct new Smith or index variants.
Defer replay until parent guard PASS and manager authorization; leave
existing shared nested task alone.

RESUME HERE: integration first execute RUN130 authorized replay. If all
parent guards and return code pass, stage this file as Run131MarkedCaller.lean
in the same authenticated workspace (Run126Caller.olean on LEAN_PATH).
Compile under existing bounded runner, require RUN131_MARKED_CALLER_GUARDS_OK,
actual axiom output, original complete type/levels and direct value edges.
Then audit transitive constructor-inclusive reachability at actual terminal;
the old theorem may still be reached via other callers. No automatic retirement.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

seal Finset.univ Finset.sum Finset.prod

open Ideal IsSplitLevel QuadField Matrix NumberField Parameters Real Ideal.Quotient Data Finset
  Space

seal liftKernel Kernel.lift SmoothForm

open GeneralLinearGroup Function TwistingData Gf ComplexConjugate WithZero Fintype

attribute [local simp] mul_assoc QuotientGroup.eq atPlace_atSplit_of_ne mul_sum mul_mem_cancel_right

attribute [-simp] MonoidHom.coe_range

lemma Columns.run131_hasType_markOperator {P p} {D : Data P} [Fact p.Prime] [PadicPlace p] {Λ l N W ℓ x y z
  Q} [NeZero N] (L : D.IsMarked Λ) (a : l ∈ Λ) (hW : W = (l.valuation D.E).valuationSubring)
  (T : TwistingData N W embValRing) (hp : ¬IsUnit (T.p : embValRing)) (e : T.p = p) (t : _ ≃ Subtype
  Q) (hS : ∀ σ, Q σ ↔ σ ∈ D.tops ∧ (inducedPlace σ = l ∨ inducedPlace σ = star l)) (hc : ∀ s x,
  T.ι s x = ite (T.isEven s) (Φ (t s).1) ((Φ (t s)).comp conj) x) (hA : markExponent l = D.a * #{s
  | T.isEven s}) (big : HeckeSizes T.P T.o₀ N D.k D.a (D.ceilLogM p) ℓ x y z) s : HasType ↑T.p
  D.integralColumns s (L.markOperator ⟨l, a⟩) ((z + x * s + y) * Module.finrank ℂ D.Column) := by
  have q : D.X 0 ≃ Fin D.k := equivFinOfCardEq (by simp [↓card_X, n])
  let P := parahoric W (twoBlock D.k (D.ceilLogM p))
  let ϖ : D.Eˣ := .mk0 p NeZero.out
  let d := diagGL (if q · < D.ceilLogM p then ϖ else 1)
  let jw := (GeneralLinearGroup.map W.subtype).comp (reindexGL q.symm).toMonoidHom
  let j v := GeneralLinearGroup.map (n := D.X 0) (algebraMap D.E (@LocField D.E _ _ v))
  have hM {v x} : j v x ∈ Kw .. ↔ x ∈ intGL _ (v.valuation D.E).valuationSubring.1 := by
    simp [mem_intGL, ← v_algebraMap_eq_valuation, -coe_units_inv]; rfl
  obtain ⟨rfl, _, ⟨ρ, hρ, hρ'⟩, hl, hv, hpl, hl', ⟨⟩⟩ := hW, T.finite_residueField,
    exists_reps_integralAbove (K := D.columnLevel 0) p, L.star_ne a,
    L.maxCompactAt_le_columnLevel a, L.p_mem a, L.valuation_p a, id big
  have hP {β} : j l (d⁻¹ * jw β * d) ∈ Kw .. ↔ β ∈ P := by
    have H β : (∀ i j, l.valuation _ ((d⁻¹ * jw β * d) i j) ≤ 1) ↔ β ∈ P := q.forall₂_congr q (by
      intros; dsimp [twoBlock]
      split_ifs <;> simp [*, d, jw, ← map_inv, field, ϖ, ↓OrderDual.toDual_lt_toDual,
        -WithZero.inv_exp, ← WithZero.exp_add, ← lt_mul_exp_iff_le, ↓Valuation.mem_maximalIdeal_iff]
          <;> first
        | use (β _ _).2.trans_lt (by trivial)
        | use (mul_le_one' (β _ _).2 (by trivial)).trans_lt (by trivial))
    erw [hM, mem_intGL, conj_inv, H, H β⁻¹]; simp
  choose ψ hψ using fun {τ b} (h : ite (τ ∈ D.tops) D.a 0 = b) ↦ schur_one_row_eq_symPowMatrix (k :=
    D.κ τ) (a := b) q.symm (by simp [↓card_X, n]; omega) (by grind only [card_X, κ, n])
  have hj v γ : ((stdSpace ..).embFin γ).atPlace v =
    j v γ := congr(.map (_root_.evalAt v) $(stdSpace_embFin γ))
  have hw' {x} : _ ↔ x ∈ jw.range := hM.trans (reindex_equiv (reindexGL _)).2.1
  have hD : j l d ∈ basicDoubleCoset _ l (D.ceilLogM p) := by convert (diagGL_mem_basicDoubleCoset
    (ϖ := ϖ.map _) ((v_algebraMap_eq_valuation _).trans hl') (q.finsetCongr.symm
    (Iio ⟨D.ceilLogM p, by omega⟩))).1 <;> simp [Units.ext_iff, j, d, Fin.lt_def, apply_ite,
      Equiv.finsetCongr]
  obtain ⟨_, r1, hKw⟩ := ofFinite (_ ⧸ P), (hρ' · ·), fun k : D.columnLevel 0 ↦
    mem_Kf_iff.1 (IsLevel.le k.2)
  let δ x β := ((ρ x).atPlace l)⁻¹ * (j l (jw β) * j l d)
  choose o γ u G using fun b : _ × _ ⧸ P ↦
    exists_eq_map_mul_rep_mul _ _ hρ (ρ b.1 * atSplit hl (δ b.1 b.2.out))
  have H b := eq_mul_inv_of_mul_eq (eq_mul_inv_of_mul_eq (G b).symm)
  choose g hg using fun b ↦ (@hw' ((jw b.2.out * d)⁻¹ * γ b)).1 (by simp [← hj, δ, *])
  have hγ b := eq_mul_of_inv_mul_eq (hg b).symm
  let ε : D.Column ≃ₗ[ℂ] _ := freeLevelEquiv _ _ 1 D.classAut_columnLevel_eq_bot hρ
  let f := ε.symm.1.restrictScalars _ ∘ₗ ((Algebra.linearMap embValRing ℂ).compLeft _).compLeft _
  let c := embValRing.subtype
  have hε F y : (f F).1.1 _ = c ∘ F y := congrFun (ε.4 _) y
  choose m hm using fun b (τ : Subtype (¬Q ·)) ↦ (if h : ↑τ ∈ D.tops then ((@hM (placeOfEmb
    (weightEmbedding ιₚ τ)) (γ b)).1 (by simp [← hj, r1 _ _ (natCast_mem_placeOfEmb _), by simpa [*,
    inducedPlace] using τ.2, H, hKw, placeOfEmb_comp_star, star_involutive.eq_iff])).elim (⟨.map
    (.restrict ((Φ τ).comp conj) _ _ fun _ ↦ (isEquiv_placeOfEmb _).le_one_iff_le_one.2) ·, · ▸
    rfl⟩) else ⟨1, Matrix.ext (by simp [by simpa using hψ (ite_eq_right h) 0])⟩ : ∃ m : GL _ _,
    schur (fun () ↦ D.κ τ) (fun _ ↦ (γ b).1.1.map (Φ τ ∘ conj)) = schur _ fun _ ↦ m.1.map c)
  convert T.run126_hasType_twisted_hecke hp big f o g⁻¹ ((weylRep _ 0).toHomUnits ∘ m) (.trans
    (.piEquivPiSubtypeProd Q _) (.prodCongr (t.piCongr fun s ↦ (ψ (ite_eq_left ((hS _).1 (t
    s).2).1)).symm.trans (.piUnique _)).symm (.refl _))) ?_ (fun F ↦ eq_of_eq_on_class_reps hρ ?_) _
  refine le_antisymm (fun φ H ↦ ⟨fun c ↦ (⟨_, (weylGauge_le_one_iff _ (r1 c)).1
    (by simpa using H.2 _) ·⟩), ε.3 φ⟩) fun | _, ⟨F, rfl⟩ => ⟨by simp, fun g ↦ ?_⟩
  choose c γ k _ using exists_eq_map_mul_rep_mul _ _ hρ g
  simp [levelSpace_smoothFormRep_apply (f F).2, weylGauge_mul, -mul_assoc, ↓weylGauge_embFin,
    weylGauge_le_one_iff, mem_localLevel, *]; use (F c · |>.2)
  simp [finrank_levelSpace_smoothFormRep D.classAut_columnLevel_eq_bot]
  simp_intro b b' h
  use (eq_and_eq_one_of_doubleCoset_rep hρ ((map_eq_one_iff _ Fact.out).1 <|
    (D.classAut_columnLevel_eq_bot _).le ⟨⟨·, rfl⟩, ·⟩) (γ b * (γ b')⁻¹) ((mul_mem_cancel_right
    ((u b')⁻¹ * u b).2).1 (hv ((and_congr_left mem_Kf_iff_of_supportedOn).2 ⟨by
    simp [← mul_assoc, *, -H, -hg, -hM]
    simpa [mul_mem_cancel_left, hw', r1, hpl, (Units.ext (diagonal_transpose _) : invTransposeGL d =
      d⁻¹)] using! hM.2 ((invTransposeGL_mem_intGL _).2 (hM.1 (hP.2 h.2))), by simp +contextual [H,
    h]⟩)))).elim fun e f ↦ Prod.ext e (Quotient.out_equiv_out.1 (QuotientGroup.leftRel_apply.2 (hP.1
    (hw'.2 ⟨g b * (g b')⁻¹, by simp [hg, mul_inv_eq_one.1 f]⟩))))
  ext x; dsimp [IsMarked.markOperator]; erw [(heckeFun_eq_sum_pullback (J :=
    P) _ ((mem_sphericalAt_iff hl).1 (levelSpace_anti hv (f
    F).2)) univ (δ x) (fun z h ↦ ?_) (by simp [δ, ← hP]) _).2] <;> simp [δ, *, -hM, -map_mul]
  congr with b; erw [G (x, b)]
  simp [levelSpace_smoothFormRep_apply (f F).2, stdSpace_weightRep_apply, weylRep, lastEntry,
    mulVec, dotProduct, ← mul_assoc, hε]
  congr! 2; rw [pow_mul', ← prod_const, prod_filter, ← prod_pow, schur_apply_eq_prod .refl,
    schur_apply_eq_prod .refl, ← prod_subtype_mul_prod_subtype Q, ← t.prod_comp, ← mul_rotate',
    diagonal_pow_depth, map_prod]
  simp_rw [letterRep_apply, ← kroneckerPi_mul, ← map_mul, ← prod_mul_distrib, kroneckerPi, of_apply,
    map_prod]
  refine congr((∏ τ, $((hm ..).trans (schur_map .refl ..)) _ _) * ∏ s, $((hψ ..).trans
    (congrFun₂ ((congrArg _ ?_).trans (symPowMatrix_map c _)) ..))); clear * - hc hγ e
  have := NeZero.ne p
  cases _ : T.isEven s <;> ext <;> (try apply congr(p * Φ _ ($(@id ((γ _).1⁻¹.1 =
    _) (U.inv_val_eq_conjTranspose _)) _ _)).symm.trans) <;> simp [*, letterMatrix, deepIndicator,
    mul_apply, diagonal, ← map_inv, jw, d, reindex_equiv q,
    -sum_sum_type] <;> congr with <;> split_ifs <;> simp [*, ϖ, c, field] <;> omega
  choose k₁ _ _ _ h using by simpa [basicDoubleCoset_eq hD, DoubleCoset.mem_doubleCoset] using h
  choose γ a b using exists_mul_mem_integralAbove p (ρ x * atSplit hl k₁) (atSplit hl (j l d)⁻¹)
  choose β _ using hw'.1 (by simpa [*] using a l hpl)
  use β⁻¹; simpa [← mul_assoc, *] using b l hpl


open Lean in
run_cmd do
  let a ← getConstInfo ``Columns.hasType_markOperator
  let b ← getConstInfo ``Columns.run131_hasType_markOperator
  let p ← getConstInfo ``TwistingData.hasType_twisted_hecke
  let q ← getConstInfo ``TwistingData.run126_hasType_twisted_hecke
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  let sameParent ← Elab.Command.liftTermElabM do Meta.isDefEq p.type q.type
  unless same && a.levelParams == b.levelParams &&
      sameParent && p.levelParams == q.levelParams do
    throwError "RUN131 complete statement or universe drift"
  let some v := b.value? (allowOpaque := true) | throwError "missing marked caller body"
  let ds := v.getUsedConstants
  unless ds.contains ``TwistingData.run126_hasType_twisted_hecke &&
      !ds.contains ``TwistingData.hasType_twisted_hecke &&
      !ds.contains ``Columns.hasType_markOperator do
    throwError "RUN131 marked caller direct supplier guard failed"
  for n in #[``Columns.run131_hasType_markOperator, ``TwistingData.run126_hasType_twisted_hecke] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN131 unexpected axiom {n}"
  logInfo "RUN131_MARKED_CALLER_GUARDS_OK"

#print axioms Columns.run131_hasType_markOperator
