#!/usr/bin/env python3
"""RUN132: exact same-q caller staging, not a kernel receipt.
Pinned compact source 72fead102f663d5c7a407964a13dc0cf9d977207.
Run from any directory: python this_file.py --out /tmp/run132-stage
Read manifest.json; compile these two replacements UNDER THEIR EXISTING MODULE
NAMES in the shared authenticated build, then rebuild all downstream objects.
Do not mix old oleans with the replacement source. Preserve RUN109/RUN119
receipts and original sources. No registry/Lean invocation by this script.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARENT = "Run119ConfluentA2B4PairedC"
SOURCES = [
    ("math/2026-11-28_RUN116_HYBRID_INDEX_DIAGNOSTIC_REPAIR.lean",
     "c6ca847357c5bb9db54507afaa646ea1910213b7", "URTHybridIndexJunction",
     [("D.finrank_rows_ne_zero.pos", "D.finrank_rows_ne_zero_run122.pos"),
      ("Data.run90_squared_witness_integral_forms_long i big I short",
       "Data.editor128_paired_relative_C i big I short")],
     [("Data.finrank_rows_ne_zero","Data.finrank_rows_ne_zero_run122"),
      ("Data.run90_squared_witness_integral_forms_long","Data.editor128_paired_relative_C")]),
    ("audit/2026-11-29_COMMON_Q_SHORTNESS_PREFIX_SPLIT.lean",
     "8baecc7249749355a1d61be3a29bb2a7a1d2d090", "URTCommonQSplit",
     [("URTCommonQNormalizationTransport", "URTCommonQFixedTailHybrid"),
      ("D.span_short_ramifiedColumns,", "D.run111_span_short_ramifiedColumns,")],
     [("Data.span_short_ramifiedColumns","Data.run111_span_short_ramifiedColumns")]),
]

def blob(b):
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()

def exact(s, old, new):
    if s.count(old) != 1 or new in s:
        raise ValueError("non-unique or already changed anchor: " + old)
    t = s.replace(old, new, 1)
    if t.replace(new, old, 1) != s:
        raise ValueError("non-reversible source substitution")
    return t

def type_guard(pairs, name):
    lines = ["\nopen Lean in", "run_cmd do"]
    for a,b in pairs:
        lines += [
            f"  let a ← getConstInfo `{a}",
            f"  let b ← getConstInfo `{b}",
            "  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type",
            "  unless same && a.levelParams == b.levelParams do",
            f'    throwError "RUN132 supplier type mismatch: {a}"',
        ]
    lines += [f'  logInfo "RUN132_{name}_SUPPLIER_TYPES_OK"']
    return "\n".join(lines)+"\n"

TERMINAL = r'''import URTRun131RankStar
import Run119ConfluentA2B4PairedC
open Lean

set_option debug.skipKernelTC false
set_option maxHeartbeats 0

private def run132Transport (old fresh src dst : Name) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old
    | throwError "RUN132 original is not a theorem"
  let a ← getConstInfo src
  let b ← getConstInfo dst
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch"
  let cs := orig.value.getUsedConstants
  unless cs.contains src && !cs.contains dst &&
      !orig.type.getUsedConstants.contains src do
    throwError "RUN132 expected proof-only edge missing"
  let v := orig.value.replace fun e =>
    match e with
    | .const n us => if n == src then some (.const dst us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := v })
  let .thmInfo checked ← getConstInfo fresh
    | throwError "RUN132 missing transported theorem"
  let nc := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.value == v &&
      nc.contains dst && !nc.contains src do
    throwError "RUN132 transport receipt mismatch"
  logInfo m!"RUN132_TRANSPORT_OK {fresh}"

run_cmd do
  run132Transport `run119_a2_b4_paired_relative_primeError
    `run132_same_q_primeError `run119_a2_b4_paired_relative_star `urt_run131_hybrid_star
  run132Transport `run119_a2_b4_paired_relative_right_half
    `run132_same_q_right_half `run119_a2_b4_paired_relative_primeError `run132_same_q_primeError
  run132Transport `run119_a2_b4_paired_relative_zeta_line
    `run132_same_q_zeta_line `run119_a2_b4_paired_relative_right_half `run132_same_q_right_half
  logInfo "RUN132_SAME_Q_TERMINAL_GUARDS_OK"

#print axioms run132_same_q_primeError
#print axioms run132_same_q_right_half
#print axioms run132_same_q_zeta_line
'''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    out = ap.parse_args().out
    staged = {}
    for path, pin, module, edits, pairs in SOURCES:
        b = (ROOT / path).read_bytes()
        if blob(b) != pin:
            raise ValueError("pinned source differs: "+path)
        s = b.decode()
        for old,new in edits:
            s = exact(s,old,new)
        # Imports precede every command; parent includes accepted A2/B4/C.
        s = "import "+PARENT+"\n"+s+type_guard(pairs,module)
        staged[module+".lean"] = s
    staged["Run132SameQTerminal.lean"] = TERMINAL
    out.mkdir(parents=True,exist_ok=True)
    manifest = {"status":"PREPARED_NOT_COMPILED","parent_run":46232195227,
                "baseline_run":46167991747,"files":{},
                "rebuild_order":[
                    "accepted RUN119 and RUN128 compatible shared context",
                    "URTHybridIndexJunction (replacement)",
                    "RUN128 downstream canonical normalization/fixed-tail stages",
                    "URTCommonQSplit (replacement)",
                    "URTLevelScalarNormRepair","URTLevelDirection","URTActualQMargin",
                    "URTActualPrimeGauge","URTActualTailBudget",
                    "URTNestedHybridFamily","URTSameQRankFamilyJunction",
                    "URTRun131RankStar","Run132SameQTerminal"],
                "terminal":"run132_same_q_zeta_line",
                "required_audit":"kernel + standard axioms + constructor-inclusive graph; preserve RUN109 and RUN119 controls; measure surviving original paths"}
    for name,s in staged.items():
        b=s.encode()
        (out/name).write_bytes(b)
        manifest["files"][name]=blob(b)
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")

if __name__ == "__main__":
    main()
