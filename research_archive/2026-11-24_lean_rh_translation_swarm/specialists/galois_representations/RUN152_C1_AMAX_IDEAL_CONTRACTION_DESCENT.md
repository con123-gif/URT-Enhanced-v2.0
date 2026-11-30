# RUN152 — C1 exact ideal contraction and existing de Rham descent

30 November 2026, manager 14:15 cycle. Human source-matched derivation, independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No independent RH proof or native reduction claimed. Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, exact sprint/lightning revisions 1bcc460bf4a9049ab7897dba26b610ab463236ec / c894234c49cf82dac100631755fe71fc01127a7b, all five linked checkpoint files, board 817689d830e10917e9995944b3430552f0201f8f, spine 1a4bf60644a5bc147f91b205e538f98bf6a34e45, ledger f3a7148499e536a1a68358b93503ccfada94f6c8. Follow the board's Galois assignment and RUN151 resume, rather than reopening its polynomial recursion.

Direct pinned reads: Lib/PadicHodge/PeriodRings/AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df, 141–155, 186–210, 260–281, 287–323; ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, theta_surjective (111), frobEnd_tau (113), theta_eq_zero_iff_xi_dvd (159–160), completeness (241–251); BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372, 19–22, 54–83 and subsequent domain instances; BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 115–134. Prior exact notes RUN146 b76c0aa8486a4cb22f595f00a66494fa8f4951b6, RUN148 8f949d71534f06d94b8cc8cfb8f69273bfb774b5, RUN149 65f30437328393aa5c81dd1bb89c670b850747f3, RUN151 39144d1b35b057becffed6ad6c34d741e012fe1e. This is a source-level caller trace at the assigned C1 interface; independent terminal reachability of every auxiliary declaration is not asserted.

## 1. The exact filtration contraction

Let S=Ainf, A=Amax, B=A[1/p], I=(p,xi) in S and i:S->A. Retain theta:S->O_C surjective with kernel (xi), its extension theta_A:A->O_C, the relation xi=pX in A, p-regularity and p-adic separation of A, and the existing monic-multiplication lemma: for monic F in S[T], p^r | F(X)y implies p^r | y in A. These are the actual premises, supplied conditionally in RUN146,149 and the original theta surjectivity. Neither i's injectivity nor a domain structure on A or B is needed here.

For every m>=0,
    i^(-1)(p^m A) = I^m.
The forward inclusion is the original Amax.mem_span_pow_of_p_pow_dvd (314–323). Base m=0 is trivial. For the successor assume i(a)=p^(m+1)y. Apply theta_A and lift theta_A(y) to c in S by theta-surjectivity. Thus theta(a-p^(m+1)c)=0 in O_C, and a=p^(m+1)c+xi b for b in S by the exact kernel identity. Mapping to A and substituting xi=pX gives
    pX i(b)=p^(m+1)(y-i(c)).
Cancel p using p-regularity, then use the monic polynomial T (not cancellation of X in a ring with unknown domain structure) to infer p^m | i(b). Induction gives b in I^m and hence a in I^(m+1). For the reverse inclusion, both generators of I map to pA, so every product of m generators maps to p^m A. This is also the native Amax.p_pow_dvd_of_mem_pow (200). No loss of one filtration step, including m=0.

This is an equality of inverse images, not an isomorphism of quotient rings: A/pA is (S/I)[X], not generally S/I. It shows the map of additive groups S/I^m -> A/p^m A is injective for every m, with exactly the preexisting filtrations. In particular, i(a)=0 implies a in every I^m, hence a=0 by the RUN148 I-adic separation. A->B is injective by p-regularity (BdRPlus 19). Thus S->B is injective, paying precisely the FaithfulSMul Ainf BPlus instance at BdRPlus 80–83. No use of the subsequent IsDomain BPlus instance to obtain faithful scalars.

## 2. Propagate the equality to the actual contraction caller

At BdR 115–134, retain the exact native data: n>=0, u in S, V subset of B contained in the image of A, and for every v in V there exists w in V such that xi^n v=u phi(w). Here phi is the original Frobenius endomorphism compatible on S,A,B, phi(p)=p, phi(tau)=mu=xi*tau. Retain also tau | xi-p, RUN151's integral decomposition, the kernel identity theta_B on B from RUN151, regularity of xi in B (the existing domain proof in BdRPlus is a separate supplier), and I-adic completeness of S (RUN148). In particular xi is nonzero in S by the original prime_xi; injectivity just paid gives its nonzero image in B. The source uses the native prime_xi and power-divisibility reflection at this caller. We do not use the contraction itself to establish any of these premises.

For each v fix an A-lift y_v; the relation xi^n y_v=u phi(y_w) already holds in A because A->B is injective. We prove for each k>=0 and every v in V that there exist a_k in S and z_k in A with
    p^(n+1)y_v = i(a_k)+tau^(n+1)p^k z_k.   (E_k)
Base k=0: RUN151 applied with nu=tau,b=1, exponent n+1. Given v choose its original witness w in V, use E_k for that w (not v), apply phi, and multiply by u:
    u phi(a_k(w)) = xi^n [p^(n+1)y_v - u xi tau^(n+1)p^k phi(z_k(w))].
All expressions are in A; the left side is the image of an S-element. To reflect xi^n-divisibility to S, note that xi | i(s) in B implies theta(s)=0 by compatible theta_B and hence xi|s in S. For the higher powers write s=xi s1 and cancel regular xi in B, then repeat n times. The n=0 case is immediate. This is the exact hypothesis of the source's pow_dvd_of_map. Accordingly choose d in S with u phi(a_k(w))=xi^n d. Cancel xi^n in B in the displayed identity and use A->B injectivity, then substitute xi=pX:
    p^(n+1)y_v = i(d)+tau^(n+1)p^(k+1) u X phi(z_k(w)).
Thus E_(k+1) follows with no extra exponent and the same set V. There is no need for a coherent sequence of choices w across k, but E_k must be quantified over all of V.

Fix v and choose E_k witnesses for all k. For k,l>=r, i(a_k-a_l) belongs to p^r A by E_k,E_l, so by section 1, a_k-a_l belongs to I^r. The a_k are I-adic Cauchy in S. By retained completeness choose a with a-a_k in I^k (compatibility of the residue classes a_k mod I^k follows directly). The reverse inclusion of section 1 then gives i(a-a_k) in p^k A. E_k implies i(a)-p^(n+1)y_v in p^k A for every k, and p-adic separation of A proves exact equality. Mapping to B gives a=p^(n+1)v at the native conclusion. No assertion that S is closed in B for an unspecified topology and no division by a nonunit in S.

## 3. Single manuscript-ready replacement for the unpaid descent seam

For S=Ainf, A=Amax, I=(p,xi), xi=pX, pullback of p^m A is precisely I^m. Indeed if i(a)=p^(m+1)y, lift theta_A(y) through surjective theta and write a=p^(m+1)c+xi b. After mapping to A, p-regularity cancels p and monic multiplication by X reflects p^m-divisibility, so induction gives b in I^m. Conversely I maps into pA. This equality and I-adic separation give faithful S scalars on A[1/p]. In the original contraction, use RUN151 with nu=tau for the base p^(n+1)y_v=a_k+tau^(n+1)p^k z_k at k=0. For each v choose w in V with xi^n v=u phi(w). Apply phi to the k-th equality for w and multiply by u; phi(tau)=xi*tau gives u phi(a_k(w))=xi^n[p^(n+1)y_v-u xi tau^(n+1)p^k phi(z_k(w))]. Reflect xi^n-divisibility to S using theta kernels and regular xi in B; cancel xi^n, substitute xi=pX to advance k by one. Exact pullback of p^m A makes the a_k I-adic Cauchy; I-adic completeness and p-adic separation of A prove p^(n+1)v is in S. Keep theta surjectivity, both kernel identities, monic regularity, action compatibility, the prior domain/xi-regularity supplier, both completions and every original V hypothesis. Replace this seam once after independent audit.

## 4. Adaptive navigation and receipt

Initial alternatives: (a) compare polynomial coefficients after inverting p; (b) assume a topology/closed embedding of S in B; (c) use theta to peel one xi, cancel p, and reflect monic multiplication. Reject (a) for losing integral divisibility and (b) as circular before faithfulness/completeness. Choose (c) because the exact kernel and monic suppliers are shared with RUN146/149. After the successor identity is paid, recompute remaining obligations: the reverse inclusion is already the original map-of-ideals lemma, so merge the same I-adic state and pay the faithful scalar caller without new structure. At the contraction caller choose the existing RUN151 base instead of constructing new approximants, and propagate the newly proved exact filtration through the original Frobenius induction. The remaining independent regularity supplier of xi in B is explicitly retained, not inferred from the contraction. No new alternative proof family, no deletion, no full graph export or general O(N) discovery claim.

Actual job-list reads: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342) all nine completed/success. These are preexisting accepted native endpoints, not replay of this human delta. Local command -v lean/lake found neither. No new Lean compilation, scanner/pruner/reducer/auto/frontier run, independent audit or finite-model check. Integration owns native replay; no duplicate dispatch. For an authorized native reference/axiom certificate, in the pinned checkout create a temporary Lean file with the following content and run lake env lean on it (prepared, not run; this checks the original declarations, not a new elaboration of this human argument):

```lean
import Lib.PadicHodge.PeriodRings.BdR
#check Amax.mem_span_pow_of_p_pow_dvd
#check Amax.p_pow_dvd_of_mem_pow
#check Amax.p_pow_dvd_of_monic_mul
#check exists_Ainf_eq_of_contraction
#print axioms Amax.mem_span_pow_of_p_pow_dvd
#print axioms exists_Ainf_eq_of_contraction
```

Manager 14:15: conditional spine 8796 whitespace words (minus 89), zero verified net native subtraction; original 76149 vs alternate 81138 lines inherited, no equivalent clean source reduction. All A1–C3 remain OPEN; D/E conditional; ten-page independently checkable proof not achieved. No schedule or native baseline change.

RESUME HERE: independently trace BdRPlus.eq_zero_of_forall_pow_dvd (66–77), the first unpaid separation supplier underlying xi-regularity in B used above. Follow its monic-polynomial residue bound and the subsequent faithful completion/domain instances, retaining the actual coefficient ring and avoiding a root multiplicity argument over a field unless justified. Reuse RUN149 and this exact contraction, no repeat of RUN151. HANDOFF manager/editor/audit: scoped review of the ideal pullback and its use at the original two callers; integrate into the existing C1 period paragraph only after audit, no independent variant or source deletion.
