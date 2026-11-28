import New.Columns.LocalStatement
import Mathlib.Topology.Instances.Matrix
import Mathlib.Topology.Algebra.Constructions
import Mathlib.Topology.Algebra.Field

/-!
RUN78 — norm-free local GL openness at the actual A1 marked-frame supplier.
28 November 2026. HUMAN DERIVED / PREPARED; no native Lean verification.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Current mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/continuity/SWARM/HANDOFF/EXPANSION inspected; recent peer commits
3992d6d2 (graph quotient and height), 228b1f2e (product/finite-system
bottom), f3ab7b20 (energy class grid), b2b16cd4 (C budget/sign)
do not replace this A1 local supplier.

RUN77's pending open subgroup proof invoked Units.isOpenMap_val with
a scoped operator norm on the local matrix ring. That theorem requires
NormedRing and HasSummableGeomSeries, and compatibility of the inferred
matrix topology with the existing native Kw topology must be checked.
No actual native error for RUN77 yet: this is a premise/dependency
weakening at its one open-map supplier, not a claimed compiler diagnosis.
Neither a norm nor completeness is needed. Over any Hausdorff (indeed
T1) topological field F:
  range(val : GL_n(F) -> Mat_n(F)) = {X | det X != 0}.
The right-hand set is open by continuity of determinant. At each unit
matrix X, the map X -> X^(-1) is continuous at X, since
  X^(-1) = (det X)^(-1) adj(X)
and scalar inversion is continuous at det X != 0. This inverse agrees
with the unit's inverse on the range. The unit topology is induced by
the pair (X,X^(-1)), so val is an embedding and has open range, hence
an open map. This also works for empty n (det=1); no Nonempty n premise.
Use precisely the same local open set and density argument as RUN77.
No added premise at the original A1 supplier: local field topology is
already in the native setup; the generic helper has only field,
topological ring, scalar inverse continuity, T1 and Fintype hypotheses.
This is not a claim that any transitive dependency is removed globally.

Pinned Mathlib source anchors verified by connector:
 Mathlib/Topology/Algebra/Constructions.lean 8a710203f1db9dde71215bd2d9a84ad9881699b8 (lemma isEmbedding_val_mk').
 Mathlib/Topology/Instances/Matrix.lean a0a3ed020a77d174483622f1276b69f7173b4c9a (theorem continuousAt_matrix_inv).
 Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean ed214e519f9c71ca72817ab8e78108c833721177 (theorem coe_units_inv).
 Mathlib/Algebra/GroupWithZero/Units/Basic.lean 2f646d87fae7e4f7219c2ddac7313976fadf9f5d (theorem Ring.inverse_eq_inv').
 Mathlib/LinearAlgebra/Matrix/GeneralLinearGroup/Defs.lean fe21199c119675c394288c9c7f3ccb3542f8eff2 (lemma det_ne_zero).
 Mathlib/Analysis/Normed/Ring/Units.lean feff14e74966a14ad601c75d8df9688f4a967eb4 (theorem isOpenMap_val).
Native Lib/Adelic/Adeles/LocalComponents.lean bae4e852f02d8f66cb3bbba5fe0e4eabab644555
isOpen_Kw; Lib/Adelic/Adeles/AdeleTopology.lean 4ef9cd90918e4a0bae2e3d42e99c29cad9da8aa2
and Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd.
RUN77 blob 65488bf1ebca9cffb96ebf5b598d00334fc28cf9.
Actual source controls: 6/6 pinned Mathlib blob/unique anchors matched;
the replacement local theorem is byte-identical to RUN77 after
reversing only its name, open-map supplier and axiom probe name;
3/3 missing/duplicated anchor controls rejected. Local command -v
lean/lake returned no executable. No native engine execution or graph
result claimed. RUN75 remains present once in registry
ac65e7a5b764ddd7a737fcd758a218e6c6f8ec59; its status, result and graph
paths returned 404 at inspection; do not duplicate its queue. No Main.
No axioms claimed until actual #print axioms and constructor-inclusive
graph receipts. All previous variants and failed executions retained.

RESUME HERE: compile this norm-free standalone local supplier (the
same exact A1 signature as RUN77) in the authenticated retained compact
workspace with lake env lean --tstack=400000 <this file>; inspect its
actual compiler and axiom output before substituting into RUN76 and
running the existing eight-root graph and rh_scan/prune/auto frontier
audit. First reuse any accepted RUN75 receipt, if available; do not
rebuild unrelated modules or change the protected workflow.
HANDOFF integration/theta/acceleration/audit. A1/star/RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 3000000
open Matrix GeneralLinearGroup Topology

/-- No matrix norm or geometric series is needed for openness of GL. -/
private lemma run78_matrix_units_open {F n : Type*} [Field F]
    [TopologicalSpace F] [IsTopologicalRing F] [ContinuousInv₀ F]
    [T1Space F] [Fintype n] :
    IsOpenMap (Units.val : GL n F → Matrix n n F) := by
  classical
  have hInv (u : GL n F) :
      ContinuousAt (Inv.inv : Matrix n n F → Matrix n n F) u.val := by
    apply continuousAt_matrix_inv
    rw [Ring.inverse_eq_inv']
    exact continuousAt_inv₀ u.det_ne_zero
  have hEmbed : IsEmbedding (Units.val : GL n F → Matrix n n F) :=
    Units.isEmbedding_val_mk' (f := Inv.inv)
      (fun _ ⟨u, hu⟩ ↦ hu ▸ (hInv u).continuousWithinAt)
      (fun u ↦ (Matrix.coe_units_inv u).symm)
  have hRange : Set.range (Units.val : GL n F → Matrix n n F) =
      {X : Matrix n n F | X.det ≠ 0} := by
    ext X
    constructor
    · rintro ⟨u, rfl⟩
      exact u.det_ne_zero
    · intro hX
      exact ⟨GeneralLinearGroup.mkOfDetNeZero X hX, rfl⟩
  have hOpen : IsOpen (Set.range (Units.val : GL n F → Matrix n n F)) := by
    rw [hRange]
    have hzero : IsClosed ({0} : Set F) := isClosed_singleton
    have hdet : Continuous (fun X : Matrix n n F => X.det) :=
      continuous_id.matrix_det
    exact hzero.isOpen_compl.preimage hdet
  exact (show IsOpenEmbedding (Units.val : GL n F → Matrix n n F) from
    ⟨hEmbed, hOpen⟩).isOpenMap

lemma kernelRun78_local_double_integral {E : Type*} [Field E] [NumberField E]
    {n : Type*} [Fintype n] (w : FinPlace E) (A d : GL n (LocField w))
    (hA : A ∈ Kw n w) :
    ∃ g : GL n E,
      g.map (algebraMap E (LocField w)) ∈ Kw n w ∧
      d⁻¹ * (A⁻¹ * g.map (algebraMap E (LocField w))) * d ∈ Kw n w := by
  classical
  let f : E →+* LocField w := algebraMap E _
  let K : Set (GL n (LocField w)) := Kw n w
  let Y : GL n (LocField w) → GL n (LocField w) :=
    fun X => d⁻¹ * (A⁻¹ * X) * d
  let U : Set (GL n (LocField w)) := K ∩ Y ⁻¹' K
  have hK : IsOpen K := isOpen_Kw (n := n) w
  have hY : Continuous Y := by dsimp [Y]; fun_prop
  have hU : IsOpen U := hK.inter (hK.preimage hY)
  have hAU : A ∈ U := by
    change A ∈ Kw n w ∧ d⁻¹ * (A⁻¹ * A) * d ∈ Kw n w
    exact ⟨hA, by simp⟩
  let val : GL n (LocField w) → Matrix n n (LocField w) := Units.val
  have hOpen : IsOpenMap val := run78_matrix_units_open
  have hImage : IsOpen (val '' U) := hOpen U hU
  have hDense : DenseRange (fun B : Matrix n n E => B.map f) :=
    DenseRange.piMap fun _ => DenseRange.piMap fun _ => w.denseRange_algebraMap E
  obtain ⟨B, V, hV, he⟩ := hDense.exists_mem_open hImage
    ⟨val A, A, hAU, rfl⟩
  have hBdet : B.det ≠ 0 := by
    intro hz
    apply V.det_ne_zero
    change V.val = B.map f at he
    rw [he, ← RingHom.map_det, hz, map_zero]
  let g : GL n E := GeneralLinearGroup.mkOfDetNeZero B hBdet
  have hEq : g.map f = V := by
    apply Units.ext
    change B.map f = V.val
    exact he.symm
  refine ⟨g, ?_⟩
  rw [hEq]
  exact hV


#print axioms kernelRun78_local_double_integral
