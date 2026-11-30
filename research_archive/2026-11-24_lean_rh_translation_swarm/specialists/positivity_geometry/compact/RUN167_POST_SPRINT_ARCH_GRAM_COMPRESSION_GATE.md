# RUN167 — all-conjugate compressed Gram: exact obstruction to the shortcut
30 November 2026, positivity lane, manager 19:12 assignment. Status: source-matched mathematical derivation and exact counterexample; no native replay or accepted positive-net replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec and lightning c894234c49cf82dac100631755fe71fc01127a7b fetched. Board ffea57cb3fd4e7c57dc8b74a638b1309ce932972; ledger 79fd6795ac86994ef78b997c8a1b5592b70dce2a; spine ea74f88d946eeb36a3fa63c8ea34eeeb6fa5b19e consulted; five lightning checkpoints and AGENTS/SWARM/HANDOFF/EXPANSION consulted. Prior RUN131 and RUN51 (7acbf5863a415dc595e4b5090b80c24190419d6f) already supply the eigenvector argument. Do not add another exposition of it.

## Actual caller and adaptive decision
LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1:76–95 norm_det_compressedGramOp_arch_le, actual receiver 119–121 heightLe_liftVolume_ratio. Exact source budget: 20 nonblank code lines including statement, 17 proof-body lines, plus include sep tst in at 72. Target <=19 including any new helpers and receiver changes. ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:200–206 supplies S at the trivial twist. LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896:164–173 supplies paired-metric Cauchy–Schwarz. FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825:96–111 supplies tested projection with eligible split w, central e0, range/kernel hypotheses.

Let h=smallHookNumber>0, g=gl, L=range(goodLift), P=P_L, K=h P gg*|L, C=complex conjugation, sigma'=C sigma C. Write q(x)=sum_a weylNormSq(x_a) on tables, Q_sigma(x)=q(sigma x). Retain S: h normSqAt(g x,sigma)<=exp(beta) Q_sigma(x) for all x,sigma; retain sep and tst and exact L context. The ordinary Hermitian spectral bound route is initially attractive but fails after conjugation (counterexample below). The existing eigenvector route already uses the required two embeddings and testedness; it is not a new result. Explore instead direct operator norm on the image of g*|L, then recompute cost.

For z in L put x=g*z and y=g*Kz. Choose the SAME context test table w=(sigma')^(-1) sigma y entrywise. Integral table Gram entries give sigma(<w,y>)=Q_sigma(y), and adjointness gives <w,y>=h<g w,P g x>. Then the native paired Cauchy–Schwarz, tested projection on g x, and S at sigma and sigma' give
    Q_sigma(y) <= exp(beta) sqrt(Q_sigma(x) Q_sigma(y)).
If Q_sigma(y)=0 the next bound is automatic; otherwise divide by its positive square root:
    sqrt(Q_sigma(g*Kz)) <= exp(beta) sqrt(Q_sigma(g*z)).
This is a direct operator bound, stronger than a bound on each eigenvalue, and uses no claim that sigma preserves adjoints. The complex subspace E_sigma=sigma(g*L) is a vector subspace by surjectivity of sigma. The complex-linear operator B_sigma on it defined by B_sigma(sigma(g*z))=sigma(g*Kz) is well-defined since g*z=0 implies Kz=0. Under sep the map z -> sigma(g*z) is a sigma-semilinear bijection to E_sigma; the matrix of B_sigma in the transported basis is the entrywise sigma of the matrix of K. Thus det B_sigma=sigma(det K). Choose a q-orthonormal basis in E_sigma and apply Hadamard to B_sigma, giving |sigma(det K)|<=exp(dim L beta), including dim L=0. No additional assumption beyond original native premises. If sep fails then K has nontrivial kernel and determinant zero, so sep is not mathematically necessary for this arch bound alone; it is still needed by the existing p-adic caller. This conditional weakening does not remove a global dependency.

Cost recomputation: the direct operator route needs new formalization of the transported subspace, semilinear basis, norm on that image and determinant transport, all absent from the original 17-line local proof. No complete <=19-line native candidate is established. Keep the existing eigenvalue route, not an overlay; do not allocate CI to the direct norm alternative. Its concise inequality can replace (not append to) an existing explanation only if the editor's net prose count decreases and retains the precise projection hypothesis. No global graph retirement.

## Exact obstruction (stronger than merely failure of positivity)
In a finite-dimensional algebraic model take t=2^(1/4)>0, q=t^2=sqrt(2), v=(1,t)^T, L=span(v) in C^2 with ordinary inner product, h=1, g:C->C^2, g(a)=(a,0). Then S holds with beta=0 at ALL complex automorphisms (g rational) and g*|L is injective. P=vv^T/(1+q) is the ordinary orthogonal projection. K=Pgg*|L has sole eigenvalue alpha=1/(1+q). There is an automorphism of C extending t->it, so sigma(q)=-q. Therefore
    |sigma(det K)|=|1/(1-q)|=1+sqrt(2)>1=exp(dim L beta).
Moreover ||sigma(Pg(1))||^2=(1+q)/(1-q)^2=7+5q>1=||sigma(g(1))||^2.
Thus even all-automorphism S, sep, ordinary positivity and projection contraction at the identity cannot substitute for the tested conjugate projection bound. This is a model counterexample to the weakened abstract implication, not a counterexample to the native automorphic theorem (the testedness/range hypotheses are deliberately not asserted). Backtrack from the ordinary-positive branch. Preserve the same selected split place, central projection, testedness and sigma-paired test in the accepted route.

Executed exact SymPy regression in local container (not Lean):
    import sympy as s
    q=s.sqrt(2); t=s.root(2,4); I=s.I
    v=s.Matrix([1,t]); P=v*v.T/(1+q); g=s.Matrix([1,0]); a=1/(1+q)
    assert s.simplify(P*P-P)==s.zeros(2)
    assert s.simplify(P*g*g.T*v-a*v)==s.zeros(2,1)
    vs=s.Matrix([1,I*t]); Ps=vs*vs.T/(1-q)
    a_s=s.radsimp(1/(1-q)); image=Ps*g
    Q=s.simplify((s.conjugate(image).T*image)[0])
    assert s.simplify(a_s+1+q)==0
    assert s.simplify(Q-(7+5*q))==0
    assert s.simplify(-a_s-1).is_positive and s.simplify(Q-1).is_positive
All five assert statements executed successfully (six predicates). Output sigma(alpha)=-sqrt(2)-1, absolute=1+sqrt(2), projection squared norm=(1+sqrt(2))^3. This verifies only the exact finite model arithmetic.

## Receipts and handoff
Direct job lists re-read for 46167991747,46232195227,46292558378,46437806433: all 12 historical jobs completed/success, not a new candidate pass. Local command -v lean/lake returned no executable; compact rh_scan/prune/reduce/auto/frontier not run. No candidate dispatch, no new native proof, no original/reduced graph or axiom changes. Board reports original 76149 / matched 76144 source lines and verified net subtraction zero. No general O(N) search claim.
RESUME HERE: retain norm_det_compressedGramOp_arch_le unchanged; after manager assignment, inspect the actual remaining tested projection supplier FitTwists.lean:96–111 for a same-premise positive-net change only if not already allocated. Otherwise report the exact unpaid quantitative comparison norm S at ComparisonForms.lean:131–150 to manager, rather than duplicating the inverse-ratio and K lanes. HANDOFF manager/integration/editor/audit.
