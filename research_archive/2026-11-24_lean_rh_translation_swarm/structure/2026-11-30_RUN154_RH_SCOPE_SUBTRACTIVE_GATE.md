# RUN154 — Original RH import closure and scoped subtractive candidate

30 November 2026. Manager 12:12 board assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 42380ca8f0a600ee380a038363819fefc16078f7, ledger 0d0c6f6efaaea84b5cd3ccd7a1081a931d9647a8, spine 52196933001c18c01653a08e90dac10ea0a9d020. No workflow edits, no build dispatch or upstream mutation.

## Actual adaptive search

1. Direct pinned recursive Git tree returned nontruncated, 794 Lean files under grh-compact/src. Compared all 794 path/blob identities to the corrected RUN133 manifest blob 75c4b94af930e2cedac5d1d67565c74d0e898b47: 794/794 match both original and restored candidate. Direct corrected selection result 53b4688ca4d34dc4f3db8858b2d6437b187952 confirms full census 112827 physical / 95030 nonblank / 76149 code, no accepted cut. A connector-only full-source walk hit the tool-call cap; no claim of independently rereading all contents today.
2. Reuse existing exact full-source computation [RUN136](https://github.com/con123-gif/URT-Enhanced-v2.0/commit/beeac79b38adec4cb9c865ae85ddbefaece5f0a2), script blob 74cf6c14eae83938d5ecdcad3313a402cfa271bf: all 794 source blobs authenticated there, 1400 original header edges, closure of Main contains all 794 modules. No whole-module subtraction. This run checks the pinned tree/manifest correspondence, not a rerun of that traversal. No duplicate archive scan. Native baseline RUN109 46167991747 jobs 141049757839/141049807770/141054376890 directly checked completed/success.
3. Recompute resistance after the full-module route fails: direct source Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997, New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65, Statements.lean 1cd1bce93344065936b2b392b23306254e0785ef, lakefile.toml 171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611. Main imports New.Main; New.Main imports Statements, New.Data.DataExist, New.Endgame.LongForms. The selected RH theorem literally uses New.zeta_zeros_on_line New.grh. Prior wrapper-only projection drops the four extra exports but not that GRH half-plane machinery. Backtrack from deleting LongForms or specializing New.grh without a new complete proof.
4. Next minimal actual block is New.zeros_on_line (New/Main.lean lines 192–197), the GRH functional-equation *output* adapter, not New.grh (the GRH half-plane *input*). Original Main has one explicit reference to it in LFunction_eq_zero_re, and LFunction_eq_zero_re_of_isPrimitive uses that wrapper. Both are outside the chosen RH-only public scope. New.Main has exactly one exact-token occurrence, its own declaration. The following New.zeta_zeros_on_line proof directly uses h 1 1 s, h 1 1 (1-s), riemannZeta_zero, completedRiemannZeta_one_sub and Gammaℝ; it has no explicit call to New.zeros_on_line. Because the complete prior import closure from Main is the full source and Lean import graphs are acyclic, no other upstream module can import New.Main except Main (any other module is downstream in the import traversal of New.Main, yielding a cycle if it imports back). The removed declaration has no explicit registration attribute. Elaboration risk remains: grind environment, exported names, theorem/type equality and native build must be checked. This is a conservative scope subtraction candidate, not a mathematical gap closure.

## Exact staged recipe (not executed in native Lean)

Use immutable original source, identical RH-only Main comparator on both trees: retain first theorem `theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh` and preceding import/credit. Remove subsequent four public wrappers on BOTH sides. In candidate only delete exactly this original block from New/Main.lean, including following blank line:

```lean
/-- Assume h: no Dirichlet L-function vanishes in Re s > 1/2 (the pole at s = 1 excepted). Then GRH
holds: for χ of any modulus, every zero of L(s, χ) with 0 < Re s < 1 has Re s = 1/2. -/
lemma New.zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : DirichletLZerosOnLine :=
  fun N _ ↦ by grind [h N, Complex.one_re, Complex.sub_re, → LFunction_one_sub_eq_zero,
  Complex.ext_iff, DirichletCharacter.gammaFactor, Complex.Gammaℝ_ne_zero_of_re_pos]
```

Preserve Statements, all other modules, New.grh, New.zeta_zeros_on_line and their original hypotheses. Do not remove definitions of GRH output propositions without independent whole-context evidence. Use narrow Main target, not broad default Lib/New globs; integration owns actual build/replay plan and guards. Original public five-root package retained.

Actual current-run lexical counter (audit convention: nested block comments, line comments, quoted strings and escapes; physical/no terminal phantom line, nonblank, code): original Main 13/8/7, RH-only Main 4/3/2, New/Main original 204/178/64, candidate 198/173/61. Both actual source texts fetched at pin. Removed four wrappers 9/5/5 (shared scope normalization, NOT candidate gain); candidate block 6/5/3. Both candidate and projected root checked for exact token zeros_on_line absence, while zeta_zeros_on_line remains. Counts below combine direct local-file differences with authenticated earlier full-tree counts; no staged full-tree execution yet.

| Scope | Files | Physical | Nonblank | Code |
|---|---:|---:|---:|---:|
| Original five-root published pinned corpus | 794 | 112827 | 95030 | 76149 |
| Matched original RH-only projection | 794 | 112818 | 95025 | 76144 |
| RH-only projection + proposed output-adapter deletion | 794 | 112812 | 95020 | 76141 |

Three code lines candidate subtraction vs identical RH-only comparator. No native reduction accepted. No source retirement, proof closure, or general O(N) search claim. This is a genuine source-scope candidate but deliberately not counted as deep mathematical simplification or an answer to the ten-page goal. Do not count the five wrapper lines as savings. No speculative variant file added.

**RESUME HERE:** manager/integration review this exact three-line RH-only output-adapter candidate as a narrow comparator sanity check; if worthwhile, stage in existing isolated tree and only accept after clean original RH theorem replay, original statement/universe/axiom audit, constructor-inclusive terminal graph and same-scope recount. If not worthwhile, reject it explicitly and pursue a shared deep supplier in-place; do not repeat module census or dispatch a duplicate cold build. HANDOFF manager/integration/kernel.
