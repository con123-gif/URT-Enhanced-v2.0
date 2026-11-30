# RUN168 — C2 Frobenius base-map agreement and selected-rigidity interface

**Date:** 30 November 2026
**Lane:** MATH
**Status:** one source-matched caller derivation for `CongruenceStep.lean:113–122`; no repeat of the unscaled-factor or finite-count arguments; no new Lean theorem

## Pinned intake and retained hypotheses

- Cathedral `newtons-cathedral` base: `ad9d44de3ee3438ce2b11224b3136c54ed6e8ed9` (the intervening character-box common-parameter checkpoint changes only `specialists/character_boxes/2026-11-30_C2_COMMON_PARAMETER_LOCAL_IDEAL_EQUALITY.md`; it does not overlap this caller audit).
- Mission / live spine / live ledger / manager-board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `fde268a162f0f7e028957b11e7b9f2f9bbfc6e60`, `d85764c33fe042f727063ecbef51828fb6b77a27`, `1a6680476104f81921610e3d82e2b0d95d7b80bd`.
- Selected prior MATH results: RUN166 level/section and fibre transport blob `8ce7ed5549866ab18f46d2f53206e114452d6420`; RUN167 unscaled factor blob `d10830615f03378bbd6bcf1487c410d6be976021`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary `grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean`: blob `fa7480e3eec58abe19bbdf61dfa5598e6b722159`, SHA-256 `49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60`.
- Supporting SHA-256 values:
  - `Lib/Shimura/AbelianScheme/ThetaFamily.lean`: `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`;
  - `Lib/Shimura/IntegralModel/GroupBaseChange.lean`: `f2ebd3a875139d0439e315ca80792a993e3046a675b1f5b5d8da3b6a62d1f4e2`;
  - `Lib/Shimura/IntegralModel/UniversalPoints.lean`: `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`;
  - `Lib/Shimura/Uniformisation/LiftedIsogenies.lean`: `3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737`;
  - `Lib/Shimura/ThetaGroup/RigidFibres.lean`: `fef6b0319c6521343d21faa443402a889badfa957259ffd136b134c5f7c4a2c2`.

Retain the full theorem hypotheses: the original valuation arc and surjection `π : V →+* k`, algebraically closed characteristic-`l` field `k`, safe good split place `w`, `hk : w.1.1 = ker x₀.baseHom`, every neighbour model and point, and the exact exponent identity

\[
 l^{m(C)}=q^{\operatorname{rank}D-\dim C},\qquad q=|\operatorname{ResField}(w)|. \tag{Hq}
\]

RUN167 supplies the already selected additive `j` with `hj : g A' ≫ j = g A`; it is not reconstructed here. The common \(\mu=l^{m(\bot)}=q^{\operatorname{rank}D}\) remains the torsion exponent used in that construction. The base-map argument below uses the stronger pointwise identity (Hq), not a new common-\(\mu\) cancellation.

## 1. Exact base-map agreement

For `C=A',A`, let \(\rho_C=(hp(C)).baseHom:\mathcal O_E\to k\). The pullback identity `IsPullbackAlong.baseHom_eq_comp` and the original model equality `r C` from `exists_isogeny` give, for every \(a\in\mathcal O_E\),

\[
 \rho_C(a)
 =\operatorname{Frob}_l^{m(C)}\bigl(\pi(e.baseHom(a))\bigr)
 =\pi(e.baseHom(a))^{,l^{m(C)}}. \tag{1}
\]

Let \(\bar a\) be the image of `a` in the finite residue field \(F=\operatorname{ResField}(w)\), of cardinality \(q\). For every natural `r`, the finite-field Frobenius identity gives

\[
 \bar a^{,q^r}=\bar a. \tag{2}
\]

Using (Hq) twice in (2), with \(r=\operatorname{rank}D-\dim A'\) and \(r=\operatorname{rank}D-\dim A\), yields

\[
 \bar a^{,l^{m(A')}}=\bar a=\bar a^{,l^{m(A)}}. \tag{3}
\]

Equivalently,

\[
 a^{l^{m(A')}}-a^{l^{m(A)}}\in w.1.1. \tag{4}
\]

The source proves (4) with `pow_card_pow` and `algebraMap_ResField_eq_zero`. By `hk`, membership in (4) is exactly vanishing under `x₀.baseHom`; `b₀.baseHom_eq_comp`, `r`, and (1) then give

\[
 (hp(A')).baseHom=(hp(A)).baseHom. \tag{5}
\]

This is the `hρ` argument at lines 113–116. It does **not** require `dim A'=dim A`, `hN`, or cancellation of either Frobenius map: every power \(q^r\) acts identically on `F`. The cases `r=0` and full-dimensional `C` are included because \(q^0=1\).

## 2. Linearity and pairing for the same selected `j`

`eq_of_hom` requires `IsLinear j`, not merely additivity. For any \(c\in\mathcal O_E\), precompose the desired equality

\[
 (c\,\mathrm{id})\,;j=c\,j \tag{6}
\]

with `g A'`. This morphism is an isogeny and hence an epimorphism. Associativity, `hj`, and the existing `IsLinear (g A)` identity reduce both precompositions to

\[
 (c\,\mathrm{id})\,;g_A=c\,g_A.
\]

Epi cancellation gives (6). This is line 116; no scalar is inverted and no second `j` is chosen.

For arbitrary base change and arbitrary points `y,z`, the required pairing equality is

\[
 \langle y,z\rangle_{A'}=\langle y;j,z;j\rangle_A. \tag{7}
\]

Apply `pairing_eq_of_fpqc_cover` along the finite-flat-surjective `g A'`. After pullback, substitute `hj`; `P 1` is the common-multiplier pairing equality for the exact equation `g A' ≫ j = 1 • g A`. Pairing symmetry and `hj` reduce the two sides to the same central pairing. Thus (7) is paid on all test schemes, not only field-valued or geometric points.

## 3. Level points, rigidity output, and marked sections

The remaining level hypothesis of `eq_of_hom` is exactly

\[
 \forall c:D.levelTorsion,\quad (hp(A')).levelPoints(c);j=(hp(A)).levelPoints(c). \tag{8}
\]

RUN166 independently audited (8): quotient induction, `J.1`, the original torsion equations `o`, and all-section base-change transport `G` identify both sides with the same central section, followed by `hj`. The empty external `NonzeroTorsion 1` is not used to prove (8).

With the original pullback-rigidity input, equations (5)–(8) match every premise of `ThetaObject.IsRigid.eq_of_hom` in `LiftedIsogenies.lean:137–147`. Its two separate conclusions are

\[
 t:hp(A')=hp(A),\qquad
 q_j:j.left;(hp(A)).toFamily.left=(hp(A')).toFamily.left. \tag{9}
\]

For each marked index `i : Fin ν`, the same original real-vector relation `s`, all-section transport `G`, `hj`, and `q_j` identify the two projected marked sections. Base projections agree by `t`. `fibrePower_ext_iff` therefore gives equality of the original points in

\[
 U.family.fibrePower\bigl(NonzeroTorsion(1,D.Index)\sqcup Fin(\nu)\bigr).
\]

This is the existing line-121–122 receiver, not a new congruence statement. It preserves the final nonzero line \(W_0\), all original marked coordinates, and every correspondence multiplicity.

## 4. First unpaid rigidity supplier

The caller interface is now explicit conditional on one original rigidity input:

```lean
((S A').isRigid_pullback _ (hp A'))
```

Its source is `ThetaObject.TorusModel.isRigid_pullback` in `RigidFibres.lean:23–38` and following. It asserts rigidity of every pullback to an algebraically closed residue field from the original valuation-ring torus model. Its proof invokes constant functions and eventual spanning by theta coordinate sections over arbitrary local test algebras; those are not consequences of the finite-field identity (2).

Inside `eq_of_hom`, the first use of this unpaid rigidity is the exact coordinate-bundle supplier

```lean
x₁.obj_isThetaStructure.pull_eq_of_picClass_eq
```

at `LiftedIsogenies.lean:142–144`, with `D.odd_card`, the two theta structures, and the class laws. It must produce literal pulled coordinate-bundle equality, after which `X.eq_of_list_eq` uses (5) and (8) to obtain `t`, and `X.embeds.ext` obtains `q_j`. Equality only in the Picard group or equality only on geometric points is insufficient. This is the first unpaid human rigidity supplier; the present report does not reconstruct its theta-coordinate spanning proof.

## Verification, corrections, and rejected routes

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run168_c2_basehom_frobenius.py
RUN168 C2 BASEHOM/FROBENIUS: PASS
checks=40 failures=0
```

The verifier authenticates the current intake and pinned sources, checks every source anchor above, verifies the \(q^r\)-fixed identity in prime fields and `GF(4)`, includes a wrong-exponent negative control, and checks finite epi cancellation for the selected linear map. It does not rerun the character-box subspace/fibre enumeration.

Rejected routes: assuming equal dimensions; replacing (Hq) by only the common \(\mu\); cancelling Frobenius; using `hN` as a base-map theorem; proving linearity without epi cancellation; geometric-point-only pairing; external torsion emptiness as internal level equality; or treating Picard-class equality as the exact bundle equality required by `eq_of_hom`. No Lean build, CI dispatch, native deletion, full graph scan, RH proof, or `O(N)` discovery claim is made. A1–C3 remain open.

## Downstream link

This pays the base-map/linearity/pairing portion of the selected `eq_of_hom` receiver and connects RUN167's unscaled `j` to RUN166's level and marked-section transport without adding a competing path.

**RESUME HERE:** independently reconstruct `ThetaObject.TorusModel.isRigid_pullback` beginning at `RigidFibres.lean:23–38`: preserve the valuation arc, algebraically closed residue field, arbitrary local algebra, constant-functions premise, eventual coordinate-section spanning, odd nonzero torsion choice, and exact coordinate bundle. Stop at the first unpaid spanning or theta-structure lemma; do not repeat Frobenius base-map, unscaled descent, or level transport.
