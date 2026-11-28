#!/usr/bin/env python3
"""RUN91 dependency lane: warm-workspace replay of the signed primitive consumer.

28 Nov 2026. PREPARED, not native executed. RH OPEN. No cold build, network,
queue edit, protected workflow edit or duplicate RUN109 job. Invoke ONLY
inside an existing authenticated compact endpoint workspace, before cleanup.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Read current mission (3adc76221a978016e3505cdf3e36ad688354d7d7),
spine (4cf51182430d4eb527a76c329ef1269d7fe6dc34), obligations,
SWARM, HANDOFF, AGENTS and continuity/state/log/protocol entries.
Latest state summary 4ccf8b74dd642e7e9f93f9dde914b2efda766c28 is
physical orchestrator, NOT Lean evidence. Both expected RUN109 receipt
paths returned 404; leave the existing job alone. Direct endpoint candidate
1e2430169b5806ae30cc0758d1575b6e7ee1a730 is the preferred native assembly;
this alternative is NOT a new central spine.

Exact source PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2,
PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9 read.
Native IsPolar.landau requires beta>0, real-residue sign and eventual
one-sided bound. RUN89/90 construct primitive E polar with residue r(s)/s.
For real x>beta>0, Re(r(x)/x)=Re(r(x))/x>=0. Apply native Landau to
primitive E and multiply the vanishing residue by rho != 0 (Re rho>beta).
This closes the HUMAN composition from RUN90 to RUN88 without assuming
the smoothed sign separately. The exact remaining arithmetic input is
the eventual upper bound for the SAME fixed-block primitive, with
continuity, IsPolar, original real sign, contamination/count and
reflection retained. No proof of the bound and no global deletion.
Unlike an extra scalar lemma, this is the actual consumer junction with
an executable warm replay and full constructor-inclusive root audit.

Inspected current immutable RUN88/89/90 blobs and exact imports, axiom
rosters and markers using authenticated Contents reads. Local lean/lake
absent. No native rh_scan/prune/reduce/auto/frontier, execution or graph
PASS claimed. All previous graphs preserved. This script fails closed on
source drift, wrong workspace, compiler diagnostics, missing markers,
nonstandard axioms and missing/forbidden dependency paths. A failed stage
is independently recorded, never interpreted as a successful workflow.

RESUME HERE: within the next authenticated warm endpoint workspace run
python RUN91_PRIMITIVE_WARM_REPLAY.py --root <compact checkout>
--out <new output directory>. Repair the FIRST actual compiler diagnostic;
do not launch a duplicate cold build. HANDOFF integration/kernel/prime.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
sys.path[:0] = [str(SWARM/"specialists"/"kernel_extractor"), str(SWARM/"integration")]
import RUN26_COMPACT_GRAPH as graph
from RUN28_COMPACT_TARGETED import audit, step
from audit_active_b2_graph import adapt_exporter_435

PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
ROOT = "RHDepPrimitiveJoin91.primitive_landau"
ROSTER = [
    ("RUN88_SIGNED_PRIMITIVE_WINDOW.lean", "DepSignedPrimitive88",
     "5b6f3b12f54d2c12d9de8d90b2a41b639c5aadbc",
     "RUN88_SIGNED_PRIMITIVE_SCALAR_AND_CONSUMER_OK", 4),
    ("RUN89_PRIMITIVE_ODE_POLAR.lean", "DepPrimitiveODE89",
     "c8242fc4b970f86269e1096d41d130f7f3287d29",
     "RUN89_PRIMITIVE_ODE_POLAR_CONDITIONAL_OK", 5),
    ("RUN90_PRIMITIVE_ODE_GROWTH.lean", "DepPrimitiveODE90",
     "98242532674b1033249fbf306a8d8489a62e5926",
     "RUN90_PRIMITIVE_ODE_GROWTH_BOUNDARY_OK", 4),
]
JOIN = r'''import DepSignedPrimitive88
import DepPrimitiveODE90
import Lean

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Complex Real Filter
namespace RHDepPrimitiveJoin91

theorem primitive_landau {E : ℝ → ℝ} {r : ℂ → ℂ} {β : ℝ}
    (hE : Continuous E) (hp : IsPolar E r) (hβ : 0 < β)
    (hr : ∀ x : ℝ, β < x → 0 ≤ (r (x : ℂ)).re)
    (hw : ∀ᶠ v in atTop, RHDepPrimitiveODE89.primitive E v ≤
      Real.exp ((β-1)*v))
    {ρ : ℂ} (hρ : β < ρ.re) : r ρ = 0 := by
  have hs : ∀ x : ℝ, β < x → 0 ≤ (r (x : ℂ)/(x : ℂ)).re := by
    intro x hx
    have hx0 : 0 < x := hβ.trans hx
    simpa [Complex.div_re, Complex.normSq_apply, pow_two] using
      (div_nonneg (mul_nonneg (hr x hx) hx0.le) (mul_nonneg hx0.le hx0.le))
  exact RHDepSignedPrimitive88.landau_smoothed_consumer
    (RHDepPrimitiveODE90.primitive_isPolar hE hp) hβ hs hw hρ

end RHDepPrimitiveJoin91
#print axioms RHDepPrimitiveJoin91.primitive_landau

open Lean in
run_cmd do
  let n := ``RHDepPrimitiveJoin91.primitive_landau
  let axs ← collectAxioms n
  unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
    throwError "RUN91 unexpected axiom"
  let i ← getConstInfo n
  let some v := i.value? (allowOpaque := true) | throwError "RUN91 missing value"
  unless v.getUsedConstants.contains ``RHDepPrimitiveODE90.primitive_isPolar &&
      v.getUsedConstants.contains ``RHDepSignedPrimitive88.landau_smoothed_consumer do
    throwError "RUN91 missing consumer junction"
  logInfo "RUN91_PRIMITIVE_JOIN_OK"
'''
REQUIRED = [
    "RHDepPrimitiveODE90.primitive_isPolar",
    "RHDepPrimitiveODE90.primitive_growth",
    "RHDepPrimitiveODE90.kernel_boundary",
    "RHDepPrimitiveODE89.isPolar_of_ode",
    "RHDepPrimitiveODE89.transform_of_ode",
    "RHDepPrimitiveODE89.primitive_ode",
    "RHDepSignedPrimitive88.landau_smoothed_consumer",
    "IsPolar.landau",
]
BANNED = ["riemannHypothesis", "New.grh", "star_inequality",
          "eventually_primeError_le_rpow", "sorryAx"]

def require(ok, why):
    if not ok:
        raise RuntimeError(why)

def source_guard(path, sha):
    require(graph.git_blob(path.read_bytes()) == sha, "source drift: "+str(path))

def names_from_source(code):
    return re.findall(r"^#print axioms ([^\n]+)$", code, re.M)

def run(root, out):
    require(not out.exists(), "output already exists; preserve prior receipt")
    out.mkdir(parents=True)
    state = {"pin": PIN, "mathlib": MATHLIB, "root": ROOT, "stages": {},
             "native_join_checked": False, "graph_checked": False,
             "arithmetic_premise_proved": False, "full_RH_replay": False,
             "all_requested_checks_ok": False}
    receipt = out/"run91_receipt.json"
    def save():
        graph.dump(receipt, state)
    save()
    def capture(args, cwd):
        return subprocess.check_output(args, cwd=cwd, text=True).strip()
    env = os.environ.copy()
    env.update(LEAN_NUM_THREADS="2", LEAN_ABORT_ON_PANIC="1")
    modules = out/"modules"
    modules.mkdir()
    def execute(label, argv, timeout=1200):
        log = out/(label+".log")
        state["stages"][label] = step(argv, root, env, log, timeout)
        save()
        require(state["stages"][label]["returncode"] == 0, label+" exit failure")
        text = log.read_text(errors="replace")
        require(not re.search(r"(?im)(?:^|[\s:])error(?:\s*\(|\s*:)|sorryAx|declaration uses ['‘]sorry", text),
                label+" compiler diagnostic")
        return text
    try:
        require(graph.PIN == PIN and graph.MATHLIB == MATHLIB, "graph pin changed")
        require(capture(["git","rev-parse","HEAD"], root)==PIN, "wrong compact checkout")
        require(capture(["git","rev-parse","HEAD"], root/".lake/packages/mathlib")==MATHLIB,
                "wrong Mathlib checkout")
        require("4.35.0" in capture(["lean","--version"], root), "wrong Lean")
        source_guard(root/"src/New/Endgame/PrimeError.lean",
                     "63eb3d79d95ad815878e623b96f237240058c8e2")
        source_guard(root/"src/Lib/Analytic/Landau/PolarLandau.lean",
                     "6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9")
        # No lake build: the existing warm endpoint must already supply imports.
        require((root/".lake/build/lib/lean/New/Endgame/PrimeError.olean").is_file(),
                "warm PrimeError olean missing")
        env["LEAN_PATH"] = str(modules)+os.pathsep+capture(
            ["lake","env","printenv","LEAN_PATH"],root)
        items = []
        for f, mod, sha, marker, count in ROSTER:
            path = HERE/f
            source_guard(path,sha)
            items.append((mod,path.read_text(),marker,count))
        items.append(("DepPrimitiveJoin91",JOIN,"RUN91_PRIMITIVE_JOIN_OK",1))
        for mod, code, marker, count in items:
            names = names_from_source(code)
            require(len(names)==len(set(names))==count, "wrong axiom roster: "+mod)
            src = modules/(mod+".lean")
            src.write_text(code)
            obj = src.with_suffix(".olean")
            logtext = execute(mod, ["lean","--tstack=400000","-Dpp.fullNames=true",
                "-Ddebug.skipKernelTC=false","--root="+str(modules),"-o",obj,src])
            ax = audit(out/(mod+".log"),names)
            state["stages"][mod].update(axioms=ax,
                source_blob=graph.git_blob(src.read_bytes()))
            save()
            require(ax["axiom_audit_ok"] and marker in logtext and obj.is_file(),
                    mod+" axiom/marker/object failure")
            state["stages"][mod]["object_sha256"] = hashlib.sha256(obj.read_bytes()).hexdigest()
            save()
        state["native_join_checked"] = True
        save()
        # Original native Landau and new caller in the SAME constructor graph.
        graph.ROOTS = ["IsPolar.landau",ROOT]
        driver = graph.driver()
        require(driver.count("import Main\n")==1, "exporter import changed")
        driver = adapt_exporter_435(driver.replace("import Main\n",
                      "import DepPrimitiveJoin91\n",1))
        gp=out/"Run91Graph.lean"
        gp.write_text(driver)
        stream=out/"graph.jsonl"
        env["CATHEDRAL_RH_GRAPH"]=str(stream)
        execute("graph",["lean","--tstack=400000","-Dpp.fullNames=true","-j","2",gp],2700)
        ax=audit(out/"graph.log",graph.ROOTS)
        require(ax["axiom_audit_ok"],"graph axiom audit")
        graph.audit_union(stream,out,out)
        masks={}
        for line in (out/"root_membership.jsonl").open():
            row=json.loads(line)
            parts=row["id"]
            name=".".join(x[1] for x in parts) if all(x[0]=="s" for x in parts) else None
            if name in REQUIRED+BANNED:
                masks[name]=row["root_mask"]
        guards={n+":new_present":bool(masks.get(n,0)&2) for n in REQUIRED}
        guards.update({n+":new_absent":not bool(masks.get(n,0)&2) for n in BANNED})
        guards["native_landau:old_present"]=bool(masks.get("IsPolar.landau",0)&1)
        summary=json.loads((out/"union_summary.json").read_text())
        state.update(graph_axioms=ax,graph_summary=summary,root_masks=masks,
                     guards=guards,graph_source_blob=graph.git_blob(gp.read_bytes()))
        with stream.open("rb") as f:
            state["graph_sha256"]=hashlib.file_digest(f,"sha256").hexdigest()
        save()
        require(summary["missing"]==0 and all(guards.values()),"incomplete graph or guard failure")
        state["graph_checked"]=True
        state["all_requested_checks_ok"]=True
        save()
    except Exception as exc:
        state["failure"]=str(exc)
        save()
        raise

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    a=p.parse_args()
    run(a.root.resolve(),a.out.resolve())
