# RUN107 — one accepted-prefix role probe, independent of failed rank
29 November 2026. PARTIAL: actual independent artifact/import-boundary/guard audit, combined native probe prepared, not executed in this lane. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Latest mission blob 654dbeb5090be12628ea1ae8f0af2b27a638f4a5, manager 455578652bc292b8ed757f2fcc06e302ca2f85a2, spine 49e51d47dbbcfb0a9fd415033d3bbc52e4f98a9d, ledger 3ca186f1074d36f3e2f14c47c3ee71f7342c4b55. Pinned sprint, lightning checkpoints and prior lane results read; preserve RUN109 46167991747 and RUN119 46232195227.

## Actual receipt
Run 46281867550, persisted status 025024a5c3a6bd39f0055fc94f488ddc5a389043 error/rc1 878.65s, 16:19:11 UTC. All three wrapper jobs success, not proof acceptance. Downloaded artifact 15318609156; calculated ZIP SHA256 621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3 matches GitHub digest. Compiler JSON SHA256 214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3. 41/42 exit zero, 40 guarded/axiom accepted; all three terminal flags false. Tail, nested and same-q objects match RUN106 hashes, now 10.59s, 11.74s, 10.89s. Margin/gauge also accepted; all five module object hashes and all twelve associated axiom reports checked (exact standard three). Rank rc1, 12.64s; actual log SHA256 20c3093063c487c967cc2e0f152764c340820a8740c2a184ed756d29d8ebf937 confirms 192:8 not a positivity goal and 216:48 unknown HasLogBound.pos, two spread helper standard axiom reports and two public probes sorryAx. No rank object or terminal acceptance. Existing integration scalar/scope repair a339a736274d699370dad4af4102a4d36e2158f1 already registered; status path 404 on two reads, not PASS or failure. No duplicate job or patch.

## New executable audit junction
Actual same-q staged source imports URTActualTailBudget and URTNestedHybridFamily plus Lean. Tail imports both actual prime gauge and margin. Thus the successful family environment is sufficient for every existing non-rank positive role check; they need not wait for rank or import three distinct environments. Exact connector parsing of the unchanged RUN103 groups (blob b04c6b73861e5eb178a6ede65f1a396524f7648f) and RUN104 nested addition (f819081d30c8d2569f30ea93e829708b419c486c) returned 11 unique callers, 27 VALUE and 3 TYPE requirements; rank separately 2 callers/7 VALUE. Actual accepted original guard bodies + marker logs already prove 8/27 positive VALUE edges (3 margin, 5 gauge), and 18 negative VALUE exclusions (1 margin, 2 gauge, 12 nested, 3 same-q). These are actual executed native guard checks, not merely name anchors. Remaining 19 VALUE and 3 TYPE requirements are unmeasured. Preserve all 30 checks; do not skip the eight previously accepted when using another environment. No claim about transitive retirement.

Executed Python zipfile/hashlib source-import reachability from URTSameQRankFamilyJunction: 39 internal modules with source and compiled object, 106 explicit import occurrences in those module headers; 39/39 objects independently hashed and matched their compiler-result entries. This is a source import graph, NOT the constructor-inclusive kernel graph. Twelve first external module roots absent from this ZIP: Lean, Statements, New.Data.DataExist, New.Endgame.LongForms, New.Heights.Heights, Mathlib.Tactic, Lib.General.LinearAlgebra.CommonEigenvectors, C2ValueFamilyTransport, New.Selmer.FitTwistsExist, New.Endgame.ShortAndEnough, New.Columns.ChainValuation, New.Columns.LocalStatement. The input manifest records compact cache SHA256 63bbe26668b47f81149ef5f5e06033168489076b68eb22509fa40bcc518a9603 (792898966 bytes); that cache and Lean executable are not in the downloaded ZIP. Local command -v lean/lake found neither. The remote fresh_path_audit records the package and toolchain paths, not materialized dependencies. Full external environment still needed; do not confuse verified object identity with re-elaboration.

Reproduction of actual import-boundary/byte audit (Python stdlib, artifact named as downloaded):
```python
import zipfile, json, re, hashlib
p = "github-actions-artifact-15318609156.zip"
h = lambda b: hashlib.sha256(b).hexdigest()
assert h(open(p,"rb").read()) == "621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3"
z = zipfile.ZipFile(p); b = "job/outputs/run92/"
raw = z.read(b+"run92_squared_star_results.json")
assert h(raw) == "214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3"
d = json.loads(raw)
src = {n.split("/")[-1][:-5]:n for n in z.namelist()
       if n.startswith(b) and n.endswith(".lean") and n.split("/")[-2]==n.split("/")[-1][:-5]}
obj = {n.split("/")[-1][:-6]:n for n in z.namelist() if n.startswith(b) and n.endswith(".olean")}
seen=set(); outside=set(); todo=["URTSameQRankFamilyJunction"]; edges=0
while todo:
    m=todo.pop()
    if m in seen: continue
    seen.add(m)
    assert h(z.read(obj[m])) == d["steps"][m]["object_sha256"]
    names=re.findall(rb"^import\s+([\w.]+)\s*$",z.read(src[m]).split(b"/-",1)[0],re.M)
    edges+=len(names)
    for q in map(bytes.decode,names):
        if q in src and q in obj: todo.append(q)
        else: outside.add(q)
assert (len(seen),edges,len(outside))==(39,106,12)
assert not any(d[k] for k in ("full_RH_replay","human_assembly_verified","all_requested_checks_ok"))
```

## RESUME HERE — integration/manager/audit
In the authenticated integration-owned workspace, after the SAME_Q_FAMILY_GUARDS_OK stage, run a single existing-renderer prefix probe, without requiring rank success. From the kernel_extractor/compact directory (or set PYTHONPATH to it), use the following prepared command; group counts, stage selection and renderer configuration checked against actual source via connector, no native execution claimed:
```bash
python3 - <<'PY'
from pathlib import Path
import RUN104_SPRINT_NESTED_ROLE_POSTCHECK as w
r=w.previous
r.GROUPS["prefix"]=[g for s in ("margin","gauge","tail","nested","family") for g in r.GROUPS[s]]
r.MODULES["prefix"]="URTSameQRankFamilyJunction"
rows=r.GROUPS["prefix"]
assert len(rows)==len({g[0] for g in rows})==11
assert sum(len(g[1]) for g in rows)==27
assert sum(len(g[2]) for g in rows)==3
with Path("/tmp/RUN107Prefix.lean").open("x") as f: f.write(r.render("prefix"))
PY
# Existing pinned toolchain and complete authenticated LEAN_PATH:
lake env lean /tmp/RUN107Prefix.lean
```
Require actual RUN103_PREFIX_ROLE_POSTCHECK_OK and standard axioms, or report first precise missing role. Use native rank-specific probe only after rank passes; do not weaken guards, discard contexts, or skip any terminal masks. Adaptive route: earlier three separate prefix loads -> one merged context after exact import check; rank remains an independent obstruction, not prerequisite for this local audit. No new mathematics or variant, no native rh_scan/prune/reduce/auto/frontier execution in this sandbox, no speed benchmark or O(N) general proof discovery claim. Same D, q, valuation identity, actual Y subset Z, shortness, both index and rank bounds retained. All primitive human A1–C3 gaps OPEN; D/E conditional. No global retirement, no canonical edits or new queue registration.
