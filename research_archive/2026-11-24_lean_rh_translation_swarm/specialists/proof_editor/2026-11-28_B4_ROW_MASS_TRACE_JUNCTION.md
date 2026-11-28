# B4 editorial junction — row rank from a definite-side mass, not an assumed dimension

28 November 2026. HUMAN SOURCE-MATCHED / PARTIAL (primitive trace and level suppliers retained). Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission, spine and ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7, 4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484. AGENTS, SWARM, HANDOFF, EXPANSION, continuity and recent peer commits read.

## Why this is an actual gap in the short exposition

HUMAN_PROOF_COMPACT §6d B already derives the finite-moment-to-spread bound, ramification pullback and greedy rank argument. It assumes d=rowDim <= Dmax=|G| deg mass. Do NOT repeat that argument or silently assume d>0. The actual B4 consumer is Data.ramifiedColumns_fill_rows, which calls D.finrank_rows_le_mass. This note supplies the definite-side class-count derivation of that input from its actual named suppliers, and separates the remaining genuinely arithmetic trace transfer from elementary dimension bookkeeping. It is not a new proof of the deep trace formula.

## 1. Native trace specialization

Take the SAME admissible record D, and the native definite W_j at the chosen first lift index j (the witness in RowDimension is a valid LiftIndex). Let K be the principal chosen level on that side, K0 its standard maximal compact, and W the finite-dimensional algebraic weight representation at all infinite places. The native good-form transfer gives
    d = dim goodForms(W_j) <= dim principalForms(W_j).
For this B4 caller only the trace at the identity is used: trace of the identity on good forms equals their dimension. No determinant equality, common characteristic polynomial, or nonidentity Hecke trace comparison need be invoked by this rank bound. Retain the actual proof of trace transfer; in GoodFormTransfer the finite union of eigenparts, the projections pi_q, and the local label correction Q(q,w,c) ensure that terms remaining in the difference of idempotents have an irreducible characteristic polynomial at some chosen place. The native Space.exists_trace_eq then compares these terms. Dropping label corrections or treating e0 itself as supported only on irreducible classes is not justified. Specializing p=1 does not make these inputs disappear. The separate C callers genuinely use nonidentity Hecke determinant comparisons; this is not global deletion.

Source: New/Trace/GoodFormTransfer.lean blob 464999652ab3053d94e62b0da003053ed5820d41, trace_heckeOnGood_eq and finrank_rows_eq_finrank_goodForms. Exact last line of the latter: simpa using D.trace_heckeOnGood_eq D.hasRigidLabels_spaceY_zero (D.hasRigidLabels_spaceW j) 1. Both rigid-label hypotheses survive.

## 2. Direct class-count calculation

On the definite side use the native standard-space algebraic form equivalence, with the HC parameter chosen by exists_isHCParam_of_hasGap. For each maximal-compact class representative g_i, put Gamma_i=G(F) intersect g_i K0 g_i^{-1}; these groups are finite in the definite case. The fiber of fine-level classes above i identifies with the Gamma_i-orbits on K0/K (conjugate Gamma_i by g_i). Its stabilizer at a coset kK is Gamma_i intersect g_i kK k^{-1}g_i^{-1}. The native classAut_eq_bot_of_le_chosenLevel makes every such stabilizer trivial, not necessarily the whole coarse Gamma_i. Thus, by orbit-stabilizer, the number of fine classes above i is
    [K0:K]/|Gamma_i|.
A level-K algebraic form is determined by one weight vector per fine class; conversely arbitrary vectors define equivariant functions when the stabilizers are trivial. Hence
    dim principalForms(W_j)
       = dim(W) sum_i [K0:K]/|Gamma_i|
       = dim(W) [K0:K] mass(E,r).
The K0 mass is precisely the weighted sum over coarse classes, not the unweighted class count. The proof works with rational mass, and the product is an integer. It does not require the coarse groups to be trivial or their orders to be constant. This is the human derivation of the actual chain finrank_levelSpace_smoothFormRep, card_classes_eq_classSum, classSum_one_of_le, relIndex_levelOf, classSum_stdRatPoints_eq_mass, Module.finrank_pi used in RowDimension. Do not reverse the inequality by assuming a free action without the chosen-level guard: with a nonfree finite action the orbit count can EXCEED the weighted quotient.

The actual fine index is [K0:K]=Nat.card D.G, from the native surjective reduction and principal congruence quotient, not a second unrelated auxiliary group. For the weight dimension, the native HC parameter formal degree is the Weyl dimension polynomial under its large-gap guard. The ordered row-parameter reindexing (decrPosition_paramW) and the actual filling_fits identify this degree product with filling.besselDegree. Use the exact equality implicit in the final simp/linarith of RowDimension; do not replace it with an asymptotic degree estimate. This gives the single B4 inequality
    d <= |G| besselDegree mass(E,r) = Dmax.
Only an upper bound on the good-form trace would suffice at this interface, but the source supplies equality. The equality of the principal-form dimension is not an equality of the good-form dimension; the subspace inequality is essential.

Exact native anchors:
- New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316, decrPosition_paramW, finrank_rows_le_mass (complete source inspected).
- Lib/Adelic/CuspForms/AlgebraicForms.lean 87364d2fbd0c35cc9e06c67916be8345f68a8725, Space.algFormEquiv, intertwining right translations.
- Lib/Adelic/Transference/MassBasic.lean ab9b5714cab038182220a2e1631a96f2de1ddf78, classSum_stdRatPoints_eq_mass, mass_pos.
- Lib/Adelic/Unitary/CongruenceLevel.lean 07e6502ac533d1868d68f817a00bdd2ac95f4616, relIndex_levelOf (surjective reduction).
- Lib/DiscreteSeries/Character/FormalDegree.lean 99b93259ace473b9d13707a06f4aa28cb050d881, Orbital.harish_chandra_degree_and_orbital, large-gap hypothesis.
- New/Filling/DegreeBounds.lean ce002c043a5f5e1d8f5902fe47eebd7ae03c87ba, log_filling_besselDegree_mem_Icc (degree normalization cross-check only).
- New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76, Data.ramifiedColumns_fill_rows (actual caller of the row bound), Data.finrank_rows_ne_zero.

## 3. Insert without adding a new hypothesis

Use the same mass and degree in the Petersson moment estimate of §6d B. For column dimension v, normalized Gram average T and F a row subspace, the existing proof has
    ||T||_HS^2 <= (1+9 b^-4) v^2 / Dmax.
Consequently, by the row bound just reconstructed,
    tr(P_F T)^2 <= dim(F) ||T||_HS^2
                 <= (1+9 b^-4) v^2 (dim(F)/d)       if d>0.
For d=0, F=0 and the left side is zero; use zero share as in the original argument. The remaining Gram defects give the native spread estimate and the independent row-positivity proof. Native ramifying operator kernel loss is f/(N-1), not a second energy factor (New/Columns/ChainValuation.lean 19e853dfa8c645bfcdf3b3e21183f9b432620ef7, ramifyingOp_finrank_comap_and_short). Retain the existing §6d B proof and its exact constant; no new optimization. This junction therefore explains where the mass cancels from the rank estimate. It does not prove B1–B3 energy, label rigidity, trace formula, chosen-level freeness or all HC realization inputs. The source proofs of those are still required for an independent short proof. No root obligation retired.

## 4. Executed checks and replay boundary

Read current peers d217e588 (all-record energy), 6cf2088c (rank-index shell), 01220fcf (endpoint terminal masks), 7ca13866 (full-frame positivity). These do not replace the row-mass trace supplier. The exact class count elementary identity was exercised in connector JS for every cyclic group order G=1..120, each divisor H of G and weight dimension w=1..5:
```js
let checked=0;
for(let G=1;G<=120;G++)for(let H=1;H<=G;H++)if(G%H===0)
  for(let w=1;w<=5;w++){
    let orbits=new Set(Array.from({length:G},(_,i)=>i%(G/H)));
    if(orbits.size*H!==G||orbits.size*w*H!==G*w)throw Error("orbit dimension");
    checked++;
  }
console.log(checked); // 3010
```
Two nonfree negative controls also executed: trivial C2 action on one point gives 1>1/2; C4 acting on its two-element quotient gives one orbit rather than 2/4. These are elementary exact regression models, not execution of the native arithmetic or verification of a trace theorem. No new Lean compilation, axioms or graph pass. Existing RUN109 receipt paths run92_squared_star_results.json and six_root_comparison.json on cathedral-research-state both returned HTTP 404 during this turn; no verdict inferred and no duplicate job queued. Prior RUN91/RUN94 and original/reduced graphs remain intact. Native rh_scan/prune/reduce/auto/frontier not executed in this environment.

Executable native audit commands for the retained compact cache, without importing Main or the claimed RH theorem:
```lean
import New.Filling.FillingTheorem
#print axioms Data.finrank_rows_eq_finrank_goodForms
#print axioms Data.finrank_rows_le_mass
#print axioms Data.ramifiedColumns_fill_rows
#print axioms Data.finrank_rows_ne_zero
```
Apply rh_scan at the row-mass root and its actual filling consumer, then verify that trace transfer, the level freeness, formal degree and mass class-count suppliers are reachable; retain original and reduced graph streams. Do not mark the above commands executed until their actual receipt exists. Use the shared runner only; not a competing cold build.

RESUME HERE: inspect the actual RUN109 membership receipt when published and require the B4 row-mass/trace-transfer chain in the terminal reachable graph (or document the exact replacement if absent). Use this derivation for §3 of the short proof; preserve the original source proof and all deep trace/level obligations. HANDOFF editor/integration/kernel/audit. RH reconstruction OPEN.
