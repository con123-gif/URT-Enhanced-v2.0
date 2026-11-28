import New.Filling.RowDimension

/-!
# B4 — one-sided rigidity suffices for the actual row-rank caller

28 November 2026. HUMAN SOURCE-MATCHED DERIVATION / native scalar
certificate PREPARED, not executed. Credit Alpöge, Sernau, Anthropic
collaborators and Claude. Compact source lsernau/grh-lean@
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Mission/spine/ledger blobs
3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,
579ecc1cafdb28eae7d1c97565700c571dfa7484.

## Exact scope
The existing B4 row-mass calculation 8a7dc40 uses dimension E(V)
= dimension E(W) <= dimension principalForms(W), where V=spaceY 0,
W=spaceW j for the SAME native valid LiftIndex j as RowDimension.
But only the inequality is needed at this caller. We can discard
the *target* rigid-label premise for the inequality. This is NOT
a replacement for determinant transfer or two-sided spectral
transport in C. Neither the trace formula nor source rigidity
is proved by this reduction. No global dependency deletion yet.

Prior results checked: 277ee043 labelwise trace equality uses BOTH
rigidities, a007d118 direct cubic separation simplifies the
avoidance leaf without weakening rigidity, 5c4a2977 definition-level
freeness transport is a different path. Keep all three. Commit
searches for one-sided trace/rank and trace rank inequality found
no results; no claim of novelty across the literature.

## Proof (finite-rank argument at the actual trace interface)
Use the exact finite-dimensional principal-form spaces of
GoodFormTransfer. Retain both HasGap premises, actual common off-level
Hecke algebra, spanning eigenspace decomposition and all arithmetic
trace-comparison hypotheses. For X=V,W, write rho_X for the native
principalRep algebra action; E(X)=goodForms(X). Assume HasRigidLabels V
only. No assumption of rigidity on W.

1. Let F be the finite union of occurring Hecke systems in V,W.
   Choose the same pi_q by Data.exists_hecke_proj_eigenPart, for q in F.
   Its action on either principal-form space is the projection onto
   the q-part, by iSup_eigenPart and the stated action on every part.
   It commutes with every rho_X(e) by
   Data.commute_heckeAlgebra_principalRep.

2. For each c in the ACTUAL goodTupleFamilies, choose ONE chosen place
   w with IsPrimitiveLabel c_w. This exists by the definition of
   goodTupleFamilies and goodTuples (at least one primitive place
   over each of the two level primes). Use
   exists_labelIdem_eq_off_irreducible with S=occurringLabels V q w
   and T=empty; the second subsingleton premise is trivial. It gives
   a primitive c'_w outside S with equal coefficient on every
   reducible characteristic polynomial. Let c' agree with c at every
   other place. c' can depend on (q,c); it need not be a good tuple.
   Neither target rigidity nor avoidance of target labels is used.

3. Set e_c=tupleIdem RowIndex c, e_c'=tupleIdem RowIndex c'.
   On the q-part of V the local projector for c'_w vanishes by the
   definition of occurringLabels and primitivity of c'_w.
   Tensor-product action therefore vanishes there for e_c'.
   Write
     A_X(q,c)=rho_X(e_c) pi_q(X),
     B_X(q,c)=rho_X(e_c') pi_q(X).
   These are commuting products of idempotents, hence idempotents;
   this holds even when c' is not a good tuple, by
   isCentralProj_tupleIdem for EVERY tuple. B_V=0.
   For any finite-dimensional complex vector space an idempotent
   has decomposition im P direct sum ker P, so its trace is rank P,
   a nonnegative integer. No orthogonality of the different B_X
   is assumed or needed.

4. The coefficients of e_c-e_c' vanish whenever the w-component
   of g has reducible characteristic polynomial (tensor product
   coefficients). For remaining g invoke EXACTLY the support-transfer
   step of GoodFormTransfer.trace_heckeOnGood_eq with common Hecke
   element pi_q (the original p*pi_q at p=1), common finite residue
   element g, and the original compact-level lift. The source
   constructs a local integral GL matrix via mem_Kf_iff and
   reduceFamily_liftResidue, lifts irreducibility by monicity and
   fraction-field comparison, and invokes Space.exists_trace_eq
   under D.m_pow, P.card_infinitePlace_E, parity, field-degree,
   nat_le_of_hasLogBound, D.h and le_of_hasLogBound.
   These guards are NOT removed. Linearity of trace and common
   group-algebra coefficients give
     tr(A_V - B_V)=tr(A_W - B_W).
   Thus rank A_V = rank A_W - rank B_W <= rank A_W.
   This uses the elementwise support argument already isolated in
   277ee043, not the original two-rigidity trace theorem as a shortcut.

5. Distinct original tuples e_c are orthogonal idempotents;
   the pi_q are pairwise disjoint projections and sum to identity
   on each space. Since e0 is exactly the sum over goodTupleFamilies,
   sum of the A_X(q,c) is rho_X(e0) and their images give the
   direct sum E(X). Sum the previous equality:
     dim E(W) - dim E(V) = sum_(q,c) rank B_W(q,c) >= 0.
   This is the single decisive B4 replacement equation.
   No need for the corrections themselves to be disjoint, and no
   assumption about the sign of an arbitrary nonidentity Hecke trace.
   The reverse direction would require the analogous rigidity on W.
   The existing row-mass calculation now yields, with identical D,j,
     D.rowDim <= dim E(W) <= |G| besselDegree mass(E,r).
   Retain chosen-level class freeness, algebraic-form equivalence,
   Weyl degree identity and mass formula from 8a7dc40.
   Do not invoke finrank_rows_eq_finrank_goodForms in this new path;
   its dependence on hasRigidLabels_spaceW is exactly the local
   premise we intend to avoid.

## Actual source anchors (fetched from the compact pin)
- New/Trace/GoodFormTransfer.lean 464999652ab3053d94e62b0da003053ed5820d41:
  trace_heckeOnGood_eq, finite union, projection choice, actual
  Space.exists_trace_eq support proof, and identity trace caller.
- New/Trace/BadShare.lean c11125394c77115db75179ba513fbcfce13e5d39:
  exists_labelIdem_eq_off_irreducible, goodTuples, both exact guards.
- Lib/LocalGL/Green/LabelIdempotents.lean 15901cb83be961651cb7d38dee539d839dd9d91a:
  isCentralProj_tupleIdem, tupleIdem_orthogonal, isCentralProj_sum_tupleIdem.
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825:
  occurringLabels, exists_hecke_proj_eigenPart,
  commute_heckeAlgebra_principalRep, principalRep_mem_eigenPart,
  finite_eigenPart, iSup_eigenPart.
- New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0:
  goodTupleFamilies and e0.
- New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316:
  actual grw using D.finrank_rows_eq_finrank_goodForms and
  Submodule.finrank_le. The new caller would replace grw with trans
  via the one-sided inequality and then the identical mass proof.

## Checks and boundaries
18/18 exact source-anchor substring checks executed in connector JS
on the six pinned files. Tested the rank arithmetic for 0<=a,b,k<=8
with a=b-k: 45 cases, 36 strict, no violation. Wrong-side control
a=2,a'=1,b=1,b'=0 gives equal corrected traces but a>b: source
vanishing cannot be dropped. Overlap control: two identical rank-one
corrections have summed trace 2 but sum rank 1; do not replace sum of
traces by rank of sum. These are elementary finite checks, not
verification of the trace formula, nor evidence of strictness on D.
No Lean/lake executable locally. The actual shared RUN109 receipt
paths run92_squared_star_results.json and six_root_comparison.json
under compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
both returned HTTP 404 on cathedral-research-state. Do not infer
success or failure. No new queue job, native graph, axiom or
rh_scan/prune/reduce/auto/frontier execution. Original and reduced
graphs, original equalities and all A/B/C obligations retained.

The executable scalar certificate below records ONLY the final
finite summation step under its explicit trace equality and positivity
premises. It does NOT construct the native projections or replay the
support argument. Source-matched mathematical derivation above is a
candidate for independent audit, not a kernel-accepted replacement.

RESUME HERE: in the existing authenticated compact trace cache,
implement Data.finrank_goodForms_le_of_sourceRigid from the five
steps above, then replace the actual RowDimension caller and replay
its original statement. Require constructor-inclusive original/new
graphs and standard axioms, with the direct identity trace equality
edge absent and report whether hasRigidLabels_spaceW survives
through other paths. Never import the claimed RH theorem. Keep
determinant/eigensystem callers unchanged. HANDOFF editor/integration/
audit/kernel. B4 and RH remain OPEN.
-/

open scoped BigOperators

namespace RHProofEditorOneSidedTrace

theorem finite_trace_rank_le {ι : Type*} (s : Finset ι)
    (a b k : ι → ℕ) (h : ∀ i ∈ s, b i = a i + k i) :
    (∑ i ∈ s, a i) ≤ ∑ i ∈ s, b i := by
  apply Finset.sum_le_sum
  intro i hi
  rw [h i hi]
  omega

theorem finite_trace_rank_exact {ι : Type*} (s : Finset ι)
    (a b k : ι → ℕ) (h : ∀ i ∈ s, b i = a i + k i) :
    (∑ i ∈ s, b i) = (∑ i ∈ s, a i) + ∑ i ∈ s, k i := by
  calc
    (∑ i ∈ s, b i) = ∑ i ∈ s, (a i + k i) :=
      Finset.sum_congr rfl h
    _ = _ := Finset.sum_add_distrib

end RHProofEditorOneSidedTrace

#print axioms RHProofEditorOneSidedTrace.finite_trace_rank_le
#print axioms RHProofEditorOneSidedTrace.finite_trace_rank_exact
