# RUN153 — C1 monic separation and regularity at the existing de Rham contraction

30 November 2026, manager 15:15 GMT cycle. Human source-matched mathematical derivation; independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission, exact sprint and lightning commit versions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52, five linked checkpoint files, current live spine/ledger, 15:15 manager board, AGENTS, relevant swarm protocol and handoff. Follow the board's explicit Galois assignment and RUN152_C1_AMAX_IDEAL_CONTRACTION_DESCENT.md, not the old general prime search. Direct source reads: Lib/PadicHodge/PeriodRings/AmaxStructure.lean 141–155, 186–193, 287–301, 314–323; BdRPlus.lean 19–22, 60–79, 98–144; BdR.lean 115–134. These are the immutable compact pin; source blob IDs recorded in RUN152 (1be9736d2c48bece6dd038c72d14b6f807cff9df, f828ee87f4914572d457b364b38c6c6b0fbc8372, 326d41233ac7638a50194f3ade22350c9b038ad5 respectively). This is a source-level caller trace; no fresh terminal graph membership check for every helper.

## 1. Exact regularity at the actual caller, before constructing a domain

Let S=Ainf, A=Amax, B=A[1/p], I=(p,xi), with X in A satisfying pX=xi. Retain p-regularity, p-adic separation of A, and the native Amax.exists_reduction_mod_p (287–297): F:A -> (S/I)[T] with kernel pA, evaluating X at T and constants by reduction. In particular do NOT assume S/I is a field or domain. The monic multiplication lemma Amax.p_pow_dvd_of_monic_mul (299–301), previously reconstructed in RUN149, states that for monic Q in S[T],
    p^r | Q(X)z in A  =>  p^r | z in A.
Indeed the image of Q in (S/I)[T] is monic (if the quotient is zero the base implication is trivial), so multiplication by it is injective: for nonzero polynomial h the highest coefficient of Qbar*h equals that of h. The first step follows by reducing modulo p; the higher steps peel p using p-regularity. This argument uses no division by xi or unknown domain structure.

For any a in S put L=X-i(a). If Lz=0 in A, the monic lemma gives p^r | z for EVERY r, so z=0 by p-adic separation. Thus L is regular. As A->B is injective by p-regularity, if Lw=0 in B write w=d/p^m with d in A; Ld=0 in B and hence A, yielding d=0. Therefore L is regular in B, as is xi-pa=pL because p is a unit in B. In particular xi is regular in B (a=0), before proving that B or its de Rham completion is a domain.

This supplies precisely the cancellation in the RUN152 argument at BdR.lean 125–130: in reflecting xi^n divisibility of a scalar and in cancelling xi^n, only regularity of xi in B is needed. Preserve theta kernels, theta surjectivity, S->B faithfulness, and all Frobenius/adic contraction premises of RUN152. No need to introduce the entire DVR classification just to justify that human cancellation step; the DVR remains used elsewhere and the native proof is unchanged.

## 2. Original stronger separation in BdRPlus.lean 65–75

For arbitrary a in S, suppose (xi-pa)^n divides y in B for every natural n. If y is nonzero, clear the p-denominator y=b/p^j with b nonzero in A. The set of exponents k with b in p^k A is an initial segment, and finite by p-adic separation. Take its maximum k, so b=p^k c with c not in pA. Since p is a unit in B, y and c differ by a unit, and xi-pa=pL, hence for each n there exists w_n in B with c=L^n w_n. Write w_n=d_n/p^m with d_n in A. Injectivity of A->B gives
    p^m c=L^n d_n in A.
The monic lemma for (T-a)^n implies d_n=p^m e_n in A. Cancel p^m by p-regularity to get c=L^n e_n in A. The argument includes m=0,n=0; no cancellation of L is used in this step. Let h=F(c) in (S/I)[T]. It is nonzero because c is not in pA. Its degree d is a finite natural number. Applying F,
    h=(T-abar)^n F(e_n).
For nonzero h, F(e_n) is nonzero. Over ANY nonzero commutative coefficient ring, multiplication by a monic degree-n polynomial has exact degree n+deg F(e_n), since the leading coefficient is unchanged. Thus n<=d, contradiction at n=d+1. We conclude:
    intersection_{n>=0} (xi-pa)^n B = {0}.
This reproduces the original universal-a supplier, including the native residue root-multiplicity contradiction, with an elementary degree bound not requiring a field or an actual root-multiplicity theory.

## 3. Propagate to existing completion and domain receivers

Put t=xi in B, and C=lim_n B/t^n B (the original BdRPlus). From section 1, t is regular in B. From section 2 at a=0, B is t-adically separated. Retain theta_B:B -> C_p surjective, ker(theta_B)=tB (BdRPlus 60–63; earlier RUN151 conditional derivation). Thus B/tB is the field C_p, not the coefficient ring S/I. B is nonzero. The inverse limit is separated and complete with its coordinate topology; verify that coordinate kernels are exactly its power ideals, rather than assuming this for an arbitrary completion:

For n>=1 and x in C with x_n=0, for each k>=1 represent x_(k+n) by t^n b_k in B, possible by its reduction to zero mod t^n. Regularity makes b_k unique mod t^k B. Compatibility follows by cancelling t^n from t^n(b_(k+1)-b_k) in t^(k+n)B, so (b_k mod t^k) gives b in C and x=t^n b by checking all coordinates. Conversely t^n C maps to zero at coordinate n. The projection C->B/t^nB is onto since B maps there onto. This proves C/t^nC = B/t^nB canonically and complete separated t-adic topology, and exactly BdRPlus.xi_pow_dvd_iff (98–101). For n=0 both divisibilities are automatic. B injects into C by section 2, supplying the faithful completion caller 129–130 together with RUN152's faithful scalars.

Regularity of t in C is also direct: if tx=0, at coordinate k+1 any representative r satisfies tr in t^(k+1)B, hence r in t^kB by regularity in B. Thus x_k=0 for all k, yielding x=0. Reduction C->B/tB=C_p is onto with kernel tC. If x mod t is nonzero choose an inverse modulo t and lift it to a y in C, so 1-xy in tC. The geometric series in 1-xy converges by proven adic completeness and yields an actual inverse of x. Conversely a unit has nonzero residue.

Every nonzero x in C has finite maximal t-order n by separation; write x=t^n u with u not in tC (else order not maximal), hence u a unit. t is nonzero (B injects and is nonzero with regular t), nonunit (residue zero), and prime since C/tC is a field and t is regular. Products of nonzero elements t^n u and t^m v are nonzero by regularity, so C is a domain; each nonzero element is a unit times t^n. Each nonzero ideal is generated by an element of least t-order, hence by t^n. This recovers the DVR conclusion and regularity of all powers without bootstrapping a domain from itself.

For the narrower human contraction caller no completion proof is necessary. Even the existing B-domain conclusion at 142 can be read directly: each nonzero b in B has finite t-order by section 2; b=t^r u with nonzero residue of u in B/tB. A product of two such residual factors has nonzero residue because B/tB is a field, hence is nonzero; regularity of t proves the product itself is nonzero. This is the same native statement, not a newly introduced theorem family. Keep the completion/DVR proof for actual downstream consumers. A->B injective gives A a domain; localization B[1/mu] has the existing mu nonzero supplier (BdRPlus 81, 148–152), retained, not reproved here.

## 4. Single manuscript-ready delta at the existing C1 period paragraph

In A=Amax, reduction modulo p is (S/(p,xi))[T] and X=xi/p reduces to T. Multiplication by a monic polynomial in X reflects every p-power divisibility: reduce mod p, where the leading coefficient proves injectivity, and peel p by p-regularity. Consequently X-a, and hence xi-pa in B=A[1/p], is regular by p-adic separation. This directly supplies xi-cancellation in the existing Frobenius contraction. For the stronger separation, a nonzero y divisible by every (xi-pa)^n is a p-unit multiple of c in A not divisible by p. Clearing the denominator in each c=(X-a)^n w and reflecting p-divisibility through the monic factor shows c divisible in A by (X-a)^n. Its nonzero reduction h is divisible by (T-abar)^n for every n, impossible for n>deg h even over the possibly nonreduced coefficient ring S/(p,xi). Thus B is xi-adically separated. Regularity identifies the coordinate kernels in its xi-adic completion with the actual powers of xi by dividing compatible representatives; the completion is separated, B injects, and xi remains regular. The existing theta kernel identifies the residue field with C_p; geometric series lift inverse residues, and every nonzero element has finite xi-order and a unit residual factor. This proves the claimed DVR and the inherited B-domain assertion without any circular cancellation. Retain all original upstream premises, including the nonzero mu and faithful scalars suppliers. Integrate once after scoped audit, not another appendix.

## 5. Adaptive route selection and reproducible evidence

Initially compared (a) appeal to already-classified DVR for xi cancellation, (b) use degree over an assumed residue field, (c) monic multiplication and existing p-adic separation. Reject (a) as unnecessary/circular for this supplier; reject (b) since S/I need not be reduced. Select (c); after establishing direct regularity in the SAME S,A,B context, recompute: RUN152 cancellation no longer needs the whole completion classification in the human route. Still need universal-a separation at original BdRPlus caller; propagate monic divisibility through denominator clearing, then reuse regularity in inverse-limit coordinate kernels. Backtrack from assuming the completion coordinate filtration automatically equals principal power ideals. Merge the same theta_B residue-field premise across completion and B-domain proof. No competing manuscript, additional scalar cost or deletion. This is local mathematical navigation; no general O(N) proof discovery or root-level reduction asserted.

Executed locally with Python 3, finite control only, 49,096 exact monic degree/leading coefficient comparisons over Z/mZ including nonreduced and non-domain rings, plus one nonmonic zero-divisor control. Reproduction:
```python
from itertools import product
def mul(f,g,m):
    h=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j]=(h[i+j]+x*y)%m
    while h and not h[-1]: h.pop()
    return h
n=0
for m in (2,3,4,6,8,9):
    for a in range(m):
        F=[1]
        for d in range(1,5):
            F=mul(F,[(-a)%m,1],m)
            for coeffs in product(range(m),repeat=3):
                g=list(coeffs)
                while g and not g[-1]: g.pop()
                if not g: continue
                h=mul(F,g,m)
                assert len(h)==len(g)+d and h[-1]==g[-1]
                n+=1
assert mul([2],[2],4)==[]
print(f'{n} monic degree/leading coefficient comparisons; one nonmonic zero-divisor control.')
```
Actual stdout: 49096 monic degree/leading coefficient comparisons; one nonmonic zero-divisor control. This is not a test of period-ring axioms or of RH.

Direct workflow job-list reads this run: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378, and literal original comparator 46437806433 each three completed/success. Manager's 15:15 board records the literal comparator's actual cached-entry rc0, 559.76s and independent closure/axiom audit; this run checked job lists, not original logs or artifact bytes. Literal original graph 207754 declarations, accepted alternate 208027; zero verified net source subtraction. Human draft 9228 whitespace words at manager snapshot, still conditional; A1–C3 OPEN, D/E conditional. No fresh native compilation, scanner, pruner, reducer, frontier, graph audit, or independent audit of this delta. Local command -v lean/lake found neither. Integration owns replay; no duplicate dispatch. Prepared native reference/axiom check (not executed, checks upstream declarations only, not elaboration of this human proof):
```lean
import Lib.PadicHodge.PeriodRings.BdR
#check Amax.exists_reduction_mod_p
#check Amax.p_pow_dvd_of_monic_mul
#check BPlus.eq_zero_of_forall_pow_dvd
#check BdRPlus.xi_pow_dvd_iff
#check BdRPlus.prime_xi
#check exists_Ainf_eq_of_contraction
#print axioms BPlus.eq_zero_of_forall_pow_dvd
#print axioms exists_Ainf_eq_of_contraction
```
No native replacement or proof retirement. Frozen endpoints preserved. Ten-page independent human proof not achieved.

RESUME HERE: audit RUN153's monic regularity shortcut and power-ideal completion argument at BdRPlus 98–101/129–144 and RUN152's exact BdR contraction caller; next unpaid adjacent scalar nonzero supplier if approved is BPlus.mu_ne_zero (BdRPlus 81) via ThetaKernel.constantCoeff_mu_ne_zero, tracing the exact coefficient argument rather than assuming a domain. HANDOFF manager/editor/audit: use the direct xi-regularity paragraph at the same contraction seam after independent audit, and retain full completion/DVR arguments wherever consumed.
