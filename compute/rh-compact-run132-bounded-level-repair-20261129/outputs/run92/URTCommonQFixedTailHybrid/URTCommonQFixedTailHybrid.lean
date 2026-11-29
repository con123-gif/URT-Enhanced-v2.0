import URTCommonQNormalizationTransport
import URTFixedPowerTailIndex
import Lean

/-!
# AUDIT — scaled-first common-q tail, 29 November 2026
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Human conditional argument and source-matched Lean candidate PREPARED,
not compiled. No new terminal closure.

Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e
read, plus five lightning checkpoints, SWARM, HANDOFF, AGENTS and peer
306feafba9a22fc7038048e9be6a40fd84106479. Fresh baseline terminal receipt
d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges,
zero missing, standard three axioms, no sorryAx or unsafe/partial nodes.

Actual peer RUN125 46205550982 status ee7cc4b324e28839b2f3fa3214569a309fd1e47a
ERROR 243.32s; log 14de67e4a4197a16df0333b998db13d9641d5557 names two
application mismatches at lines 132,134 and rejected sorryAx. The two common-q
existential/bridge declarations report standard axioms; the aggregate job failed.
Math peer 306feaf already diagnoses the first binder; do not duplicate its repair
or submit a second cold job. A second matching untyped binder exists in the
not-yet-reached Data.urt_common_q_gauge_to_row of integration candidate
aa3ac58041578541a2eaa71edec804309d27751d. Specify MFoldTwist there as well
if the unscaled-first branch is kept. This is source diagnosis, not a new
compiler error. Preserve the prior failed output.

## Dynamic search at the actual shared interface
Native New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48
Data.gaugeLe_Bmu_at_N takes the Fourier-integral input, not an unscaled
column. RUN118 source 001b342b3e7b40156ae21fa129ee5fa96d66371e provides
the Fourier integrality of N^J phi, J=(varrho+2)fa. Native LocalStatement
9d5bd0d698b0db2850cbd306d8d400d7e99a3547 gaugeLe_pow_jetCeil_smul likewise
provides a scaled-input estimate. RUN125 asks for an unscaled gauge estimate
with norm of p^J*q. One can recover that by dividing by |p|^J, but this
adds a nonzero/cancellation proof and a larger intermediate exponent. Pivot:
apply the common-q seesaw transfer to the SCALED COLUMN, with scalar q only.

For any phi in the same global ramified family, let phi'=p^J phi.
The submodule guarantees phi' is ramified. If every good lift of phi'
has gauge <=C and |q|_p C<=1, homogeneity gives integral q B_mu(phi').
The same seesaw yields integral Theta(q P_s(phi')). Linearity of P_s
and commutation of field scalars give exactly
    q P_s(p^J phi) = p^J (q P_s(phi)).
This is the local index witness for the original unchanged short row,
NOT a replacement global generator. No division by p^J or norm
reconstruction; no altered archimedean norm. At N use C=N^(3mfb),
with floor(4mfb)>=3mfb from RUN122. At small nonsplit p use the actual
native gaugeLe_pow_jetCeil_smul with C=p^(loss-gain) and the existing
floor(3loss-gain)>=loss-gain. Other primes J=0, C=1; preserve the
native p!=N, p!=P.d exclusions and classification. All three branches
now have precisely the same scaled-first interface. The exact native
instantiation of the three gauge premises remains pending, but they
no longer need to be divided back to unscaled bounds.

The fixed-power IndexLe helper and accepted RUN116 join then give
IndexLe(y++z,A+kB) under the same finite-set budget, prefix and
coprime-twist hypotheses. Merge identical resulting IndexLe contexts,
not different scalar families. No claim the determinant prefix is absent.
Keep original/reduced graphs and all human A1-C3 obligations.

## Reproducible actual checks
Connector readback of peer files confirmed four unique anchors:
untyped twist and unscaled GaugeLe premise in aa3ac580...;
untyped twist and Theta application in f4935158...
Exact integer valuation model (not automorphic/native evaluation):
let cases=0,invalid=0,eq=0;
for(let J=0;J<=12;J++)for(let e=-12;e<=12;e++)for(let v=-24;v<=24;v++){
 let scaled=v+J, final=scaled+e, direct=v+(J+e);
 if(final!==direct)throw Error("scalar identity");eq++;
 if(scaled>=-e){if(final<0)throw Error("scaled margin");cases++}
 if(scaled< -e){if(final>=0)throw Error("negative control");invalid++}
}
Actual: 15925 equalities, 10075 feasible margin cases, 5850 failing-margin
controls, zero unexpected assertions. Example v=-9,J=6,e=3 has scaled
valuation -3 and final valuation 0, but unscaled v=-9 does not satisfy
the same C=p^3 bound. Do not reuse C from scaled input as an unscaled
bound. The model validates orientations, not the native automorphic premise.
No native rh_scan/prune/reduce/auto/frontier executed here. No O(N)
general proof-discovery claim.

RESUME HERE / HANDOFF integration: after the existing RUN125 binder repair,
stage this scaled-first adapter in that authenticated workspace, verify its
axioms and actual row-to-index dependencies; instantiate scaled gauge
premises using RUN118 at N, native jet-scaled collision lemma at small
nonsplit primes and gaugeLe_one elsewhere. Keep the same q and same rows,
then pass to the nested rank consumer and terminal audit. Do not duplicate
the peer's runner, retire original prefix or claim a verified replacement yet.
Verdict PARTIAL; AGREE with the reported RUN125 failure and baseline receipt.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Module Submodule Kernel Parameters LevelPlaces.LevelForm

lemma Data.audit_scaled_first_q_row {P} (D : Data P)
    {l : ℕ} [Fact l.Prime] [iota : PadicPlace l] {ϑ : D.MFoldTwist}
    (q : ℚ) (J : ℕ) (φ : D.ramifiedColumns) (s : D.G) (C : ℝ)
    (h : ∀ Ψ, Data.IsGoodDatum ϑ Ψ →
      GaugeLe 1 C (D.Bμ ϑ Ψ ((l : ℂ)^J • φ)))
    (hm : ‖ιₚ (q : ℂ)‖ * C ≤ 1) :
    D.Θ ϑ ((l : ℂ)^J • ((q : ℂ) • D.projectedPoincare s φ)) ∈ integralForms iota := by
  have H := D.urt_scaled_projectedPoincare_integral
    (ϑ := ϑ) (q : ℂ) ((l : ℂ)^J • φ) (fun Ψ G ↦ by
      refine ⟨⟨⟩, fun g ↦ ?_⟩
      erw [weylGauge_smul]
      exact (mul_le_mul_of_nonneg_left (h Ψ G g) (norm_nonneg _)).trans hm) s
  simpa only [map_smul, smul_smul, mul_comm] using H

lemma Data.audit_scaled_first_q_tail {P} {D : Data P} {k : ℕ}
    (q : ℚ) (J : ℕ → ℕ) (s : Fin k → D.G)
    (φ : Fin k → D.ramifiedColumns) {z : Fin k → D.rows}
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    {B : ℝ} (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ)*log l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) (ϑ : D.MFoldTwist),
      l.Coprime ϑ.levelNorm → ∀ i, ∃ C : ℝ,
        (∀ Ψ, Data.IsGoodDatum ϑ Ψ →
          GaugeLe 1 C (D.Bμ ϑ Ψ ((l : ℂ)^J l • φ i))) ∧
        ‖ιₚ (q : ℂ)‖ * C ≤ 1) :
    D.IndexLe z (k*B) := by
  apply Data.urt_indexLe_fixed_power_tail J budget
  intro l _ ι ϑ hc i
  obtain ⟨C,h,hm⟩ := H l ι ϑ hc i
  rw [hz i]
  exact D.audit_scaled_first_q_row q (J l) (φ i) (s i) C h hm


lemma Data.urt_indexLe_scaled_first_hybrid {P} {D : Data P} {n k : ℕ}
    {y : Fin n → D.rows} {z : Fin k → D.rows} {A B : ℝ}
    (hy : D.IndexLe y A)
    (q : ℚ) (J : ℕ → ℕ) (s : Fin k → D.G)
    (φ : Fin k → D.ramifiedColumns)
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ)*log l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) (ϑ : D.MFoldTwist),
      l.Coprime ϑ.levelNorm → ∀ i, ∃ C : ℝ,
        (∀ Ψ, Data.IsGoodDatum ϑ Ψ →
          GaugeLe 1 C (D.Bμ ϑ Ψ ((l : ℂ)^J l • φ i))) ∧
        ‖ιₚ (q : ℂ)‖ * C ≤ 1) :
    D.IndexLe (Sum.elim y z ∘ (finSumFinEquiv : Fin n ⊕ Fin k ≃ Fin (n+k)).symm)
      (A + k * B) :=
  Data.urt_indexLe_join hy (Data.audit_scaled_first_q_tail q J s φ hz budget H)

open Lean in
run_cmd do
  for n in #[``Data.audit_scaled_first_q_row,``Data.audit_scaled_first_q_tail,``Data.urt_indexLe_scaled_first_hybrid] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "SCALED_FIRST missing body {n}"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "SCALED_FIRST unexpected axiom {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "SCALED_FIRST unexpected short_forms shortcut"
  let a := ((← getConstInfo ``Data.audit_scaled_first_q_row).value? (allowOpaque := true)).get!
  let b := ((← getConstInfo ``Data.audit_scaled_first_q_tail).value? (allowOpaque := true)).get!
  unless a.getUsedConstants.contains ``Data.urt_scaled_projectedPoincare_integral &&
    b.getUsedConstants.contains ``Data.audit_scaled_first_q_row &&
    b.getUsedConstants.contains ``Data.urt_indexLe_fixed_power_tail do
    throwError "SCALED_FIRST missing direct dependency"
  let c := ((← getConstInfo ``Data.urt_indexLe_scaled_first_hybrid).value? (allowOpaque := true)).get!
  unless c.getUsedConstants.contains ``Data.urt_indexLe_join &&
    c.getUsedConstants.contains ``Data.audit_scaled_first_q_tail do
    throwError "SCALED_FIRST hybrid missing direct dependency"
  logInfo "SCALED_FIRST_GUARDS_OK"

#print axioms Data.audit_scaled_first_q_row
#print axioms Data.audit_scaled_first_q_tail

#print axioms Data.urt_indexLe_scaled_first_hybrid
