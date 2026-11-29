# RUN126 — actual common-q caller acceptance; forward Fourier timeout (29 November 2026)

Status: PARTIAL / shared terminal replay failed on timeout, not on a reported mathematical or type mismatch. Manuscript remains conditional. Handoff to integration, audit and mathematics; do not launch a duplicate cold replay.

## Actual receipt (not the outer Actions conclusion)

Run 46241500852, `compute/rh-compact-run132-same-q-terminal-20261129/status.json` on cathedral-research-state, blob 0d0e63982cc5d25d85f5a9dc1f5aa4412b019b7b: returncode 1, elapsed 4336.61 s, first failed phase run92. `outputs/run92.log` 7780b25a384f332145a48ebaccde01aa23adbc50 narrows to URTLevelDirection. `outputs/run92/run92_squared_star_results.json` f5ee8bebdd0f2eb2b730dd5c2115f49612612680: 35 of 36 recorded stages rc0, URTLevelDirection rc124 after 3600.25 s; its log 6616ebade14bec0eabf1d95b9a89506c8750b9cd contains only TIMEOUT: bounded targeted job. No terminal graph or acceptance of the subsequent rank/tail assembly; human_assembly_verified=false, full_RH_replay=false, all_requested_checks_ok=false.

**Actual same-q prefix/short-only proof replacements succeeded** in 19.31 s: URTCommonQSplit.log 4c9702d594faa62539da83069fd40e8e0cc29cf8 contains COMMON_Q_SPLIT_GUARDS_OK, RUN132_URTCommonQSplit_SUPPLIER_TYPES_OK and RUN132_URTCommonQSplit_DIRECT_GUARDS_OK, axiom audit true, all three original split/rejoin types report only propext, Classical.choice, Quot.sound. The object SHA256 is ab4eb3fc106afce91682329e6fff6b4ea0483e0ec633a52ab2498d2dbf28e54a. Run92Transport and URTLevelScalarNormRepair also rc0 and guard true. Thus the actual marked-prefix replacement and zero-power short-span substitutions now compile together; keep the *same* rational q and all exact original premises. This is local caller acceptance, not terminal removal of old A1/A2 suppliers. The accepted older family terminal remains frozen.

## Exact current bottleneck and human manuscript delta

Pinned source New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 gives Data.gaugeLe_Bmu_at_N with r : φ ∈ D.ramifiedColumns and hφ : F^(ϱ+1)φ ∈ integralFormsAt D.Column (D.diagPointN 0). Pinned New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a gives the selected integralRamified condition at 1, for every prime and every local place. The accepted scalar cap (RUN118, source 001b342b3e7b40156ae21fa129ee5fa96d66371e) is for j : ℕ and φ : D.Stage 0, with φ integral at 1, and proves N^((j+1)fa) F^jφ integral at diagPointN 0.

Let ψ=N^Jφ for J=(ϱ+2)fa, with the SAME selected ramified column φ. Then ψ is ramified by scalar closure and
```
F^(ϱ+1)ψ = N^J F^(ϱ+1)φ ∈ integralFormsAt D.Column (diagPointN 0).
```
This follows by complex linearity and the accepted cap with j=ϱ+1, not by extracting a Fourier preimage. Apply the native gauge theorem at ψ, the same good datum and local place. It supplies N^(3mfb). This is the correct level branch feeding Data.urt_actual_prime_gauge, then Data.urt_integral_selected_tail_budget. Keep the nonsplit-first case split, q margin, integral recombinations, local place and twist conditions, actual primitive Fourier/Hecke bounds. No mathematical claim that the timeout disproves or proves the adapter.

## Source-matched repair suggestion for the existing shared stage, not a new theorem

The exact timed-out source is audit/2026-11-29_LEVEL_FOURIER_DIRECTION_AUDIT.lean blob 0a5d1bdd2bfd3a25197f5a0af91ce9783c517393 (same blob in receipt). Since no diagnostic locates the timeout inside its two declarations or axiom guards, do not assert a particular tactic is the cause. First put finite heartbeat and synthInstance limits around the two declarations, with per-declaration diagnostics and preserve original guards. Prefer explicit typed linear map and explicit argument instantiation over the broad elaboration of the original simpa/apply. Proposed proof-body substitutions only, uncompiled:

Replace the unique line
```lean
  simpa only [map_smul, Nat.add_assoc] using D.urt_fourier_scalar_cap h0 (D.ϱ + 1)
```
by
```lean
  let F : D.Stage 0 →ₗ[ℂ] D.Stage 0 := fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)
  change F ((D.N : ℂ) ^ ((D.ϱ + 2) * D.f * D.a) • φ.1.1) ∈
    integralFormsAt D.Column (D.diagPointN 0)
  rw [map_smul]
  exact D.urt_fourier_scalar_cap (φ := φ.1.1) h0 (D.ϱ + 1)
```
If necessary, explicitly unfold F at the final exact or use only the natural exponent identity (ϱ+1)+1=ϱ+2; do not assume simplifier success. For the second body avoid goal-directed apply:
```lean
  let ψ : D.ramifiedColumns := (D.N : ℂ) ^ ((D.ϱ + 2) * D.f * D.a) • φ
  have hF : (fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) ψ.1.1 ∈
      integralFormsAt D.Column (D.diagPointN 0) := by
    exact D.audit_level_scaled_fourier φ hφ
  exact D.gaugeLe_Bmu_at_N (l := D.isSplitLevel_nonInducedPlaces)
    (φ := ψ.1) G ψ.2 hF
```
If coercion elaboration reports a mismatch, use the exact explicit argument type reported by Lean; retain the native theorem and full declaration types. These snippets are proposed elaboration repairs, not validated source or mathematical replacements. The original stage is pinned; integration should stage a generated proof-body-only copy, update its stage hash and check original complete types/universe parameters, native guards and downstream graph. Never edit frozen source or protected workflows.

Executed connector string check: both original proof-body anchors unique, replacing and reversing recovers exact original bytes, both lemma header lines unchanged, all four missing/duplicate-anchor controls rejected. No local Lean/rh_scan/prune/reduce/auto/frontier execution. Actual native stage receipts above are independent evidence; do not label this suggestion PASS.

Adaptive choice: reject redoing accepted common-q or scalar cap, reject adding a preimage hypothesis, and reject a blind one-hour budget extension. Recompute after the first concrete failed stage; use existing shared artifacts where authenticated and rebuild descendants of the changed stage; no mixing contexts. Preserve original graphs and terminal audit masks; 35 local steps do not imply terminal success. No O(N) arbitrary proof-discovery claim.

Mission blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine 006ae266ebf2cac8db186f5730fe23d343e9cf94, ledger d6a123a4d0b738468406c8f888ac5f34a7ee9f11. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207. Five URT checkpoints fetched and frozen RUN109 workflow jobs confirmed success. Prior RUN125 common-q derivation now appears in canonical spine. Credit Alpöge, Sernau, Anthropic collaborators and Claude.

RESUME HERE: integration/audit repair URTLevelDirection in the single shared RUN132 chain, obtain a bounded declaration-level diagnostic or actual kernel success, then continue the already selected URTActualQMargin → URTActualPrimeGauge → URTActualTailBudget → nested rank → terminal audit. Theta retain the accepted common-q caller and inspect the next actual receipt. No additional isolated proof variant or supplier retirement.
