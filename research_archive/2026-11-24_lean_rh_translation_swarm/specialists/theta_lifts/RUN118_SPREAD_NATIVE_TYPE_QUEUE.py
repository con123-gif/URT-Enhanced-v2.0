#!/usr/bin/env python3
"""Theta RUN118 — native proposition-type recovery, NOT a proof import.

29 November 2026. Source pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Current mission c894234c, spine 9740bf58, ledger ff05be6e and five URT
checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
Baseline 46167991747 jobs completed success; joined endpoint preserved.
Actual RUN117 action 46208464883, status 38460125, inner 631e5481,
compiler log 98ddaf6c: mass returncode 0, spread returncode 1.
Both explicit scalar map annotations still leave upstream semilinear
composition domain/ring-hom metavariables unresolved at lines 80/102.
Subsequent missing names and sorryAx are consequences; no spread accepted.

Dynamic choices: retrying scalar-only typing has now failed twice;
recomputing the mass bound has no new value (already accepted).
Weighted trace remains peer-owned and independent. Instead recover the
complete original proposition from the native declaration's type, once
per same-context statement. No invocation of the original proof in the
replacement proof body; term elaborator returns inferType, not e.
The original type comparison and old-proof dependency guards remain;
add a guard that the old proof cannot occur in the conditional type.
Unchanged hMass, mathematical proof body, row positivity and five roots.
This is a source repair, not new mathematics or kernel acceptance.
Connector JS checked 4 source occurrences, exact reversal, and rejected
7 missing/duplicate/already-patched controls on blob 613344d3.
No new local Lean execution; no O(N) general discovery or dependency retirement.

RESUME HERE: inspect compute/rh-compact-theta-spread-type-20261129/
outputs/mass/run113.json and spread_kernel.log. If accepted, use the
five-root audit and propagate to enough_forms. If not, inspect the first
error in elaborator or actual proof body; do not relax premises/guards.
HANDOFF integration/kernel/audit. Keep baseline and schedule intact.
"""
from pathlib import Path
import RUN117_SPREAD_EXPLICIT_DOMAIN_QUEUE as prior

HERE = Path(__file__).resolve().parent
EDITS = [
  [
    "IsSpread (D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ (c.1 • D.ramifyingOp .univ)) (D.b ^ 2)⁻¹",
    "thetaSpreadType% D c",
    2
  ],
  [
    "open Filling Module Submodule\nvariable {P} (D : Data P) (c : ℂˣ)",
    "open Filling Module Submodule\nvariable {P} (D : Data P) (c : ℂˣ)\n\n-- Elaborate the proposition from the exact native declaration's type.\n-- The returned expression is a proposition, NOT the existing proof.\nopen Lean in\nelab \"thetaSpreadType%\" d:term:max c:term:max : term => do\n  let e ← Elab.Term.elabTerm (← `(Data.ramifiedColumns_fill_rows $d $c)) none\n  Elab.Term.synthesizeSyntheticMVarsNoPostponing\n  instantiateMVars (← Meta.inferType e)\n",
    1
  ],
  [
    "  let ds := cv.getUsedConstants",
    "  let ds := cv.getUsedConstants\n  let ci ← getConstInfo ``Data.ramifiedColumns_fill_rows_of_mass_run115\n  unless !ci.type.getUsedConstants.contains ``Data.ramifiedColumns_fill_rows do\n    throwError \"THETA118 old proof leaked into conditional statement\"",
    1
  ]
]

def repair_spread(raw):
    fixed=raw
    for old,new,n in EDITS:
        prior.require(fixed.count(old)==n and new not in fixed,"RUN118 type anchor")
        fixed=fixed.replace(old,new)
    back=fixed
    for old,new,n in reversed(EDITS):
        prior.require(back.count(new)==n,"RUN118 inverse anchor")
        back=back.replace(new,old)
    prior.require(back==raw,"RUN118 type roundtrip")
    return fixed

def main():
    prior.require(prior.parent.blob(Path(prior.__file__))=="af74d1f10dffd635c3cc758b99266b8a16a829fa",
                  "changed RUN117 parent")
    raw=(HERE/"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean").read_text()
    fixed=repair_spread(raw)
    for old,new,n in EDITS:
        for bad in (raw.replace(old,"",1),raw.replace(old,old+old,1)):
            try:
                repair_spread(bad)
            except RuntimeError:
                continue
            raise RuntimeError("RUN118 damaged source accepted")
    prior.repair_spread=repair_spread
    prior.SELF=Path(__file__).resolve()
    for edit in prior.EDITS:
        edit[1]=edit[1].replace("RUN117 explicit-domain five-root", "RUN118 exact native proposition five-root")
    prior.main()

if __name__=="__main__":
    main()
