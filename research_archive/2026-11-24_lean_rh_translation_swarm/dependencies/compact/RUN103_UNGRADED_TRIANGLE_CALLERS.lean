import New.Exchange.ChainNorms
import New.Exchange.RowsReached
import Lean

/-!
RUN103 dependency lane, 29 November 2026. SOURCE-MATCHED CANDIDATE, NOT NATIVE REPLAYED.
Credit Alpöge, Sernau, Claude and collaborators. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
7cf933971cff3eb7d48a6923e7741ccce16db415; ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e. Five lightning checkpoints,
SWARM, AGENTS, continuity and HANDOFF read. Peer HEAD a51fffc94c05c2dcfe9e89f1750b4b4a928c65c8
fixed-power/canonical exponent and A2-relative join proceed separately.
Actual baseline CI jobs 46167991747 and 46206535867 independently read:
pick, run and record each completed success. Preserve both baseline graphs.
RUN102 a17c75ff04b6730ea02ec4cb6415a2f527ef9617 established three live paths.

Dynamic local branch choices:
(1) Calling the full triangle and projecting its fields leaves the cost
supplier reachable; reject. (2) A new generic ungraded record and descent
induction is valid (RUN102), but would duplicate an existing generic Lean
proof. Recompute after inspecting TriangleNorms: instantiate IsTriangle
with the constant True cost predicate and G=False. Its existing generic
injectivity lemma is sufficient, with no actual arithmetic cost argument.
(3) Source inspection shows the first square still calls the mixed
exists_isTameFor_costsSquares_one. Projecting that theorem would retain its
proof body. Instead copy ONLY its tame proof (first conjunct) directly:
isTameFor_of_hasWeight, twist weight, ramification and inverse. Remove
the second square T, flip polynomial Q, R auxiliary family, and graded
Fourier/adjoint argument from the constructor. Keep the original first
square S and first-arrow return/adjoint witness. Both callers share
the same ungraded constructor; no new assumptions in either statement.
(4) The determinant still uses G=true and actual cost, and the crude-row
ladder still needs graded arithmetic bounds. Do not remove them.
In particular the native terminal still has the quantitative path.
Do not infer global absence from local edge guards. No O(N) search claim.

Exact upstream blobs retrieved:
TriangleArrows cbbd1f5b49f575b5097be80369e485ba5dd42d1e lines 113-158;
CostOfSquares 3842be43cd82966d3398d9929f72dd7667a62f4d, first conjunct of final lemma;
ChainNorms 81063837780f8c2663c14fba08a403b82adaa49e final declaration;
RowsReached 0b7103b47e41866a41826f16cc4dc72b0b0e6567, gridLevelForms_eq_map_iotaPlus;
TriangleNorms 7fbffde1546ee8fb2cf919567908a89a7c80de07,
OneSquare 48a06adb4b8796744abd2ba031ae593ded624ae7.
Executed connector source transformation: 29 exact range/unique-anchor
and absence checks; 2 injected old-cost/old-triangle negative controls
rejected. These are source checks, not a compiler or kernel test.
No native Lean or rh_scan/prune/reduce/auto execution this run.
The native guard below must be executed before reporting verification.

RESUME HERE: in the authenticated retained compact checkout (same pin),
copy this file as Dep103UngradedTriangle.lean and run
lake env lean Dep103UngradedTriangle.lean.
Require DEP103_LOCAL_GUARDS_OK, exit 0 and only standard axioms.
Repair first actual diagnostic if necessary. Then run constructor-inclusive
four-root audit (old/new injectivity and row reachability) and transport
the new injectivity through the existing direct-chain-volume consumer.
Keep the graded determinant and row-cost branches as live controls.
HANDOFF integration/kernel/audit: local ungraded route candidate now
has exact original consumers; shared runner replay required.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
noncomputable section

namespace Data
open Finset Fintype Modulus MulChar
variable {P} {D : Data P}
lemma dep103_isTameFor (p : D.Pair) (r : p.IsRamified) e [NeZero e] (n :
  D.LiftIndex) : (∀ ϑ : D.MFoldTwist, IsTameFor (D.𝔪 ϑ e)
  (p.ν * ϑ.toAutChar ^ n.1)⁻¹ (p.c ·) (charOfTamePart _ (p.ψ * ϑ.ψ ^ n.1))⁻¹) := fun ϑ ↦ by simpa [Pi.neg_def] using! (isTameFor_of_hasWeight
  _ (p.hasWeight.mul (ϑ.powTwist n).hasWeight) r).inv

end Data

open MeasureTheory Matrix Complex ComplexConjugate Fintype LinearMap
open WeilData Space Modulus ComplexInnerProductSpace
namespace Data
variable {P} (D : Data P) (z : Bool)
seal U w Int.add instInv
attribute [local implicit_reducible] Data.GridIndex BlockIndex kernelPair
theorem dep103_exists_triangle : ∃ d, IsTriangle D.m (D.triangleOrder z) (fun _ _ ↦ True) (D.triLift z) d
    (fun i ↦ (D.triNegEquiv z i).toLinearIsometry.comp (D.triBase z).subtypeₗᵢ) False := by
  let b i ϑ n [Fintype n] := (D.gridChar ϑ (!z) (0 + i) n)⁻¹ * upsilonU1 ^ card n
  have L {i n} (h : i + n < D.m) := isEdgeFamily_of_paramsCorrespond (D.gridChar · _ _) false
    (D.paramsCorrespond_grid _ z i 0 n rfl)
  choose! Φ F using fun i n h ↦ Exists.intro _
    (isEdgeFamily_of_paramsCorrespond (b i) true (@paramsCorrespond_first_arrow n _ D i z h).1)
  choose! p H using fun i h ϑ ↦ (L h).exists_adjoint_first_arrow (gridSpace ..) (gridSpace ..) ϑ
    (inclusionDatum (triangleModulus z ϑ).ResRing) (F i 0 h)
  let e ϑ i : ∀ n, Matrix (D.GridIndex z 0 (n + 1)) _ _ → ℂ := Nat.rec (p i ϑ) fun _ ↦ nextDatum
  use fun ϑ i n ↦ modDescent _ _ (b i ϑ) (Φ i n) (e ϑ i n) .., (by trivial), (by intros; trivial), fun i n h ↦ ?_,
    fun i h ϑ y ↦ ⟨H i h ϑ _, (((D.hasSum_inner_triLift z i h).choose_spec ϑ y).1 _ fun _ ↦
    ((D.triNegEquiv z i.succ).symm.inner_map_eq_flip ..).trans (H i h ..).symm).elim (⟨⟨_, ·⟩,
    (D.triNegEquiv z i.succ).right_inv _, · ∘ Subtype.ext_iff.1⟩)⟩
  obtain ⟨H, h₀, h₁, h₀', h₁'⟩ := dep103_isTameFor ⟨_,
    fun _ ↦ (n + 1) * D.h, _, _, by simpa using!
    (hasWeight_upsilonU1_pow (n.succ * D.h)).inv.mul (D.chi_hasWeight.zpow n.succ), by simp_all,
    ⟨D.nat_le_of_hasLogBound, le_rfl⟩, by clear * -; grind, fun _ ↦ by
    grw [le_of_add_le_right h.le]; use D.le_of_hasLogBound⟩ (D.omega_zpow_ne_one _) (cond z D.b₁ 1)
    ⟨_, n.succ_pos, by omega⟩, @L (i + 1) n (by lia), L h, F _ _ h.le, F _ _ h
  simp only [triLift, n.succ_add] at h₁ ⊢
  have ht ϑ := H (cond z 1 ϑ)
  have S := one_square (gridSpace ..) (gridSpace ..) (gridSpace ..) (gridSpace ..) h₁' h₁ h₀ h₀'
    swapFirstTwo ?s (D.t - z.toNat) ?e ?t ?u ht ?v
  case s =>
    clear * -; simp_rw [negCount_sumElim, card_neg_gridSigns_eq_sum, ← Finset.sum_add_distrib,
      entrySign_eq]
    grind
  case t | e => clear * -; simp [card_neg_gridSigns_eq_sum, card_gridIndex]; grind [Bool]
  case u => cases z <;> simp [card_gridIndex, Data.h, D.t_odd.pos] <;>
    nlinarith [D.k_add_t_add_one_le_h₂, D.r_add_six_le_t]
  case v =>
    clear * -; intros; apply_fun Additive.ofMul
    cases z <;> simp [b, rankTwist, gridChar, liftChar, μ₀, TameChar.pow, twist_one_spec,
      card_gridIndex] at * <;> match_scalars <;> grind
  choose C κ c _ _ S using S
  use (conj <| c · / κ), fun ϑ y z ↦ by simpa [modDescent, modDatum_eq_sum _ _ (e _ _ _)] using!
    (S _ _ (innerₛₗ ℂ z)).sum_eq_nextDatum _
  intro hfalse
  exact hfalse.elim

end Data

namespace Data
open Finset Fintype Subgroup LevelPlaces
variable {P} (D : Data P) (ϑ : D.MFoldTwist)
seal dsKernel U
attribute [-simp] Bool.cond_eq_ite
attribute [local simp] Bool.cond_true Bool.cond_false
lemma dep103_iotaAtLevel_injective : Function.Injective (D.iotaAtLevel ϑ) := .of_ker _ fun y e ↦
  (D.dep103_exists_triangle _).choose_spec.eq_zero_of_weightedChain D.m 0 (by simp) _
  (by simpa [e, -Fintype.card_pi] using! D.inner_iotaAtLevel ϑ y y)

end Data

open ComplexConjugate Finset Matrix MeasureTheory Space Submodule U
lemma Data.dep103_gridLevelForms_eq_map_iotaPlus {P} (D : Data P) : D.gridLevelForms 0 = (D.gridLevelForms
  _).map (D.iotaPlus 1 _ 0) := have : Module.Finite ℂ (D.gridLevelForms D.m) := (finite_levelSpace
    (isConjKernelPair_gridKernel (by simp) _).1 ⟨_, isOpen_principalLevel Fact.out⟩)
  (sup_orthogonal_inf_of_hasOrthogonalProjection
    (K₁ := (D.gridLevelForms _).map (D.iotaPlus 1 _ 0)) (K₂ := D.gridLevelForms 0)
    (map_le_iff_le_comap.2 fun _ _ ⟨k, h⟩ ↦
    (((D.iotaPlus_adjoint_weightedChain _ 1 D.nat_le_of_hasLogBound 0).1 one_ne_zero).1 _ ⟨k,
    h.1⟩ ((Modulus.mem_principalLevel_iff gridModulus_one_ideal _).1 h)).trans
    (by simp))).symm.trans (sup_of_le_left (bot_le.trans' fun z ⟨hz, hy⟩ ↦ by
    let y : triBase .. := ⟨conjForm (isConjKernelPair_gridKernel (by simp) true).2 z,
      mem_levelSpace_formRep_iff.2 (by simp [mem_levelSpace_formRep_iff.1 hy · ·])⟩; have ⟨L, H⟩ :=
      D.iotaPlus_adjoint_weightedChain true 1 le_rfl y; rw [iotaPlus] at H; simp at H
    exact Subtype.ext (star_eq_zero.1
      congr($((Data.dep103_exists_triangle ..).choose_spec.eq_zero_of_weightedChain _ 0 (by omega) y
      (inner_self_eq_zero.1 ((H (conjForm (isConjKernelPair_gridKernel (by simp) false).2 _)).trans
      (congr(integral _ $(mul_comm ..)).trans (inner_eq_zero_symm.1 (hz _ ⟨_,
      mem_levelSpace_formRep_iff.2 fun k h g ↦ congrArg (star <| · g) ((L NeZero.out).2 ⟨k,
      h.1⟩ ((Modulus.mem_principalLevel_iff gridModulus_one_ideal _).1 h)), rfl⟩)))))).1))))


open Lean in
run_cmd do
  for (old, new) in #[(``Data.iotaAtLevel_injective,``Data.dep103_iotaAtLevel_injective),
      (``Data.gridLevelForms_eq_map_iotaPlus,``Data.dep103_gridLevelForms_eq_map_iotaPlus)] do
    let a ← getConstInfo old
    let b ← getConstInfo new
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
    unless same && a.levelParams == b.levelParams do
      throwError "DEP103 changed original caller statement {new}"
    let some v := b.value? (allowOpaque := true) | throwError "missing caller proof"
    unless v.getUsedConstants.contains ``Data.dep103_exists_triangle do
      throwError "DEP103 missing new triangle edge {new}"
  for n in #[``Data.dep103_isTameFor,``Data.dep103_exists_triangle,
      ``Data.dep103_iotaAtLevel_injective,``Data.dep103_gridLevelForms_eq_map_iotaPlus] do
    let b ← getConstInfo n
    let some v := b.value? (allowOpaque := true) | throwError "missing proof {n}"
    let ds := v.getUsedConstants
    unless !ds.contains ``Data.exists_isTriangle &&
        !ds.contains ``Data.exists_isTameFor_costsSquares_one &&
        !ds.contains ``Data.CostsSquares.mul &&
        !ds.contains ``Data.CostsSquares.one &&
        !ds.contains ``Data.CostsSquares.of_norm_sq_eq_mul_card_zpow do
      throwError "DEP103 old graded direct edge {n}"
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "DEP103 unexpected axiom {n}"
  let b ← getConstInfo ``Data.dep103_exists_triangle
  let some v := b.value? (allowOpaque := true) | throwError "missing triangle proof"
  unless v.getUsedConstants.contains ``Data.dep103_isTameFor do
    throwError "DEP103 tame replacement not consumed"
  logInfo "DEP103_LOCAL_GUARDS_OK"

#print axioms Data.dep103_isTameFor
#print axioms Data.dep103_exists_triangle
#print axioms Data.dep103_iotaAtLevel_injective
#print axioms Data.dep103_gridLevelForms_eq_map_iotaPlus
