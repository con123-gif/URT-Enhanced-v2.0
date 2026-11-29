#!/usr/bin/env python3
"""29 November 2026: exact continuation of RUN132, not native accepted.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Actual 46271124743 status 1298b0b10fc93f049adf76735464c8d6aecb285a:
error rc1, 945.28s, 14:24:27 UTC. Artifact 15314572868 opened directly.
Compiler JSON SHA256 f00b717661a8917402274ee30d361c3f09ea7802c2e69563fb9f08eaee32c00b;
nested log 002a3e24eb67c1375d818c328f82ea7a57e9936ee9c19aa03c8a6b4c08530c75;
nested source 0382cbfcd18c24f507b752da362a33cc7a094e89bab3704790306cb739df4f28.
39/40 steps exit zero, 38 guard/axiom accepted. Tail reconfirmed
12.35s, same object SHA256 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e.
Nested 13.75s fails at line 57:19, unexpected '(' in mixed existential
binders; context confirms subtype composition, injectivity and span proof
elaborated. Three nested probes still contain sorryAx. No terminal graph.
Adaptive selection: retain accepted tail, reject reopening span transport,
changing universe, or increasing timeout. Split the existential into two
typed binders. Same statement, exact witness, same consumer and guard.
Actual sandbox byte tests: old blob, unique replacement, reversible,
public header and downstream suffix unchanged, two negative controls
(absent and duplicated old substring). New source blob below. No local Lean
or native reduction-engine run; candidate remains unverified.
"""
from pathlib import Path
import RUN132_NESTED_UNIVERSE_REPAIR as parent

q = parent.q
OLD = "∃ k (z' : Fin k → ↥W),"
NEW = "∃ k : ℕ, ∃ z' : Fin k → ↥W,"

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "1735ed6be6dcb5b737065122fa7f02ef38ae69f9", "parent drift")
    parent.configure()
    matches = [i for i, s in enumerate(q.STAGES) if s["module"] == "URTNestedHybridFamily"]
    q.req(len(matches) == 1, "nested stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = Path(__file__).resolve().parent.parent / stage["path"]
    q.req(q.queue.blob(src) == "4510e7fb08a2ced47d0303fa7b702eb11a9052e7", "actual failed source drift")
    old = src.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "binder drift")
    new = old.replace(OLD, NEW, 1)
    q.req(new.replace(NEW, OLD, 1) == old, "nonlocal change")
    q.req(old.split("  classical")[0] == new.split("  classical")[0], "header changed")
    q.req(old.split("/-- Exact family existence")[1] == new.split("/-- Exact family existence")[1], "consumers changed")
    q.req(stage["guard"] == "URT_HYBRID_FAMILY_GUARDS_OK" and stage["probes"] == ["urt_nested_short_basis","Data.urt_hybrid_family_of_sets","Data.urt_hybrid_star_of_sets"], "probe drift")
    src.write_text(new, encoding="utf-8")
    q.req(q.queue.blob(src) == "6323b96b2d2140e01bdd393983e96a9804cdb7e5", "repaired source drift")
    q.STAGES[i] = dict(stage, sha=q.queue.blob(src))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line", "run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect compute/rh-compact-run132-nested-binder-repair-20261129/status.json
# and authenticated first nested/caller diagnostic or terminal masks. No duplicate.
# All human A1-C3 gaps remain OPEN. No retirement/general O(N) claim.
