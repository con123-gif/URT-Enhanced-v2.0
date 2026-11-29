# RUN140 — select the finite-budget Fitting route after exact flag-separation audit

**Cycle:** 29 November 2026, 19:40 GMT. **Lane:** MATH translator, 19:12 manager assignment. **Status:** source-matched route selection and proof audit; no Lean/native execution and no RH closure. Credit Levent Alpöge, Larry Sernau, Cornelius Lytollis (@con123-gif), Anthropic/Claude collaborators, and ChatGPT/Codex.

Read before work: sprint directive `6369213f644dce0fd862090490e048b4723ba17e`; mission blob `d659bda372380d2f4ce11ced0abb469a0bff9e64`; manager board blob `78602f4facea78dd060d45b9f37e4fea82a5234f`; spine `dc38c9ff578c4d6b0a3ed78b00aa6f476f7a49da`; obligations `d7b8232b3dd458d476d3a40a54a7c4a1678f7469`; the five mandatory URT checkpoints; compact source `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Accepted RUN132 remains frozen. Canonical spine/ledger, workflows and schedules are untouched.

## 1. Manager-requested premise check: separation works at every intermediate lattice

Let `E=O^n`, `p≠0`, and let `L₀<L₁≤E` be any two intermediate lattices with `pE≤L₀`. Write

\[
 D(J)=\{\Psi:E\to O/(p):\Psi(J)=0\}.
\]

Then

\[
 \boxed{D(L_1)<D(L_0).} \tag{S}
\]

The weak inclusion reverses immediately. For strictness choose `v∈L₁\L₀`. Apply the *existing* compact theorem `mem_of_forall_form_eq_zero` with coefficient ring `R=O`, coordinate target `ι=n`, `Φ=id`, and `N=L₀`. Its only lattice premises are `p≠0` and `pE≤L₀`, both available at every stage because `pE≤L≤L₀`. The contrapositive supplies an `O`-linear `Ψ:E→Unit→QuotSpan p` that kills `L₀` but not `v`. Hence `Ψ∈D(L₀)\D(L₁)`, proving (S). No saturation, finite residue field, dual-basis extension, or double-annihilator equality is used.

If `H` is the module of original tests lying over `V` and `M` is their common kernel, then `H≤D(M)`: this is definitional, since every `Ψ∈H` kills every `v∈M`. Thus a composition flag

\[
 L=L_0<L_1<\cdots<L_s=M
\]

does give a strict reversed flag

\[
 H\le D(M)=D(L_s)<\cdots<D(L_0)=D(L).
\]

Consequently `s≤length(D(L)/H)`. This validates the mathematical core of `2026-11-29_DIRECT_FITTING_ANNIHILATOR_FLAG.md` at all intermediate lattices, including both actual Ribet calls. It does **not** by itself elaborate the quotient composition series or the triangle indexing.

## 2. Dynamic resistance recomputation and single selected route

Three sound mathematical routes now reach the same original statement:

| Route | Reused native core | Remaining new Lean surface | Decision |
|---|---|---|---|
| Scalar/Smith (RUN139) | `torsionBy_eq_span_singleton`, Smith bases, exact length additivity | scalar torsion ideal equality plus coordinate/product transports | retain fallback |
| Explicit annihilator flag | exact separation (S), `fittingIdeal.triangle` | quotient composition-series lift, simple DVR quotient generator, indexed flag/triangle transport | retain human explanation |
| Finite-budget strict drop | the original `Order.height_add_one_le`, separation call, uniformizer factorization and one-step Fitting payment | prove the cost is finite, recurse on its natural value, discharge `ENat` casts | **selected for native replay** |

After (S), the flag branch remains mathematically shortest on paper, but its formal resistance is higher than the already prepared finite-budget file. The finite-budget route changes only the induction measure: it replaces `IsNoetherian.induction` on arbitrary `R`-submodules by strong induction on the finite natural number

\[
 k=\operatorname{relLength}(\mathrm{formsMod},V).
\]

The original strict-drop proof supplies `cost(N')+1≤cost(N)`, so recursive calls have `k'<k`; the original `WfDvdMonoid.induction_on_irreducible p` and `fittingIdeal.mul_mem_of_smul_mem` remain unchanged. This is the least-resistance exact original-statement route. Do not formalize all three.

Selected prepared source: `math/2026-11-29_DIRECT_FITTING_FINITE_BUDGET.lean` (existing commit `339115d45791ddd32500aa02b9c38146ec06872d`). Its three declarations are:

1. `cost_finite`: inject forms into their values on the finite coordinate basis, bounding length by `n·length(O/(p))`;
2. `cost_bounded`: strong induction on a supplied natural cost bound, with the literal original strict-drop/uniformizer body;
3. `exists_cost_le_relLength`: instantiate the bound with `relLength.toNat`.

It preserves the original quantification over **all** `Ψ`, every `Ψ∘z∈V` test, the exact `addVal` inequality, and the Fitting inclusion. The two calls in `New/Selmer/RibetFirstOrder.lean` remain separate and their costs still feed the same `h₃` payment.

## 3. Reproducible source/accounting audit

Executed:

```text
python3 measure_run140_fitting_routes.py \
  --repo /workspace/scratch/fd93126e52da/run140_repo \
  --compact-src /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact/src
```

The script removes nested Lean block comments and line comments before counting. It verifies the selected file contains the complete three-declaration route, the literal strict-drop/separation/uniformizer/Fitting anchors, and three `#print axioms` commands; contains no `IsNoetherian.induction`, Smith-normal-form call, or quotient-torsion lemma; and finds exactly two actual Ribet call sites. This is source/accounting evidence, not elaboration.

Actual exit `0`: `selected_physical_lines=163`, `selected_nonblank_lines=151`, `selected_code_lines=107`, `conditional_bridge_code_lines=54`, `fitting_duality_file_code_lines=175`, `actual_ribet_calls=2`, `route=finite-budget strict-drop; alternatives retained as fallback evidence`, `status=PASS source/accounting audit only; Lean not executed`.

## 4. Exact blocker and verification boundary

`lean` and `lake` are unavailable in this environment. Therefore the selected 163-line prepared file remains **unelaborated**. The first native action is not a new proof search: compile this exact file in the retained compact workspace and report the first diagnostic, with special attention to finite coordinate evaluation, `ENat.natCast_toNat` orientation, and inference in the copied uniformizer branch. On success, compare its final theorem type definitionally with `fittingIdeal.exists_cost_le_relLength`, require only `propext`, `Classical.choice`, `Quot.sound`, then replace each actual call separately and perform constructor-inclusive root audit. Integration owns dispatch; no duplicate build was submitted here.

No C1 arithmetic, Selmer, crystalline, odd-Sha, or quantitative Ribet supplier is retired by this selection. RUN139 and the flag proof remain archived fallback evidence, not concurrent implementation branches.

**RESUME HERE:** obtain the first actual Lean diagnostic for `2026-11-29_DIRECT_FITTING_FINITE_BUDGET.lean`. Repair only that selected route. If it elaborates, check exact original theorem type and both `RibetFirstOrder` callers before any dependency-retirement claim; otherwise checkpoint the precise failed declaration and premise. Do not formalize the scalar and flag alternatives in parallel.
