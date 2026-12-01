# RUN173 — C2 `ModelAlongArc` analytic receiver

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** source-matched receiver derivation for the actual `exists_analytic_thetaCoord` caller; no new Lean theorem and no dependency retirement

## Pinned intake and exact scope

- Cathedral intake: `88f16c518422d664e807b3cafd9d50420c8924e1` on `newtons-cathedral` (refreshed after the branch advanced during this run).
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `6b2f8a237230d378048e0f0eed81112e3ed0fc51`, `02aa6c8f0a44f609d4693f80e904f7e602489e25`, `92229208b3f5e82f3462fc7d7c0cd9bb76f17f70`.
- Direct analytic supplier: RUN172 report blob `dd6d354db20fab254fa2ca9b4b191e0bccf224ec`; verifier blob `99f2ca61e813f76a8c2bb8606ab538e532250910`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Receiver: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 247–288.
- Analytic supplier: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 102–123.
- Coordinate-line supplier: `grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean`, blob `27aa9578fb986f3273d9ef98111a211bbc231656`, SHA-256 `06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf`, lines 208–223.
- Named differentiation lemma: `grh-compact/src/Lib/General/Analysis/HolomorphicIntegral.lean`, blob `d9ebd5a7de243d71536020719fc2fdc3cae482e6`, SHA-256 `993f648fa6d0db7f6a3f987f033cb131a4cdc89045a3c7e6d03073c5e9bd80cd`, lines 92–107.

The manager assignment is deliberately narrow: pay the independently live analytic receiver at `ModelAlongArc.lean:264–288`. The already accepted Fourier dimension route is not revisited.

## Exact theorem and hypotheses

Let `f : AnalyticFamily D`, let `b₀ ∈ f.U`, and write `A_b=f.torus b`. The source hypotheses retained here are:

1. `f.U` is open and connected;
2. for every `b∈f.U` and every fibre vector `w`, the map `b' ↦ A_{b'}.Q w` is complex analytic at `b`;
3. the frame and Hermitian form are constant after transport:
   \[
   \beta_b=\beta_{b'},\qquad B_b(Q_bw,\cdot)=B_{b'}(Q_{b'}w,\cdot);
   \tag{1}
   \]
4. `Re B_b(u,u)>0` for every `u≠0`.

The receiver conclusion is exactly that there exists `c : b ↦ ℂ` such that, for every fibre point `z` and torsion coordinate `t`,

\[
(b,z')\longmapsto c(b)\,\theta_{b,t}(z')
\quad\text{is analytic at }(b_0,z),
\tag{2}
\]

and `c(b)` is a unit for all `b` in some neighbourhood of `b₀`. It does **not** assert that the unscaled coordinate is analytic, that one scalar works globally on `U`, or that `c` is globally nonzero.

## The actual receiver bridge

Define the change of fibre coordinates used by the Lean caller:

\[
Q_b:=A_{b_0}.Q^{-1}\circ A_b.Q.
\tag{3}
\]

Thus `Q_{b₀}=id`. Openness of `f.U` and hypothesis 2 give, on one neighbourhood of `b₀`, analyticity of `b↦Q_bx` for every fixed `x`. Positivity at the centre becomes

\[
\operatorname{Re}B_{b_0}(x,Q_{b_0}x)
=\operatorname{Re}B_{b_0}(x,x)>0\qquad(x\ne0),
\tag{4}
\]

which is precisely the centre hypothesis of RUN172's `summable_and_analyticAt_tsum`.

The application at lines 276–279 then composes that theorem with

\[
(b,z')\longmapsto
\bigl(b,\;\xi_0,\;z'-Q_b w_0,\;z'\bigr),
\quad
\xi_0:=B_{b_0}(w_0,\cdot),\quad w_0:=w(b_0).
\tag{5}
\]

For `l` in the fixed base lattice, the exponent supplied by RUN172 is therefore

\[
X_b(l;z')=
B_{b_0}(w_0,z'-Q_bw_0+Q_bl)
-B_{b_0}(l,z')-\tfrac12 B_{b_0}(l,Q_bl).
\tag{6}
\]

Equation (1), the definitions of the canonical multiplier, integral action and Riemann form, and membership in the transported class lattice identify (6) with the moving Poincaré exponent. The equivalence

\[
l\longmapsto Q_bl
\tag{7}
\]

between the fixed and moving lattice subtypes is the `subtypeEquiv` used at lines 281–283; its `tsum_eq` reindexes the absolutely summable series without changing its value. This step is necessary: constancy of the form alone does not identify two sums over different subtype lattices.

The resulting function `hφ(b,z')` is jointly analytic at `(b₀,z)` for every `z`. The source next uses the nonzero diagonal value `hz` from `poincareSeries_spec` and the coordinate-line identity `hc` to obtain

\[
hφ(b_0,z)\ne0.
\tag{8}
\]

Continuity of the curry `b↦hφ(b,z)` turns (8) into eventual nonvanishing, so its chosen scalar `c(b)` is a unit near `b₀`. Finally the explicit exponential defining `normalizedShift` is analytic, as are `b↦Q_bw_0` and the fibre projection; multiplying these factors by `hφ` proves (2). This is the complete short bridge from RUN172 to the actual receiver.

## Exact uniformity boundary

RUN172's single summable majorant is uniform on a neighbourhood of the one centre `(b₀,ξ₀,z-Q_{b₀}w₀,z)`. The compact unit sphere in its proof is used only to choose one decay constant over lattice directions. After composition with (5), this yields local joint analyticity in `(b,z')`.

There is no compact subset of the whole parameter domain `f.U` in this call, and no global lower bound for `Re B_b`. The only parameter uniformity consumed by `ModelAlongArc` is local near `b₀`; the only global compactness consumed by RUN172 is the finite-dimensional unit sphere. Conflating these two scopes would add an unsupported hypothesis.

The named analytic interchange is `eventually_differentiableAt_integral` (`HolomorphicIntegral.lean:95–107`). Its exact inputs are an integrable majorant, strong measurability, eventual pointwise complex differentiability, and the same eventual norm bound. RUN172 supplies all four before identifying the counting-measure integral with the lattice `tsum`.

## Retained upstream inputs and actual status

This receiver bridge does not manufacture either of the following inputs:

- `poincareSeries_spec` (`ModelAlongArc.lean:271–272`) supplies the Poincaré family `S`, the vector `w`, and the nonzero diagonal seed `hz`;
- `PeriodMap.exists_thetaSpace_lagrangian_le_span` (`ThetaTorus.lean:208–219`) is a chosen nonzero generator of the one-dimensional theta line; its `.2.2` supplies the scalar expansion `hc` used at lines 273–274.

They are native upstream theorems, not new axioms, but they remain separate audit obligations. In particular, RUN173 pays the analytic transport/reindexing receiver and preserves these algebraic/nonvanishing premises rather than hiding them inside the phrase “theta coordinates vary analytically.”

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run173_c2_model_along_arc.py
RUN173 C2 MODEL-ALONG-ARC RECEIVER: PASS
checks=507 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run173_c2_model_along_arc.py
PASS
```

The verifier authenticates the four pinned source files, live documents and RUN172 receipts; checks the exact caller, coordinate change, composition, reindexing, nonvanishing and final multiplication anchors; and exhaustively checks finite permutation reindexing and local nonzero-scalar controls. These controls are not a Lean replay, CI receipt, or proof of the infinite-series theorem.

Rejected routes: global analyticity on all of `f.U`; a uniform positive constant over all parameters; omitting `f.U.2.eventually_mem h₀`; treating (1) as equality of sums without the lattice equivalence (7); assuming `Q_b=id` away from `b₀`; claiming `c` is globally nonzero; or suppressing `poincareSeries_spec` and the one-dimensional coordinate-line supplier. No native baseline was changed. No theorem is retired. No RH proof, A1–C3 closure, source compression, or `O(N)` proof-discovery claim is made.

**RESUME HERE:** independently audit the two retained inputs at the exact call: first the nonzero diagonal `hz` returned by `poincareSeries_spec`, then the `.2.2` scalar expansion from `exists_thetaSpace_lagrangian_le_span`. Preserve the local-only parameter scope and do not reopen the dimension or Gaussian arguments.
