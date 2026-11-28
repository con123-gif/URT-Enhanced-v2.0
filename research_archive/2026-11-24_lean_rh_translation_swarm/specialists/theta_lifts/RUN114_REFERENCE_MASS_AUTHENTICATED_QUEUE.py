#!/usr/bin/env python3
"""Theta RUN114 — queue the independent four-root RUN113 replay, not another mass proof.

28 Nov 2026. PREPARED, not native replayed. Compact source
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpoge,
Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five URT checkpoints
read. Baseline 46167991747 jobs success; accepted joined native terminal
46180107827 recorded in live spine. No independent human closure.

Actual evidence read:
* RUN106 state 322f5942617a64136d650d43ea4f968f30abfdca and RUN107 state
  1118149eae046a401556aaaa2514cde876054380 are both no_result, NOT a Lean
  failure or success; no diagnostic exists in those receipts.
* RUN102 theta leaf receipt 492e6c7c2590f849ba59eae6f11517b646d72f44:
  kernel, graph, local old neatness absence and prune true; no caller check.
  Exact accepted source a8ea0f3e42fe99aabaa04e0cf675fcda8183e59e.
* Artifact APIs confirm unexpired extended archive 15262926063 and leaf
  archive 15257040847, with exact bytes and digests below. Not downloaded
  in the current run. Local shell has neither lean nor lake; GitHub DNS fails.
* GoodFormTransfer.lean 464999652ab3053d94e62b0da003053ed5820d41 and
  RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316 inspected.
  The exact native equality supplies d<=R for the SAME maximal lift
  D.thetaRefRun112; the candidate definite-side bound R<=M retains every
  class count, formal degree and filling supplier. No changed premises.
  No stronger one-sided trace result presumed. Math peer 8c627cdf repairs
  hybrid-index diagnostics, not this mass supplier.

Dynamic branches: repeated RUN106/107 attempts have no receipt; no blind
retry. Original A-only cache does not guarantee RowDimension; the extended
C2 cache is a viable source because native endgame used its A/B suppliers,
but check actual object presence before proceeding. Avoid downloading the
older 900881325-byte C2 archive: RUN102.restore_extended authenticates the
whole extended archive and its exact previous compiler receipt by itself.
Replay the identical accepted freeness SOURCE in that one restored build
rather than mix compiled objects from independently restored caches.
After fresh leaf acceptance, feed its object digest into the unchanged
RUN113 four-root harness. Reference and native rank routes converge on
one common supplier; weighted trace repair remains an independent peer
branch. No graph retirement until terminal audit. Recompute resistance
at the first failing stage; no unproved O(N) search claim.

Executed connector JS: six unique bootstrap anchors and all 12
missing/duplicated-anchor controls; the patched suffix invokes only
native_stage, not the old squared-star replay. Exact upstream and prior
source blob checks. No new Lean, rh_scan/prune/reduce/auto/frontier
execution in this run. This queue preserves original proof evidence.

RESUME HERE: inspect state branch compute/rh-compact-theta-reference-mass-20261128/
outputs/run114_queue.json and outputs/mass/run113.json; repair the first
actual failed phase or use accepted mass bridge at the spread theorem.
HANDOFF integration/kernel/audit. No protected workflow change.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
SELF = Path(__file__).resolve()
SWARM = HERE.parents[1]
C2 = HERE.parent / "character_boxes"
OUTER = C2 / "RUN94_C2_AUTHENTICATED_CACHE_QUEUE.py"
PARENT = HERE / "RUN113_REFERENCE_MASS_REPLAY.py"
sys.path.insert(0, str(C2))
sys.path.insert(0, str(SWARM / "integration"))
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as queue
import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as reuse

LEAF_URL = ("https://nightly.link/con123-gif/URT-Enhanced-v2.0/actions/runs/"
            "46125697285/compute-rh-compact-a2-leaf-repair-20261128.zip")
LEAF_ZIP_SIZE = 23603754
LEAF_ZIP_SHA = "d263dd5577aa905985527528441160c60c40cb0991b41f57abc580ae9b6dba77"
LEAF_SOURCE = "a8ea0f3e42fe99aabaa04e0cf675fcda8183e59e"
LEAF_RECEIPT = "492e6c7c2590f849ba59eae6f11517b646d72f44"
LEAF_OLD_OBJ = "09cfb2c1db343b5f6d5369927ac018c5745e9141b0e5266ae2144937c7fc15ce"
PARENT_SHA = "8e66aaacc5ac4b3ac734087cb7aeb4d442ebe4f4"
ANCHORS = [
    '            z=args.artifact_zip.resolve() if args.artifact_zip else w/"retained.zip"',
    '            asset=w/"lean-4.35.0-linux.tar.zst"',
    '            # The immutable adapter validates every retained module and receipt,',
    '            state["native_verified"]=True\n            save()',
    '"run94.json"',
    '"C2 squared reciprocal height and actual star"',
]

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def git_blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def patch(raw):
    for a in ANCHORS:
        require(raw.count(a) == 1, "changed bootstrap anchor: " + a)
    i, j = raw.index(ANCHORS[0]), raw.index(ANCHORS[1])
    require(i < j, "wrong bootstrap order")
    s = raw[:i] + (
        '            art=w/"artifact"\n'
        '            art.mkdir()\n'
        '            if args.artifact_zip:\n'
        '                os.environ["RUN102_EXTENSION_ZIP"]=str(args.artifact_zip.resolve())\n'
    ) + raw[j:]
    i, j = s.index(ANCHORS[2]), s.index(ANCHORS[3])
    require(i < j, "wrong stage order")
    s = s[:i] + "            native_stage(root,out,env,w,art,run,state,save)\n" + s[j+len(ANCHORS[3]):]
    s = s.replace(ANCHORS[4], '"run114_queue.json"', 1)
    s = s.replace(ANCHORS[5], '"theta reference mass, retained extended workspace"', 1)
    require('run("run92",' not in s and s.count("native_stage(root,out,env,w,art,run,state,save)") == 1,
            "unexpected duplicate stage")
    return s

def read_leaf(z, dest):
    require(z.stat().st_size == LEAF_ZIP_SIZE and queue.digest(z) == LEAF_ZIP_SHA,
            "accepted leaf outer digest mismatch")
    prefix = "job/outputs/theta92/"
    with zipfile.ZipFile(z) as f:
        def read(name, limit):
            xs = [x for x in f.infolist() if x.filename == prefix + name]
            require(len(xs) == 1 and not xs[0].is_dir() and xs[0].file_size <= limit,
                    "missing/duplicate/oversized leaf member " + name)
            return f.read(xs[0])
        src = read("ThetaLeafRun92.lean", 1000000)
        receipt = read("theta92_result.json", 100000)
        old_obj = read("ThetaLeafRun92.olean", 50000000)
    require(git_blob(src) == LEAF_SOURCE and git_blob(receipt) == LEAF_RECEIPT
            and hashlib.sha256(old_obj).hexdigest() == LEAF_OLD_OBJ,
            "accepted leaf member mismatch")
    v = json.loads(receipt)
    require(v["native_verified"] and v["graph_audited"] and v["local_old_neatness_absent"]
            and v["prune_executed"] and v["prune_result"]["returncode"] == 0
            and not v["caller_replacements_checked"] and not v["full_RH_replay"]
            and v["leaf_source_blob"] == LEAF_SOURCE and v["object_sha256"] == LEAF_OLD_OBJ,
            "unexpected accepted leaf receipt")
    (dest / "prior_leaf_receipt.json").write_bytes(receipt)
    (dest / "ThetaLeafRun92.lean").write_bytes(src)

def native_stage(root, out, env, w, art, run, state, save):
    from run_compact_b2_native_replay import audit
    # Single authenticated extended cache, no old archive overlay.
    tar = reuse.restore_extended(art, out)
    run("restore_extended", ["tar", "--zstd", "-xf", tar, "-C", root], root, 900)
    state["artifact_verified"] = True
    lib = root / ".lake/build/lib/lean"
    needed = ["New/Filling/RowDimension", "New/Data/ChosenPlaceLevels",
              "Lib/Adelic/Transference/MassBasic", "New/Trace/GoodFormTransfer"]
    state["missing_original_modules"] = [m for m in needed if not (lib / (m + ".olean")).is_file()]
    save()
    require(not state["missing_original_modules"], "extended archive incomplete; no cold build")
    require(subprocess.check_output(["git", "rev-parse", "HEAD"],
                cwd=root/".lake/packages/mathlib", text=True).strip() == queue.MATHLIB,
            "wrong Mathlib checkout")
    version = subprocess.check_output(["lake", "env", "lean", "--version"],
                                     cwd=root, env=env, text=True, timeout=120)
    require("4.35.0" in version and "eb6cafb7290e8bd5f2937522d8d804f58f02bafc" in version,
            "wrong compiler")
    require(not subprocess.check_output(["git", "diff", "--name-only", queue.PIN, "--", "src",
                                          "lakefile.toml"], cwd=root, text=True).strip(),
            "changed compact original")
    z = w / "theta_leaf.zip"
    run("leaf_download", ["curl", "--fail", "--location", "--retry", "2", "--max-time", "1200",
                         "-o", z, LEAF_URL], w, 1500)
    leaf = out / "leaf"
    leaf.mkdir()
    read_leaf(z, leaf)
    z.unlink()
    state["accepted_leaf_source_blob"] = LEAF_SOURCE
    state["prior_leaf_object_sha256"] = LEAF_OLD_OBJ
    save()
    src, obj = leaf/"ThetaLeafRun92.lean", leaf/"ThetaLeafRun92.olean"
    run("leaf_recompile", ["lake", "env", "lean", "--tstack=400000", "-R", leaf,
                            "-o", obj, src], root, 1800)
    log = out/"leaf_recompile.log"
    s = log.read_text(errors="replace")
    require(obj.is_file() and s.count("THETA89_LEAF_CHECKED") == 1
            and not re.search(r"\berror(?:\([^)]*\))?:|sorryAx", s)
            and audit(log, ["Data.classAut_eq_bot_of_le_chosenLevel",
                            "ThetaRun82.chosenLevel_free_original"])["axiom_audit_ok"],
            "fresh leaf kernel/axiom guard failed")
    fresh = queue.digest(obj)
    state["fresh_leaf_checked"] = True
    state["fresh_leaf_object_sha256"] = fresh
    state["fresh_leaf_identical_bytes"] = fresh == LEAF_OLD_OBJ
    save()
    run("mass", [sys.executable, SELF, "--mass-inner", fresh,
                  "--compact-root", root, "--leaf-object", obj, "--out", out/"mass"], root, 14400)
    v = json.loads((out/"mass/run113.json").read_text())
    require(v["kernel"] and v["graph"] and v["prune"] and not v["terminal_audit"]
            and not v["full_RH_replay"] and v["leaf_object_sha256"] == fresh,
            "missing four-root receipt")
    state["native_verified"] = True
    state["local_scope_only"] = True
    save()

def main():
    require(queue.blob(OUTER) == "d5dd37fab09da635ea70b34081416410119d09c8"
            and queue.blob(Path(reuse.__file__)) == "039ef70cffe77b765dad2aa16d82de5d2d82b3be"
            and queue.blob(PARENT) == PARENT_SHA, "changed pinned replay driver")
    if len(sys.argv) > 2 and sys.argv[1] == "--mass-inner":
        fresh = sys.argv[2]
        require(re.fullmatch(r"[0-9a-f]{64}", fresh), "invalid fresh object digest")
        import RUN113_REFERENCE_MASS_REPLAY as mass
        # Parent has compiled this exact source in the same restored cache.
        # Only the expected object hash changes; all mathematical and graph guards stay.
        mass.LEAF_SHA = fresh
        sys.argv = [str(PARENT)] + sys.argv[3:]
        mass.main()
        return
    raw = OUTER.read_text()
    s = patch(raw)
    for a in ANCHORS:
        for bad in (raw.replace(a, "", 1), raw.replace(a, a+"\n"+a, 1)):
            try:
                patch(bad)
            except RuntimeError:
                pass
            else:
                raise RuntimeError("negative source control accepted")
    compiled = compile(s, str(OUTER), "exec")
    if sys.argv[1:] == ["--self-test"]:
        print("Six exact anchors; 12 negative controls; Python compile; no Lean execution")
        return
    exec(compiled, {"__file__":str(OUTER), "__name__":"__main__", "native_stage":native_stage})

if __name__ == "__main__":
    main()
