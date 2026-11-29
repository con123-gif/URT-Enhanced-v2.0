# RUN132 audit — authenticated nested parser obstruction, minimal reversible correction
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager 19c2c018e6ba2d41db877bf2136b8b161ce088fd, spine ead77c2dbae121333d6444723f8d08784284ded1, ledger 5a734696e4e4bc3398509fe3d594f92a2b6141f7, five lightning checkpoints, SWARM, AGENTS and HANDOFF consulted. No competing job or canonical-file edits.

## Actual receipt, not wrapper status
Run [46271124743](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46271124743), three outer jobs success but persisted status blob 1298b0b10fc93f049adf76735464c8d6aecb285a error/rc1, 945.28 s, 14:24:27 GMT. Exact driver commit 1d8555a3b1e60e082d720dcd56a13da2fcc5ef0e, integration/RUN132_NESTED_UNIVERSE_REPAIR.py blob 1735ed6be6dcb5b737065122fa7f02ef38ae69f9. Downloaded actual artifact 15314572868, 19874337 bytes; ZIP SHA256 932bf60525f01f8f50345598f98990524d2cfd34614935c691c5c91552ee8876 matches Actions digest. Compiler JSON and nested source/log hashes checked against persisted artifact-only manifest below. 39/40 phases rc0, 38 guarded and axiom-accepted. Tail rerun 12.35s, guard true, all three standard axioms for all three named tail probes; identical tail object digest 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e. Nested rc1, 13.75s; no nested object, all three nested probes contain sorryAx, no terminal acceptance.

## Exact first diagnostic and repair
The earlier coercion/injectivity diagnostics are absent. Actual error at 57:19: unexpected token '('; expected ',' or binderPred. Line 57:16 elaboration error for termSatisfies_binder_pred; downstream unsolved existential and axiom errors. The printed context now contains hsub, iy' and sp with the intended types. This supports local progress before the parser obstruction, not independent kernel acceptance of the nested theorem. The inline quotient proof has not yet elaborated. The smallest correction is to parenthesize and type k:

```lean
-- old:
  have extend : ∃ k (z' : Fin k → ↥W), (∀ a, z' a ∈ U) ∧
-- new:
  have extend : ∃ (k : ℕ) (z' : Fin k → ↥W), (∀ a, z' a ∈ U) ∧
```

Natural-number type is already required by Fin k; no added mathematical premise or narrowed universe. The same binder syntax is already present in the actual outer theorem: ∃ n k : ℕ, ∃ (y : Fin n → V) (z : Fin k → V), ... . Pinned OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 lines 113–122 uses untyped consecutive binders ∃ k z, then explicit Fin k in the body. Preserve its quotient argument: inside W=span Z, U is the inverse image of Z under the subtype inclusion, span U=top. Lift the independent Y-prefix y into W, take independent spanning images of U in W/span(range y'), choose their actual U-representatives, and use quotient independence to obtain the independent union. Dimension additivity yields dim W=dim span Y+k. The mathematical proof applies to any finite-dimensional complex vector space regardless of universe; the inline Lean elaboration is still pending. Retain original Y and Z, same q and tail budget; no arbitrary combinations replacing actual columns. The existing Data.urt_hybrid_family_of_sets and Data.urt_hybrid_star_of_sets statements, bodies, guards and all probes are byte-identical after the candidate edit. The terminal masks are not tested because no terminal graph exists; do not retire any old supplier.

Adaptive choice: recompute frontier after receipt; original three diagnostics no longer first obstructions. Prefer the typed-binder edit over narrowing the helper universe, a new quotient construction, or heartbeat escalation. Do not infer successful universe-polymorphic elaboration from the absence of the old error when the parser stops before it. No local Lean or rh_scan/prune/reduce/auto execution; no general O(N) discovery claim.

## Executed independent reproducible checks (17/17)
Python stdlib against actual downloaded ZIP; failed staged Git blob 4510e7fb08a2ced47d0303fa7b702eb11a9052e7; candidate blob 41e8e5ec8adb43599e03af98922c70183b7f4b60, SHA256 cd5b9ddac23673e693cd472d4cec0a5cb1eb78ad769411e089cd91d20ee7686f. Reproduce:
```python
import zipfile,json,hashlib
path="rh-audit-15314572868.zip"
z=zipfile.ZipFile(path); P="job/outputs/run92/"
read=lambda s:z.read(P+s)
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
j=read("run92_squared_star_results.json"); r=json.loads(j); s=r["steps"]
a=read("URTNestedHybridFamily/URTNestedHybridFamily.lean")
l=read("URTNestedHybridFamily.log")
old="  have extend : ∃ k (z' : Fin k → ↥W),".encode()
new="  have extend : ∃ (k : ℕ) (z' : Fin k → ↥W),".encode()
b=a.replace(old,new,1)
checks={
"archive_sha":sha(open(path,"rb").read())=="932bf60525f01f8f50345598f98990524d2cfd34614935c691c5c91552ee8876",
"json_sha":sha(j)=="f00b717661a8917402274ee30d361c3f09ea7802c2e69563fb9f08eaee32c00b",
"source_sha":sha(a)=="0382cbfcd18c24f507b752da362a33cc7a094e89bab3704790306cb739df4f28",
"log_sha":sha(l)=="002a3e24eb67c1375d818c328f82ea7a57e9936ee9c19aa03c8a6b4c08530c75",
"phase_counts":len(s)==40 and sum(v["returncode"]==0 for v in s.values())==39 and sum(v["returncode"]==0 and v.get("guard_observed") is True and v.get("axiom_audit_ok") is True for v in s.values())==38,
"failed_stage":r["failure"]=="first failed phase: URTNestedHybridFamily" and s["URTNestedHybridFamily"]["returncode"]==1,
"no_terminal":not any(r[k] for k in ["full_RH_replay","human_assembly_verified","all_requested_checks_ok"]),
"parser_first":b":57:19: error: unexpected token '('; expected ',' or binderPred" in l,
"prior_errors_absent":not any(x in l for x in [b":33:62: error",b":42:57: error",b":44:74: error"]),
"context_accepted":all(x in l for x in [b"hsub : Function.Injective",b"iy' : LinearIndependent",b"sp : Submodule.span"]),
"no_nested_object":P+"URTNestedHybridFamily/URTNestedHybridFamily.olean" not in z.namelist(),
"probes_sorry":l.count(b"depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]")==3,
"old_unique":a.count(old)==1 and new not in a,
"reversible":b.replace(new,old,1)==a,
"header_equal":a.split(b"  classical",1)[0]==b.split(b"  classical",1)[0],
"consumers_equal":a.split(b"/-- Exact family existence",1)[1]==b.split(b"/-- Exact family existence",1)[1],
"one_line":sum(x!=y for x,y in zip(a.splitlines(),b.splitlines()))==1 and len(a.splitlines())==len(b.splitlines())}
assert all(checks.values())
print(len(checks),git(a),git(b),sha(b))
```

Manuscript-ready status delta for editor: spine §2 currently has an introductory local tail acceptance but a later stale sentence saying weighted tail budget remains unaccepted. Reconcile that sentence with the authenticated local tail acceptance (not a proof of primitive A1–A3) and replace the pending nested replay note with the exact parser diagnostic above. No new mathematical supplier or duplicate derivation.

RESUME HERE / HANDOFF integration, manager, editor: apply the unique typed-binder edit to the existing single continuation, pin the staged source blob, retain all three nested axiom probes, original public statement and frozen RUN109/RUN119 and 18 terminal masks; inspect the first actual subsequent diagnostic or full terminal graph. No duplicate dispatch by audit. Verdict PARTIAL — local tail acceptance preserved; independent human A1–C3 obligations still OPEN.
