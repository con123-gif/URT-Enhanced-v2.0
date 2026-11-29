#!/usr/bin/env python3
"""Original compact source, deletion-only, same five theorems.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
A smaller candidate is NOT an accepted result until fresh build and audit.
"""
import argparse
from array import array
from collections import Counter, deque
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "specialists/kernel_extractor"))
import RUN26_COMPACT_GRAPH as graph
from RUN28_COMPACT_TARGETED import audit, step

PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
RELEASE = "7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d"
ROOTS = ["riemannHypothesis","riemannZeta_eq_zero_re",
         "LFunction_ne_zero_of_half_lt_re","LFunction_eq_zero_re",
         "LFunction_eq_zero_re_of_isPrimitive"]
FROZEN = {"Main.lean":"a5d8389131c985a0b54ce5b0e778ee5c8126a997",
          "Statements.lean":"1cd1bce93344065936b2b392b23306254e0785ef",
          "New/Main.lean":"198ed5bf26aa294898931e0649bc2b88f1389f65"}
ALLOWED = {"propext","Classical.choice","Quot.sound"}

def need(ok,msg):
    if not ok: raise RuntimeError(msg)

def dump(p,obj):
    p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n")

def mask(s):
    """Preserve source offsets; strip nested comments, not quoted strings."""
    out=list(s); comments=[]; i=0; depth=0; start=-1; string=False
    while i<len(s):
        if depth:
            if s.startswith("/-",i):
                depth+=1; out[i:i+2]="  "; i+=2
            elif s.startswith("-/",i):
                depth-=1; out[i:i+2]="  "; i+=2
                if not depth: comments.append((start,i))
            else:
                if s[i] not in "\r\n": out[i]=" "
                i+=1
        elif string:
            if s[i]=="\\": i+=2
            elif s[i]=='"': string=False; i+=1
            else: i+=1
        elif s.startswith("--",i):
            end=s.find("\n",i)
            if end<0: end=len(s)
            out[i:end]=" "*(end-i); comments.append((i,end)); i=end
        elif s.startswith("/-",i):
            start=i; depth=1; out[i:i+2]="  "; i+=2
        elif s[i]=='"':
            string=True; i+=1
        else:
            i+=1
    return "".join(out),comments,depth==0 and not string

def counts(files):
    return dict(files=len(files),
        physical=sum(len(s.splitlines()) for s in files.values()),
        nonblank=sum(sum(bool(l.strip()) for l in s.splitlines()) for s in files.values()),
        code=sum(sum(bool(l.strip()) for l in mask(s)[0].splitlines()) for s in files.values()))

DECL=re.compile(r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)\b")
BOUND=re.compile(r"^(?:lemma\b|theorem\b|def\b|abbrev\b|noncomputable\b|private\b|protected\b|instance\b|class\b|structure\b|inductive\b|namespace\b|section\b|end\b|open\b|variable\b|include\b|omit\b|attribute\b|set_option\b|local\b|scoped\b|notation\b|macro\b|syntax\b|export\b|seal\b|unseal\b|@\[\s*|\#)")
TOKEN=re.compile(r"[\w']+",re.UNICODE)

def prune(files):
    masks={k:mask(v) for k,v in files.items()}
    # Raw source references include comments and strings too: deliberately
    # conservative. No claim lexical absence guarantees elaboration.
    freq=Counter()
    for s in files.values(): freq.update(TOKEN.findall(s))
    candidate=dict(files); removed=[]
    for name,s in files.items():
        if name in FROZEN: continue
        code,comments,balanced=masks[name]
        if not balanced or re.search(r'\br#+\"|«|»',code): continue
        lines=code.splitlines(keepends=True)
        starts=[0]
        for l in lines: starts.append(starts[-1]+len(l))
        tops=[i for i,l in enumerate(lines) if l.strip() and not l[0].isspace()]
        edits=[]
        for k,i in enumerate(tops):
            mt=DECL.match(lines[i])
            if not mt: continue
            decl=mt.group(1); leaf=decl.split(".")[-1]
            if freq[leaf]!=1 or not leaf: continue
            if k:
                prev=lines[tops[k-1]].strip()
                if prev.startswith(("@[","private","protected","set_option ","open ","include ","omit ","local ")) or prev.endswith(" in"):
                    continue
            nxt=tops[k+1] if k+1<len(tops) else len(lines)
            if nxt<len(lines) and not BOUND.match(lines[nxt]): continue
            last=nxt-1
            while last>i and not lines[last].strip(): last-=1
            a,b=starts[i],starts[last+1]
            body=code[a:b]
            if ":=" not in body or re.search(r"\b(where|termination_by|decreasing_by)\b",body): continue
            if any(x<b<y or x<a<y for x,y in comments): continue
            for x,y in reversed(comments):
                if y<=a:
                    if not s[y:a].strip() and s.startswith("/--",x):
                        a=x; bol=s.rfind("\n",0,a)+1
                        if not s[bol:a].strip(): a=bol
                    break
            if edits and a<edits[-1][1]: continue
            edits.append((a,b,decl))
        for a,b,decl in reversed(edits):
            removed.append(dict(path=name,declaration=decl,
                physical_lines=len(s[a:b].splitlines()),
                code_lines=sum(bool(l.strip()) for l in mask(s[a:b])[0].splitlines()),
                deleted_sha256=hashlib.sha256(s[a:b].encode()).hexdigest()))
            s=s[:a]+s[b:]
        candidate[name]=s
    return candidate,removed

def self_test():
    a={"Lib/A.lean":"import Mathlib\n\n/-- doc -/\nlemma spare_unique : True := by\n  trivial\n\nlemma retained_unique : True := by\n  trivial\n\n",
       "Lib/B.lean":"import Lib.A\nlemma use_retained_unique : True := retained_unique\n\n"}
    b,r=prune(a)
    need(any(x["declaration"]=="spare_unique" for x in r),"unused lemma not selected")
    need("retained_unique" in b["Lib/A.lean"],"referenced lemma deleted")
    need("/-- doc -/" not in b["Lib/A.lean"],"orphan documentation")
    need(counts(b)["code"]<counts(a)["code"],"no delta")
    s="lemma t : True := by /- a /- b -/ c -/\n  trivial -- c\n"
    need(mask(s)[0].count("\n")==s.count("\n"),"mask moved lines")
    need(counts({"x":s})["code"]==2,"nested comment count")
    c={"Lib/A.lean":"import Mathlib\n@[simp]\nlemma keep_tagged : True := by trivial\n"}
    need(not prune(c)[1],"tagged lemma wrongly pruned")
    print("SUBTRACTIVE_SELF_TEST_OK")

def audit_graph(path):
    ids={}; defined=set(); adj={}; edges=0; ax=set(); header=footer=None
    def intern(k):
        if k not in ids: ids[k]=len(ids)
        return ids[k]
    with path.open("rb") as f:
        for l in f:
            row=json.loads(l); typ=row["record"]
            need(footer is None,"trailing graph record")
            if typ=="header":
                need(header is None,"duplicate header");header=row;continue
            if typ=="footer": footer=row;continue
            need(typ=="node" and header is not None,"missing graph body")
            k=intern(graph.nid(row["id"]))
            need(k not in defined,"duplicate graph declaration");defined.add(k)
            need(not row.get("unsafe",False) and not row.get("partial",False),"unsafe or partial")
            if row["kind"]=="axiom": ax.add(row["display"])
            ds=array("I",(intern(x) for x in graph.deps(row)))
            adj[k]=ds; edges+=len(ds)
    need(header and footer and footer["missing"]==0,"incomplete graph")
    need(len(defined)==len(ids)==footer["nodes"],"unresolved endpoint")
    need(ax<=ALLOWED and "sorryAx" not in ax,"nonstandard structural axiom")
    expected=[tuple(("s",x) for x in n.split(".")) for n in ROOTS]
    need([graph.nid(n) for n in header["roots"]]==expected,"root roster mismatch")
    need({graph.nid(a["root"]) for a in header["root_axioms"]}==set(expected),"axiom roster")
    for a in header["root_axioms"]:
        names={".".join(str(x[1]) for x in n) for n in a["lean_collect_axioms"]}
        need(names<=ALLOWED,"nonstandard collected axioms")
    seen=set(intern(k) for k in expected);q=deque(seen)
    while q:
        for j in adj[q.popleft()]:
            if j not in seen: seen.add(j);q.append(j)
    need(seen==defined,"extraneous unreachable record")
    return dict(nodes=len(defined),edges=edges,missing=0,axioms=sorted(ax),roots=ROOTS)

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path)
    ap.add_argument("--self-test",action="store_true");a=ap.parse_args()
    self_test()
    if a.self_test: return
    need(a.out is not None,"--out required")
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    state=dict(pin=PIN,mathlib=MATHLIB,same_five_theorems=ROOTS,
               verified_net_reduction=False,steps={},human_assembly_verified=False)
    def save(): dump(out/"subtractive_results.json",state)
    save();env=os.environ.copy();env.update(LEAN_NUM_THREADS="2",LEAN_ABORT_ON_PANIC="1")
    start=time.monotonic()
    def run(label,argv,cwd,cap):
        remain=int(310*60-(time.monotonic()-start))
        need(remain>30,"global time budget exhausted")
        r=step(argv,cwd,env,out/(label+".log"),min(cap,remain-10))
        state["steps"][label]=r;save()
        need(r["returncode"]==0,"first failed phase "+label)
    try:
        with tempfile.TemporaryDirectory(prefix="compact-subtractive-") as td:
            work=Path(td);repo=work/"grh"
            run("source_init",["git","init","-q",repo],work,60)
            run("source_fetch",["git","fetch","--depth=1","https://github.com/lsernau/grh-lean.git",PIN],repo,600)
            run("source_checkout",["git","checkout","--detach","FETCH_HEAD"],repo,120)
            need(graph.capture(["git","rev-parse","HEAD"],repo)==PIN,"wrong source pin")
            root=repo/"grh-compact";src=root/"src"
            files={str(p.relative_to(src)):p.read_bytes().decode("utf-8") for p in sorted(src.rglob("*.lean"))}
            need(len(files)==794,"unexpected original inventory")
            for name,sha in FROZEN.items(): need(graph.git_blob(files[name].encode())==sha,"changed root "+name)
            state["before"]=counts(files);cand,removed=prune(files)
            state["candidate_after"]=counts(cand)
            state["removed_declarations"]=len(removed)
            state["candidate_code_lines_saved"]=state["before"]["code"]-state["candidate_after"]["code"]
            dump(out/"removed_declarations.json",removed);save()
            need(removed and state["candidate_code_lines_saved"]>0,"no lexical deletion candidate")
            for name,s in cand.items():
                if s!=files[name]: (src/name).write_bytes(s.encode())
            for name,sha in FROZEN.items(): need(graph.git_blob((src/name).read_bytes())==sha,"root drift")
            with (out/"subtractive.patch").open("wb") as f:
                subprocess.run(["git","diff","--binary",PIN,"--","src"],cwd=root,stdout=f,check=True)
            with zipfile.ZipFile(out/"candidate_source.zip","w",zipfile.ZIP_DEFLATED,compresslevel=6) as z:
                for name,s in cand.items(): z.writestr("src/"+name,s.encode())
                for name in ("lakefile.toml","lake-manifest.json","lean-toolchain"): z.write(root/name,name)
            with (out/"candidate_source.zip").open("rb") as f:
                state["candidate_zip_sha256"]=hashlib.file_digest(f,"sha256").hexdigest()
            save()
            need((root/"lean-toolchain").read_text().strip()=="leanprover/lean4:v4.35.0","wrong toolchain")
            manifest=json.loads((root/"lake-manifest.json").read_text())
            need(any(x["name"]=="mathlib" and x["rev"]==MATHLIB for x in manifest["packages"]),"wrong Mathlib pin")
            asset=work/"lean-4.35.0-linux.tar.zst"
            run("lean_download",["curl","--fail","--location","--retry","2","-o",asset,
                "https://github.com/leanprover/lean4/releases/download/v4.35.0/"+asset.name],work,1200)
            with asset.open("rb") as f: need(hashlib.file_digest(f,"sha256").hexdigest()==RELEASE,"wrong release")
            run("lean_extract",["tar","--zstd","-xf",asset],work,900);asset.unlink()
            env["PATH"]=str(work/"lean-4.35.0-linux/bin")+os.pathsep+env["PATH"]
            run("lean_version",["lean","--version"],work,60)
            run("mathlib_cache",["lake","exe","cache","get"],root,4200)
            need(graph.capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==MATHLIB,"actual Mathlib mismatch")
            buildlib=root/".lake/build/lib/lean"
            need(not buildlib.exists() or not list(buildlib.rglob("*.olean")),"pre-existing project proof objects")
            run("fresh_pruned_build",["lake","build","+Main:olean"],root,15600)
            probe=work/"SameFive.lean"
            probe.write_text("import Main\n"+"\n".join("#print axioms "+n for n in ROOTS)+"\n")
            run("same_five_axioms",["lake","env","lean","-Ddebug.skipKernelTC=false",probe],root,600)
            state["axiom_audit"]=audit(out/"same_five_axioms.log",ROOTS);save()
            need(state["axiom_audit"]["axiom_audit_ok"],"theorem/axiom check failed")
            graph.ROOTS=ROOTS
            driver=work/"CompactGraph.lean";driver.write_text(graph.driver())
            raw=work/"closure.jsonl";env["CATHEDRAL_RH_GRAPH"]=str(raw)
            run("pruned_graph",["lake","env","lean","--tstack=400000",driver],root,3600)
            state["graph"]=audit_graph(raw);save()
            with raw.open("rb") as f,gzip.open(out/"pruned_graph.jsonl.gz","wb",compresslevel=3) as g: shutil.copyfileobj(f,g)
            state["verified_net_reduction"]=True
            state["verified_code_lines_saved"]=state["candidate_code_lines_saved"];save()
            print("VERIFIED_SUBTRACTIVE_SOURCE",state["before"]["code"],state["candidate_after"]["code"])
    except Exception as e:
        state["failure"]=str(e);save();raise

if __name__=="__main__":main()
