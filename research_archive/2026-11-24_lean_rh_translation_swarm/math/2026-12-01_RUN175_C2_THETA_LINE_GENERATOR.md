# RUN175 — C2 theta-line generator and scalar expansion

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** source-matched derivation of the separate one-dimensional generator used by `ModelAlongArc`; corrects RUN173's transport order; no new Lean theorem

## Pinned intake and exact scope

- Cathedral intake: `d638e6b5b35126183c3038c1fb541b39df1d2527` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `87466d79b66f011e5efcb756f1f8aa4b2aaf1125`, `ec4931ca7fc959731744de055464c01733136b3c`, `be762e5c8e6ae0e8b0dc125d8e3f719997f1c344`.
- Direct predecessor: RUN174 report blob `8cd4ffb9f4fefa4c326bd500e30d9cac0f8e5041`; verifier blob `84af9ca8a9bd9f332851f63e40278bbc38bf1dd2`.
- Corrected transport audit: Landau RUN168 blob `866bd1116ae578ae1ae2e9f00fca24586cdab105`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Generator and local frame: `grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean`, blob `27aa9578fb986f3273d9ef98111a211bbc231656`, SHA-256 `06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf`, lines 76–170 and 208–231.
- Dimension supplier: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 143–150.
- Actual caller: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 247–288.
- Linear-algebra interface: `Mathlib/LinearAlgebra/Dimension/FreeAndStrongRankCondition.lean` at Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`, blob `9765d5061190f420a8405624a8e6474cb715bcd3`, theorem `finrank_eq_one_iff'`.

This run pays only the scalar-line input `hc` used at `ModelAlongArc.lean:273–274`. RUN174 already pays the nonzero Poincaré seed `hz`; the two inputs must remain distinct.

## 1. The exact moving theta line

Fix the PEL datum `D` and a period map `A`. Let

\[
L_A:=A.\operatorname{latticeOver}(D.\operatorname{lagrangian}),\qquad
\chi_A:=A.\operatorname{multiplier}. \tag{1}
\]

The local theta space is the complex vector space

\[
\Theta_A:=\{f:V\to\mathbf C:
f\text{ is entire and satisfies the }(B_A,\chi_A,L_A)
\text{ transformation law}\}. \tag{2}
\]

The subgroup in (1) is the chosen self-annihilating Lagrangian, not the smaller period lattice and not the full lattice over `D.T`. `ThetaTorus.lean:149–158` constructs the Appell–Humbert instance on exactly `L_A`.

## 2. Why this space has dimension one

For general Appell–Humbert data, the native dimension theorem gives

\[
\bigl(\dim_{\mathbf C}\Theta(B,\chi,L)\bigr)^2
=[B^\vee:L]. \tag{3}
\]

At the Lagrangian lattice, `dualLattice_inf_latticeOver_top D.mem_lagrangian` says

\[
B_A^\vee\cap A.\operatorname{latticeOver}(\top)=L_A. \tag{4}
\]

The separate inclusion `dualLattice_le_latticeOver_top` makes the intersection on the left equal to `B_A^∨`. Hence

\[
B_A^\vee=L_A,\qquad [B_A^\vee:L_A]=1. \tag{5}
\]

Substituting (5) in (3) gives

\[
\dim_{\mathbf C}\Theta_A=1. \tag{6}
\]

This is exactly the `simpa` at `ThetaTorus.lean:210–213`. It reuses the already accepted human dimension interface; it does not introduce another dimension proof.

At the pinned Mathlib revision, `finrank_eq_one_iff'` states verbatim in mathematical notation:

\[
\dim_K M=1
\iff
\exists g\ne0,\ \forall F\in M,\ \exists c\in K,\ c\,g=F. \tag{7}
\]

Applying (7) to `M=Θ_A`, and using `Classical.indefiniteDescription`, the source chooses once and for all a generator `g_A` with the exact package

\[
g_A\in\Theta_A,\qquad g_A\ne0,\qquad
\forall F\in\Theta_A\ \exists c\in\mathbf C, c\,g_A=F. \tag{8}
\]

The choice is noncanonical. The source neither asserts nor needs continuity of `A↦g_A`.

## 3. Exact scalar expansion at the caller

For the analytic family `A_b=f.torus b`, let `S_b(x)` be the Poincaré theta function supplied by `poincareSeries_spec`. Fix `b₀`, put `w₀=w(b₀)`, and use the corrected transport

\[
T_b=A_b.Q\circ(A_{b_0}.Q)^{-1}. \tag{9}
\]

This corrects RUN173 equation (3): Lean's `Q₀.symm.trans Q_b` means `Q_b ∘ Q₀⁻¹`, not `Q₀⁻¹ ∘ Q_b`. In particular `T_{b₀}=1`, and `T_b` maps the base lattice to the moving lattice.

The third conjunct of `poincareSeries_spec` gives

\[
F_b:=S_b(T_bw_0)\in\Theta_{A_b}. \tag{10}
\]

Apply the final quantifier in (8) to the subtype element `⟨F_b,(10)⟩`. This gives, for every parameter `b`, a scalar `c(b)` satisfying the equality **of functions**

\[
c(b)\,g_{A_b}=F_b=S_b(T_bw_0). \tag{11}
\]

This is precisely

```lean
((PeriodMap.exists_thetaSpace_lagrangian_le_span _).2.2
  ⟨_, S b (Q b (w b₀))⟩).imp (fun _ ↦ congrArg (·.1))
```

at `ModelAlongArc.lean:273–274`. The `.2.2` is the quantifier `∀ F : Θ, ∃ c`; membership is already carried by the subtype element. `congrArg (·.1)` forgets that theta-space subtype and retains the underlying function equality. `choose c hc` performs classical choice simultaneously over `b`, before any fibre point `z` or torsion label `t` is introduced.

The orientation in (11) matters: evaluating it gives

\[
c(b)g_{A_b}(z)=S_b(T_bw_0,z), \tag{12}
\]

and the later `congr($(hc p.1) p.2).symm` rewrites the right-hand Poincaré series to the left-hand scalar multiple. No scalar is cancelled.

## 4. Why noncanonical generators do not create an analytic gap

Neither `b↦g_{A_b}` nor `b↦c(b)` is shown analytic. Instead, (11) identifies their product with the already analytic transported Poincaré family:

\[
h\varphi(b,z):=c(b)g_{A_b}(z)=S_b(T_bw_0,z). \tag{13}
\]

RUN174 supplies the single-point seed

\[
h\varphi(b_0,w_0)=S_{b_0}(w_0,w_0)\ne0. \tag{14}
\]

Continuity of (13) makes this product nonzero near `b₀` at the fixed point `w₀`; therefore `c(b)≠0` there. Over `ℂ`, this is exactly `IsUnit (c b)`. There is no claim that every `g_{A_b}(z)` is nonzero, nor that `c` is globally nonzero.

Changing the chosen generator to `g'_A=u_Ag_A` with `u_A≠0` changes the scalar to `c'(b)=c(b)u_A^{-1}` and leaves the product (13) unchanged. This explains why arbitrary classical choice is harmless at this receiver.

Finally `thetaCoord` is the normalized shift of `g_A` by the torsion lift. Its membership and nonzero lemmas at `ThetaTorus.lean:221–231` use respectively the membership and nonzero components of (8). The normalized-shift phase is handled by the corrected local transport audit; it does not strengthen the generator statement.

Adaptive routing log: from the common caller state, I compared (a) proving an analytic choice of generators, (b) expanding only the already analytic Poincaré function in the chosen one-dimensional line, and (c) seeking pointwise nonvanishing of every generator. Route (b) immediately consumed the source's `.2.2` projection and merged back into the existing `hφ` state; (a) adds an unsupported selection problem and (c) is false in the required generality. After (11), the next least-resistance step is independent audit of the equality orientation and self-dual simplification, not another theta variant. This is context-sensitive backtracking at one live receiver, not a benchmarked URT advantage or an O(N) proof-discovery claim.

## Verification and actual status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run175_c2_theta_line_generator.py
RUN175 C2 THETA LINE GENERATOR: PASS
checks=5155 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run175_c2_theta_line_generator.py
PASS
```

The verifier authenticates the live documents, RUN174 and the independent corrected-transport audit, the three pinned source files, and the exact dimension/generator/caller projections. Finite-field controls exhaustively verify the one-dimensional scalar expansion and invariance under generator rescaling. Matrix controls detect the reversed transport order. These controls are not a Lean replay, an independent proof of the dimension theorem, or a CI receipt.

Rejected routes: treating the generator as canonical or analytic in `b`; choosing a new generator separately for every `z` or `t`; using the period lattice instead of `latticeOver D.lagrangian`; reversing (9); cancelling a scalar before RUN174 supplies local nonvanishing; assuming the generator is pointwise nonzero; or folding `hz` into the dimension-one statement. No native theorem is retired and no RH/A1–C3/O(N) claim is made.

**RESUME HERE:** independent audit should check the exact equality orientation in (11), the self-dual-lattice simplification (4)–(6), and the corrected transport (9). If accepted, the complete local `ModelAlongArc.exists_analytic_thetaCoord` human interface consists of RUN172 Gaussian analyticity, corrected RUN173 transport, RUN174 diagonal seed, and RUN175 scalar line—without claiming analyticity of `c` or `g` separately.
