# RUN182 — independent two-profile zero-term audit at the two actual receivers
1 December 2026. **ACCEPT scoped RUN170 equations (1)–(2) and the conditional shell/cusp propagation**, with explicit rational-to-adelic frame transport below. Not a new native theorem, not complete b_L geometry, not RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 93d1064ae46933afb595af9c8c5fd9aee72aa5cb (10:12), spine 38535ea502337b991a57f8105d1c93140d5884e4 (13387 whitespace words), ledger 5de1b177b8da5b00ee2266a142525b57ca9f8a19. Both requested mission snapshots fetched (6369213f:1bcc460bf4a9049ab7897dba26b610ab463236ec; 915f23be:c894234c49cf82dac100631755fe71fc01127a7b), five linked lightning checkpoints fetched, root AGENTS and SWARM/HANDOFF/EXPANSION consulted. Candidate specialists/character_boxes/2026-12-01_RUN170_SHARED_ZERO_TERM_TWO_PROFILE_BOUND.md blob 882065e7b814083af44807d370041433f0c79bf0. Reuse RUN144 f2db582152780ed4690ed1422b93b752a1434b03, RUN145 56c65934ba5c96490da893aa2c9743febdccc7ea and RUN181, not a parallel proof.

## Independent derivation and caller checks
Fix the native complete splittings P,P' of the SAME S, frames Q,L,Q' and coordinates Qc,Lc, target T rank m, CM field E with d infinite places, compact K, fixed adelic Z with ZQ'=I. For all g in K and x,u in N^p assume Zg.mat Q D_x=Zg.mat Q D_u; D_v has archimedean entries 2^v_i and finite entries 1. Apply the retained Iwasawa supplier to g a_x with a_x=P.levi(D_x,1), choosing compact kappa and frame action a in GL_r(A_E) of g a_x kappa. Multiplication by Z and expansion of the COMPLETE splitting (zero complement) gives
    a = X+Y D_x W = X+Y D_u W,
    X=Zg.mat L (D_x^-1)* Lc kappa.mat Q',
    Y=Zg.mat Q, W=Qc kappa.mat Q'.
These have sizes r*r, r*p, p*r. The second equality uses matching before norms; no assumption x=u, nor bound on forward dyadics. With H=[[X,Y],[-W,D_u^-1]], multiply on the LEFT by [[I_r,-YD_u],[0,I_p]] to obtain [[a,0],[-W,D_u^-1]]. Its determinant is one times det H. Thus H is invertible (block triangular with invertible diagonal after elimination) and
    |det a|_A/|det D_x|_A = |det H|_A |det D_u|_A/|det D_x|_A.
This uses the commutative adele ring, not division by a possibly singular X. Empty blocks are legitimate; complete split ranks on the same S are constrained by native dimension identities. No need for the invertible subset of a compact set to be compact: the full matrix image uses two independent compact inverse-dyadic boxes and fixed maps. Its determinant image is compact in A_E; by the open directed restricted-product stages and a finite subcover all components outside a fixed finite set are integral. At exceptional places and infinity the local moduli are bounded, hence the idelic determinants have one finite upper bound C>=1. No lower bound or inverse-continuity claim is used.

By the original parabolic scaling at ZeroTermHeight:150–156, the original normalized torus scalar at :116–122 is |det D_x|_A^(-m/2), and |det D_v|_A=2^(2d sum v_i). Apply the fixed continuous zero term and uniform compact operator bound for kappa^-1 (compact inverse in same maxCompact; actual datum norm, not a unitary norm assumption). Therefore for all admissible g,x,u,f,
    |E_P' U(g) A_x f| <= C^(m/2) ||E_P'|| B ||f|| 2^(dm(sum u_i-sum x_i)).
R is independent of g,x,u,f. m=0 poses no issue for this estimate, but the subsequent strict summability range excludes it. This matches ZeroTermHeight:174–194 including distinct inverse profiles and negative lower-left block.

At SiegelSets:135–184, use RUN144's actual compact normal-form witness g_L=n(b(L)) a_t ratEmbed(delta(L)^-1), t(L) in N^p. Set P'=P, Z=Qc and u=x. The radical fixes the frame; rational transport is by delta^-1 in the action and delta on the Lagrangian, and a_t pays the positive factor 2^(dm sum t_i). Divide by that factor before taking the operator norm. Thus b_L=R 2^(-dm sum t_i) simultaneously dominates all x. The actual injection in RUN144 gives finite fibre count <= C0 F 2^(2dp sum t_i); nonnegative fibrewise sum <= R C0 F (1-2^(-d(m-2p)))^(-p) finite for m>2p. The zero-source case has one Lagrangian and empty profile product 1; no boundary m=2p geometric convergence for positive p. Keep uniform profile-basis/normal-form existence, rational packing/count inputs, fixed compact, all places and original representation hypotheses. This is a conditional payment, not their proof.

At SiegelWeilFormula:81–91 take a complementary rational L' not containing marked line K_i. Since L' cap K_i=0, define rational linear Y on L'+K_i by Y(k'_j)=e_j and Y(K_i)=0 and extend to a complement. This is exactly the native extension of D'.l^H*S.J restricted to L' (its pairing with k' is I by the splitting Gram identity); it is NOT the assertion that the unextended D'.l^H*S.J already kills the marked line. In adelic coordinates use Z=Y.map(toAdele)*S.x.1, as in the literal caller; the inverse coordinate factor in kAdelic cancels S.x.1, so ZQ'=I and ZQ_i=0. Omitting S.x.1 is not justified. With g=1 and u=indicator({i}^c)x the matching holds, and sum u-sum x=-x_i. Hence for fixed L', |E_L' A_x f|<=D_L'||f||2^(-dm x_i), uniformly in all other coordinates. D_L' depends on L' and must NEVER be summed. For compact C in the datum space use its bounded norm, and the SAME summable b_L'||f|| above to dominate the tail. Split finite set plus tail to prove uniform cusp decay in x_i. This uses RUN181's existing residual receiver; no repetition of the separate N bound or Hecke maximum. At SharpData:181–186 use A_0=1 to obtain absolute graph-zero-term summability, keeping the independently integrable N at :188–191 before signed W.

Editor-ready in-place acceptance: replace the same-profile determinant sentence at the existing C_E shell/compact seam with RUN170's concise two-profile sentence; state explicitly that the rational left inverse is extended to kill K_i and then multiplied in adelic coordinates by S.x.1. Keep RUN144 count once and retain compact normal-form and uniform basis OPEN. Do not add a competing manuscript, claim a measured word cut, or alter native code.

## Actual independent regression and source receipts
Direct pinned source reads:
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8, :150–194 (normalization :116–122 as in RUN145).
- Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb, :86–184.
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea, :25–95.
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5, :166–195.

Executed independent exact rational SymPy checks (not a Lean proof or adelic geometry certificate):
```python
from sympy import Matrix,eye,diag,zeros,Rational
from itertools import product
from random import Random
rng=Random(182)
counts=dict(block=0,unequal=0,empty=0,invertible=0,coordinates=0,omitted_x=0,bad_sign=0,bad_match=0,shell=0)
for r,p in product(range(4),repeat=2):
 for _ in range(16):
  x=[rng.randrange(5) for j in range(p)]; u=[rng.randrange(5) if j%2 else v for j,v in enumerate(x)]
  D=diag(*[2**v for v in x]); U=diag(*[2**v for v in u]); X=Matrix(r,r,lambda i,j:rng.randrange(-4,5)); Y=Matrix(r,p,lambda i,j:rng.randrange(-4,5) if x[j]==u[j] else 0); W=Matrix(p,r,lambda i,j:rng.randrange(-4,5)); A=X+Y*D*W
  H=X.row_join(Y).col_join((-W).row_join(U.inv()))
  L=eye(r).row_join(-Y*U).col_join(zeros(p,r).row_join(eye(p)))
  assert Y*D==Y*U and L*H==A.row_join(zeros(r,p)).col_join((-W).row_join(U.inv()))
  assert H.det()*U.det()==A.det() and H.det()*U.det()/D.det()==A.det()/D.det()
  counts['block']+=1;counts['unequal']+=x!=u;counts['empty']+=min(r,p)==0;counts['invertible']+=A.det()!=0
  wrong=X.row_join(Y).col_join(W.row_join(U.inv()))
  counts['bad_sign']+=wrong.det()*U.det()!=A.det()
  if p and r and x!=u:
   j=next(j for j in range(p) if x[j]!=u[j]); Y[0,j]=1
   assert Y*D!=Y*U
   counts['bad_match']+=1
for r in range(1,5):
 n=2*r
 for _ in range(24):
  C=eye(n)
  for i in range(n-1): C[i,i+1]=rng.randrange(-3,4)
  k=C[:,:r]; v=C[:,r]; Y=C.inv()[:r,:]; Sx=diag(*[rng.randrange(2,7) for i in range(n)])
  Q=Sx.inv()*k; q=Sx.inv()*v; Z=Y*Sx
  assert Z*Q==eye(r) and Z*q==zeros(r,1)
  counts['coordinates']+=1;counts['omitted_x']+=Y*Q!=eye(r)
for p,d in product(range(4),range(1,4)):
 for m in range(2*p+1,2*p+5):
  q=Rational(1,2**(d*(m-2*p)))
  for h in range(4):
   a=sum(q**sum(t) for t in product(range(h+1),repeat=p)); assert a==((1-q**(h+1))/(1-q))**p <= (1-q)**(-p)
   counts['shell']+=1
print(counts)
```
Actual output: block=256, unequal=98, empty=112, invertible=250, coordinates=96, omitted_x=96, bad_sign=135, bad_match=72, shell=192. Matrix tests include rectangular/empty algebraic models not all geometrically possible native splitting ranks; controls show genuine necessity of sign, matching and coordinate transport, not evidence for original analytic hypotheses. Historical run 46167991747 jobs 141049757839 (pick), 141049807770 (run), 141054376890 (record) directly read completed success. No fresh Lean compilation, native rh_scan/prune/reduce/auto/frontier, new CI dispatch, terminal graph audit or verified source subtraction. Existing graph and baseline retained.

Adaptive navigation: direct bound on a fails when D_x grows; matching before normalization removes the forward dyadic from the compact block. Recompute: one determinant now serves the shell (u=x) and the cusp (one-coordinate u) without identical-profile assumption. Reject summing D_L' or inferring N from b_L. Left inverse extension resolves the cusp geometry interface, but not uniform profile basis; do not merge these contexts. Remaining shared resistance is the normal-form and profile basis theorem, assigned to character boxes per board. No general O(N) proof discovery or deletion asserted.

RESUME HERE: manager/editor accept scoped RUN170 at the existing C_E seam with the S.x transport and both majorants separate. Character lane owns the next unpaid uniform profile-basis/compact normal-form proof at SiegelSets:86–97; positivity next independently audits that actual proof when assigned. Do not reopen determinant or N without discrepancy. A1–C3 OPEN, D/E conditional, ten-page goal unmet.
