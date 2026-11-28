#!/usr/bin/env python3
"""RUN84 — dynamic A1 backtrack to exact upstream elaboration context.
28 Nov 2026. PREPARED; no new native replay yet. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Latest mission 915f23bed902066111065dbdf0c5c3342d15fb52 and all five
lightning checkpoints read; live spine and ledger read. Baseline RUN109
46167991747 audit blob d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, zero missing, standard three axioms, no
sorryAx. Retains original A/B/C deep suppliers; not independent human proof.

Actual RUN81 run 46169502139, status ae92f5fc595c11a225d1f1a63b3d2d2ad7c8358c
at 17:18:24 UTC, a1_transport.log d070380abd41d76ca80683aae500dfb025b93c1b,
run65_result d8c92653bdcdeb36301fc4d22edba9d6069ff20f: authenticated cache
true, native false, graph/prune false. Local approximation and determinant
repairs no longer emit diagnostics. Exact original type and its 10 HasType
arguments printed. First actual failure is now f in hasType_twisted_hecke:
inferred DoubleCosets/WeylIndex/D.Column linear map versus expected
StdClasses/dependent tableau/levelSpace with unresolved module metas,
and different CommSemiring projection expression. The sorry rejection and
unknown downstream names are cascading. Do not assert these expressions
are non-defeq at kernel transparency; failure is elaborator-level.

Adaptive branch choices: previous header reuse solved type header but
relocated proof body; explicit complement then moved first error to f.
A direct further annotation (X,I,M and f typeclass expressions) may help,
but has unresolved inference costs; backtrack to original source lexical
context, imports, variable declarations, seals and original convert.
Two source-local modules share exact same existing helper and obligations:
supplier uses the ORIGINAL upstream statement/body up to final local
coset existence; replace only the final global approximation application
with the already-derived RUN81 local helper (no original leaf theorem
reference). Second module imports original LocalStatement and isolated
supplier and reuses exact RUN57 audit suffix and three transports.
No duplicate declaration from earlier upstream file: retain only context
commands, two fresh theorem declarations. Helper is public to allow
separate module audit; RUN58 finds it by unique suffix, no guard weakened.
Recompute resistance: one supplier elaboration, one small caller/audit
elaboration, one existing graph scan, zero cold builds. Preserve exact
old graph and RUN80 other approximation paths. RUN83 determinant reduction
deferred until base supplier/transport acceptance; no actual global
dependency retired. This is a finite context-sensitive choice, not an
O(N) proof-discovery theorem.

Actual connector JS generation: pinned upstream ccae44b8b21d1bface80bc3c8b10370a48c8ea48
and RUN81 b5cef85b8aa3aa4f02fd970a2d3598b0dccf23e9; 14/14 malformed
boundary/duplicate controls rejected; exactly two named declarations
in generated supplier, exact upstream convert block and unchanged audit
suffix. Earlier intermediate extraction accidentally retained gauge lemma
and then overran tactic delimiter; both corrected before final checks.
No local lean/lake, no execution of this Python adapter or new graph.
Native acceptance still requires exact old statement defeq/universe
comparison, no old leaf direct reference, standard axioms, all eight
constructor-inclusive roots, and guarded rh_scan/rh_prune in RUN70.

RESUME HERE: run this adapter using the existing authenticated queue
(--out external fresh directory), inspect a1/run84_supplier.log first,
then actual a1_transport.log and strict graph receipts. If supplier
fails, retain precise diagnostics and try explicit f-domain/codomain
arguments at original convert, not another blind header change.
HANDOFF kernel/theta/acceleration/integration/audit. Human A1/star open.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
THIS = Path(__file__).resolve()
UPSTREAM = "ccae44b8b21d1bface80bc3c8b10370a48c8ea48"
PINS = {
    "RUN81_A1_EXPLICIT_COMPLEMENT.lean": "b5cef85b8aa3aa4f02fd970a2d3598b0dccf23e9",
    "RUN71_A1_CACHED_NATIVE_QUEUE.py": "befdf596efb250d6ba66b6962dc557d0b764148e",
    "RUN70_A1_SINGLE_PASS.py": "2babe82e5d67c8f9d0b9b5570e0c8ecfa486c272",
    "RUN65_A1_HEADER_CACHE_REPLAY.py": "a0707b8aa7d62d2966f8b16e20ee43b53dde8c24",
    "RUN61_A1_REPLAY.py": "96296c5599c80369487071ee10595fb064c3e4c0",
}
OLD = "29b7e1d057d721dedf6cde6a7242c2f2b2d5f598"
MARK = "set_option pp.fullNames true"
MOD = "A1Run84ExactContext"
A = "lemma Data.norm_detCharAt_diagN_le"
B = "seal liftKernel Kernel.lift SmoothForm"
C = "/-- Some t with"
D = "open GeneralLinearGroup Function TwistingData Gf ComplexConjugate WithZero Fintype"
E = "attribute [local simp] mul_assoc QuotientGroup.eq atPlace_atSplit_of_ne mul_sum mul_mem_cancel_right"
F = "  choose k₁ _ _ _ h using by simpa [basicDoubleCoset_eq hD, DoubleCoset.mem_doubleCoset] using h"
G = "  choose k₁ hk₁ k₂ hk₂ hz"
H = "/-- For ι : ℂ → ℂ_N, Ψ good"
OPTIONS = "set_option debug.skipKernelTC false\nset_option Elab.async false\nset_option maxHeartbeats 0\n"

def require(ok, why):
    if not ok:
        raise RuntimeError(why)

def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def once(s, a, b):
    require(s.count(a)==1, "missing/duplicate anchor "+a[:80])
    return s.replace(a,b,1)

def span(s,a,b):
    require(s.count(a)==s.count(b)==1 and s.index(a)<s.index(b),"invalid span "+a[:80])
    return s[s.index(a):s.index(b)]

def audit_source(o):
    require(o.count(MARK)==1,"audit boundary")
    return ("import Lean\nimport New.Columns.LocalStatement\nimport "+MOD+"\n"+OPTIONS+"\n"+
            o[o.index(MARK):])

def supplier(u,o):
    helper=once(span(o,"/-- Local open-matrix approximation:","\n"+E),
                "private lemma kernelRun54_local_double_integral","lemma kernelRun54_local_double_integral")
    require(u.count(F)==1,"original tail boundary")
    tail=u[u.index(F):]
    newtail=span(o,G,'\n"#')
    m=once(once(once(u,span(u,A,B),""),span(u,C,D),""),span(u,H,E),"")
    m=once(m,E,helper+"\n"+E)
    m=once(m,"lemma Columns.hasType_markOperator ","lemma Columns.hasType_markOperator_run55 ")
    m=once(m,tail,newtail+"\n")
    m=once(m,"seal Finset.univ Finset.sum Finset.prod",
           OPTIONS+"\nseal Finset.univ Finset.sum Finset.prod")
    require([l.split()[1] for l in m.splitlines() if l.startswith("lemma ")]==
            ["kernelRun54_local_double_integral","Columns.hasType_markOperator_run55"],
            "duplicate/unexpected declarations")
    require(m.count("convert T.hasType_twisted_hecke hp big f")==1 and
            "exists_mul_mem_integralAbove" not in m and "run_cmd" not in m and
            m.endswith("using Hc\n"),"supplier shape")
    require(span(u,"  convert T.hasType_twisted_hecke hp big f",
                 "  refine le_antisymm (fun φ H") in m,"original convert changed")
    return m

def preflight():
    for f,h in PINS.items():
        require(blob((HERE/f).read_bytes())==h,"changed pinned file "+f)
    o=(HERE/"RUN81_A1_EXPLICIT_COMPLEMENT.lean").read_text()
    audit=audit_source(o).encode()
    return o,audit

def controls(u,o):
    n=0
    for x in (A,C,H,E,F):
        for bad in (u.replace(x,"BAD"),u+x):
            try: supplier(bad,o)
            except RuntimeError: n+=1
    for bad in (o.replace(G,"BAD"),o+G):
        try: supplier(u,bad)
        except RuntimeError: n+=1
    for bad in (o.replace(MARK,"BAD"),o+MARK):
        try: audit_source(bad)
        except RuntimeError: n+=1
    require(n==14,"negative controls did not all reject")
    return n

def main():
    o,audit=preflight()
    if sys.argv[1:]==["--preflight"]:
        print(json.dumps({"audit_blob":blob(audit),"native_verified":False}))
        return
    if "--compact-root" in sys.argv or "--graph-stage" in sys.argv:
        import RUN70_A1_SINGLE_PASS as single
        import RUN65_A1_HEADER_CACHE_REPLAY as header
        import RUN61_A1_REPLAY as retry
        require(single.CANDIDATE==OLD,"old candidate changed")
        single.CANDIDATE=blob(audit)
        single.THIS=THIS
        orig_repair=header.repair
        def repair(raw):
            require(blob(orig_repair(raw))==OLD,"original parser fix changed")
            return audit
        header.repair=repair
        previous=retry.replay
        def replay(shared,step,cwd,env,out):
            # RUN65 has verified and extracted the unmodified original cache.
            raw=(cwd/"src/New/Columns/TwistedHeckeType.lean").read_bytes()
            require(blob(raw)==UPSTREAM,"upstream source blob changed")
            u=raw.decode()
            module=supplier(u,o).encode()
            rejected=controls(u,o)
            src=out/(MOD+".lean")
            obj=cwd/".lake/build/lib/lean"/(MOD+".olean")
            require(not src.exists() and not obj.exists(),"stale supplier module")
            src.write_bytes(module)
            result=step(["lake","env","lean","--tstack=400000","-R",out,
                         "-o",obj,src],cwd,env,out/"run84_supplier.log",1800)
            evidence={"source_blob":blob(module),"original_source_blob":UPSTREAM,
                      "audit_blob":blob(audit),"negative_controls_rejected":rejected,
                      "compiler_result":result,"statement_bridge_checked":False,
                      "full_RH_replay":False}
            if result["returncode"]==0:
                require(obj.is_file() and obj.stat().st_size>0,"missing supplier object")
                evidence["object_sha256"]=hashlib.sha256(obj.read_bytes()).hexdigest()
            (out/"run84_supplier.json").write_text(json.dumps(evidence,indent=2)+"\n")
            require(result["returncode"]==0,"isolated supplier failed; inspect run84_supplier.log")
            # The full original-type, axiom, direct reference and graph gates
            # remain mandatory in the unchanged RUN57/58/70 pipeline.
            return previous(shared,step,cwd,env,out)
        retry.replay=replay
        single.main()
        return
    import RUN71_A1_CACHED_NATIVE_QUEUE as queue
    require(queue.REPLAY==HERE/"RUN70_A1_SINGLE_PASS.py","unexpected queue child")
    queue.REPLAY=THIS
    queue.main()

if __name__=="__main__":
    main()
