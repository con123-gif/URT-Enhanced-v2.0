#!/usr/bin/env python3
"""RUN132 same-caller q margin repair; PREPARED, not native acceptance.
29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Actual receipt 46252593895: level passed, first failed q margin.
Preserve original statement, guards, frozen parents and terminal masks.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
from pathlib import Path
import RUN132_FIXED_INSTANCE_REPLAY as fixed

HERE = Path(__file__).resolve().parent
q = fixed.q
OLD = "(fun _ ↦ (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p))"
NEW = """(fun h ↦ by
        have hsmall : (p : ℝ) < D.x₁ := by
          simpa [Nat.lt_ceil] using (Finset.mem_range.mp (Finset.mem_filter.mp h).1)
        have := D.hasLogUpper_of_le_of_nonneg hsmall.le
        exact (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p))"""

def configure():
    q.req(q.queue.blob(Path(fixed.__file__)) == "ec5baa2333e80f1a7dab95323886d1bdcf9a847e", "fixed driver drift")
    fixed.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTActualQMargin"]
    q.req(len(matches) == 1, "unexpected margin stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "8920a05cf32a068522dac6d3990fa1dc9f0fd8d0", "margin source drift")
    q.req(stage["guard"] == "ACTUAL_Q_MARGIN_GUARDS_OK" and stage["probes"] == ["Data.audit_actual_prime_margin_from_source"], "margin guard drift")
    old = src.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "callback drift")
    repaired = old.replace(OLD, NEW, 1)
    q.req(repaired.replace(NEW, OLD, 1) == old, "nonlocal change")
    q.req(old.split("open Lean in\nrun_cmd do")[1] == repaired.split("open Lean in\nrun_cmd do")[1], "audit changed")
    q.req(old.split(" := by\n  classical")[0] == repaired.split(" := by\n  classical")[0], "statement changed")
    dst = HERE / "_RUN132_STAGED" / "URTActualQMargin.lean"
    dst.write_text(repaired, encoding="utf-8")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line", "run119_a2_b4_paired_relative_zeta_line"], "frozen root drift")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()
