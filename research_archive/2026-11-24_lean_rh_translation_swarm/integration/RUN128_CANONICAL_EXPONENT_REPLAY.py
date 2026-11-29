#!/usr/bin/env python3
"""Integration RUN128: joint fixed-power correction and canonical exponent interface.
29 Nov 2026. RUN127 46214617002: three stages exit 0, fixed-power exit 1;
actual status a2db3c54100ccd4ba42260bb81777d9aaec72a73, receipt aab1e71d68857c22fd11ca73a054eeb9730d8dd0, log 43468bdaca96ae5558bb0fc0af4504f2ceac256c.
Reuse math f8e12729 exact negated-product rewrite and audit ba675cf5 canonical exponent adapter.
Branch pivot: no new scalar search; merge same-q tail context and retain prefix.
Baseline 46167991747 audit d37774def985d483a16867f2a034044b61da829c re-read:
207825 nodes, 8747620 edges, zero missing, standard three axioms.
No local Lean; no new native PASS, no O(N) proof-discovery claim.
RESUME HERE: inspect actual RUN128 first failed phase or all root masks; then instantiate actual three gauge cases with SAME J, q and rows. No deep retirement.
Original RUN127 context follows.
Integration RUN127: repair RUN126 lexer obstruction and audit separated common-q suppliers, 29 Nov 2026.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
RUN126 actual run 46209059858 failed before fixed-power elaboration: line 209 unterminated comment. Common-q module compiled and three standard axiom reports observed. Math peer bc265847 and audit peer 5e77fbff consulted. Generated stages are reversible from pinned source. No local Lean replay. RESUME HERE: inspect actual nine-root result; if accepted, instantiate the three prime cases with the same q and rows. The accepted
RUN116 repair is staged under the original module name required by audit
RUN122, with the repaired source bytes pinned, not the rejected RUN113.
The common-q witness and row consumer are separate roots: a conditional
consumer need not depend on the existential proof that supplies its q.
Do not require unrelated rounding or control roots in the final mask.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"specialists"/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def materialize(swarm, src, sha, dst, old, new, lexical=False):
    source=swarm/src
    q.req(q.queue.blob(source)==sha,"changed original "+src)
    text=source.read_text()
    q.req(text.count(old)==1 and new not in text,"ambiguous generated stage "+src)
    patched=text.replace(old,new,1)
    q.req(patched.replace(new,old,1)==text,"nonreversible source transformation")
    if lexical:
        import re
        def balance(s):
            depth=0
            for m in re.finditer(r"/-|-/",s):
                depth+=1 if m.group()=="/-" else -1
                q.req(depth>=0,"negative comment depth")
            return depth
        q.req(balance(text)==1 and balance(patched)==0,"unexpected lexical obstruction")
        marker="set_option debug.skipKernelTC false"
        q.req(text.split(marker,1)[1]==patched.split(marker,1)[1],"changed theorem suffix")
    path=swarm/dst
    path.write_text(patched)
    return q.queue.blob(path)

def main():
    swarm=Path(__file__).resolve().parents[1]
    fixed="integration/_RUN128_FIXED_POWER_EXP_GENERATED.lean"
    split="integration/_RUN128_COMMON_Q_SPLIT_GENERATED.lean"
    fixed_sha=materialize(swarm,"audit/2026-11-28_RUN122_FIXED_POWER_TAIL_INDEX.lean",
        "0d0029de07c27f54c18a6dbc9f4be726b77935c1",fixed,
        '"/-- Enough forms:"','the `Enough forms` docstring',True)
    fixed_path=swarm/fixed
    before=fixed_path.read_text()
    old="rw [neg_mul, ← mul_neg, Real.exp_nat_mul, Real.exp_neg, Real.exp_log hl]"
    new="rw [show -((J l : ℝ) * Real.log l) =\n              (J l : ℝ) * (-Real.log l) by ring,\n          Real.exp_nat_mul, Real.exp_neg, Real.exp_log hl]"
    after=q.once(before,old,new)
    q.req(after.replace(new,old,1)==before,"nonreversible exponential correction")
    fixed_path.write_text(after)
    fixed_sha=q.queue.blob(fixed_path)
    split_sha=materialize(swarm,"audit/2026-11-29_COMMON_Q_SHORTNESS_PREFIX_SPLIT.lean",
        "8baecc7249749355a1d61be3a29bb2a7a1d2d090",split,
        "import URTCommonQNormalizationTransport","import URTCommonQFixedTailHybrid")
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    q.STAGES = [
  {
    "path": "math/2026-11-28_RUN116_HYBRID_INDEX_DIAGNOSTIC_REPAIR.lean",
    "module": "URTHybridIndexJunction",
    "guard": "RUN116_HYBRID_INDEX_REPAIR_GUARDS_OK",
    "sha": "c6ca847357c5bb9db54507afaa646ea1910213b7",
    "probes": [
      "Data.urt_indexLe_join",
      "Data.urt_indexLe_scalar"
    ]
  },
  {
    "path": "integration/2026-11-29_COMMON_Q_BINDER_REPAIR.lean",
    "module": "URTCommonQNormalizationTransport",
    "guard": "COMMON_Q_TRANSPORT_GUARDS_OK",
    "sha": "46e8f1e9cb7d4db9a101b698690c79c1f5bd7e77",
    "probes": [
      "Data.urt_short_forms_common_q",
      "Data.urt_short_forms_original_bridge",
      "Data.urt_scaled_projectedPoincare_integral"
    ]
  },
  {
    "path": fixed,
    "module": "URTFixedPowerTailIndex",
    "guard": "FIXED_POWER_TAIL_GUARDS_OK",
    "sha": fixed_sha,
    "probes": [
      "urt_fixed_level_margin",
      "urt_fixed_collision_margin",
      "Data.urt_indexLe_fixed_power_tail"
    ]
  },
  {
    "path": "integration/2026-11-29_SCALED_FIRST_HYBRID.lean",
    "module": "URTCommonQFixedTailHybrid",
    "guard": "SCALED_FIRST_GUARDS_OK",
    "sha": "ff1f856466175e312f2b419962789cc945f21895",
    "probes": [
      "Data.audit_scaled_first_q_row",
      "Data.audit_scaled_first_q_tail",
      "Data.urt_indexLe_scaled_first_hybrid"
    ]
  },
  {
    "path": split,
    "module": "URTCommonQSplit",
    "guard": "COMMON_Q_SPLIT_GUARDS_OK",
    "sha": split_sha,
    "probes": ["Data.audit_common_q_short_only","Data.audit_common_q_prefix",
               "Data.audit_common_q_rejoin"]
  },
  {
    "path": "audit/2026-11-29_CANONICAL_PRIME_EXPONENT_INTERFACE.lean",
    "module": "URTCanonicalPrimeExponent",
    "guard": "CANONICAL_EXPONENT_GUARDS_OK",
    "sha": "1fbf07439dbba3fd6b6dd7c00cc2502e88fda63f",
    "probes": ["audit_native_exponent_cases", "audit_q_exponent_margin",
               "Data.audit_scaled_first_tail_of_exponents"]
  },
  {
    "path": "integration/2026-11-29_CANONICAL_EXPONENT_HYBRID.lean",
    "module": "URTCanonicalHybrid",
    "guard": "CANONICAL_HYBRID_GUARDS_OK",
    "sha": q.queue.blob(swarm/"integration/2026-11-29_CANONICAL_EXPONENT_HYBRID.lean"),
    "probes": ["Data.urt_canonical_exponent_hybrid"]
  }
]
    q.ROOTS = ["Data.short_forms","Data.urt_short_forms_common_q",
        "Data.urt_short_forms_original_bridge","Data.urt_scaled_projectedPoincare_integral",
        "Data.urt_indexLe_fixed_power_tail","Data.audit_common_q_short_only",
        "Data.audit_common_q_prefix","Data.audit_common_q_rejoin","Data.urt_indexLe_scaled_first_hybrid",
        "audit_native_exponent_cases","audit_q_exponent_margin",
        "Data.audit_scaled_first_tail_of_exponents","Data.urt_canonical_exponent_hybrid"]
    q.REQUIRED = ["Data.urt_indexLe_scaled_first_hybrid","Data.audit_scaled_first_q_tail",
        "Data.audit_scaled_first_q_row","Data.urt_scaled_projectedPoincare_integral",
        "Data.urt_indexLe_fixed_power_tail","Data.urt_indexLe_scalar","Data.urt_indexLe_join"]
    q.BANNED = ["New.grh","riemannHypothesis","Data.short_forms"]
    q.TAIL = q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTCanonicalHybrid"')
    q.TAIL = q.once(q.TAIL,'terminal=1<<(len(roots)-1)','terminal=1<<8')
    q.TAIL = q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
        'wanted=set(roots+REQUIRED+BANNED+["Data.exists_indexDvd_Bmu_divisible","IndexDvd.sup"])\n        paired=dict(shared=0,old_only=0,new_only=0)')
    q.TAIL = q.once(q.TAIL,'row=json.loads(line)',
        'row=json.loads(line)\n                m=row["root_mask"]\n                a,b=bool(m&1),bool(m&4)\n                if a and b: paired["shared"]+=1\n                elif a: paired["old_only"]+=1\n                elif b: paired["new_only"]+=1')
    q.TAIL = q.once(q.TAIL,'native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,',
        'checks["common_q_in_bridge"]=bool(masks[roots[1]]&4)\n        checks["old_short_absent_bridge"]=not bool(masks[roots[0]]&4)\n        checks["short_only_in_rejoin"]=bool(masks[roots[5]]&(1<<7))\n        checks["prefix_in_rejoin"]=bool(masks[roots[6]]&(1<<7))\n        checks["old_common_q_absent_rejoin"]=not bool(masks[roots[1]]&(1<<7))\n        checks["old_short_absent_rejoin"]=not bool(masks[roots[0]]&(1<<7))\n        for n in BANNED[:2]: checks[n+":absent_all"]=masks[n]==0\n        canonical=1<<12\n        for n in ["Data.audit_scaled_first_tail_of_exponents","audit_q_exponent_margin","Data.audit_scaled_first_q_tail","Data.urt_indexLe_join","Data.urt_indexLe_fixed_power_tail"]: checks["canonical:"+n]=bool(masks[n]&canonical)\n        checks["canonical:old_short_absent"]=not bool(masks["Data.short_forms"]&canonical)\n        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,"paired_short_forms":paired,')
    q.TAIL = q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "common-q split, fixed-power and canonical-exponent conditional hybrid; actual prime gauge inputs, nested rank and human proof open; marked-supplier masks are observations")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
