#!/usr/bin/env python3
"""Manager-approved single cached original-Main export; not a compression replay.
Original proof credit: Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Keep prepared integration driver immutable; explicitly bind the cache path in
the CHILD Python process (RUN128 environment defect). Direct mode approved for
unchanged original entry files only: Lake trace coverage is not established and
a cold build is prohibited. All cache/statement/axiom/closure gates remain.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import gzip
import shutil

HERE = Path(__file__).resolve().parent
SWARM = HERE.parent
sys.path.insert(0, str(SWARM / "specialists/character_boxes"))
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as cache
import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as extension

def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    driver = HERE / "2026-11-30_LITERAL_MAIN_CACHE_EXPORT.py"
    need(cache.blob(driver) == "1866c8cf98f6ec47b41580565e03e613451bcbb7", "integration driver drift")
    state = {"scope": "literal original Main baseline only", "verified": False,
             "matched_candidate_replayed": False, "human_assembly_verified": False,
             "steps": {}}
    def save():
        (out / "manager_literal_main_job.json").write_text(json.dumps(state, indent=2)+"\n")
    save()
    env = os.environ.copy()
    env.update(LEAN_NUM_THREADS="2", LEAN_ABORT_ON_PANIC="1")
    def step(label, cmd, cwd, limit):
        log = out / (label+".log")
        with log.open("w") as f:
            try:
                rc = subprocess.run(list(map(str, cmd)), cwd=cwd, env=env,
                    stdout=f, stderr=subprocess.STDOUT, timeout=limit).returncode
            except subprocess.TimeoutExpired:
                rc = 124
        state["steps"][label] = {"returncode": rc, "log_sha256": cache.digest(log)}
        save()
        need(rc == 0, "first failed phase: "+label)
    try:
        with tempfile.TemporaryDirectory(prefix="rh-original-main-") as tmp:
            w = Path(tmp)
            base, ext = w/"base.zip", w/"extension.zip"
            asset = w/"lean-4.35.0-linux.tar.zst"
            def download(label, url, dst):
                step(label, ["curl","--fail","--location","--retry","2",
                             "--max-time","1500","-o",dst,url], w, 1800)
            download("base_download", cache.URL, base)
            need(base.stat().st_size == cache.ZIP_SIZE and cache.digest(base) == cache.ZIP_SHA, "base artifact digest")
            download("extension_download", extension.EXT_URL, ext)
            need(ext.stat().st_size == extension.EXT_ZIP_SIZE and cache.digest(ext) == extension.EXT_ZIP_SHA, "extension artifact digest")
            download("lean_download", "https://github.com/leanprover/lean4/releases/download/v4.35.0/"+asset.name, asset)
            need(cache.digest(asset) == cache.RELEASE, "compiler release digest")
            step("lean_extract", ["tar","--zstd","-xf",asset], w, 900)
            asset.unlink()
            bin = w/"lean-4.35.0-linux/bin"
            env["PATH"] = str(bin)+os.pathsep+env["PATH"]
            repo = w/"grh"
            step("source_init", ["git","init","-q",repo], w, 60)
            step("source_fetch", ["git","fetch","--depth=1","https://github.com/lsernau/grh-lean.git",cache.PIN], repo, 600)
            step("source_checkout", ["git","checkout","--detach","FETCH_HEAD"], repo, 120)
            root = repo/"grh-compact"
            need((root/"lean-toolchain").read_text().strip() == "leanprover/lean4:v4.35.0", "toolchain pin")
            manifest = json.loads((root/"lake-manifest.json").read_text())
            need(any(x["name"]=="mathlib" and x["rev"]==cache.MATHLIB for x in manifest["packages"]), "Mathlib manifest pin")
            step("mathlib_cache", ["lake","exe","cache","get"], root, 4200)
            # Important: restore_extended reads os.environ of the child Python,
            # not the driver's copied environment for its own subprocesses.
            env["RUN102_EXTENSION_ZIP"] = str(ext.resolve())
            evidence = out/"literal"
            step("literal_original_export", [sys.executable,driver,
                 "--compact-root",root,"--lean-bin",bin,"--cache-zip",base,
                 "--extension-zip",ext,"--out",evidence,"--mode","direct"], w, 9600)
            receipt = json.loads((evidence/"literal_main_receipt.json").read_text())
            need(receipt["original_root_export_verified"] and receipt["cache_authenticated"], "missing original-root native gate")
            s = json.loads((evidence/"union_summary.json").read_text())
            h = s["mask_histogram"]
            rh = s["per_root"]["riemannHypothesis"]["nodes"]
            grh = s["per_root"]["New.grh"]["nodes"]
            need(set(h) <= {"1","3"} and h.get("3",0)==grh and h.get("1",0)+h.get("3",0)==rh==s["nodes"], "literal root subset invariant failed")
            state["subset_invariant"] = {"histogram":h,"rh":rh,"grh":grh}
            # Preserve full graph, not just counters. Compress losslessly only
            # after both independent root audits and the mask guard succeed.
            raw = evidence/"literal_main_union.jsonl"
            need(cache.digest(raw) == receipt["graph_sha256"], "raw graph digest drift")
            for f in (raw, evidence/"root_membership.jsonl"):
                target = f.with_suffix(f.suffix+".gz")
                with f.open("rb") as src, gzip.open(target,"wb") as dst:
                    shutil.copyfileobj(src,dst)
                with gzip.open(target,"rb") as src:
                    restored = hashlib.file_digest(src,"sha256").hexdigest()
                need(restored==cache.digest(f),"compressed evidence roundtrip")
                state.setdefault("archives",{})[target.name]={"raw_sha256":restored,"gzip_sha256":cache.digest(target)}
                f.unlink()
            state["verified"] = True
            save()
    except Exception as e:
        state["failure"] = str(e)
        save()
        raise

if __name__ == "__main__":
    main()
