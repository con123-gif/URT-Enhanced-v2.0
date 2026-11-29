#!/usr/bin/env python3
"""RUN128 editor: replay paired first height in accepted relative C endpoint.
Prepared, not yet executed. See RUN128_PAIRED_RELATIVE_TERMINAL.lean for
actual RUN127 local receipt, exact premises, dynamic backtrack and next action.
Reuse the shared authenticated environment, do not mix incompatible oleans.
"""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
SWARM=HERE.parents[1]
sys.path.insert(0,str(SWARM/"dependencies"/"compact"))
import RUN100_RELATIVE_TERMINAL_ZPOW_REPLAY as parent
q=parent.old.q

def main():
    q.req(q.queue.blob(Path(parent.__file__))=="48b6dcd3290fc575cc634d831a94882aeb143dd2","changed accepted relative driver")
    invoke=q.main
    q.main=lambda: None
    try:
        parent.main()
    finally:
        q.main=invoke
    q.STAGES += [
        dict(path="specialists/proof_editor/2026-11-29_SIGNED_EVENTUAL_SCALAR_TOWER_REPAIR.lean",
             module="EditorSignedEventualDeterminant",guard="EDITOR_EVENTUAL_GUARDS_OK",
             sha="2bf9e951a8928ac747c5386b84a803b89f368548",
             probes=["editor_one_determinant_eventual","Data.editor_eventual_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/2026-11-28_JOINT_FIT_PAIRED_DETERMINANT.lean",
             module="EditorJointFitPairedDeterminant",guard="EDITOR_FIT_GUARDS_OK",
             sha="c582c7406d98842955623a172fca9e739d02151b",
             probes=["Data.editor_fit_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/2026-11-29_PAIRED_C_ENTRY_DET_REPAIR.lean",
             module="EditorPairedDeterminantLocalLimit",guard="EDITOR_PAIRED_LOCAL_LIMIT_GUARDS_OK",
             sha="4699ac5ddbfc7bd7ba1c6a5b4e8e19075d72b24e",
             probes=["editor_one_determinant_paired_eventual","editor_one_determinant_paired_uniform_eventual"]),
        dict(path="specialists/proof_editor/2026-11-29_PAIRED_C_CALLER_ALIAS_REPAIR.lean",
             module="EditorPairedFitLongFormsCaller",guard="EDITOR_PAIRED_CALLER_GUARDS_OK",
             sha="fd3d545283ab85e01f9e74dbb7d5473808f87b1e",
             probes=["Data.editor_paired_fit_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/RUN128_PAIRED_RELATIVE_TERMINAL.lean",
             module="Editor128PairedRelativeTerminal",guard="EDITOR128_PAIRED_RELATIVE_GUARDS_OK",
             sha="405d3368b1fe7be586615a0213f93f5d65351f34",
             probes=["Data.editor_paired_first_height_bridge","Data.editor128_paired_relative_C",
                     "editor128_paired_relative_star","editor128_paired_relative_primeError",
                     "editor128_paired_relative_right_half","editor128_paired_relative_zeta_line"])
    ]
    q.req(len({s["module"] for s in q.STAGES})==len(q.STAGES),"duplicate stage")
    q.ROOTS=["urt_native_zeta_line","dep96_relative_zeta_line",
             "Data.editor_paired_fit_integral_forms_long_original_bridge",
             "Data.editor_paired_first_height_bridge","Data.editor128_paired_relative_C",
             "editor128_paired_relative_zeta_line"]
    retired_candidates=["Data.heightLe_volume_rows","Data.dep96_relative_C",
        "dep96_relative_star","dep96_relative_primeError","dep96_relative_right_half",
        "dep96_relative_zeta_line","one_determinant","Data.heightLe_volume_ratio_sq",
        "Data.volume_iota_eq_prod_liftVolume"]
    q.REQUIRED=[n for n in q.REQUIRED if n not in retired_candidates]+[
        "Data.editor_paired_first_height_bridge","Data.editor_paired_fit_heightLe_volume_rows",
        "Data.editor_pairedFitDetIndex_of_fit","Data.editor_fitDetIndex_of_eventual",
        "Data.editor_eventual_detIndex_of_index","editor_one_determinant_paired_eventual",
        "editor_le_one_of_forall_gt","Data.crude_rows","Data.editor128_paired_relative_C",
        "editor128_paired_relative_star","editor128_paired_relative_primeError",
        "editor128_paired_relative_right_half","editor128_paired_relative_zeta_line"]
    q.TAIL=q.once(q.TAIL,'"Dep96RelativeTerminalTransport",roots,rawgraph',
                           '"Editor128PairedRelativeTerminal",roots,rawgraph')
    q.TAIL=q.once(q.TAIL,'masks={n:0 for n in wanted}',
        'wanted.update('+repr(retired_candidates)+')\n        masks={n:0 for n in wanted}\n        pair=dict(shared=0,old_only=0,new_only=0)')
    q.TAIL=q.once(q.TAIL,'row=json.loads(line)',
        'row=json.loads(line)\n                m=row["root_mask"]\n                a,b=bool(m&2),bool(m&(1<<(len(roots)-1)))\n                if a and b: pair["shared"]+=1\n                elif a: pair["old_only"]+=1\n                elif b: pair["new_only"]+=1')
    q.TAIL=q.once(q.TAIL,'"human_assembly_verified":False',
        '"paired_relative_delta":dict(pair,net=pair["new_only"]-pair["old_only"]),\n'
        '            "paired_observed":{n:bool(masks[n]&terminal) for n in '+repr(retired_candidates)+'},\n'
        '            "human_assembly_verified":False')
    q.TAIL=q.once(q.TAIL,'"scope":"relative C terminal candidate; old factorization and costs measured, not assumed absent",',
        '"scope":"paired first height with finite-fit and relative second height; old names measured, not assumed absent",')
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
