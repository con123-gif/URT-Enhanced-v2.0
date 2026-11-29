import Lib.General.Algebra.FittingDuality

/-!
29 November 2026. PREPARED, NOT ELABORATED. Continuation of human direct
Fitting duality proof 105df5fea51a12bdc1b02c71f38b40da2d4e158f.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Native FittingDuality blob 50c522f409cc0214163df1d26b77aede4aa8100a.

The direct human proof can reuse fittingIdeal.triangle instead of
formalizing a new multilinear determinant expansion. The following
bridge isolates the finite-lattice extraction still required. It
does not import or call fittingIdeal.exists_cost_le_relLength.

Actual graph navigation: downloaded RUN119 artifact 15298799303,
ZIP SHA256 439a0926350c72f0e007437c2d5e89da84f1753f13221c5c75025c11779d6eab,
decompressed graph 0c05b2c19c198d4dc1f3b9f99549d5bbfa3472fb031297ec0bcfdc813d2c4adb.
Executed Python scipy CSR BFS (sandbox rh_fitting_route.py SHA256
f2b36b3e3e45e4df946ef2b22067f94ecbfd455f1ae8e8761e2cfe9ecb3e9100;
results 336461b56d2cf4d4834e7a7438a2b7be2d20575d056013d664f812993647ae99).
208021 union records; 8574472 unique nonself adjacency edges in the
projection, not official multiplicity-inclusive count. Same root
run119_a2_b4_paired_relative_zeta_line reaches 207937, zero missing.
Remove only VALUE constants not also present in retained type,
constructor, recursor, literal, projection, parent or other structural
fields. Each cut independent, assumes no new proof edges:

target                                    old value-only edges   hypothetical unreachable
fittingIdeal.exists_cost_le_relLength       218                    4
exists_mem_fittingIdeal_block               235                   20
ribet_first_order                           957                   96
ribet_columns                              1098                 1860
exists_rows_addVal_det_le                   239                    5
exists_matrix_addVal_det_le_length           308                   10
mem_of_forall_form_eq_zero                   90                    2
fittingIdeal.triangle                        70                    3
fittingIdeal.mul_mem_of_smul_mem             122                    3

The first cut retains the original declaration itself and exposes
exactly AddValuation.map_one,
fittingIdeal.exists_cost_le_relLength._simp_1_6,
fittingIdeal.exists_cost_le_relLength.match_1_1,
fittingIdeal.exists_cost_le_relLength.match_1_7.
Its only live direct caller is exists_mem_fittingIdeal_block.
These are hypothetical body cuts, not actual global retirement.
Shared algebra remains live. No new native execution; lean/lake
not on PATH in this session. The complete direct lemma still
requires the finite DVR annihilator/lattice extraction proved
in the human note; the bridge below is deliberately conditional
on its explicit outputs. Do not assert this file passes.
-/

namespace RHDirectFitting

open Submodule Finset

/-- Pay all finite lattice generators once using the existing triangular
Fitting lemma. No new induction over arbitrary R-submodules. -/
theorem cost_of_finite_generators {O R ι : Type*}
    [CommRing O] [CommRing R] [Algebra O R] [Fintype ι]
    {k : ℕ} (N : Submodule R (ι → R))
    (w : Fin k → ι → R) (r : Fin k → O)
    (h : ∀ j, algebraMap O R (r j) • w j ∈ N) :
    ∃ K ≥ N, (∀ j, w j ∈ K) ∧
      ∀ d ∈ fittingIdeal K, (∏ j, r j) • d ∈ fittingIdeal N := by
  classical
  obtain ⟨K, hK, hw, hcost⟩ :=
    fittingIdeal.triangle (N := N) (I := (Finset.univ : Finset (Fin k)))
      (v := w) (fun j => algebraMap O R (r j))
      (by
        intro j hj K hK _
        exact hK (h j))
  refine ⟨K, hK, ?_, ?_⟩
  · intro j
    exact hw (by simp)
  · intro d hd
    simpa [Algebra.smul_def, map_prod, mul_comm] using hcost d hd

/-- The actual abstract interface, conditional only on the finite-lattice
extraction. The latter is the outstanding native formalization, not a
new premise of the proposed final replacement. -/
theorem cost_of_extracted_lattice {O R G n ι : Type*}
    [CommRing O] [DVR O] [CommRing R] [Algebra O R]
    [Fintype n] [Fintype ι]
    (Φ : (n → O) →ₗ[O] ι → R) (z : G → n → O)
    (N : Submodule R (ι → R)) (p : O)
    (V : Submodule O (G → Unit → QuotSpan p))
    {k : ℕ} (w : Fin k → ι → R) (r : Fin k → O)
    (h : ∀ j, algebraMap O R (r j) • w j ∈ N)
    (hc : IsDiscreteValuationRing.addVal O (∏ j, r j) ≤
      relLength (formsMod Φ z N p) V)
    (hspan : ∀ v : n → O,
      (∀ Ψ : (n → O) →ₗ[O] Unit → QuotSpan p,
        Ψ ∘ z ∈ V → Ψ v = 0) →
      ∃ a : Fin k → R, Φ v = ∑ j, a j • w j) :
    ∃ c : O, ∃ K ≥ N,
      IsDiscreteValuationRing.addVal O c ≤ relLength (formsMod Φ z N p) V ∧
      (∀ ⦃v⦄, (∀ Ψ : (n → O) →ₗ[O] Unit → QuotSpan p,
        Ψ ∘ z ∈ V → Ψ v = 0) → Φ v ∈ K) ∧
      ∀ d ∈ fittingIdeal K, c • d ∈ fittingIdeal N := by
  classical
  obtain ⟨K, hKN, hw, hcost⟩ := cost_of_finite_generators N w r h
  refine ⟨∏ j, r j, K, hKN, hc, ?_, hcost⟩
  intro v hv
  obtain ⟨a, ha⟩ := hspan v hv
  rw [ha]
  exact K.sum_mem (fun j _ => K.smul_mem (a j) (hw j))

#check fittingIdeal.triangle
#check fittingIdeal.exists_cost_le_relLength
#check exists_matrix_addVal_det_le_length
#print axioms cost_of_finite_generators
#print axioms cost_of_extracted_lattice
end RHDirectFitting

/- RESUME HERE: formalize L=Phi^{-1}N, D=ann(L/pE),
H=(Psi |-> Psi comp z)^{-1}(V) inside D, M=ann(H) preimage.
Smith basis of L in M supplies w,r; length(M/L)=relLength(formsMod,V)
by finite DVR perfect duality and first isomorphism theorem.
Use cost_of_extracted_lattice, elaborate both bridge lemmas,
compare complete native statement and #print axioms, replace both
calls in exists_mem_fittingIdeal_block and check actual graph.
Prefer no competing build while rank continuation active. Because
the specific cut is small, prioritize the deep arithmetic suppliers
of ribet_columns for larger gains rather than repeatedly optimizing
this abstract helper. No claim of 1860 actual deletions or RH closure. -/
