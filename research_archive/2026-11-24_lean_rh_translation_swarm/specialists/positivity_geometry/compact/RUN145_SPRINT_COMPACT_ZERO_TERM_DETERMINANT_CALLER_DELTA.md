# RUN145 — compact determinant cancellation at the actual Siegel–Weil caller

29 November 2026, 21:53 GMT cycle. PARTIAL human reconstruction, no new Lean replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read mission pins 6369213f (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), 915f23be (c894234c49cf82dac100631755fe71fc01127a7b), latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, 21:12 manager board 0a7334f5cca1f92175b312b4680819abe79934be, live spine 0a2b50b192ef7326b75a3af85fb11205f4268fe3, ledger c9407b083a17e376af171557779303e212640033, AGENTS, SWARM/HANDOFF/EXPANSION, all five lightning checkpoints and exact preceding RUN144 f2db582152780ed4690ed1422b93b752a1434b03. Follow assigned B1/C2 seam, not a new alternative terminal.

## Manuscript-ready insertion at RUN144's first profile bound

Fix the same complete splitting P of S, rank p, target T of rank M, compact K and original Weil datum norm. In ZeroTermHeight 174–194 the actual caller SiegelSets 182–184 takes P'=P, Z=P.kCoord, u=x, so the additional matching-matrix equality is reflexive. Put D=dyadicDiag(x) (2^{x_i} at infinity, 1 at finite places), L=P.lAdelic, Q=P.kAdelic, Lc=P.lCoord, Qc=P.kCoord. The splitting has Qc Q=I and zero complement. Use the original Iwasawa decomposition of g P.levi(D,1): choose κ in the native maximal compact and a∈GL_p(A_E) such that h=g P.levi(D,1) κ acts on Q by h.mat Q=Q a. Then the Levi formula gives precisely

    a = X + Y D W,
    X = Qc g.mat L (D^{-1})* Lc κ.mat Q,
    Y = Qc g.mat Q,
    W = Qc κ.mat Q.

Here * is conjugate transpose. This is the source's final frame determinant at lines 193–194, not an arbitrary GL_p estimate. Normalize BEFORE estimating. The Schur complement identity over the commutative adele ring is

    det [[ X, Y ], [ -W, D^{-1} ]] = det(D^{-1}) det(a).

Proof: left multiply the block matrix by the upper unitriangular matrix [[I,-YD],[0,I]]. It becomes [[X+YDW,0],[-W,D^{-1}]], so determinants agree. The block matrix is invertible because both diagonal blocks after elimination are invertible. This identity is valid also for p=0 (empty determinant 1). The sign -W matters.

Every entry of the left block matrix belongs to a fixed compact set independently of g∈K, x∈N^p and the chosen κ: D^{-1} has norm ≤1 at every archimedean place and is 1 at finite places; all other factors range in fixed compact sets or are fixed coordinates. No bound on D itself is needed. Let H be the continuous block-matrix image of K × K_max × C_inv, using the same inverse matrix for both occurrences, where C_inv is the compact closed archimedean unit-ball times the finite integral matrix product from line 179. Determinants of H lie in a compact subset of A_E. For those which are ideles their normalized idele absolute values have a uniform finite upper bound C≥1: compactness in the restricted product puts every element in one stage integral outside a fixed finite set of finite places (the stages are open and directed, so take a finite subcover). At the remaining finitely many places, including infinity, continuity of the local normalized absolute value gives uniform upper bounds. Outside this set the factors are ≤1. Their product is bounded. This elementary bound is the upper-bound part of the compact threshold argument in lines 184–189; it does NOT assert continuity of inversion or compactness of all invertible members, and needs no lower bound on the block determinant. Hence

    |det(a)|_A / |det(D)|_A ≤ C.

For the native ω=splitWeil, let E_Q=P.lagrangian.zeroTerm T. The original norm_zeroTerm_parabolic_mul (150–156) and exact definition normalisedTorus (116–122) yield

    |E_Q ω(g,1) A_x f|
      = (|det(a)|_A / |det(D)|_A)^{M/2} |E_Q ω(κ^{-1},1) f|
      ≤ C^{M/2} ||E_Q|| C_K ||f||.

Here A_x=normalisedTorus T P x; its scalar equals |det(D)|_A^{-M/2}, since the CM modulus gives |det(D)|_A=2^{2 numInfPlaces(E) sum_i x_i}. The inverse of a maximal compact member is in the same compact; C_K is exactly a uniform native Weil operator bound on K_max×K_max, as invoked via pairThetaKer.exists_norm_le_of_isCompact at lines 190–191 (second component 1). Retain the fixed continuous functional E_Q and that representation/datum-norm premise. In particular, do NOT replace C_K by 1 just because the Weil action is unitary in some other Hilbert model. This proves the actual same-profile compact estimate with R=C^{M/2}||E_Q||C_K (or any larger nonnegative constant), uniformly in all x,g,f, conditional only on the native Iwasawa, frame/parabolic action, compactness and representation suppliers.

At SiegelSets 182–184 use the same g_L and t(L) from RUN144. The existing parabolic and rational covariance identities then give ||E_L A_x||≤R 2^{-f M sum_i t(L)_i}. Substitute this single R into RUN144's geometric series for C_E. The same uniform estimate feeds cusp domination; at x=0 it feeds SharpData 181–186. It does not supply the independent theta majorant C_N at SharpData 188–190. No strict range is needed for this compact estimate itself; M>2p remains mandatory in the shell sum.

## Adaptive route and boundaries

First considered simply bounding a on K. Rejected because the Iwasawa element includes the unbounded D; a can grow already when g=κ=1. Considered using the general x,u matching constraint. Recomputed after reading the actual caller: u=x, so no mixed-profile matrix identity is needed for this human proof. Next considered separately bounding each factor of X+YDW; rejected because D grows. Schur complement moves the entire normalization into one compact determinant, removing this obstruction. After that success the remaining bound is a compact local product, not an inverse estimate or spectral bound. The operator and datum norm premises are shared by both the identity torus and uniform cusp uses; propagate once to RUN144, retain the separate C_N supplier. The general native theorem remains unchanged, and no dependency is retired, no new overlay, no cold replay. This is local source-matched navigation, not a proof of general O(N) search.

OPEN primitives still include the source compact parabolic normal form, Iwasawa and frame-action facts, continuity/boundedness of the native operator representation, separate theta majorant (including Space.lintegral_encard_ne_top), final Siegel–Weil equality/Hecke maximum principle. The compact determinant algebra and its elementary upper bound are now given, but not an independent proof of all these inputs. Retain original norm/CM/WeilData and proper model hypotheses. Do not extrapolate the same-profile argument to the general mismatched-profile statement.

## Exact evidence and test

Direct pinned source reads: Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8 (116–122, 150–156, 171–194); Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb (149–156, 174–184); Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5 (150–195). Also checked imports and background source files; no additional independent primitive claimed.

Executed in local Python/SymPy exact rational arithmetic, not native Lean (reproduce):
```python
from itertools import product
from sympy import Matrix, diag
from random import Random
r=Random(20261129)
count=nonzero=0
for p in range(1,4):
    for x in product(range(3),repeat=p):
        D=diag(*(2**i for i in x))
        for j in range(4):
            X,Y,W=[Matrix(p,p,[r.randrange(-3,4) for _ in range(p*p)]) for _ in range(3)]
            A=X+Y*D*W
            H=X.row_join(Y).col_join((-W).row_join(D.inv()))
            assert H.det()*D.det()==A.det()
            count+=1; nonzero+=int(A.det()!=0)
X=Y=W=Matrix([[1]])
D=Matrix([[2]])
Hwrong=X.row_join(Y).col_join(W.row_join(D.inv()))
assert Hwrong.det()*D.det()!=(X+Y*D*W).det()
print(count,nonzero)
```
Actual 156/156 exact checks, 154 invertible A; wrong-sign control rejected. These test the exact source block determinant identity only, not adelic compactness, theorem replay or RH.

Actual GitHub RUN132 job list 46292558378 directly read this cycle: pick/run/record all completed success; independent six-root audit preserved, no fresh replay. Directly fetched corrected selection-only receipt 46310078274 (status blob a9b6d389526af4d8659f2767578c148bc246e948, results 53b4688ca4d34dc4f4f3db8858b2d6437b187952, UTC 21:05:32, rc0 7.45s): 794 files and 76149 code lines before/after, zero eligible candidates, all seven restored, verified_net_reduction=false and graph_authenticated=false. This is a successful diagnostic, not successful compression. Do not repeat lexical search or dispatch replay.

RESUME HERE: at the existing independent C_N caller, ZeroTermHeight.lean 126–142, isolate the exact common mixed-term envelope and the rational-point counting integral Space.lintegral_encard_ne_top, preserving the original T.quotMeasure and same P,x,f. HANDOFF TO editor/manager: replace RUN144's compact-bound placeholder by the Schur identity and uniform ratio above in the same C_E argument; no new variant, no removal of open Iwasawa/representation/normal-form or C_N suppliers. Independent human RH reconstruction and verified source reduction remain OPEN.
