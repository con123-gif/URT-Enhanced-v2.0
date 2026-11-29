# RUN100 — exact terminal audit of the level-forward supplier chain
29 November 2026. PARTIAL: actual previous receipts and static proof bodies inspected; synthetic audit controls executed, no new Lean execution. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 1bcc460bf4a9049ab7897dba26b610ab463236ec; current spine/ledger and five URT checkpoints consulted.

## Actual blocker and selected route
RUN132 46241500852 status blob 0d0e63982cc5d25d85f5a9dc1f5aa4412b019b7b: error, exit 1, 4336.61 s, 09:25:36Z. Compiler receipt f5ee8bebdd0f2eb2b730dd5c2115f49612612680 contains 35 successful recorded steps including restore, 34 guarded/axiom-audited native phases. URTCommonQSplit log 4c9702d594faa62539da83069fd40e8e0cc29cf8 confirms both supplier-type and direct guards; URTLevelScalarNormRepair log c12596cf40704b201ac91d086ed58b357507ecc9 confirms five named standard-axiom results. URTLevelDirection exit 124, log 6616ebade14bec0eabf1d95b9a89506c8750b9cd only timeout. No tactic-specific failure. Bounded retry status and level log returned 404 at check; no new receipt, no duplicate replay. RUN109 job conclusions all success; preserve accepted RUN109/RUN119. 

Adaptive branch: abandon post-audit of nonexistent terminal graph and duplicate native job; merge the accepted scalar cap with peer's staged forward repair and follow exact actual tail consumers. Source pins checked:
- math/2026-11-28_RUN118_LEVEL_SCALAR_NORM_REPAIR.lean 001b342b3e7b40156ae21fa129ee5fa96d66371e
- structure/2026-11-29_RUN127_SPRINT_LEVEL_DIRECTION_TIMEOUT_REPAIR.lean 4cb36a4600f7aa768b6231b251e61e9fee756101
- integration/2026-11-29_RUN129_ACTUAL_PRIME_GAUGE_JUNCTION.lean 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c
- integration/RUN132_BOUNDED_LEVEL_REPAIR.py be4abad7577eae307deab2077ddc44557efb17bb
- integration/RUN132_SHARED_REPLAY.py bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4
All 12 actual proof-body reference anchors checked (not comment/guard strings):
- Data.urt_scalar_diag_gauge → D.urt_tableau_weight_sum_le
- Data.urt_scalar_diag_integral → D.urt_scalar_diag_gauge
- Data.urt_fourier_scalar_cap → D.urt_scalar_diag_integral
- Data.urt_fourier_scalar_cap → D.urt_fourier_integral_move
- Data.audit_level_scaled_fourier → D.urt_fourier_scalar_cap
- Data.audit_level_scaled_gauge → D.audit_level_scaled_fourier
- Data.audit_level_scaled_gauge → D.gaugeLe_Bmu_at_N
- Data.urt_actual_prime_gauge → D.audit_level_scaled_gauge
- Data.urt_actual_prime_gauge → G'.gaugeLe_pow_jetCeil_smul
- Data.urt_actual_prime_gauge → G'.gaugeLe_one
- Data.urt_integral_selected_tail → Data.audit_scaled_first_tail_of_exponents
- Data.urt_integral_selected_tail → D.urt_actual_prime_gauge
The retry's existing 18 additional terminal masks do not explicitly include these eleven lower level/prime suppliers. Direct guards already protect several links; the following independent terminal readout is complementary, not evidence of a missing edge in actual compiled mathematics. Do not ban the original determinant theorem globally: other legitimate prefix paths may retain it. Same q, p/place, good datum, actual integralRamified membership, coprime twists, scalar cap, finite-set margin/budget and every other premise remain.

## Post-audit executable delta (no new build)
Run once on the existing authenticated retry's root_membership.jsonl, after checking six-root order and complete native receipt. The terminal bit is 32. Use exact structured Name IDs, not joined dotted strings; e.g. a single name component containing a dot is distinct from two components. Missing, duplicate, or invalid matching rows must not pass. The existing graph closure/axiom guard and all 18 extra peer masks remain mandatory; this is an additional one-pass readout, no general O(N) proof-search claim.

```js
// Node: copy this block to a .mjs file; node file.mjs path/to/root_membership.jsonl
import { createReadStream } from "node:fs";
import { createInterface } from "node:readline";
const names = [
  "Data.urt_tableau_weight_sum_le",
  "Data.urt_scalar_diag_gauge",
  "Data.urt_scalar_diag_integral",
  "Data.urt_fourier_integral_move",
  "Data.urt_fourier_scalar_cap",
  "Data.audit_level_scaled_fourier",
  "Data.audit_level_scaled_gauge",
  "Data.gaugeLe_Bmu_at_N",
  "Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul",
  "Data.IsGoodDatum.gaugeLe_one",
  "Data.audit_scaled_first_tail_of_exponents"
];
const id = n=>n.split(".").map(s=>["s",s]);
const key = x=>JSON.stringify(x);
function inspect(rows,names,bit=32){
 const wanted=new Map(names.map(n=>[key(id(n)),n]));const seen=new Map();
 for(const row of rows){const n=wanted.get(key(row.id));if(n===undefined)continue;
  if(seen.has(n))throw Error("duplicate exact ID "+n);
  if(!Number.isInteger(row.root_mask)||row.root_mask<1||row.root_mask>63)throw Error("invalid mask "+n);
  seen.set(n,row.root_mask);
 }
 return Object.fromEntries(names.map(n=>[n,seen.has(n)&&Boolean(seen.get(n)&bit)]));
}
const wanted=new Set(names.map(n=>key(id(n))));
const rows=[];
for await(const line of createInterface({input:createReadStream(process.argv[2]),crlfDelay:Infinity})){
  if(!line.trim())continue;
  const row=JSON.parse(line);
  if(wanted.has(key(row.id)))rows.push(row);
}
const checks=inspect(rows,names);
console.log(JSON.stringify(checks,null,2));
if(!Object.values(checks).every(Boolean))process.exitCode=1;
```

Actual connector runtime test of inspect: clean all-terminal fixture accepted, {"missing":11,"parentOnly":11,"dottedAlias":11,"duplicate":11,"invalidMask":11} malformed or wrong-scope controls rejected. These are synthetic masks, NOT kernel graph mutations. Reproduce with one row per name (id(n), mask 32), remove each row, change each mask to 3, substitute a single dotted component, duplicate each row, and change each mask to 64. All eleven names confirmed absent from current explicit REQUIRED lists. No native rh_scan/rh_prune/rh_reduce/rh_auto/rh_auto_frontier executed this run. No mathematical supplier retired.

**Manuscript delta:** same-q short and prefix locally verified; scalar level payment locally verified; the forward Fourier linearity and actual prime gauge/tail/rank not yet accepted in the preferred shared terminal. Human primitive A1–C3 remain OPEN. The level repair requires no preimage: for A=F^(rho+1), c=N^((rho+2)fa), A(c phi)=c A(phi) with the same integral ramified phi, then apply the native gauge at that very scaled column. This is the existing canonical argument, not a competing variant.

**RESUME HERE:** inspect bounded retry's actual status and first level diagnostic; if a complete authenticated six-root graph exists, execute the eleven exact-ID checks above alongside peer's 18 masks and frozen parent comparison. If any fails, find the first actual surviving or missing path before changing the manuscript. Otherwise retain open status and use the concrete diagnostic, not another cold replay. HANDOFF TO integration, audit, editor.
