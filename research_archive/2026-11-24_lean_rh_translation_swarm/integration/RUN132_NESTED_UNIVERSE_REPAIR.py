#!/usr/bin/env python3
"""RUN132 exact nested basis continuation, 29 November 2026.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Actual run 46265323836 / artifact 15311857975 (status 9ef907f1ecb2b997ca14275d37ce5ee9495096e8, rc1, 894.62s): downloaded ZIP and independently hashed compiler JSON 7e53da8d32f689ee789d7c42b5f529d31daa873fb9355c6249d946646f5992bd, nested log 6c182851c8e12267e4d36c88c872d2b60ca0dd0c12c0cec8686ac7943dc41163, source df5e001a1b01225136f670efa1763fe20ed6808f66c3444395462df1ac791fc0 against manifest. Tail exit 0 in 11.94s, guard and all three standard axiom probes true. Nested exit 1 in 12.94s: lines 33 (simp changes instance/subtype), 42 (invalid W.subtype.injective), 44 (universe Type 0 helper). Its three probes include sorryAx. No terminal graph. Source-matched repair: explicit subtype carrier and definitional composition, typed injectivity, direct span-map transport, inline pinned OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 quotient extension proof at original universe. Same generic theorem, downstream declarations, probes, masks and frozen roots; no new premise or basis vector. Reject changing public universe, arbitrary linear combinations, tail rework and bigger heartbeat. No local Lean/rh_scan/prune/auto run; new candidate NOT native verified. All human A1–C3 gaps OPEN; no retirement or general O(N) claim.
"""
from pathlib import Path
import RUN132_TAIL_BRANCH_REPAIR as parent

HERE = Path(__file__).resolve().parent
q = parent.q
OLD = "  let U : Set W := Subtype.val ⁻¹' Z\n  let y' : Fin (finrank ℂ (span ℂ Y)) → W :=\n    fun i ↦ ⟨y i, subset_span (inc (hy i))⟩\n  have iy' : LinearIndependent ℂ y' := .of_comp W.subtype (by simpa [y'] using iy)\n  have image : W.subtype '' U = Z := by\n    ext v\n    constructor\n    · rintro ⟨w, hw, rfl⟩\n      exact hw\n    · intro hv\n      exact ⟨⟨v, subset_span hv⟩, hv, rfl⟩\n  have sp : span ℂ U = ⊤ := by\n    apply Submodule.map_injective_of_injective W.subtype.injective\n    rw [Submodule.map_span, image, Submodule.map_top, Submodule.range_subtype]\n  obtain ⟨k, z', hz', iz', dim⟩ := exists_extend_basis_of_span_eq_top iy' sp\n  let z : Fin k → V := W.subtype ∘ z'\n  have iz : LinearIndependent ℂ (Sum.elim y z) := by\n    have H := iz'.map_injOn W.subtype W.subtype.injective.injOn\n    convert H using 1\n    ext j\n    cases j <;> rfl"
NEW = "  let U : Set ↥W := Subtype.val ⁻¹' Z\n  let y' : Fin (finrank ℂ ↥(span ℂ Y)) → ↥W :=\n    fun i ↦ ⟨y i, subset_span (inc (hy i))⟩\n  have hsub : Function.Injective (W.subtype : ↥W →ₗ[ℂ] V) := Subtype.val_injective\n  have iy' : LinearIndependent ℂ y' := by\n    apply LinearIndependent.of_comp W.subtype\n    change LinearIndependent ℂ y\n    exact iy\n  have image : W.subtype '' U = Z := by\n    ext v\n    constructor\n    · rintro ⟨w, hw, rfl⟩\n      exact hw\n    · intro hv\n      exact ⟨⟨v, subset_span hv⟩, hv, rfl⟩\n  have sp : span ℂ U = ⊤ := by\n    have hm : (span ℂ U).map W.subtype = (⊤ : Submodule ℂ ↥W).map W.subtype := by\n      rw [Submodule.map_span, image, Submodule.map_top, Submodule.range_subtype]\n    apply top_unique\n    intro w hw\n    have hmem : W.subtype w ∈ (⊤ : Submodule ℂ ↥W).map W.subtype :=\n      Submodule.mem_map.mpr ⟨w, hw, rfl⟩\n    rw [← hm] at hmem\n    obtain ⟨w', hw', he⟩ := Submodule.mem_map.mp hmem\n    exact (hsub he) ▸ hw'\n  -- The pinned helper is restricted to Type 0. Inline its quotient proof\n  -- at the original universe, preserving the complete public statement.\n  have extend : ∃ k (z' : Fin k → ↥W), (∀ a, z' a ∈ U) ∧\n      LinearIndependent ℂ (Sum.elim y' z') ∧\n      finrank ℂ ↥W = finrank ℂ ↥(span ℂ Y) + k := by\n    choose w a _ j using exists_fun_fin_finrank_span_eq ℂ ((span ℂ (Set.range y')).mkQ '' U)\n    choose z' hz e using a\n    exists _, z', hz, (linearIndependent_span iy').sumElim_of_quotient z' (funext e ▸ j :)\n    rw [span_image, sp, ← range_eq_map, range_mkQ, ← finrank_quotient_add_finrank,\n      finrank_span_eq_card iy']\n    simp\n    lia\n  obtain ⟨k, z', hz', iz', dim⟩ := extend\n  let z : Fin k → V := W.subtype ∘ z'\n  have iz : LinearIndependent ℂ (Sum.elim y z) := by\n    have H := iz'.map_injOn W.subtype hsub.injOn\n    convert H using 1\n    ext j\n    cases j <;> rfl"

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "9bdc4c7de786114b820cb285c4cc7028817473c8", "parent drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTNestedHybridFamily"]
    q.req(len(matches) == 1, "nested stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "d0efb13078a11f5c35c8b628ef73f6fbde023416", "failed source drift")
    old = src.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "nested body drift")
    repaired = old.replace(OLD, NEW, 1)
    q.req(repaired.replace(NEW, OLD, 1) == old, "nonlocal change")
    q.req(old.split("  classical")[0] == repaired.split("  classical")[0], "header changed")
    q.req(old.split("/-- Exact family existence")[1] == repaired.split("/-- Exact family existence")[1], "consumers/guards changed")
    q.req(stage["guard"] == "URT_HYBRID_FAMILY_GUARDS_OK" and stage["probes"] == ["urt_nested_short_basis","Data.urt_hybrid_family_of_sets","Data.urt_hybrid_star_of_sets"], "probe drift")
    dst = HERE / "_RUN132_STAGED" / "URTNestedHybridFamily.lean"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(repaired, encoding="utf-8")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line", "run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# Executed connector checks: {"parent":true,"source":true,"unique":true,"reverse":true,"header":true,"consumers":true,"noDuplicate":true,"priorRegistered":true,"changed":true}
# RESUME HERE: inspect compute/rh-compact-run132-nested-universe-repair-20261129/status.json
# and the first actual nested/caller diagnostic or all terminal masks.
# HANDOFF manager/editor/audit. Do not register duplicate.
