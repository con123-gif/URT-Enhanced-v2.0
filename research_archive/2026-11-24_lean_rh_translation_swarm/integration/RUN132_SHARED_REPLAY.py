#!/usr/bin/env python3
"""RUN132 shared same-q terminal replay. PREPARED; only actual CI receipts
can establish native verification. Reuse accepted RUN119 and RUN128 drivers.
No protected workflow modification; no mixed descendant oleans.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
"""
from pathlib import Path
import copy
import sys

HERE = Path(__file__).resolve().parent
SWARM = HERE.parent
sys.path.insert(0, str(SWARM/"specialists"/"character_boxes"))
sys.path.insert(0, str(SWARM/"specialists"/"on_acceleration"/"compact"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q
import RUN120_CONFLUENT_REPLAY as parent
import RUN128_CANONICAL_EXPONENT_REPLAY as arithmetic
import RUN132_SAME_Q_CALLER_STAGE as stage

A1 = [["specialists/kernel_extractor/compact/RUN90_A1_JET_SUPPLIER_SPLIT.lean","Run90Jet","RUN90_EIGHT_AXIOM_FIVE_STATEMENT_GUARDS_OK","53aae7372d9fd5c3d73add1837e13748031d896d",["Parameters.kernelRun90_jet_core","Data.IsGoodDatum.kernelRun90_gaugeLe_one"]],["specialists/kernel_extractor/compact/RUN94_AUTHENTICATED_RUN92_TRANSPORT.lean","Run92Transport","RUN91_SIX_STATEMENT_AXIOM_AND_DIRECT_GUARDS_OK","4da2293d70af34879b60c202317b7dfcc8e5867a",["Data.kernelRun91_exists_indexDvd_Bmu_divisible"]]]
EXTRA = [["math/2026-11-28_RUN118_LEVEL_SCALAR_NORM_REPAIR.lean","URTLevelScalarNormRepair","URT_SCALAR_LEVEL_GUARDS_OK","001b342b3e7b40156ae21fa129ee5fa96d66371e",["Data.urt_tableau_weight_sum_le","Data.urt_scalar_diag_gauge","Data.urt_scalar_diag_integral","Data.urt_fourier_integral_move","Data.urt_fourier_scalar_cap"]],["audit/2026-11-29_LEVEL_FOURIER_DIRECTION_AUDIT.lean","URTLevelDirection","LEVEL_DIRECTION_GUARDS_OK","0a5d1bdd2bfd3a25197f5a0af91ce9783c517393",["Data.audit_level_scaled_fourier","Data.audit_level_scaled_gauge"]],["math/2026-11-29_RUN125_ACTUAL_Q_MARGIN_DISCHARGE.lean","URTActualQMargin","ACTUAL_Q_MARGIN_GUARDS_OK","8920a05cf32a068522dac6d3990fa1dc9f0fd8d0",["Data.audit_actual_prime_margin_from_source"]],["integration/2026-11-29_RUN129_ACTUAL_PRIME_GAUGE_JUNCTION.lean","URTActualPrimeGauge","ACTUAL_PRIME_GAUGE_GUARDS_OK","82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c",["Data.urt_actual_prime_gauge","Data.urt_integral_selected_tail"]],["integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean","URTActualTailBudget","RUN132_TAIL_SOURCE_LOADED","8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a",["Data.urt_prime_J_le_x_allowedLoss","Data.urt_prime_J_weighted_budget","Data.urt_integral_selected_tail_budget"]],["integration/2026-11-28_URT_NESTED_HYBRID_FAMILY.lean","URTNestedHybridFamily","URT_HYBRID_FAMILY_GUARDS_OK","d0efb13078a11f5c35c8b628ef73f6fbde023416",["urt_nested_short_basis","Data.urt_hybrid_family_of_sets","Data.urt_hybrid_star_of_sets"]],["audit/2026-11-29_SAME_Q_RANK_FAMILY_JUNCTION.lean","URTSameQRankFamilyJunction","SAME_Q_FAMILY_GUARDS_OK","f548f859c87069975ad2a2aeb07da7ecdfe00782",["audit_span_same_q","Data.audit_tail_of_image2","Data.audit_same_q_hybrid_star"]],["integration/2026-11-29_RUN131_DIRECT_FULL_RANK_STAR.lean","URTRun131RankStar","RUN131_RANK_STAR_GUARDS_OK","f212a090edb0aef061f68467c6d680295f4ea5e5",["urt_spread_weaken","urt_spread_enclosing_rank","Data.urt_actual_nested_raw_ranks","urt_run131_hybrid_star"]]]
ORDER = ["Run90Jet","Run92Transport","URTHybridIndexJunction","URTCommonQNormalizationTransport","URTFixedPowerTailIndex","URTCommonQFixedTailHybrid","URTCommonQSplit","URTCanonicalPrimeExponent","URTCanonicalHybrid","URTLevelScalarNormRepair","URTLevelDirection","URTActualQMargin","URTActualPrimeGauge","URTActualTailBudget","URTNestedHybridFamily","URTSameQRankFamilyJunction","URTRun131RankStar","Run132SameQTerminal"]
OBSERVED = ["Data.exists_indexDvd_Bmu_divisible","Data.kernelRun91_exists_indexDvd_Bmu_divisible",
    "Data.short_forms","Data.run126_a2_b4_family","Data.exists_family_covolumeSq_le",
    "Data.enough_forms","Data.enough_forms_run122","Data.finrank_rows_ne_zero",
    "Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq",
    "Data.volume_iota_eq_prod_liftVolume","Data.crude_rows",
    "Data.exists_indexDvd_fourierOp_pow","Data.IsMarked.hasType_prod_markOperator_pow",
    "exists_mul_mem_integralAbove","Filling.sieve","Data.finrank_rows_le_mass",
    "Data.dep95_heightLe_volume_ratio_sq","Data.CostsSquares.mul"]

def item(t):
    path,module,guard,sha,probes=t
    q.req(q.queue.blob(SWARM/path)==sha,"changed stage "+module)
    return dict(path=path,module=module,guard=guard,sha=sha,probes=probes)

def configure():
    q.req(q.queue.blob(Path(parent.__file__))=="32d43f55c74fada26878ad300b7fb466d087b60f","changed accepted confluence driver")
    q.req(q.queue.blob(Path(arithmetic.__file__))=="506898897315245895c2457e004e2ca693b48a58","changed accepted arithmetic driver")
    attrs=["STAGES","ROOTS","REQUIRED","BANNED","TAIL","__file__"]
    original={n:copy.deepcopy(getattr(q,n)) for n in attrs}
    saved=q.main
    try:
        q.main=lambda: None
        arithmetic.main()
        arithmetic_stages=copy.deepcopy(q.STAGES)
        for n,v in original.items():
            setattr(q,n,v)
        parent.main()
    finally:
        q.main=saved
    q.req(q.ROOTS[-1]=="run119_a2_b4_paired_relative_zeta_line","wrong accepted parent")
    parent_modules={s["module"]:s for s in q.STAGES}
    for t in A1:
        s=item(t)
        if s["module"] in parent_modules:
            q.req(parent_modules[s["module"]]["sha"]==s["sha"],"incompatible A1 module")
        else:
            q.STAGES.append(s)
    work=HERE/"_RUN132_STAGED"
    manifest=stage.generate(work)
    q.req(manifest["rebuild_order"][1:]==ORDER,"manifest order drift")
    for s in arithmetic_stages:
        if s["module"] in ("URTHybridIndexJunction","URTCommonQSplit"):
            p=work/(s["module"]+".lean")
            s=dict(s,path=str(p.relative_to(SWARM)),sha=q.queue.blob(p),
                guard="RUN132_"+s["module"]+"_DIRECT_GUARDS_OK")
        q.STAGES.append(s)
    for t in EXTRA:
        s=item(t)
        if s["module"]=="URTActualTailBudget":
            p=work/"URTActualTailBudget.lean"
            p.write_text((SWARM/s["path"]).read_text()+
                '\nopen Lean in\nrun_cmd logInfo "RUN132_TAIL_SOURCE_LOADED"\n')
            s=dict(s,path=str(p.relative_to(SWARM)),sha=q.queue.blob(p))
        q.STAGES.append(s)
    p=work/"Run132SameQTerminal.lean"
    q.STAGES.append(dict(path=str(p.relative_to(SWARM)),module="Run132SameQTerminal",
        guard="RUN132_SAME_Q_TERMINAL_GUARDS_OK",sha=q.queue.blob(p),
        probes=["run132_same_q_primeError","run132_same_q_right_half","run132_same_q_zeta_line"]))
    names=[s["module"] for s in q.STAGES]
    q.req(len(names)==len(set(names)),"duplicate module alias")
    q.req([n for n in names if n in ORDER]==ORDER,"incorrect rebuild order")
    # All explicit internal imports must precede their consumers.
    pos={n:i for i,n in enumerate(names)}
    for s in q.STAGES:
        for line in (SWARM/s["path"]).read_text().splitlines():
            if line.startswith("import "):
                for imp in line.split()[1:]:
                    if imp in pos:
                        q.req(pos[imp]<pos[s["module"]],"bad import order: "+imp)
    q.ROOTS=["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line",
        "Data.audit_common_q_short_only","Data.audit_common_q_prefix",
        "urt_run131_hybrid_star","run132_same_q_zeta_line"]
    q.REQUIRED=["Data.run111_span_short_ramifiedColumns",
        "Data.kernelRun91_exists_indexDvd_Bmu_divisible","Data.audit_common_q_short_only",
        "Data.audit_common_q_prefix","Data.urt_integral_selected_tail_budget",
        "Data.audit_same_q_hybrid_star","Data.urt_actual_nested_raw_ranks",
        "Data.urt_star_from_index_budget","Data.editor128_paired_relative_C",
        "Data.finrank_rows_ne_zero_run122","urt_run131_hybrid_star",
        "run132_same_q_primeError","run132_same_q_right_half","run132_same_q_zeta_line"]
    q.BANNED=["New.grh","New.zeta_zeros_on_line","riemannHypothesis","star_inequality"]
    q.TAIL=q.once(original["TAIL"],'"EditorSquaredStarNativeEndpoint"','"Run132SameQTerminal"')
    q.TAIL=q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
        'wanted=set(roots+REQUIRED+BANNED+'+repr(OBSERVED)+')')
    anchor='        need(all(checks.values()),"joined reachability guard failed")'
    q.TAIL=q.once(q.TAIL,anchor,anchor+'''
        hist=summary["mask_histogram"]
        counts=[0]*len(roots)
        pairs=[(0,5),(1,5)]
        deltas=[dict(shared=0,removed=0,added=0) for _ in pairs]
        for key,num in hist.items():
            mask=int(key)
            need(0<mask<(1<<len(roots)) and type(num) is int and num>0,"bad mask")
            for i in range(len(roots)):
                if mask&(1<<i): counts[i]+=num
            for (a,b),d in zip(pairs,deltas):
                x,y=bool(mask&(1<<a)),bool(mask&(1<<b))
                if x and y: d["shared"]+=num
                elif x: d["removed"]+=num
                elif y: d["added"]+=num
        need(sum(hist.values())==summary["nodes"] and all(counts[i]==summary["per_root"][n]["nodes"] for i,n in enumerate(roots)),"mask counts mismatch")
        need(counts[:2]==[207825,207937],"frozen parent closure changed")
        for i in range(len(roots)):
            audit=json.loads((out/("audit-"+str(i)+".json")).read_text())
            if i<2: need(audit["edges"]==[8747620,8760375][i],"parent edge count changed")
            need(audit["missing"]==0 and audit["bodyMissing"]==0 and audit["collectorUnresolved"]==0
                 and not audit["nonstandardAxioms"] and not audit["sorryAxInStructuralClosure"]
                 and not audit["sorryAxInBuiltin"] and not audit["unsafeOrPartialNodes"],"invalid root audit")
        native.dump(out/"run132_terminal_delta.json",{"root_counts":dict(zip(roots,counts)),
             "comparisons":[dict(old=roots[a],new=roots[b],**d) for (a,b),d in zip(pairs,deltas)],
             "observed_masks":masks,"terminal_bit":1<<5,"human_assembly_verified":False})
''')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "same-q nested family with accepted A1/A2/B4/paired C; observed masks, no independent human closure")
    q.__file__=str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__=="__main__":
    main()
