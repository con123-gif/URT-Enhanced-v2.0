# RUN165 — literal 19-line local `K` fallback

**Date:** 30 November 2026 (post-deadline continuation)  
**Lane:** MATH translator; manager-assigned positive-net fallback  
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`  
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

`New/Rows/HeckeValueHeight.lean:197–216`, the deferred body of the local `K` statement inside
`heightLe_inv_ratio`, has a literal equivalent with 19 nonblank code lines instead of 20.  The full
theorem decreases from 63 to 62 nonblank code lines.  There are no new declarations, helpers,
imports, hypotheses, universe changes, receiver edits, or proof dependencies.

The candidate changes only this whitespace boundary:

```diff
-    (by simp [b, AuxPair.b, ← hψ, c₁, c₃, twist_one_spec, div_div, mul_assoc])).imp fun Ξ ⟨E, T⟩ ↦
-    ⟨T, ?_⟩
+    (by simp [b, AuxPair.b, ← hψ, c₁, c₃, twist_one_spec, div_div, mul_assoc])).imp fun Ξ ⟨E, T⟩ ↦ ⟨T, ?_⟩
```

The ordered non-whitespace character stream is identical before and after the change.  The merged
line is 106 characters.  Therefore this is the same Lean term, not a reformulation: the same
`ψ₃, ψ₁`, `hψ`, nonzero `t0`, test form `Ξ`, testedness witness `T`, exact `N²` expression, and all
three inequalities remain at the same source locations and in the same elaboration context.

Artifact:
`math/RUN165_HECKE_VALUE_K_19_LINE_FALLBACK.patch`.

## Authenticated evidence and scope

- Pinned `New/Rows/HeckeValueHeight.lean`: blob
  `f61d2e3c521863d4f814e3338e37c4e2c2fd1f84`, SHA-256
  `9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b`.
- Accepted RUN164 mathematical audit: blob
  `d33cbee9cbea51cfc501f99ecebbca9b666c2b51`, SHA-256
  `3de17bd9ed09a6d41062668d9eca1769056bcba803a1d3f1a55f0b8b6f798fd0`.
- Current manager-board blob read before selection:
  `ab28c0fdbe643232e1635ff1853e01716bbc14b3` (20:12 GMT cycle).

RUN164 already preserves the exact mathematical intermediate statements:

\[
\frac{N^2\langle\Xi,\operatorname{trivialLift}_{H}(\vartheta)\rangle}
     {q_2.\operatorname{ratio}(\vartheta)}
=A_3(\psi_3)A_1(\psi_1)A_2(1)\kappa_0^{12}F_\alpha R_\psi,
\]

and the three p-adic inequalities supplying respectively the jet lower bound, twisted class average,
and common-factor bound for `V`.  This candidate neither changes nor reclaims any of that
mathematics; it only removes one physical source line from its existing proof term.

## Exact cost and downstream contract

| Item | Original | Candidate | Delta |
|---|---:|---:|---:|
| Local `K` deferred body | 20 | 19 | −1 |
| Complete `heightLe_inv_ratio` declaration/body | 63 | 62 | −1 |
| New helper declarations | 0 | 0 | 0 |
| Import changes | 0 | 0 | 0 |
| Caller changes | 0 | 0 | 0 |
| Net compact-source lines | 63 | 62 | **−1** |

The theorem statement remains definitionally identical.  Consequently the immediate assembly at
`HeckeValueHeight.lean:175–191`, `heightLe_inv_heckeValueProd_div` at 223–237, and the later
lift-volume receiver require no edit.  The full original dependency graph is retained; a one-line
format compression does not retire a theorem or module.

## Adaptive branch decision and failed alternatives

The assigned state had three local branches:

1. rename/destructure the test-form pair more tersely;
2. combine one of the multi-line `obtain` statements;
3. join the final `refine … .imp` constructor across its whitespace boundary.

Branches 1 and 2 change tokens or increase line length without improving dependency reuse.  Branch
3 has zero mathematical resistance: after the join, the token stream is byte-for-byte identical
once whitespace is normalized, and the exact RUN164 state propagates unchanged.  No backtracking
or helper is required.

A more aggressive claim that `T`, `hψ`, `t0`, or any of the three inequalities can be removed was
rejected.  RUN164 shows each is live: `T` is the returned testedness clause; `hψ` aligns the class
character with the chosen factor pair; `t0` licenses `field_simp`; and the three inequalities have
different directions and suppliers.

## Executed verification

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run165_hecke_value_k_19_line.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run165_hecke_value_k_19_line.py
```

The verifier authenticates the pinned source and RUN164, checks that the patch applies cleanly
against the pinned Git index,
reconstructs the candidate in memory, proves exact normalized-whitespace identity, counts the
20→19 body and 63→62 full theorem changes, and verifies all required anchors remain once.  Because
the proof term's token stream is unchanged, this is
stronger than a new uncompiled paraphrase, but no native Lean executable was invoked and no Lean
`PASS` is claimed.  Actual stdout was `RUN165 PASS`: 2 authenticated files, clean index-backed
patch application, identical normalized token stream, 6 required local anchors, body 20→19, full
theorem 63→62, and zero helper/import/caller cost.  No Lean build was run.

The first patch check without `--cached` failed because this sparse checkout does not materialize
`New/Rows/HeckeValueHeight.lean` in the working tree.  No source file was changed.  Re-running the
same non-mutating check against the authenticated Git index succeeds; the verifier records that
reproducible route.

An initial anchor check also searched the whole file and correctly found other `ring_nf; rfl`
occurrences unrelated to `K`.  It was narrowed to the exact 19-line body; no mathematical or patch
content changed.

**Dispatch status:** fallback only.  Per the 20:12 manager board, integration must consider this
candidate only if the primary URT assembly replacement fails; this lane did not dispatch a competing
build or modify the accepted native source.

**RESUME HERE:** if the URT 22→≤21 assembly candidate fails, integration may apply
`RUN165_HECKE_VALUE_K_19_LINE_FALLBACK.patch` to the pinned compact source and run the existing
type/axiom/root guards.  If the URT primary succeeds, retain this as an archived fallback and do not
dispatch it.  The next MATH run must take a different manager-ledger obligation.

