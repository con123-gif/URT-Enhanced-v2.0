# RUN166 — C2 same-`j` level/section and fibre-power transport audit

**Date:** 30 November 2026  
**Lane:** MATH  
**Status:** one independently checkable source audit; no new Lean theorem and no RH closure claim

## Pinned evidence

- Cathedral branch base: `newtons-cathedral` at `ea8b7693354a4afa288f77be73ad4dd361ac2aaa`.
- Source: `lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207` (Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`).
- Assigned peer delta: `specialists/character_boxes/2026-11-30_C2_LEVEL_SECTION_FIBRE_TRANSPORT.md`, Git blob `9fff7af252a4942efc81f9050297721af033e375`, SHA-256 `9511d6ded3989c3259c066c37e68bd6d56612f97a8bcd087ef1f1d4f4bbb90f8`.
- Primary source: `grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean`, Git blob `fa7480e3eec58abe19bbdf61dfa5598e6b722159`, SHA-256 `49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60`.
- Supporting source SHA-256 values:
  - `Lib/Shimura/AbelianScheme/ThetaFamily.lean`: `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`;
  - `Lib/Shimura/IntegralModel/GroupBaseChange.lean`: `f2ebd3a875139d0439e315ca80792a993e3046a675b1f5b5d8da3b6a62d1f4e2`;
  - `Lib/Shimura/IntegralModel/UniversalPoints.lean`: `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`;
  - `Lib/Shimura/Uniformisation/LiftedIsogenies.lean`: `3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737`;
  - `Lib/Shimura/Uniformisation/ModelAlongArc.lean`: `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`;
  - `Lib/Shimura/Uniformisation/ModuliPoint.lean`: `b1566cba6d06b6d0d3526625926a4f141d18b14c08de78da82a07d3b547ec664`;
  - `Lib/Shimura/CongruenceRelation/KernelReduction.lean`: `cddc779ce751d2be2eed0a1dcdb45f6c8bff34a2187025672ba9b73842e048e8`;
  - `Lib/Shimura/IntegralModel/ModelExistence.lean`: `7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d`.

The mission, live spine, and live obligations at the base above have SHA-256 values `f05314cab94e7673ba135cb21789ec52c9da5d049999c00bf6934ae64d8fbee5`, `c6ed31806570928b24c45d1112e87e0d31412c5087fcfaf645fa36b57a37a1bf`, and `0db8af9a5a9f321e494b250e572b13cca1488d3e821e322cb874acedb9c8b22a`. A1–C3 therefore remain open; this note does not alter the native baseline.

## Exact source statement being audited

`UniversalFamily.congruence_step` preserves all of its quantified hypotheses: a CM base and quadratic subfield, a universal family `U`, `hβ`, a valuation arc and surjective residue map, the original point `s`, safe/good split place hypotheses, prime characteristic `l`, the exponent identity `hq`, and a supplied neighbour point `S A` for **every** residue-field subspace `A`. Its conclusion is

\[
  \exists W\ne 0,\qquad
  A\longmapsto \operatorname{Frob}^{m(A)}(\alpha(A))
  \quad\text{factors through}\quad A\longmapsto A\vee W.
\]

Thus the pointwise obligation at lines 104–122 is: for arbitrary `A' A`, if
\(A'\vee W=A\vee W\), prove equality of the two original reduced fibre-power points. Nothing in this audit changes the index set, chooses representatives of join fibres, or replaces equality by equality of summaries.

## Audited derivation

Fix `A'`, `A`, and the source equality `h : A' ⊔ W = A ⊔ W` at line 104. The source first derives

\[
  h_N:\operatorname{range}(\Phi_{A'})=\operatorname{range}(\Phi_A)
\]

at lines 105–107. This uses the actual join equality, the nonzero parameter `t` obtained from `exists_param_pow_card_eq_zero`, its reduction equality `ht`, and residue-field scalar surjectivity. It is not a cardinality-only replacement.

### 1. The shared factor is an unscaled morphism

Lines 108–112 construct one additive morphism `j` satisfying the exact equation

\[
  g_{A'}\,;j=g_A. \tag{1}
\]

The earlier local name `W` at lines 93–101 is a proof of a factorization equation produced by `exists_factor_through_isogeny`; it is **not** the nonzero subspace in the theorem conclusion. In particular, (1) contains no residual scalar. This corrects the main notational hazard in the peer interpretation.

### 2. Internal level points

Let `c : D.levelTorsion`. This is the internal module of classes killed by the fixed level `D.𝔑` (`GroupBaseChange.lean:55–56`), not `NonzeroTorsion 1`. Choose a representative `v` by `torsionClass_induction`. The original isogeny supplier in `ModelAlongArc.lean:214–221` gives, for `C=A',A`,

\[
  T_0([v])\,;\psi_C=T_C([K_Cv]),
\]

where \(K_C=(\operatorname{heckeIsogeny}(w,C))^{-1}\). The safe-place theorem `heckeIsogeny_torsionClass`, used as `J.1`, gives \([K_Cv]=[v]\) under the retained membership hypothesis `c ∈ D.levelTorsion`. Therefore

\[
  T_0(c)\,;\psi_C=T_C(c). \tag{2}
\]

`exists_hom_baseChange` supplies `G_C` for every section, so after applying the pull-section functor to (2), and using `levelPoints_eq_pullSection` plus `FullStructure.eta_eq`, one gets the exact common-source formula

\[
  \eta_C(c)=P_0(T_0(c))\,;g_C. \tag{3}
\]

Combining (3) for `A'` with (1) and associativity gives

\[
  \eta_{A'}(c)\,;j
  =P_0(T_0(c))\,;g_{A'}\,;j
  =P_0(T_0(c))\,;g_A
  =\eta_A(c). \tag{4}
\]

Equation (4) is quantified over **all** internal level points, exactly the final hypothesis of `ThetaObject.IsRigid.eq_of_hom` (`LiftedIsogenies.lean:133–147`). Together with the separately retained base-map equality, `O_E`-linearity, pairing equality, and rigidity hypotheses at lines 113–118, it returns both

\[
  t_x:hp(A')=hp(A),\qquad
  q:j.left\,;(hp(A)).toFamily.left=(hp(A')).toFamily.left. \tag{5}
\]

The object equality and family-map equality in (5) are different conclusions and both are used downstream.

### 3. External fibre-power points

The external index in `ThetaFamily.IsPointOf` is

\[
  \operatorname{NonzeroTorsion}(1,D.Index)\;\sqcup\;\operatorname{Fin}(\nu).
\]

`NonzeroTorsion 1` is empty because multiplication by `1` kills only zero and the subtype excludes zero. This fact cannot prove (4): (4) concerns `D.levelTorsion`, which can be nontrivial. It only removes the external torsion summand from the final finite-product comparison.

For every marked index `i : Fin ν`, the **same** original real-vector equation `s_C` from `exists_isogeny` gives

\[
  \pi_0(z.P_i)\,;\psi_C=\pi_C(z.P_i).
\]

Applying the same all-sections transport `G_C` gives a common-source expression for the reduced marked section. Equation (1), followed by the family-map equation `q` in (5), identifies its `A'` and `A` projections. The base projections agree by `t_x`, `hp`, and `pointOf_hom`. Hence `fibrePower_ext_iff` (`UniversalPoints.lean:178–179`) proves equality of the two reduced fibre-power points. If `ν=0`, this last step correctly reduces to base equality; no nonexistent marked coordinate is invented.

### 4. Nonzero subspace and multiplicities survive the reduction

The theorem-level subspace is chosen at line 104 as the residue-field line \(W=k_w\cdot t\) (source notation `_ ∙ t`) through the nonzero parameter `t` obtained from `KernelReduction.lean:207–211` after the torsion-range identification. The immediately following proof `T ∘ ...` discharges `W ≠ ⊥`; it is passed unchanged to the caller as `G.1` in `ModelExistence.lean:90–96` and is used in `ne_bot_of_le_ne_bot G.1`. Thus the Möbius cancellation does not silently accept `W=0`.

The factorization conclusion `G.2` remains a function on the **full original submodule lattice**. The caller applies Möbius inversion before any quotient or representative selection. For a reduced value `B`, its coefficient is therefore the full fibre sum

\[
  \sum_{A:\,A\vee W=B}\mu(0,A), \tag{6}
\]

with every original `A` and its coefficient retained. `ModelExistence.lean:92–96` uses `sum_fiberwise_eq_sum_filter`, `q_binomial_submodule`, and `G.1` to show (6) vanishes. This is multiplicity-preserving regrouping, not deduplication of identical reduced points. The companion verifier checks the smallest nontrivial lattice: for `F₂²` and a line `W`, the two join fibres have coefficient sums `1-1=0` and `-1-1+2=0`; replacing `W` by zero leaves singleton fibres and fails.

## Comparison with the peer delta

The peer delta is correct on the two crucial distinctions: `G` transports arbitrary sections, and internal `D.levelTorsion` must not be replaced by the empty external `NonzeroTorsion 1`. It also correctly keeps `t_x` and `q` separate. This audit adds three points required by the assignment:

1. it resolves the overloaded source name `W`: the line-93 `W` is an equation witness, whereas the theorem-level nonzero subspace is the line-104 first witness;
2. it follows `G.2` into the actual caller and shows that the original lattice coefficients are grouped by join fibres without dropping multiplicities;
3. it locates the first unpaid premise rather than treating the same-`j` diagram as premise-free.

## First unpaid source premise and open gap

The first premise not paid inside the peer's transport paragraph is the existence of the shared unscaled `j` in (1), constructed at `CongruenceStep.lean:108–112`. Its kernel-containment proof depends backwards on the line-93 factorization witness, `ThetaObject.IsRigid.eq_zero_of_pairing_eq_zero`, the parameter/nilpotence machinery, and the pairing identity `P`. The present audit authenticates that dependency and uses its exact conclusion; it does **not** independently reconstruct those suppliers. Later unpaid suppliers include `eq_of_hom` itself and the Möbius/q-binomial lemmas. Consequently the local transport is closed only conditionally on the original source theorems, and no mathematics is retired.

This is the first root-reachable open edge exposed by backtracking from (4): attempting to cancel `g_{A'}` or to reuse the earlier scaled factorization does not produce (1). The correct next audit is therefore the kernel-containment argument of lines 108–112, not another level-section variant.

## Verification and failed routes

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run166_c2_same_j_fibre_transport.py
RUN166 C2 SAME-J FIBRE TRANSPORT: PASS
checks=32 failures=0
```

The verifier authenticates pinned source and peer blobs, checks all cited anchors, tests the same-`j` common-source diagram, distinguishes internal from external torsion, checks `fibrePower_ext_iff` coverage, and tests multiplicity-preserving join-fibre cancellation with a `W=0` negative control.

Failed/rejected routes:

- External `NonzeroTorsion 1` emptiness cannot discharge the internal level-point hypothesis.
- `G_C` cannot be weakened to equality only on geometric points; the proof applies it to full-structure and marked-vector sections.
- The line-93 equation witness called `W` cannot be identified with the final nonzero subspace.
- Equality of reduced point values cannot justify deduplicating the Hecke sum; the Möbius coefficients live on original subspaces.
- No direct cancellation of `g_{A'}` was used, and the forbidden direct-fibre cancellation route was not reopened.
- No Lean build or CI job was run; the PASS above is a source-anchor and finite-model audit, not a native theorem replay.

No URT speed or general `O(N)` proof-discovery claim is made. Dynamic backtracking only selected the first unresolved dependency described above.

## Downstream link

This audit supplies manuscript-ready justification for the pointwise `FactorsThrough (· ⊔ W)` receiver in `UniversalFamily.congruence_step` and for its immediate Möbius-cancellation caller in `ModelExistence.lean:90–101`. It does not establish A1–C3, the one-equation target, or RH.

**RESUME HERE:** independently audit `CongruenceStep.lean:108–112`, beginning with the exact kernel-containment hypothesis required by `exists_factor_through_isogeny`; preserve the line-93 factorization equation, scalar `υ'`, pairing identity `P`, and every local-ring quantifier. Do not repeat the level/section transport and do not deduplicate join fibres.
