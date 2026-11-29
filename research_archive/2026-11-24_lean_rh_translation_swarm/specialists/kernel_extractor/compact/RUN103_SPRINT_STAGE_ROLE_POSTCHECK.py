#!/usr/bin/env python3
"""RUN103: executable stage-local proof-value postcheck for the one RUN132 caller chain.
29 November 2026. PREPARED native postcheck; not a new theorem, no Lean run in this lane.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Manager board eb3684a266003a2a433cd52628975fdbcacf71bf; mission
0ff8999d0e5ed97c446c0e76828f76d4077c9502; ledger f3f51831b1ffa0b5f49f6523f71385b82fd50082.
Read live spine, board, mission, obligations, five URT checkpoints and assigned RUN102.
Actual native receipt 46260554004, status 80bbace5b0dde5f8ce7d28d1065dd75a7eabfd4e,
persisted compute error, rc1; q-margin log ec4c41901300baf903b2233fb0af68b5cc6a964a
ACTUAL_Q_MARGIN_GUARDS_OK with standard three axioms; original allowedLoss VALUE
guard actually passed, so reject any role waiver. Gauge log
d14e3748fd55483142541bf751f7ae56b8c3b6eb ACTUAL_PRIME_GAUGE_GUARDS_OK,
both probes standard axioms. Tail log 24cb4dc210529968c425b54519c87fae298985fa
123:6 leaves nonsplit ifs at p=N; all three tail probes sorryAx.
RUN132_TAIL_BRANCH_REPAIR.py 9bdc4c7de786114b820cb285c4cc7028817473c8
already prepares ordered explicit if simplification; no duplicate patch or job.
Tail-repair persisted status unavailable (404) at this read; no native acceptance.
Both frozen RUN109 46167991747 and RUN119 46232195227 actual jobs reread success.
Outer job success alone is not proof acceptance (latest compute failed).

Adaptive choice: margin and gauge accepted locally -> no repeated fallback; tail
is the next live stage. Postcheck actual tail first, then family, then rank
when each authenticated compiled module exists. Never import a failed module.
Use 'all' once in completed rank environment if stage-local checks not already
run against that exact environment. One getUsedConstants per caller/value,
one axiom collection per caller; no repeated graph-wide rescans. Direct value
and statement-type roles kept distinct. Original stage guards and ALL prior 18
terminal masks, exact membership, constructor-inclusive graph, type checks and
axiom evidence remain mandatory; this cannot replace them. Missing direct
edge is an audit diagnostic, not a mathematical disproof or waiver. No cuts.

Usage (in authenticated shared workspace with existing LEAN_PATH/lake setup):
  python3 RUN103_SPRINT_STAGE_ROLE_POSTCHECK.py tail --out /tmp/RUN103Tail.lean
  lake env lean /tmp/RUN103Tail.lean
Use family or rank only after respective stages pass. Do not alter runner or
register duplicate jobs. The actual tail level repair keeps same D,q,E,S,
S-first precedence, finite U, xB cap and same integral columns. The raw ranks
retain v>0, d>0, scale, spread and same q; no independently selected family.

Source blobs consulted:
  margin: 05a9d2400e35e4e19b0eb8de99dc2124b23fe9bb
  gauge: 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c
  tail: 8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a
  family: f548f859c87069975ad2a2aeb07da7ecdfe00782
  rank: f212a090edb0aef061f68467c6d680295f4ea5e5
Actual connector JS verification: 32/32 exact caller body/type
leaf-token anchors present; each extracted between lemma header, := by and next
lemma/guard/print. Source checks only, not elaborated edges. No local Lean or
rh_scan/prune/reduce/auto/frontier, no actual new graph deletion, no general
O(N) proof discovery. All A1–C3 primitive human gaps remain OPEN.

RESUME HERE (integration): inspect persisted tail-branch repair receipt; on
success generate and execute tail postcheck in its authenticated environment,
then family/rank in their existing shared replay; if a check fails inspect the
actual term and retain the guard. Preserve frozen terminal controls and all
unresolved premises. HANDOFF manager/editor/audit. Verdict PARTIAL.
"""
import argparse
from pathlib import Path

GROUPS = {
  "margin": [
    [
      "Data.audit_actual_prime_margin_from_source",
      [
        "audit_native_exponent_cases",
        "Data.hasLogUpper_of_le_of_nonneg",
        "Data.le_loss",
        "Data.allowedLoss"
      ],
      [
        "Data.allowedLoss"
      ]
    ]
  ],
  "gauge": [
    [
      "Data.urt_actual_prime_gauge",
      [
        "Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul",
        "Data.audit_level_scaled_gauge",
        "Data.IsGoodDatum.gaugeLe_one"
      ],
      []
    ],
    [
      "Data.urt_integral_selected_tail",
      [
        "Data.urt_actual_prime_gauge",
        "Data.audit_scaled_first_tail_of_exponents"
      ],
      []
    ]
  ],
  "tail": [
    [
      "Data.urt_prime_J_le_x_allowedLoss",
      [
        "Data.le_loss",
        "Data.hasLogUpper_of_le_of_nonneg"
      ],
      []
    ],
    [
      "Data.urt_prime_J_weighted_budget",
      [
        "Data.urt_prime_J_le_x_allowedLoss",
        "Data.sum_allowedLoss_mul_log_le"
      ],
      []
    ],
    [
      "Data.urt_integral_selected_tail_budget",
      [
        "Data.audit_actual_prime_margin_from_source",
        "Data.urt_prime_J_weighted_budget",
        "Data.urt_integral_selected_tail"
      ],
      [
        "Data.allowedLoss"
      ]
    ]
  ],
  "family": [
    [
      "Data.audit_tail_of_image2",
      [
        "Data.urt_integral_selected_tail_budget"
      ],
      [
        "Data.allowedLoss"
      ]
    ],
    [
      "Data.audit_same_q_hybrid_star",
      [
        "Data.audit_tail_of_image2",
        "Data.audit_common_q_short_only",
        "Data.audit_common_q_prefix",
        "audit_span_same_q",
        "Data.urt_hybrid_star_of_sets"
      ],
      []
    ]
  ],
  "rank": [
    [
      "Data.urt_actual_nested_raw_ranks",
      [
        "urt_spread_weaken",
        "urt_spread_enclosing_rank",
        "exists_few_translates",
        "Data.ramifiedColumns_fill_rows_run122",
        "Data.finrank_rows_ne_zero_run122"
      ],
      []
    ],
    [
      "urt_run131_hybrid_star",
      [
        "Data.audit_same_q_hybrid_star",
        "Data.urt_actual_nested_raw_ranks"
      ],
      []
    ]
  ]
}
MODULES = {
  "margin": "URTActualQMargin",
  "gauge": "URTActualPrimeGauge",
  "tail": "URTActualTailBudget",
  "family": "URTSameQRankFamilyJunction",
  "rank": "URTRun131RankStar",
  "all": "URTRun131RankStar"
}

def quoted(name):
    return "``" + name

def name_array(names):
    return "#[" + ", ".join(map(quoted, names)) + "]"

def render(stage):
    groups = [g for gs in GROUPS.values() for g in gs] if stage == "all" else GROUPS[stage]
    rows = ",\n    ".join(
        "(" + quoted(caller) + ", " + name_array(values) + ", " + name_array(types) + ")"
        for caller, values, types in groups
    )
    return f"""import {MODULES[stage]}
import Lean

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let groups : Array (Name × Array Name × Array Name) := #[
    {rows}]
  for (caller, requiredValues, requiredTypes) in groups do
    let info ← getConstInfo caller
    let some proof := info.value? (allowOpaque := true) |
      throwError "RUN103 missing proof {{caller}}"
    let values := proof.getUsedConstants
    let types := info.type.getUsedConstants
    let axs ← collectAxioms caller
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN103 unexpected axiom {{caller}}"
    for supplier in requiredValues do
      unless values.contains supplier do
        throwError "RUN103 missing direct VALUE edge {{caller}} -> {{supplier}}"
    for supplier in requiredTypes do
      unless types.contains supplier do
        throwError "RUN103 missing direct TYPE edge {{caller}} -> {{supplier}}"
    logInfo m!"RUN103 audited {{caller}}"
  logInfo "RUN103_{stage.upper()}_ROLE_POSTCHECK_OK"

""" + "\n".join("#print axioms " + g[0] for g in groups) + "\n"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=MODULES)
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    # Refuse to overwrite any existing source or evidence.
    with a.out.open("x", encoding="utf-8") as f:
        f.write(render(a.stage))

if __name__ == "__main__":
    main()
