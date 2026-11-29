# RUN124 — A1 actual caller consolidation: leave the Hecke congruence in its original coordinates

29 November 2026. SOURCE-MATCHED human derivation and exact finite regression; not native Lean verified. Credit Alpöge, Sernau, Claude and collaborators. Read current mission (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), five URT checkpoints, spine and ledger, protocols and RUN123. The A1 marked pairing supplier is the assigned root-reachable bottleneck; D1/E1 are unchanged. The editor/integration lane retains ownership of the canonical spine and ledger.

## Actual receipts, not inferred from workflow titles
- Frozen RUN109 status b79fa2f7645c9a43ba4568bea712d13dbb1a847c, exit 0, run 46167991747. Accepted confluence status 9e0f7f8ddd15c7af360d72208e82dfc23bee423b, exit 0, run 46232195227. Both were re-read on the state branch. RUN132 common-q queue status file returned 404; do not infer success or launch duplicate.
- RUN123 actual state path compute/rh-compact-prime-smith-repair-20261129/status.json, blob e39141e7f4c53dad9d6f6221d3a59a9278928cc2, run 46237558714, at 07:53:51Z. Overall ERROR. outputs/run123.json e2b5dde3a42708f040ba88ad247992e767316ebd: pairing, rank and bad-block compiler exits 0, all ten helpers remain accepted. Smith compiler return 124, smith_native_verified=false, original_of_pairing_replaced=false, terminal_audit=false. Smith log is empty (e69de29bb2d1d6434b8b29ae775ad8c2e48c5391); this is a timeout, NOT evidence of a particular failed tactic or a mathematical contradiction. The recompiled bad-block log 55f4359614ebf727aa88e5e698192895829ce97e confirms both names and standard three axioms. Prior failed RUN122 diagnostics retained.
- The native environment is unavailable locally (which lean gave no path). No new rh_scan/prune/auto execution, no new graph masks, no supplier retirement.

## Exact caller delta for A1 (replace only RUN123's Smith rank paragraph)
Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, of_pairing lines 45–69, actual hasType_twisted_hecke lines 217–261, pairing invocation 236–246 and index composition 249–250. ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508, IndexDvd.of_det_dvd.

Use the SAME original Q,M,R,beta,a,w,z,G,B and collision predicate, exactly as RUN123. For a nonzero a choose actual two-sided integral Smith units U,V with U(beta Q)V=diag(q). Let L={i:q_i does not divide a}, l=|L|, c_i=q_i/a (nonunit, integral; zero allowed); I0 inserts L, J0 restricts, J0 I0=1 and J0 diag(q)=a diag(c) J0. An embedding of L into the ambient index follows from l<=d=|E| and RQ=1 over the fraction field. No new rank or integral assumption.

**Use one column-basis change, instead of transporting beta and M.** Set
    S=VU, S^-1=U^-1 V^-1,
    Q'=QS, R'=S^-1 R, I'=U^-1 I0, J'=J0 U.
Then
    R'Q'=1, Q'R'=QR, J'I'=1,
    J' beta Q' = J0 U beta Q V U = J0 diag(q) U
                = a diag(c) J0 U = a diag(c) J'.
The original beta M-aI divisibility hypothesis is passed **literally unchanged** to the accepted TwistingData.run120_rank_of_bad_block: beta and M are not transformed. The new collision hypothesis follows by u->Su, v->v, F->F, since Q'u-Mv=Q(Su)-Mv. Its section condition has exactly the same T,n,G,B and maximal ideal. Apply the accepted rank theorem with Q',M,R',beta,I',J',c to obtain d+l<=finrank of the original residue space. No entrywise reconstruction of beta M, no congruence conjugation, no subtraction transport, no scalar-instance repair at this junction. All four inverse identities follow from the actual two-sided Smith units. This is a caller proof, not a new rank variant. The previous Hermite proof is reused.

Retain RUN123's determinant witness without change: choose t_i,b_i on good/bad indices and d_i=a or z as before. W=U^-1 diag(d_i) U=(beta Q)(V diag(t_i) U)+z(U^-1 diag(b_i) U), so det W=a^(d-l) z^l and det W divides a^d z^l even at z=0. IndexDvd.of_det_dvd gives original required budget; same L drives both rank and index. Do not claim the stronger budget has been consumed downstream. The a=0 boundary in RUN123 remains valid (zero coefficient matrix, or zero domain when d=0); for the actual hasType_twisted_hecke invocation a=T.w^j is nonzero by T.w_ne_zero and pow_ne_zero, so no new boundary arithmetic is necessary there. Keep boundary if replacing the general of_pairing statement.

Exact native integration target: use the accepted run120_rank_of_bad_block at the actual Smith junction with the above four adapted matrices. For a compiler proof, hR' comes from (U^-1 V^-1) V U=1 and hR; hJI' from U U^-1=1; hJQ' by the displayed associative chain (no distributivity or map simp). h and hw unchanged. The hn' body is the original hn (S *ᵥ u) v F after Matrix.mulVec_mulVec. This discharges the previous hM/h0/hconj/h' block at its caller; it is not yet an elaborated proof. Preserve the existing full theorem type/universe guard and no-of_pairing dependency guard. Do not import the RH theorem.

Adaptive selection: after timeout with no diagnostic, explored (1) increase wall limit for same giant body (no evidence this fixes it), (2) reconstruct entrywise conjugation (repeated compiler difficulties), (3) change only the column basis and pull back bad-index selectors. Route 3 reaches the accepted rank consumer with the original h and beta,M; rank resistance decreases by removing all four congruence-transport subgoals. Index determinant witness is the same context and remains pending; do not claim a reduction in actual kernel dependencies. Keep original ambient Smith proof and previous output Smith route as archive/fallback. No general O(N) proof-search claim; only previously demonstrated graph traversal is linear under its hypotheses.

## Executed reproducible exact regression
Python 3 / SymPy 1.14.0, seed 20261129, local sandbox; script SHA256 face4a4d7e995de796a5385bf536f034e76ef3205de126c9aab5510927f6449a. Models over integer matrices viewed inside Z_(p); unimodular U,V, integral q_i p-powers or zero, actual h and left inverse. These test only the algebraic caller bridge, not native Hecke matrices or the arithmetic bound. Result: 288 cases, 370 bad columns, 215 nonidentity U, 75 zero z cases, 108 cases containing zero q; 158 cases reject the incorrect untransported J0. All assertions completed. Exact code:

```python
from random import Random
from sympy import Matrix, eye, zeros, diag
r=Random(20261129)
counts=dict(cases=0,bad_columns=0,nontrivial_U=0,wrong_untransported_J_rejected=0,zero_z=0,zero_q=0)
def unimod(n):
    A=eye(n)
    for _ in range(5):
        if n>1:
            i,j=r.sample(range(n),2); A[i,:]=A[i,:]+r.choice([-2,-1,1,2])*A[j,:]
    return A
for p in (2,3,5):
  for d in (1,2,3,4):
    for case in range(24):
      a=p**2; w=p; z=r.choice([0,1,p,p**3]); qs=[r.choice([0,1,p,p**2,p**3,p**4]) for _ in range(d)]
      bad=[i for i,q in enumerate(qs) if q==0 or a%q != 0]; l=len(bad)
      U,V=unimod(d),unimod(d); Ui,Vi=U.inv(),V.inv(); D=diag(*qs); A=Ui*D*Vi
      Q=eye(d).col_join(zeros(d,d)); R=eye(d).row_join(zeros(d,d)); M=zeros(d,d).col_join(eye(d)); W=Matrix(d,d,lambda i,j:r.randint(-3,3)); beta=A.row_join(a*(eye(d)+w*W))
      I0=zeros(d,l)
      for j,i in enumerate(bad): I0[i,j]=1
      J0=I0.T; C=diag(*[qs[i]//a for i in bad]) if l else zeros(0,0)
      S=V*U; Si=Ui*Vi; Q1=Q*S; R1=Si*R; I1=Ui*I0; J1=J0*U
      assert R1*Q1==eye(d) and Q1*R1==Q*R and J1*I1==eye(l)
      assert J1*beta*Q1==a*C*J1 and beta*M-a*eye(d)==a*w*W
      u,v=(Matrix(d,1,lambda i,j:r.randint(-2,2)) for _ in range(2))
      assert Q1*u-M*v==Q*(S*u)-M*v
      ts=diag(*[0 if i in bad else a//q for i,q in enumerate(qs)]); bs=diag(*[int(i in bad) for i in range(d)]); ds=diag(*[z if i in bad else a for i in range(d)])
      index=Ui*ds*U
      assert index==A*V*ts*U+z*Ui*bs*U and index.det()==a**(d-l)*z**l
      assert index.det()*a**l==a**d*z**l
      counts['cases']+=1; counts['bad_columns']+=l; counts['nontrivial_U']+=U!=eye(d); counts['wrong_untransported_J_rejected']+=J0*beta*Q1!=a*C*J0; counts['zero_z']+=z==0; counts['zero_q']+=0 in qs
print(counts)
```

**RESUME HERE:** in the existing authenticated A1 replay, instantiate the original Smith units and bad subtype at the actual of_pairing caller using the single column-basis transport above and the accepted run120_rank_of_bad_block; isolate determinant-only elaboration with bounded heartbeats and a per-declaration marker rather than blindly rerunning the timed-out combined module. Then verify complete original type, downstream hasType caller and constructor-inclusive terminal graph before any retirement. No duplicate RUN132 job. Independent A1 audit requested; remaining marked local margins, depth/projector, same-q prefix and other quantitative inputs remain OPEN. Handoff to editor/integration and theta/kernel/audit.