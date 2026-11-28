#!/usr/bin/env python3
"""RUN107 — repair the actual RUN104 native import-closure failure, 28 Nov 2026.

Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION and recent peers f6d80e89,
abf54805, 5c4a2977: separate moment, convex sieve and filling proof-field
work. Do not duplicate their proofs or RUN106 staging.

Actual CI run 46157393340, status blob 36da97beebaeaf507d0dfea851cc19998f7ccf91:
3908.72 s, ERROR. Six-root receipt 82d6dda0779d5958719e401eebf995124210aa7c:
compile exit 1 in 2.92 s, no markers, no axiom or graph acceptance.
Compiler log blob b78f9444ad9fd7ad8f04c30facaf25ee5dbfbfdd:
"object file .../New/RealPlace/ComplexShells.olean ... does not exist".
Original three callers compiled with standard axioms (df3cd42a7262e28b575c0a6a3dbbfbc655b207f2).
This is an import-closure error BEFORE elaboration of the replacement,
not evidence against the restricted-depth inequality or its accepted
RUN101 one-prime supplier. Preserve all failed output and prior graphs.

Cause: RUN104 built only Moments; the accepted RHRun90Shells module
imports ComplexShells AND TopFloor, which are not guaranteed by that
target. Exact original imports checked:
RUN85 05820cda95cec8af0e7eb905dd22bcac8d75fbc6: LocalTheorem, StandardLevel,
Mathlib.Tactic, Lean; RUN90 0813311a1a745edc1e4ddc6a788df25df0b13f9c:
RHRun85, ComplexShells, TopFloor, Lean; RUN92 ff52060ebacc358f73fd5638731328529af84999:
RHRun90Shells, Lean. RUN101 generated FixedLines and RHRun92Callers.
Pinned upstream ComplexShells 351cfdf7fa54238f79b1b950c3532feef1f74f53,
TopFloor 9762970967aef90b3a4e025b7f2891d892c70111,
FixedLines a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9,
Moments ec2cb964ede0d5eeae41a077dc6dbfface9c0444.
ComplexShells imports LocalTheorem; TopFloor imports LocalTheorem and
StandardLevel. Build the union of original module targets, not Main,
not the four already accepted replacement modules. Check all six named
original objects before replacement elaboration. Reuse RUN104's immutable
receipt/object authentication and RUN103's exact-type proof transport,
six-root graph and guard checks unchanged.

Mathematics unchanged: t=floor(2k/3)+1 under original rank guards;
same local ENNReal suppression b^(-6k), same Haar factors, finite
product and sieve premises; no new mathematical hypothesis. No new
native Lean or rh_scan/prune/reduce/auto/frontier execution in this
preparation; no replacement kernel or graph PASS claimed. JS source
pin and import checks actually performed; Python command-selection
self-test is supplied, not executed in this turn.

RESUME HERE: inspect the actual run107 repair receipt and
multiplace/run103_multiplace_receipt.json in the repaired shared job.
Require three exact-type markers, six standard axiom reports and all
six-root graph guards; if not accepted, repair its first real diagnostic.
Only then compile RUN105/106 downstream. No full RH replay.
HANDOFF integration / audit / kernel. RH OPEN.
"""
from pathlib import Path
import sys
import RUN104_ACCEPTED_MULTIPLACE_QUEUE as prior

BASE = ["lake", "build", "+New.Filling.Moments:olean"]
MODULES = ("New.Filling.Moments", "New.RealPlace.ComplexShells",
           "New.Filling.TopFloor", "New.Filling.FixedLines",
           "New.RealPlace.LocalTheorem", "New.Filling.StandardLevel")
TARGETS = ["lake", "build", *("+" + n + ":olean" for n in MODULES[:4])]
PIN = "867ecf5d7b114f92899eb460f5ab6ca407a4b268"

def select(argv):
    return TARGETS[:] if list(argv) == BASE else list(argv)

def self_test():
    assert select(BASE) == TARGETS
    assert select(["lake", "build", "+New.Filling.BlockBound:olean"]) != TARGETS
    assert select(["lake", "env", "lean", "original_callers.lean"]) == ["lake", "env", "lean", "original_callers.lean"]
    assert len(set(TARGETS[2:])) == 4
    assert all("Main" not in n and "RHRun" not in n for n in TARGETS)
    print("RUN107 command-selection controls only; no Lean execution")

def main():
    if "--self-test" in sys.argv:
        self_test()
        return
    self_test()
    n = prior.native
    n.require(n.git_blob(Path(prior.__file__).read_bytes()) == PIN, "Changed RUN104 driver")
    base = n.step
    def step(argv, cwd, env, log, seconds):
        original = list(argv)
        patched = select(original)
        if original != BASE:
            return base(original, cwd, env, log, seconds)
        result = base(patched, cwd, env, log, max(seconds, 9000))
        root = Path(cwd) / ".lake/build/lib/lean"
        objects = {m: (root / (m.replace(".", "/") + ".olean")).is_file() for m in MODULES}
        n.dump(Path(log).parent / "run107_import_closure.json",
               {"old_build": original, "repaired_build": patched,
                "build_returncode": result["returncode"], "original_objects_present": objects,
                "replacement_compile_verified": False, "full_RH_replay": False})
        n.require(result["returncode"] == 0 and all(objects.values()),
                  "RUN107 original import closure incomplete")
        return result
    n.step = step
    try:
        prior.main()
    finally:
        n.step = base

if __name__ == "__main__":
    main()
