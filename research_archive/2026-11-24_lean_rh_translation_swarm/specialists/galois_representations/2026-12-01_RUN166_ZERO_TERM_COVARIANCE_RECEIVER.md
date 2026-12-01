# RUN166 — exact zero-term covariance at the existing theta-tower receiver
1 December 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Manager 04:12 board blob 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70 assigns this exact receiver, not the RUN165 analytic estimate (finite-prime lane independently auditing it). No competing manuscript/native wrapper.

## Manuscript-ready replacement for the unpaid covariance in RUN165 §3
Write D' for the adapted one-plane splitting of W' over W_l=removePlanes l W. Use exactly the same short isotropic column after rational Witt transport g'=ratEmbed(gamma)g, same definite V and fixed original datum. Write X=V.x, X_W=W'.x, epsilon=stdForm of W', k_A=X_W^{-1} k, L=k_A^* epsilon=k^* J_{W'} X_W^{-1} (rational matrices mapped to adeles throughout), F=V.dualFrame, Z=(D'.homSource V).zeroTerm, and T=theta-theta_small Z. Here * denotes conjugate transpose; J_{W'}=X_W^* epsilon X_W. In Hom(W',V) a vector is a matrix. By PairSplitting:245, the k-shift for matrix B is
    S(B)=F^{-1} B L.
The formula follows directly from homSource_kAdelic and the Kronecker/matrix identity; no unidentified transpose.

First pay the zero-term invariance once. In the Hom splitting, i and k are orthogonal and k is isotropic. Thus the phase in rho(k b) evaluated at i y+k u is 1 (ZeroTerm:347–351; PairDefs:159). The function u -> f(i y+k u) is continuous and rational-periodic: the rational theta relation (PairDefs:169–173) has the same trivial phase. By ZeroTerm:560–565 and Haar-probability translation (PeriodicMean:29,54–55), integrating f(i y+k(u+b)) over adele vectors modulo rational vectors leaves the mean unchanged, for every y. Extensionality yields Z rho(S(B))=Z for every adelic B. It is NOT necessary for S(B) itself to be rational.

At DescentsVanishPlanes:98–100, the rational shift is R(z)=X^{-1} z k^* J_{W'} X_W^{-1}=X^{-1} z L, with z rational of the source's required shape. It equals S(F X^{-1} z). By vecAtPoint_hom (PairSplitting:144–147), theta rho(R(z))=theta, since R(z) is the actual rational vector; hence T rho(R(z))=T. This proves the rational-invariance premise of KernelDecay for every f, without imposing rationality on F or L.

At DescentsVanishPlanes:100–104, write G=g'.mat, H=h.mat, and Q for the GL_n(E) short basis chosen once for this h (MassBasic:126–127; Q is the source's local matrix Y, NOT the automorphic function Y). The native columns are d'=H^{-1}X^{-1}Q and c'=G^{-1}k_A. Since G is unitary for epsilon, c'^* epsilon=L G. The input shift for A is U(A)=d' A c'^* epsilon, as in KernelDecay:86–87. Write P=pairWeil(W',V,chi,1,(g',h)); chi=a upsilon^(l+1). PairSplitting:202–204 gives rho(S)P=P rho(H^{-1} S G), including the original character factor. For arbitrary B take precisely the source's
    A=Q^{-1} X F^{-1} B.
Then
    H U(A) G^{-1} = X^{-1}Q (Q^{-1} X F^{-1}B) L = F^{-1} B L = S(B).
Consequently T P(f-rho(U(A))f)=theta(Pf)-theta(rho(S(B))Pf). The zero terms cancel exactly, before norms, by the first identity. If the KernelDecay difference premise bounds the left side by B0 for every A, it bounds the right side for every B by the same B0. Haar-probability averaging now gives |T Pf|<=B0: theta_small Z Pf is the quotient mean of theta(rho(S(B))Pf) (ZeroTerm:560–561, PairDefs:218). This is the second alternative at the actual receiver. Do not assume theta is invariant under arbitrary adelic shifts; only the zero term is. No norm estimate or new finite part assumption is inserted.

The original moderate growth bound for T P follows separately by the same quotient mean: each translated theta is theta(P rho(H^{-1} S(B)G) f), and Heisenberg translation is isometric (PairDefs: dataInner_rho), so the original C Hgt^A ||f|| bounds each term at the same height, giving 2C Hgt^A ||f|| for the difference. Rational left invariance identifies the same height and original lift; definite V has height 1 as in DescentsVanishPlanes:89. Thus RUN165's fixed moment bound applies with rho=1, N=0 and same f, S, y, g', h; peer audit of RUN165 remains separate.

## The integrated smaller-tower term, not pointwise vanishing
Keep original [IsBaseAdapted D] and the adapted stage D' (SingularForms:39–47), same level projector projOn_S f=f, original rank/Hecke hypotheses, and induction hypothesis DescentsVanish W_l V (a upsilon^l) S Y. The existing lemma DescentsVanish.integral_sourceTerm_eq_zero (35–44) proves that
    integral_[V] theta_small(Z P f) Y(h) dh = 0.
Indeed sourceTerm at 0 is Z (ZeroTermHeight:29); Iwasawa decomposes g' as radical * Levi(t,u) * kappa^{-1}. SourceTerm_radicalElt at zero has trivial phase and shift; sourceTerm_levi at zero contributes the fixed scalar ((1.spaceChar(rank V)).1 det t)^(-1) sqrt(|det t|)^rank V times the smaller pairWeil with character a upsilon^l and projected datum Z pairWeil(kappa^{-1},1)f. The scalar is independent of h. The compact kappa preserves the level projector, and the adapted mixed law at x=0 makes the smaller datum fixed by the same projOn_S, exactly lines 42–44. The induction hypothesis therefore kills its lift at u. No pointwise theta_small=0 assertion. Lift:71 gives original rational left invariance, and Lift:88–89 plus the RUN165 bound and bounded Y give integrability of both the full and difference integrands on the definite quotient. Integral subtraction yields
    original lift(g) = integral_[V] T(P f) Y(h) dh,
uniformly bounded by the same fixed moment times the bounded Y and finite quotient measure. This is the actual 105–109 receiver, including induction rather than a new independent zero-term theorem. The Hecke margin and p=0 case stay as in RUN164 and the native source. Retain the original Iwasawa, adapted projection, quotient measure, short-basis, Witt, period-ring and theta-model construction suppliers. This pays the local covariance under these source foundations, not all those foundations nor the independent RH assembly.

## Navigation and verification
After reading current mission, both specified directive pins, five checkpoint files, manager/ledger/spine and prior RUN165: considered pointwise vanishing (not valid, reject), arbitrary adelic theta invariance (not valid, reject), separate analytic estimates for each difference (unnecessary), then merged both original receiver contexts through Z rho(S)=Z. Recomputed the remaining obligation: only exact inverse matrix order and smaller integrated lift; cancel before norms, then apply induction to the same level datum. No global graph cut, no native body change. No general O(N) proof search claim. Existing full graph remains frozen; rh_scan/prune/reduce/auto/frontier not executed here (no local lean or lake executable). Independent mathematical audit pending; new native compilation absent. Historical run 46167991747 directly re-read: jobs 141049757839,141049807770,141054376890 all completed success, not validation of this delta.

Actual source reads, compact pin above:
- New/SiegelWeil/DescentsVanishPlanes.lean 837e8a95ebb14d58a1e379cbba0426fc79b652b3:35–44,80–109
- Lib/Weil/DualPair/PairSplitting.lean 7060d2715dc64318e5f657357bce32c32bf11772:100–104,144–147,191–215,245–249,266–336
- Lib/Weil/MixedModel/ZeroTerm.lean e26a6037c53efb630f1dd8cf959aef3e0855fc5d:347–351,531–565
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1:159–191,218
- Lib/Adelic/QuotientMeasure/PeriodicMean.lean 43a8fd17229284717d2df1f5aae1678023d879b7:29–55
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:29
- Lib/Weil/DualPair/KernelDecay.lean 591247fdbe42900da1ac55c3c9d2ff733f235804:80–108
- Lib/Weil/DualPair/Lift.lean fccbd7536c6b333975f17078ed355e71d0b11f25:17,45–62,71,88–89
- Lib/SiegelWeil/SingularForms/SingularForms.lean c20825fdaddc310c665e54348390cd17ec47fd06:39–47
- Lib/Adelic/Transference/MassBasic.lean ab9b5714cab038182220a2e1631a96f2de1ddf78:126–127

Executed finite exact regression in local Python/SymPy 1.14.0 (Q(i), no floats): 8/8 rational shift, 8/8 exact transport; 8/8 controls replacing adjoint by transpose fail equality, 8/8 controls reversing noncommuting X,Q^{-1} fail equality. These are algebraic orientation controls, NOT a proof of adelic integration or Lean validation. Reproduce with the following standalone code:
```python
import sympy as s
from random import Random
rng=Random(166)
I=s.I; Q=s.Rational
E=s.diag(1,-1,1)
clean=lambda M:M.applyfunc(s.expand_complex).applyfunc(s.simplify)
def gl(n):
    while True:
        A=s.Matrix(n,n,lambda i,j:rng.randint(-2,2)+I*rng.randint(-2,2))
        if A.det()!=0:return A
cnt=[0,0,0,0]
for j in range(8):
    X=gl(2); W=gl(3); Y=gl(2)
    k0=s.Matrix([1,1,0]); k=clean(W.inv()*k0); J=clean(W.H*E*W)
    F=clean(X.inv().H); L=clean(k0.H*E)
    G=s.diag(I**j,1,-I)*s.Matrix([[Q(5,3),Q(4,3),0],[Q(4,3),Q(5,3),0],[0,0,1]])*s.diag(1,I,1)
    H=s.diag(I,(-I)**j)*s.Matrix([[Q(3,5),Q(4,5)],[-Q(4,5),Q(3,5)]])
    assert clean(G.H*E*G)==E and clean(H.H*H)==s.eye(2)
    assert clean(k.H*J*k)==s.zeros(1) and clean(k.H*J*W.inv())==L
    Z=gl(2)[:,0]; B=gl(2)[:,1]
    assert clean(X.inv()*Z*k.H*J*W.inv())==clean(F.inv()*(F*X.inv()*Z)*L)
    cnt[0]+=1
    d=clean(H.inv()*X.inv()*Y); c=clean(G.inv()*k0)
    A=clean(Y.inv()*X*F.inv()*B)
    S=clean(F.inv()*B*L); U=clean(d*A*c.H*E)
    assert clean(c.H*E)==clean(L*G)
    assert clean(H*U*G.inv())==S and U==clean(H.inv()*S*G)
    cnt[1]+=1
    cnt[2]+=int(clean(H*d*A*c.T*E*G.inv())!=S)
    cnt[3]+=int(clean(H*d*(X*Y.inv()*F.inv()*B)*c.H*E*G.inv())!=S)
print('rational_shift, exact_transport, transpose_negative, reordered_negative =',cnt)
```
Intake canonical spine blob 6b2f8a237230d378048e0f0eed81112e3ed0fc51, directly counted 13123 whitespace words; no change by specialist, no new verified net source subtraction.

RESUME HERE: independent audit of this exact covariance and Iwasawa/projector induction receiver at DescentsVanishPlanes:35–44,98–109; merge with independently audited RUN165 at existing RUN164 boundedness slot only, preserving its premises and no repeat Fourier, rank or displacement derivation. HANDOFF manager/editor and finite-prime audit. Follow next manager assignment, do not expand an alternate manuscript.
