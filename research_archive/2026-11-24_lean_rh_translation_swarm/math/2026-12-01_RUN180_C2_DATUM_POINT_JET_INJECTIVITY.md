# RUN180 — datum-point jet injectivity at the first actual immersion receiver

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched implication at `UniversalFamily.isHolImmersionAt_datumPoint`; conditional pending independent audit; RUN179 holomorphy is independently accepted; no native replacement or RH closure

## Pinned intake and exact boundary

- Cathedral intake: `a1db09b42205360e05581dab02fe029378ea74c0` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `4a5d6bb91e22a400de64a2377af4780ef8bdd38c`, `2787b30c6781fb53890dbc071c92712865c866e9`, `872b9c933d1f649032cba3ddc81c49a65c54b653`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Accepted input: RUN179 report blob `748f7241b4ab1a62c440b0f6b0828ce8500c6257`, verifier blob `309fabf41d632e698b14cafe5b36c4119c7f2860`, independent audit blob `a37607a3e0cc4bac3e2ba13ee7534565b63c927f`.
- Target: `grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`, blob `b49eb22689f215ae9d81ccad33b24eff8e7fe961`, SHA-256 `420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784`, lines 75–90, with the new step exactly lines 85–90.
- Jet and pullback-immersion interfaces: `grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`, blob `eaa6bde4656b02bb0307bedc120a6885de21457b`, SHA-256 `84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9`, lines 66–78, 188–192 and 223–235.
- Fibre power, projections and datum point: `grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean`, blob `351bd08e69b067f029357acbe4de7f8d7e87d6ac`, SHA-256 `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`, lines 123–179 and 242–245.
- Moving point and unchanged inverse-period cancellation: `grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean`, blob `08ef4face0ff09f68b97acd5ba98146ff6437ff0`, SHA-256 `9c62a1dfd07aaa5ee75419df7559c08bdd7c8147c3741b92d219035a785731de`, lines 118–122.
- Original uniformisation map and period map: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 92–98.
- Pullback square for the fibre object: `grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean`, blob `bd3ea7d6355f81c816e7811596193b0a27612b99`, SHA-256 `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`, lines 166–184.
- First actual consumer of the injective half: `grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean`, blob `fc9ac013a589a298a1f5139d4107a0647abf1949`, SHA-256 `7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d`, lines 72–86.

RUN179 supplied and the independent audit accepted the holomorphic term `H` at `UniversalFamily.lean:80–84`, including finite/projective typeclass contracts, fixed structural point and the nonempty fibre index. This run neither reopens that proof nor infers immersion from joint monomorphism. It derives the remaining assertion in the pair defining `IsHolImmersionAt`.

## 1. Exact statement and jet semantics

Retain the original field `E` with `CMBase E`, PEL datum `D`, universal family `U` over `R`, analytic family `f`, `[NeZero ν]`, vectors `P : Fin ν → _`, nonzero level `𝔪`, parameter

\[
p=(b,z)\in \operatorname{BallBase}(D.Index)\times
   (\operatorname{Fin}(\nu)\to\operatorname{BallFibre}(E,D.Index)),
\qquad b\in f.U. \tag{1}
\]

Let

\[
\Psi(q)=U.\operatorname{datumPoint}_{\mathfrak m}
             (f.\operatorname{ballPoint}_{P}(q)).1. \tag{2}
\]

A tangent direction has the product form

\[
v=(\dot b,\dot z). \tag{3}
\]

In the native definition, `IsFirstOrderConst Ψ p v` is not an informal equality of derivatives. It is the statement that the square-zero point determined by applying every local regular function to the jet of `Ψ` equals its constant square-zero point; see `IsJet` and `IsFirstOrderConst` at `HolomorphicFamily.lean:66–74`. The implication proved here is

\[
\boxed{\operatorname{IsFirstOrderConst}(\Psi,p,v)\Longrightarrow v=0.} \tag{4}
\]

Together with accepted `H : HolomorphicAt Ψ p`, equation (4) is exactly the second field of `IsHolImmersionAt` and completes the human reconstruction of lines 75–90 under the original inputs.

## 2. The base projection kills \(\dot b\)

Let `x(b')` be the universal theta object modelled by the original `U.model (f,b')`; this is the object map inferred in the call to `f.holomorphic_immersive` on line 77. That theorem supplies

\[
I:\operatorname{IsHolImmersionAt}(x,b). \tag{5}
\]

Let \(\rho\) be the structure morphism from the fibre power to `U.base`. After the same `IsPt.eq_datumPoint` rewrite used by RUN179,

\[
\rho\circ\Psi(b',z')=x(b'), \tag{6}
\]

so this composite depends only on the first parameter. Compose the assumed constant jet in (4) with \(\rho\) using `IsJet.comp_hom`. The derivative of `Prod.fst` is

\[
D\operatorname{fst}_{(b,z)}(\dot b,\dot z)=\dot b. \tag{7}
\]

The equivalence `isJet_comp_iff hasFDerivAt_fst I.1` therefore converts the composed constant jet into

\[
\operatorname{IsFirstOrderConst}(x,b,\dot b). \tag{8}
\]

Now use the injective half `I.2`; it gives

\[
\dot b=0. \tag{9}
\]

This is exactly the `cases I.2 ...` at lines 85–86. It is essential that the jet is first composed with the *fibre-power structure map*: holomorphy of `x` alone does not imply (9), and a fibre projection alone need not detect a varying base.

## 3. Restrict to the fixed base before taking fibre derivatives

After substituting (9), restrict (2) along

\[
r_b(z')=(b,z'),\qquad Dr_b(\dot z)=(0,\dot z). \tag{10}
\]

The reverse direction of `isJet_comp_iff` with `hasFDerivAt_prodMk_right b z` and the accepted holomorphy `H` transports the original constant jet to a constant jet of `Ψ ∘ r_b` in direction \(\dot z\). This order matters: only after the base tangent is zero is the period map constant in this restricted derivative calculation.

Fix \(i\in\operatorname{Fin}(\nu)\). Compose that restricted jet with the actual right-summand projection

\[
\pi_{\operatorname{inr}(i)}:
U.family.fibrePower(NonzeroTorsion_{\mathfrak m}\sqcup\operatorname{Fin}(\nu))
\longrightarrow U.family.A. \tag{11}
\]

using `IsJet.comp_hom`. Put \(m_b=U.model(f,b)\), \(Q_b=(f.torus\,b).Q\), and let \(j_b\) be the morphism from the pulled-back fibre object to the total abelian scheme supplied by `ThetaObject.isGroupBaseChange`. The native definitions `ballPoint`, `pointOf_proj` and `TorusModel.π` simplify the projected restricted map to

\[
z'\longmapsto
\operatorname{atGeneric}\!left(m_b.uniformisation.expMap
   (z'(i)+Q_b(P_i))\right)\mathbin{\gg}j_b. \tag{12}
\]

Indeed the input to `m_b.π` is originally \(Q_b^{-1}(z'(i))+P_i\), and the same original period map is applied inside `π`; cancellation occurs before differentiation:

\[
Q_b\bigl(Q_b^{-1}(z'(i))+P_i\bigr)=z'(i)+Q_b(P_i). \tag{13}
\]

No derivative of \(Q_b^{-1}\) appears: after (9) the base `b`, frame, model, pullback square and \(Q_b(P_i)\) are all fixed.

## 4. Every right-summand coordinate is zero

Define

\[
g_i(z')=z'(i)+Q_b(P_i). \tag{14}
\]

Evaluation is continuous complex-linear and addition of the fixed vector does not change the derivative, hence

\[
Dg_i|_z(\dot z)=\dot z(i). \tag{15}
\]

The pullback square `ThetaObject.isGroupBaseChange` and the original uniformisation immersion give

\[
\operatorname{IsHolImmersionAt}
\left(w\mapsto\operatorname{atGeneric}(m_b.uniformisation.expMap(w))\gg j_b,
      z(i)+Q_b(P_i)\right) \tag{16}
\]

by `Uniformisation.immersive_of_isPullback`. Use its holomorphic half in `isJet_comp_iff ((hasFDerivAt_apply i z).add_const _)`. Equations (12) and (15) convert the projected constant jet into a constant jet of the map in (16) in direction \(\dot z(i)\). Its injective half therefore gives

\[
\dot z(i)=0. \tag{17}
\]

The source performs this argument for every `i` at lines 87–90. Function extensionality yields \(\dot z=0\); together with (9),

\[
v=(\dot b,\dot z)=(0,0). \tag{18}
\]

Only the `inr(i)` projections are needed at this derivative stage. The torsion projections, `[NeZero ν]`, `ofNonempty`, projectivity and fixed structure point remain indispensable in the accepted proof of `H`; none is silently removed. The right-summand argument preserves every original coordinate and does not assume that a jointly monomorphic family is analytically immersive.

## 5. Actual downstream link and remaining boundary

The injective half is consumed literally at `IntegralModel/ModelExistence.lean:81–83`. There, equality of two square-zero points is converted with `isFirstOrderConst_iff` into first-order constancy in the difference direction; `(U.isHolImmersionAt_datumPoint 0 h0).2` then gives that the difference is zero. The holomorphic half is used again at lines 83–86 to transport and compare jets. Thus (4) is an actual caller-facing implication, not an isolated reformulation.

Adaptive local search considered four routes. Inferring immersion from RUN179 joint monomorphism was rejected because algebraic point separation alone does not prove tangent injectivity. Differentiating the moving inverse was rejected because (9), then (13), removes it. Using torsion projections to kill fibre tangents was rejected because the native proof has direct labelled right-summand coordinates and does not assume a nonempty torsion subtype. Rebuilding pullback immersion from affine coordinates was rejected because `immersive_of_isPullback` is the exact native theorem retaining the original square.

This is a conventional chain-rule and immersion argument selected by context-sensitive backtracking. It is not a benchmarked URT advantage, an `O(N)` proof-discovery claim, a Lean replay, a dependency retirement, or proof of RH.

## 6. Reproducible checks and status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run180_c2_datum_point_jet_injectivity.py
RUN180 C2 DATUM-POINT JET INJECTIVITY: PASS
checks=1410702 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run180_c2_datum_point_jet_injectivity.py
PASS
```

The verifier authenticates the live intake, accepted RUN179 receipts, all seven pinned source files, the exact base-jet and fibre-jet caller expressions, the pullback immersion, and the first downstream consumer. Finite linear controls test product-tangent reconstruction, evaluation-plus-constant derivatives, every-coordinate necessity and the failure of base-only or incomplete-coordinate arguments. These controls check the algebraic skeleton only; they are not a Lean kernel replay or an independent proof of the analytic/algebraic geometry interfaces.

Rejected stronger statements and failed routes: joint monomorphism implies immersion; base immersion alone kills fibre tangents; one fibre coordinate detects all fibre directions; the period inverse must be differentiated; the pullback morphism may be omitted; the torsion subtype is nonempty; `HolomorphicAt` alone is injective; or RUN179 can be retired after this derivation. No CI job, native engine run, source deletion, source reduction, axiom change, dependency retirement, A1–C3 closure or RH proof is claimed. Current recorded status is a 13,222-word live spine, A1–C3 OPEN, D/E conditional, zero verified native subtraction and the ten-page objective unmet.

**RESUME HERE:** independently audit equations (6)–(18) against `UniversalFamily.lean:85–90`, especially the direction of both `isJet_comp_iff` uses, the identity of the fibre-power structure map, the fixed-base simplification (12), and the pullback square in (16). Then connect the accepted complete immersion theorem only to its literal callers in `ModelExistence.lean:81–86`; do not reopen RUN179 or create another immersion variant.
