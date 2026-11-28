#!/usr/bin/env python3
"""RUN89, 28 Nov 2026. PREPARED, no native PASS yet.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Latest mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and five URT checkpoints read.
Preserve RUN109/RUN111 and RUN87 graph. Reuse exact RUN71 authenticated
cache setup; no cold project build. Compile unchanged RUN88 first.
If it fails with an actual compiler diagnostic, backtrack to the two
single-open helper declarations, retaining the full failure. If it
passes, reuse object for ten original/replacement graph roots; verify
actual shared supplier masks, retain other approximation paths. Bounded
scan/prune is separate from complete graph. No new premises, global
deletion or O(N) proof discovery claim. Fourier still requires a single
simultaneous witness. No Main import or independent RH closure.
RESUME HERE: inspect run89_jet.json, jet_compile.log, then helper or
jet_graph/caller_masks.json and graph/prune receipts. HANDOFF theta,
kernel, integration and audit.
"""
import hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
def pin(path,expected):
    data=path.read_bytes()
    if hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()!=expected:
        raise RuntimeError("changed pinned input "+str(path))
    return data
base=pin(HERE/"RUN71_A1_CACHED_NATIVE_QUEUE.py","befdf596efb250d6ba66b6962dc557d0b764148e").decode()
a='            leaf_out=out/"a1"\n'
b='    except Exception as e:\n'
if base.count(a)!=1 or base.count(b)!=1 or base.index(a)>=base.index(b):
    raise RuntimeError("queue branch boundary changed")
body=r'''            state["scope"]="RUN89 cached single-open jet replay"
            require(subprocess.check_output(["git","rev-parse","HEAD"],cwd=root/".lake/packages/mathlib",text=True).strip()==MATHLIB,"wrong Mathlib checkout")
            require(blob(root/"lakefile.toml")=="171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611","lake options changed")
            subprocess.run(["git","diff","--exit-code",PIN,"--","src","lakefile.toml"],cwd=root,check=True)
            run("restore_original_cache",["tar","--zstd","-xf",receipt/ARCHIVE,"-C",root],root,900)
            require((lib/"New/Columns/LocalStatement.olean").is_file(),"original import missing")
            candidate=pin(HERE/"RUN88_A1_SINGLE_OPEN_JET.lean","87417b781045cf21ea563b6e7a9921d1287ea3bd")
            for name,h in {
                "Lib/Adelic/CuspForms/ClassReps.lean":"ae1cca5dba16666224c91ff6a90eaaec2e1e5b33",
                "New/Curve/ConjugatesOfJets.lean":"8b841d76bb938d8a18fd4341aa832a20b13dd9e0",
                "New/Columns/LocalStatement.lean":"9d5bd0d698b0db2850cbd306d8d400d7e99a3547",
                "New/Seesaw/LiftCharacters.lean":"db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45"}.items():
                require(blob(root/"src"/name)==h,"source drift "+name)
            src=out/"Run88Jet.lean"; obj=out/"Run88Jet.olean"
            require(not src.exists() and not obj.exists(),"stale module")
            src.write_bytes(candidate)
            record={"source_blob":blob(src),"native_verified":False,"graph_verified":False,"full_RH_replay":False}
            def checkpoint():
                (out/"run89_jet.json").write_text(json.dumps(record,indent=2)+"\n")
            checkpoint()
            rc=run("jet_compile",["lake","env","lean","--tstack=400000","-R",out,"-o",obj,src],root,1800,False)
            record["compiler_returncode"]=rc; checkpoint()
            if rc!=0:
                if rc!=124:
                    boundary="\nend\n\nsection\nvariable {E n : Type}"
                    t=candidate.decode()
                    require(t.count(boundary)==1,"helper boundary changed")
                    helper=t.split(boundary)[0]+"\nend\n"+"""
open Lean in
run_cmd do
  for n in #[TICKkernelRun88_conj_only, TICKkernelRun88_integral_only] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[TICKpropext, TICKClassical.choice, TICKQuot.sound].contains x) do
      throwError "RUN89 helper unexpected axiom"
    let some v := (← getConstInfo n).value? (allowOpaque := true) | throwError "missing proof"
    if v.getUsedConstants.contains TICKexists_mul_mem_integralAbove then throwError "old supplier shortcut"
  logInfo "RUN89_HELPER_GUARDS_OK"
#print axioms kernelRun88_conj_only
#print axioms kernelRun88_integral_only
""".replace("TICK",chr(96)*2)
                    hsrc=out/"Run89JetHelpers.lean"; hsrc.write_text(helper)
                    hrc=run("jet_helper",["lake","env","lean","--tstack=400000",hsrc],root,1800,False)
                    record["helper_returncode"]=hrc
                    record["helper_accepted"]=hrc==0 and "RUN89_HELPER_GUARDS_OK" in (out/"jet_helper.log").read_text()
                    checkpoint()
                raise RuntimeError("full jet proof failed; inspect compiler and helper receipts")
            require(obj.is_file() and obj.stat().st_size>0,"missing checked object")
            require("RUN88_SEVEN_AXIOM_FIVE_STATEMENT_GUARDS_OK" in (out/"jet_compile.log").read_text(),"missing original-type/axiom guards")
            record["native_verified"]=True; record["object_sha256"]=digest(obj)
            state["native_verified"]=True; checkpoint();save()
            import importlib.util
            sys.path.insert(0,str(SWARM/"integration"))
            from audit_active_b2_graph import adapt_exporter_435
            graph_file=HERE.parent/"RUN26_COMPACT_GRAPH.py"
            pin(graph_file,"775182e659d05a0b179813cc3063725df59e17bb")
            spec=importlib.util.spec_from_file_location("run89_graph",graph_file)
            graph=importlib.util.module_from_spec(spec);spec.loader.exec_module(graph)
            old=["exists_reps_integralAbove","Parameters.mem_raises_of_jet_bound","Parameters.mem_raises_of_standardData","Data.IsGoodDatum.mem_raises","Data.IsGoodDatum.gaugeLe_one"]
            new=["kernelRun88_exists_reps_integralAbove","Parameters.kernelRun88_mem_raises_of_jet_bound","Parameters.kernelRun88_mem_raises_of_standardData","Data.IsGoodDatum.kernelRun88_mem_raises","Data.IsGoodDatum.kernelRun88_gaugeLe_one"]
            graph.ROOTS=[n for pair in zip(old,new) for n in pair]
            gdir=out/"jet_graph";gdir.mkdir()
            raw=graph.driver();require(raw.count("import Main\n")==1,"exporter import drift")
            path=gdir/"JetGraph.lean"
            path.write_text(adapt_exporter_435(raw.replace("import Main\n","import Run88Jet\nset_option pp.fullNames true\n",1)))
            setup=subprocess.check_output(["lake","env","python3","-c","import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],cwd=root,env=env,text=True,timeout=300)
            env.update(json.loads(setup.strip().splitlines()[-1]))
            env["LEAN_PATH"]=str(out)+os.pathsep+env["LEAN_PATH"]
            stream=gdir/"jet_union.jsonl"; env["CATHEDRAL_RH_GRAPH"]=str(stream)
            run("jet_graph_export",["lean","--tstack=400000","-j","2",path],root,1800)
            graph.audit_union(stream,gdir,w)
            summary=json.loads((gdir/"union_summary.json").read_text())
            require(summary["missing"]==0,"missing graph references")
            watch=set(graph.ROOTS+["kernelRun88_conj_only","kernelRun88_integral_only","exists_mul_mem_integralAbove","riemannHypothesis","star_inequality"])
            masks={}
            with (gdir/"root_membership.jsonl").open() as f:
                for line in f:
                    row=json.loads(line); n=".".join(str(x[1]) for x in row["id"])
                    if n in watch:
                        require(n not in masks,"ambiguous watched name")
                        masks[n]=row["root_mask"]
            required={"kernelRun88_integral_only":[0,1,2,3,4],"kernelRun88_conj_only":[0,1,2,3,4],new[1]:[1,2,3,4],new[2]:[2,4]}
            paths={n:all(masks.get(n,0)&(1<<(2*i+1)) for i in ix) for n,ix in required.items()}
            retained={n:[new[i] for i in range(5) if masks.get(n,0)&(1<<(2*i+1))] for n in old+["exists_mul_mem_integralAbove"]}
            (gdir/"caller_masks.json").write_text(json.dumps({"masks":masks,"required_paths":paths,"retained_originals":retained,"global_dependency_deletion":False},indent=2)+"\n")
            require(all(paths.values()),"missing expected supplier path")
            require(not any(masks.get(n,0) for n in ("riemannHypothesis","star_inequality")),"RH shortcut in graph")
            record["graph_verified"]=True;checkpoint()
            engine=pin(HERE.parent/"RHProofTermPrune.lean","f6d3e7f6047a7895ecf183be3fb54c203f4fc46a").decode()
            require(engine.count("import Lean\n")==1,"engine import drift")
            scan=gdir/"JetScanPrune.lean"
            scan.write_text(engine.replace("import Lean\n","import Lean\nimport Run88Jet\n",1)+"\n"+"\n".join("rh_scan "+n+" limit 2000\nrh_prune "+n+" as JetRun89Pruned"+str(i) for i,n in enumerate(graph.ROOTS))+"\n")
            rc=run("jet_scan_prune",["lean","--tstack=400000",scan],root,1800,False)
            record["bounded_prune_returncode"]=rc;checkpoint()
            require(rc==0,"bounded scan/prune failed; graph preserved")
            state["graph_and_prune_complete"]=True;save()
'''
modified=base[:base.index(a)]+body+base[base.index(b):]
exec(compile(modified,__file__,"exec"),globals())
