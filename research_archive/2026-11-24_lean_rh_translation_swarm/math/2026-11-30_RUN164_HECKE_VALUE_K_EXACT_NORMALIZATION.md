# RUN164 — exact local `K` normalization in `heightLe_inv_ratio`

**Date:** 30 November 2026 (post-deadline continuation)  
**Lane:** MATH translator; manager-assigned quantitative supplier audit  
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`  
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

The local statement `K` in `New/Rows/HeckeValueHeight.lean:168–170` follows from exactly three
norm inequalities and one exact test-form identity.  After expanding the source definitions, the
entire normalization is the single equality

\[
 \boxed{\quad
 \frac{N^2\langle\Xi,\operatorname{trivialLift}_{H}(\vartheta)\rangle}
      {\rho_2(\vartheta)}
 =A_3(\psi_3)A_1(\psi_1)A_2(1)\,\kappa_0^{12}F_\alpha R_\psi .
 \quad} \tag{K0}
\]

Here every symbol is the source witness selected at lines 156–205; none is re-chosen.  Equation
(K0), together with the three inequalities below, gives

\[
 \lVert\iota_p(V)\rVert\,p^{-\operatorname{forcedPart}(p)}
 \le
 \left\lVert\iota_p\!\left(
 \frac{N^2\langle\Xi,\operatorname{trivialLift}_{H}(\vartheta)\rangle}
      {\rho_2(\vartheta)}\right)\right\rVert,
\]

which is precisely the conclusion of `K`.  This is a source-matched human derivation and
executable algebra/source audit.  It is not a new Lean body, a native replay, a shorter
`heightLe_inv_ratio`, a retired dependency, an RH proof, or evidence for O(N) proof discovery.

## Authenticated source

- `New/Rows/HeckeValueHeight.lean`: blob
  `f61d2e3c521863d4f814e3338e37c4e2c2fd1f84`, SHA-256
  `9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b`.
- `New/Rows/GluedFormTheta.lean`: blob
  `c5f883f964a7a968320874ac8edad52a14678c3e`, SHA-256
  `6de1aeb367cb92dc71b5c154f69c8a7e57f6fa2c81dd201f03a732470de3a790`.
- `New/Exchange/AlgebraicPartDefs.lean`: blob
  `7d791291bd2f9b6e9bd1a21b20254632c3a3606c`, SHA-256
  `839c3cc293a34be436c1bb804df2f5eeb0bd65afbd1b61cc1dc80d8b6cffd6e4`.
- `New/Selmer/RankOneDenominator.lean`: blob
  `18776ac0e6b71a1f66075e9c7276e3aff757f18b`, SHA-256
  `f262fd2fd50a7c5b83831a644af0bf9b13b12b737dce5038ea20843fa5718cb1`.
- `Lib/Weil/MixedModel/NameModulus.lean`: blob
  `f382771e76b0624e7b10d523ce9d854737be00ec`, SHA-256
  `70c436118c6dbbe52a4517207344829b005c62877a7f4b0699faf1008cf59804`.

The audited local proof declaration occupies 3 noncomment lines at `HeckeValueHeight.lean:168–170`;
its deferred body is exactly 20 noncomment source lines at 197–216.  Thus the named local supplier
cost is 23 lines including the statement.  No source deletion is proposed.

## Exact hypotheses and witnesses

Fix the same implicit parameter system `P`, data `D`, fit family
`o : D.IsFitFamily θ`, lift index `j : D.LiftIndex`, pair `p : D.Pair`, and
`hE : p.IsRankOne j` from `heightLe_inv_ratio`.  The setup at lines 156–167 additionally fixes:

1. the finite group `f = tameChars D.finite_isChosen.toFinset` and the trivial-stabilizer assertion
   `A` for `D.chosenLevel`;
2. flat pairs `H₁ χ` of rank `2p.z-20`, a fixed flat pair `H₂` of rank four attached to
   `(D.χ,D.ω)`, and flat pairs `H₃ χ` of rank four;
3. `t : ℂ`, with `t0 : t ≠ 0`, its all-conjugate estimate `ht`, and the jet supplier `hd` from
   `D.depth_indicator_jet (p.c · - p.z)`;
4. a nonzero root `V` satisfying the exact product equation

   \[
   V^{|f|}=\prod_{\chi\in f}
      A_3(\chi)\bigl(A_1(\chi)(tA_2(1))\bigr), \tag{Eprod}
   \]

   where
   \(A_3(\chi)=q_3(\chi).\mathrm{intAlgPart}(1)\),
   \(A_1(\chi)=q_1(\chi).\mathrm{intAlgPart}(1)\), and
   \(A_2(\eta)=q_2.\mathrm{intAlgPart}(\eta)\);
5. `N = Nat.card (StdClasses D.chosenLevel)`.

For `K`, quantify over an arbitrary `l : PrimePadicIso` with `[PadicPlace l.1]`, and set
`ϑ = (θ l).powTwist j`.  The fit-family hypothesis supplies the exact coprimality
`o.1 l`, used by `exists_test_form_inner_kernelForm`.  The conclusion is existential in one form
`Ξ`; both its testedness and the norm inequality must hold for that same form.

## The three auxiliary norm inequalities

Put `m τ = p.c τ - p.z`,
\(M=\prod_\tau m_\tau!\), and let `(α,x₀)` be the witnesses selected from `hd` for the modulus
`D.𝔪 ϑ 1 false`.  Let `C_α` be the coefficient occurring in that invocation of
`Space.jetSeries`.  The first inequality is exactly `hd` after specialization:

\[
 p^{-\operatorname{forcedPart}(p)}
 \le \left\lVert\iota_p\!\left(
      \frac{\kappa_0^{12}}{t}\,M C_\alpha\right)\right\rVert . \tag{I1}
\]

The division by `t` is legitimate only because `t0 : t ≠ 0` is retained.

Define

\[
 s(g)=\operatorname{modKernel}(I_{12},I_1;1,b)
       [\mathbf 1_{x_0},X^\alpha]((1,g),1),
 \qquad
 b=\frac{b_H(\vartheta)}{b_{H_2}(\vartheta)}.
\]

`exists_twisted_classSum_ge` chooses one `z` and one tame character `ψ`, with the same
trivial-stabilizer input `A`, and gives the second inequality

\[
 \lVert\iota_p(s(1))\rVert\le \lVert\iota_p(R_\psi)\rVert,
 \quad
 R_\psi=
 \frac{\operatorname{classSum}
   (g\mapsto\psi(\det(gz))s(gz))}
      {\operatorname{classSum}(1)} . \tag{I2}
\]

The denominator is not an unspecified class number: line 207 proves
`classSum(1) = N` from `A`.

Finally `exists_factorisation_le ιₚ e ψ` chooses the same factors `ψ₃,ψ₁` used by the test-form
constructor.  Its two outputs are

\[
 \psi_3\psi_1=\psi, \qquad
 \lVert\iota_p(V)\rVert
 \le \left\lVert\iota_p\!\left(
 A_3(\psi_3)A_1(\psi_1)tA_2(1)\right)\right\rVert . \tag{I3}
\]

This factorization equality is structural, not cosmetic: it is exactly what proves the character
identity required by `exists_test_form_inner_kernelForm` at lines 204–205.

## Derivation of the exact normalization

Let

\[
 F_\alpha=\frac{\prod_\tau m_\tau!}
 {\alpha.\operatorname{prod}(k\mapsto k!)}.
\]

Expanding `modKernel`, `pairTheta`, `pairWeil`, `modDatum`, `MvPowerSeries.coeff_apply`, and
`Space.jetSeries_apply` gives the coefficient bridge used by the source `simp` at line 209:

\[
 F_\alpha s(1)=M C_\alpha . \tag{C}
\]

The test-form theorem supplies one `Ξ` with `AuxPair.IsTestForm ... Ξ` and, for every `g`,

\[
 \langle\Xi,K_H(g)\rangle
 \bigl(N^3\kappa_0^{,2p.z-12}\bigr)
 =F_\alpha A_1(\psi_1)A_3(\psi_3)A_2(\vartheta)\,s_\psi(g). \tag{T}
\]

Here `s_ψ` is the kernel with second character `b/ψ`; after multiplication by
`ψ(det(gz))`, the equality `ψ₃ψ₁=ψ` turns its class sum into the numerator of `Rψ`.  This is the
difficult step hidden by merely citing the theorem: the altered kernel character is precisely what
makes the factorized class character cancel; it is not a second independently chosen twist.

Because `H` is flat, `Pair.trivialLift H ϑ` has scale `κ₀^(2p.z)`.  Apply
`inner_trivialLift _ z`, sum (T) over the translated classes, and use
`classSum(1)=N`.  The exponent difference is
`2p.z - (2p.z-12)=12`, so

\[
 \langle\Xi,\operatorname{trivialLift}_{H}(\vartheta)\rangle
 =\frac{\kappa_0^{12}F_\alpha
 A_1(\psi_1)A_3(\psi_3)A_2(\vartheta)}{N^3}
 \operatorname{classSum}(g\mapsto\psi(\det(gz))s(gz)). \tag{L}
\]

Now use the existing reusable theorem

\[
 \rho_2(\vartheta)=\frac{A_2(\vartheta)}{A_2(1)}
 \qquad\text{(`ratio_eq_intAlgPart_div H₂.2`).} \tag{R}
\]

Both values are nonzero by `intAlgPart_ne_zero`.  Multiply (L) by `N²`, divide by (R), and replace
the class sum by `N Rψ`.  The factors `A₂(ϑ)` and `N³` cancel exactly, yielding (K0).  This explains
all three otherwise easy-to-misread normalizations: `N³` in the pointwise test identity,
`N` in the class average, and `N²` in the final local bound.

Finally multiply (I3) and (I1).  Since norms are nonnegative and multiplicative, cancel the
nonzero `t`; then apply (C), (I2), and (K0):

\[
\begin{aligned}
 \lVert\iota_p(V)\rVert p^{-\mathrm{forcedPart}(p)}
 &\le \lVert\iota_p(A_3A_1tA_2(1))\rVert
       \left\lVert\iota_p\left(\frac{\kappa_0^{12}}t MC_\alpha\right)\right\rVert\\
 &=\lVert\iota_p(A_3A_1A_2(1)\kappa_0^{12}F_\alpha s(1))\rVert\\
 &\le\lVert\iota_p(A_3A_1A_2(1)\kappa_0^{12}F_\alpha R_\psi)\rVert\\
 &=\left\lVert\iota_p\left(
 \frac{N^2\langle\Xi,\operatorname{trivialLift}_{H}(\vartheta)\rangle}
      {\rho_2(\vartheta)}\right)\right\rVert .
\end{aligned}
\]

This is the source's `grw [hd, hr, h, ...]`, `field_simp [t0]`, `ring_nf` sequence written without
omitting its intermediate statements.

## Reusable theorems, exact cost, and downstream link

| Supplier | Reusable content here | Live cost / reason it remains |
|---|---|---|
| `Data.depth_indicator_jet` (`GluedFormTheta.lean:33–38`) | one global nonzero `t`, its conjugate bound, and (I1) for every modulus and prime | Deep 6-line statement with a long proof; supplies the forced-part term and cannot be replaced by a local norm rearrangement. |
| `exists_twisted_classSum_ge` (`HeckeValueHeight.lean:24–45`) | (I2) with one `z,ψ` and denominator `N` | 22 source lines; its character Fourier/max argument is the only link from the value at `1` to the class average. |
| `exists_factorisation_le` (`HeckeValueHeight.lean:49–56`) | (I3) and `ψ₃ψ₁=ψ` from (Eprod) | 8 source lines; simultaneously pays the norm maximum and the exact character match. |
| `exists_test_form_inner_kernelForm` (`HeckeValueHeight.lean:87–146`) | tested `Ξ` and pointwise identity (T) | 60 source lines; retains three integral `xiSum` constructions and the rank-12 kernel. |
| `ratio_eq_intAlgPart_div` | exact ratio (R) | Required to cancel `A₂(ϑ)` and retain `A₂(1)`; no ratio is inferred from norms alone. |

The immediate downstream caller is the local-height construction at `HeckeValueHeight.lean:175–191`:
it invokes `K` for `ι` and for `starRingAut ∘ ι`, multiplies the two bounds, and passes the same two
test forms to `DenominatorLe.rank_one_bound`.  Then `heightLe_inv_heckeValueProd_div` at 223–237
uses `heightLe_inv_ratio`.  This checkpoint supplies the detailed human explanation assigned by the
manager; it does not duplicate RUN161's later global `HeightLe` witness or claim that K alone proves
that theorem.

## Adaptive branch decision and failed routes

Four local states were checked and the resistance was recomputed after each exact cancellation.
Expanding the class-sum denominator immediately merged the apparent `N`, `N²`, and `N³` branches
into (K0).  The direct factor branch then closed after the nonzero-`t` cancellation.  Three tempting
shortcuts fail:

1. Dropping `t0` makes (I1) and the cancellation undefined; `field_simp [t0]` is essential.
2. Choosing norm-maximizing `ψ₃,ψ₁` independently of `ψ` loses `ψ₃ψ₁=ψ`, so the test-form character
   identity and the twisted class sum no longer share a state.
3. Replacing (I2) by a generic triangle inequality has the wrong direction: the proof needs a class
   average at least as large as the value at `1` in the selected p-adic norm.

The exact existing route is therefore least resistance.  It preserves every deep supplier and
does not offer a positive-net native replacement.

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run164_hecke_value_k.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run164_hecke_value_k.py
```

The verifier authenticates the five pinned files, checks the exact source anchors and unique local
`K`, and executes rational controls for the coefficient bridge, `N³/N/N²` normalization, all three
inequality steps, and the failed-direction/nonzero guards.  It does not elaborate Lean or verify
the deep theta, jet, class-sum, automorphic, or RH suppliers.

**Verification result:** actual stdout was `RUN164 PASS`: 5 authenticated files, 28 source anchors,
one unique local `K`, its exact 20-line deferred body, 6,561 exact `N³/N/N²` normalization checks,
1,024 three-inequality chain checks, and 4 negative controls.  No native Lean executable was
invoked, so no Lean `PASS` is claimed.

**Status:** the local `K` supplier is accepted only as a source-matched conditional human
derivation.  All four deep suppliers, coprimality, `t0`, the ratio identity, the rank-one denominator
bound, and the global height assembly remain live.

**RESUME HERE:** editor may replace a bare citation of `K` by (I1)–(I3) and boxed equation (K0),
without importing the surrounding proof body.  The next distinct MATH task, only if assigned, is a
different manager-ledger obligation; do not reopen the `K` normalization, the RUN161 global witness,
or the RUN163 comparison-form receiver.

