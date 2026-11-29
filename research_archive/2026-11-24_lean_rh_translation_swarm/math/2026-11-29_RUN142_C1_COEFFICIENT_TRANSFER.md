# RUN142 — C1 triangle/augmentation coefficient transfer at the literal Ribet caller

**Cycle:** 29 November 2026, 21:12 GMT manager assignment. **Lane:** MATH translator. **Status:** manuscript-ready human derivation of the coefficient transfer already implemented in the original native caller; source anchors and an exact finite polynomial/valuation model were executed. No new Lean theorem, native replay, source deletion, dependency retirement, or RH closure. Credit Levent Alpöge, Luke Sernau, Cornelius Lytollis (@con123-gif), Anthropic/Claude collaborators, and ChatGPT/Codex.

Pins read before work: consolidation directive `6369213f644dce0fd862090490e048b4723ba17e`; mission blob `d659bda372380d2f4ce11ced0abb469a0bff9e64`; 21:12 manager board; spine blob `2bde4e65ef016fd1217f7486770deea21bc52f25`; ledger blob `a0dfa4500483292c08964c0dd2a3e6f9f19ffc5a`; compact source `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; `New/Selmer/RibetFirstOrder.lean` blob `a05cb18d1ee62520f104d41361099db4b23cbe1f`; `Lib/General/Algebra/FittingDuality.lean` blob `50c522f409cc0214163df1d26b77aede4aa8100a`; Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`; all five mandatory URT checkpoints. RUN132 remains frozen. Canonical spine, ledger, workflows, and schedules are untouched.

## Exact caller, with the two tests kept separate

Write `N₀` for the module entering `exists_mem_fittingIdeal_block`. Its first cost call (pinned lines 35–38) uses

\[
 V_1=\pi(L_{\rm test})\,\bot
\]

and returns a scalar `e`, a module `K≥N₀`, and

\[
 v(e)\le r_1:=\operatorname{relLength}(\operatorname{formsMod}(N_0),V_1),
 \qquad e\,\operatorname{Fitt}(K)\subseteq\operatorname{Fitt}(N_0).\tag{1}
\]

RUN141 supplies this call's strict annihilator flag, but the next step still needs the **literal** universal separation test. For a current `T'≥K` containing all earlier difference rows `W_i`, let `Ψ` kill `T'`. The source map `Z` sends `Ψ∘z` into

\[
 \operatorname{formsMod}(N_0)\cap V_1.
\]

The original `HasTriangleCost.h₂` therefore makes `CΨ` equal on the two `τ_j` entries: its earlier-`τ` hypotheses are exactly `T'(W_i)`, and its earlier-`φ` hypotheses are exactly the rows supplied by the triangle parameter `m`. Rewriting `hτ_j`, this says that `Ψ` kills `(C X_j)W_j`. The original `mem_of_forall_form_eq_zero` then puts `(C X_j)W_j` in `T'`. Nothing here replaces “for every `Ψ`” by a chosen finite subfamily.

Thus `fittingIdeal.triangle` returns `T≥K`, containing every `W_j`, with

\[
 d\in\operatorname{Fitt}(T)
 \Longrightarrow
 d\prod_{j\in I}(C X_j)\in\operatorname{Fitt}(K).\tag{2}
\]

Now enlarge once, exactly as the source does,

\[
 A=T+\ker(\operatorname{constantCoeff})\,\Lambda^s,
 \qquad \Lambda=O[X_J].
\]

The second, independently recomputed RUN141 flag is applied to `A` with

\[
 V_2=\operatorname{torsionBy}(C).
\]

It returns `f`, `M≥A`, and

\[
 v(f)\le r_2:=\operatorname{relLength}(\operatorname{formsMod}(A),V_2),
 \qquad f\,\operatorname{Fitt}(M)\subseteq\operatorname{Fitt}(A).\tag{3}
\]

This call has a different literal `Ψ`-test. If `Ψ∘z∈torsionBy(C)`, then

\[
 \Psi(Cz_g)=C\Psi(z_g)=0.
\]

The second call's direct-separation conclusion `hC` therefore gives `Φ(Cz_g)∈M`. On the other hand, `hs_g` and the chain `N₀≤K≤T≤A≤M` give

\[
 C\bigl(\Phi(z_g)-e_g\bigr)\in M.
\]

Subtracting yields `C e_g∈M` for every coordinate `g:s`. Hence the scalar matrix `C·1_s` has all rows in `M`, so

\[
 C^{\#s}=\det(C1_s)\in\operatorname{Fitt}(M).\tag{4}
\]

This is the second direct separation at pinned lines 47–49; it is not the first triangle test in different notation.

## Augmentation and the exact coefficient

Apply (3) to (4). The native inclusion

\[
 \operatorname{Fitt}(A)
 \subseteq
 \operatorname{Fitt}(T)+\ker(\operatorname{constantCoeff})
\]

decomposes

\[
 fC^{\#s}=d_4+q,qquad
 d_4\in\operatorname{Fitt}(T),\quad
 q\in\ker(\operatorname{constantCoeff}).\tag{5}
\]

Consequently

\[
 \operatorname{constantCoeff}(d_4)=fC^{\#s}.\tag{6}
\]

The source then defines, literally,

\[
 G=(eC^{\#I})d_4.\tag{7}
\]

Applying (2) to `d₄`, then (1), and using

\[
 \prod_{j\in I}(CX_j)=C^{\#I}\prod_{j\in I}X_j
\]

gives

\[
 G\prod_{j\in I}X_j\in\operatorname{Fitt}(N_0).\tag{8}
\]

Equations (6)–(7) give the exact valuation payment

\[
 \begin{aligned}
 v(\operatorname{constantCoeff}G)
 &=v(e)+v(f)+(\#I+\#s)v(C)\\
 &\le r_1+r_2+(\#I+\#s)v(C)\\
 &\le b+(\#I+\#s)v(C).\tag{9}
 \end{aligned}
\]

The last inequality is precisely the original `HasTriangleCost.h₃`, applied to `S=formsMod(A)` using the source inclusion `Z l'`; its hypotheses are the same `hτ` and triangle rows used above. Thus `h₃` pays the two independent flags **once each**, `#I` pays the triangle's copies of `C`, and `#s` pays the scalar determinant. No cost is dropped or merged across contexts.

## One paragraph for the canonical manuscript

> At the first Ribet cost call retain the literal test `V₁=pi L_test ⊥`: a form killing the current triangle module maps by `Z` into `formsMod(N₀)∩V₁`, so `h₂`, the earlier `W_i` rows and the earlier variable rows make it kill `(C X_j)W_j`; direct separation supplies the triangle premise. After the triangle set `A=T+ker(constantCoeff)·Λ^s` and recompute the flag with `V₂=torsionBy(C)`. For this second literal test, `Ψ(Cz_g)=CΨ(z_g)=0`; its separation conclusion and `C(Φ(z_g)−e_g)∈M` give `Ce_g∈M`, hence `C^{#s}∈Fitt(M)`. Multiplication by the second scalar `f` and reduction modulo the augmentation ideal give `fC^{#s}=d₄+q`, with `d₄∈Fitt(T)` and `constantCoeff(q)=0`. Therefore `constantCoeff(d₄)=fC^{#s}`. Applying the triangle and then the first scalar transfer to `d₄` yields `G∏_{I}X_j∈Fitt(N₀)` for `G=(eC^{#I})d₄`; its valuation is `v(e)+v(f)+( #I+#s )v(C)`, bounded by `b+( #I+#s )v(C)` because the original `h₃` bounds the two relative lengths. The two flags and two `Ψ` contexts are independent; all `hτ,hI,hs,h₂,h₃` hypotheses remain.

## Executed verification and boundary

Executed locally:

```text
python3 verify_run142_c1_coefficient_transfer.py \
  --compact-src /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact/src
```

The verifier checks eleven exact source anchors, both pinned Git blobs, and exhausts a finite polynomial model for primes `2,3,5`, `#I,#s≤4`, and valuation exponents through `3`. It checks (5)–(9), including augmentation terms with zero constant coefficient and the two missing-cost negative controls. Actual exit `0`: `source_anchors=11`, `coefficient_models=4800`, `augmentation_terms=28800`, `triangle_transfer_checks=4800`, `missing_I_cost_negative_controls=2880`, `missing_s_cost_negative_controls=2880`, `status=PASS source/algebra model only; Lean not executed`.

The polynomial model is regression evidence, not proof of the module-theoretic Fitting inclusions. Those inclusions are the retained original native `triangle`, `sup_smul_top_le`, and the two native cost-call conclusions. RUN141 proves the human flag input; the Selmer, crystalline, odd-Sha, relation-lifting, and quantitative Ribet suppliers remain OPEN.

**RESUME HERE:** the editor may replace the single post-flag sentence in C1 with the manuscript paragraph above, without changing the selected native implementation. Next translator run follows the manager's next root-reachable assignment; do not reopen the flag or coefficient transfer unless an exact caller audit identifies a mismatch.
