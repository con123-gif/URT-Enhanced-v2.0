# RUN168 — tested projection: isolate the two normality payments, reject identity-only shortcut
30 November 2026. Positivity lane, manager 20:12 assignment. Exact source audit and executed model counterexample; no native replacement or accepted reduction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint and lightning pinned blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b directly read. Board ab28c0fdbe643232e1635ff1853e01716bbc14b3; ledger c03051f3e883d31cc3a261f8c92b95291dcfd5ce; spine ba29faf539250996d1d3825b45ed74a2c507e60f. Five lightning checkpoints and AGENTS/SWARM/HANDOFF/EXPANSION consulted. Continue RUN167 without reopening the Gram argument.

## Literal source gate and exact caller
New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825, normSqAt_starProjection_le: **96–112 inclusive, 17 nonblank code lines**, not 96–111 (which omits the final using clause). Three statement lines, 14 body lines; no new imports needed for the original. Keep manager's stricter <=15-line budget including any changed helpers and callers. Actual receiver New/Rows/LiftVolumeHeight.lean:76–95 (RUN167). LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896:99–134 supplies conjugate metric, definiteness and finite dimension; 164 supplies normSqAt. Original lines 109–110 are the conversion from that norm to the real part of the conjugate pairing, not an unneeded assumption.

Write A=groupAlgAction e0, H=H_w(testValue w), Z=Z', and H_sigma^sharp for the adjoint supplied by innerAt_heckePolyOnForms at the conjugate place with the exact coefficient sigma^{-1}(conj(sigma X)). Put B_sigma=innerAt sigma (conjugate-linear in first slot for the sigma-pulled-back conjugation). Keep the same eligible w, central e0, Z subset range A intersect ker H, h:IsTested e0 Z^perp y, and all sigma. At every sigma A is self-adjoint and H commutes with H_sigma^sharp by the pinned source (FitTwists 77–89). A is idempotent. Both H-kernel directions follow from one equality:
    B_sigma(H_sigma^sharp u,H_sigma^sharp u)
      = B_sigma(u,H H_sigma^sharp u)
      = B_sigma(u,H_sigma^sharp H u)
      = B_sigma(Hu,Hu).
Definiteness gives ker H_sigma^sharp = ker H, **at the same sigma**. This is one human explanation, not a new independent supplier.

At sigma=1, S=Z+ker A+range H has S^perp=Z^perp intersect range A intersect ker H. The test at w implies y in S by finite-dimensional double orthogonal. This pays the obtain block 100–104. For y=z+x, z in Z and x in ker A+range H, the second use of the equality at arbitrary sigma gives B_sigma(x,z')=0 for all z' in Z: on ker A use B_sigma(x,Au)=B_sigma(Ax,u)=0; on range H use B_sigma(Hv,z')=B_sigma(v,H_sigma^sharp z')=0. At 1 this identifies the ordinary starProjection y=z. At sigma, expand B_sigma(y,y), cancel both cross terms using conjugate symmetry and take real parts after sigma, not before:
    normSqAt(y,sigma)=normSqAt(z,sigma)+normSqAt(x,sigma)>=normSqAt(z,sigma).
The conversion is exact by innerAt_eq_stdClassSum, map_classSum reLm, and nonnegative Weyl norms. No Galois automorphism is assumed to preserve the ordinary Hermitian metric.

## Adaptive route selection
Start with actual first orthogonality block 100–104, not another Gram variant. Branch I: replace both normality payments by ordinary normality; first block closes, then the new exact counterexample below obstructs line 107. Branch II: share the displayed kernel equality per sigma. This pays both mathematical uses, but the first call requires one direction at sigma=1 and the second the reverse at independent sigma. A Lean helper proving both directions would need its full counted proof and consumers; no verified <=15-line replacement found. Branch III: remove real-part conversion e at 109–110 by class-sum normalization. It must still prove the same identity in both sides and preserve the cross-term simp. Inlining the existing generalized equality is line packing, not subtraction; unfolding the class sum before eliminating cross terms risks losing the exact d rewrite. No complete shorter elaborated proof established. Recompute: branch I invalid, II retains two distinct contexts, III no demonstrated savings. Retain original native lemma and all dependencies. No new wrapper, no dispatch or manuscript addition. The first unpaid step for the shortcut is H z'=0 implies H_sigma^sharp z'=0 at arbitrary sigma, not the positivity of B_sigma.

## Exact model isolates the second normality payment (not a counterexample to the native theorem)
Take V=C^2, q=sqrt(2), t=2^(1/4), v=(1,t), Z=Cv, A=I, y=(1,0), P=vv^T/(1+q), H=I-P. At identity H is Hermitian idempotent, ker H=Z, range H=Z^perp, so the first decomposition succeeds. Both identity-adjoint tests (H and H*) are vacuous since Z^perp intersect ker H=0. Use the algebraic conjugate sigma(t)=it, sigma(q)=-q. For each sigma use the exact pullback of the ordinary coordinate Hermitian metric and its corresponding adjoint H_sigma^sharp=sigma^{-1}(sigma(H)^*). Then sigma(H) is still idempotent but is not normal. For x=Hy, sigma(v)=(1,it),
    sigma(x)^* sigma(v)=4+2sqrt(2) != 0.
Moreover
    ||sigma(P y)||^2=(1+sqrt(2))/(1-sqrt(2))^2=7+5sqrt(2)>1=||sigma(y)||^2.
Thus even ordinary normality, successful first decomposition, central A, ordinary tests and exact adjoint at every sigma do not suffice if commutation at arbitrary sigma is removed. This local model intentionally does NOT assert the native Hecke commutation or the full automorphic family; it tests only the proposed weakened linear algebra step. RUN167 already ruled out dropping tested projection itself; here isolate the exact second normality use with first normality intact.

Executed exact SymPy certificate in local container:
~~~python
import sympy as s
q=s.sqrt(2); t=s.root(2,4); v=s.Matrix([1,t]); I=s.I; Id=s.eye(2)
P=v*v.T/(1+q); H=Id-P; y=s.Matrix([1,0]); x=H*y
vs=s.Matrix([1,I*t]); Ps=vs*vs.T/(1-q); Hs=Id-Ps
xs=Hs*y; zs=Ps*y; zero=s.zeros(2)
checks=[s.simplify(H*H-H)==zero,s.simplify(H.H-H)==zero,
 s.simplify(H*v)==s.zeros(2,1),s.simplify(x.H*v)==s.zeros(1,1),
 s.simplify(Hs*Hs-Hs)==zero,s.simplify(Hs.H-Hs)!=zero,
 s.simplify(Hs*Hs.H-Hs.H*Hs)!=zero,s.simplify((xs.H*vs)[0])!=0,
 s.simplify((zs.H*zs)[0]-(7+5*q))==0,
 s.simplify((zs.H*zs)[0]-1).is_positive]
assert all(checks),checks
print('checks',len(checks),'PASS')
print('cross=',s.simplify((xs.H*vs)[0]))
print('projection=',s.simplify((zs.H*zs)[0]))
print('commutator11=',s.simplify((Hs*Hs.H-Hs.H*Hs)[0,1]))
~~~
Actual output: 10 checks PASS; cross=2*sqrt(2)+4; projection=(1+sqrt(2))/(1-sqrt(2))**2; off-diagonal commutator=-10*2**(3/4)*I-14*2**(1/4)*I. Finite model arithmetic only.

## Receipts and single next action
Direct job lists reread 46167991747, 46232195227, 46292558378, 46437806433, all 12 historical jobs completed/success. No new Lean candidate PASS; command -v lean and lake returned no executable, no native rh_scan/prune/reduce/auto/frontier or new CI. No graph retirement or source/axiom changes. Board reports 76149 original / 76144 matched comparator and zero accepted source reduction; no O(N) general proof-discovery claim.
RESUME HERE: retain FitTwists:96–112 and LiftVolumeHeight unchanged; ask manager to reassign next actual positive-net candidate at ComparisonForms.lean:131–150 (comparison norm S) if not claimed by another lane; inspect its exact receiver and line budget rather than reopen tested projection. HANDOFF manager/integration/audit. The ten-page proof remains incomplete.