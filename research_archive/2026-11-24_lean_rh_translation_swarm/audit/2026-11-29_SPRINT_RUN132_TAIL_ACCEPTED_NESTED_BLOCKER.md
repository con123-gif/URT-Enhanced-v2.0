# RUN132 formal audit — authenticated tail acceptance; first nested-basis blocker
29 November 2026, audit lane. AGREE local tail acceptance, PARTIAL overall. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager 5c0a3d04df12b6f5857909f1339edf286ffc2c9c, spine 5951c3624c0fd12a950ca5db5f40b48f5ea73086, ledger f3f51831b1ffa0b5f49f6523f71385b82fd50082, five lightning checkpoints, SWARM and AGENTS consulted. Assigned audit of existing ordered branch, no duplicate native build.

## Actual artifact and reproducible acceptance
Run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46265323836 (all three outer jobs completed success). Persisted state compute/rh-compact-run132-tail-branch-repair-20261129/status.json blob 9ef907f1ecb2b997ca14275d37ce5ee9495096e8, error/rc1, 894.62 seconds, 13:17:51 GMT; whole run is NOT accepted. Downloaded actual artifact 15311857975, 19874103 bytes; SHA256 99712c65b77c2e4d6ea32a9ef1e750c419fec451160e15b0d2ff46603f488837 matches Actions digest. Independently opened ZIP rather than relying on outer job labels. Inner paths relative to job/outputs/run92/. JSON run92_squared_star_results.json SHA256 7e53da8d32f689ee789d7c42b5f529d31daa873fb9355c6249d946646f5992bd matches status artifact-only manifest. 39/40 recorded steps exit zero, 38 have both guard and axiom acceptance (the other successful step is restore_original).
- URTActualTailBudget source blob 170cec6d178df28ea8c64ecae02c5794b8e3ab88, SHA256 fc8de9933eb11dd2bf81dcdaadb978c6231b49488e2a49ff9c225dc7a07e8ed9. Reversed the exact unique two-line patch; reconstructed Git blob 85a3d5bdd64a9a5294461c5581a0abe8c6e1a190, the prior failed staged source. Full theorem header and downstream consumers byte-identical. Explicitly consumes if_neg hs then if_pos hn before cast normalization; no added assumption of global level/nonsplit disjointness.
- URTActualTailBudget.log blob 288352845f231c0bbb3a27d06115bffc4e9e8282; rc0, 11.94s, guard_observed and axiom_audit_ok both true, all three exact names with propext, Classical.choice, Quot.sound: Data.urt_prime_J_le_x_allowedLoss, Data.urt_prime_J_weighted_budget, Data.urt_integral_selected_tail_budget. Actual .olean 606280 bytes SHA256 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e matches compiler JSON and status manifest. This is more than a source-loaded marker. No local extraction of actual proof-value edges; kernel RUN102 direct-value role postcheck remains outstanding; do not equate source calls with proof-value membership.
- Manuscript delta: in live spine §2, mark weighted finite-set exponent budget AND actual selected-tail index theorem as locally native accepted: for fixed D, sum_{p in U} J_p log p <= x B, and IndexLe(z,k x B) for the same q, its exact prime valuation identity, integral columns phi and z_i=q P_{s_i}(phi_i). Preserve these premises and primitive A1–C3 human gaps; this does not yet assert existence of a simultaneous family, its rank, or terminal proof.

## Next actual blocker, not a new variant
URTNestedHybridFamily source blob d0efb13078a11f5c35c8b628ef73f6fbde023416, log blob caf90d3fb6ba9178bb7289fadffd921a9ef1acc9 (SHA256 6c182851c8e12267e4d36c88c872d2b60ca0dd0c12c0cec8686ac7943dc41163). Actual rc1 after 12.94 s; no .olean. All three probes contain sorryAx and guard errors; no nested or terminal acceptance. First three diagnostics of urt_nested_short_basis: line 33:62 coercion of W-subtype independent family not simplified to y; line 42:57 W.subtype.injective is nonexistent and map injection leaves RingHomSurjective (RingHom.id ℂ); line 44:74 the basis-extension supplier is universe-zero, while V : Type* is universe-polymorphic. These are exact compilation errors, not refutations of the rank inequality.
Pinned upstream New/Heights/OneDeterminant.lean blob 329f004f845b9e2becc896419c8594e82dfef0a6: surrounding variable {Θ V W S : Type} confirms third diagnostic (not guesswork). Existing exists_extend_basis_of_span_eq_top proves extension by choosing independent quotient images of S using exists_fun_fin_finrank_span_eq, choosing their preimages z, then (linearIndependent_span i).sumElim_of_quotient and finrank_quotient_add_finrank. Preserve mathematical hypotheses and prefer reuse of this exact quotient argument rather than a new global rank theorem. In actual nested basis body first make the coerced family equality explicit, replace nonexistent .injective with explicit Subtype.val_injective, discharge map-injectivity instance explicitly (or prove span by submodule span induction). For universe mismatch either replay that same six-line quotient argument universe-polymorphically in the existing body, or only specialize the internal helper to Type after actual callers' universe compatibility is checked; do not silently narrow a public theorem or claim a successful patch. These are candidate tactics, not locally elaborated. Human argument: take basis y from Y, work in W=span Z, lift y into W; extend by representatives from Z of a basis of W/span(y), then inclusion W→V preserves independence. The quotient dimension gives k=dim W−dim span Y and same prefix, no second q. Recompute resistance: weighted tail now accepted, stop obsolete budget/branch search; repair existing nested lemma at these three exact errors and then actual rank callers, not a separate new family. No retirement.

## Executed independent checks (21/21)
Python stdlib, downloaded authenticated archive, no Lean available locally. Reproduction core (paths/expected digests above):
```python
import hashlib,json,re,zipfile
z=zipfile.ZipFile("github-actions-artifact-15311857975.zip")
P="job/outputs/run92/"
read=lambda s:z.read(P+s)
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
j=read("run92_squared_star_results.json"); r=json.loads(j); s=r["steps"]
t=s["URTActualTailBudget"]; n=s["URTNestedHybridFamily"]
a=read("URTActualTailBudget/URTActualTailBudget.lean")
obj=read("URTActualTailBudget/URTActualTailBudget.olean")
log=read("URTActualTailBudget.log").decode()
nl=read("URTNestedHybridFamily.log").decode()
old=b"      simpa [Data.urt_prime_J, Data.allowedLoss, hs, hn, Nat.cast_mul, Nat.cast_add] using hj"
new=b"      simp only [Data.urt_prime_J, Data.allowedLoss, if_neg hs, if_pos hn]\n      simpa using hj"
prev=a.replace(new,old,1)
assert a.count(new)==1 and old not in a and git(prev)=="85a3d5bdd64a9a5294461c5581a0abe8c6e1a190"
assert a.split(b" := by\n  classical")[0]==prev.split(b" := by\n  classical")[0]
assert a.split(b"lemma Data.urt_prime_J_weighted_budget")[1]==prev.split(b"lemma Data.urt_prime_J_weighted_budget")[1]
assert sha(obj)==t["object_sha256"]=="96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e"
names=["Data.urt_prime_J_le_x_allowedLoss","Data.urt_prime_J_weighted_budget","Data.urt_integral_selected_tail_budget"]
std={"propext","Classical.choice","Quot.sound"}
assert t["returncode"]==0 and t["guard_observed"] and t["axiom_audit_ok"]
assert set(t["axioms"])==set(names) and all(set(t["axioms"][k])==std for k in names)
assert log.splitlines().count("RUN132_TAIL_SOURCE_LOADED")==1 and not re.search(r":\d+:\d+: error",log)
assert all(log.count("'"+k+"' depends on axioms: [propext, Classical.choice, Quot.sound]")==1 for k in names)
assert len(s)==40 and sum(v["returncode"]==0 for v in s.values())==39
assert sum(v["returncode"]==0 and v.get("axiom_audit_ok") is True and v.get("guard_observed") is True for v in s.values())==38
assert list(s)[-1]=="URTNestedHybridFamily" and n["returncode"]==1 and r["failure"]=="first failed phase: URTNestedHybridFamily"
assert P+"URTNestedHybridFamily/URTNestedHybridFamily.olean" not in z.namelist()
assert all(re.search("'"+re.escape(k)+"' depends on axioms: \\[.*sorryAx",nl) for k in ["urt_nested_short_basis","Data.urt_hybrid_family_of_sets","Data.urt_hybrid_star_of_sets"])
assert not any(r[k] for k in ["full_RH_replay","human_assembly_verified","all_requested_checks_ok"])
```
The executed full audit additionally compared archive, compiler JSON, source, log digests and pinned source/mathlib identities against exact manifest values; 21 checks all true. This is authenticated native receipt analysis, not a local Lean replay. No rh_scan/prune/reduce/auto/frontier execution here; no O(N) general discovery claim. Retain frozen RUN109 and RUN119 graphs, all 18 terminal masks and original sources.

RESUME HERE / HANDOFF integration, manager, editor: repair the existing URTNestedHybridFamily at the three actual first diagnostics, preferably using pinned quotient proof without changing the statement; replay in the single shared continuation. Keep all three probes and old-family exclusion guards, then check RUN102 value roles and terminal masks before retirement. Verdict PARTIAL.
