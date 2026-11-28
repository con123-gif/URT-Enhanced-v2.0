#!/usr/bin/env python3
"""RUN102: actual native C1 diagnostics, 28 Nov 2026.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION; recent peer commits db200953,
aa3258c3, d433cf27, 9ad4f3ff address other frontiers.
Actual run 46143730317, status blob 148f7d6def40fe869633ee0e8f3bf08ee0b94d66,
receipt a5ecdc6e7e3f8210fdf28f0245281469c52dc87c, compiler log
6887e04a224e5ed3133c26428f60331304f2f1e4: restore exit 0, 13 objects
authenticated, compile exit 1 after 22.36 s. First errors line 91
ambiguous mem_range (Finset vs Multiset), line 97 ambiguous range.
The unsolved finite_prime_weighted goal and downstream sorryAx reports
are NOT accepted. finite_weighted_range and log_le_half_of_two_le
actually reported only standard axioms; c2_exists_isFitFamily likewise.
Repair only the three Finset qualifications in that lemma, preserving
the exact finite weighted bound, all original premises, row/twist
witnesses, five graph roots, eight axiom probes and original guards.
No new mathematics or Lean execution in this run. Connector JS executed
three reversible replacements and rejected nine missing, duplicated,
already replaced controls. Native replay required; no PASS inferred.
This adapter records repaired candidate blob separately, never overwrites
the failed source or receipt. It reuses RUN99 and RUN95 authentication,
without rebuilding original source or duplicating C2 work.
RESUME HERE: inspect compute/rh-compact-c1-finset-diagnostic-repair-20261128/
outputs/run93/run93_receipt.json and compile.log on cathedral-research-state.
If actual exit 0 and all five-root/axiom guards pass, hand the finite fused
fit supplier to squared C integration; otherwise repair first diagnostic.
No C1, star or RH closure. HANDOFF integration/kernel/audit.
"""
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE / 'RUN93_C1_FINITE_NATIVE_REPLAY.py'
PATH_FIX = HERE / 'RUN99_C1_CACHE_PATH_REPAIR.py'
BOOT = HERE / 'RUN95_C1_AUTHENTICATED_CACHE_QUEUE.py'

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def replace_once(s, a, b):
    if s.count(a) != 1 or b in s:
        raise RuntimeError('nonunique diagnostic repair anchor: '+a)
    return s.replace(a,b)

EDITS = [
    ('  have hs : insert 1 T ⊆ range N := by',
     '  have hs : insert 1 T ⊆ Finset.range N := by'),
    ('    rw [mem_range]', '    rw [Finset.mem_range]'),
    ('∀ n ∈ range N, n ∉ insert 1 T →',
     '∀ n ∈ Finset.range N, n ∉ insert 1 T →'),
]

def repair_candidate(raw):
    s = raw.decode()
    for a,b in EDITS:
        s = replace_once(s,a,b)
    back = s
    for a,b in reversed(EDITS):
        back = replace_once(back,b,a)
    if back.encode() != raw:
        raise RuntimeError('nonreversible repair')
    return s.encode()

def main():
    pf = load(PATH_FIX,'run102_path')
    pf.require(pf.blob(PATH_FIX.read_bytes())=='546c10b73ef954bff8d9bf39c02e50adc802fc95','changed RUN99')
    pf.require(pf.blob(OLD.read_bytes())==pf.OLD_BLOB,'changed RUN93')
    pf.require(pf.blob(BOOT.read_bytes())=='c41c7352a2770597abef0a26721be0bf807bda9f','changed RUN95')
    raw = (HERE/'RUN92_COMPACT_C1_FINITE_BUDGET_MINIMAL.lean').read_bytes()
    pf.require(pf.blob(raw)=='850241aa06d82ee40d67b304db42c052e22ad862','changed RUN92')
    fixed = repair_candidate(raw)
    for a,b in EDITS:
        for bad in (raw.decode().replace(a,''),raw.decode().replace(a,a+'\n'+a),raw.decode().replace(a,b)):
            try:
                repair_candidate(bad.encode())
            except RuntimeError:
                pass
            else:
                raise RuntimeError('negative control accepted')
    print('RUN102 three reversible qualifications, nine negative controls; repaired blob '+pf.blob(fixed))
    if sys.argv[1:]==['--self-test']:
        return
    if '--compact-root' in sys.argv:
        src=replace_once(OLD.read_text(),pf.ANCHOR,pf.REPLACEMENT)
        src=replace_once(src,'    raw=preflight()','    raw=repair_candidate(preflight())\n    repaired_blob=blob(raw)')
        src=replace_once(src,'state={"candidate":SOURCE_BLOB,"peer":PEER_BLOB,"roots":ROOTS,',
            'state={"candidate":repaired_blob,"original_candidate":SOURCE_BLOB,"peer":PEER_BLOB,"roots":ROOTS,')
        exec(compile(src,str(OLD),'exec'),{'__name__':'__main__','__file__':str(OLD),
             'repair_path':pf.repair_path,'repair_candidate':repair_candidate})
    else:
        pf.self_test()
        boot=load(BOOT,'run102_boot')
        boot.DRIVER=Path(__file__).resolve()
        boot.main()

if __name__=='__main__': main()
