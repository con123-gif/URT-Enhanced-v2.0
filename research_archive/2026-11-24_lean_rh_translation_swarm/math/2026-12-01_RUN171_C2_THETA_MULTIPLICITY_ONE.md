# RUN171 — C2 theta multiplicity one and Frobenius dimension

**Date:** 1 December 2026

**Lane:** MATH / Translator
**Status:** source-matched reconstruction of `IsAppellHumbert.finrank_sq_eq_relIndex`; first deeper analytic supplier isolated; no new Lean theorem

## Pinned intake and exact statement

- Cathedral intake: `279a2f674c49849de6a45a024a5621bd94a7dba7` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `137620155b2b9b4e45639785c1cd7b5c89046c2a`, `874edb0b4fdac904b7131bfd6368184643939c2b`, `c2dcd607840e640e9e25053b457826189900a02c`.
- Direct predecessor: RUN170 blob `8c884b66e7cb271eb7ab0795dfbd739269623bc7`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary source: `grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`, blob `ed569261cc7a60fb2f0b0acc12f804a7201ee34e`, SHA-256 `7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0`, lines 105–197.
- Fourier uniqueness: `Lib/General/Analysis/FundamentalDomain.lean`, blob `edbeb426f91aff1da8493091c26709ee1a3ded93`, SHA-256 `a073b04f9445347ee7c9945d9b4d35f3d6980d848251f2c044b512883415bc7a`.
- Quotient mean: `Lib/Adelic/QuotientMeasure/PeriodicMean.lean`, blob `43a8fd17229284717d2df1f5aae1678023d879b7`, SHA-256 `0c781771cba2152407cd9060aac2eca2ef434699436db8c34941d997c0114623`.
- Translation and Poincaré definitions: `Lib/Shimura/Uniformisation/LieExponential.lean`, blob `0f875be95071681eaed1ec1377ecf56fcb60c1aa`, SHA-256 `ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549`.

Let `L` be a full lattice in a finite complex vector space `V`, let `(B,χ)` satisfy the Appell–Humbert relations, and retain the typeclass hypothesis `IsPosRiemann B`. Put

\[
  \Theta=\thetaSpace(B,\chi),\qquad G=L^\vee/L,
\]

and let `U_a=B.thetaShiftEnd a`. The exact three-part conclusion at `ThetaDimension.lean:148–150` is

\[
 \operatorname{span}_{\mathbf C}\{U_a:a\in L^\vee\}=\operatorname{End}_{\mathbf C}(\Theta),
 \qquad (\dim_{\mathbf C}\Theta)^2=[L^\vee:L],
 \qquad \dim_{\mathbf C}\Theta>0. \tag{1}
\]

None of these conclusions is assumed below. In particular, perfectness of the commutator pairing gives the algebraic lower bound but does not by itself give multiplicity one.

## 1. A nonzero theta function without assuming the dimension formula

Define the symmetric correction used literally by the source,

\[
 T=\frac{i}{2}\bigl(B\circ(i\cdot)+iB\bigr),\qquad A=B+T. \tag{2}
\]

The Appell–Humbert identities make `T(u,v)=T(v,u)` and give `A.riemannForm=B.riemannForm`; hence `A` has the same multiplier `χ`. Positivity of the Riemann form rewrites as

\[
  \operatorname{Re} A(x,x)>0\quad(x\ne0). \tag{3}
\]

The Poincaré series lemma at lines 125–139 supplies a kernel `K_A(x,y)` with these exact properties: its lattice series is summable for all `x,y`; it is continuous; `K_A(x,\cdot)∈θSpace(A,χ)`; and

\[
 \operatorname{mean}_{V/L}K_A(x,x)=\chi(0)^{-1},\qquad
 \exists w,\ K_A(w,w)\ne0. \tag{4}
\]

The last clause is not an extra base-point assumption: the dual-family coefficient calculation gives the displayed nonzero mean, so the diagonal cannot vanish everywhere. Since `A` and `B` have the same Riemann form and multiplier, `of_riemannForm_eq` multiplies `K_A(w,\cdot)` by the nowhere-zero exponential correction from `(2)` and produces `x∈Θ` with `x(w)≠0`.

## 2. The analytic upper bound

Let `(s_j)_{j∈J}` be any finite linearly independent family in `Θ`, and let `(t_j)_{j∈J}` be arbitrary. For `b,x∈V`, set

\[
 P_{s,t}(b,x)=e^{T(b,b)/2}\sum_{j\in J}
 \overline{(U_xs_j)(0)}(U_xt_j)(b),\qquad
 m_{s,t}(b)=\operatorname{mean}_{x\in V/L}P_{s,t}(b,x). \tag{5}
\]

The automorphy factors in the two terms of each product cancel, so `P(b,·)` is continuous and `L`-periodic. Compact-quotient integration preserves complex differentiability in `b`; thus `m_{s,t}` is entire. Translation of the quotient mean by `b`, followed by the theta-shift formula, gives the exact conjugation symmetry at line 168:

\[
 m_{t,s}(-b)=\overline{m_{s,t}(b)}. \tag{6}
\]

The difficult analytic step is the implication

\[
 m_{s,t}(0)=0\quad\Longrightarrow\quad m_{s,t}(b)=0\quad\text{for all }b. \tag{7}
\]

Indeed, the entire function

\[
 F(b)=\exp\bigl(-m_{s,t}(-b)m_{t,s}(b)\bigr)
      =\exp\bigl(-|m_{t,s}(b)|^2\bigr)
\]

has norm at most `1` by `(6)`. Liouville makes it constant. At `b=0`, assumption `(7)` and `(6)` give `F(0)=1`; injectivity of the real exponential on nonpositive reals then forces `|m_{t,s}(b)|=0`, and `(6)` gives `(7)`. This is the source helper `Z`, not an invocation of Schur's lemma.

For a coset `q∈G`, choose `q.out∈L^∨` and define

\[
 \Psi_s(t)(q)=m_{U_{q.out}s,t}(0). \tag{8}
\]

Changing `q.out` by a lattice vector merely translates the mean in `(5)`, so `(8)` is well-defined. It is a linear map

\[
 \Psi_s:\Theta^J\longrightarrow\mathbf C^G. \tag{9}
\]

It is injective. Suppose `Ψ_s(t)=0`. By `(7)`, every function `m_{U_qs,t}(b)` vanishes identically. Fix `y∈V`. Fourier uniqueness on `V/L`, for the dual characters

\[
  \eta_a(x)=\exp\bigl(2\pi i\,B.riemannForm(x,a)\bigr),\qquad a∈L^\vee, \tag{10}
\]

is applied to the periodic function obtained by expanding `(5)` at `x-y`. For each `a`, write `a=q.out+l` with `l∈L`. The lattice translation law, the commutator formula for `U_aU_q`, and the Appell–Humbert multiplier turn its `a`-th Fourier coefficient into a nonzero scalar times `m_{U_qs,t}(y-a)`, which is zero. `IsDualFamily.eq_zero_of_coeff` therefore gives

\[
 \sum_j\overline{t_j(y)}s_j=0. \tag{11}
\]

Linear independence of the `s_j` implies every `t_j(y)=0`; since `y` was arbitrary, `t=0`. This explains the compressed coefficient calculation at lines 174–182 rather than naming Fourier uniqueness without its coefficient payment.

The quotient `G` is finite because `L` and `L^∨` are full lattices of the same real rank. First take `J` to be a singleton containing the nonzero `x` from §1. Then `(9)` embeds `Θ` into the finite-dimensional space `ℂ^G`, proving that `Θ` is finite-dimensional without circularly using `(1)`. Now take `s` to be a basis of `Θ`, of size `d`. Dimensions in `(9)` give

\[
 d^2\le |G|. \tag{12}
\]

This is the indispensable analytic multiplicity-one inequality. A representation with the same perfect commutator but `r>1` copies of its irreducible module would have dimension squared `r²|G|`; the algebraic commutator alone cannot prove `(12)`.

## 3. The algebraic lower bound and equality

For `q,y∈G`, the theta-shift commutator gives

\[
 U_{-y}U_qU_y=\operatorname{phase}(q,y)U_q. \tag{13}
\]

The Riemann dual-family theorem says that `q↦phase(q,·)` separates the cosets of `G`. Thus the operators `U_q` lie in distinct simultaneous eigenspaces for conjugation by all `U_y`. Each `U_q` is nonzero: apply it to the nonzero theta function `x` from §1 and evaluate at `w-q.out`; the theta-shift exponential is nonzero and the value reduces to `x(w)≠0`. Hence `(U_q)_{q∈G}` is linearly independent in `End_ℂ(Θ)`, so

\[
 |G|\le \dim_{\mathbf C}\operatorname{End}(\Theta)=d^2. \tag{14}
\]

Combining `(12)` and `(14)` yields `d²=|G|`. The independent family `(U_q)` has exactly the dimension of `End(Θ)`, so its span is all endomorphisms. Finally `G` contains its zero coset, hence `|G|>0` and `d>0`. These are precisely the three conjuncts in `(1)`.

## Actual callers and first unpaid supplier

Direct pinned callers include:

- `ThetaDimension.lean:204–220`: irreducibility, Schur's lemma, a nonzero theta function, and a common integer sending `L^∨` into `L`;
- `ThetaOrthogonality.lean:209–250`: the Schur sum and RUN170 proportional-orbit lattice;
- `PeakContraction.lean:181`, `ThetaTorus.lean:213`, `RiemannRelation.lean:161`, and `SigmaFunction.lean:99`: positive dimension or the exact square-index identity.

The first deeper manuscript-unpaid named analytic supplier is

```lean
IsAppellHumbert.summable_and_analyticAt_tsum
```

at `ThetaDimension.lean:105–123`. It supplies the convergence and analytic dependence used by `poincareSeries_spec`, hence the nonzero seed needed before the singleton instance of `(9)`. Its proof uses positivity to obtain uniform Gaussian decay on a compact unit sphere, compares that decay with a summable lattice power, and applies dominated differentiation to the counting-measure integral. Those domination inequalities and the analytic-under-integral step are not reconstructed here. The quotient-mean/Fourier argument in §2 is reconstructed; no external Frobenius theorem, abstract Schur shortcut, or multiplicity-one assumption has been imported.

## Verification, failed routes, and status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run171_c2_theta_multiplicity.py
RUN171 C2 THETA MULTIPLICITY: PASS
checks=68 failures=0
```

The verifier authenticates the intake, predecessor, four pinned sources and the named proof anchors. Exact finite Heisenberg models over finite fields check that the `|G|=d²` Weyl operators span the full matrix algebra. A two-copy negative control keeps the same projective commutator but fails both the dimension formula and full endomorphism span, confirming why the analytic injection cannot be omitted. These finite controls are not a Lean replay or a proof of the complex analytic domination theorem.

Rejected routes: deriving the upper bound from perfectness alone; invoking Schur to prove the theorem that supplies Schur; assuming theta-space finite dimensionality before the singleton injection; treating nonzero Poincaré diagonal as an axiom instead of using its nonzero mean; dropping the correction `T`; or replacing all Fourier coefficients by only the zero coefficient. No native replay, CI dispatch, dependency retirement, source compression, RH proof, or general `O(N)` discovery claim is made. A1–C3 remain open.

**RESUME HERE:** reconstruct `IsAppellHumbert.summable_and_analyticAt_tsum` at `ThetaDimension.lean:105–123`. Preserve the quantified analytic family `T`, the neighborhood-uniform positivity hypothesis, compact-sphere uniform constant, lattice-power comparison, counting-measure integrability, and analytic-under-integral conclusion. Stop at the first unpaid exact Gaussian/lattice summability or dominated-differentiation lemma; do not repeat the quotient-mean injection, Weyl independence, Schur sum, proportional orbit, or rigidity.
