# RUN106 — authenticated same-q join; direct rank is the remaining native blocker
29 November 2026, 16:08 GMT cycle. PARTIAL, independently executed artifact/guard audit, not a new Lean execution. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; manager e3e9bbd5bd608f14783bed0fc2a764c713641882; live spine cc2c47ba6f3eaf6f28ffbf9051330ce7e6a56a19, ledger 93d8893caf2db0060b130be46702f34240c511c7. Five URT checkpoints, SWARM, HANDOFF, EXPANSION, AGENTS and continuity consulted.

## Actual native evidence, not the stale board
Run 46277799297 (same-q-span-transport), persisted status blob 6b06ec64e0583c07918731f81dbea81b11c69a13, rc1, 734.55s, 15:32:53 UTC. All three outer jobs success, but actual job-result status error. Independently downloaded artifact 15316833383, ZIP SHA256 0efab8c067777e6b27ca256482f8f9732720b6c38216d2029c88446cb928e99b exactly matches GitHub artifact digest. Compiler JSON SHA256 17c91133d2cb2ec25a3214ee9f23695644652393bc2abea318e5d0a0f5e77be9. 41/42 stages exit 0; 40 guarded and axiom-audited. Three module object hashes independently recomputed and matched compiler results; nine axiom probes standard three exactly. 
| stage | seconds | object SHA256 | original guard |
|---|---:|---|---|
| URTActualTailBudget | 8.88 | 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e | RUN132_TAIL_SOURCE_LOADED |
| URTNestedHybridFamily | 9.58 | f11e31e891b2ae80ff5be712d57ae9b5beaf2ff7b55c97489c6c1f14d84ab9e8 | URT_HYBRID_FAMILY_GUARDS_OK |
| URTSameQRankFamilyJunction | 9.23 | e93ef4b3fc0e2f690a41d98eabcdbd594d962ffb73796ab8de0a1bd11a54d0fb | SAME_Q_FAMILY_GUARDS_OK |
Actual same-q source SHA256 e86e27c333a23b69b7fc8eb1aa288d1471c6081d3ee07862847b9bc4b29bd0de, log 42f56de7b39b0220215a4f182572581848f8bcc03aef617469cc01c1eed43e7d. Nested log 75f2a92ad59330a6b18b143d69d941babb4745a52740ea00f75c94c29746026c. Same-q repair accepted, no new normalization or change of mathematical premise.
Rank phase exit 1, 10.33s, log 188574eff3fa1350499b69c76a31822e3ea2d93fc50b7c71270cecef8a193504. First diagnostic line 116:59 IsSpread A application type mismatch; line 126:46 same; line 155:24 invalid unparenthesized section notation; 157:36 mismatch in actual spread witness; later unknown names and HasLogBound.pos at line 216:48. Both rank axiom probes contain sorryAx; no rank object in ZIP, no terminal graph. All three terminal flags false.

## Actual proof-value negative evidence and outstanding positive roles
Inspected exact staged Lean guard bodies and authenticated successful marker logs. The nested guard calls getUsedConstants on each of three theorem VALUES and rejects each of Data.exists_family_covolumeSq_le, Data.enough_forms, Data.short_forms, run91_squared_star_inequality. Hence 12 direct VALUE absences actually verified by native execution, not source-string absence. Same-q guard rejects Data.short_forms in each of three theorem VALUES: three more direct absences actually verified. These 15 negative checks are not mutation controls or transitive graph absences. Tail guard is marker-only (with three genuine axiom probes). No positive direct edge proof can be inferred from any of the three markers. RUN103/RUN104 positive role checks still unmeasured: tail 7 VALUE + 1 TYPE; nested 5 VALUE; family 6 VALUE + 1 TYPE. No positive role waived and no proof retired. Rank imports prohibited until repaired. The 18 prior terminal masks remain mandatory.

## Reproduction (executed Python stdlib)
Download artifact 15316833383, run:
```python
import zipfile, hashlib, json
p="github-actions-artifact-15316833383.zip"
sha=lambda b: hashlib.sha256(b).hexdigest()
assert sha(open(p,"rb").read())=="0efab8c067777e6b27ca256482f8f9732720b6c38216d2029c88446cb928e99b"
z=zipfile.ZipFile(p); base="job/outputs/run92/"
raw=z.read(base+"run92_squared_star_results.json")
assert sha(raw)=="17c91133d2cb2ec25a3214ee9f23695644652393bc2abea318e5d0a0f5e77be9"
d=json.loads(raw); steps=d["steps"]
for m in ("URTActualTailBudget","URTNestedHybridFamily","URTSameQRankFamilyJunction"):
    s=steps[m]; log=z.read(base+m+".log")
    assert sha(z.read(base+m+"/"+m+".olean"))==s["object_sha256"]
    assert s["returncode"]==0 and s["guard_observed"] and s["axiom_audit_ok"]
    assert len(s["axioms"])==3 and all(set(a)=={"propext","Classical.choice","Quot.sound"} for a in s["axioms"].values())
    assert b"sorryAx" not in log
assert sum(s.get("returncode")==0 for s in steps.values())==41
assert sum(s.get("guard_observed") is True and s.get("axiom_audit_ok") is True for s in steps.values())==40
assert steps["URTRun131RankStar"]["returncode"]==1
assert b"sorryAx" in z.read(base+"URTRun131RankStar.log")
assert not any(n.endswith("/URTRun131RankStar.olean") for n in z.namelist())
assert not any(d[k] for k in ("full_RH_replay","human_assembly_verified","all_requested_checks_ok"))
```
Actual sandbox commands command -v lean and command -v lake returned no paths. ZIP has compiled local modules but not the full authenticated Lean/Mathlib/import environment; fresh_path_audit.json records the remote absolute package and toolchain paths. No access to live integration workspace in this lane. No rh_scan/prune/reduce/auto/frontier execution or positive getUsedConstants re-execution claimed. No new native job or protected edits.

## Adaptive decision / RESUME HERE
Tail, nested, and same-q contexts accepted: reuse all; do not reopen normalization, quotient or span proof. Preserve same D, positive/nonzero q and valuation identity, actual generators Y subset Z, all-conjugate shortness, two IndexLe premises and both quantitative rank bounds. First failed rank phase needs integration-owned type/section repair, not a different mathematical supplier. Keep v,d positive, scale and actual spread premise; all primitive human A1–C3 gaps OPEN. Single next action for integration: in its existing authenticated replay environment execute the three already prepared stage probes, via RUN104_SPRINT_NESTED_ROLE_POSTCHECK.py with stages tail, nested, family (unique output paths and existing LEAN_PATH); record direct positive VALUE/TYPE results or first failure; rank/terminal probes only after rank compiles. No separate job. Handoff manager/editor/audit; frozen RUN109 46167991747 and RUN119 46232195227 and exact membership masks remain intact. Linear graph traversal is not O(N) proof discovery.
