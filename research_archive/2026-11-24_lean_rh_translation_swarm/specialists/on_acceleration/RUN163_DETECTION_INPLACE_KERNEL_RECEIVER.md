# RUN163 — in-place detection consolidation; retain duality only where used
1 December 2026. Acceleration lane. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec and lightning c894234c49cf82dac100631755fe71fc01127a7b; all five checkpoints consulted. Intake spine 3c7d4943ea8614adcd36c7556e0f62849a40f6a3, ledger 63a651af8378992ff6891586273c9a0cfd9c12a2, board a35585bd64584f8f67b204b25a61cd06ace614ca. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## One literal replacement for the editor (not a second proof)
The latest ledger already integrates RUN171 and RUN172, so do not re-audit strict margin or reinsert the old RUN162 paragraph. In the one paragraph beginning [Independent strict-margin audit], replace ONLY its suffix beginning "For detection (Separation:199–236)" with:

At Separation:199–236 suppose nonzero good F annihilates every ∫conj(F f_i)tableTheta(ζ). Auxiliary lift/highest vector give holomorphic f=conj F; near-max gives a=|f(z_F)|>0, |f|≤2a and depth≥(5b²⁴)^(-1/2) whenever |f(x)|≥a (z_F and x_C have distinct roles). At EVERY eligible x fix a_i(x) simultaneously for all h in K_x(h)=Σ_i a_i(x)f_i(x(h,1)). For each class,l choose toPoly(v)=nablaBasis_l; conjugating the whole pairing at ζ=δ_class star(v) gives L_(class,l)(F f_i)=0. Hence Ψ_x=FΣ_i a_i(x)f_i is rapid at π̄² and in ker L. Retain classwise translate-span, weights and integrability; card SmallIndex=5r−9m−1>2r since r≥101m+9. Direct kernel inclusion gives R_x(Ψ_x)=∫conj(f(x(h,1)))K_x(h)mh_w(h)=0. Isolation and strict margin contradict |K₀(1)|≤(4B_s^(7ν)+1)ε<|K₀(1)|. [Composition audit](specialists/positivity_geometry/compact/RUN172_ISOLATION_COMPOSITION_INDEPENDENT_AUDIT.md); stable-range and classwise span suppliers remain OPEN.

Exact old suffix:
For detection (Separation:199–236), suppose nonzero good F annihilates all ∫conj(F f_i)tableTheta(ζ); f=conj F is holomorphic by the auxiliary-lift/highest-vector supplier. Its near-max point z_F is distinct in role from x_C: |f|≤2|f(z_F)| and every x with |f(x)|≥|f(z_F)| has depth ≥(5b²⁴)^(-1/2). At each such x choose one coefficient family a_i(x) for ALL h in K_x(h)=Σ a_i(x)f_i(x(h,1)). Singleton ζ=δ_class star(v), toPoly(v)=nablaBasis_l, gives ∫F f_i T_(class,l)=0 by conjugating the whole original pairing. The finite sum FΣa_i(x)f_i is rapid at π̄²; all classwise real-translate span and weight guards remain. Strict stable range follows from card SmallIndex=5r−9m−1>2r (r≥101m+9). Reproduction at the SAME x gives ∫conj(f(x(h,1)))K_x(h)mh_w(h)=0. Fixed-witness isolation and the strict margin contradict |K₀(1)|≤(4B_s^(7ν)+1)ε<|K₀(1)|. Thus F=0. [Composition audit](specialists/positivity_geometry/compact/RUN172_ISOLATION_COMPOSITION_INDEPENDENT_AUDIT.md); stable-range and classwise span suppliers remain OPEN.

Whitespace words: suffix 117 → 100; whole-spine candidate 11996 → 11979 (-17). Executed unique-match check and actual replacement in memory. This is a proposed editor change, not committed manuscript reduction. Existing definition of L and R_x in the immediately preceding sentence applies in the selected Separation context. L_(class,l) is the bilinear quotient integral against the original un-conjugated kernel, not a Hermitian pairing. Retain all preceding majorants and strict-margin payment unchanged.

## Mathematical reason, not a new source variant
ReproducingFormula:109–123 proves ker L ⊆ ker R_x *before* finite duality. At Separation:222–233 the actual coefficients of that reproducer are used only to sum zeros; human detection needs the already-proved kernel implication alone. The approximation coefficients a_i(x) are different objects and cannot be removed. NaturalFormNear:92–96,119–121 still genuinely needs fixed dual coefficients for every translated nonzero rapid input, so retain the general finite duality proof once, and do not count any global dependency as removed. Same source, two different source spaces/weights, no merging across them.

Exact supplier still OPEN: ReproducingFormula:113–129 uses the classwise real-translate span, rational/class/level decomposition, nonzero highest vector and realConv_eq_zero_of_lift_eq_zero. RallisFormula:196–228 first gets nonzero sharp mass c and the partial integral on S₀ᶜ. For finite R the exact dual datum cuts the coefficient to localLevel(R\\S₀); the zero lift makes every corresponding Rallis pairing zero, and integrability of the original self coefficient times the Petersson translate permits the antitone set-integral limit. Cancel c≠0 to obtain ∫ k(h)⟨y',R(h)y⟩=0 for every rapid y'. At 236–243 the proof uses right translates y'=R(x)y, not arbitrary rapidity of the convolution: writing z=∫ k(h)R(h)y dh, each ⟨R(x)y,z⟩=0, then ⟨z,z⟩=0 by Fubini and conjugate linearity in the first slot. Indeed bounded y, finite quotient measure and integrable k bound the double integrals by μ(X)‖y‖∞²‖k‖₁². The native automorphic continuity and Petersson positivity imply z=0 pointwise. This explains the exact existing receiver, not a new Rallis proof; retain sharp datum, clean test, dual datum, absolute convergence, native normalization, representation span and all existing geometric/analytic suppliers. No new primitive claimed closed, no new alternate theorem.

## Actual evidence
Five pinned blob identities and 21 literal guards checked by connector; unique manuscript suffix and in-memory word count checked. Reproduction: at pin above fetch the following paths under grh-compact/src, require exact blob SHA and each substring before accepting; for the edit require spine blob 3c7d4943ea8614adcd36c7556e0f62849a40f6a3 and exactly one old suffix occurrence. Source match is not kernel verification.
```json
[
  [
    "New/Rows/Separation.lean",
    "cbd60ebb20b771dc6107f3d54df0397ee7707e4d",
    [
      "exists_fNatural_approx j",
      "reproducing_formula_modKernel o D.ideal_untwistedModulus_eq_span",
      "mul_sum_mem_rapidOfLevel lG",
      "Pi.single c.1 (star v)",
      "← integral_conj"
    ]
  ],
  [
    "Lib/Weil/Fock/ReproducingFormula.lean",
    "b80ae30bd3a91d5d2c107aa662a612f0fba8bb6b",
    [
      "∀ ψ ∈ rapidOfLevel S N",
      "mem_span_of_iInf_ker_le_ker",
      "realConv_eq_zero_of_lift_eq_zero",
      "exists_eq_map_mul_rep_mul",
      "exact mem_span.1 (hs p _)"
    ]
  ],
  [
    "New/Rows/NaturalFormNear.lean",
    "2393479c4efe2c146f1251298992c00021cba4c8",
    [
      "reproducing_formula_modKernel ho D.ideal_untwistedModulus_eq_span",
      "(hc _ (mul_modKernel_mem_rapidOfLevel",
      "∃ c : _ → ℂ, ∀ y"
    ]
  ],
  [
    "Lib/Weil/CompactLift/RallisFormula.lean",
    "8d41f50fc88d20a40531973b916aaac7491b8e72",
    [
      "lemma integral_eq_zero_of_lift_eq_zero",
      "tendsto_partialIntegral S₀",
      "exists_dual_datum b hM",
      "A.eq_zero_of_petersson_self",
      "lemma IsSharp.partialIntegral_eq"
    ]
  ],
  [
    "Lib/SiegelWeil/RallisInner/SharpData.lean",
    "ea9f665a9a89411f1353d098ff2e0a4e59a719f5",
    [
      "lemma tendsto_partialIntegral",
      "lemma exists_dual_datum",
      "lemma hasSum_partialIntegral_coset"
    ]
  ]
]
```
Baseline Actions 46167991747 directly reread this cycle: pick/run/record completed success, 3/3 historical. No new native rh_scan/prune/reduce/auto/frontier, no full graph rescan, native replay, CI dispatch, changed manuscript or global retirement. Adaptive route: reuse accepted composition; reject duplicate full proof, reject eliminating shared duality at NaturalFormNear, select direct kernel implication at the zero caller; recompute remaining suppliers and stop at stable-range dual datum / inner-product formula rather than repeat finite-model tests. No claim of O(N) arbitrary proof search. A1–C3 OPEN, D/E conditional, zero verified net native subtraction.

RESUME HERE: editor may apply the unique suffix replacement if the intake still matches; next acceleration work should inspect the actual stable-range dual-datum construction at SharpData:245 onward for an unfilled shared supplier, subject to manager reassignment. Do not repeat RUN171/172 or edit the canonical spine in this lane.
