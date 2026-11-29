#!/usr/bin/env python3
"""RUN121 (29 Nov 2026) — A1 marked Hecke pairing, targeted repair.
Actual RUN120 ERROR: run 46226214429, bad_block_compile.log blob
01810d7140ea969a8eb87828062155e5321ccf60, receipt blob
2ce2d7e32e7ac2ee8eb10ec763c439202e27bde4. Helpers and rank
recompiled successfully; both new roots contain sorryAx due to two
failed tactic goals, so neither accepted. Native baseline run
46167991747 all three jobs success; retain its original graph.
Read mission c894234c49cf82dac100631755fe71fc01127a7b and five URT
checkpoints, current spine and obligations 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a.
A1 remains open, D1/E1 already audited; do not reopen. Peer editor RUN127
C bridge accepted with retained suppliers; independent lane.
Source compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
New/TwistedHecke/ElementaryDivisors.lean of_pairing, lines 33-55;
New/Core/ModuleIndex.lean IndexDvd.of_det_dvd.
Credit Alpoge, Sernau, Claude and collaborators.

Dynamic choices: (1) reconstruct ambient Smith (retained fallback,
high resistance); (2) use associativity to close first actual residual
goal, then transport mapMatrix to entrywise Matrix.map at second;
(3) new mathematical determinant proof (unnecessary). Choose (2):
first goal already has exactly the same noncommuting factors on each
side, only parentheses differ. Second goal is a definitional
presentation mismatch. The rank caller had no independent diagnostics;
reuse all 8 accepted helper/rank proofs. No changed theorem statements.
Recompute frontier after repairs: only native receipt, then coordinate
normalization and original index caller. No general O(N) discovery claim.

Source-matched human caller bridge (not native checked; clarify next step):
for output Smith U (beta Q) V = diag(q), U,V invertible, set
Q'=QV, R'=V^-1 R, beta'=U beta, M'=M U^-1.
Then R'Q'=1; beta'M'-aI=U(beta M-aI)U^-1, divisible entrywise by
aw. The collision hypothesis transports by (u,v) -> (Vu,U^-1 v),
with identical F and aw. Do NOT transform M by V (would generally
destroy the scalar congruence). Bad indices L={i: not q_i divides a}
have q_i=a c_i with c_i nonunit by total divisibility (a nonzero),
including q_i=0. Restriction J and inclusion I give JI=1 and
J diag(q)=a diag(c) J. Ambient inclusion exists from card L<=card E
<=card ambient by reduction of split injection RQ=1 to the residue field.
These are exactly the extra premises of the conditional RUN120 rank caller.
For good i choose d_i=q_i, bad i choose d_i=z; diag(d) maps into
im diag(q)+z O^E, det divides a^(d-l) z^l (and hence a^d z^l).
Use IndexDvd.of_det_dvd, transport along U^-1, with V irrelevant to
image. If z divides a, choose l=0 and zI immediately, base rank from
hn on u=(aw)e_j,v=0,F=Qcol_j. If a=0 and E nonempty, l=0 and
IndexDvd ... 0 directly using zero coefficient matrix for each
finite family (also empty family determinant 1 divides 0); if E
empty source/target submodules agree. Base rank same. No new tests
claimed for these human bridge details.

RESUME HERE: inspect RUN121 bad_block_compile.log and run121.json;
if both new roots compile with standard axiom guards, instantiate
output Smith coordinate changes above with actual native units,
then connect diagonal IndexDvd and a=0. If not, repair actual first
diagnostic. No original of_pairing or terminal replacement yet.
HANDOFF TO: theta/kernel/integration, A1.
"""
import hashlib
from pathlib import Path
LANE=Path(__file__).resolve().parent
p=LANE/"RUN119_NATIVE_RANK_REPAIR_REPLAY.py"
raw=p.read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="4a58af8dd22b4cdd5b18781f10af70fdc0148bac"
s=raw.decode()
extra=r'''            bad=out/"Run120BadBlock.lean"
            original_bad=pin(LANE/"COMPACT_RUN120_BAD_BLOCK_RANK.lean","b118dbecb701a0f11af568d1430d0559fe4cdd93")
            patches=[
              (b"simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub]",
               b"simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_assoc]"),
              ("    rw [(residue O).map_det, hres, Matrix.det_one]".encode(),
               "    rw [(residue O).map_det]\n    change (H.map (residue O)).det ≠ 0\n    rw [hres, Matrix.det_one]".encode()),
            ]
            for old,new in patches:
                require(original_bad.count(old)==1,"RUN121 repair anchor drift")
                original_bad=original_bad.replace(old,new,1)
            bad.write_bytes(original_bad)
            rec["bad_source_blob"]=blob(bad)
            rec["bad_block_native_verified"]=False
            checkpoint()
            rc=run("bad_block_compile",["lean","--tstack=400000","-R",out,"-o",out/"Run120BadBlock.olean",bad],root,1800,False)
            rec["bad_block_compile_returncode"]=rc
            checkpoint()
            require(rc==0 and "RUN120_BAD_BLOCK_GUARDS_OK" in (out/"bad_block_compile.log").read_text(),"bad-block compile/guard failure")
            rec["bad_block_native_verified"]=True
            checkpoint()
'''
inject = '''import re
anchor2='            engine=pin(HERE.parent/"RHProofTermPrune.lean"'
assert s.count(anchor2)==1
s=s.replace(anchor2,EXTRA+anchor2,1)
s=s.replace("run119.json","run121.json")
a='import Run118Rank\\\\n",1)'
b='import Run118Rank\\\\nimport Run120BadBlock\\\\n",1)'
assert s.count(a)==1
s=s.replace(a,b,1)
s,n=re.subn(r'(?m)^            roots=\\[.*\\]$', '            roots=["run120_bad_block","TwistingData.run120_rank_of_bad_block"]',s)
assert n==1
'''.replace("EXTRA",repr(extra))
anchor='compile(s,str(p),"exec")\n'
assert s.count(anchor)==1
s=s.replace(anchor,inject+anchor,1)
exec(compile(s,str(p),"exec"),globals())
