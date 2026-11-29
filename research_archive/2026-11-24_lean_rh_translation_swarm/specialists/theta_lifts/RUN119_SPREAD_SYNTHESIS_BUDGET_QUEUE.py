#!/usr/bin/env python3
"""Theta RUN119 — bounded typeclass replay, NOT a new mathematical theorem.

29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Latest mission c894234c, spine 7cf93397, obligations ff05be6e and five
URT checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
Baseline 46167991747 three jobs success. Native relative endpoint
46206535867 recorded in live spine; not a human reconstruction.
Peers integration RUN127 same-q lexical split 79c0ce46, acceleration
RUN116 5a4bc8a9, URT RUN120 df3c6d42 finite mean; no duplicate work.

Actual RUN118 action 46211806670 outer success but status error (blob
1ddb89f9), inner 71f4ecb4: mass kernel exit 0, spread_kernel exit 1.
Mass log 653d344a has both exact mass guards and only standard axioms.
Spread log 13e6fb1c: first error at generated source b3b68513 line 101:21
(finrank_mono): Module.Finite C of nested comap, deterministic TYPECLASS
heartbeat limit 20000. The later sorryAx guard is a consequence.
Previous statement-domain failures no longer appear. No spread accepted.

Dynamic choice: preserve recovered native proposition and original proof
body, do not retry scalar-map type annotations or recompute arithmetic
mathematics. Native project lakefile.toml blob 171c6a3a sets
maxSynthPendingDepth=3, maxHeartbeats=4000000. Our standalone candidate
had maxHeartbeats=0 but not the native synthesis-depth option; the separate
typeclass heartbeat limit remains 20000. Restore maxSynthPendingDepth=3
locally and raise the independent synthesis budget to finite 400000 only
for the failing conditional declaration. Do not set skipKernelTC or
permit sorryAx; full exact-type and five-root guard unchanged.
If still blocked, backtrack to explicit finite-dimensional instance
for the ambient D.Column and its submodule at the precise finrank_mono
application; do not alter the mathematical conclusion or use the old
proof as supplier. Trace supplier remains a peer-owned alternative.

Same exact premise hMass : D.rowDim <= Nat.card D.G *
D.filling.besselDegree * mass D.E D.r; same D,c unit, IsSpread type and
body as source FillingTheorem.lean 801448ae apart from accepted mass
supplier. No mathematical premises changed. Source repair tested in
connector JS on actual failed generated source b3b68513: one exact anchor,
2 inserted option lines, 3/3 missing/duplicate/already-patched controls
rejected; exact reverse. No native Lean run in this session. Not a new
rh_prune or rh_auto execution, no general O(N) discovery or graph retirement.
Reuse authenticated cache and inherited five-root guard rather than
separate cold build. All failed sources and receipts preserved.

RESUME HERE: inspect compute/rh-compact-theta-spread-synth-20261129/
outputs/mass/run113.json and spread_kernel.log; if kernel and graph
accepted, propagate actual spread to enough_forms; if first error
remains Module.Finite, explicitly supply the finite ambient/submodule
instance at finrank_mono. HANDOFF integration/kernel/audit.
"""
from pathlib import Path
import RUN117_SPREAD_EXPLICIT_DOMAIN_QUEUE as base
import RUN118_SPREAD_NATIVE_TYPE_QUEUE as type_repair

HERE = Path(__file__).resolve().parent
OLD = "lemma Data.ramifiedColumns_fill_rows_of_mass_run115\n"
NEW = ("set_option maxSynthPendingDepth 3 in\n"
       "set_option synthInstance.maxHeartbeats 400000 in\n" + OLD)

def options_patch(raw):
    base.require(raw.count(OLD)==1 and NEW not in raw, "RUN119 options anchor")
    fixed=raw.replace(OLD,NEW)
    base.require(fixed.count(NEW)==1 and fixed.replace(NEW,OLD)==raw,
                 "RUN119 options roundtrip")
    return fixed

def repair_spread(raw):
    return options_patch(type_repair.repair_spread(raw))

def main():
    base.require(base.parent.blob(Path(base.__file__))==
                 "af74d1f10dffd635c3cc758b99266b8a16a829fa" and
                 base.parent.blob(Path(type_repair.__file__))==
                 "86e9170540a42ca7780309dd37c9fa497ca1bf10",
                 "RUN119 changed inherited source")
    raw=(HERE/"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean").read_text()
    prior=type_repair.repair_spread(raw)
    fixed=options_patch(prior)
    for bad in (prior.replace(OLD,"",1),prior.replace(OLD,OLD+OLD,1),fixed):
        try:
            options_patch(bad)
        except RuntimeError:
            continue
        raise RuntimeError("RUN119 damaged source accepted")
    base.repair_spread=repair_spread
    base.SELF=Path(__file__).resolve()
    for edit in base.EDITS:
        edit[1]=edit[1].replace("RUN117 explicit-domain five-root",
                               "RUN119 bounded synthesis five-root")
    base.main()

if __name__=="__main__":
    main()
