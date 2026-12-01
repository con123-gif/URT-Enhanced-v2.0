# RUN178 — second theta consumer: the `UniversalFamily.holomorphic` field

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched downstream implication at the second literal caller; conditional pending independent audit; prior combined theta and first projective receiver are independently accepted; no new Lean theorem, source subtraction, or global closure

## Pinned intake, correction, and exact caller

- Cathedral intake: `647b220580f13ae0fc645bc1457db65957fa9955` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `4fa82ef615bfd42793719b54b4f68c21cc723a96`, `fdc9cdf394df93ed64cb9d6d20c7bafa07a29073`, `5271e39418ba88e058cea942ba7ead42fd2afbe7`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Accepted first receiver: RUN177 report blob `6aec72cde81c66b179e57e3b09183ab6b7783966`, verifier blob `fc108c366e1d258bcb563453315b640da7935032`, independent audit blob `da6b2217adfdbd8e9fec34770f120fc64a661468`.
- **Actual second caller:** `grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`, blob `b49eb22689f215ae9d81ccad33b24eff8e7fe961`, SHA-256 `420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784`, lines 222–236. The manager board's `Uniformisation/UniversalFamily.lean` is a path typo; RUN177 and the pinned tree confirm `ThetaModuli/UniversalFamily.lean`.
- Field being filled: `grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean`, blob `351bd08e69b067f029357acbe4de7f8d7e87d6ac`, SHA-256 `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`, lines 123–136.
- Joint scaled-theta supplier: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 247–288.
- Germ and local homogeneous-coordinate receivers: `grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`, blob `eaa6bde4656b02bb0307bedc120a6885de21457b`, SHA-256 `84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9`, lines 97–103, 121–156.
- Combined projective embedding: `grh-compact/src/Lib/General/Geometry/TensorPowers.lean`, blob `f6e344f387364032e6a71224434d7062aac52489`, SHA-256 `4326891b06b0d98c4fc6e515a657735600d7a3cd52b8ee422a530adecdd66a74`, lines 20–31.
- Scalar and product homogeneous-coordinate lemmas: `grh-compact/src/Lib/General/Geometry/ProjectiveSpace.lean`, blob `e491e7a52633f72d8e7612028185703ff8839ba9`, SHA-256 `588b6b7785bb9a4f19ce9b10ed1b2940cd39ca2d6b605e0f7a028b1f39bd1495`, lines 200–220.
- Model equality supplier: `grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean`, blob `4ecc90cd2ddb8b68c32ea1e0295f9e1f772d6ef5`, SHA-256 `e2c6e4d54f857a41d2d3faad10b1e715189825f0c66293177e2be8cc249ea008`, lines 70–86.
- Fibre projective embedding: `grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean`, blob `bd3ea7d6355f81c816e7811596193b0a27612b99`, SHA-256 `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`, lines 128–145.

The RUN177 audit accepts the first receiver only after correcting its polynomial-only shortcut: on an arbitrary smaller open, a regular germ is locally `G/H^n`, with a second denominator distinct from the nonzero projective chart coordinate. This run uses that corrected, audited `hs`; it does not reuse the superseded sentence from RUN177 §4.

## 1. Exact quantified conclusion and inherited hypotheses

Retain the full hypotheses of `nonempty_universalFamily` (`UniversalFamily.lean:158–160`): a field `E` with `CMBase E`, PEL datum `D`, a localization `R ⊂ E`, the non-zero-divisor condition `hM`, and good reduction `hR` at every maximal ideal. Retain every object already constructed in its proof: the reduced closure `C`, its projective embedding `emb`, the theta family `X`, and for every analytic datum `(f,b')` a torus model `m (f,b')` satisfying the equality `hm`

\[
(m(f,b')).\theta(z,t)= (f.\operatorname{torus}b').\thetaCoord(t)(z). \tag{1}
\]

Equation (1) is exactly the conclusion at `FamilyFromPoints.lean:85–86`, with argument order rewritten for readability.

The field required by `UniversalPoints.lean:134–135` is: for every analytic family `f`, every `b`, every proof `h:b∈f.U`, and every fibre vector `z`,

\[
\operatorname{HolomorphicAt}(\Phi_f)(b,z), \tag{2}
\]

where

\[
\Phi_f(b',z')=
\operatorname{atGeneric}\bigl((m(f,b')).\operatorname{uniformisation}.\operatorname{expMap}\bigr)(z')
\;\mathbin{\gg}\;
\bigl(X.\operatorname{toFamily}(C.\operatorname{point}(f,b').1)\bigr).1. \tag{3}
\]

The native line 233 lambda quantifies in precisely this order: `fun f b h z ↦ ...`.

## 2. Two accepted local coordinate systems

Fix arbitrary `f,b,h,z` as in (2). Apply the accepted combined theta receiver once and denote its one shared scalar by \(\sigma\). It returns

\[
U_t(b',z'):=\sigma(b')\theta_{b',t}(z')
\quad\text{analytic at }(b,z)\text{ for every }t, \tag{4}
\]

and

\[
\forall^{\mathrm{eventually}}b'\to b,\qquad \sigma(b')\in\mathbf C^\times. \tag{5}
\]

No analyticity of \(\sigma\) or of the unscaled theta generator is asserted.

Next apply `HasGermAt.exists_isHomogCoords` to the independently audited first receiver

\[
hs(h):\operatorname{HolomorphicAt}\bigl(b'\mapsto C.\operatorname{point}(f,b').1\bigr)b
\tag{6}
\]

and the linear system underlying `emb`. This gives a finite coordinate family \(p_j(b')\) such that

\[
p_j\text{ is analytic at }b\quad\text{for every }j, \tag{7}
\]

and, eventually at `b`, \((p_j(b'))_j\) is a homogeneous-coordinate vector for the base point `C.point(f,b')`. This is the `⟨_,k,r⟩` match on line 233. These `p_j` are local analytic coordinates supplied by the corrected germ theorem; they need not be identified with the explicit Segre products used to prove (6). In particular, no extra power \(\sigma^{|\Omega|}\) is inserted at this second caller.

## 3. The one combined coordinate equation

For a fibre theta label `t` and a base label `j`, define

\[
\boxed{
Q_{t,j}(b',z')
=U_t(b',z')p_j(b')
=\sigma(b')\theta_{b',t}(z')p_j(b'). }
\tag{8}
\]

Equation (8) is exactly line 234's

```lean
(u ..).mul ((k _).comp analyticAt_fst)
```

The first factor is analytic at `(b,z)` by (4); the second is analytic because `p_j` is analytic at `b` and is composed with the first projection `(b',z')↦b'`. Therefore every \(Q_{t,j}\) is analytic at `(b,z)`.

The line bundle for these coordinates is the tensor/Segre product of the fibre embedding `X.embeds` with the pullback of the base embedding `emb`. `TensorPowers.lean:27–31` proves that

\[
X.\operatorname{embeds}.\operatorname{mul}(emb) \tag{9}
\]

is a projective embedding of the total theta family over the fixed base ring.

## 4. Eventual homogeneous coordinates for the actual total point

Intersect the two neighbourhoods from base homogeneity and (5), then pull them back along the first projection to a neighbourhood of `(b,z)`. This is precisely

```lean
((r.and v).prod_inl_nhds _)
```

at line 235. At a point `w=(b',z')` in this neighbourhood:

1. The torus model's `hasThetaCoords.4 z'` says that the unscaled vector
   \((\theta_{b',t}(z'))_t\) is homogeneous for the uniformised fibre point. Equation (1), used by the source rewrite `[hm]`, identifies the model's coordinate function with the actual `thetaCoord` in (4).
2. Since \(\sigma(b')\) is a unit, `IsHomogCoords.smul` makes
   \((U_t(b',z'))_t\) homogeneous for the *same* fibre point. This is the only use of the selected-point unit in this caller.
3. The vector \((p_j(b'))_j\) is homogeneous for the base point by (7)'s eventual certificate. Pulled to the total space, it remains the base homogeneous vector.
4. `IsHomogCoords.mul` multiplies the two vectors and proves that
   \((Q_{t,j}(b',z'))_{(t,j)}\) is homogeneous for the actual total point \(\Phi_f(w)\) with respect to (9).

The crucial algebra is simply

\[
Q_{t,j}=\sigma\,(\theta_t p_j), \tag{10}
\]

so the same nonzero scalar rescales every pair `(t,j)`. A theta-label-dependent scalar would generally change the total projective point. There is no division by \(\sigma\), no analytic inverse, and no second generator or frame.

## 5. From coordinates to the native holomorphic field

The points (3) all have the same composite structure point in `Spec R`; native line 234 supplies this as

```lean
(hb := by simp; rfl)
```

This fixed-base hypothesis is required by `HasGermAt.of_isHomogCoords`. Apply that theorem to the projective embedding (9), the analytic coordinate family (8), and the eventual homogeneous-coordinate certificate above. It chooses a nonzero coordinate chart, keeps its denominator nonzero locally, and then uses the corrected `of_affine` argument for arbitrary smaller opens: a regular germ is represented on a principal open by `G/H^n`, with `H` locally nonzero. Hence every regular function near \(\Phi_f(b,z)\) pulls back to an analytic germ and nearby points stay in its domain. This proves (2), exactly filling `UniversalFamily.holomorphic`.

The first receiver at lines 204–210 and this second receiver are therefore distinct:

- the first proves the base map `b'↦C.point(f,b')` holomorphic using finite level-torsion Segre products;
- the second uses that result to obtain local analytic base coordinates, then tensors them with the fibre theta coordinates to prove the total uniformisation map (3) holomorphic.

The next actual consumers are `UniversalFamily.lean:75–84`: line 77 passes `U.holomorphic f _ hp` into `f.holomorphic_immersive`, and lines 83–84 use it again in the jointly-monomorphic proof of `UniversalFamily.isHolImmersionAt_datumPoint`. Those immersion deductions are not proved here.

## Adaptive reduction and verification boundary

Three local routes were compared: identify the base coordinates with the explicit RUN177 Segre vector, construct analytic unscaled theta coordinates, or use the native local-coordinate output of the accepted `hs`. The first adds a needless coordinate-choice equality; the second asks for unsupported analyticity of \(\sigma^{-1}\); equation (8) closes the actual caller with the exact `k,r,u,v` data already present. After that success the only local analytic work is the established projective germ theorem, including its `G/H^n` correction. Resistance therefore moves to auditing (8)–(10) and then to the immersion consumer, not to another theta variant. No URT speedup or general `O(N)` proof-discovery claim is made.

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run178_c2_universal_family_holomorphic.py
RUN178 C2 UNIVERSAL FAMILY HOLOMORPHIC: PASS
checks=2112055 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run178_c2_universal_family_holomorphic.py
PASS
```

The verifier authenticates the current live documents, accepted RUN177 receipts, eight pinned source files, the exact second call, the model-coordinate rewrite, combined embedding, neighbourhood intersection, fixed-base hypothesis, and next consumers. Finite-field controls check (8)–(10), nonzero Segre products, common-scalar projective invariance, independent rescaling of the base coordinates, zero-scalar collapse, and a label-dependent-scaling counterexample. They do not test complex analyticity, replace the localized germ proof, or constitute a Lean replay.

Rejected routes and failed stronger statements: the superseded polynomial-only interpretation of arbitrary regular germs; identifying `p_j` with a chosen explicit RUN177 coordinate vector; inserting \(\sigma^{|\Omega|}\) into the second receiver; analyticity or global nonvanishing of \(\sigma\); analyticity of unscaled theta coordinates; cancellation before the unit neighbourhood; a second frame or generator; or treating holomorphicity as immersion. No CI job, native engine run, source deletion, dependency retirement, RH proof, or A1–C3 closure is claimed. Recorded status remains verified native subtraction zero, A1–C3 OPEN, D/E conditional, and the ten-page target unmet.

**RESUME HERE:** independently audit equations (8)–(10) against `ThetaModuli/UniversalFamily.lean:233–236`, checking the exact total point after `[hm]`, the pullback of the base homogeneous vector, the fixed `Spec R` structure point, and the two neighbourhood certificates. If accepted, trace only the first new inference in `UniversalFamily.isHolImmersionAt_datumPoint` at lines 75–84; do not reopen either theta receiver.
