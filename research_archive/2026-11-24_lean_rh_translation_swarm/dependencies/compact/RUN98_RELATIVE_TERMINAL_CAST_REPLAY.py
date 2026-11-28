#!/usr/bin/env python3
"""RUN98, 28 Nov 2026: exact RUN97 diagnostic repair. PREPARED, not replayed.
Source pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Claude and collaborators.

Actual Actions 46190649619, status blob 2b4ac6411865c649e40efe626db9deb5e69706da,
exit 1, 312.14 s. Dep94 log 79c21be1f3eae9bd47e2b36ed706ee0f4b9ff58c:
line 230: complex power of a real cast versus cast of a real power.
dep94_split_volume_factor reports the three standard axioms; conditional
consumer reports sorryAx due to failed elaboration; whole module rejected.
No Dep95/96 logs or six-root comparison published. No retirement.

Dynamic choice: (1) bypassing consumer entirely would abandon its existing
guard and evidence; (2) changing statement types introduces unnecessary
bridge obligations; (3) use the exact ring-hom power identity, preserving
the complete statements and graph probes. Reassess: same cast occurs in
RUN95, so merge this local repair under the same quantified theta/o/K
context. Do not claim the other RUN95 obligations compile. No need to
repeat terminal join or scalar calculations. Original source preserved.
RUN109 46167991747 independently confirmed successful; accepted RUN111
retained. Peer index/weighted/scalar branches separate.

Source mathematical premise: for r=norm(kappa(theta i)/kappa(1)) real,
the complex embedding of r^2 equals the square of its complex embedding.
Consequently inverses, i.2 images and local norms agree. Only the cast
normalization is changed; no sign, nonzero, rank or budget premise added.
The patched files differ from the originals by one exact proof anchor each.
Connector JS executed two exact reversible source-diff checks and two
missing-anchor negative controls; not a Lean check. No native engines
executed in this turn. Keep all original graphs and open A1-C3 obligations.
RESUME HERE: inspect compute/rh-compact-relative-terminal-cast-repair-20261128/
status.json and first failed stage log, or reconcile six-root masks on pass.
HANDOFF integration/kernel/audit. No workflow or schedule change.
"""
from pathlib import Path
import RUN97_RELATIVE_TERMINAL_REPLAY as old

HERE = Path(__file__).resolve().parent
def main():
    q=old.q
    q.req(q.queue.blob(Path(old.__file__))=="0f20d68cbbf1ed65cdb38c67064a7b8273797c70","changed RUN97")
    old.configure()
    patches={
      "Dep94DirectRelativeChainHeight": ("RUN94_DIRECT_RELATIVE_CHAIN_HEIGHT.lean","b7948c1a904e7d8043122323fb4cf2fa0877bbc9","RUN98_DEP94_CAST_REPAIR.lean","ea604c61e16877a481949cc1605b48e770b1cced"),
      "Dep95RelativeHeightLocalUnit": ("RUN95_RELATIVE_HEIGHT_LOCAL_UNIT.lean","13ac1bc246fa825189f986c96c11824616be0974","RUN98_DEP95_CAST_REPAIR.lean","039c38d1bc97adc92af75d842edc29b89efa2b9e"),
    }
    a="(K θ o).mono (by simpa using D.le_of_hasLogBound) fun _ ↦ le_rfl"
    b="(K θ o).mono (by simpa using D.le_of_hasLogBound) (by\n       intro ι\n       simp only [Complex.ofReal_pow] <;> exact le_rfl)"
    seen=set()
    for stage in q.STAGES:
        if stage["module"] not in patches:
            continue
        src,sha,dst,newsha=patches[stage["module"]]
        q.req(q.queue.blob(HERE/src)==sha,"old source changed")
        q.req(q.queue.blob(HERE/dst)==newsha,"repair source changed")
        q.req(q.once((HERE/src).read_text(),a,b)==(HERE/dst).read_text(),"nonlocal drift")
        stage.update(path="dependencies/compact/"+dst,sha=newsha)
        seen.add(stage["module"])
    q.req(seen==set(patches),"missing repaired stage")
    q.__file__=str(Path(__file__).resolve())
    q.main()
if __name__=="__main__":
    main()
