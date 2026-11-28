import New.Columns.LocalStatement

/-!
# RUN82 — remove the duplicate inverse-entry analysis at the actual marked parahoric caller
28 November 2026. HUMAN SOURCE-MATCHED reduction; Lean helper PREPARED only.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7 /
4cf51182430d4eb527a76c329ef1269d7fe6dc34 / 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Reviewed RUN81 candidate, RUN80 retained paths and peer f1abc81e,
cbe15af7, 5bc36ce5. RUN81 registry entry occurs once (registry blob
4ed3597b92a7dbf45c7aa196c5409f18d8799e0a); status/log/run71.json
all returned 404 on state branch. No terminal inference, no duplicate job.

Actual target: TwistedHeckeType.lean Columns.hasType_markOperator, its hP
supplier. Distinct from RUN67/77/78 determinant-continuity reductions
in the local approximation at the end of that theorem. The existing
hP proof establishes H by entrywise valuation and reindexing:
  H beta : (all entries of d^-1 jw(beta) d integral at l) iff beta in P.
It then repeats H on beta^-1 using mem_intGL and conj_inv.

Retain EXACT same W, q, j, jw, d, P, and H. For every beta in GL_k(W),
let g = j l (jw beta), D = j l d and C = D^-1 g D. The image of jw is
integral: the original hM and reindex_equiv establish the already-used
equivalence j l x in Kw iff x in jw.range (source hw', move it before
hP or derive it locally with the exact same proof). Since jw beta lies
in its own range, g lies in Kw, hence v(det g)=1.

Cancel BEFORE valuation:
  det C = det(D)^(-1) det(g) det(D) = det(g).
Consequently by mem_intGL_iff_det, C in Kw iff all entries of C are
integral. As j is entrywise algebraMap, v_algebraMap_eq_valuation
identifies this with the LEFT of H beta. Apply H ONCE, not H beta^-1.
The result is the identical hP with no new premises; the fact that
beta is already a unit matrix over W is essential. The parahoric
direction is unchanged (the upper off-block is in the maximal ideal
for D=diag(pi I_r,I); no transpose). This is not a claim that the
entire hP helper or upstream theorem has been replayed; the exact
caller integration must use j.map_mul/map_inv and the source valuation
map. H and its entrywise proof, all class reps, size/count, Hecke
and global weak-approximation suppliers remain. No graph edge claimed
removed transitively: inverse-related lemmas may survive elsewhere.

Source pins, 3/3 matched; 8/8 unique anchors matched:
- New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48,
  original hP, H beta^-1, hw', jw definitions.
- Lib/General/LinearAlgebra/ValuedMatrix.lean 248e25b00056d43f091ec40daeaef6f7ada102f3,
  mem_intGL_iff_det.
- Lib/General/LinearAlgebra/ExtendColumns.lean 78e4142cc81dbb52e50f39dcb2be4ab1a6c41dc5,
  parahoric definition (residue block triangular).

Actual connector JS arithmetic check: p=2,3,5, a,b,c,e in [-2,2],
g=[[a,b],[c,e]], det(g) != 0, D=diag(p,1), C=[[a,b/p],[pc,e]].
For 1064 unit-det cases, C integral iff C inverse integral (equivalent
to b divisible by p); no mismatch. Wrong block orientation disagrees
in 304 cases. 228 nonunit-det cases have C integral but inverse not
integral: the det-unit premise cannot be dropped. These are exact
integer divisibility controls only, not Lean or general-proof tests.

RESUME HERE: inspect RUN81's published actual compiler receipt first;
if accepted, use the existing authenticated workspace to replay this
helper and substitute at hP using original H and hw' (move hw' earlier);
compare the original/reduced caller type, transitive edges and axioms.
If RUN81 still fails, prioritize its first noncascading diagnostic;
retain this separate candidate without duplicate queue. No native
rh_scan/prune/reduce/auto/frontier run or graph evidence this turn.
HANDOFF kernel / theta / integration / audit. A1/star/RH remain OPEN.
-/

open Matrix WithZero

set_option debug.skipKernelTC false
set_option Elab.async false

namespace KernelRun82

variable {n F : Type*} [Fintype n] [DecidableEq n] [Field F]
  [Valued F ℤᵐ⁰]

/-- Determinant is unchanged by conjugation, before applying a valuation. -/
theorem det_conj (g d : GL n F) :
    ((d⁻¹ * g * d : GL n F).1).det = g.1.det := by
  have hcancel : (d⁻¹ : GL n F).1.det * d.1.det = 1 := by
    calc
      _ = ((d⁻¹ * d : GL n F).1).det := (Matrix.det_mul _ _).symm
      _ = 1 := by simp
  calc
    _ = (d⁻¹ : GL n F).1.det * g.1.det * d.1.det := by
      change (((d⁻¹ : GL n F).1 * g.1) * d.1).det = _
      simp only [Matrix.det_mul]
    _ = g.1.det := by rw [mul_right_comm, hcancel, one_mul]

/-- A conjugate of an integral unit matrix requires only an entry test. -/
theorem conj_mem_iff_entries (g d : GL n F)
    (hg : g ∈ intGL n (Valued.v : Valuation F ℤᵐ⁰).valuationSubring.1) :
    d⁻¹ * g * d ∈ intGL n (Valued.v : Valuation F ℤᵐ⁰).valuationSubring.1 ↔
      ∀ i j, Valued.v ((d⁻¹ * g * d : GL n F) i j) ≤ 1 := by
  have hv := (mem_intGL_iff_det.1 hg).2
  rw [mem_intGL_iff_det, det_conj, hv]
  simp

/-- Interface of actual hP: once H is supplied no inverse-entry H is needed. -/
theorem parahoric_transport (g d : GL n F) (P : Prop)
    (hg : g ∈ intGL n (Valued.v : Valuation F ℤᵐ⁰).valuationSubring.1)
    (H : (∀ i j, Valued.v ((d⁻¹ * g * d : GL n F) i j) ≤ 1) ↔ P) :
    d⁻¹ * g * d ∈ intGL n (Valued.v : Valuation F ℤᵐ⁰).valuationSubring.1 ↔ P :=
  (conj_mem_iff_entries g d hg).trans H

end KernelRun82

#print axioms KernelRun82.det_conj
#print axioms KernelRun82.conj_mem_iff_entries
#print axioms KernelRun82.parahoric_transport
