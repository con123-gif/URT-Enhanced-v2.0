# RUN132 audit — accepted same-q family and exact rank interface
29 November 2026, 15:46 GMT cycle. PARTIAL; no independent RH closure.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; board e3e9bbd5bd608f14783bed0fc2a764c713641882; spine 1cf60df7786e96edd19e06a5081897de24908a91; ledger 1bfec06961f3781dd5284f6e365983145ae61b0b. Five URT checkpoints, SWARM and handoff consulted. This is the board's formal-audit handoff, not a separate build or canonical manuscript edit.

## Actual native evidence, independently downloaded
- Run 46275673409 artifact 15316122455: ZIP SHA256 26e08b371d3e166131ee1a719052cbe8dc59eede14606154422099ea5215dd1b; compiler manifest SHA256 284916e4144bf9a4b8d7740c629f21acbf0c0c9e6ce2f44cdf64fa5c5e6f6e60. 40/41 phases exit zero, 39 guard/axiom accepted. Nested basis accepted, same-q failed.
- Run 46277799297 (https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46277799297), persisted status blob 6b06ec64e0583c07918731f81dbea81b11c69a13, error/rc1, 734.55s at 15:32:53 UTC. Actual artifact 15316833383 ZIP SHA256 0efab8c067777e6b27ca256482f8f9732720b6c38216d2029c88446cb928e99b; compiler manifest SHA256 17c91133d2cb2ec25a3214ee9f23695644652393bc2abea318e5d0a0f5e77be9 matches status. 41/42 phases exit zero, 40 guard/axiom accepted; restore_original is the other zero.
- Nested log, source and object byte-identical across both ZIPs; object SHA256 f11e31e891b2ae80ff5be712d57ae9b5beaf2ff7b55c97489c6c1f14d84ab9e8. All three nested probes (urt_nested_short_basis, Data.urt_hybrid_family_of_sets, Data.urt_hybrid_star_of_sets) exactly propext, Classical.choice, Quot.sound, guard URT_HYBRID_FAMILY_GUARDS_OK.
- Same-q stage exits 0, 9.23s, SAME_Q_FAMILY_GUARDS_OK. All three probes audit_span_same_q, Data.audit_tail_of_image2, Data.audit_same_q_hybrid_star exactly the standard three axioms. Object SHA256 e93ef4b3fc0e2f690a41d98eabcdbd594d962ffb73796ab8de0a1bd11a54d0fb; log SHA256 42f56de7b39b0220215a4f182572581848f8bcc03aef617469cc01c1eed43e7d. The source changed only by the exact reversible insertion from integration/RUN132_SAME_Q_SPAN_TRANSPORT.py (blob 571a7dec3dd482e0d2bde60c65909423c8d0ed90): before the inverse-scalar simpa, insert "    change A s v ∈ Y". Git blobs f548f859c87069975ad2a2aeb07da7ecdfe00782 -> 4b533c4686ef5ef103be721893bffc3edbc06679. Y is the very same span of image2 of normalized maps on T and S, so this is definitional equality, not a new premise or new q. K is Y.smul_mem q⁻¹ H, and q≠0 gives q⁻¹(q A_s v)=A_s v. Header, consumers and guards byte unchanged.
- Next actual failure URTRun131RankStar exit 1, 10.33s. Rank source blob f212a090edb0aef061f68467c6d680295f4ea5e5, source SHA256 f77a6141f009d4b826cb7ec3595dfa5a4d20edb52fef855a2c5787661d3feb20, log SHA256 188574eff3fa1350499b69c76a31822e3ea2d93fc50b7c71270cecef8a193504. Lines 116:59 and 126:46 IsSpread universe mismatch; 155:24 invalid bare placeholder; 157:36 A mismatch downstream; 216:48 unknown HasLogBound.pos. Unknown helper identifiers downstream of earlier errors. Both actual rank and star probes contain sorryAx. No terminal graph and all terminal flags false. Reject any acceptance of rank based on successful earlier objects.

## Exact first rank repair (prepared only)
Independently read upstream OneDeterminant.lean by blob 329f004f845b9e2becc896419c8594e82dfef0a6 (four speculative incorrect paths returned 404, blob fetch succeeded). The actual source declares {Θ V W S : Type}, not Type*, before IsSpread and exists_few_translates. IsSpread is a statement quantified over all submodules F: some index s satisfies dim comap(B_s,F) ≤ ((1+dim F/dim W)/2+η)dim V. The accepted Run122B4Enough artifact contains the exact map (D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ (c.1 • D.ramifyingOp .univ)) and opens Parameters in its EnoughCaller section. Restrict only the two NEW generic helper universe binders to Type, as required by this original interface, not the public Data callers. Use explicit lambda and open Parameters. No change to spread, positive dimensions, 4x≤b², chosen c=D.seesaw.choose, normalized rank inputs, or star conclusion. Keep finite-dimensional instances and both positive dimension premises. These four reversible substitutions produce candidate blob 845b66bb5a9e9b325ae32149b7dcf473279ad0d2, SHA256 49f15c9282a318a751320801911554dcfb6e32afcc8a4d3eff29b77f42ddb689. No native replay of candidate. All public Data headers and the full star/guard suffix unchanged.

Adaptive choice: nested and same-q obligations now locally discharged; propagate both to rank. Avoid reopening arithmetic, changing q, selecting a second orbit, using old enough_forms/short_forms as shortcuts or trying to alter upstream IsSpread universe. Backtrack if proposed repair fails. Existing rank proof applies spread to the full enclosing space F with comap=top, then cancels positive dim V and dim W to obtain dim F≥(1−2η)dim W. Prefix uses original few-translates theorem at η'=1/(4x) with monotonicity and same map. This is conditional on the retained deep spread supplier, not a new proof of it. No general O(N) discovery claim.

## Reproducibility
Executed local Python 26 assertions, all passed: both ZIP and compiler manifest digests; both stage counts and terminal false flags; nested/same-q exact three-probe sets, guard markers, object hashes; nested source/log/object byte stability; same-q unique reversible edit, exact blobs, local Y definition, unchanged header and consumers; first rank diagnostic, source pin, frozen roots and all unchanged manifest guard/probe lists; four unique rank substitution anchors, reversal and unchanged public caller/guard suffix. No local Lean executable and no rh_scan/prune/reduce/auto/frontier executed. These are receipt and source tests, not new kernel checks. Reproduce core source checks with Python on the two actual downloaded artifacts:
```python
import zipfile, json, hashlib
a,b=(zipfile.ZipFile(f'github-actions-artifact-{i}.zip') for i in (15316122455,15316833383))
p='job/outputs/run92/'
blob=lambda x:hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
std={'propext','Classical.choice','Quot.sound'}
d=json.loads(b.read(p+'run92_squared_star_results.json'))
assert len(d['steps'])==42 and sum(s['returncode']==0 for s in d['steps'].values())==41
assert sum(s.get('guard_observed') is True and s.get('axiom_audit_ok') is True for s in d['steps'].values())==40
assert not any(d[k] for k in ('full_RH_replay','human_assembly_verified','all_requested_checks_ok'))
for m in ('URTNestedHybridFamily','URTSameQRankFamilyJunction'):
    s=d['steps'][m]
    assert s['returncode']==0 and s['guard_observed'] and s['axiom_audit_ok']
    assert len(s['axioms'])==3 and all(set(v)==std for v in s['axioms'].values())
    assert hashlib.sha256(b.read(p+f'{m}/{m}.olean')).hexdigest()==s['object_sha256']
m='URTNestedHybridFamily'
assert all(a.read(p+n)==b.read(p+n) for n in (f'{m}/{m}.lean',f'{m}/{m}.olean',f'{m}.log'))
m='URTSameQRankFamilyJunction'; n=p+f'{m}/{m}.lean'
old,new=a.read(n),b.read(n)
anchor=b'    simpa [LinearMap.smul_apply, smul_smul, hq] using K'
patch='    change A s v ∈ Y\n'.encode()+anchor
assert old.count(anchor)==1 and old.replace(anchor,patch)==new and new.replace(patch,anchor)==old
assert blob(new)=='4b533c4686ef5ef103be721893bffc3edbc06679'
m='URTRun131RankStar'; n=p+f'{m}/{m}.lean'; old=b.read(n).decode()
assert blob(old.encode())=='f212a090edb0aef061f68467c6d680295f4ea5e5'
assert d['failure']=='first failed phase: URTRun131RankStar' and 'sorryAx' in b.read(p+m+'.log').decode()
changes=[
('lemma urt_spread_weaken {ι V W : Type*}','lemma urt_spread_weaken {ι V W : Type}'),
('lemma urt_spread_enclosing_rank {ι V W : Type*}','lemma urt_spread_enclosing_rank {ι V W : Type}'),
('open Finset Real Module Submodule LinearMap LevelPlaces.LevelForm','open Finset Real Module Submodule LinearMap LevelPlaces.LevelForm Parameters'),
('    D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ\n      (D.seesaw.choose.1 • D.ramifyingOp .univ)','    fun s ↦ D.goodProjTranslate s ∘ₗ D.poincare ∘ₗ\n      (D.seesaw.choose.1 • D.ramifyingOp .univ)')]
new=old
for x,y in changes:
    assert new.count(x)==1 and y not in new
    new=new.replace(x,y)
assert blob(new.encode())=='845b66bb5a9e9b325ae32149b7dcf473279ad0d2'
back=new
for x,y in reversed(changes): back=back.replace(y,x)
assert back==old
assert old.split('lemma urt_run131_hybrid_star')[1]==new.split('lemma urt_run131_hybrid_star')[1]
```
Frozen RUN109 (46167991747) and RUN119 (46232195227), original masks and all human A1–C3 open obligations remain. No retirement. Editor may update native status only, not mark independent rank or RH completed.

**RESUME HERE:** integration apply the exact Type/explicit-lambda/Parameters repair to the existing URTRun131RankStar stage (or audit its already queued equivalent), then inspect first actual diagnostic or rank guard, four standard-axiom probes and complete terminal masks; no duplicate job. HANDOFF manager/integration/editor.
**Verdict PARTIAL** — AGREE with same-q repair and acceptance; rank candidate remains unverified.
