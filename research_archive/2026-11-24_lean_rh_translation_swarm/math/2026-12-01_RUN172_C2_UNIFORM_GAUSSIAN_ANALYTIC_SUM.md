# RUN172 — C2 uniform Gaussian domination and analytic theta sum

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** source-matched derivation of `IsAppellHumbert.summable_and_analyticAt_tsum`, with a correction to RUN171's representative sentence; no new Lean theorem

## Pinned intake and exact scope

- Cathedral intake: `da7192089b3cf673f3633b4dccadc0fe0a9d8d1f` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `b3d21acb331b95b8055fcc6a8531d4654271f5c0`, `f64aee28bf06ae49d690a0f3a086e93e11af0737`, `5cf4496f18d454d15f8227a0d6b381f5ec8aeb88`.
- Direct predecessor: RUN171 blob `6be462b31876dbcf0d2acde326d3380e6b87f485`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary theorem: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 102–123.
- Shift correction: `Lib/Shimura/Uniformisation/LieExponential.lean`, blob `0f875be95071681eaed1ec1377ecf56fcb60c1aa`, SHA-256 `ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549`, lines 191–195.
- Differentiation under the integral: `Lib/General/Analysis/HolomorphicIntegral.lean`, blob `d9ebd5a7de243d71536020719fc2fdc3cae482e6`, SHA-256 `993f648fa6d0db7f6a3f987f033cb131a4cdc89045a3c7e6d03073c5e9bd80cd`, lines 85–107.
- Lattice p-series: `Mathlib/Algebra/Module/ZLattice/Summable.lean:226–228` at Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`, blob `e16b116bec4e5e3c9693322e705d29d0ebc0b8a8`.
- Independent live caller: `Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 264–288.

Fix finite complex spaces `P,V`, a full lattice `L⊂V`, Appell–Humbert data `(B,χ)`, a point `b∈P`, and a family of continuous real-linear maps

\[
 T_c:V\longrightarrow V.
\]

Retain the source quantifiers exactly:

1. throughout some neighborhood of `b`, every map `c↦T_cx` is complex analytic;
2. at the centre `b`,
   \[
   \operatorname{Re}B(x,T_bx)>0\qquad(x\ne0). \tag{1}
   \]

For `p=(ξ,u,z)∈V'_\mathbf C\times V\times V`, `c∈P`, and `l∈L`, define

\[
 X(c,p;l)=ξ(u+T_cl)-B(l,z)-\frac12B(l,T_cl),\qquad
 t(c,p;l)=\frac{e^{X(c,p;l)}}{χ(l)}. \tag{2}
\]

The exact conclusion is

\[
 \sum_{l∈L}t(b,p;l)\text{ is absolutely summable},\qquad
 (c,p')\longmapsto\sum_{l∈L}t(c,p';l)
 \text{ is complex analytic at }(b,p). \tag{3}
\]

Pointwise convergence at `b` is insufficient: analyticity in `(3)` requires one summable majorant valid on a whole neighborhood of `(b,p)`.

## 1. Compact-sphere extraction of one uniform decay constant

Let `S` be the unit sphere in `ℝ×V`. For a real scalar `a`, a nearby parameter `q=(c,p')`, and `(s,v)∈S`, put

\[
 \Phi(a,q;s,v)=\operatorname{Re}X(c,(sa)p';v)+sa\|v\|. \tag{4}
\]

At `a=0` and `q=(b,p)`, homogeneity of `(2)` removes `p` and gives

\[
 \Phi(0,(b,p);s,v)=-\frac12\operatorname{Re}B(v,T_bv)<s^2. \tag{5}
\]

If `v≠0`, this follows from `(1)` and `s²≥0`; if `v=0`, membership in the unit sphere gives `s²=1`, so `(5)` is still strict. Continuity gives the inequality near `(0,b,p)` for each sphere point. Compactness of `S` upgrades the pointwise neighborhoods to a single scalar `δ>0` and a single neighborhood `U` of `(b,p)` such that

\[
 \Phi(δ,q;s,v)<s^2
 \quad(q∈U,\ (s,v)∈S). \tag{6}
\]

This is the role of `eventually_forall_of_forall_eventually ... .curry_nhds.exists_gt` at lines 111–114. The strict positivity of `δ` is essential.

For any `l∈L`, let

\[
 R^2=δ^{-2}+\|l\|^2,qquad (s,v)=R^{-1}(δ^{-1},l)∈S. \tag{7}
\]

The function `X` is homogeneous of degree two under simultaneous real scaling of `p` and `l`. Substituting `(7)` into `(6)` and multiplying by `R²` gives the decisive estimate

\[
 \operatorname{Re}X(q;l)+\|l\|<δ^{-2}. \tag{8}
\]

Because the Appell–Humbert hypothesis includes `‖χ(l)‖=1`, `(8)` yields, uniformly for `q∈U`,

\[
 \boxed{\ \|t(q;l)\|\le e^{δ^{-2}}e^{-\|l\|}\ }. \tag{9}
\]

Thus the source's compact-sphere argument is a uniform Gaussian/exponential domination, not merely a pointwise estimate for each lattice vector.

## 2. Why the majorant is summable

Let `d=rank_ℤ L`. For any real `r<-d`, the standard lattice p-series theorem gives

\[
 \sum_{l∈L}\|l\|^r<∞. \tag{10}
\]

At the pinned Mathlib revision this is `ZLattice.summable_norm_rpow`: choose a lattice basis, use discreteness to obtain `ε|n_i|≤‖l‖`, and count the integer-coordinate shell of radius `k` by `O(k^{d-1})`; the resulting comparison is the ordinary p-series with exponent `d-1+r<-1`. Since

\[
 e^{-x}=o(x^r)\qquad(x\to∞), \tag{11}
\]

and `‖l‖→∞` along the cofinite filter on the discrete lattice, `(10)` and `(11)` prove

\[
 \sum_{l∈L}e^{δ^{-2}}e^{-\|l\|}<∞. \tag{12}
\]

Equations `(9)` and `(12)` give absolute summability at `(b,p)` and, more strongly, one locally uniform summable norm bound.

## 3. Analyticity under the sum

For fixed `l`, the neighborhood hypothesis on `T`, continuous-linear evaluation, bilinearity of `B`, the exponential, and division by the nonzero constant `χ(l)` make

\[
 q\longmapsto t(q;l) \tag{13}
\]

complex analytic throughout a possibly smaller neighborhood of `(b,p)`. Regard the series as the integral of `t(q;·)` against counting measure on `L`. The general lemma `eventually_differentiableAt_integral` requires exactly:

- an integrable majorant `g(l)`, supplied by `(12)`;
- strong measurability, automatic for counting measure here;
- differentiability of `(13)` near the centre; and
- the uniform bound `(9)`.

Its proof is the standard local Cauchy/Schwarz argument: choose a ball contained in the common neighborhood, use the holomorphic bound `‖t(q,l)‖≤g(l)` to bound difference quotients by a fixed multiple of `g(l)`, and apply dominated convergence to interchange the derivative and integral. Hence the counting-measure integral is differentiable throughout a neighborhood. In finite complex dimension, eventual complex differentiability implies analyticity at the centre. Finally `integral_count_eq_tsum` identifies this integral with the series in `(3)`.

This pays the exact quantified supplier used by `poincareSeries_spec`. It is also independently live: `ModelAlongArc.lean:276–283` applies it to `T_c=Q_c` to make the moving Poincaré/theta coordinate jointly analytic in the family parameter and fibre coordinate. It therefore remains required even if the human dimension paragraph later uses a Fourier-residue proof.

## 4. Correction to RUN171: fixed representative, invariant zero

RUN171 said that changing `q.out` by a lattice vector “merely translates the mean” and called the numerical map representative-independent. That is too strong. The Lean construction fixes the quotient's chosen `q.out`; no numerical independence is needed.

If another representative is `q.out+l`, `l∈L`, then `thetaShift_add_mem` gives

\[
 U_{q.out+l}f=alpha(q,l)U_{q.out}f,qquad
 \alpha(q,l)=e^{-\pi iE(q.out,l)}χ(l)\ne0. \tag{14}
\]

The first slot of `m_{s,t}` is conjugate-linear because it occurs under complex conjugation in `P`. Therefore

\[
 m_{U_{q.out+l}s,t}(0)=\overline{\alpha(q,l)}\,
 m_{U_{q.out}s,t}(0). \tag{15}
\]

The values in `(15)` need not be equal. What is invariant—and what the injectivity argument uses—is precisely their vanishing, since `α(q,l)≠0`. Nonvanishing follows from the exponential and `‖χ(l)‖=1`. This corrects the interpretation without changing the fixed-`out` Lean map or the dimension inequalities in RUN171. Fourier coefficient signs must retain the conjugate scalar in `(15)`.

## Verification, remaining premise, and status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run172_c2_uniform_gaussian.py
RUN172 C2 UNIFORM GAUSSIAN: PASS
checks=409 failures=0
```

The verifier authenticates the live intake, RUN171, four pinned source files, the independent caller, and the exact proof anchors. Rational normalization controls check the multiplication by `R²` in `(7)`–`(8)`; finite-field controls check that multiplication by a nonzero representative phase preserves zero but not numerical value. These controls are not a Lean replay or a substitute for compactness and dominated differentiation.

The remaining imported analytic premise is now exact and generic, not theta-specific: the local bounded-holomorphic differentiation-under-integral theorem `eventually_differentiableAt_integral` (`HolomorphicIntegral.lean:95–107`), whose required majorant, measurability, differentiability, and neighborhood scope are all supplied above. Its source proof uses the local Schwarz bound and dominated derivative convergence. The lattice summability premise is the pinned Mathlib theorem `ZLattice.summable_norm_rpow` with exact hypothesis `r < -Module.finrank ℤ L`, justified by the shell count in §2. Neither is a new assumption in the native proof; independent human audit remains pending.

Rejected routes: pointwise constants `δ_l`; compactness after choosing `l`; treating `χ(l)` as arbitrary norm; claiming the numerical quotient mean is representative-independent; omitting the conjugate on `α`; differentiating the series before obtaining one neighborhood-uniform majorant; or using Gaussian convergence without retaining analytic dependence of `T`. No native replay, CI dispatch, dependency retirement, source compression, RH proof, or `O(N)` discovery claim is made. A1–C3 remain open.

**RESUME HERE:** independently audit RUN172's fixed-representative correction and the signs in `(14)`–`(15)` against `thetaShift_add_mem` and `ThetaDimension.lean:157–182`; then audit the homogeneity step from `(6)` to `(8)` with the full tuple `p=(ξ,u,z)`. If accepted, mark `summable_and_analyticAt_tsum` human-DERIVED but not REPLAYED; do not repeat the dimension proof or create a third theta route.
