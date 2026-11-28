#!/usr/bin/env python3
"""RUN97 dependency lane: authenticated relative-height terminal replay.
28 Nov 2026. PREPARED/QUEUED, not a native receipt. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Claude and collaborators.

Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
9740bf583d9b0ea854700851f76b41035b6c0d4b; ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e. Read five URT checkpoints,
SWARM, HANDOFF, AGENTS, continuity and research/CI entry sections.
RUN109 46167991747 completed success, retained. RUN111 accepted
46180107827, terminal 207835 nodes/8749037 edges, original signed
heights and volume factorization still live (see reconciliation
d2236eb1aa6c03674744f88c316572e528a1fad5).
Latest peer head 9edd48f2a8f1c9266812d4a10310dc078baee425:
A2 replay and scalar/index repairs proceeding separately. Do not
duplicate these or the accepted finite-fit/nonzero junction.

Dynamic branch decision: (1) direct nonzero merged with accepted RUN111;
(2) generic cost wrapper deletion rejected by RUN96 surviving triangle
path; (3) relative C supplier remains the smallest exact caller change
in our lane; recompute resistance after its actual compile diagnostic;
(4) use existing authenticated replay rather than another isolated
scalar calculation or cold build. Retain both old endpoint roots,
old relative-height control and new C/height/terminal roots.
Measure old quantitative factorization and cost helpers rather than
assuming absence. The original A/B and first C height are required.
Do not count any deletion until checked terminal reachability.
No O(N) arbitrary proof search claim.

Executed connector source preflight: all five immutable input blobs
(RUN108, RUN111, RUN94/95/96) matched; 11 exact anchors checked,
including staged imports, guards and the five-step terminal transport
endpoint. Removing the DEP96 guard string was detected in a negative
control. No new Lean execution in this session. This driver uses the
same checked runner as RUN111, reusing the authenticated shared cache
and original graph exporter. Source/proof candidates unchanged.
RESUME HERE: read compute/rh-compact-relative-terminal-replay-20261128/
status.json and actual stage logs on cathedral-research-state; repair
the first real failing declaration if any, otherwise reconcile the
six-root membership histogram and observed masks. HANDOFF integration,
kernel, audit. No schedule or protected workflow change.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "specialists" / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q
import RUN111_URT_FINITE_NONZERO_JOIN as base

def configure():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.req(q.queue.blob(Path(base.__file__)) ==
          "1d026538bf6ad376831f56abceef438a9e063234", "changed RUN111")
    # Reuse exact accepted stages, without launching a duplicate runner.
    invoke = q.main
    q.main = lambda: None
    try:
        base.main()
    finally:
        q.main = invoke
    q.STAGES += [
        dict(path="dependencies/compact/RUN94_DIRECT_RELATIVE_CHAIN_HEIGHT.lean",
             module="Dep94DirectRelativeChainHeight",
             guard="DEP94_DIRECT_GUARDS_OK",
             sha="b7948c1a904e7d8043122323fb4cf2fa0877bbc9",
             probes=["Data.dep94_split_volume_factor",
                     "Data.dep94_relative_height_consumer"]),
        dict(path="dependencies/compact/RUN95_RELATIVE_HEIGHT_LOCAL_UNIT.lean",
             module="Dep95RelativeHeightLocalUnit",
             guard="DEP95_DIRECT_GUARDS_OK",
             sha="13ac1bc246fa825189f986c96c11824616be0974",
             probes=["dep95_ratio_cancel","Data.dep95_heightLe_volume_ratio_sq"]),
        dict(path="dependencies/compact/RUN96_RELATIVE_TERMINAL_TRANSPORT.lean",
             module="Dep96RelativeTerminalTransport",
             guard="DEP96_LOCAL_TRANSPORT_OK",
             sha="7317f31443d85b24124bd29b2d4f0b6aa034789d",
             probes=["Data.dep96_relative_C","dep96_relative_star",
                     "dep96_relative_primeError","dep96_relative_right_half",
                     "dep96_relative_zeta_line"])
    ]
    q.ROOTS = ["urt_native_zeta_line","urt_finite_nonzero_zeta_line",
               "Data.heightLe_volume_ratio_sq","Data.dep95_heightLe_volume_ratio_sq",
               "Data.dep96_relative_C","dep96_relative_zeta_line"]
    observed = ["Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume",
                "Data.CostsSquares.mul","Data.CostsSquares.of_norm_sq_eq_mul_card_zpow",
                "exists_isTriangle","Data.urt_finite_nonzero_C",
                "urt_finite_nonzero_star","urt_finite_nonzero_primeError",
                "urt_finite_nonzero_right_half","urt_finite_nonzero_zeta_line"]
    q.REQUIRED = [n for n in q.REQUIRED if n not in observed] + [
        "Data.dep94_split_volume_factor","Data.dep95_heightLe_volume_ratio_sq",
        "dep95_ratio_cancel","Data.heightLe_liftVolume_ratio",
        "Data.dep96_relative_C","dep96_relative_star","dep96_relative_primeError",
        "dep96_relative_right_half","dep96_relative_zeta_line"]
    q.TAIL = q.once(q.TAIL, '"URTFiniteNonzeroTerminal",roots,rawgraph',
                            '"Dep96RelativeTerminalTransport",roots,rawgraph')
    q.TAIL = q.once(q.TAIL, 'wanted=set(roots+REQUIRED+BANNED)',
                            'wanted=set(roots+REQUIRED+BANNED+'+repr(observed)+')')
    q.TAIL = q.once(q.TAIL, '"scope":"finite C1 and direct nonzero C joined at terminal; original deep suppliers retained",',
                            '"scope":"relative C terminal candidate; old factorization and costs measured, not assumed absent",\n'
                            '            "terminal_observed":{n:bool(masks[n]&terminal) for n in '+repr(observed)+'},')
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()
