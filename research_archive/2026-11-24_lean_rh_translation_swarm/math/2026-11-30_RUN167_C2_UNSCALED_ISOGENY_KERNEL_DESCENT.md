# RUN167 — C2 unscaled isogeny factor from the two conjugate kernel terms

**Date:** 30 November 2026  
**Lane:** MATH  
**Status:** source-matched human derivation of `CongruenceStep.lean:108–112`; conditional on the earlier scaled factorization and native rigidity suppliers; no new Lean theorem

## Pinned intake

- Cathedral `newtons-cathedral` base: `9fb04f5a1c165d1cfa288a93a9155d041bb453ff`.
- Mission / spine / ledger / manager-board Git blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `ca6640752dd6f79c151089f5d767e5253ff4c46b`, `8c6b56f7c2fe42810dc7a5764f7e2757ad9c6ab8`, `0b859158c37c72c7456449451bf5b2553903a97f`.
- Required predecessor: `math/2026-11-30_RUN166_C2_SAME_J_FIBRE_TRANSPORT_AUDIT.md`, blob `8ce7ed5549866ab18f46d2f53206e114452d6420`.
- Concurrent character-box result, fetched after this derivation was complete: `specialists/character_boxes/2026-11-30_C2_COMMON_KERNEL_FIBRE_AND_UNSCALED_DESCENT.md`, blob `9d1f3a5ed04512b473a9839038795ac2f8ecbb02`. Its independently obtained final descent agrees with equations (2)–(9) below. Its common-parameter/fibre-exponent derivation is not re-audited here.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary source `grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean`: Git blob `fa7480e3eec58abe19bbdf61dfa5598e6b722159`, SHA-256 `49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60`.
- Factorization and rigidity suppliers:
  - `Lib/Shimura/AbelianScheme/ThetaFamily.lean`, SHA-256 `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`;
  - `Lib/Shimura/Uniformisation/LiftedIsogenies.lean`, SHA-256 `3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737`;
  - `Lib/Shimura/Uniformisation/UniformisationExists.lean`, SHA-256 `12561bb15debc5b65e861b0ba1c95fc7ca73829e093595ffec969051ddb6d439`.

The native theorem retains every original hypothesis of `UniversalFamily.congruence_step`; this note neither weakens the good/safe split-place assumptions nor alters its fibre-power points.

## Exact obligation

After arbitrary subspaces `A'`, `A` satisfy the reduced-correspondence equality

\[
 A'\vee W_0=A\vee W_0,
\]

lines 105–107 give

\[
 h_N:\operatorname{range}(\Phi_{A'})=\operatorname{range}(\Phi_A).
\]

Here \(W_0=k_wt\ne0\) is the theorem-level line from RUN166. The obligation at lines 108–112 is to construct a **single unscaled additive** morphism

\[
 j:X_{A'}\longrightarrow X_A,
 \qquad g_{A'};j=g_A, \tag{1}
\]

where `g A'` and `g A` have the same original central source. Equation (1), not an equality up to a scalar, is the `hj` used by both the internal-level and marked-section receivers.

## Inputs already present before line 108

Put \(m_0=m(\bot)\) and

\[
 u=(D.\beta-b)^{m_0},\qquad
 \bar u=(\star D.\beta-b)^{m_0},\qquad
 \mu=l^{m_0}.
\]

The original coprimality `co` and `IsCoprime.pow` provide coefficients \(a,c\in\mathcal O_E\) with

\[
 a u+c\bar u=1. \tag{2}
\]

This is the source equality named `h2` at line 41. The first coefficient is intentionally discarded by the pattern, but remains present in `h2`; the second is named `c`.

The earlier line-93 construction gives, for every equality
\(H:\operatorname{range}(\Phi_{B'})=\operatorname{range}(\Phi_B)\), an additive morphism \(\nu_H\) and the exact scaled equation

\[
 g_B;\nu_H=\bar u\,g_{B'}. \tag{3}
\]

Thus `W hN` and `W hN.symm` are the two oriented equations

\[
 g_A;\nu_{A,A'}=\bar u,g_{A'},\qquad
 g_{A'};\nu_{A',A}=\bar u,g_A. \tag{4}
\]

The local name `W` in (3) is an equation witness, not the nonzero subspace \(W_0\).

Finally:

- `K hy` says that a test section `y` in `ker(g B)` is killed by \(\mu\);
- `P r e` transports the universal pairing along an equation `e : g B ; ν = r • g B'`;
- `pairing_pow_smul_adjoint` moves `u` in the first pairing slot to `bar u` in the second;
- `ThetaObject.IsRigid.eq_zero_of_pairing_eq_zero` kills a section when its \(l^{m_0}\)-multiple and all universal pairings vanish.

No epimorphism is cancelled in this step.

## Kernel containment, with all quantifiers

To invoke `exists_factor_through_isogeny (g A') (g A)`, fix exactly the test data required by `ThetaFamily.lean:30–33`:

\[
\begin{gathered}
 T\text{ a commutative local }k\text{-algebra},\quad
 T\text{ finite over }k,\quad T\text{ Noetherian},\\
 y:\operatorname{Spec}T\to X_0,\qquad y;g_{A'}=0. \tag{5}
\end{gathered}
\]

We prove `y ; g A = 0`.

### The `u`-term

Set

\[
 z=y;(u\,g_A).
\]

Because `K hy` gives \(\mu y=0\) and \(\mu=l^{m_0}\), functoriality gives

\[
 l^{m_0}z=0. \tag{6}
\]

For arbitrary base change and arbitrary two test points in the universal pairing, adjointness first rewrites the pairing with `z` as the pairing of `y ; g A` against the \(\bar u\)-multiple of the other point. Apply `P bar_u (W hN)`: by the first equation in (4), this equals the corresponding pairing on the `A'` side. Its second entry contains `y ; g A'`, hence is zero by (5). The source performs exactly these rewrites at lines 111–112 using `pairing_comm`, `pairing.eq_1`, `pairing_pow_smul_adjoint`, `W hN`, and `hy`. Therefore every universal pairing with `z` is zero.

The original pullback of `S A` is rigid, so (6) and the pairing vanishing give

\[
 y;(u\,g_A)=0. \tag{7}
\]

### The `bar u`-term

The reverse-oriented equation in (4) gives directly

\[
 y;(\bar u,g_A)
 =y;g_{A'};\nu_{A',A}=0. \tag{8}
\]

This is the `← W hN.symm`, `reassoc_of% hy` rewrite at line 109. It uses the same `hN`; no second reduced correspondence or new factor is selected.

### Exact cancellation before any norm

Multiply (2) by `g A`, compose on the left with `y`, and expand scalar addition:

\[
\begin{aligned}
 y;g_A
   &=y;((a u+c\bar u)g_A)\\
   &=a\,y;(u g_A)+c\,y;(\bar u g_A)=0
\end{aligned} \tag{9}
\]

by (7) and (8). This is the final `congr(y ≫ ($h2 • g A)).symm` followed by `simp [add_smul, mul_smul, ...]`. The scalar disappears by a Bézout identity **before** constructing `j`; there is no division by `u`, `bar u`, `a`, or `c`.

Since (9) holds for every test algebra and section in (5), the kernel hypothesis of `exists_factor_through_isogeny` is paid. That theorem returns one additive `j` and literally

\[
 g_{A'};j=g_A,
\]

which is (1). RUN166 then uses this same `j` in `eq_of_hom` and in every final fibre projection. The nonzero line \(W_0\), the original `NonzeroTorsion 1 ⊕ Fin ν` fibre power, and all multiplicities are unchanged.

## Independent comparison and first remaining unpaid geometric lemma

RUN166 correctly identified (1) as the first omitted premise in the prior section-transport prose. The derivation above pays that omission conditional on existing source lemmas and clarifies why the factor is unscaled. After completion, the concurrent character-box report at blob `9d1f3a5e...` was fetched. It reaches the same two-term result by naming `d=u` and `e=bar u`: reverse scaled inclusion kills `e g_A(y)`, pairing adjointness plus rigidity kills `d g_A(y)`, and coprimality kills `g_A(y)`. This source-level agreement is independent confirmation of its final descent, not an audit of its deeper common-parameter argument or its enumerated finite-field counts.

The derivation also rejects two tempting but invalid shortcuts:

1. `W hN.symm` kills only the \(\bar u\)-term; it does not by itself kill `y ; g A`.
2. rigidity kills the `u`-term only after both the \(\mu\)-torsion and universal-pairing hypotheses are supplied; a geometric-point equality is insufficient over the nonreduced test rings quantified in (5).

Backtracking one step now exposes the first unpaid geometric input: the symmetric scaled factorization (3), constructed at `CongruenceStep.lean:93–101`. Its proof uses `exists_ker_parameter`, the nilpotence exponent/cardinality identity, `J.2`, `Z`, `Y`, and the full local-ring point test before invoking `exists_factor_through_isogeny`. This report does not independently reconstruct that deformation/kernel-parameter argument. It is the single next MATH action; the level/section transport and finite multiplicity checks must not be repeated.

## Verification and rejected routes

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run167_c2_unscaled_isogeny.py
RUN167 C2 UNSCALED ISOGENY: PASS
checks=33 failures=0
```

The verifier authenticates the pinned sources and current intake, checks the exact line-93 and line-108 anchors, checks the full local test-algebra hypotheses, exercises Bézout annihilation with a missing-term negative control, checks a finite quotient instance of kernel-factorization, and verifies that a merely scaled equality does not imply the unscaled one.

Rejected routes: cancellation of `g A'`; division by either conjugate scalar; using only closed/geometric points; replacing the two oriented `W` equations by one; using external `NonzeroTorsion 1`; deduplicating reduced points; or reopening q-binomial finite counts. No native Lean build, CI dispatch, graph retirement, source subtraction, RH proof, or general `O(N)` proof-discovery claim is made. A1–C3 remain open.

## Downstream link

This is a manuscript-ready payment for the exact `hj` premise used at `CongruenceStep.lean:113–122`. It connects the earlier kernel reduction to the independently audited same-`j` level/section and fibre-power receiver without changing any hypothesis.

**RESUME HERE:** independently derive the scaled factorization (3) at `CongruenceStep.lean:93–101`. Start from its universally quantified kernel test and expand `H A`, `H A'`, `M`, `J.2`, `Y`, `Z`, and `K hu`; isolate the first unproved `exists_ker_parameter` consequence. Preserve both range-equality orientations, the nilpotence exponent, all local/Noetherian/finite algebra hypotheses, and the original nonzero line.
