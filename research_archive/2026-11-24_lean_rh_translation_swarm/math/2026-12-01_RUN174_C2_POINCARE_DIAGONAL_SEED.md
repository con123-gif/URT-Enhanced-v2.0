# RUN174 — C2 Poincaré diagonal nonvanishing seed

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** source-matched derivation of the exact `hz` input consumed by `ModelAlongArc`; the one-dimensional theta-line generator remains separate; no new Lean theorem

## Pinned intake and exact target

- Cathedral intake: `377084aab43ea60052ab073d7261fbe49dfa771b` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `e21c3c8db51e9ef46ef717c689ca592e5404724d`, `434b22303a08cc9421650619671fea274f28a9a1`, `7c5d92f1abb1d5f025d202ed01d8484e845db70c`.
- Direct predecessor: RUN173 report blob `def9deff27406541b399d3be2ea8bd7cc11922c8`; verifier blob `9405881c913e38b1faaef62bc332cdaa08e702af`.
- Independent receiver evidence: kernel RUN142 blob `26a02c9dc09d9904e11c1e514630f215fd86b159`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Main theorem: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 125–139.
- Fourier coefficient lemma: `grh-compact/src/Lib/General/Analysis/FundamentalDomain.lean`, blob `edbeb426f91aff1da8493091c26709ee1a3ded93`, SHA-256 `a073b04f9445347ee7c9945d9b4d35f3d6980d848251f2c044b512883415bc7a`, lines 17–53.
- Quotient mean: `grh-compact/src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean`, blob `43a8fd17229284717d2df1f5aae1678023d879b7`, SHA-256 `0c781771cba2152407cd9060aac2eca2ef434699436db8c34941d997c0114623`, lines 25–39.
- Appell–Humbert data: `grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean`, blob `0f875be95071681eaed1ec1377ecf56fcb60c1aa`, SHA-256 `ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549`, lines 74–82, 128–146 and 173–177.
- Actual receiver: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 264–288.

The assigned target is only the final conjunct of `poincareSeries_spec`:

\[
\exists w,\quad K(w,w)\ne0. \tag{1}
\]

RUN173 already paid the moving-family analytic transport. This run does not repeat that proof or the Gaussian domination theorem.

## 1. Exact Poincaré series and retained hypotheses

Fix a finite complex space `V`, a full lattice `L`, a form `B`, and multiplier `χ` satisfying the full Appell–Humbert conditions:

\[
\operatorname{Re}B(u,v)=\operatorname{Re}B(v,u),\qquad
|\chi(l)|=1\ (l\in L), \tag{2}
\]

together with the source semicharacter law. Retain the strict positivity premise

\[
\operatorname{Re}B(x,x)>0\qquad(x\ne0). \tag{3}
\]

For `x,y∈V`, define

\[
K(x,y)=\sum_{l\in L}
\frac{\exp\!\left(B(x,y-x+l)-B(l,y)-\tfrac12B(l,l)\right)}{\chi(l)}. \tag{4}
\]

By `summable_and_analyticAt_tsum` with `T=1`, the series in (4) is absolutely summable for every `x,y`. The latest independent Gaussian audit accepts this supplier at its stated local scope; (1) still requires the additional mean computation below.

## 2. Diagonal Fourier expansion

Put `E=B.riemannForm`. On the diagonal `y=x`, the `l`-term in (4) is

\[
\begin{aligned}
t_l(x)
&=\frac{\exp(B(x,l)-B(l,x)-B(l,l)/2)}{\chi(l)}\\
&=\mathbf e(E(x,l))\,c_l,
\qquad
c_l:=\frac{\exp(-B(l,l)/2)}{\chi(l)}. \tag{5}
\end{aligned}
\]

The second equality is exactly `sub_eq_riemannForm`; no sign or conjugation is dropped. Moreover `c_l` is summable because it is the already-proved series at `(x,y)=(0,0)`.

Positivity (3) gives `IsPosRiemann B`. Its dual-family instance consists of the characters

\[
x\longmapsto \mathbf e(E(x,a)),\qquad a\in B^{\vee}, \tag{6}
\]

on `V/L`. Appell–Humbert integrality gives the inclusion `L≤B^∨`, so the frequency map used by the source is

\[
\xi:L\longrightarrow B^\vee,\qquad l\longmapsto l. \tag{7}
\]

Its zero set is exactly `{0}`. Thus `IsDualFamily.tsum_coeff_eq_quotMean`, applied with `S={0}`, says that the normalized Haar mean of the diagonal series keeps only the zero coefficient:

\[
\operatorname{quotMean}_{V/L}(x\mapsto K(x,x))
=c_0
=\chi(0)^{-1}. \tag{8}
\]

This is the content of `ThetaDimension.lean:137–139`. The normalization is not an unspecified nonzero constant: `quotMean` is integration against Haar probability measure on `V/L`, and its constant-function lemma returns the constant unchanged.

## 3. Why the mean forces an actual nonzero diagonal value

From (2), `‖χ(0)‖=1`; equivalently, the source lemma `IsAppellHumbert.ne_zero` gives

\[
\chi(0)\ne0,
\qquad\text{hence}\qquad
\chi(0)^{-1}\ne0. \tag{9}
\]

Assume the negation of (1). Then `K(w,w)=0` for every `w`. The integrand defining the left side of (8) is identically zero, so its quotient mean is zero. Equations (8) and (9) give the contradiction

\[
0=\operatorname{quotMean}(K|_\Delta)=\chi(0)^{-1}\ne0. \tag{10}
\]

Therefore some `w` satisfies `K(w,w)≠0`. This is precisely the `by contrapose! ...` step at `ThetaDimension.lean:136–139`. It does not assert that `K(0,0)≠0`, that every diagonal value is nonzero, or that the diagonal is pointwise positive.

## 4. Exact handoff to `ModelAlongArc`

At `ModelAlongArc.lean:271–272`, `poincareSeries_spec (f.re_pos b)` is invoked separately for every family parameter `b`. Destructuring its result chooses:

\[
S_b=K_b,\qquad w_b,\qquad h z_b: S_b(w_b,w_b)\ne0. \tag{11}
\]

The analytic receiver fixes `b₀` and uses `w₀=w_{b₀}`. Because its coordinate change is

\[
Q_b=A_{b_0}.Q^{-1}\circ A_b.Q,
\qquad Q_{b_0}=1, \tag{12}
\]

the transported analytic series `hφ` specializes at `(b₀,w₀)` to the original diagonal value:

\[
h\varphi(b_0,w_0)=S_{b_0}(w_0,w_0)\ne0. \tag{13}
\]

This is the exact `by simpa [hc, Q] using hz _` seed at line 285. Continuity then gives eventual nonvanishing of `b↦hφ(b,w₀)`. The identity `hc` writes that value as the chosen scalar `c(b)` times a theta coordinate, so a nonzero product forces `c(b)≠0`, hence `IsUnit (c b)` over `ℂ` near `b₀`.

The scalar expansion `hc` itself still comes from `PeriodMap.exists_thetaSpace_lagrangian_le_span` and is **not** proved here. RUN142 independently confirms that the same Poincaré supplier remains live at Gauss-unfolding and peak-contraction receivers; that evidence prevents accidental retirement but is not used as a proof of (8).

## Verification and actual status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run174_c2_poincare_seed.py
RUN174 C2 POINCARE SEED: PASS
checks=1182 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run174_c2_poincare_seed.py
PASS
```

The verifier authenticates the live documents, RUN142 and RUN173 receipts, five pinned source files, and exact theorem/caller anchors. Its finite cyclic controls check the zero-frequency normalization and the implication “nonzero mean ⇒ some nonzero value” in exact symbolic character sums. They are not a Lean replay, a proof of Haar orthogonality in the infinite quotient, or a new CI receipt.

Rejected routes: asserting `K(0,0)≠0`; using positivity of `B` as pointwise positivity of the complex series; dropping the inverse on `χ(0)`; replacing normalized Haar mean by an unnormalized integral; applying Fourier orthogonality before summability; deriving (1) from the dimension theorem; or merging the still-separate theta-line generator into `hz`. No native baseline changed, no source theorem retired, and no RH/A1–C3/O(N) claim is made.

**RESUME HERE:** independently audit the remaining `.2.2` scalar expansion supplied by `PeriodMap.exists_thetaSpace_lagrangian_le_span` at `ModelAlongArc.lean:273–274`, including its exact one-dimensional-span quantifiers. Do not repeat the Gaussian theorem, the local transport, or the diagonal mean argument.
