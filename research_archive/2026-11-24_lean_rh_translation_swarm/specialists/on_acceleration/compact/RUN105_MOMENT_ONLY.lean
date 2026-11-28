import New.Filling.Moments
import Lean

/-!
# RUN105 acceleration — isolate the native B3 moment replay from B4 assembly
28 November 2026. SOURCE-MATCHED / PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
SWARM/HANDOFF/EXPANSION and AGENTS read; latest peer commits
d217e588 (all-record scalar audit), 01220fcf (terminal graph guards),
a876bb16 (count selector repair), 8a7dc40c (B4 row mass junction),
9c6085d8 (B3 two-energy path), 7ca13866 (prefix fixer) inspected
at commit-summary level, first three at diff level.

Actual bottleneck: RUN101 imports New.Filling.FillingTheorem despite
its first two roots being generic on Filling, not Data. The math
lane d217e588 reports local compact cache lacks the built FillingTheorem
and a fresh worktree failed for disk space. This blocks testing even
the generic B3 energy extraction. Native FillingTheorem (blob
801448ae9b895babd0d69dc4f7967d86eb006e76) imports Moments,
UnfoldingStages and RowDimension. Native Moments (blob
ec2cb964ede0d5eeae41a077dc6dbfface9c0444) already contains the
exact normalization hu and sum_le_of_positive_type; it imports
OneDeterminant, BadShare, CrudeEnergy and FiniteSystem. The generic
energy proof needs no Data-level row dimension, unfolding, C2,
selected-prime, or endpoint declaration. The isolated stage below
retains EXACTLY the two RUN101 proof bodies and statements, with the
earlier import replaced by New.Filling.Moments. It does not replace
any primitive moment estimate.

Mathematical interface: for the same unitary realization Q and
positive c, normalize P by a real t with t^2=(c*nu)^(-1).
The Gram identity is <u(a),u(b)>=E({a^-1*b}); energy is additive
over disjoint singleton supports. Apply sum_le_of_positive_type at
A=empty, obtaining sum_s E({s}) <= (1+9/b^4) mainEnergy.
Every hypothesis of RUN101's generic statement retained. The local
stage deliberately does not include the later Data realization or
reserve comparison: the latter requires the actual Data fit,
Petersson realization, positivity and scale guards, retained in
RUN101. No claim that the import reduction removes any mathematical
supplier at the root or that it accelerates runtime before measurement.

Actual source checks: authenticated RUN101 blob
3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6 and native Moments blob;
four native anchors present; exact extraction of both declarations,
4 missing/duplicated-boundary controls rejected. Native original
FillingTheorem imports read, native OneDeterminant dyadSum and
inner_dyadSum checked, SchurTest energy definition checked.
Local lean/lake/elan unavailable. No native engine, kernel or graph
execution. RUN109 status and result receipt returned 404 at inspection;
no success or failure inferred. Actual older count budget receipt
9ad4f72573d9e6e27a98e4371eecd8d9719fac17 fetched: RUN94 exit 0,
old count/guarded candidate failures; newer repairs separate.
Do not duplicate the preferred RUN109 job or the peer B3 rebuild.

Use this file as Run105MomentOnly in an authenticated Moments cache,
without importing Run101NativeEnergy (same declaration names).
On success, the Data-only suffix of RUN101 may be staged separately:
import Run105MomentOnly and New.Filling.FillingTheorem, preserve
everything from the unique 'open Filling Module Submodule' line
onward, and retain its original four-root guard. Do not import the
original unsplit module simultaneously. This preserves exact Data
statements and avoids re-elaborating the generic proof while debugging
the Data adapter. This is a build-frontier isolation, not an endpoint
rewrite or a new RH result. Preserve original graphs and obligations.

RESUME HERE: compile THIS generic two-root module alone in the
retained authenticated native Moments workspace; record first actual
diagnostic or kernel exit/standard axioms, then use the existing
constructor-inclusive exporter to audit both roots before staging
the Data suffix. No new cold build. HANDOFF Landau / integration /
kernel / audit. RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Module Classical Complex EuclideanSpace Finset Fint Fintype InnerProductSpace Matrix
  MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling

variable {E} [Field E] [CMType E] {𝔰} {S : Filling E 𝔰}
  [ok : S.IsAdmissible] {V} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

lemma run101_energy_singleton_sum (Ω : Set S.GRes) :
    ∑ s with s ∈ Ω, energy (S.amplitudeSum .univ) ({s} : Set S.GRes) =
      energy (S.amplitudeSum .univ) Ω := by
  classical
  have hsingle (s : S.GRes) :
      energy (S.amplitudeSum .univ) ({s} : Set S.GRes) =
        ∑ c : S.Classes, ∑ c' : S.Classes,
          ‖S.amplitudeSum .univ c s c'‖ ^ 2 / S.unipCovolume ^ 2 := by
    simp [energy, sum_filter]
  simp only [hsingle, energy]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro c hc
  rw [Finset.sum_comm]

lemma Fits.run101_global_energy_of_realization [WeilData E] {c}
    [Module.Finite ℂ V] {ρ : Representation ℂ S.GRes V}
    (hρ : ∀ s x y, ⟪ρ s x, ρ s y⟫_ℂ = ⟪x, y⟫_ℂ)
    {Q : EuclideanSpace ℂ (_ × _) →ₗ[ℂ] V}
    (hQ : ∀ s x y, ⟪ρ s (Q (.single y 1)), Q (.single x 1)⟫_ℂ =
      ofReal c * S.amplitudeSum .univ x.1 s y.1 (x.2, y.2))
    (hc : 0 < c) :
    ∑ s : S.GRes, energy (S.amplitudeSum .univ) ({s} : Set S.GRes) ≤
      (1 + 9 / S.b ^ 4) * S.mainEnergy := by
  classical
  obtain ⟨t, ht⟩ := (isSquare_iff.2 (mul_pos hc S.unipCovolume_pos).le).inv
  let P := t • Q
  have hu a b x y : ⟪ρ b (P (.single y 1)), ρ a (P (.single x 1))⟫_ℂ =
      S.amplitudeSum .univ x.1 (a⁻¹ * b) y.1 (x.2, y.2) /
        S.unipCovolume := hρ a⁻¹ .. ▸ by
    simp [← End.mul_apply, ← map_mul, P, ← mul_assoc, ← ofReal_mul, ← ht, hQ, field, hc.ne']
  let u (s : S.GRes) := dyadSum (stdOrthonormalBasis ℂ V)
    (fun x ↦ ρ s (P (.single x 1)))
  have htype : ∀ a b, ⟪u a, u b⟫_ℂ =
      (energy (S.amplitudeSum .univ) ({a⁻¹ * b} : Set S.GRes) : ℂ) := by
    intro a b
    simp only [u, inner_dyadSum, hu]
    simp [energy, sum_filter, norm_div, abs_of_pos S.unipCovolume_pos,
      norm_sq_eq, sum_prod_type, sum_div, div_pow,
      @sum_comm S.Classes _ S.BesselCoord]
  have h := sum_le_of_positive_type (S := S)
    (Θ := fun s ↦ energy (S.amplitudeSum .univ) ({s} : Set S.GRes))
    (fun _ ↦ by unfold energy; positivity) u htype ∅
    (fun _ ↦ ⟨⊤, 1, by simp⟩)
    (fun Ω ↦ (run101_energy_singleton_sum (S := S) Ω).le) nofun
  simpa using h

end Filling

#print axioms Filling.run101_energy_singleton_sum
#print axioms Filling.Fits.run101_global_energy_of_realization

open Lean in
run_cmd do
  for (root, req) in #[
    (``Filling.run101_energy_singleton_sum, #[]),
    (``Filling.Fits.run101_global_energy_of_realization,
      #[``Filling.sum_le_of_positive_type, ``inner_dyadSum,
        ``Filling.run101_energy_singleton_sum])] do
    let i ← getConstInfo root
    let some v := i.value? (allowOpaque := true) | throwError "RUN105 missing proof {root}"
    let deps := v.getUsedConstants
    unless req.all (fun n => deps.contains n) do
      throwError "RUN105 missing required supplier {root}"
    for bad in [`Filling.Fits.exists_translate_finrank_comap_le,
        `Data.ramifiedColumns_fill_rows, `Data.finrank_rows_le_mass,
        `Data.run101_global_energy, `star_inequality, `New.grh, `riemannHypothesis] do
      if deps.contains bad || i.type.getUsedConstants.contains bad then
        throwError "RUN105 forbidden direct dependency {root}: {bad}"
    unless (← collectAxioms root).all (fun n =>
      #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
      throwError "RUN105 unexpected axiom {root}"
  logInfo "RUN105_MOMENT_ONLY_GUARDS_OK"
