#!/usr/bin/env python3
"""RUN130 — A1 replay intake repair, 29 November 2026.

Manager board 19c2c018e6ba2d41db877bf2136b8b161ce088fd; mission
0ff8999d0e5ed97c446c0e76828f76d4077c9502; ledger
5a734696e4e4bc3398509fe3d594f92a2b6141f7. Read live spine, protocol
and five lightning checkpoints. Follow RUN129 exact mathematical
audit, not another determinant variant. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau,
Claude and collaborators.

Frozen native RUN109 46167991747 retained. Distinct A1 RUN126
46251980030 previously failed; no replacement accepted. Shared
46271124743 pick succeeded, run in progress when queried this
cycle. Do not dispatch, register a duplicate job, or alter workflows.

Connector preflight actually executed on fetched UTF-8 bytes:
14/14 checks, including independent Git blob SHA1 for driver,
caller, three parent drivers; known SHA1 control; exact reverse
substitution, preserved 900s bound and tstack, three markers,
accepted bad-block pin and original-type/axiom guards; missing,
duplicated and already-replaced anchor controls rejected.
Patched driver Git blob 7288b90245119a0e8061abd0ce95258293eb0fc3.
No Lean process or native scan executed in this run.
The wrapper itself is prepared for integration; its default action
is strictly read-only preflight, including during archive sweeps.

Adaptive search: stale driver hash blocks entry to compiler;
substitute only that hash, preserve original guard machinery and
parent chain. Recompute frontier: local caller replay now executable
subject to authenticated cache and shared queue availability.
Reject repeated Smith derivations, relaxed pins, increased
heartbeats, and duplicate shared builds. No graph retirement or
general O(N) proof-search claim.

Mathematics retained from RUN129: A=K diag(q) P; same bad subtype L
for residue rank and determinant. W=K diag(d) K^-1 with d_i=a on
good indices, az on L; image in im(A)+z O^E; determinant a^|E| z^|L|.
Requires original valuation-ring, nonzero a, split injection,
congruence, collision, rank, depth and projector premises.
The original nonzero HasType caller consumes precisely this budget.
No new mathematical claim; A1 human proof remains open.

RESUME HERE: integration, once manager authorizes shared compute,
run this file with --execute --out <fresh-output-path> and the
existing authenticated --artifact-zip <path> when applicable.
Inspect first actual diagnostic, or require exit zero and all
three markers, exact HasType type/levels, direct references and
standard axiom guards. Then integrate Columns.hasType_markOperator
and request constructor-inclusive terminal audit. Do not count
preflight as a native PASS. Preserve all previous receipts.
"""
import hashlib
import json
import sys
from pathlib import Path

LANE = Path(__file__).resolve().parent
DRIVER = "RUN126_ACTUAL_CALLER_REPLAY.py"
CALLER = "COMPACT_RUN126_ACTUAL_HECKE_CALLER.lean"
OLD = b"b1c2daaf171c10479bd9df41a3dfccaf32a7913b"
NEW = b"0cb5d90fad3fce1ac86e3eb8c92ccffb85b61575"
PATCHED = "7288b90245119a0e8061abd0ce95258293eb0fc3"
PINS = {
    DRIVER: "4c96b4a2fd9239925e01481c152f96886b666a07",
    CALLER: NEW.decode("ascii"),
    "RUN121_BAD_BLOCK_REPAIR_REPLAY.py": "81c43373bc6dd4543f0fca514d3e6608038f3914",
    "RUN119_NATIVE_RANK_REPAIR_REPLAY.py": "4a58af8dd22b4cdd5b18781f10af70fdc0148bac",
    "RUN116_UNIT_COLLISION_REPAIR_REPLAY.py": "f43177073aa985b0a311bd5d04aca8e5bad1147d",
}
MARKERS = (
    b"RUN126_INDEX_WITNESS_DONE",
    b"RUN126_PAIRING_DONE",
    b"RUN126_ACTUAL_CALLER_GUARDS_OK",
)


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def replace_pin(raw):
    require(raw.count(OLD) == 1 and raw.count(NEW) == 0,
            "RUN130 caller pin anchor drift")
    changed = raw.replace(OLD, NEW, 1)
    require(changed.count(NEW) == 1 and changed.replace(NEW, OLD, 1) == raw,
            "RUN130 caller pin edit not exactly reversible")
    return changed


def preflight():
    data = {}
    for name, expected in PINS.items():
        raw = (LANE / name).read_bytes()
        require(blob(raw) == expected, "RUN130 changed input: " + name)
        data[name] = raw
    patched = replace_pin(data[DRIVER])
    require(blob(patched) == PATCHED, "RUN130 patched driver drift")
    for m in MARKERS:
        require(m in patched and m in data[CALLER], "RUN130 stage marker drift")
    require(b'root,900,False)' in patched and b'"--tstack=400000"' in patched,
            "RUN130 caller execution bound drift")
    require(b"b6c67578c55d0c74d36f3c794fd8c70d94d942cc" in patched,
            "RUN130 accepted bad-block pin drift")
    # Compile Python source only; this does not execute the replay.
    code = compile(patched, str(LANE / DRIVER), "exec")
    print(json.dumps({
        "scope": "RUN130 read-only caller intake",
        "input_blobs": PINS,
        "patched_driver_blob": blob(patched),
        "exact_reverse": True,
        "native_verified": False,
        "terminal_audit": False,
    }, sort_keys=True), flush=True)
    return code


def main():
    args = sys.argv[1:]
    if args and args[0] != "--execute":
        raise SystemExit("No dispatch by default; use no arguments for preflight, "
                         "or manager-authorized --execute followed by original arguments.")
    code = preflight()
    if not args:
        return
    # Original argument parser and nested globals are unchanged.
    # Keep the historical filename and identical directory for relative pins.
    sys.argv = [str(LANE / DRIVER), *args[1:]]
    exec(code, {"__name__": "__main__", "__file__": str(LANE / DRIVER),
                "__package__": None})


if __name__ == "__main__":
    main()
