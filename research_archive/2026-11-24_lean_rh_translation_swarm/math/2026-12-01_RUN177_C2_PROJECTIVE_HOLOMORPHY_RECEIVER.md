# RUN177 — the first projective-holomorphy consumer of the combined theta receiver

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched downstream implication at the first actual caller; conditional on independent audit of this implication; RUN176 itself is independently accepted; no new Lean theorem, source subtraction, or global closure

## Pinned intake and exact next path

- Cathedral intake: `9902d21b918cc5b93adeb32c636fe8bd41db1ce4` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `fde2f4bbce5329014b5f52d376492f6da5fffafa`, `d2496c70afee545c59361fd82e6323a8b39214b2`, `4fa3d63996292eb20243e28d92151590367b597d`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Accepted supplier: RUN176 report blob `1cceff1ec0ffb5dcce3c3d7e23459f2a020a0d01`, verifier blob `f6b7dbd65615a01eaaaa438bd4fe64d6e23bc2d1`, independent audit blob `bbff1082350c9cad2dd70e2c1e47e33748d42b34`.
- Supplier declaration: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, lines 264–288.
- **First actual consumer:** `grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`, blob `b49eb22689f215ae9d81ccad33b24eff8e7fe961`, SHA-256 `420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784`, lines 204–210. The direct call is line 206; lines 207–209 build analytic Segre coordinates and their eventual homogeneous-coordinate certificate.
- Projective chart receiver: `grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`, blob `eaa6bde4656b02bb0307bedc120a6885de21457b`, SHA-256 `84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9`, lines 57–64 and 147–156.
- Segre supplier: `grh-compact/src/Lib/General/Geometry/TensorPowers.lean`, blob `f6e344f387364032e6a71224434d7062aac52489`, SHA-256 `4326891b06b0d98c4fc6e515a657735600d7a3cd52b8ee422a530adecdd66a74`, lines 64–83.
- Homogeneous-coordinate Segre lemma: `grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean`, blob `4ecc90cd2ddb8b68c32ea1e0295f9e1f772d6ef5`, SHA-256 `e2c6e4d54f857a41d2d3faad10b1e715189825f0c66293177e2be8cc249ea008`, lines 19–22.
- Torsion lift and theta-coordinate definitions: `grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean`, blob `27aa9578fb986f3273d9ef98111a211bbc231656`, SHA-256 `06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf`, lines 90–96 and 215–231.
- Downstream structure field: `grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean`, blob `351bd08e69b067f029357acbe4de7f8d7e87d6ac`, SHA-256 `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`, lines 123–136.

There are two literal references to `exists_analytic_thetaCoord` in `UniversalFamily.lean`: lines 206 and 233. This run proves the implication at the first one only. Line 210 then passes the resulting local holomorphicity `hs` to `exists_generic_member`. Lines 233–236 are the later, stronger construction of the `UniversalFamily.holomorphic` field and remain the exact next unprocessed direct reference. This ordering prevents the later uniformisation argument from being silently conflated with the projective-base argument proved here.

## 1. Exact statement and retained hypotheses

The local source statement at lines 205–209 is, with the implicit membership proof made explicit,

\[
\forall f\;\forall b\;\forall n:b\in f.U,\qquad
\operatorname{HolomorphicAt}\bigl(b'\mapsto C.\operatorname{point}(f,b').1\bigr)(b). \tag{1}
\]

Here `C` is the reduced closure constructed at lines 167–204, `emb` is its Segre projective embedding, and `hx` says that the unscaled theta vectors give homogeneous coordinates for every factor projection. By `HolomorphicFamily.lean:57–64`, (1) means: for every Zariski open containing the point and every regular function on it, nearby points stay in that open and the pullback regular function is complex analytic at `b`.

All hypotheses carried by the original `AnalyticFamily` remain in force. This step uses the RUN176 joint analyticity, its eventual unit, the pointwise analytic period map, finiteness of the level-torsion index, the previously constructed homogeneous coordinates `hx`, and the projective embedding `emb`. It does not remove connectedness, infinitesimal injectivity, form constancy, positivity, or any other field of the native structure.

## 2. Evaluate the same scaled theta functions in the same frame

Fix `f`, `b`, and `n : b ∈ f.U`. Apply the accepted RUN176 receiver once. To avoid collision with the source's line-bundle family named `c` at line 169, denote the returned scalar by \(\sigma\); it is exactly the same local scalar called `c` in RUN176. It satisfies

\[
F_t(b',z):=\sigma(b')\theta_{b',t}(z)
\quad\text{is analytic at }(b,z_0)
\text{ for every }z_0,t, \tag{2}
\]

and

\[
\forall^{\mathrm{eventually}} b'\to b,\qquad \sigma(b')\in\mathbf C^\times. \tag{3}
\]

For each level-torsion point \(\omega\), retain the original frame and put

\[
a_\omega(b')
= (f.\operatorname{torus} b').Q
  \bigl(\operatorname{toRealVectors}(\operatorname{ratLift}(f.\operatorname{frame},\omega))\bigr)
= (f.\operatorname{torus} b').\operatorname{torsionLift}(\omega). \tag{4}
\]

The native premise `f.analyticAt` makes \(b'\mapsto a_\omega(b')\) analytic at `b`. Composing (2) with

\[
b'\longmapsto (b',a_\omega(b')) \tag{5}
\]

therefore gives, for every theta label `t`,

\[
b'\longmapsto \sigma(b')\theta_{b',t}(a_\omega(b'))
\quad\text{analytic at }b. \tag{6}
\]

This is exactly `comp₂ analyticAt_id (f.analyticAt ...)` at lines 207–209. It neither chooses a new torsion lift nor asserts that \(\sigma\), the generator, or the unscaled theta coordinate is analytic separately.

## 3. The Segre product and the common-scalar equation

Let \(\Omega=D.\operatorname{levelTorsion}\), a finite type, and let \(\mu\) be a Segre multi-index selecting one theta label \(\mu(\omega)\) in every factor. Define

\[
P_\mu(b')
=\prod_{\omega\in\Omega}
  \sigma(b')\theta_{b',\mu(\omega)}(a_\omega(b')). \tag{7}
\]

Finiteness and (6) make every \(P_\mu\) analytic at `b`; this is the precise content of `Finset.analyticAt_fun_prod` on line 207. Because the *same* \(\sigma\) is used for every factor,

\[
\boxed{
P_\mu(b')
=\sigma(b')^{|\Omega|}
 \prod_{\omega\in\Omega}
 \theta_{b',\mu(\omega)}(a_\omega(b')). }
\tag{8}
\]

Equation (8) is the decisive downstream equation. Its exponent is independent of \(\mu\), so it is one projective rescaling of the entire Segre coordinate vector. A scalar depending on the theta label or on `μ` would not give (8) and would generally change the projective point. Separate factorwise units depending only on `ω` would still multiply every Segre coordinate by their common product, but RUN176 neither supplies nor needs that extra choice; the actual caller uses its one shared \(\sigma\).

For each factor \(\omega\), `hx` supplies the unscaled homogeneous-coordinate vector

\[
v_\omega(b')_t=\theta_{b',t}(a_\omega(b')). \tag{9}
\]

On the neighbourhood from (3), `IsHomogCoords.smul` says that \(\sigma(b')v_\omega(b')\) is again a homogeneous-coordinate vector for the same factor point. This is where the selected-point unit established in RUN176 is used. The Segre lemma `IsHomogCoords.pi` then multiplies the factor coordinates and proves that \((P_\mu(b'))_\mu\) is a homogeneous-coordinate vector for `C.point ⟨f,b'⟩`. No cancellation by an analytic inverse of \(\sigma\) occurs: only the algebraic fact that a nonzero scalar preserves homogeneous coordinates is needed.

## 4. Why analytic homogeneous coordinates imply (1)

The difficult last step is the chart argument expanded from `HolomorphicFamily.of_isHomogCoords` (`HolomorphicFamily.lean:147–156`). Eventual homogeneity gives a multi-index \(\mu_0\) with

\[
P_{\mu_0}(b)\ne0. \tag{10}
\]

Since \(P_{\mu_0}\) is analytic, hence continuous, it stays nonzero near `b`. The projective embedding `emb` supplies the affine chart where this coordinate is nonzero. On that chart, every regular function pulled back from the reduced closure is represented by a polynomial in the affine ratios

\[
\frac{P_\mu(b')}{P_{\mu_0}(b')}. \tag{11}
\]

Analyticity of the numerator and denominator, together with the neighbourhood nonvanishing from (10), makes each ratio analytic. Polynomial evaluation preserves analyticity. Thus every regular function near `C.point ⟨f,b⟩` pulls back to an analytic germ, and the same chart-neighbourhood argument proves nearby points remain in its domain. This is exactly the definition of `HolomorphicAt`, so (1) follows.

Equation (8) also shows directly that the RUN176 scalar disappears from (11):

\[
\frac{P_\mu}{P_{\mu_0}}
=\frac{\prod_\omega\theta_{\mu(\omega)}(a_\omega)}
       {\prod_\omega\theta_{\mu_0(\omega)}(a_\omega)}. \tag{12}
\]

This cancellation is an equality of projective ratios on the unit neighbourhood, not a proof that \(\sigma^{-1}\) is analytic and not a license to cancel the scalar in the earlier infinite-series argument.

## 5. Actual downstream link and scope boundary

The immediate use of (1) is `UniversalFamily.lean:210`:

```lean
choose b hb G using fun i ↦ exists_generic_member C.W.hom (f i).U.2 (f i).2 hs
```

Thus the proven implication supplies the holomorphic family needed to choose generic members of the reduced closure. The second direct theta receiver at `UniversalFamily.lean:233–236` combines scaled theta coordinates with homogeneous coordinates of the uniformisation and fills `UniversalFamily.holomorphic` from `UniversalPoints.lean:134–135`. It has additional coordinate multiplication and model hypotheses and is not proved here.

Adaptive local search compared three routes: make \(\sigma\) analytic, divide it out of every coordinate, or pass the already analytic scaled coordinates through the projective chart. The first is absent from RUN176; the second introduces an unnecessary inverse-analyticity obligation; equations (8)–(12) close the actual first caller with the existing unit and frame. After this success, resistance moves to the later direct reference at lines 233–236, not to a new theta generator or another scalar variant. This is a local context-sensitive choice, not a benchmarked URT speedup or an `O(N)` general proof-discovery claim.

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run177_c2_projective_holomorphy.py
RUN177 C2 PROJECTIVE HOLOMORPHY: PASS
checks=8004 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run177_c2_projective_holomorphy.py
PASS
```

The verifier authenticates the current live documents, accepted RUN176 receipts, seven pinned source files, both direct references, the first consumer and chart anchors. Exact finite-field controls check (8), common-scalar invariance of chart ratios, factorwise unit rescaling followed by Segre multiplication, failure at scalar zero, and a concrete label-dependent-scaling counterexample. They are not a Lean replay, a proof of analytic convergence, or a terminal dependency audit.

Rejected routes and failed stronger statements: analyticity of \(\sigma\); analyticity of the unscaled generator or theta vector; a label-dependent scalar; global nonvanishing; cancellation before the selected-point unit is known; a second frame or torsion lift; treating the first base-point consumer as the later uniformisation-field proof; or retiring the native theorem. No CI job, native engine run, source deletion, RH proof, or A1–C3 closure is claimed. Current recorded status remains verified native subtraction zero, A1–C3 OPEN, D/E conditional, and the ten-page target unmet.

**RESUME HERE:** independently audit equations (7)–(12) against `UniversalFamily.lean:204–210`, especially the finite Segre index, the factorwise use of the same eventual unit, and the affine-chart denominator. If accepted, continue at the second literal reference `UniversalFamily.lean:233–236`, preserving this same scalar, selected-point unit and frame while distinguishing its additional uniformisation coordinates.
