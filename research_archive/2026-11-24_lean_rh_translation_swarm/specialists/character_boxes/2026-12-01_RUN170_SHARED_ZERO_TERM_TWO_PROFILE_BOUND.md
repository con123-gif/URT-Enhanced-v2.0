# RUN170 — one compact determinant serves both all-x summability and cusp decay
1 December 2026. PARTIAL human derivation at the existing native receivers; no native overlay, no new RH theorem. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Intake manager 09:12 board 5271e39418ba88e058cea942ba7ead42fd2afbe7, spine 4fa82ef615bfd42793719b54b4f68c21cc723a96, ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073, mission d659bda372380d2f4ce11ced0abb469a0bff9e64; both requested directive revisions and five lightning checkpoints fetched, SWARM/HANDOFF/EXPANSION and root AGENTS read. Board assigns the separate b_L bound; do not repeat N, strict Hecke, or residual assembly. Reuse positivity RUN144 f2db582152780ed4690ed1422b93b752a1434b03 and RUN145 56c65934ba5c96490da893aa2c9743febdccc7ea, and RUN169 joined W 9c78c045b16ecf145cb0d3fa902d82966fbbff1e. RUN145 explicitly stops at the same-profile case, whereas the W cusp receiver requires two profiles. The following pays that additional determinant step while keeping the same-profile shell proof once.

## Exact compact estimate, ZeroTermHeight:174–194
Fix complete splittings P,P' of the SAME native S with p,r frame columns, target T of rank m, original native datum norm/WeilData/CM hypotheses, compact K in G(S), and fixed adelic Z with Z Q'=I_r, where Q'=P'.kAdelic. Put Q=P.kAdelic, L=P.lAdelic, Qc=P.kCoord, Lc=P.lCoord, D_x=dyadicDiag(x) for x∈N^p (infinity 2^x_i, finite 1), c_x=2^(dm sum x_i) where d=numInfPlaces E>0, U(g)=splitWeil S T(g,1), A_x=c_x^(-1)U(P.levi(D_x,1)). Assume g∈K and Z g.mat Q D_x=Z g.mat Q D_u with u∈N^p. This is the actual matching hypothesis, not x=u and not a bound on D_x.

Apply the retained Iwasawa supplier for P' to g P.levi(D_x,1); choose κ in native maximal compact so (g P.levi(D_x,1) κ).mat Q'=Q'a with a∈GL_r(A_E). Since P is complete, its Levi action is L(D_x^(-1))*Lc+Q D_x Qc (star denotes adjoint). Multiply the frame identity by Z on the left and use the matching equality BEFORE taking norms:
    a=X+Y D_x W=X+Y D_u W,
    X=Z g.mat L (D_x^(-1))* Lc κ.mat Q',
    Y=Z g.mat Q, W=Qc κ.mat Q'.
The dimensions are X:r×r, Y:r×p, W:p×r. Define H=[[X,Y],[-W,D_u^(-1)]]. Exact upper block unitriangular row elimination by [[I_r,-Y D_u],[0,I_p]] gives [[a,0],[-W,D_u^(-1)]]. Consequently
    det H = det a / det D_u,
    |det a|_A / |det D_x|_A = |det H|_A |det D_u|_A / |det D_x|_A.  (1)
No invertibility of X, Y or W, no lower bound on det H and no archimedean-only approximation. Both empty block dimensions are allowed (det empty=1).

All entries of H are in one compact adelic matrix image of K×K_max×C_inv×C_inv, where C_inv is the fixed matrix product of closed unit archimedean balls and finite integral adeles. D_x^(-1) and D_u^(-1) occur in different blocks. Determinants form a compact set of adeles; its ideles have uniformly bounded normalized absolute value C≥1: choose one restricted-product stage by finite subcover, bound each local modulus at its finitely many exceptional places and infinity by compactness, all other factors ≤1. H is invertible by the elimination identity; there is no need to assert that the invertible subset is compact or that inversion is bounded. By CM normalization |det D_v|_A=2^(2d sum v_i). The original parabolic scaling and compact native Weil operator bound B for κ^(-1) give
    |E_{P'} U(g) A_x f|
    = (|det a|_A / |det D_x|_A)^(m/2) |E_{P'} U(κ^(-1)) f|
    ≤ R ||f|| 2^(dm(sum u_i−sum x_i)),  R=C^(m/2)||E_{P'}|| B.   (2)
Choose any larger nonnegative R. R is fixed before g,x,u,f; E_{P'} is the original continuous linear zero term. B is the original representation's uniform compact operator bound in the ACTUAL datum norm, not assumed to be 1. No strict range needed for (2) itself. The native Iwasawa/parabolic/Weil norm/compactness suppliers remain exact premises. This is a proof of the two-profile determinant step in the existing theorem, not a new route.

## Propagate once into both actual callers
SiegelSets:135–184: use RUN144 normal form and Hermitian count, with its compact K and fixed profile t(L), fixed nonnegative C_0,F. In (2) put P'=P,Z=Qc,u=x, and g=g_L=n(b(L)) a_t ratEmbed(delta(L)^(-1))∈K. Its radical fixes Q. Rational transport and parabolic scaling give ||E_L A_x||≤R 2^(-dm sum t_i(L)) (take op norm after the all-f bound). Set b_L to that explicit right side, not to an x-dependent norm. By the same fibre injection/count of RUN144, #t^(-1)(v)≤C_0 F 2^(2dp sum v_i). Group nonnegative terms:
    sum_L b_L ≤ R C_0 F (1−2^(−d(m−2p)))^(−p) <∞.
Thus one summable b_L works for EVERY x,L, strict m>2p; A_0=1 also supplies the first absolute Fubini bound at SharpData:181–186. For p=0 the empty profile product is 1 and the zero source has a single Lagrangian, A_x=1. The compact normal-form existence and rational packing/count prerequisites remain, not an extra assumption of summability. Keep separate N and the second absolute Fubini bound at :188–191.

SiegelWeilFormula:81–91: for complementary L' not containing marked line K_i, choose rational frame k' and left inverse of its frame extended to vanish on K_i; possible since L'∩K_i=0. Convert it to Z using the original S.x.1 as in the actual source, then g=1, u=x with coordinate i zero. Matching holds because Z Q_i=0 and other coordinates agree. Now (2) gives D_{L'}||f|| 2^(−dm x_i). D_{L'} can depend on L' and is NOT summed. Dominate each term by the SAME b_{L'}||f|| already proved and use finite set plus tail (RUN169); for compact C use sup_C||f||. This pays both previously separate uses of the determinant estimate without another convergence theorem, with all other x_j free. No inference from b_L to N.

Manuscript-ready delta at existing shell/compact determinant sentence only: “In the compact frame bound, matching ZgQD_x=ZgQD_u gives a=X+YD_uW, so det[[X,Y],[-W,D_u⁻¹]]=det(a)/det(D_u); all blocks use only compact factors and inverse dyadics. Parabolic normalization yields R‖f‖2^(dm(Σu−Σx)). The same-profile case u=x gives the shell envelope; a left inverse killing the omitted line allows u_i=0 and gives individual cusp decay dominated by that envelope.” Reuse RUN144 count, RUN145 compact bound, RUN169 cusp join; no second manuscript and no claim of literal net subtraction. Independent audit requested.

Adaptive route: initially considered just same-profile specialization (already proved; leaves actual cusp use unpaid), then bounding a directly (unbounded D_x even at identity), then separate profile estimates (would lose decay). Matching plus Schur elimination moves both normalizations into the same compact block. After that success resistance reduces to retained compact-frame geometry and representation suppliers, shared by shell/cusp rather than two proofs. Reject summing D_L or deriving N, and retain nontrivial matching. No actual native dependency retirement or claim of O(N) general proof search.

## Evidence and reproducible finite check
Direct pinned source reads:
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:116–122,150–194 (general block at 185–194).
- Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb:86–97,135–184 (actual x,x caller at 184).
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea:25–40,81–91.
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5:166–195.

Executed local Python/SymPy exact rational regression:
```python
from sympy import Matrix,eye,diag,zeros
from random import Random
from itertools import product
rng=Random(20261201)
count=unequal=nonzero=zero_dim=0
for r,p in product(range(4),repeat=2):
 for _ in range(12):
  x=[rng.randrange(4) for i in range(p)]; u=[v if rng.randrange(2) else rng.randrange(4) for v in x]
  D=diag(*[2**v for v in x]); U=diag(*[2**v for v in u]); Y=Matrix(r,p,lambda i,j: rng.randrange(-3,4) if x[j]==u[j] else 0); W=Matrix(p,r,lambda i,j:rng.randrange(-3,4)); X=Matrix(r,r,lambda i,j:rng.randrange(-3,4)); A=X+Y*D*W
  assert Y*D==Y*U
  H=X.row_join(Y).col_join((-W).row_join(U.inv()))
  assert H.det()*U.det()==A.det()
  assert H.det()*U.det()/D.det()==A.det()/D.det()
  count+=1; unequal+=x!=u; nonzero+=A.det()!=0; zero_dim+=min(r,p)==0
X=Y=W=Matrix([[1]]); D=Matrix([[4]]); U=Matrix([[2]])
assert X+Y*D*W != X+Y*U*W
assert X.row_join(Y).col_join(W.row_join(D.inv())).det()*D.det() != (X+Y*D*W).det()
from fractions import Fraction
shell=0
for p,d in product(range(4),range(1,4)):
 for m in range(2*p+1,2*p+5):
  q=Fraction(1,2**(d*(m-2*p)))
  assert 0<q<1
  for h in range(4):
   v=sum((q**sum(t) for t in product(range(h+1),repeat=p)),Fraction(0))
   assert v==((1-q**(h+1))/(1-q))**p <= (1-q)**(-p)
   shell+=1
print(dict(block=count,unequal=unequal,nonzero=nonzero,zero_dim=zero_dim,negative_controls=2,shell=shell))
```
Actual output: block=192, unequal=87, nonzero=182, zero_dim=84, negative_controls=2, shell=192. These are algebraic checks only (not compactness, original native proof, or RH). Historical RUN109 persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0 928.49s directly read; actual jobs 141049757839,141049807770,141054376890 completed success. No fresh Lean build, rh_scan/prune/reduce/auto/frontier execution, new kernel PASS, graph retirement or CI dispatch. Preserve existing baseline and all open prerequisites; A1–C3 OPEN, D/E conditional, ten-page goal unmet.

RESUME HERE: independent audit of (1)–(2) at the actual two-profile cusp caller (including left inverse and S.x coordinate transport); then the next unpaid b_L geometric supplier is compact parabolic normal form SiegelSets:86–97, specifically the uniform profile basis input, if still assigned by manager. Do not duplicate N lane or re-prove RUN144 count. Editor owns insertion and actual word accounting.
