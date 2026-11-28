#!/usr/bin/env python3
"""RUN85 — compact A1 native diagnostic-driven branches, 28 November 2026.
PREPARED only; no new native execution in this session. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Pin 72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b; live spine
506b7eff35b209c869626443c054e635c799a3d9; all five lightning checkpoints read.
Baseline native run 46167991747 jobs confirmed success, independent human proof open.
Actual RUN84 run 46176848127, status blob 1c64e430077f01a9342ed5f76b62b76e3b82a890
(18:40:37 UTC); source 5ee05abc0b14b6f44385232875b1da0c0aefcfdf,
log d1bc0042a67cf19af0f57fd1417123ed50d3eaf8, supplier receipt
ad7b119475832b6b51c6ad9be58b0641e1cd9f2d. Authenticated cache true;
compiler exit 1 after 9.03 s: lines 127–128 CommRing Nat and Module.End
Nat vs embValRing. No helper diagnostic, but no accepted native module.
RUN84 lexical restoration failed to reach proof body. The actual upstream
lakefile (171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611) has autoImplicit=false,
relaxedAutoImplicit=false, maxSynthPendingDepth=3, pp.unicode.fun=true,
maxHeartbeats=4000000; RUN84 direct lean source did not set these.
First try exact project options (no mathematical premise change).
If same header/HasType diagnostic, backtrack to explicit ten arguments
from actual RUN81 original target print: embValRing, D.Column, exact
CommRing, AddCommGroup and Module instances, p, integralColumns, s,
markOperator and bound. If actual application mismatch at twisted Hecke
remains, bind I and M using exact f domain/codomain from RUN81 log.
No assumption that the aliases or instances are defeq: kernel gates decide.
If obstructed, independently check existing local approximation lemma
and its axioms in the same cached workspace, with no old marked theorem
reference. This preserves partial useful work without claiming global cuts.
All old type, universe, axiom, direct-reference, eight-root graph and
rh_scan/rh_prune acceptance guards unchanged. No cold build or Main import.
Actual JS controls: three source/adapter/config pins matched, three unique
reversible edits, 6/6 malformed anchor controls rejected. Native tests pending.
RESUME HERE: inspect run85_supplier.json and per-route compiler logs;
if selected, require unchanged final strict graph/prune receipt; otherwise
reuse independently checked helper only if its actual log passes.
HANDOFF kernel/theta/acceleration/integration/audit. A1/star/human RH OPEN.
"""
import hashlib
from pathlib import Path
p=Path(__file__).with_name("RUN84_A1_EXACT_CONTEXT_QUEUE.py")
raw=p.read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="96e73ae57746ddb2103bdc3c36d110fbaafec363"
s=raw.decode()
a="            module=supplier(u,o).encode()"
b="            # The full original-type"
assert s.count(a)==s.count(b)==1 and s.index(a)<s.index(b)
replacement="            base=supplier(u,o)\n            require(blob(base.encode())==\"5ee05abc0b14b6f44385232875b1da0c0aefcfdf\",\"RUN84 generated source drift\")\n            require(blob((cwd/\"lakefile.toml\").read_bytes())==\"171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611\",\"lake options changed\")\n            rejected=controls(u,o)\n            opt=once(base,\"set_option maxHeartbeats 0\\n\",\n                \"set_option maxHeartbeats 4000000\\nset_option autoImplicit false\\nset_option relaxedAutoImplicit false\\nset_option maxSynthPendingDepth 3\\nset_option pp.unicode.fun true\\n\")\n            explicit=once(opt,\"s : HasType ↑T.p\\n  D.integralColumns s\",\n                \"s : @HasType embValRing D.Column embValRing.instCommRingSubtypeMem\\n  D.Column.addCommGroup D.Column.module' (T.p : embValRing) D.integralColumns s\")\n            typed=once(explicit,\"  convert T.hasType_twisted_hecke hp big f o g⁻¹\",\n                \"  convert T.hasType_twisted_hecke hp big (I := WeylIndex (D.X 0) D.κ) (M := D.Column) f o g⁻¹\")\n            obj=cwd/\".lake/build/lib/lean\"/(MOD+\".olean\")\n            attempts=[]\n            evidence={\"original_source_blob\":UPSTREAM,\"audit_blob\":blob(audit),\n                \"negative_controls_rejected\":rejected,\"attempts\":attempts,\n                \"statement_bridge_checked\":False,\"full_RH_replay\":False}\n            def save():\n                (out/\"run85_supplier.json\").write_text(json.dumps(evidence,indent=2)+\"\\n\")\n            for label,module in ((\"lake_options\",opt),(\"explicit_target\",explicit),(\"explicit_map_indices\",typed)):\n                if attempts:\n                    # Recompute after a real failure, not a static sequence.\n                    diagnostic=(out/attempts[-1][\"compiler_result\"][\"log\"]).read_text()\n                    if label==\"explicit_target\" and not (\"CommRing ℕ\" in diagnostic or\n                         \"Module.End ℕ\" in diagnostic or \"HasType\" in diagnostic):\n                        break\n                    if label==\"explicit_map_indices\" and not (\"hasType_twisted_hecke\" in diagnostic and\n                         \"Application type mismatch\" in diagnostic):\n                        break\n                stage=out/label\n                stage.mkdir()\n                src=stage/(MOD+\".lean\")\n                require(not obj.exists(),\"stale supplier object\")\n                src.write_text(module)\n                result=step([\"lake\",\"env\",\"lean\",\"--tstack=400000\",\"-R\",stage,\n                    \"-o\",obj,src],cwd,env,out/(\"run85_\"+label+\".log\"),1800)\n                attempts.append({\"label\":label,\"source_blob\":blob(module.encode()),\"compiler_result\":result})\n                save()\n                if result[\"returncode\"]==0:\n                    require(obj.is_file() and obj.stat().st_size>0,\"missing supplier object\")\n                    evidence[\"selected\"]=label\n                    evidence[\"source_blob\"]=blob(module.encode())\n                    evidence[\"object_sha256\"]=hashlib.sha256(obj.read_bytes()).hexdigest()\n                    save()\n                    break\n                if result[\"returncode\"]==124:\n                    break\n            if \"selected\" not in evidence:\n                # Backtrack to the independently useful local lemma rather than\n                # retrying the blocked whole proof. No original leaf imported.\n                boundary=\"attribute [local simp] mul_assoc QuotientGroup.eq atPlace_atSplit_of_ne mul_sum mul_mem_cancel_right\"\n                require(base.count(boundary)==1,\"helper boundary changed\")\n                helper=\"import Lean\\n\"+base[:base.index(boundary)]+\"\"\"\nopen Lean in\nrun_cmd do\n  let n := `kernelRun54_local_double_integral\n  let a ← collectAxioms n\n  unless a.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do\n    throwError \"RUN85 helper unexpected axiom\"\n  let some v := (← getConstInfo n).value? (allowOpaque := true) | throwError \"RUN85 helper missing value\"\n  if v.getUsedConstants.contains ``sorryAx then throwError \"RUN85 helper sorry\"\n  logInfo \"RUN85_HELPER_AXIOM_GUARD\"\n#print axioms kernelRun54_local_double_integral\n\"\"\"\n                src=out/\"Run85LocalHelper.lean\"\n                src.write_text(helper)\n                result=step([\"lake\",\"env\",\"lean\",\"--tstack=400000\",src],cwd,env,out/\"run85_helper.log\",1800)\n                evidence[\"helper\"]={\"source_blob\":blob(helper.encode()),\"compiler_result\":result,\n                    \"axiom_guard_seen\": \"RUN85_HELPER_AXIOM_GUARD\" in (out/\"run85_helper.log\").read_text()}\n                save()\n                raise RuntimeError(\"RUN85 full supplier blocked; inspect per-route and isolated helper receipts\")\n"
s=s[:s.index(a)]+replacement+s[s.index(b):]
exec(compile(s,__file__,"exec"),globals())
