# RUN176 — combined `ModelAlongArc.exists_analytic_thetaCoord` receiver

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched composition of the independently accepted Gaussian, transport, diagonal-seed and theta-line inputs at the actual caller; pending independent audit; no new Lean theorem or source subtraction

## Pinned intake and exact scope

- Cathedral intake: `9c90a459643bb6ba217dc981ff652e238ed5c17a` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `f7049f7375e836fc9ba11bb0aac959174fa33338`, `e62829224ddec516fe7c27c54e5d9b878ddce422`, `1f04329041521cf99e919039b0447bbca12e812d`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Actual receiver: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 247–288.
- Theta line: `grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean`, blob `27aa9578fb986f3273d9ef98111a211bbc231656`, SHA-256 `06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf`, lines 208–231.
- Gaussian and Poincaré suppliers: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 102–150.
- Normalized shift: `grh-compact/src/Lib/Shimura/ComplexTheta/CanonicalMultiplier.lean`, blob `f0648bf8e9109ca31c541d499f677f2791b5b479`, SHA-256 `7e821103085e1c051428a07399fa37cf2e73768468cb983f2463f051a866ef00`, lines 16–22.
- Twisted translation: `grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean`, blob `0f875be95071681eaed1ec1377ecf56fcb60c1aa`, SHA-256 `ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549`, lines 84–87.

Accepted human inputs, kept as separate receipts:

1. RUN172 Gaussian report `dd6d354db20fab254fa2ca9b4b191e0bccf224ec`, verifier `99f2ca61e813f76a8c2bb8606ab538e532250910`, independent audit `2c0d314794c414aba00147eb2c8cb78a7cee2167`.
2. Corrected RUN173 transport report `def9deff27406541b399d3be2ea8bd7cc11922c8`; its displayed equation (3) is superseded by the correction below.
3. RUN174 diagonal report `8cd4ffb9f4fefa4c326bd500e30d9cac0f8e5041`, independent audit `0d7def6907daf9cf9f5257166cbec863c1957cd5`.
4. RUN175 scalar line `7cee88afa2cc228620f863e75c3feb3d907d3417`, independent audit `f2def0bf512965c324454aaff07ef7a68e9ec6de`.

This run composes those inputs once at `AnalyticFamily.exists_analytic_thetaCoord`. It does not repeat their proofs and does not add a competing spine paragraph; editor/integration retain ownership of the canonical manuscript.

## 1. Exact theorem and retained structure

Fix the native PEL datum `D`, an `AnalyticFamily f D`, a base point `b₀`, and `h₀ : b₀ ∈ f.U`. Write `A_b=f.torus b`. The full source structure retains the open connected domain, fixed frame and moving reflection, the pointwise analytic period maps, infinitesimal injectivity, transported form constancy, and strict positivity. This local theorem directly consumes openness, period-map analyticity, form constancy and

\[
\operatorname{Re} B_b(u,u)>0\qquad(u\ne0). \tag{1}
\]

It does not use connectedness or infinitesimal injectivity in its proof body, but they remain fields of the native `AnalyticFamily` hypothesis and are not removed here.

The exact conclusion is

\[
\exists c:\operatorname{BallBase}(D.\operatorname{Index})\to\mathbf C,\quad
\left[\forall z,t,\ (b,z')\mapsto c(b)\theta_{b,t}(z')
\text{ is analytic at }(b_0,z)\right]
\land
\left[\forall^{\mathrm{eventually}} b\to b_0,\ c(b)\in\mathbf C^\times\right]. \tag{2}
\]

One scalar function `c` on the ambient parameter space is chosen before `z` and `t`; it is common to every torsion coordinate. The analytic and unit claims are local at `b₀`, not global on `f.U`.

## 2. One corrected moving frame

For fibre coordinates, the native expression

```lean
(f.torus b₀).Q.symm.trans (f.torus b).Q
```

means “apply `A_{b₀}.Q⁻¹`, then `A_b.Q`.” Therefore put

\[
T_b=A_b.Q\circ(A_{b_0}.Q)^{-1}. \tag{3}
\]

This is the correction to RUN173 equation (3) and RUN174 equation (12). It gives `T_{b₀}=1` and carries the base class lattice bijectively onto the moving class lattice. No complex-linearity of `T_b` is asserted; it is a continuous real-linear equivalence. For each fixed fibre vector, `b↦T_bx` is analytic by the native `f.analyticAt` hypothesis.

For a torsion label `t`, fix its source representative once and set

\[
r_t=\operatorname{toRealVectors}(\operatorname{ratLift}(f.frame,t)),
\qquad a_t(b)=A_b.Q(r_t). \tag{4}
\]

Thus `a_t(b)=T_ba_t(b₀)` and `b↦a_t(b)` is analytic. Equations (3)–(4), the Poincaré vector below, and all theta functions use this same local frame; no second transport or independently chosen torsion lift enters.

## 3. The analytic product supplied by the Gaussian series

Apply `poincareSeries_spec` to each `A_b` using (1). It returns a Poincaré family `S_b`, membership

\[
S_b(x,\cdot)\in\Theta_b \quad\text{for every }x, \tag{5}
\]

and a chosen `w_b` with `S_b(w_b,w_b)≠0`. Fix only

\[
w_0=w_{b_0}. \tag{6}
\]

The corrected moving-lattice function is

\[
H(b,z)=S_b(T_bw_0,z). \tag{7}
\]

To prove its analyticity, use the RUN172 theorem on the fixed base lattice with `T=T_b`, strong-dual vector

\[
\xi_0=B_{b_0}(w_0,\cdot), \tag{8}
\]

and the parameter substitution

\[
(b,z)\longmapsto\bigl(b,\xi_0,z-T_bw_0,z\bigr). \tag{9}
\]

Its one neighborhood-uniform summable majorant justifies the lattice sum and differentiation. Form constancy identifies the fixed-frame exponent with the moving Poincaré exponent, while the subtype equivalence `l↦T_bl` reindexes the fixed base lattice onto the moving lattice. Hence RUN172 gives

\[
H\text{ jointly analytic at }(b_0,z)\quad\text{for every }z. \tag{10}
\]

Constancy of the form alone is not enough for (10); the lattice reindexing and the common summable majorant are both retained.

## 4. The single scalar line and selected-point unit

Let `g_b` be the chosen nonzero generator of the one-dimensional space `Θ_b` on the self-annihilating Lagrangian lattice. By (5), the element `S_b(T_bw₀,·)` lies in that same space. The accepted `.2.2` projection therefore chooses a scalar `c(b)` with the function identity

\[
c(b)g_b(z)=H(b,z)=S_b(T_bw_0,z)\qquad\text{for all }b,z. \tag{11}
\]

This is the orientation used by `hc`; `hc.symm` later rewrites the Poincaré sum to the scalar multiple. There is no division by `c`, and neither `b↦c(b)` nor `b↦g_b` is claimed analytic.

RUN174 supplies only the selected diagonal point, exactly as required:

\[
H(b_0,w_0)=S_{b_0}(w_0,w_0)\ne0. \tag{12}
\]

Restrict the continuous function `H` to the fixed fibre point `w₀`. Equations (10) and (12) give a neighbourhood of `b₀` on which `H(b,w₀)≠0`. By (11), `c(b)=0` would force that value to vanish; hence

\[
\forall^{\mathrm{eventually}} b\to b_0,\quad c(b)\ne0,
\quad\text{equivalently }\operatorname{IsUnit}(c(b)). \tag{13}
\]

This is selected-point nonvanishing. It is not a claim that `g_b(z)` or `H(b,z)` is nonzero for every `z`, nor that `c` is globally nonzero.

## 5. Exact normalized-shift closure

Put `β₁=D.rescaledBeta` and let

\[
\mu_b(a)=\exp\!\left(\pi i\,E_b(A_b.\operatorname{intAction}(\beta_1)a,a)\right) \tag{14}
\]

be the canonical multiplier. By the source definitions of `thetaCoord`, `normalizedShift` and `thetaShift`,

\[
\theta_{b,t}(z)
=\mu_b(a_t(b))^{-1}
\exp\!\left(-B_b(a_t(b),z)-\tfrac12B_b(a_t(b),a_t(b))\right)
g_b(z+a_t(b)). \tag{15}
\]

Multiply (15) by `c(b)` and use (11) at the shifted argument:

\[
\boxed{
c(b)\theta_{b,t}(z)
=\mu_b(a_t(b))^{-1}
e^{-B_b(a_t(b),z)-B_b(a_t(b),a_t(b))/2}
H(b,z+a_t(b)). }
\tag{16}
\]

This is the decisive combined equation at `ModelAlongArc.lean:286–288`. Each factor is analytic at `(b₀,z)`:

1. `a_t(b)` is analytic by (4);
2. `f.form_const b₀`, the fixed integral action and the exponential make the two phase factors in (16) analytic in the same transported frame;
3. (10) and analytic composition with `(b,z)↦(b,z+a_t(b))` make the final factor analytic.

Products of these three analytic factors prove the first conjunct of (2), for every `z,t`; (13) proves the second. The proof uses one common `c` and one frame throughout.

## Adaptive reduction and status boundary

The local alternatives were: construct an analytic family of generators, seek global pointwise nonvanishing, or compose the already audited analytic product with the normalized-shift identity. The first adds an unsupported selection problem; the second is stronger than the source and generally false; equation (16) closes the actual caller directly. After the independent RUN175 audit, all four local inputs merge at this receiver, so resistance moves to auditing the shifted argument and phase signs, not to another theta variant. This is context-sensitive propagation, not a benchmarked URT advantage or an `O(N)` discovery claim.

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run176_c2_model_along_arc_combined.py
RUN176 C2 MODEL-ALONG-ARC COMBINED: PASS
checks=114997 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run176_c2_model_along_arc_combined.py
PASS
```

The verifier authenticates the current live documents, all separate reports and independent audits, the five pinned source files, and the exact theorem-body anchors. Exact finite-field controls check that the same scalar distributes through every normalized shift, that generator rescaling leaves (16) unchanged, that selected-point nonvanishing forces the scalar to be a unit, and that reversing (3) fails for noncommuting transports. These controls are not a Lean replay or a proof of analytic differentiation under the infinite sum.

Rejected routes and failed inherited statements: RUN173's and RUN174's displayed reversed transport equations; a new scalar depending on `z` or `t`; analyticity of `c` or `g`; global nonvanishing; cancellation by `c`; omitting the moving-lattice reindexing; treating a real-linear transport as complex-linear; or applying the Gaussian theorem with pointwise rather than neighborhood-uniform domination. No native job, source deletion, dependency retirement, RH proof, or A1–C3 closure is claimed.

**RESUME HERE:** independently audit equation (16) against `ModelAlongArc.lean:284–288`, especially the canonical-multiplier inverse, the sign and half-factor in the theta-shift exponential, the shifted argument `z+a_t(b)`, and the use of one common `c`. If accepted, mark this exact local receiver human-AUDITED; native source already contains it, but no global dependency may be retired without the terminal audit.
