# RUN170 — C2 proportional theta-orbit lattice

**Date:** 1 December 2026
**Lane:** MATH
**Status:** source-matched reconstruction of `IsAppellHumbert.exists_proportional_orbit_lattice`; next primitive isolated; no new Lean theorem

## Pinned intake and hypotheses

- Cathedral `newtons-cathedral` intake: `e77d2e8c66207dfa5defc8e3fedbe88ca413238e`.
- Mission / live spine / live ledger / manager-board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `3c7d4943ea8614adcd36c7556e0f62849a40f6a3`, `088123d8ceeca34a84310291cad6de2abee8c73d`, `3937ae291b2d588e830b08cd376777b26ff089f5`.
- Direct predecessor: RUN169 blob `17539ea02854d95fba2125cede1a38c887d42099`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary theorem: `grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean`, blob `759f783ca424063e815a89a9626fed7be4eba028`, SHA-256 `7274234164f763d7e90a374f8fc3fb03386789a771e2aa25cb6e39b851bc4acf`, lines 202–250.
- Direct deeper supplier: `Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 143–220.
- Translation laws: `Lib/Shimura/Uniformisation/LieExponential.lean`, blob `0f875be95071681eaed1ec1377ecf56fcb60c1aa`, SHA-256 `ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549`.
- Downstream use: `ComplexComparison.lean:65–92`, blob `c793a64ee6c2dfc39e5d47f28dc611056a1b1aad`; `RigidFibres.lean:23–77`, blob `14bbae52b66264c378408640299431ed179755ca`.

Let `L⊂V` be the complex lattice, `B` a positive Appell–Humbert form, `χ` the multiplier, and

\[
 \Theta=\thetaSpace(B,\chi).
\]

Let `O` be a valuation domain whose fraction field is `ℂ`. Retain two finite indexed families `f_i,g_j∈Θ`, chosen indices `i₀,j₀` with only `f_{i₀}≠0` and `g_{j₀}≠0` required, a natural number `N` whose image in `O` is a unit, and

\[
 N L^\vee\subseteq L. \tag{1}
\]

For every `a∈L^∨`, retain a unit `e_a∈O×` satisfying

\[
 \overline e_a=c(a)c(-a)\in\mathbf C. \tag{2}
\]

The theorem does **not** require every member of either family to be nonzero, and it does not require either `c(a)` or `c(-a)` separately to lie in `O`.

## 1. The finite Schur sum

Put `H=L^∨/L`, choose representatives `\tilde s=s.out`, and let `U_a` denote `B.thetaShift a`. Positivity gives the finite-dimensional irreducible theta representation and

\[
 d=\dim_{\mathbf C}\Theta>0,\qquad d^2=|H|. \tag{3}
\]

For a finite family of representatives stable under translation modulo `L`, define

\[
 Q_{z,f}(x)=\sum_s (U_{-\tilde s}x)(z)\,U_{\tilde s}f.
\]

Translation by any `t∈L^∨` permutes the summands: addition by the class of `t` permutes `H`, while changing a representative by an element of `L` contributes exactly the Appell–Humbert multiplier. Hence `Q_{z,f}` commutes with every `U_t`. Since the `U_t` span `End_ℂ(Θ)`, Schur's lemma gives `Q_{z,f}=λ·id`.

The trace of the summand indexed by `s` is the evaluation functional after `U_{-\tilde s}` applied to `U_{\tilde s}f`; the two shifts cancel, so its trace is `f(z)`. Therefore

\[
 d\lambda=|H|f(z).
\]

Applying `Q_{z,f}` to `g` and evaluating at `w`, then multiplying by `d` rather than dividing, gives the exact source identity

\[
 d\sum_{s\in H}(U_{-\tilde s}g)(z)(U_{\tilde s}f)(w)
   =|H|f(z)g(w). \tag{4}
\]

This is `sum_shift_mul_shift` at lines 209–221. The proof works with the natural square root of the index because (3) identifies it with `d`.

## 2. A valuation-maximal orbit coefficient

From `f_{i₀}≠0`, choose `z∈V` with `f_{i₀}(z)≠0`. Define, for `s∈H`,

\[
 A_s=c(-\tilde s)U_{-\tilde s},\qquad
 u_{j,s}=(A_sg_j)(z). \tag{5}
\]

The finite set of pairs `(j,s)` has a valuation-maximal element `a=(j_*,s_*)`: writing `q=u_a`, for every `(j,s)` there is `v_{j,s}∈O` with

\[
 u_{j,s}=\overline v_{j,s}\,q. \tag{6}
\]

Here “maximal” means minimal valuation, so every quotient `u_{j,s}/q` is integral. The chosen `q` is nonzero. If `q=0`, (6) makes every `u_{j,s}` zero. Apply (4) with `x=f_{i₀}` and `g=g_{j₀}`: after dividing by the unit `|H|`, the result is `f_{i₀}(z)g_{j₀}=0`, contradicting the two selected nonzero hypotheses.

Why is `|H|` a unit? Condition (1) says that `N` kills `H`; the finite-group exponent/rank lemma gives `|H|∣N^r` for a finite rank `r`. Since `N` is a unit in `O`, every divisor `|H|` is a unit. No division by `d` is used.

Now let `M` be an `O`-submodule of complex-valued functions stable under every `c(a)U_a`. Suppose `x∈Θ` satisfies

\[
 c(\tilde r)U_{\tilde r}(q x)\in M\quad(r∈H). \tag{7}
\]

Choose `e_r` from (2). Multiplying the term in (7) by

\[
 e_r^{-1}v_{j,r}\in O

\]

and summing over `r` cancels `c(\tilde r)c(-\tilde r)` and the quotient in (6). After multiplying the sum by `d`, identity (4) yields

\[
 |H|\,x(z)g_j\in M.

\]

Since `|H|` is a unit,

\[
 x(z)g_j\in M\quad\text{for every }j. \tag{8}
\]

This is the helper `P/o` at lines 236–246. Its proof uses neither completeness nor discreteness of the valuation.

## 3. One scalar works for both families

Apply the construction twice. For the `f` family obtain a pair `a`, a nonzero maximal value `q`, and helper `(8)_f`. For the `g` family obtain `b`, a nonzero maximal value `p`, and helper `(8)_g`. Set

\[
 \gamma=p/q\ne0. \tag{9}
\]

If every `g_j` belongs to a stable module `M`, take

\[
 x=q^{-1}A_{b_2}(g_{b_1}).
\]

Then `x(z)=p/q=γ`. Stability first by `-\tilde b` and then by each `\tilde r` supplies (7) for the `f` helper. Hence `(8)_f` gives `γf_i∈M` for every `i`.

Conversely, suppose every `γf_i` belongs to `M` and take

\[
 x=p^{-1}A_{a_2}(\gamma f_{a_1}).
\]

Its value at `z` is

\[
 x(z)=p^{-1}\gamma q=1. \tag{10}
\]

Two applications of stability, first by `-\tilde a` and then by `\tilde r`, supply (7) for the `g` helper. Equation `(8)_g` and (10) give `g_j∈M` for every `j`. Thus

\[
 (\forall j,\ g_j\in M)\quad\Longleftrightarrow\quad
 (\forall i,\ \gamma f_i\in M), \tag{11}
\]

with the same `γ` for every translation-stable valuation lattice. This is the exact conclusion of `exists_proportional_orbit_lattice`.

At `ComplexComparison.lean:79–88`, (11) is applied to the coordinate family and the finite theta functions representing the proposed section. It provides the nonzero `γ` used in the valuation dichotomy of `RigidFibres.lean:71–77`, completing RUN169's high-power-to-original-coordinate descent.

## First deeper unpaid supplier

The first further manuscript-unpaid theorem is now

```lean
IsAppellHumbert.finrank_sq_eq_relIndex
```

at `ThetaDimension.lean:143–197`. It supplies three inseparable facts used above: twisted dual-lattice translations span `End_ℂ(Θ)`, `dim(Θ)^2=[L^∨:L]`, and `dim(Θ)>0`. The two-line `schur_lemma` at lines 209–214 is a formal consequence of that span. Treating Schur's lemma as an independent black box would hide the actual irreducibility premise. The source proves the dimension/span theorem using positive Riemann form, Poincaré series, quotient means and a dual-family argument; that analytic proof is not reconstructed here.

## Verification, rejected routes, and status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run170_c2_proportional_orbit.py
RUN170 C2 PROPORTIONAL ORBIT: PASS
checks=64 failures=0
```

The verifier authenticates the live intake, RUN169, five pinned source files and all named proof anchors. Finite controls check valuation-maximal divisibility, the common ratio `γ=p/q`, equality of principal valuation ideals in the trivial-orbit model, and the necessity of `N` being a unit. They are not a Lean replay or proof of the Poincaré-series dimension theorem.

Rejected routes: demanding every family member be nonzero; assuming `c(a)` individually integral; choosing a different scalar for each family member or module; dividing by `d` instead of using the unit `|H|`; selecting a valuation maximum before proving the finite quotient; using field-valued point equality instead of module membership; or replacing the span of twisted translations by abstract Schur's lemma without its irreducibility premise. No source deletion, native replay, CI dispatch, compression, RH proof, or `O(N)` discovery claim is made. A1–C3 remain open.

**RESUME HERE:** reconstruct `IsAppellHumbert.finrank_sq_eq_relIndex` at `ThetaDimension.lean:143–197`: preserve positive Riemann form, the Appell–Humbert multiplier, quotient-mean integrals, the dual-family coefficient vanishing, and the exact equality `dim(Θ)^2=[L^∨:L]`. Stop at the first unpaid Poincaré-series or analytic boundedness lemma; do not repeat the Schur sum, valuation maximum, rigidity, or congruence receiver.
