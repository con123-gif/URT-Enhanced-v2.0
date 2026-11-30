# RUN141 — C1 crystalline cocycle divisibility in the same extension frame

30 November 2026. Scoped human reconstruction of the actual supplier, not a new Lean variant. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board c4ac829cb6876cac00f8050dbcb5b416dfe1bb26, spine b48b22813f7958483ac63892f465317f69c732d7, ledger 73eddf4a7e417b62954f99c1ce8d6ac05157d749; original sprint and lightning directives directly retrieved at requested commits. Follow board Galois assignment from RUN140. Read shared URT checkpoints; reuse actual RUN140 Witt result, no separate proof route.

## Exact local theorem and extension

CocycleContinuity.lean 70–82: T is finite free over Z_p, rho potentially crystalline for nearOne(Gamma) = comap(j, nhds(1)), and c lies in crysCocycles rho. For each natural m, eventually on that filter c(g) belongs to p^m T. In particular c need not be assumed continuous; that is part of what is proved. OverGp supplies the original homomorphism j to G_p and open image. Restrict coefficient scalars to Z_p as in the native proof; the rank and basis below are over Z_p, not over the original coefficient ring.

By crystalline membership there is y in B_cris tensor T with 1 tensor c(g)=g y-y, for the twisted period action, for every g. Injectivity of T -> B_cris tensor T follows from the finite free lattice and Z_p -> B_cris. Hence c(gh)=c(g)+rho(g)c(h), c(1)=0. On E=T direct sum Z_p put N(g)(x,s)=(rho(g)x+s c(g),s). The cocycle law gives an actual representation. In B_cris tensor E, (−y,1) is fixed: g(−y)+c(g)=−y. The included fixed-period vectors of T span B_cris tensor T by potential crystallinity; together with (−y,1) they span the entire extension (subtract the first coordinate of any vector using the T span). Thus E is potentially crystalline for the SAME filter. This is the specialized proof of isAdmissible_extensionRep, no extra crystallinity of c or continuity assumed.

## Exact matrix cancellation before norms

Choose the finite Z_p basis e of T and append the single basis vector of Z_p, indexed by *. Write N_g for the resulting matrix of the extension, embedded in C_p; its i,* entry for a T-index i equals the i-th integral coordinate of c(g). Apply the existing IsPotCrys.exists_isHodgeTateFrame to E with the identity coefficient embedding, giving one fixed invertible P over C_p and integers k_a such that, eventually in nearOne(Gamma),

    N_g j(g)(P) D_g = P,     D_g=diag(chi(j(g))^{k_a}).

Taking the inverse on the correct side yields

    P^(-1) N_g = D_g^(-1) j(g)(P^(-1)).

For every i in T's index set, define on G_p (not Gamma, and without using continuity of N_g)

    f_i(s) = sum_a P[i,a] chi(s)^(-k_a) s(P^(-1)[a,*]).

The right side is continuous at 1 by the continuous action on C_p, continuous cyclotomic character, continuity of integer powers of units and finite sums/products. The cancellation is exact at 1:

    f_i(1) = (P P^(-1))[i,*] = 0   (i != *).

Do not take termwise norm bounds before this cancellation: the frame entries themselves need not be integral or small. For fixed natural m, p^(-m)>0, so by continuity there is a neighbourhood U_i of 1 on which |f_i(s)|_p <= p^(-m). Intersect the finitely many U_i and pull back along j; intersect with the original eventual frame identity. On this common eventual set

    |e_i^*(c(g))|_p = |f_i(j(g))|_p <= p^(-m).

The isometric embedding Z_p -> C_p and the normalized p-adic valuation identify this closed ball in Z_p with p^m Z_p. Thus each integral coordinate is p^m times a Z_p coordinate; assembling the finite basis gives c(g)=p^m z_g with z_g in T. No requirement to choose z_g continuously, no inverse matrix over Z_p, no simultaneous neighbourhood for infinitely many c, and no need for jumps to be nonzero. For rank zero the coordinate condition is vacuous; for m=0 the same argument is valid (and the claim immediate). This pays the numerical and continuity passage of the native theorem conditional only on the stated Hodge–Tate frame and continuous period-field action suppliers.

## Actual caller and editor substitution

CupProductBound.lean 89–122 introduces V for each original crystalline cocycle, with the SAME P.m modulus and its original representation. Apply the above theorem separately to the coboundaries and two cocycles actually used there, plus the rank-one Tate representation where the cyclotomic admissibility lemma supplies the input. Each invocation has its own fixed frame and basis; no claim of one common frame across different representations. The finite intersections required for the caller are legitimate; the quotient by p^m kills these differences. The open embedding hypothesis later identifies nearOne with nhds(1); do not replace the filter before this step. This supplies the premise used in both RUN140 smallPart continuity applications. No additional arithmetic scaling. RUN139 cup cancellation and RUN140 Witt argument stay unchanged.

Suggested compact replacement at existing C1 continuity seam (not an additional manuscript): A crystalline cocycle c on finite free T defines the potentially crystalline extension E=T⊕Z_p: its period witness y makes (−y,1) invariant. In the appended integral basis let P be the existing Hodge–Tate frame of E, with diagonal cyclotomic weights D_g. Then N_g=P D_g^(-1) j(g)(P^(-1)). For each upper-right entry the right side is a continuous function of j(g) and vanishes at identity by PP^(-1)=I. A finite intersection gives norm at most p^(-m) in all these entries; as they are the integral coordinates of c(g), c(g) lies in p^m T. This uses the original frame and continuous C_p action, not continuity of c as a premise. Retain the frame existence and period-ring foundations explicitly until independently paid.

## Dynamic local search and verification scope

Compared the direct period-witness argument (would need B_cris continuity and a quantitative integral intersection; not supplied by the current context), assuming c continuous (circular), and the existing extension-frame route. The invariant vector pays extension admissibility without extra premises; after this success the remaining resistance changes to controlling the integral column, not all matrix entries. The inverse identity isolates exactly that column. Trying individual triangle bounds fails to force convergence to zero because the nonzero frame coefficients need not be small; backtrack to exact PP^(-1) cancellation. Finite basis then pays the full lattice statement once, reusable at each same-context V call. No new wrapper, no graph suppression, no global O(N) proof-search claim. This is human mathematical derivation from the actual pinned declarations, not a new Lean kernel check. No fresh numerical tests: this is an exact matrix identity and topological argument, not a finite-model assertion. Native engines not executed in this run; no CI duplicate, no dependencies retired.

Actual source reads at compact pin:
- Lib/PadicHodge/BlochKato/CocycleContinuity.lean 5eff1d2845333289d7cb4dfb130c86630b92641d (extension and admissibility, 70–82 divisibility).
- Lib/PadicHodge/Crystalline/Defs.lean 10e3aee76b3ee7c372209e2d477814754bb09749, 35–55, 67–81 (fixed periods, cocycle witness, nearOne).
- Lib/PadicHodge/Crystalline/HodgeTateFrame.lean ffab1bcc712cd7698ce7202db1c60293018e5d08 (inverse frame identity and exists_isHodgeTateFrame).
- Lib/PadicHodge/WachKisin/HodgeFrame.lean 158f4df424f222f593b6f2baee57a294ab221f03, 310,327 onward (next underlying frame supplier).
- Lib/PadicHodge/TateSen/NearOne.lean 90cdd38ccf750df2458c39e947f56ffb1b0cdcf5, 117–118.
- New/Lift/CupProductBound.lean a5dfa3dc1372433af295f751c4bd4917ed3e323c, 89–122 (actual V and finite continuity joins).
Direct GitHub job read 30 Nov: frozen RUN109 46167991747 jobs 141049757839,141049807770,141054376890 all completed success; accepted RUN132 46292558378 jobs 141439225567,141439291679,141446926342 all completed success. These are prior native baselines only, not replay of this derivation. No graph audit or new Lean PASS claimed.

RESUME HERE: subject to the latest manager assignment, inspect the actual IsPotCrys.exists_isHodgeTateFrame proof in Crystalline/HodgeTateFrame.lean and its exists_hodge_frame caller at WachKisin/HodgeFrame.lean 327 onward; isolate the first unpaid primitive needed for the SAME finite extension frame, reusing any prior lane derivations and not repeating divisibility. HANDOFF editor/manager: substitute the compact paragraph at the existing C1 continuity seam, with frame existence and period-ring hypotheses still explicit. C1 and independent human RH remain OPEN.
