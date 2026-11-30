# RUN128 — literal original-root export gate, 30 November 2026

**Status: executed source/interface audit; native original-root graph still OPEN.**
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read current mission, the 29 Nov sprint directive at 6369213f, five URT checkpoints,
live spine/ledger and manager 13:13 board. Follow exact kernel-lane assignment.
RUN127 module census and original Main source reused; no repeat archived graph scan.
RUN132 46292558378 job IDs 141439225567, 141439291679, 141446926342 directly
rechecked completed/success. No local lean/lake on PATH; no new dispatch.

## 1. Existing exporter, exact root change (no substitute theorem)

Integration's newly prepared `integration/2026-11-30_LITERAL_MAIN_CACHE_EXPORT.py`
(blob 1866c8cf98f6ec47b41580565e03e613451bcbb7) chooses the correct existing
`integration/prepare_native_graph_exporter.py` (b1bf1ec341d714f8a1ee15fc662e6d05d829ec61).
Reuse the authenticated executable restored from RUN94 at
`art/c2_value_family/earlier/native_exporter/native_graph`; validate source,
compile/link receipts, core equivalence, executable hash and permissions via the
existing functions. The exact invocation inside that runner, after source/cache
authentication, entry invalidation, fresh compilation and original-statement guard:

    native_graph LEAN_SYSROOT Main literal_main_union.jsonl riemannHypothesis New.grh

LEAN_SYSROOT is the pinned lean-bin parent; use normalized fresh LEAN_PATH.
The executable loads module Main with trustLevel 0, private bodies, no extension
initializers, requires theorem-kind roots, and runs Lean.collectAxioms. Do not
import alternate overlay modules. Original Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997
literally defines riemannHypothesis := New.zeta_zeros_on_line New.grh;
New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65 has both New.grh and adapter
and explicitly imports LongForms. Full source guard in integration uses original
types, empty level parameter lists, original two value references, and #print axioms.
Use existing RUN26_COMPACT_GRAPH.py audit_union with ROOTS = ["riemannHypothesis","New.grh"].
No change to six-root RUN132 archives.

## 2. Exact actionable cache handoff defect

The prepared integration driver sets RUN102_EXTENSION_ZIP in a copied `env` dict
for subprocesses. But it calls extension.restore_extended(art,out) directly in
the current Python process. RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR.py
(039ef70cffe77b765dad2aa16d82de5d2d82b3be) reads
`supplied = os.environ.get("RUN102_EXTENSION_ZIP")`, not the subprocess dict.
Therefore the required --extension-zip argument is not necessarily the actual input:
absent inherited setting, the helper attempts a redundant network download;
a stale inherited setting selects a different file (existing SHA guard remains).
Do not waive digest checks. Before manager-approved execution apply this unique
in-place replacement in a staged copy of integration's driver:

OLD:
```python
            tar = extension.restore_extended(art,out)
```

NEW:
```python
            supplied_key = "RUN102_EXTENSION_ZIP"
            prior_supplied = os.environ.get(supplied_key)
            os.environ[supplied_key] = str(a.extension_zip.resolve())
            try:
                tar = extension.restore_extended(art,out)
            finally:
                if prior_supplied is None:
                    os.environ.pop(supplied_key, None)
                else:
                    os.environ[supplied_key] = prior_supplied
```

This preserves the existing authentication and all proof hypotheses. Alternatively
integration can pass the explicit path through an authenticated helper parameter.
The scoped environment repair is prepared, not yet run in native workspace;
the exact source substitution was executed in JS, reversible, with missing,
duplicate and already-applied anchors rejected. No peer file modified.

## 3. Constructor-inclusive projection: distinguish RUN127 census from full audit

RUN26_COMPACT_GRAPH.py (775182e659d05a0b179813cc3063725df59e17bb) deps(row)
uses 11 ordinary role fields plus rule constructor and rule constants,
projections and literals. RUN127_MODULE_CENSUS.py
(a590c4a193701bc297ebc08902362eca980d03f6) reports 10 named incidence columns:
type/value constants, constructors, group, mutual_block, quotient_package,
parent, type/value projections, rules. It does NOT separately count
type_literals and value_literals. Those two fields must be retained in the
original-root closure comparison. This is a census reporting limitation,
not evidence of an omitted edge in the archived native graph: RUN26 deps and
independent verify_graph_v2.mjs (2e431301970196a6b786d004fb16a4320a25fe8e)
explicitly include both plus rule literal dependencies. The native exporter
independently compares .const union .proj against pinned Lean getUsedConstants.
No actual archived literal role counts newly measured here.

Independent verifier requires complete reachable projection, no missing or hidden
bodies, exact collector axiom agreement, no sorryAx, unusual/structural-only axioms,
unsafe or partial nodes. Integration also requires EXACT standard three, not a
subset. Retain structured Name IDs, do not use dotted displays for equality.

Additional free post-audit invariant: with root order [riemannHypothesis, New.grh],
the literal proof body directly references New.grh. By transitive reachability
closure under the SAME edge relation, Reach(New.grh) is a subset of
Reach(riemannHypothesis). Thus mask 2 cannot occur; the only nonzero masks are
1 and 3. Require histogram[3] = count(New.grh), histogram[1]+histogram[3] =
count(riemannHypothesis) = union count. Check this from existing union_summary.json
(no extra full scan), alongside original body guard and both independent audits.
It is a consistency condition, not a substitute for the native audit.

## 4. Actual bounded checks and adaptive route

31 JS checks executed against directly fetched exact source and synthetic role/mask
fixtures: 8 source/interface checks (role roster, rules, native argv, exact roots
and value guard, independent literal edges, private trust-0 inspection, environment
mismatch); 4 reversible patch/negative anchor checks; 16 synthetic edge checks
(all 15 role endpoints present and each single missing endpoint detected);
3 mask checks (valid subset, reject mask 2, reject inconsistent counts).
The fixtures test projection logic, not the actual original proof or Python
execution. No new Lean, rh_scan, rh_prune or CI; no measured subtraction.

Reproduction: fetch the five blobs above and verifier. Compare the `fields` tuple
inside RUN26 deps with RUN127 `roles` (only type_literals,value_literals absent
from the latter). Extract rule fields from RUN26 (constants,projections,literals)
and constructor. For a synthetic node give each of 11 ordinary fields and four
rule fields a unique structured ID; union has 15 endpoints. Delete each endpoint
in turn from membership and require an omitted endpoint. Apply the unique OLD/NEW
substitution, reverse byte-identically and test missing, duplicate and prepatched
anchors. Histogram controls: {1:4,3:6} with RH=10,GRH=6,union=10 passes;
{1:4,2:1,3:5} with RH=9,GRH=6,union=10 fails; the first histogram with GRH=5 fails.

Adaptive navigation: reject alternate root alias (wrong theorem), whole-module
cuts (RUN127 + original imports), and cold paired rebuild for three lines.
Recompute after integration's existing authenticated-cache recipe: exact
local-cache input binding is now first unpaid mechanical gate, then original
entry replay and two-root export. Do not schedule duplicate native jobs.
No mathematical theorem, source retirement, completion percentage or general
O(N) proof discovery claimed. Independent human assembly and A1–C3 remain open.

**RESUME HERE:** Integration/manager apply the unique local-cache argument repair
before registering one approved cached literal Main export, then check two-root
histogram invariant and full 12-role projection (11 ordinary + rules). If trace
gate blocks, record actual evidence and decide direct mode; preserve RUN132 and
all original sources. Only then select substantial matched source subtraction.
HANDOFF: integration, manager, URT compression, formal audit.
