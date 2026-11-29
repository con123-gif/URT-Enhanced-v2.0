import URTCommonQNormalizationTransport
import URTFixedPowerTailIndex
import Lean

/-!
# Integration RUN — same-q fixed-power tail to block IndexLe
29 November 2026. Conditional human derivation and native candidate PREPARED.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission/spine/ledger c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e.
Five lightning checkpoints and peer deltas read. Baseline Actions
46167991747 freshly retrieved, completed/success. Preserve original and
RUN111 terminal graph. Source ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a,
LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547.
Actual native LocalStatement local helper k converts GaugeLe to
integralFormsAt by the unit scalar norm margin.

Dynamic search: minimal j route has four compiled helpers but a graph
guard mismatch (math d185fb60); repaired job has no status file at retrieval.
Backtrack from that required dependency: audit 52eabf5e uses fixed coarse
J and its existing cap; no minimal exponent needed. B4 and paired C already
queued by peers d9ed1d9c and b679d21e, so do not duplicate. Recompute: the
remaining shared interface is the actual common-q tail row family.
Use the local norm margin, exact scalar associativity, existing fixed-power
IndexLe, and the accepted block join. The same q and same rows are used
at every prime and twist. No rescaling of the global short family.

For each tail row z_i=q P_(s_i)(phi_i), write a=l^J_l q.
If every good B_mu(phi_i) has gauge <= C and |a|_l C<=1,
then a B_mu(phi_i) is integral, by homogeneity of the gauge. Seesaw
gives Theta(l^J_l z_i) integral. The existing scalar determinant
adapter gives IndexLe(z,k B); adjoining the prefix y of IndexLe cost A
gives IndexLe(y++z,A+k B), including k=0. This is a direct conditional
consumer, not a proof of the arithmetic gauge margins or the rank
selection of the actual nested family. Uniformity over ALL primes, places,
coprime twists, good data, and all finite subsets of N is retained.
No original supplier is retired and no general O(N) claim.

The stage inputs and prior exact receipts are pinned in the accompanying
replay driver. No local Lean execution; native rh_scan/prune/reduce/auto/
frontier not executed here. Native status is prepared, not PASS.

RESUME HERE: inspect compute/rh-compact-common-q-fixed-tail-20261129/status.json
and outputs/run92/six_root_comparison.json. If all checks pass, discharge
the actual uniform gauge-margin premise using the audit's three native
prime cases and existing coarse J cap; if not, repair the first actual
compiler/graph diagnostic. Preserve exact prior graphs and source pins.
HANDOFF integration / math / audit / character boxes.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Real Module Submodule Kernel Parameters LevelPlaces.LevelForm

lemma Data.urt_common_q_gauge_to_row {P} (D : Data P)
    {l : ℕ} [Fact l.Prime] [iota : PadicPlace l] {ϑ}
    (q : ℚ) (J : ℕ) (φ : D.ramifiedColumns) (s : D.G) (C : ℝ)
    (h : ∀ Ψ, Data.IsGoodDatum ϑ Ψ → GaugeLe 1 C (D.Bμ ϑ Ψ φ))
    (hm : ‖ιₚ ((l : ℂ)^J * (q : ℂ))‖ * C ≤ 1) :
    D.Θ ϑ ((l : ℂ)^J • ((q : ℂ) • D.projectedPoincare s φ)) ∈ integralForms iota := by
  rw [← mul_smul]
  apply D.urt_scaled_projectedPoincare_integral
  intro Ψ G
  refine ⟨⟨⟩, fun g ↦ ?_⟩
  erw [weylGauge_smul]
  exact (mul_le_mul_of_nonneg_left (h Ψ G g) (norm_nonneg _)).trans hm

lemma Data.urt_indexLe_common_q_tail {P} {D : Data P} {k : ℕ}
    (q : ℚ) (J : ℕ → ℕ) (s : Fin k → D.G)
    (φ : Fin k → D.ramifiedColumns) {z : Fin k → D.rows}
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    {B : ℝ} (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ) * log l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ,
      l.Coprime ϑ.levelNorm → ∀ i, ∃ C : ℝ,
        (∀ Ψ, Data.IsGoodDatum ϑ Ψ → GaugeLe 1 C (D.Bμ ϑ Ψ (φ i))) ∧
        ‖ιₚ ((l : ℂ)^J l * (q : ℂ))‖ * C ≤ 1) :
    D.IndexLe z (k * B) := by
  apply Data.urt_indexLe_fixed_power_tail J budget
  intro l _ ι ϑ hc i
  obtain ⟨C, h, hm⟩ := H l ι ϑ hc i
  rw [hz i]
  exact D.urt_common_q_gauge_to_row q (J l) (φ i) (s i) C h hm

lemma Data.urt_indexLe_common_q_hybrid {P} {D : Data P} {n k : ℕ}
    {y : Fin n → D.rows} {z : Fin k → D.rows} {A B : ℝ}
    (hy : D.IndexLe y A)
    (q : ℚ) (J : ℕ → ℕ) (s : Fin k → D.G)
    (φ : Fin k → D.ramifiedColumns)
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ) * log l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ,
      l.Coprime ϑ.levelNorm → ∀ i, ∃ C : ℝ,
        (∀ Ψ, Data.IsGoodDatum ϑ Ψ → GaugeLe 1 C (D.Bμ ϑ Ψ (φ i))) ∧
        ‖ιₚ ((l : ℂ)^J l * (q : ℂ))‖ * C ≤ 1) :
    D.IndexLe (Sum.elim y z ∘ (finSumFinEquiv : Fin n ⊕ Fin k ≃ Fin (n+k)).symm)
      (A + k * B) :=
  Data.urt_indexLe_join hy (Data.urt_indexLe_common_q_tail q J s φ hz budget H)

open Lean in
run_cmd do
  for n in #[``Data.urt_common_q_gauge_to_row,``Data.urt_indexLe_common_q_tail,
      ``Data.urt_indexLe_common_q_hybrid] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "COMMON_Q_HYBRID missing {n}"
    unless (← collectAxioms n).all
        (fun a ↦ #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "COMMON_Q_HYBRID unexpected axiom {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "COMMON_Q_HYBRID original short_forms shortcut"
  let a := ((← getConstInfo ``Data.urt_common_q_gauge_to_row).value? (allowOpaque := true)).get!
  let b := ((← getConstInfo ``Data.urt_indexLe_common_q_tail).value? (allowOpaque := true)).get!
  let c := ((← getConstInfo ``Data.urt_indexLe_common_q_hybrid).value? (allowOpaque := true)).get!
  unless a.getUsedConstants.contains ``Data.urt_scaled_projectedPoincare_integral &&
    b.getUsedConstants.contains ``Data.urt_common_q_gauge_to_row &&
    b.getUsedConstants.contains ``Data.urt_indexLe_fixed_power_tail &&
    c.getUsedConstants.contains ``Data.urt_indexLe_join &&
    c.getUsedConstants.contains ``Data.urt_indexLe_common_q_tail do
    throwError "COMMON_Q_HYBRID direct guard failed"
  logInfo "COMMON_Q_HYBRID_GUARDS_OK"

#print axioms Data.urt_common_q_gauge_to_row
#print axioms Data.urt_indexLe_common_q_tail
#print axioms Data.urt_indexLe_common_q_hybrid
