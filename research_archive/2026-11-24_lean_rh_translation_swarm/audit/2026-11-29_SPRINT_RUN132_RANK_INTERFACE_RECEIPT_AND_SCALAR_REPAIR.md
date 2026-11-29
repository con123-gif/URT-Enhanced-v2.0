# RUN132 rank interface receipt and scalar repair — PARTIAL
29 November 2026, 16:49 GMT cycle. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission blob 654dbeb5090be12628ea1ae8f0af2b27a638f4a5, manager board 455578652bc292b8ed757f2fcc06e302ca2f85a2, ledger 93d8893caf2db0060b130be46702f34240c511c7, spine current manager-pinned cc2c47ba6f3eaf6f28ffbf9051330ce7e6a56a19. Five URT checkpoints consulted. Formal-audit lane only; no dispatch or canonical edit.

## Independent actual receipt
Run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46281867550, persisted status blob 025024a5c3a6bd39f0055fc94f488ddc5a389043, rc1, 878.65s, 16:19:11 UTC. Artifact 15318609156 independently downloaded; ZIP SHA256 621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3; compiler manifest SHA256 214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3. Three contents API attempts for rank log/source/manifest returned 404; ZIP supplies all. 41/42 steps exit zero, 40 guard/axiom accepted, first failure URTRun131RankStar (12.64s). All terminal flags false. Nested and same-q each retain all three standard-axiom probes, and both object SHA256 digests match previous accepted receipt (f11e31e891b2ae80ff5be712d57ae9b5beaf2ff7b55c97489c6c1f14d84ab9e8 and e93ef4b3fc0e2f690a41d98eabcdbd594d962ffb73796ab8de0a1bd11a54d0fb). Actual rank source blob 845b66bb5a9e9b325ae32149b7dcf473279ad0d2 matches previous four-edit candidate exactly. Rank log SHA256 20c3093063c487c967cc2e0f152764c340820a8740c2a184ed756d29d8ebf937. Previous universe and map-notation failures gone. Actual rank log:
- 192:8 not a positivity goal.
- 216:48 unknown identifier HasLogBound.pos.
- 221:0 unexpected axiom Data.urt_actual_nested_raw_ranks.
Both urt_spread_weaken and urt_spread_enclosing_rank print exactly propext, Classical.choice, Quot.sound; local evidence only, no compiled rank object or guard. The latter two public rank/star probes contain sorryAx. Do not accept the stage or terminal.

## Exact next repair, prepared not native-checked
At the actual public rank caller the remaining inequality is elementary: for b>0 and d>=0, ((1-2/b²)-(1-4/b²))d=2d/b²>=0. Use the native positive row dimension already supplied by D.finrank_rows_ne_zero_run122.pos, which has a confirmed matching use in URTHybridIndexJunction. Explicit coefficient comparison avoids guessing a goal after gcongr and ring_nf. At the star caller the unqualified HasLogBound.pos works within Data.* declarations but not at global scope. Pinned New/Main.lean blob 198ed5bf26aa294898931e0649bc2b88f1389f65 opens Data Parameters (line 25) and uses HasLogBound.pos in the global star_inequality proof (line 130); use local open Data in before the actual global star lemma. Preserve all public headers, exact same q and same selected orbit, all guards, and existing terminal mask requirements. No extra mathematical premise. Both changes are reversible. Proposed candidate blob a599523c3a7d715e8d32e7987d6c246ff137065d SHA256 54336336076ff949dfd949429850cad415590219cdbe78380df8ac7ec74aed4a.

Adaptive navigation: propagate the authenticated nested/same-q objects and two spread helper local axiom reports forward; do not reopen arithmetic, rank universe or second orbit. The first scalar goal has lower resistance than a new rank argument. Namespace fix follows from actual original caller scope, not changing Parameters globally again. Keep old proof paths until complete constructor-inclusive terminal acceptance. No native local Lean/search-engine run, no O(N) general discovery or dependency retirement.

## Reproduction
Executed Python 40 assertions (19 receipt/source assertions, 20 rational inequality cases, 1 negative-dimension control), all passed. Receipt/source tests are not kernel tests. Core reproduction, using actual artifact ZIP:
```python
import zipfile,json,hashlib
from fractions import Fraction as Q
f='github-actions-artifact-15318609156.zip'
z=zipfile.ZipFile(f); p='job/outputs/run92/'
h=lambda x:hashlib.sha256(x).hexdigest()
blob=lambda x:hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
assert h(open(f,'rb').read())=='621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3'
b=z.read(p+'run92_squared_star_results.json'); d=json.loads(b)
assert h(b)=='214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3'
assert len(d['steps'])==42 and sum(s['returncode']==0 for s in d['steps'].values())==41
assert sum(s.get('guard_observed') is True and s.get('axiom_audit_ok') is True for s in d['steps'].values())==40
assert not any(d[k] for k in ('full_RH_replay','human_assembly_verified','all_requested_checks_ok'))
assert d['failure']=='first failed phase: URTRun131RankStar'
std={'propext','Classical.choice','Quot.sound'}
for m,obj in [('URTNestedHybridFamily','f11e31e891b2ae80ff5be712d57ae9b5beaf2ff7b55c97489c6c1f14d84ab9e8'),('URTSameQRankFamilyJunction','e93ef4b3fc0e2f690a41d98eabcdbd594d962ffb73796ab8de0a1bd11a54d0fb')]:
    s=d['steps'][m]
    assert s['returncode']==0 and s['guard_observed'] and s['axiom_audit_ok']
    assert len(s['axioms'])==3 and all(set(v)==std for v in s['axioms'].values())
    assert h(z.read(p+f'{m}/{m}.olean'))==obj==s['object_sha256']
m='URTRun131RankStar'; raw=z.read(p+f'{m}/{m}.lean'); s=raw.decode()
l=z.read(p+m+'.log'); log=l.decode()
assert blob(raw)=='845b66bb5a9e9b325ae32149b7dcf473279ad0d2'
assert h(l)=='20c3093063c487c967cc2e0f152764c340820a8740c2a184ed756d29d8ebf937'
assert '192:8: error: not a positivity goal' in log and '216:48: error(lean.unknownIdentifier)' in log
assert log.count('sorryAx')==2 and 'RUN131_RANK_STAR_GUARDS_OK' not in log
assert p+f'{m}/{m}.olean' not in z.namelist()
a='''        gcongr
        rw [← one_div]
        ring_nf
        positivity'''
b='''        have hi : 0 ≤ (D.b^2)⁻¹ := by positivity
        have hd0 : (0 : ℝ) < D.rowDim := by
          exact_mod_cast D.finrank_rows_ne_zero_run122.pos
        apply mul_le_mul_of_nonneg_right _ hd0.le
        rw [div_eq_mul_inv]
        linarith'''
c='lemma urt_run131_hybrid_star {P} {D : Data P} :'
e='open Data in\n'+c
assert s.count(a)==s.count(c)==1 and b not in s and e not in s
t=s.replace(a,b).replace(c,e)
assert t.replace(e,c).replace(b,a)==s
assert t.split(c,1)[1]==s.split(c,1)[1]
assert t.split('open Lean in\nrun_cmd do',1)[1]==s.split('open Lean in\nrun_cmd do',1)[1]
assert t.split('lemma Data.urt_actual_nested_raw_ranks',1)[1].split(':= by',1)[0]==s.split('lemma Data.urt_actual_nested_raw_ranks',1)[1].split(':= by',1)[0]
assert blob(t.encode())=='a599523c3a7d715e8d32e7987d6c246ff137065d'
for x in [Q(1,2),Q(1),Q(2),Q(7,3),Q(100)]:
    for r in [0,1,2,17]:
        assert (1-4/x**2)*r <= (1-2/x**2)*r
assert (1-4/Q(2)**2)*-1 > (1-2/Q(2)**2)*-1
```

Frozen RUN109 46167991747 and RUN119 46232195227 unchanged; all human A1–C3 gaps remain open. **RESUME HERE:** integration use the existing rank continuation, check these two targeted source substitutions (or independently prepared equivalent), then all four exact axiom probes, RUN131_RANK_STAR_GUARDS_OK and actual terminal dependency masks. No duplicate build. HANDOFF manager/integration/editor. **Verdict PARTIAL**: AGREE with previous universe/map fixes; two remaining actual source errors, no rank or terminal acceptance.
