#!/usr/bin/env python3
"""RUN133 corrected corpus preflight, 29 November 2026, integration.
Manager board f961c9112856aa449d9b06f9565d72a6efcf800d.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Ten pinned caller files were read and token-counted in this cycle: 2,2,1,2,2,1,1
explicit external occurrences respectively for NAMES below. All seven
rejected cuts must be restored. Local git DNS failed; no local Lean.
No accepted cut, no native replay, no general O(N) proof-search claim.
RESUME HERE: read the actual selection_results.json and job status; zero
candidates means pivot to exact RH-only scope; positive needs authenticated
same-scope graph and elaboration audit before any cold replay.
"""
import argparse
from collections import Counter
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import RUN133_SUBTRACTIVE_SOURCE as original

BASE = "1823f39ccfdea4041bc9cca288c91b785e773d13"
OLD = r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)\b"
NEW = r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)(?=[\s({:\[])"
NAMES = ("det_kronecker", "det_succ_row", "det_succ_column",
         "det_succ_row_zero", "det_succ_column_zero",
         "adjugate_fin_succ_eq_det_submatrix", "det_vandermonde_ne_zero_iff")
CALLERS = ("Lib/Weil/DualPair/Kronecker.lean",
           "Lib/DiscreteSeries/Haar/SkewCoordinates.lean",
           "Lib/GLn/SchurModule/Bordering.lean",
           "Lib/Cohomology/Hodge/GrothendieckSymbol.lean",
           "Lib/Shimura/ThetaModuli/CutOutIdeals.lean",
           "New/RealPlace/Size.lean", "New/TwistedHecke/InterlacingCone.lean",
           "Lib/CM/Sigma/SigmaFunction.lean",
           "Lib/DiscreteSeries/Bruhat/EichlerMaps.lean",
           "Lib/General/Combinatorics/Average.lean")
BEFORE = dict(files=794, physical=112827, nonblank=95030, code=76149)
FAILED = dict(files=794, physical=112813, nonblank=95016, code=76135)

def need(ok,msg):
    if not ok: raise RuntimeError(msg)

def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def corrected(files):
    old=original.DECL
    try:
        original.DECL=re.compile(NEW)
        return original.prune(files)
    finally:
        original.DECL=old

def self_test():
    need(blob(Path(original.__file__).read_bytes())==BASE,"original selector changed")
    need(original.DECL.pattern==OLD,"wrong original selector")
    original.self_test()
    for n in NAMES:
        decl=f"lemma {n}' : True := by\n  trivial\n"
        need(re.match(OLD,decl).group(1)==n,"old capture mismatch")
        need(re.match(NEW,decl).group(1)==n+"'","new capture mismatch")
        files={"A.lean":decl+f"-- {n}\n",
               "B.lean":f"lemma use_{n} : True := {n}'\n"}
        _,removed=corrected(files)
        need(not any(x["declaration"]==n+"'" for x in removed),"referenced primed declaration selected")
    for src in ("lemma foo! : True","lemma foo? : True","lemma fooα : True",
                "lemma foo.α : True","lemma foo′ : True","lemma «foo» : True"):
        need(re.match(NEW,src) is None,"unsupported identifier truncated")
    for name in ("foo'","foo''","A.B.foo''","foo_2"):
        need(re.match(NEW,f"theorem {name} (x : Nat)").group(1)==name,"delimiter capture mismatch")
    print("CORRECTED_SELECTION_SELF_TEST_OK")

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    state=dict(pin=original.PIN,mathlib=original.MATHLIB,original_selector_blob=BASE,
               roots=original.ROOTS,scope="original full 794-file five-root corpus",
               selection_only=True,verified_net_reduction=False,graph_authenticated=False,
               eligible_for_cold_replay=False)
    def save():
        (out/"selection_results.json").write_text(json.dumps(state,indent=2)+"\n")
    save()
    try:
        with tempfile.TemporaryDirectory(prefix="rh-selection-") as td:
            repo=Path(td)/"grh"
            subprocess.run(["git","init","-q",str(repo)],check=True,timeout=60)
            subprocess.run(["git","fetch","--depth=1","https://github.com/lsernau/grh-lean.git",original.PIN],
                           cwd=repo,check=True,timeout=600)
            subprocess.run(["git","checkout","--detach","FETCH_HEAD"],cwd=repo,check=True,timeout=120)
            need(subprocess.check_output(["git","rev-parse","HEAD"],cwd=repo,text=True).strip()==original.PIN,"wrong pin")
            src=repo/"grh-compact/src"
            files={str(p.relative_to(src)):p.read_bytes().decode("utf-8") for p in sorted(src.rglob("*.lean"))}
            need(original.counts(files)==BEFORE,"original comparator mismatch")
            for name,sha in original.FROZEN.items():
                need(blob(files[name].encode())==sha,"frozen source drift "+name)
            state["before"]=BEFORE
            old,bad=original.prune(files)
            need(len(bad)==7 and {x["declaration"] for x in bad}==set(NAMES),"failed inventory mismatch")
            need(original.counts(old)==FAILED,"failed count mismatch")
            del old
            state["rejected_baseline_reproduced"]=True
            freq=Counter()
            for s in files.values(): freq.update(original.TOKEN.findall(s))
            hits={}
            for n in NAMES:
                full=n+"'"
                hit={p:original.TOKEN.findall(files[p]).count(full) for p in CALLERS}
                hit={p:v for p,v in hit.items() if v}
                need(hit and freq[full]>=2,"lost dependency "+full)
                hits[full]=dict(total_corpus_tokens=freq[full],callers=hit)
            state["primed_name_inventory"]=hits
            save()
            cand,removed=corrected(files)
            for n in NAMES:
                need(not any(x["declaration"].split(".")[-1] in (n,n+"'") for x in removed),"rejected declaration still selected "+n)
            for name,sha in original.FROZEN.items():
                need(blob(cand[name].encode())==sha,"candidate root drift "+name)
            after=original.counts(cand)
            delta=BEFORE["code"]-after["code"]
            need(delta>=0 and sum(x["code_lines"] for x in removed)==delta,"deletion count mismatch")
            need(bool(removed)==bool(delta),"nonempty zero-delta candidate")
            state.update(candidate_after=after,candidate_code_lines_saved=delta,
                         removed_declarations=len(removed),restored_all_seven=True,
                         changed_paths=[p for p in files if files[p]!=cand[p]],
                         disposition=("lexical candidates only; graph and elaboration audit required"
                                      if removed else "zero candidates; do not rebuild"))
            (out/"removed_declarations.json").write_text(json.dumps(removed,indent=2)+"\n")
            manifest={p:dict(original_blob=blob(s.encode()),candidate_blob=blob(cand[p].encode()))
                      for p,s in files.items()}
            (out/"source_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
            if removed:
                patch="".join("".join(difflib.unified_diff(s.splitlines(keepends=True),
                     cand[p].splitlines(keepends=True),fromfile="a/src/"+p,tofile="b/src/"+p))
                     for p,s in files.items() if s!=cand[p])
                (out/"lexical_candidate.diff").write_text(patch)
                state["candidate_diff_sha256"]=hashlib.sha256(patch.encode()).hexdigest()
            save()
            print("SELECTION_ONLY",json.dumps(state))
    except Exception as e:
        state["failure"]=str(e);save();raise

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path)
    args=ap.parse_args()
    self_test()
    if args.out is not None: run(args.out.resolve())
