import Run90Jet
import Lean

/-!
RUN91 — 29 November 2026. A1 accepted split, exact caller propagation candidate.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Keep RUN109 46167991747 and RUN111
46180107827 native endpoints and all original graphs.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five URT checkpoints and
RUN87–90. No duplicate RUN91 A1 commit found in commit search.

ACTUAL RUN90 receipt: Actions 46205971160, status blob
e8e84241e70ce09750a5f3ab420cfbe4c53ed767, run90_jet.json
37af625049fdd5a547df092cec854741509c923a, compiler log
470f6ed5e3959b718385d60ef18c667357570b37, native source
53aae7372d9fd5c3d73add1837e13748031d896d, object SHA256
56b14e1398fb85f5cde20423a792f53d1197ba5d40d13ba043fb38e9182166dc.
Five original types checked, eight standard axiom reports, compile exit 0,
ten complete root audits, bounded rh_scan/rh_prune exit 0; no binder
reduction in any of the ten actual roots. Graph union 128623 declarations,
4279326 edges, zero missing. This run independently fetched all ten
audit JSON files, summary and caller masks and recomputed each root
cardinality from the histogram, matched collector counts, checked absent/
unexpected/structural-only/nonstandard axioms and unsafe/partial arrays
empty and both sorry flags false. 10/10 passed. This is summary/mask
reconciliation, NOT re-execution of Lean or raw graph traversal.
State branch path compute/rh-compact-a1-jet-supplier-split-20261129/outputs/.
union_summary.json blob 1eb00a40eef2c470ecf52e89baf8b336b3eb98f9;
caller_masks.json blob a94b7f7b09df1c7e1ec06de08d19395499c80920.
Reproduce: for each pair of root masks (1<<(2*i),1<<(2*i+1)),
sum histogram counts with old-only/new-only/both bits. For all old roots
use 341, all new roots 682; same disjoint classification.
Results old-only/new-only/shared/net:
class reps 6/5/69928 (net negative 1); marked jet 4/9/124384/+5;
identity jet 9/10/124899/+1; marked gauge 17/22/127454/+5;
unmarked gauge 10/11/127634/+1.
Joint 21/26/128576/+5. Old double supplier mask 477; 477 & 682 = 136:
only new marked jet and marked gauge paths retain it in this graph.
No old root name is reachable in any new root. Local identity cut proved,
but not terminal compression; old supplier still live at marked/Fourier.

Dynamic route choice: reject repeating binder pruning (all ten unchanged).
Reject universal one-membership weakening (RUN90 counterexample).
Fourier caller LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45
136–145 uses the same witness: h supplies integral coordinates and h'
supplies conjugate membership. Do not independently choose witnesses.
After confirmed identity split, propagate the two verified gauge suppliers
through actual downstream callers to Data.exists_indexDvd_Bmu_divisible.
This is a lower-cost transport than reopening general weak approximation.
Collision case uses empty mark set but has its own quantitative exponent;
do not substitute the gaugeLe_one estimate there. Retain exact bound and
both marked and unmarked cases. All six source blocks below were extracted
from LocalStatement.lean blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547,
lines 148–179,184–194,255–260,264–268,272–276,285–307. Exact single
anchors and reversal to the source block checked 6/6. Only name and
supplier substitutions. No new mathematical premise. Keep the original
Fourier and hasType suppliers in final local root; RUN86 hasType can be
joined separately after audit. PREPARED, not compiled, no global cut.
RESUME HERE: replay this file importing authenticated Run90Jet.olean
(or rebuild only that verified small module), compare six full types and
axioms, inspect direct guards then constructor-inclusive paired local
root graph, including retained Fourier and marked approximation. Do not
use old RH/star as shortcut. Handoff to integration/theta/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 4000000
set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3
set_option pp.unicode.fun true

open Polynomial Finset Gf Kernel Module Parameters Real Submodule
variable {P} {D : Data P} {p : ℕ} [hp : Fact p.Prime] [PadicPlace p] {Λ} {ϑ : D.Twist} {Ψ}
  (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) {v} (hv : v ∈ Data.integralColumns) (hΛ :
  D.IsMarked Λ)
include H hQ

lemma Data.IsGoodDatum.kernelRun91_exists_move_markOperator j {L : List Λ} (hn : L.Nodup) : ∃ t : End ℂ _,
  ∀ x ∈ Ψ.support, let Φ := t (translateDatum x
    j); let k := D.liftKernel ϑ j; let C := chain (D.liftKernel ϑ) (translateDatum x)
      (∀ a, ∀ b ∈ Kf .., k.ω (a, b) Φ = t (k.ω (a, b) (translateDatum x j))) ∧
        (∀ y, k.lift Φ (C j y.1) = C _ ((L.map hΛ.markOperator).prod y)) ∧ ∀ g, j < D.m →
        (∀ l, ite (l ∈ L) (g l = 1) (∃ i ≤ D.ceilLogM p, g l ∈ basicDoubleCoset _ l.1 i)) →
        k.ω (1, atSplits hΛ.1 g) Φ ∈ k.raises 1 1 (p ^ ((L.map fun l ↦ (D.deltaP p -
        markExponent l.1 : ℝ)).sum + ∑ l ∈ Λ, markExponent l + liftLoss Λ j)) := by
  induction' hn with l L hl _ ih
  use 1, fun x h ↦ ⟨by simp, by tauto, fun _ _ ↦ by simpa using H.kernelRun90_mem_raises hQ hΛ h j⟩
  choose t e f ih using ih; have z := hΛ.star_ne l.2
  choose a ha u k using H.exists_hecke_transfer hQ hΛ _ l.2 z j
  let ρ := (D.liftKernel ϑ j).ω.comp (.inr ..); let s : ℂ := p ^ markExponent l.1 / p ^ D.deltaP p
  use (∑ i ≤ D.ceilLogM p, (a i * s) • heckeSplit ρ z i) * t; intro x r
  have h :
    t (D.translateDatum x j) ∈ levelSpace ρ (maxCompactAt _ l.1) := by simp +contextual [ρ, *]
  use fun a b c ↦ ?_, fun y ↦ ?_, fun g hj hc ↦ ?_
  simp [← e x r, c, ρ, by simpa [Kernel.ω_ω] using
    (map_heckeSplit z · ((D.liftKernel ϑ j).ω (a, 1)) (π' := ρ) (by simp [Kernel.ω_ω]) |>.symm.trans
    (congrArg _ (heckeSplit_comm_of_atPlace_mem z _ h (mem_Kf_iff.1 c l))))]
  refine .trans ?_ ((k x r _ (levelSpace_anti (hΛ.maxCompactAt_le_columnLevel l.2)
    (s • (L.map hΛ.markOperator).prod y).2)).trans ?_) <;>
    simp [← f x r, smul_smul, s, NeZero.ne, mul_div_cancel₀, IsMarked.markOperator]
  congr!; exact map_heckeSplit _ _ ((D.liftKernel ϑ j).lift.flip _) (by simp [ρ,
    ← lift_equivariant _ 1])
  simp [heckeSplit, heckeGL, heckeFun_sum, smul_sum]; refine sum_mem fun i c ↦ sum_mem fun k h ↦ ?_
  simp at h; simp [h, Kernel.ω_ω, ρ, ← map_mul,
    ← @id (atSplits hΛ.1 _ = _) (MonoidHom.noncommPiCoprod_mulSingle ..)]
  refine smul_mem_raises _ (ih x r _ hj ?_) ?_
  simp [Pi.mulSingle, Function.update]; clear * - hc h hl c; grind
  simp [s, rpow_add, rpow_sub, NeZero.pos, norm_p_eq_inv]
  grw [@id (‖ιₚ (a i)‖ ≤ 1) (ha hj i)]; simp [field]

lemma Data.IsGoodDatum.kernelRun91_gaugeLe_markOperator_pow {v} (hv : v ∈ integralColumns) :
  GaugeLe 1 (p ^ ∑ j ∈ range D.m, (#Λ * D.deltaP p + liftLoss Λ j))
  (Bμ ϑ Ψ (((Λ.attach.toList.map hΛ.markOperator).prod ^ D.m) v)) := by
  choose t A B C using (H.kernelRun91_exists_move_markOperator hQ hΛ · Λ.attach.nodup_toList)
  have k x (h : x ∈ Ψ.support) j : chain (D.liftKernel ϑ) (fun j ↦ t j (D.translateDatum x j)) j v =
    chain (D.liftKernel ϑ) (D.translateDatum x) j (((Λ.attach.toList.map hΛ.markOperator).prod ^ j)
    v) := j.rec rfl fun j i ↦ by simp [pow_succ', ← B j x h, ← i]; rfl
  apply GaugeLe.restrictToY D hΛ.not_dvd_gProd_mul_N.2.1
  simpa +contextual [Finsupp.sum, k, -sum_add_distrib] using! H.gaugeLe_chain hQ t (by
    simp +contextual [A, (D.isLevel_columnLevel.1 ·)]) 1 (fun x h j ↦ by
    simpa [← Nat.cast_sum, sum_attach, -List.map_subtype] using C j x h 1) hv.2

include hv

lemma Data.IsGoodDatum.kernelRun91_gaugeLe_Bmu_of_isMarked (hΛ : D.IsFullMark Λ) : GaugeLe 1 (p ^ (2 * D.loss
  p - D.gain p)) (Bμ ϑ Ψ (((Λ.attach.toList.map hΛ.markOperator).prod ^ D.m) v)) := fun g ↦ by
  grw [H.kernelRun91_gaugeLe_markOperator_pow hQ hΛ.1 hv g]; simp_rw [liftLoss, add_sub]
  grw [hΛ.sum_lowColumns_le (by grind), ← le_jetExponent (by grind) hΛ.nonsplit,
    le_loss] <;> simp [hΛ.collisionSum_evenPlaces_eq_zero, field, hp.1.one_lt, hp.1.one_le,
    m_eq_two_mul_varrho_add_two, (hΛ.served (by grind [hΛ.2 1 (by simp [tops])])).1]; linarith

lemma Data.IsGoodDatum.kernelRun91_gaugeLe_collisionSum (h : D.IsSmallNonsplit p) :
  GaugeLe 1 (p ^ (D.m * D.collisionSum p ∅ + D.loss p - D.gain p)) (Bμ ϑ Ψ v) := fun g ↦ .trans
  (by simpa [liftLoss] using H.kernelRun91_gaugeLe_markOperator_pow hQ (Λ := ∅) (by grind [IsMarked]) hv g) (by
  grw [← le_jetExponent (by aesop) h, ← le_loss] <;> simp [hp.1.one_lt, hp.1.one_le, field,
    evenPlaces, m_eq_two_mul_varrho_add_two])

lemma Data.IsGoodDatum.kernelRun91_gaugeLe_pow_jetCeil_smul (h : D.IsSmallNonsplit p) :
    GaugeLe 1 (p ^ (D.loss p - D.gain p)) (Bμ ϑ Ψ ((p : ℂ) ^ D.jetCeil p • v)) := fun g ↦ by
  erw [map_smul, weylGauge_smul]; grw [jetCeil, H.kernelRun91_gaugeLe_collisionSum hQ hv h g,
    collisionSum_le (·.1.1), Nat.le_ceil (D.m * _ : ℝ)]
    <;> simp [norm_p_eq_inv, add_sub_assoc, rpow_add, hp.1.pos, hp.1.one_le, NeZero.ne]

omit H hQ hv

lemma Data.kernelRun91_exists_indexDvd_Bmu_divisible {β : ℤ} (hc : β < ite (p ∈ D.nonsplitPrimes) (D.gain p) 0 -
  D.allowedLoss p + 1) : ∃ l : ℕ, l ≤ D.allowedLoss p * finrank ℂ D.Column ∧ ∃ S,
  IndexDvd integralColumns S (p ^ l) ∧ ∀ ϑ Ψ, IsGoodDatum ϑ Ψ → p.Coprime ϑ.levelNorm → ∀ φ
  ∈ S, φ ∈ D.ramifiedColumns → (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := by
  have k {ϑ Ψ φ} {c : ℝ} (h : GaugeLe 1 (p ^ c) (D.Bμ ϑ Ψ φ)) (e : c ≤ -β := by linarith) :
      (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := ⟨⟨⟩, fun g ↦ by
    erw [weylGauge_smul]; grw [h g, e] <;> simp [norm_p_eq_inv, rpow_neg, NeZero.one_le, NeZero.ne]⟩
  unfold allowedLoss at *; split_ifs at * with h hN <;> simp [Nat.lt_ceil, hp.1] at h; swap
  · subst hN; have : 1 ≤ D.m * D.f * D.b :=
      D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow
    exact ⟨_, this.comap _ le_rfl fun _ _ ↦ mem_comap.2, fun _ _ G _ _ c r ↦
      k (D.gaugeLe_Bmu_at_N _ G r c)⟩
  have := D.hasLogUpper_of_le_of_nonneg h.1.le; have :=
    D.le_of_hasLogBound (F := 1).trans (D.le_loss p)
  obtain ⟨Λ, hΛ⟩ | s := (em _).imp (D.exists_isMarked h.1) (mul_collisionSum_le_loss h)
  · peel hΛ.hasType_prod_markOperator_pow.2; refine ⟨_, this, fun _ _ G Q _ e _ ↦ ?_⟩
    obtain ⟨_, ⟨u, U, rfl⟩, _, ⟨v, V, rfl⟩, rfl⟩ := mem_sup.1 e
    simpa using!
      add_mem (k (G.kernelRun91_gaugeLe_Bmu_of_isMarked Q U hΛ)) (k (G.kernelRun91_gaugeLe_pow_jetCeil_smul Q V h))
  all_goals use 0, mod_cast by bound, D.integralColumns, by simp, fun _ _ G Q φ c _ ↦ ?_
  exact k (G.kernelRun91_gaugeLe_collisionSum Q c h)
  exact k (rpow_zero _ ▸ G.kernelRun90_gaugeLe_one Q c hN
    (by rintro rfl; simpa [chiK] using h D.lt_of_hasLogBound)) (by norm_cast at *; lia)

open Lean in
run_cmd do
  for (a,b,required,forbidden) in #[(``Data.IsGoodDatum.exists_move_markOperator, ``Data.IsGoodDatum.kernelRun91_exists_move_markOperator, #[``Data.IsGoodDatum.kernelRun90_mem_raises], #[``Data.IsGoodDatum.mem_raises]),
    (``Data.IsGoodDatum.gaugeLe_markOperator_pow, ``Data.IsGoodDatum.kernelRun91_gaugeLe_markOperator_pow, #[``Data.IsGoodDatum.kernelRun91_exists_move_markOperator], #[``Data.IsGoodDatum.exists_move_markOperator]),
    (``Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked, ``Data.IsGoodDatum.kernelRun91_gaugeLe_Bmu_of_isMarked, #[``Data.IsGoodDatum.kernelRun91_gaugeLe_markOperator_pow], #[``Data.IsGoodDatum.gaugeLe_markOperator_pow]),
    (``Data.IsGoodDatum.gaugeLe_collisionSum, ``Data.IsGoodDatum.kernelRun91_gaugeLe_collisionSum, #[``Data.IsGoodDatum.kernelRun91_gaugeLe_markOperator_pow], #[``Data.IsGoodDatum.gaugeLe_markOperator_pow]),
    (``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul, ``Data.IsGoodDatum.kernelRun91_gaugeLe_pow_jetCeil_smul, #[``Data.IsGoodDatum.kernelRun91_gaugeLe_collisionSum], #[``Data.IsGoodDatum.gaugeLe_collisionSum]),
    (``Data.exists_indexDvd_Bmu_divisible, ``Data.kernelRun91_exists_indexDvd_Bmu_divisible, #[``Data.IsGoodDatum.kernelRun91_gaugeLe_Bmu_of_isMarked, ``Data.IsGoodDatum.kernelRun91_gaugeLe_pow_jetCeil_smul, ``Data.IsGoodDatum.kernelRun91_gaugeLe_collisionSum, ``Data.IsGoodDatum.kernelRun90_gaugeLe_one, ``Data.exists_indexDvd_fourierOp_pow, ``Data.IsMarked.hasType_prod_markOperator_pow], #[``Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked, ``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul, ``Data.IsGoodDatum.gaugeLe_collisionSum, ``Data.IsGoodDatum.gaugeLe_one])] do
    let old ← getConstInfo a
    let new ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq old.type new.type
    unless same && old.levelParams == new.levelParams do
      throwError "RUN91 original type mismatch {a}"
    let some v := new.value? (allowOpaque := true) | throwError "missing proof {b}"
    let ds := v.getUsedConstants
    unless required.all ds.contains && forbidden.all (fun n => !ds.contains n) do
      throwError "RUN91 direct supplier guard failed {b}"
    let axs ← collectAxioms b
    unless axs.all (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "RUN91 unexpected axiom {b}"
  logInfo "RUN91_SIX_STATEMENT_AXIOM_AND_DIRECT_GUARDS_OK"
#print axioms Data.IsGoodDatum.kernelRun91_exists_move_markOperator
#print axioms Data.IsGoodDatum.kernelRun91_gaugeLe_markOperator_pow
#print axioms Data.IsGoodDatum.kernelRun91_gaugeLe_Bmu_of_isMarked
#print axioms Data.IsGoodDatum.kernelRun91_gaugeLe_collisionSum
#print axioms Data.IsGoodDatum.kernelRun91_gaugeLe_pow_jetCeil_smul
#print axioms Data.kernelRun91_exists_indexDvd_Bmu_divisible
