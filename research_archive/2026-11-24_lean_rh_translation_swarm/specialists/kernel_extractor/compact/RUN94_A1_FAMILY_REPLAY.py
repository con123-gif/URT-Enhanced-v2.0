#!/usr/bin/env python3
"""RUN94 shared extended cache replay; no new Lean receipt until actual CI.
Reuses RUN108 retained workspace, compiles verified small modules in SAME
environment rather than mixing object caches; retains baseline 46167991747.
Exact RUN93 source mirror has blob 4da2293d70af34879b60c202317b7dfcc8e5867a.
RESUME HERE: inspect compute/rh-compact-a1-family-transport-20261129/status.json,
outputs/run92/Run94Family.log and outputs/run92/six_root_comparison.json.
No dependency retirement without final root audit.
"""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as previous

def main():
    previous.req(previous.queue.blob(Path(previous.__file__))=="5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    previous.STAGES=[
      {"path":"specialists/kernel_extractor/compact/RUN90_A1_JET_SUPPLIER_SPLIT.lean",
       "module":"Run90Jet","guard":"RUN90_EIGHT_AXIOM_FIVE_STATEMENT_GUARDS_OK",
       "sha":"53aae7372d9fd5c3d73add1837e13748031d896d",
       "probes":["Parameters.kernelRun90_jet_core","Data.IsGoodDatum.kernelRun90_gaugeLe_one"]},
      {"path":"specialists/kernel_extractor/compact/RUN94_AUTHENTICATED_RUN92_TRANSPORT.lean",
       "module":"Run92Transport","guard":"RUN91_SIX_STATEMENT_AXIOM_AND_DIRECT_GUARDS_OK",
       "sha":"4da2293d70af34879b60c202317b7dfcc8e5867a","probes":["Data.kernelRun91_exists_indexDvd_Bmu_divisible"]},
      {"path":"specialists/kernel_extractor/compact/RUN94_A1_FAMILY_TRANSPORT.lean",
       "module":"Run94Family","guard":"RUN94_TWO_STATEMENTS_DIRECT_AXIOM_GUARDS_OK",
       "sha":"cd408c661dba7812a2eac1cb7e049d978e7bb6bd",
       "probes":["Data.kernelRun94_short_forms","Data.kernelRun94_exists_family_covolumeSq_le"]}
    ]
    previous.ROOTS=["Data.exists_indexDvd_Bmu_divisible","Data.kernelRun91_exists_indexDvd_Bmu_divisible",
        "Data.short_forms","Data.kernelRun94_short_forms","Data.exists_family_covolumeSq_le",
        "Data.kernelRun94_exists_family_covolumeSq_le"]
    previous.REQUIRED=["Data.kernelRun91_exists_indexDvd_Bmu_divisible","Data.kernelRun94_short_forms",
        "Data.enough_forms","Data.exists_indexDvd_fourierOp_pow","Data.IsMarked.hasType_prod_markOperator_pow",
        "exists_mul_mem_integralAbove"]
    previous.BANNED=["New.grh","New.zeta_zeros_on_line","star_inequality","riemannHypothesis",
        "riemannZeta_eq_zero_re","run91_original_star_control","Data.exists_family_covolumeSq_le"]
    previous.TAIL=previous.once(previous.TAIL,'"EditorSquaredStarNativeEndpoint"','"Run94Family"')
    previous.TAIL=previous.once(previous.TAIL,"native joined candidate retains original A/B suppliers",
        "A1 transport to same A/B family; old index/short membership reported, no terminal deletion")
    previous.__file__=str(Path(__file__).resolve())
    previous.main()
if __name__=="__main__":main()
