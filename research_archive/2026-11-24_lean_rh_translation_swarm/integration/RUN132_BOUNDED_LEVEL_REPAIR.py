#!/usr/bin/env python3
"""RUN132 timeout repair: same shared route, no new theorem statement.
29 November 2026. PREPARED, not Lean-verified. Preserve RUN109/RUN119 and
the actual failed RUN132 receipt (46241500852, URTLevelDirection exit 124).
Use the accepted common-q split and scalar cap, no Fourier preimage.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
from pathlib import Path
import re
import RUN132_SHARED_REPLAY as shared

HERE = Path(__file__).resolve().parent
q = shared.q
SWARM = HERE.parent
OLD = SWARM / "audit/2026-11-29_LEVEL_FOURIER_DIRECTION_AUDIT.lean"
PEER = SWARM / "structure/2026-11-29_RUN127_SPRINT_LEVEL_DIRECTION_TIMEOUT_REPAIR.lean"
REQUIRED = ["Data.urt_integral_selected_tail","Data.urt_actual_prime_gauge","Data.audit_actual_prime_margin_from_source","Data.urt_prime_J_weighted_budget","Data.urt_prime_J_le_x_allowedLoss","Data.audit_tail_of_image2","Data.urt_hybrid_star_of_sets","Data.urt_hybrid_family_of_sets","urt_nested_short_basis","Data.urt_indexLe_join","Data.ramifiedColumns_fill_rows_run122"]
BANNED = ["riemannZeta_eq_zero_re","run91_original_star_control","urt_native_zeta_line","run119_a2_b4_paired_relative_star","run119_a2_b4_paired_relative_primeError","run119_a2_b4_paired_relative_right_half","run119_a2_b4_paired_relative_zeta_line"]
OBSERVED = ["Data.span_short_ramifiedColumns","Data.run90_squared_witness_integral_forms_long","Data.ramifiedColumns_fill_rows","Filling.Fits.exists_translate_finrank_comap_le"]

def headers(s):
    return re.findall(r"^lemma Data\.audit_level_scaled_(?:fourier|gauge)[\s\S]*? := by$", s, re.M)

def guard_tail(s):
    return s[s.index("open Lean in\nrun_cmd do\n  for n in"):]

def configure():
    q.req(q.queue.blob(Path(shared.__file__))=="bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4", "changed shared runner")
    q.req(q.queue.blob(OLD)=="0a5d1bdd2bfd3a25197f5a0af91ce9783c517393", "changed failed source")
    q.req(q.queue.blob(PEER)=="4cb36a4600f7aa768b6231b251e61e9fee756101", "changed peer repair")
    old, peer = OLD.read_text(), PEER.read_text()
    q.req(peer.startswith("/-!\n"), "unexpected peer comment header")
    repaired = "/-" + peer[3:]
    q.req(len(peer)-len(repaired)==1 and repaired.startswith("/-\n"), "header fix not exact")
    q.req(len(headers(old))==2 and headers(old)==headers(repaired), "changed theorem headers")
    q.req(guard_tail(old)==guard_tail(repaired), "changed axiom or guard tail")
    q.req(re.findall(r"^import .+$",old,re.M)==re.findall(r"^import .+$",repaired,re.M), "changed imports")
    q.req("set_option maxHeartbeats 2000000" in repaired and "set_option maxHeartbeats 0" not in repaired, "unbounded repair")
    for marker in ("RUN132_LEVEL_FOURIER_BODY_ELABORATED", "RUN132_LEVEL_GAUGE_BODY_ELABORATED"):
        q.req(repaired.count('logInfo "'+marker+'"')==1, "missing diagnostic checkpoint")
    shared.configure()
    matches=[i for i,s in enumerate(q.STAGES) if s["module"]=="URTLevelDirection"]
    q.req(len(matches)==1, "unexpected stage count")
    i=matches[0]
    original=q.STAGES[i]
    q.req(original["sha"]=="0a5d1bdd2bfd3a25197f5a0af91ce9783c517393" and original["guard"]=="LEVEL_DIRECTION_GUARDS_OK"
          and original["probes"]==["Data.audit_level_scaled_fourier","Data.audit_level_scaled_gauge"], "changed stage contract")
    dst=HERE/"_RUN132_STAGED"/"URTLevelDirection.lean"
    dst.write_text(repaired,encoding="utf-8")
    q.STAGES[i]=dict(original,path=str(dst.relative_to(SWARM)),sha=q.queue.blob(dst))
    q.req(not set(REQUIRED+BANNED)&set(q.REQUIRED+q.BANNED), "duplicate or conflicting new masks")
    q.REQUIRED += REQUIRED
    q.BANNED += BANNED
    anchor="wanted=set(roots+REQUIRED+BANNED+"
    q.TAIL=q.once(q.TAIL,anchor,anchor+repr(OBSERVED)+"+")
    # Keep both parent roots; test old marked index only at the prefix bit.
    anchor='        native.dump(out/"six_root_comparison.json",'
    q.TAIL=q.once(q.TAIL,anchor,
        '        checks["old_marked_index_absent_at_prefix"]=not bool(masks["Data.exists_indexDvd_Bmu_divisible"] & (1<<3))\n'+anchor)
    q.req(q.ROOTS[:2]==["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line"], "changed frozen parents")
    q.__file__=str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__=="__main__":
    main()
