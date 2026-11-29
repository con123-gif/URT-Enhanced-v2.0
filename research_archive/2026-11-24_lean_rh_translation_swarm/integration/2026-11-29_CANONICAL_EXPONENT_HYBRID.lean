import URTCanonicalPrimeExponent
import URTCommonQSplit
import Lean

/-!
RUN128 integration, 29 November 2026. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Source-matched conditional bridge, PREPARED, not compiled.
The common q, fixed powers J, exponent c, selected tail rows z, all places,
all coprime twists, and the prefix y are retained exactly.
This merges the already prepared exponent-tail interface with the verified
block join. No assertion that actual local gauge or prefix hypotheses hold.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Module Submodule LevelPlaces.LevelForm

lemma Data.urt_canonical_exponent_hybrid {P} {D : Data P} {n k : ℕ}
    {y : Fin n → D.rows} {z : Fin k → D.rows} {A B : ℝ}
    (hy : D.IndexLe y A)
    (q : ℚ) (J : ℕ → ℕ) (e : ℕ → ℤ) (c : ℕ → ℝ)
    (s : Fin k → D.G) (φ : Fin k → D.ramifiedColumns)
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ)*log l ≤ B)
    (v : ∀ l [Fact l.Prime], ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^ e l)
    (margin : ∀ l [Fact l.Prime], c l ≤ (e l : ℝ))
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) (ϑ : D.MFoldTwist),
      l.Coprime ϑ.levelNorm → ∀ i Ψ, Data.IsGoodDatum ϑ Ψ →
        GaugeLe 1 ((l : ℝ)^c l) (D.Bμ ϑ Ψ ((l : ℂ)^J l • φ i))) :
    D.IndexLe (Sum.elim y z ∘ (finSumFinEquiv : Fin n ⊕ Fin k ≃ Fin (n+k)).symm)
      (A + k * B) :=
  Data.urt_indexLe_join hy
    (Data.audit_scaled_first_tail_of_exponents q J e c s φ hz budget v margin H)

open Lean in
run_cmd do
  let n := ``Data.urt_canonical_exponent_hybrid
  let some v := (← getConstInfo n).value? (allowOpaque := true) |
    throwError "CANONICAL_HYBRID missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.audit_scaled_first_tail_of_exponents &&
      ds.contains ``Data.urt_indexLe_join &&
      !ds.contains ``Data.short_forms do
    throwError "CANONICAL_HYBRID direct edge mismatch"
  unless (← collectAxioms n).all (fun a ↦
    #[``propext,``Classical.choice,``Quot.sound].contains a) do
    throwError "CANONICAL_HYBRID unexpected axiom"
  logInfo "CANONICAL_HYBRID_GUARDS_OK"

#print axioms Data.urt_canonical_exponent_hybrid
