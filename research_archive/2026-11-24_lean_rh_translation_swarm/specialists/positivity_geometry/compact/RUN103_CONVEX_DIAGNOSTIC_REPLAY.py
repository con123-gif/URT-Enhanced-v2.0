#!/usr/bin/env python3
"""RUN103: repair actual RUN100 elaboration errors, not a new proof premise.

Original failed run 46144048467, receipt d2ab213ce62c4e60ff1de5c0b8a99f252b21e56a.
Compiler exit 1 and sorryAx in convexSystem; original caller probes exit 0.
No claims of native success for the repaired candidate. The prior native
runner builds only EichlerFlag and audits all three helper axioms,
two original probes, error diagnostics and the negative control.
Keep the original failure receipt on cathedral-research-state.
RESUME HERE: inspect compute/rh-compact-b3-convex-diagnostic-repair-20261128/
outputs/convex_receipt.json and convex_compile.log; if accepted, compile
the exact RUN102 caller (or its direct-sum fallback) against GlobalSieve.
If rejected, repair the first actual diagnostic; do not change hypotheses.
HANDOFF integration / Landau / audit. RH OPEN.
"""
import argparse
import json
from pathlib import Path
import RUN100_CONVEX_LEAF_REPLAY as prior

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / "2026-11-28_CONVEX_SIEVE_SYSTEM.lean"
REPAIRED = HERE / "RUN103_CONVEX_SIEVE_REPAIRED.lean"
ORIGINAL_BLOB = "2e7d8b0c0cc25ae3308674176544d8bebb418d8f"
REPAIRED_BLOB = "7a94f8513bafd132918a737c9f8135230d7ba458"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--preflight", action="store_true")
    a = p.parse_args()
    out = a.out.resolve()
    prior.native.require(prior.native.git_blob(ORIGINAL.read_bytes()) == ORIGINAL_BLOB,
                         "Original candidate changed")
    prior.native.require(prior.native.git_blob(REPAIRED.read_bytes()) == REPAIRED_BLOB,
                         "Repair candidate changed")
    prior.CANDIDATE = REPAIRED
    prior.BLOB = REPAIRED_BLOB
    try:
        prior.main()
    finally:
        receipt = out / "convex_receipt.json"
        if receipt.exists():
            r = json.loads(receipt.read_text())
            r["repair_of_run"] = 46144048467
            r["original_candidate_blob"] = ORIGINAL_BLOB
            r["repaired_candidate_blob"] = REPAIRED_BLOB
            r["proof_body_unchanged_relative_to"] = "repaired candidate, NOT failed original"
            r["changed_blocks"] = ["nonempty index", "finite integral linearity"]
            prior.native.dump(receipt, r)

if __name__ == "__main__":
    main()
