# RUN181 — first `Model.tangent` caller: square-zero specialization is injective

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched implication at `ModelExistence.lean:80–83`; conditional on the independently accepted RUN180 datum-point immersion; the later conjugacy/jet-uniqueness field at lines 83–86 remains open; no native replacement or RH closure

## Pinned intake and exact boundary

- Cathedral intake: `3b2458e413242a385d13432456c93103258e7d3e` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `4a5d6bb91e22a400de64a2377af4780ef8bdd38c`, `e6a27dbf6f3e9af8cda2b970c19ca5b3f39ba075`, `bed7e6e995f3f33fee0ef8d0d533cd385487a9ea`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Accepted input: RUN180 report blob `078db579f7499df197e11002f6bb381756d965b4`, verifier blob `0cbe216adda47d2576f5a83652c25960bdd1c16d`, independent audit blob `e872e82f46418704cbcd1da6484c85e4aeac14ad`.
- Target: `grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean`, blob `fc9ac013a589a298a1f5139d4107a0647abf1949`, SHA-256 `7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d`, lines 72–86, with the new implication exactly lines 80–83.
- Receiving definition: `grh-compact/src/Lib/General/Geometry/LocalTerms.lean`, blob `e924464dc0410fb445bc48e63ba53458755d47e1`, SHA-256 `6914f768cf32673071a6af0d116086cf7797590ffece73ef5ba4ab5d2877084e`, lines 63–80.
- `Model.tangent` field: `grh-compact/src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean`, blob `0eff57ba126347876b3697fffaa11308ad6de073`, SHA-256 `90b09b195b7a871ad845d7911b13e9c12aa1c6087a5c0a3b575069a5f2989039`, lines 54–81.
- Jet semantics and derivative criterion: `grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`, blob `eaa6bde4656b02bb0307bedc120a6885de21457b`, SHA-256 `84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9`, lines 66–78, 184–204 and 223–232.
- Accepted immersion producer: `grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`, blob `b49eb22689f215ae9d81ccad33b24eff8e7fe961`, SHA-256 `420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784`, lines 75–90.
- Analytic chart preserving the original base point, frame and fixed-point hypotheses: `grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean`, blob `08ef4face0ff09f68b97acd5ba98146ff6437ff0`, SHA-256 `9c62a1dfd07aaa5ee75419df7559c08bdd7c8147c3741b92d219035a785731de`, lines 139–190.

The manager assigned only the first new implication after RUN180. Accordingly this run reconstructs the injectivity component in the `IsTangentPoly` witness and stops before the next conjunction component. It does not reopen RUN179 holomorphy or RUN180 immersion.

## 1. Original hypotheses and the exact receiver

Retain every hypothesis of `Model.tangent`: a level index `i`; (g,\alpha,a,z,\mu); membership (g.1\in s_i); separability of the characteristic polynomial of (z); the equality between the reflection of (a) and the prescribed eigen-reflection; and the level-isomorphism from (a\cdot(g,\alpha)) back to (a). Retain also the original field, PEL datum, universal family, neatness, beta identity, safe-place goodness and positive marked-point count from `exists_model`.

For a correspondence (c:W\to Z), (u:W\to Z), a base point (y\in W(\mathbf C)), and a polynomial (P), `LocalTerms.lean:77–80` defines `IsTangentPoly d c u y P` by witnesses (T,v,A). With

\[
 f_v(x)=W\!\left(\operatorname{TrivSqZeroExt.map}(\operatorname{ev}_x)\right)(v), \tag{1}
\]

the first non-structural field after dimension and base-point compatibility is

\[
\boxed{x\longmapsto c(f_v(x))\text{ is injective}.} \tag{2}
\]

In `ModelExistence.lean:72–80`, `exists_ball_family a` supplies an analytic family with (f.\operatorname{ballPoint}_{a.P}(0)=a), and the fixed-point hypotheses supply an endomorphism (K). Holomorphy of the graph-closure point supplies a universal jet (\sigma) with dual-valued square-zero coefficients. The `exact` tuple at lines 78–86 uses

\[
T=\operatorname{BallBase}(D.Index),\qquad v=\sigma,\qquad A=K. \tag{3}
\]

The lambda `fun x y e ↦ ...` at lines 80–83 is exactly the proof of (2); it is not a free-standing tangent lemma.

## 2. Specializing the universal jet

Put

\[
\Phi(q)=U.\operatorname{datumPoint}_{1}
          \bigl(f.\operatorname{ballPoint}_{a.P}(q)\bigr).1. \tag{4}
\]

For (x\in T), evaluation on (x) is the complex-linear map

\[
\operatorname{ev}_x:T^\vee\longrightarrow\mathbf C,
\qquad \lambda\longmapsto\lambda(x). \tag{5}
\]

Let

\[
\tau_x=\operatorname{Spec}\!\left(
 \operatorname{TrivSqZeroExt.map}(\operatorname{ev}_x)
 \right)\circ\sigma. \tag{6}
\]

The local statement `T x` at lines 74–76 is

\[
\operatorname{IsJet}(q\mapsto (C_i.\operatorname{point}
 (f.\operatorname{ballPoint}_{a.P}(q))).1,
 0,\operatorname{ev}_x,\tau_x). \tag{7}
\]

Postcompose (7) by the actual leg (C_i.W\to U.base), then use the eventual equality `hc` which identifies that composite with (4). `IsJet.comp_hom` and `IsJet.congr` give the source term `S x`:

\[
S_x:\operatorname{IsJet}(\Phi,0,\operatorname{ev}_x,c(\tau_x)). \tag{8}
\]

No base point, frame, cover leg or square-zero coefficient module has been changed in this passage.

## 3. Equality of target jets kills the difference direction

Assume the antecedent of injectivity,

\[
e:c(\tau_x)=c(\tau_y). \tag{9}
\]

Fix an arbitrary open neighbourhood (V) of (\Phi(0)), a regular section (r) on (V), and the required landing proof. By the definition of `IsJet`, (8) says

\[
r(c(\tau_x))=
 \operatorname{inl}(r(\Phi(0)))+
 \operatorname{inr}\bigl(D(r\circ\Phi)_0(x)\bigr), \tag{10}
\]

and likewise

\[
r(c(\tau_y))=
 \operatorname{inl}(r(\Phi(0)))+
 \operatorname{inr}\bigl(D(r\circ\Phi)_0(y)\bigr). \tag{11}
\]

Apply (r) to (9), substitute (10) and (11), and take the square-zero (`snd`) coordinate. This is the exact composite equality in `ModelExistence.lean:82–83`, and it yields

\[
D(r\circ\Phi)_0(x)=D(r\circ\Phi)_0(y). \tag{12}
\]

The Fréchet derivative is linear in its tangent input, so

\[
D(r\circ\Phi)_0(x-y)=0. \tag{13}
\]

Because (V,r) and the landing proof were arbitrary, `isFirstOrderConst_iff` converts (13), with no converse hypothesis lost, into

\[
\operatorname{IsFirstOrderConst}(\Phi,0,x-y). \tag{14}
\]

The independently accepted RUN180 theorem supplies the injective half

\[
(U.\operatorname{isHolImmersionAt\_datumPoint}(0,h_0)).2:
\operatorname{IsFirstOrderConst}(\Phi,0,w)\Longrightarrow w=0. \tag{15}
\]

Apply (15) to (14): (x-y=0). Therefore

\[
\boxed{x=y,} \tag{16}
\]

which is exactly (2). The source realizes the final algebraic conversion as `sub_eq_zero.1`.

The order is essential. Equality (9) is equality of the target square-zero points, not merely equality of their reductions to ordinary complex points. The common `inl` coordinate alone contains no tangent information; the `snd` coordinate gives (12). Conversely, derivative equality for one chosen regular section is insufficient: (14) requires every local regular section. The immersion, not holomorphy alone, then supplies the last injectivity step.

## 4. Liu v1 and literature scope

The current arXiv record inspected in this run is `arXiv:2611.38136v1`, submitted 27 November 2026, and the PDF header and numbering agree with v1. Proposition 5.3 is on printed page 31 and uses the already crosswalked covolume/index subtraction; Sections 45–47 occur on printed pages 545–550. Project receipt `integration/RUN177_LIU_V1_COMMON_INDEX_COVOLUME_CROSSWALK.md` (blob `43ff4c30f4b3c939bcee0838c6c3cda3b82bd08f`) owns that separate scalar junction.

Text searches of the 603-page v1 PDF found no occurrence of “tangent polynomial”, “square-zero”, “immersion”, or “Kuga”; its occurrences of “jet” concern analytic theta/Schur jets, not the scheme-valued dual-number point (6). Therefore Liu v1 does not independently justify (8)–(16), and importing its global RH claim or its unrelated jet injectivity would be invalid. For this local caller the exact source file instead identifies Harris–Taylor (2001), III.4 and Kottwitz (JAMS 5 (1992), §5) as provenance for the integral Kuga–Sato model theorem. Those primary results were not independently re-proved in this run; equations (8)–(16) reconstruct only the explicit native caller after its stated model inputs.

## 5. Adaptive search, checks and remaining boundary

The live alternatives were recomputed after identifying the `IsTangentPoly` field. A direct appeal to equality of complex reductions was rejected because it discards the nilpotent coordinate. Proving injectivity from (K) was rejected because (K) belongs to the *next* correspondence condition and is not needed for (2). Rebuilding RUN180 was rejected after its audit accepted the precise immersion. Importing Liu's analytic full-jet injectivity was rejected because it has a different object and premises. The surviving shortest route is (9) → (12) → (14) → (16).

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run181_c2_tangent_poly_injective_caller.py
RUN181 C2 TANGENT-POLY INJECTIVE CALLER: PASS
checks=6441704 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run181_c2_tangent_poly_injective_caller.py
PASS
```

The verifier authenticates the live intake, accepted RUN180 receipts, Liu crosswalk and six pinned source files; it checks the exact `IsTangentPoly` conjunction and caller anchors. Finite dual-number controls test that equality of full pairs yields equality of derivative coordinates, that linear derivative subtraction is exact, and that an injective immersion matrix kills the difference. Negative controls retain a nonzero kernel when either the nilpotent coordinate or immersion injectivity is removed. These controls are not a Lean kernel replay or an independent proof of the analytic/algebraic geometry interfaces.

No CI run, native engine run, source deletion, source reduction, axiom change, dependency retirement, A1–C3 closure or RH proof is claimed. Current recorded status remains a 13,222-word live spine, A1–C3 OPEN, D/E conditional, zero verified native source subtraction and the ten-page objective unmet.

**RESUME HERE:** reconstruct only `ModelExistence.lean:83–86`, the next `IsTangentPoly` conjunction field

\[
\forall x,\quad u(f_v(x))=c(f_v(Kx)),
\]

by the displayed `isJet_comp_iff` and `IsJet.unique` term. Preserve the same (T,v,K), base point, frame, cover leg, eventual fixed-point equality and audited holomorphic half. Do not redo injectivity or claim the final polynomial identity before separately checking `k.2`.
