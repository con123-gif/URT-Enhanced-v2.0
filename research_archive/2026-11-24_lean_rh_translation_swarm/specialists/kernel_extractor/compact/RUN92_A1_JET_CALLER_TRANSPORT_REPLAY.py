#!/usr/bin/env python3
"""RUN92, 29 Nov 2026. A1 six-caller transport replay, PREPARED only.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
7cf933971cff3eb7d48a6923e7741ccce16db415; ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five URT checkpoints read.
Actual RUN90 status e8e84241e70ce09750a5f3ab420cfbe4c53ed767,
receipt 37af625049fdd5a547df092cec854741509c923a, masks
a94b7f7b09df1c7e1ec06de08d19395499c80920: native and graph true.
Rechecked all six RUN91 bodies against LocalStatement.lean: exact reversal
6/6 after removing only kernelRun90_/kernelRun91_ name prefixes.
Dynamic decision: retain same-witness marked pair, do not reopen failed
universal weakening or repeated binder pruning. Reuse authenticated
Run90Jet object; fall back to small module replay only on cache obstruction.
Then compile actual six downstream replacements, audit two final roots
in ONE union graph, record masks and old/new/shared counts. Direct
six-type/axiom guards in pinned candidate. No new premises, no terminal
dependency retirement. Baseline 46167991747 and peer 46206535867 preserved.
RESUME HERE: inspect compute/rh-compact-a1-jet-caller-transport-20261129/
status.json, outputs/run92_transport.json and caller graph/masks; repair
first actual failed diagnostic or propagate accepted local index to A1 join.
No local Lean run or general O(N) proof-search claim. Handoff integration/theta/audit.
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
body=r'''            state["scope"]="RUN92 A1 six-caller transport from verified jet split"
            require(subprocess.check_output(["git","rev-parse","HEAD"],cwd=root/".lake/packages/mathlib",text=True).strip()==MATHLIB,"wrong Mathlib checkout")
            require(blob(root/"lakefile.toml")=="171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611","lake options changed")
            subprocess.run(["git","diff","--exit-code",PIN,"--","src","lakefile.toml"],cwd=root,check=True)
            run("restore_original_cache",["tar","--zstd","-xf",receipt/ARCHIVE,"-C",root],root,900)
            require((lib/"New/Columns/LocalStatement.olean").is_file(),"original import missing")
            require(blob(root/"src/New/Columns/LocalStatement.lean")=="9d5bd0d698b0db2850cbd306d8d400d7e99a3547","source drift")
            jet=pin(HERE/"RUN90_A1_JET_SUPPLIER_SPLIT.lean","53aae7372d9fd5c3d73add1837e13748031d896d")
            candidate=pin(HERE/"RUN91_A1_JET_CALLER_TRANSPORT.lean","9423d9ce5bbd3d348de051059d33885dd8ac99ff")
            jsrc=out/"Run90Jet.lean"; jobj=out/"Run90Jet.olean"
            src=out/"Run92Transport.lean"; obj=out/"Run92Transport.olean"
            require(not any(p.exists() for p in (jsrc,jobj,src,obj)),"stale module")
            jsrc.write_bytes(jet); src.write_bytes(candidate)
            record={"native_verified":False,"graph_verified":False,"full_RH_replay":False,"candidate_blob":blob(src)}
            def checkpoint():
                (out/"run92_transport.json").write_text(json.dumps(record,indent=2)+"\n")
            checkpoint()
            url="https://raw.githubusercontent.com/con123-gif/URT-Enhanced-v2.0/cathedral-research-state/compute/rh-compact-a1-jet-supplier-split-20261129/outputs/Run90Jet.olean"
            rc=run("fetch_verified_jet",["curl","--fail","--location","--retry","2","--max-time","120","-o",jobj,url],root,180,False)
            expected="56b14e1398fb85f5cde20423a792f53d1197ba5d40d13ba043fb38e9182166dc"
            if rc==0 and jobj.is_file() and digest(jobj)==expected:
                record["jet_route"]="authenticated_object"
            else:
                jobj.unlink(missing_ok=True)
                record["jet_route"]="rebuild_after_cache_obstruction";checkpoint()
                run("replay_verified_jet",["lake","env","lean","--tstack=400000","-R",out,"-o",jobj,jsrc],root,1800)
                require(jobj.is_file() and "RUN90_EIGHT_AXIOM_FIVE_STATEMENT_GUARDS_OK" in (out/"replay_verified_jet.log").read_text(),"jet replay guards absent")
            record["jet_object_sha256"]=digest(jobj);checkpoint()
            setup=subprocess.check_output(["lake","env","python3","-c","import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],cwd=root,env=env,text=True,timeout=300)
            env.update(json.loads(setup.strip().splitlines()[-1]))
            env["LEAN_PATH"]=str(out)+os.pathsep+env["LEAN_PATH"]
            rc=run("transport_compile",["lean","--tstack=400000","-R",out,"-o",obj,src],root,1800,False)
            record["compiler_returncode"]=rc;checkpoint()
            require(rc==0 and obj.is_file(),"caller compile failed; retain supplier and inspect actual diagnostic")
            require("RUN91_SIX_STATEMENT_AXIOM_AND_DIRECT_GUARDS_OK" in (out/"transport_compile.log").read_text(),"six statement/direct/axiom guards absent")
            record["native_verified"]=True;record["object_sha256"]=digest(obj);state["native_verified"]=True;checkpoint();save()
            import importlib.util
            sys.path.insert(0,str(SWARM/"integration"))
            from audit_active_b2_graph import adapt_exporter_435
            graph_file=HERE.parent/"RUN26_COMPACT_GRAPH.py"
            pin(graph_file,"775182e659d05a0b179813cc3063725df59e17bb")
            spec=importlib.util.spec_from_file_location("run92_graph",graph_file)
            graph=importlib.util.module_from_spec(spec);spec.loader.exec_module(graph)
            old=["Data.IsGoodDatum."+n for n in ("exists_move_markOperator","gaugeLe_markOperator_pow","gaugeLe_Bmu_of_isMarked","gaugeLe_collisionSum","gaugeLe_pow_jetCeil_smul")]+["Data.exists_indexDvd_Bmu_divisible"]
            new=[n.rsplit(".",1)[0]+".kernelRun91_"+n.rsplit(".",1)[1] for n in old]
            graph.ROOTS=[old[-1],new[-1]]
            gdir=out/"caller_graph";gdir.mkdir()
            raw=graph.driver();require(raw.count("import Main\n")==1,"exporter import drift")
            path=gdir/"CallerGraph.lean"
            path.write_text(adapt_exporter_435(raw.replace("import Main\n","import Run92Transport\nset_option pp.fullNames true\n",1)))
            stream=gdir/"caller_union.jsonl";env["CATHEDRAL_RH_GRAPH"]=str(stream)
            run("caller_graph_export",["lean","--tstack=400000","-j","2",path],root,1800)
            graph.audit_union(stream,gdir,w)
            summary=json.loads((gdir/"union_summary.json").read_text())
            require(summary["missing"]==0,"missing graph references")
            retained=["Data.exists_indexDvd_fourierOp_pow","Data.IsMarked.hasType_prod_markOperator_pow","exists_mul_mem_integralAbove"]
            needed=new+retained+["Data.IsGoodDatum.kernelRun90_mem_raises","Data.IsGoodDatum.kernelRun90_gaugeLe_one","Parameters.kernelRun90_jet_core"]
            watch=set(old+needed+["riemannHypothesis","star_inequality"])
            masks={}
            with (gdir/"root_membership.jsonl").open() as f:
                for line in f:
                    row=json.loads(line); n=".".join(str(x[1]) for x in row["id"])
                    if n in watch:
                        require(n not in masks,"ambiguous watched name")
                        masks[n]=row["root_mask"]
            counts={int(k):v for k,v in summary["mask_histogram"].items()}
            require(set(counts)<= {1,2,3},"invalid two-root membership mask")
            paths={n:bool(masks.get(n,0)&2) for n in needed}
            result={"masks":masks,"required_new_paths":paths,"old_still_live_in_new":[n for n in old if masks.get(n,0)&2],"old_only":counts.get(1,0),"new_only":counts.get(2,0),"shared":counts.get(3,0),"net":counts.get(2,0)-counts.get(1,0),"global_dependency_deletion":False}
            (gdir/"caller_masks.json").write_text(json.dumps(result,indent=2)+"\n")
            require(all(paths.values()),"missing expected supplier path")
            require(not masks.get(old[-1],0)&2,"old final index theorem shortcut")
            require(not any(masks.get(n,0) for n in ("riemannHypothesis","star_inequality")),"RH shortcut in graph")
            record["graph_verified"]=True;checkpoint()
            engine=pin(HERE.parent/"RHProofTermPrune.lean","f6d3e7f6047a7895ecf183be3fb54c203f4fc46a").decode()
            require(engine.count("import Lean\n")==1,"engine import drift")
            scan=gdir/"CallerScanPrune.lean"
            scan.write_text(engine.replace("import Lean\n","import Lean\nimport Run92Transport\n",1)+"\n"+"\n".join("rh_scan "+n+" limit 2000\nrh_prune "+n+" as CallerRun92Pruned"+str(i) for i,n in enumerate(graph.ROOTS))+"\n")
            rc=run("caller_scan_prune",["lean","--tstack=400000",scan],root,1800,False)
            record["bounded_prune_returncode"]=rc;checkpoint()
            require(rc==0,"bounded scan/prune failed; graph evidence preserved")
            state["graph_and_prune_complete"]=True;save()
'''
modified=base[:base.index(a)]+body+base[base.index(b):]
exec(compile(modified,__file__,"exec"),globals())
