#!/usr/bin/env python3
"""RUN106: stage real Bessel branch separately, then join spread AND row positivity.

28 November 2026. SOURCE-MATCHED / PREPARED, not native verified.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and peer commits read. Acceleration
e9a1a957 isolates generic moment proof; editor 8a7dc40 derives row mass;
neither replaces the data-bearing Bessel producer. Do not duplicate them.

RUN104 actual state status and outputs/multiplace/run103_multiplace_receipt.json
both returned 404 on state branch. Not a failure or a PASS. Existing
accepted RUN101 FixedLines and sharper rank-budget evidence unchanged.

RUN94 source build timed out; its two real Bessel declarations do not
depend on its three unrelated finite-system/moment replacements.
RUN105 covers finite moment with the restricted-depth sieve and fused
B2. Importing the whole RUN94 module for RUN97 would still force old
finite stage and RUN98 explicitly names the old-depth RUN96 Fits.
This staging uses precisely the two real proof values from RUN94 and
the already-written same-witness theta helpers. It replaces one exact
identifier in RUN98 (reversible), not the math or selected witness.

Actual upstream anchors: New/RealPlace/BandLimits.lean
20ff4e65c2599fc8b752dbb93673ed65053e2216 (norm, finiteness, shell energy);
New/Filling/FillingData.lean 0ef8b0dfe13173b16bd0a8820a4924f10124e278
(Bessel producer and choice); New/Filling/FillingTheorem.lean
801448ae9b895babd0d69dc4f7967d86eb006e76 (spread and nonzero rank).
Retain deg>0, SchurLe, all cut/gauge/Haar and exact numerical guards.
Retain A2 chosen-level freeness, SAME Bessel existential witness,
same fitting, coordinates, representation, map, rank and ramification.
No new primitive B1-B3 bound. In particular finrank_rows_le_mass survives.

Additional actual caller: Data.finrank_rows_ne_zero uses spread at c=1
and F=top. If dim rows=0 then the comap rank of top is the full column
rank v>0 (columnCoords.nontrivial). The spread bound then reads
v <= (1/2+b^(-2))*v, impossible since b^(-2)<1/2 under the native
large-b guard. The zero-denominator convention is the native div_zero;
do not divide by d=0. Therefore the row-positivity proof must consume
the joined spread AND joined coordinates, not the old RUN87 versions.
Retarget that exact theorem value too; this removes a separate old
spread entry at the proposed interface, not all transitive old edges.

Executed connector JS: 25 source pin, extraction, anchor and routing
checks; 5 omitted-substitution negative controls in an explicit
source-subgraph model only. Local lean/lake/elan absent. This Python
assembler is prepared, not executed in repository or CI; no new kernel
PASS, no native rh_scan/prune/reduce/auto/frontier execution. Do not
infer global graph deletion, acceleration or RH. Preserve all original
graphs, axioms, quantitative gaps and receipts.

RESUME HERE: accept existing RUN104 six-root receipt, then use an
authenticated retained real/B4 environment to compile the two-root
RHRun106Real.lean (four original/new roots) and the RUN105 module.
After both and theta RUN87 are accepted, add imports RHRun106Real and
RHRun105RestrictedJoin at the TOP of the generated ThetaTransportRun87
module; append RUN106_JOINED_TAIL.lean once, not RUN97/98 separately.
Check 8 THETA87_CHECKED markers in the appended tail (5+2+1), the
three named guard markers and sixteen old/new roots with exact
type/value edge changes, no missing refs and standard axioms.
Record any old indirect paths, including row mass and petersson;
hand BOTH spread and row positivity to integration. No duplicate cold
build or job registration. HANDOFF integration/theta/audit. RH OPEN.
"""
from pathlib import Path
import argparse
import hashlib
import re

HERE = Path(__file__).resolve().parent
PINS = {
    "COMPACT_RUN94_SIEVE_MOMENT_TRANSPORT.lean": "36a24847dffcbd3fc5bec568582342171efb2e5e",
    "COMPACT_RUN97_A2_B3_SAME_WITNESS_TAIL.lean": "f78990023a3f63f776d0801ef1e4ec569e9a5fc2",
    "COMPACT_RUN98_FILLING_EQUATION_SPREAD_TAIL.lean": "42eb6fd8f992e65d1407713cead41bf9363166f6",
    "COMPACT_RUN105_DIRECT_RESTRICTED_B2_B3_JOIN.lean": "8f9ecdbaf93b5806528f4825535a19aea085ee01"
}
NAMES = list(PINS)

def need(ok, why):
    if not ok:
        raise RuntimeError(why)

def load(name):
    raw = (HERE / name).read_bytes()
    digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    need(digest == PINS[name], "Changed input: " + name)
    return raw.decode()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    s, same, spread, moment = map(load, NAMES)
    start = s.index("private def run94Transport")
    end = s.index("set_option maxHeartbeats 4000000 in", start)
    helper = s[start:end]
    need("Lean.addDecl" in helper and "before.any" in helper, "Wrong transport helper")
    blocks = re.findall(r"^set_option maxHeartbeats 4000000 in\nrun_cmd (run94Transport [\s\S]*?)(?=\n\n(?:set_option|#print axioms))", s, flags=re.M)
    need(len(blocks) == 5, "Expected five RUN94 declarations")
    chosen = [b for b in blocks if "`hasBandLimits_of_isCutBessel_via_directChart" in b or
              "`Data.exists_besselSystem_via_directChart" in b]
    need(chosen == [blocks[0], blocks[4]], "Wrong real supplier selection")
    need("exists_finite_sieveSystem" not in "\n".join(chosen), "Stale finite branch")
    # Normalize only whitespace within original tactic applications.
    applications = ["set_option maxHeartbeats 4000000 in\nrun_cmd do\n  " +
                    " ".join(b.split()) for b in chosen]
    real = ("import RHRun92Callers\nimport New.Filling.FillingData\nimport Lean\n\n"
            "set_option debug.skipKernelTC false\nset_option Elab.async false\n"
            + helper + "\n\n".join(applications) + "\n\n" +
            "\n".join("#print axioms " + n for n in [
                "hasBandLimits_of_isCutBessel", "hasBandLimits_of_isCutBessel_via_directChart",
                "Data.exists_besselSystem", "Data.exists_besselSystem_via_directChart"]) + "\n")
    old = "``Filling.Fits.exists_translate_finrank_comap_le_b2_b3_joined"
    fresh = "``Filling.Fits.exists_translate_finrank_comap_le_restricted_b2"
    need(spread.count(old) == 1 and fresh[1:] in moment, "Wrong junction anchor")
    revised = spread.replace(old, fresh)
    need(revised.replace(fresh, old) == spread, "Nonreversible transport change")
    # No duplicate definitions: RUN97 and RUN98 appear exactly once.
    # Their historical comments are preserved, with current import instructions above.
    tail = same + "\n\n" + revised + "\n\n" + ROW
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "RHRun106Real.lean").write_text(real)
    (a.out / "RUN106_JOINED_TAIL.lean").write_text(tail)
    print("RUN106 source assembly only; no Lean or graph receipt")

ROW = r"""
run_cmd do
  let f := ( ``Data.filling_run86, ``Data.filling_a2_b3_joined)
  let h := ( ``Data.filling_fits_run87, ``Data.filling_fits_a2_b3_joined)
  let c := ( ``Data.columnCoords_run87, ``Data.columnCoords_a2_b3_joined)
  let p := ( ``Data.poincare_run87, ``Data.poincare_a2_b3_joined)
  let r := ( ``Data.ramifiedColumns_fill_rows_run87, ``Data.ramifiedColumns_fill_rows_a2_b3_joined)
  let old := ``Data.finrank_rows_ne_zero_run87
  let fresh := `Data.finrank_rows_ne_zero_a2_b3_joined
  theta87Transport old fresh #[f,h,c,p,r] #[c.1,r.1]
  let .thmInfo i ← Lean.getConstInfo fresh |
    Lean.throwError "RUN106 missing row-positivity theorem"
  let deps := i.value.getUsedConstants
  unless deps.contains c.2 && deps.contains r.2 &&
      !deps.contains c.1 && !deps.contains r.1 &&
      !deps.contains ``Data.ramifiedColumns_fill_rows do
    Lean.throwError "RUN106 stale row-positivity supplier"
  Lean.logInfo "RUN106_ROW_POSITIVITY_GUARDS"

#print axioms Data.finrank_rows_ne_zero_run87
#print axioms Data.finrank_rows_ne_zero_a2_b3_joined
"""

if __name__ == "__main__":
    main()
