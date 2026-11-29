# RUN133 subtractive source — all seven deletions rejected; exact lexer fault
29 November 2026, integration lane. Compact upstream pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; Lean 4.35.0. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission/board, live spine/ledger and five lightning checkpoints inspected. This is a replay diagnosis, not new RH mathematics.

## Actual receipt and quantitative scope

Run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46298252918 ; directly fetched persisted status blob 4cf9f7c2856facda2ec6a256b2f0be3d29f29664, UTC 19:49:03, ERROR rc1, queue c8c56fb8fbf7413cacc69dc09dd8337254cd1044. Orchestrator pick/run/record jobs all report success but the mathematical build did not. Direct results blob 2ef020bd216757b5a82652a2c6602e1b82a32cc2: original five-root comparator 794 files, 112827 physical / 95030 nonblank / 76149 code lines. Candidate 794, 112813 / 95016 / 76135, seven declarations removed, 14 code lines proposed. Build failed rc1 after 2853.41 s, before five axiom probes or graph export. verified_net_reduction=false. Failed candidate ZIP SHA256 97723e79f7b63e5a094529badb3e01650a06f5c887d6fe1ff5c313a6fa3bc5db. Patch blob ca565f09b2b0bedde07e12ea2a0d0dbb63b5acfb; removal inventory 7a234068305e0b975808ab166277c410f51371b1; actual build log a1a3dc09406d69b22e8d6fd9b7fe57de9bd2bc05. All remain archived. This is not a standalone RH-only RUN132 comparator.

## Exact cause and shared live dependency propagation

RUN133_SUBTRACTIVE_SOURCE.py (blob 1823f39ccfdea4041bc9cca288c91b785e773d13) has DECL = re.compile(r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)\b") and TOKEN = re.compile(r"[\w']+", re.UNICODE). Python regex word boundaries do not treat apostrophe as a word character. In a declaration ending with an apostrophe followed by a space, the greedy capture backtracks before the final apostrophe to satisfy \b. Thus DECL returns the unprimed prefix, but TOKEN counts the actual primed spelling. Every one of the seven reported deletions is such a mismatch. The script deleted the actual entire primed declaration, not the unprimed leaf that it counted. Correcting only the lexical gate does not prove soundness of any deletion.

Directly fetched pinned Base.lean blob 199505527b91a7cecd60af3235a9c6c6bca19947 and all ten failing consumer files. Each removed declaration has an actual explicit use (some in attributes); native diagnostics independently confirm all seven. Source paths below relative to grh-compact/src.

| Deleted name (Base line) | Actual caller, line(s) |
|---|---|
| det_kronecker' (132) | Lib/Weil/DualPair/Kronecker.lean:10 (scoped simp attribute); Lib/DiscreteSeries/Haar/SkewCoordinates.lean:17 |
| det_succ_row' (143) | Lib/GLn/SchurModule/Bordering.lean:104,113 |
| det_succ_column' (145) | Lib/Cohomology/Hodge/GrothendieckSymbol.lean:42 |
| det_succ_row_zero' (147) | Lib/Shimura/ThetaModuli/CutOutIdeals.lean:103; New/RealPlace/Size.lean:87 |
| det_succ_column_zero' (149) | New/TwistedHecke/InterlacingCone.lean:35; Lib/CM/Sigma/SigmaFunction.lean:53 |
| adjugate_fin_succ_eq_det_submatrix' (151) | Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:53 |
| det_vandermonde_ne_zero_iff' (153) | Lib/General/Combinatorics/Average.lean:19 (first build failure) |

The actual caller paths share the same edited Base module. Restore all seven in the next staged candidate; no part of the 14-line saving survives this audit. No statement or mathematical premise changes. The Kronecker attribute also explains why some later simplification failures cannot be treated as separate independent mathematical gaps.

## Minimal proposed correction and executed Python boundary regression

Use a positive delimiter lookahead, not a word boundary; preserve the existing empty-leaf rejection and conservative treatment of unsupported identifiers. This is an exact single-line candidate change to the existing driver, not a new proof framework. The following reproduction was executed locally under Python with all 19 controls passing. The names and caller occurrences are from the pinned source reads above; short declaration fixtures isolate the regex rather than claiming native Lean proofs.

```python
import re
from collections import Counter
OLD = re.compile(r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)\b")
NEW = re.compile(r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)(?=[\s({:\[])")
TOKEN = re.compile(r"[\w']+", re.UNICODE)
NAMES = ["det_kronecker", "det_succ_row", "det_succ_column",
         "det_succ_row_zero", "det_succ_column_zero",
         "adjugate_fin_succ_eq_det_submatrix", "det_vandermonde_ne_zero_iff"]
DECLS = [f"lemma {n}' : True := by trivial" for n in NAMES]
CALLS = ["det_kronecker'", "det_succ_row'", "det_succ_row'",
         "det_succ_column'", "det_succ_row_zero'", "det_succ_row_zero'",
         "det_succ_column_zero'", "det_succ_column_zero'",
         "adjugate_fin_succ_eq_det_submatrix'", "det_vandermonde_ne_zero_iff'",
         "det_kronecker'"]
freq = Counter(TOKEN.findall('\n'.join(DECLS + CALLS)))
for line,n in zip(DECLS,NAMES):
    assert OLD.match(line).group(1) == n
    assert NEW.match(line).group(1) == n+"'"
    assert freq[NEW.match(line).group(1)] >= 2
print('7/7 actual failed names: full identifier retained; each has a pinned caller')
for src,want in [
    ("lemma test' : True", "test'"),
    ("theorem A.B.test'' (x : Nat)", "A.B.test''"),
    ("lemma test{α : Type}", "test"),
    ("lemma test[Group G]", "test"),
    ("lemma test_2: True", "test_2"),
    ("lemma test! : True", None), ("lemma test? : True", None),
    ("lemma testα : True", None), ("lemma test.α : True", None),
    ("lemma test′ : True", None), ("lemma «test» : True", None),
    ("lemma test. : True", "test.")]:
    m=NEW.match(src)
    assert (m.group(1) if m else None)==want
print('12/12 boundary controls passed (trailing dot explicitly disallowed by leaf check in original prune)')
```

## Adaptive decision and RESUME HERE

Observed missing names invalidate all seven candidate cuts, so propagate restoration once at the shared Base module; do not repair ten downstream callers or dispatch another cold build for this rejected patch. Retain the accepted RUN109/RUN119/RUN132 endpoints. The corrected selector has not been run over the complete 794-file corpus; local runtime has no Lean or GitHub network access. No new native pass, no net source reduction, no claimed general O(N) proof discovery. Native graph absence alone does not guarantee source elaboration either.

**RESUME HERE (manager/integration):** apply the above one-line selector correction in a separately staged copy and run selection/count only on the exact pinned corpus; require the seven names retained, report the revised candidate before dispatch. Intersect candidates with authenticated same-scope proof and source/elaboration dependency evidence (including attribute and instance uses); if empty, pivot to the already coordinated in-place Fitting route or actual RH-only import closure rather than paying a second cold build. Require the independent fail-closed five-root verifier and its negative controls before accepting any deletion. No duplicate registration made in this run. All A1–C3 human gaps remain OPEN; deadline remains the draft milestone, not an independent RH claim.
