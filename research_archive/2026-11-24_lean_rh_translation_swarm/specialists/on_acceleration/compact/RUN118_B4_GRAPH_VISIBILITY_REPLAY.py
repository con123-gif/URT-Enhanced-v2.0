#!/usr/bin/env python3
"""RUN118 acceleration: repair actual B4 graph-export visibility failure.
Use this in the existing peer replay queue rather than register two jobs.
No theorem body changed. PREPARED only; native pass not claimed.
See RUN118_B4_AUDIT_UMBRELLA.lean for actual receipts and RESUME HERE.
"""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
SWARM=HERE.parents[2]
sys.path.insert(0,str(SWARM/"specialists"/"positivity_geometry"/"compact"))
import RUN127_B4_A2_RELATIVE_REPLAY as peer
q=peer.q

ROOTS=[
    "urt_native_zeta_line","urt_finite_nonzero_zeta_line",
    "run114_a2_zeta_line","dep96_relative_zeta_line",
    "run116_a2_relative_zeta_line","run124_b4_squared_star",
    "run126_a2_b4_relative_zeta_line",
]
def configure():
    q.req(q.queue.blob(Path(peer.__file__))=="3d7aeada6f36e5dcf880d041ff2e5f8677258441",
          "changed peer driver; inspect latest repair rather than duplicate")
    peer.configure()
    q.req(q.ROOTS==ROOTS,"changed seven-root comparison")
    q.req(all(s["module"]!="Run118B4AuditUmbrella" for s in q.STAGES),
          "duplicate umbrella")
    q.STAGES.append(dict(
        path="specialists/on_acceleration/compact/RUN118_B4_AUDIT_UMBRELLA.lean",
        module="Run118B4AuditUmbrella",
        guard="RUN118_ALL_SEVEN_AUDIT_ROOTS_VISIBLE",
        sha="7b0f7de84e1c8c045684f4125ca10937e8404e01",
        probes=ROOTS,
    ))
    q.TAIL=q.once(q.TAIL,'"Run126B4A2RelativeJoin",roots,rawgraph',
                  '"Run118B4AuditUmbrella",roots,rawgraph')
    # Keep all existing roots, reachability guards, original types,
    # authenticated sources, prior root counts and actual graph checks.
    q.__file__=str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__=="__main__":
    main()

# RESUME HERE: positivity/integration, use this wrapper or the equivalent
# one-line import of Run116A2RelativeJoin in a NEW immutable peer module.
# Native proof transport has already emitted its guards; do not repeat
# mathematics. Preserve seven roots and inspect actual graph result.
# Check the latest peer repair/queue before scheduling; no duplicate job.
