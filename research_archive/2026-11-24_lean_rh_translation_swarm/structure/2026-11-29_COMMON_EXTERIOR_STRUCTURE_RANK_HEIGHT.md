# Common exterior-power structure: rank, height and divisibility

29 November 2026. Human derivation, source-matched conditional bridge, and executed finite matrix regressions. Not an unconditional RH proof, new native acceptance, or claim of novelty for the classical identities. User's structural-unification hypothesis guides selection; URT is navigation only. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for upstream work. Classical tools: Cauchy–Binet, Sylvester determinant identity, exterior powers, Gram determinants, Jacobi differentiation and trace duality. Compact upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Preserve RUN109/RUN119, shared rank job, all schedules and original obligations. No canonical edit or competing native dispatch.

## 1. One actual family; one exterior-power polynomial

Use pinned New/Endgame/ShortAndEnough.lean (b99eea0689be372d84362c58272b705e104b6a3a, lines 118–178): D.projectedPoincare, D.IndexLe, D.short_forms, D.enough_forms. Fix one admissible D, its q>0 and short spanning S, select a finite spanning subset of S and actual translate indices. Label the actual rows y_i=q projectedPoincare(s_i)(phi_i), i=1,...,m. This is not a synthetic replacement family. Let W=D.rows, d=dim W, X their d-by-m coordinate matrix in one fixed orthonormal row basis. For any actual lift Theta_theta, injective on W as required at the native caller, put G_theta=Theta_theta^*Theta_theta in that basis. It is positive definite. Define the polynomial in independently labeled variables
    P_theta(t)=det(I_d+X diag(t) X^* G_theta).
Sylvester and principal-minor expansion give exactly
    P_theta(t)=sum_{I subset [m], |I|<=d} (prod_{i in I} t_i) det(X_I^* G_theta X_I).
For I empty the coefficient is 1. The coefficient is the squared exterior norm of wedge_{i in I} Theta_theta y_i. In particular it is nonnegative at the identity complex embedding and nonzero precisely when the selected y_i are independent. All twists have the same support because their lift maps are injective. Grouping variables by translate makes the maximum total degree supported on a subset of translates the rank of their joint span, and prefix and tail selection is selection of a nonzero exterior coefficient with the original group-cost and tail-cost rules. No guarantee that a cost per translate becomes an additive cost per vector.

For |I|=d,
    [t_I]P_theta = det(G_theta) |det X_I|^2.
Consequently the entire degree-d homogeneous polynomial is det(G_theta) times a polynomial independent of theta. For every nonzero full-rank coefficient its ratio across twists is the same scalar det(G_theta)/det(G_1), the native squared-volume ratio. This is exact cancellation before any norms. It agrees with the native OneDeterminant/LongForms argument; it does not presume that such a full basis can be chosen among the short rows. If their rank is N<d, use the same crude-row completion as the original C and charge its cost; the polynomial identity alone cannot remove it. Lower-degree ratios need not agree: G_1=diag(2,1/2), G_2=diag(1/2,2) have equal determinant but their e1 compressed Gram ratio is 4. No restricted-volume breakthrough asserted.

## 2. The same coefficient carries the paired arithmetic constraints

Pinned New/Heights/OneDeterminant.lean (329f004f845b9e2becc896419c8594e82dfef0a6, one_determinant) and New/Endgame/LongForms.lean (9eff36cf003ac398fbd24361e80e95a03d0b0e05, heightLe_volume_rows, integral_forms_long) use the SAME selected family, completing it by the original crude rows. At each local embedding j=complexToCp and j'=j comp conjugation, take the actual two recombinations U_l,U_r from IndexLe at that common twist. If C=X_I^*G_theta X_I is its Gram coefficient matrix (with completion when required), the paired integral matrix is, in row-recombination orientation, conjugate(U_l) C U_r^T. Its determinant is
    conjugate(det U_l) det C det U_r.
Thus integrality of every paired entry implies
    |j(det C)| |j'(det U_l)| |j(det U_r)| <= 1.
This is the exact native orientation; no assumption that j commutes with complex conjugation. The determinant lower bounds on both matrices are supplied by actual IndexLe and the crude-row scalar. At infinity use the actual all-conjugate Gram bound, NOT positivity of arbitrary field-automorphism images. The product formula then couples the signed relative heights on one completed exterior line as in the original C. Thus rank, geometric squared size and local index act on the same alternating tensor. No local estimate on a sum of squared minors is inferred: sums may cancel at nonarchimedean places. No arbitrary choice of a different minor for each place is substituted for the global short family. This is a common structural language, not a derivation of the arithmetic estimates.

## 3. Concrete new bridge: determinant target without computing a range projector

Prior structural DET criterion 3906578916f587cccba9bd933d24b0e4de60b5d6 requires M=mean of orthogonal projectors onto actual ramified filling-map ranges. It left obtaining those projectors from the native amplitude matrix as an open problem. Reuse earlier e652114c9ad404800caa51918edffb6bd5b0857f, which proves the conditional trace-norm bridge
    ||M-T_W||_1 <= 6 e v,   e=b^-4,
where T_W=mean rho(s) (RP)(RP)^* rho(s)^* on the good row space, P is the actual normalized Poincare map, R the native central good projection, v=column dimension, and M is formed after ramification. This uses the first Gram defect <=e v, bad central trace <=4e v, and ramifying codimension <=e v, all from the actual source. It does NOT require the sharp second moment for this bridge. Retain all these inputs, the native coordinate identifications and positivity of d,v. Pinned New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444; FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76. Earlier 4cc35babae8b96e3c322db07b44d2ee0d248d2a2 gives exact column Fourier blocks F_pi=J_pi^*J_pi for B=RP and T_W. Do not confuse B with an isometric range basis or with budget.

For positive semidefinite A,B on the same d-space and a>0, Jacobi differentiation along A_t=(1-t)A+tB gives
    d/dt log det(I+aA_t)=a tr[(I+aA_t)^-1(B-A)].
Since the inverse is a positive contraction, trace duality bounds the absolute derivative by a||B-A||_1. Integrating proves the global Lipschitz inequality
    |log det(I+aA)-log det(I+aB)| <= a||A-B||_1.
No commutativity, spectral gap or invertibility of A,B needed (the regularization is positive definite). Put a=d/v. The previous bridge yields
    |log det(I+(d/v)M)-log det(I+(d/v)T_W)| <= 6ed.
Let eta=b^-2, b>=1000, so 6e<=eta/24. The single sufficient RAW target is now
    log det(I+(d/v)T_W) >= d(log 2-eta/24).
It implies the preceding DET threshold d(log 2-eta/12) for M, hence all current same-family prefix/total-rank consequences. It requires no explicit ramified projector or inverse of a potentially singular unramified column Gram matrix. It keeps first-moment/ramification premises and all A/C obligations; the raw uniform determinant lower bound remains OPEN. The exact earlier column Fourier formula and Sylvester imply
    log det(I+(d/v)T_W)
      =sum_pi n_pi log det(I+(d/(v*n_pi)) F_pi).
All multiplicity matrices retained. This is an actual new sufficient-target bridge using the raw normalized amplitudes, not a proof of RAW or a claim to beat the existing CLIP route. It is a different metric from the height coefficients in sections 1–2: only rank and span are transported via native maps. A direct arithmetic connection between those metrics is not established.

## 4. Actual experiments and limits

Executed /mnt/data/rh_exterior_structure.py, SHA256 d512eae670a90c50805a60ada1ff77019ae7ec9fc6c14db05730253ec5a13df7. Python, NumPy, SymPy. 408 counted exact matrix-identity assertions (plus internal subset-rank assertions), across 48 small real-integer-coordinate frames with two positive definite metrics each; 1000 numerical PSD logdet Lipschitz checks including noncommuting pairs, largest observed ratio 0.89935157921796; partial-volume negative control passed. These are abstract models, not actual arithmetic D data or native Lean checks. General proofs are the identities and argument above, not the finite tests.

Reproduction:
```python
import itertools as it
import numpy as np
import sympy as s
rng=np.random.default_rng(29112026)
checks=0
for d,m in [(2,3),(3,4),(3,5),(4,5)]:
 for trial in range(12):
  X=s.Matrix(rng.integers(-3,4,(d,m)).tolist())
  U=s.Matrix(rng.integers(-2,3,(d,d)).tolist()); G=s.eye(d)+U.T*U
  V=s.Matrix(rng.integers(-2,3,(d,d)).tolist()); H=s.eye(d)+V.T*V
  t=[int(v) for v in rng.integers(0,5,m)]; T=s.diag(*t)
  for K in (G,H):
   lhs=(s.eye(d)+X*T*X.T*K).det(); rhs=s.Integer(0)
   for n in range(min(d,m)+1):
    for I in it.combinations(range(m),n):
     Y=X[:,list(I)]; c=(Y.T*K*Y).det() if n else 1
     assert (c!=0)==(Y.rank()==n)
     rhs+=c*s.prod(t[i] for i in I)
   assert lhs==rhs;checks+=1
  for I in it.combinations(range(m),d):
   Y=X[:,list(I)]; assert (Y.T*G*Y).det()*H.det()==(Y.T*H*Y).det()*G.det(); checks+=1
  A=s.Matrix(rng.integers(-2,3,(d,d)).tolist());B=s.Matrix(rng.integers(-2,3,(d,d)).tolist())
  assert (A.T*G*B).det()==A.det()*G.det()*B.det();checks+=1
print('exact matrix identity checks',checks)
maxratio=0.
for d in [2,3,5,8,16]:
 for _ in range(200):
  X=rng.normal(size=(d,d));Y=rng.normal(size=(d,d));A=X@X.T/d;B=Y@Y.T/d
  a=float(rng.uniform(.01,4)); L=lambda T:np.linalg.slogdet(np.eye(d)+a*T)[1]
  cost=a*sum(abs(np.linalg.eigvalsh(A-B))); diff=abs(L(A)-L(B))
  assert diff<=cost+1e-10
  maxratio=max(maxratio,diff/cost)
print('logdet Lipschitz checks',1000,'max ratio',maxratio)
G=s.diag(2,s.Rational(1,2));H=s.diag(s.Rational(1,2),2)
assert G.det()==H.det()==1 and G[0,0]/H[0,0]==4
print('negative control passed')
```

RESUME HERE: seek a uniform lower estimate for RAW from actual normalized column Fourier blocks, compare with prior clipped lower certificate before any new native job. If no simpler arithmetic supplier, retain the original moment route. The unification is an exact exterior-power encoding and a conditional bridge, not a new theorem about zeta zeros, a verified declaration cut or a claim that rank and height estimates follow from each other.
