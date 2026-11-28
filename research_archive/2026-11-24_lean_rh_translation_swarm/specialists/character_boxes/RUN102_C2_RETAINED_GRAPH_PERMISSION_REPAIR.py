#!/usr/bin/env python3
"""RUN102 — actual C2 kernel acceptance, graph execution repair.
28 November 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read current mission, spine, ledger, AGENTS, SWARM, HANDOFF, EXPANSION;
peer editor b2b16cd4, theta 803fdfab, Galois e1b6d0ea and endpoint
integration NativeClassStar read. Do not repeat their mathematics.

ACTUAL receipt: run 46131256694, source 7c395ef8b7d5190fe52a88f7d8bc56cba8d8c2a0,
state compute/rh-compact-c2-path-repair-20261128/outputs/run92/.
restore 0, extension 0 (9020.41s), C2SquaredStarMinimal compiler 0
(24.33s), BOTH original-statement guards observed, 6/6 requested axiom
reports exactly propext, Classical.choice, Quot.sound. Source RUN91
1bd5f9339e7a588439173ccb8be396f208cfb120, compiled object SHA256
43b73705c4daa31ccad233793dcd94a0df73ba09ad8f36633f325ea7e6d9bc93.
The exact original C and star statements and direct suppliers passed
normal Lean checking; the latter original is a source control, not Main.
Same D, y, n, delta, V, fit family, r != 0 and both signed heights:
multiply r^2*r^-2=1, product formula, then b<=L, yields
d(H-3L)<=V+2delta and the original star mR<=logB^2*budget.
RUN100 improved L and RUN101 peer join remain uncompiled, not accepted
by this receipt. No whole-RH proof, human assembly or root retirement.

Aggregate ERROR is specifically PermissionError for authenticated
native_graph, AFTER compile/axiom success. ZIP intake streams bytes into
fresh files without restoring executable permissions. Do not weaken
graph checks or treat workflow success as graph success. The new retained
extended archive is available (artifact 15262926063); use its exact
outer and inner digests, plus saved compiler and receipt bytes. Restore
that complete same-build archive INSTEAD of the old original tar, not
on top of a different build. Reuse original artifact only for its
authenticated 13 supplementary modules and graph inspector; RUN92
still checks their immutable receipts. Preflight both archives; no
source rebuild, no graph guard change, no Main import.
Validate exporter with the existing source/compile/link/core equivalence
and SHA256 checks BEFORE granting owner execute permission. Verify
unchanged hash after chmod. Recompile the 24s RUN91 source from the
accepted pin, then perform the unchanged six-root independent audit.
Retain old failed receipts. No new native execution/scan/prune in this
session. Connector JS checked three unique source edits, reversible
round-trip and nine missing/duplicate/already-changed controls.
RESUME HERE: inspect the new graph-only repair queue's actual
run92/six_root_comparison.json and run92_squared_star_results.json.
On six-root acceptance compile RUN100 in this same authenticated
extended workspace before peer joins; if failed, inspect first actual
diagnostic. HANDOFF integration/kernel/audit. RH OPEN.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import zipfile

import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as queue
import RUN97_C2_SEARCH_PATH_REPAIR as repair

HERE = Path(__file__).resolve().parent
OLD = HERE / "RUN92_C2_SQUARED_STAR_REPLAY.py"
EXT_URL = ("https://nightly.link/con123-gif/URT-Enhanced-v2.0/actions/runs/"
           "46131256694/compute-rh-compact-c2-path-repair-20261128.zip")
EXT_ZIP_SIZE = 895664915
EXT_ZIP_SHA = "9537ce0e511c9b8d8c649cf2682455c573559a946e301004db6df43061cb4912"
EXT_SIZE = 898515263
EXT_SHA = "8a41fb75b360cc6bbf7445c921d90c20c60510ff111a40d86bea79ba9e39d3f0"
RECEIPT_SHA = "b16b981032556e44bd2490a71480dc550cd4aa04944398a5cea71da8e1df1a15"
LOG_SHA = "b4ab85e5d4b5a8ef78b2a67332195c08cd1e3cd807ad9e7af5ca17b0fc476914"
OBJ_SHA = "43b73705c4daa31ccad233793dcd94a0df73ba09ad8f36633f325ea7e6d9bc93"

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def restore_extended(art, out):
    """Authenticate the exact prior extended build, without mixing tar files."""
    z = art / "run102_extension.zip"
    tar = art / "run102_extended_original.tar.zst"
    supplied = os.environ.get("RUN102_EXTENSION_ZIP")
    if supplied:
        z = Path(supplied).resolve()
    else:
        with (out/"extension_download.log").open("w") as log:
            subprocess.run(["curl","--fail","--location","--retry","2",
                "--max-time","1500","-o",str(z),EXT_URL],
                stdout=log,stderr=subprocess.STDOUT,timeout=1800,check=True)
    require(z.stat().st_size==EXT_ZIP_SIZE and queue.digest(z)==EXT_ZIP_SHA,
            "wrong extended outer archive")
    prefix = "job/outputs/run92/"
    with zipfile.ZipFile(z) as f:
        def entry(name):
            xs = [i for i in f.infolist() if i.filename == prefix+name]
            require(len(xs)==1 and not xs[0].is_dir() and
                    not stat.S_ISLNK(xs[0].external_attr >> 16),
                    "missing/duplicate/unsafe extended archive member "+name)
            return xs[0]
        def read_checked(name, sha, limit):
            i = entry(name)
            require(i.file_size <= limit, "oversized receipt member")
            raw = f.read(i)
            require(hashlib.sha256(raw).hexdigest()==sha,"changed "+name)
            return raw
        receipt_raw = read_checked("run92_squared_star_results.json",RECEIPT_SHA,100000)
        receipt = json.loads(receipt_raw)
        log = read_checked("C2SquaredStarMinimal.log",LOG_SHA,100000)
        obj = read_checked("C2SquaredStarMinimal/C2SquaredStarMinimal.olean",OBJ_SHA,2000000)
        c = receipt["steps"]["C2SquaredStarMinimal"]
        require(receipt["new_Lean_execution"] and
            not receipt["all_requested_checks_ok"] and not receipt["full_RH_replay"] and
            receipt["artifact_module_objects_authenticated"]==13 and
            receipt["steps"]["restore_original"]["returncode"]==0 and
            receipt["steps"]["extend_original"]["returncode"]==0 and
            c["returncode"]==0 and c["axiom_audit_ok"] and c["guard_observed"] and
            c["object_sha256"]==OBJ_SHA and
            len(c["axioms"])==6 and
            all(set(v)=={"propext","Classical.choice","Quot.sound"} for v in c["axioms"].values())
            and "Permission denied" in receipt["failure"] and
            "native_graph" in receipt["failure"],"unexpected prior proof/graph receipt")
        require(receipt["extended_cache"]["sha256"]==EXT_SHA and
            receipt["extended_cache"]["bytes"]==EXT_SIZE and
            receipt["extended_cache"]["pin"]==queue.PIN,
            "wrong extended build provenance")
        i = entry("extended_original.tar.zst")
        require(i.file_size==EXT_SIZE,"wrong extended tar size")
        with f.open(i) as src, tar.open("xb") as dst:
            shutil.copyfileobj(src,dst,length=1024*1024)
        require(tar.stat().st_size==EXT_SIZE and queue.digest(tar)==EXT_SHA,
                "wrong extended tar digest")
    if not supplied:
        z.unlink()
    (out/"previous_checked_compile.json").write_bytes(receipt_raw)
    (out/"previous_checked_compile.log").write_bytes(log)
    (out/"extension_intake.json").write_text(json.dumps({
        "artifact_id":15262926063,"outer_sha256":EXT_ZIP_SHA,
        "inner_sha256":EXT_SHA,"prior_olean_sha256":OBJ_SHA,
        "prior_kernel_checked":True,"prior_graph_checked":False,
        "full_RH_replay":False},indent=2)+"\n")
    return tar

def authorize_exporter(directory, out):
    from prepare_native_graph_exporter import validated_executable
    binary, manifest = validated_executable(directory)
    require(binary.is_file() and not binary.is_symlink(),"unsafe native graph executable")
    before = stat.S_IMODE(binary.stat().st_mode)
    binary.chmod(before | stat.S_IXUSR)
    after = stat.S_IMODE(binary.stat().st_mode)
    require(after == before | stat.S_IXUSR and os.access(binary,os.X_OK)
            and queue.digest(binary)==manifest["executable_sha256"],
            "native exporter permission/digest repair failed")
    (out/"graph_permission_audit.json").write_text(json.dumps({
        "before":oct(before),"after":oct(after),
        "sha256":manifest["executable_sha256"],
        "source_and_core_receipts_checked":True},indent=2)+"\n")

EDITS = [
    ('step("restore_original",["tar","--zstd","-xf",cache,"-C",root],900)',
     'extended=restore_extended(art,out)\n        step("restore_original",["tar","--zstd","-xf",extended,"-C",root],900)'),
    ('        if missing:\n            need(a.extend_original,"missing original imports; use --extend-original in shared workspace")\n            step("extend_original",["lake","build",*["+"+m+":olean" for m in missing]],14400)',
     '        preflight(root,env,out)\n        need(not missing,"authenticated extension incomplete; refuse cold build")'),
    ('        need(all(Path(x).exists() for x in native_path.split(os.pathsep) if x),"invalid fresh Lean path")',
     '        native_path=normalize_path(native_path,root,env["LEAN_SYSROOT"],out/"fresh_path_audit.json")\n        authorize_exporter(value/"earlier/native_exporter",out)')
]

def patch(raw):
    s=raw
    for a,b in EDITS:
        require(s.count(a)==1 and b not in s,"nonunique immutable repair anchor")
        s=s.replace(a,b,1)
    back=s
    for a,b in reversed(EDITS):
        require(back.count(b)==1,"nonunique repaired anchor")
        back=back.replace(b,a,1)
    require(back==raw,"nonreversible repair")
    return s

def main():
    require(queue.blob(OLD)=="d4d34e0e158cff60a2a109f352920e009afd518b",
            "changed RUN92")
    raw=OLD.read_text()
    source=patch(raw)
    for a,b in EDITS:
        for bad in (raw.replace(a,""),raw.replace(a,a+"\n"+a),raw.replace(a,b)):
            try:
                patch(bad)
            except RuntimeError:
                pass
            else:
                raise RuntimeError("negative control accepted")
    if sys.argv[1:]==["--self-test"]:
        print("RUN102 source repair controls: three reversible, nine rejected")
        return
    if "--artifact" not in sys.argv:
        queue.DRIVER=Path(__file__).resolve()
        queue.main()
        return
    exec(compile(source,str(OLD),"exec"),{
        "__name__":"__main__","__file__":str(OLD),
        "restore_extended":restore_extended,"preflight":repair.preflight,
        "normalize_path":repair.normalize_path,"authorize_exporter":authorize_exporter})

if __name__=="__main__":
    main()
