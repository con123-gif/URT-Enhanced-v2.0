# C2: odd-cardinality theta symmetry at the actual rigidity receiver

30 November 2026, manager 16:15 GMT assignment. Manuscript-ready conditional local derivation, not a new native replacement, dependency cut or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission, sprint and lightning directives, five checkpoints, live spine/ledger, manager board and previous pairing/Nakayama notes read. No repeat of the pending Nakayama audit.

## Exact pinned source

Paths relative to grh-compact/src:
- Lib/Shimura/ThetaGroup/ThetaStructure.lean 27–54,62–74, blob f3d41997e6439881323f151b18a985d78ccfbbb1: IsThetaStructure, pull_eq_of_intertwines, pull_eq_of_picClass_eq.
- Lib/Shimura/ThetaGroup/SectionLifts.lean 141–149,169–187, blob 10a2a6f648b48ff77ea48f81e908ec85da4044ac: section-lift existence from Pic equality, composition and scalar comparison under constant functions.
- Lib/Shimura/IntegralModel/GroupBaseChange.lean 78–83, blob 4de9d27bb8e68bab0e8caf419fd45c7d673311cf: PEL.HasClassLaws.
- Lib/Shimura/AbelianScheme/ThetaFamily.lean 135–151,188–195,248–250, blob bd3ea7d6355f81c816e7811596193b0a27612b99: family assumptions and level sections.
- Lib/Shimura/Uniformisation/LiftedIsogenies.lean 137–147, blob c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d: IsRigid.eq_of_hom.
- Lib/Shimura/CongruenceRelation/CongruenceStep.lean 108–122, blob fa7480e3eec58abe19bbdf61dfa5598e6b722159; Lib/Shimura/IntegralModel/UniversalPoints.lean 203–212, blob 351bd08e69b067f029357acbe4de7f8d7e87d6ac: direct actual consumers. These direct source edges are authenticated; the precise terminal mask of the declarations is not exported by this lane, and no new global reachability or retirement is asserted.

## Local substitution at ThetaStructure 62–74

Keep the original commutative ring R, finite additive abelian H of odd cardinality, both theta structures (N,c,eta) and (N',c',eta') with common Lg and original linear systems, constant functions on A, and span of its coordinate sections X_t. Let X'_t be the second family's coordinates. Let f be additive with f∘eta=eta' and [N]=f^*[N']. By SectionLifts.exists_isSectionLift choose the actual section lift T:H0(N')→H0(N). Write U_s=U(1,s), J=U(-1,0) and U'_s,J' for the respective second lifts. The original theta laws are U_s X_t=c(s,t)X_(s+t), J X_t=X_(-t), and their primed counterparts. Here c(0,t)=c(t,0)=1 from neg_eq_swap and the character law.

The single operator relation is

    U_(2s) J U_s = U_s J.                                      (K)

For clarity, c(s,t) is a character in t, and c(s,t)=c(t,-s) makes it a character in s too. In particular c(s,s)^2=1 since c(s,-s)=c(s,s), with character values units. On X_t the two sides of (K) are respectively
    c(s,t)c(2s,-s-t) X_(s-t),    c(s,-t) X_(s-t).
The first coefficient equals the second: expand c(2s,-s-t)=c(s,-s)^2 c(s,-t)^2, then c(s,-s)^2=1 and c(s,t)c(s,-t)=1. The actual span premise extends (K) to the entire source section module; no basis, linear independence or nondegeneracy/surjectivity of the pairing is asserted.

Because f respects eta and inversion, T U'_s and U_s T cover the same map; T J' and J T likewise. SectionLifts.exists_eq_smul, with the original constant-functions premise, supplies scalars b_s and d such that T U'_s=b_s U_s T and T J'=d J T. They may depend on the lift, but not on its argument. Do NOT identify c and c', cancel b_s or d, or assume T surjective. Commutativity in R and (K) now give the exact cancellation-free equation

    T U'_s J' = b_s d U_s J T
              = U_(2s) d b_s J U_s T
              = U_(2s) T J' U'_s.                             (S)

Evaluate (S) on X'_{-s}. The left is c'(s,s) T X'_(2s); the right is c'(s,-s) U_(2s) T X'_0. The two coefficients are equal by the SECOND theta structure's neg_eq_swap, and they are units as character values. Cancel only that unit to obtain

    T X'_(2s) = U_(2s) T X'_0.

Odd |H| implies doubling is bijective: Bezout supplies an integer k with 2k≡1 mod |H|, and |H| annihilates every element of the finite additive group. Thus for every t, T X'_t=U_t T X'_0. This is exactly the hypothesis of the existing pull_eq_of_intertwines (46–54) reconstructed in 2026-11-30_C2_RIGID_FIBRE_PAIRING_RECEIVER.md. Reuse that receiver, retaining the common Lg, its subgroup cardinal unit, sum_sq_eq_zero, source span and original chart-lift comparison. It yields the exact line-bundle equality N'.pull f.left=N, not merely Pic equality. No repeat of the finite translation projector proof; only its containment and fixed-vector property are needed.

## Propagation into LiftedIsogenies 137–147

Keep the original local noetherian B, rigid x and the indicated pullback x1, both objects of the SAME theta family X, O_E-linear j, equal baseHom, equality of the Pic pairing for ALL scheme-valued y,z, and matching ALL level sections. Put c_i=[N_i]. The original class law at the identity is c_i.atPoint(y)=c_i.pairing(beta*y,y)+c_i.atPoint(0). At T=A1 take y=id_A1 for c_1 and y=j for c_2; the zero-section terms vanish because the base is Spec of a local ring (Pic B=0), as used by native simplification. O_E-linearity gives j(beta*y)=beta*j(y), so the given pairing equality identifies the two remaining terms. This produces c_1=j^*c_2 exactly, without a pairing-surjectivity claim or division by 2. Matching level sections restricts to the theta index subgroup by the original family theta_law. Rigidity of x1 gives constant functions and coordinate span, and D.odd_card supplies the oddness. Apply the preceding receiver with f=j.

Equal baseHom gives equality after composition to Spec O_E. For each original level section, j^*N2=N1 and level preservation identify the pullbacks of N along the two family level-point maps (ThetaFamily 190). The original family axiom eq_of_list_eq, not a general statement about arbitrary moduli, then gives x1=x2. With that identification, projective embedding extensionality X.embeds.ext applied to the same coordinate line-bundle equality gives j.left≫x2.toFamily.left=x1.toFamily.left. Retain both conclusions, both theta structures, the full family axiom and embedding; j need not be assumed an isomorphism.

At CongruenceStep 113–122 the actual j is produced by the isogeny factorization at 108; base-map equality is the original Frobenius congruence modulo hk, linearity descends via epi cancellation, pairing equality via the specified fpqc cover, and level equality via torsionClass_induction. Both outputs t,q enter fibrePower_ext_iff at 121–122. At UniversalPoints 203–212 the actual psi is supplied by exists_isogeny, with base equality rho.symm and pairing comparison c; the explicit T level-torsion identity feeds FullStructure.eta_eq before applying eq_of_hom. Neither isogeny construction, fpqc pairing descent, nor level-torsion identity has been newly discharged by this delta.

## Adaptive choices and verification boundary

Initial alternatives were matching individual multipliers b_s, comparing the two pairings by nondegeneracy, or using inversion to eliminate the projective scalar ambiguity. First two require extra hypotheses and are rejected. After the two same-map scalar comparisons, remaining resistance is only the commutation identity (K); expand on the actual spanning coordinates rather than introduce a full theta representation classification. Once (K) holds, recompute: use (S) so the same product b_s*d appears on each branch, with no cancellation of it. Evaluating at X'_{-s} reduces the remaining obligation to equality and unit status of the SECOND character values. Doubling surjectivity closes the local seam; without odd order this step cannot be generalized (in Z/2 only 0 is doubled). Reuse the existing translation-sum receiver and propagate the actual two conclusions to both callers, rather than merging their distinct isogeny or arithmetic hypotheses. This is adaptive selection of conventional algebraic deductions, not a measured speedup or general O(N) proof discovery.

Actual verification: direct pinned source inspection and explicit algebraic derivation above. Direct GitHub job lists for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 and literal original comparator 46437806433: all twelve jobs completed/success; these are historical receipts only, not replay of this delta. Current spine readback blob 19355e83564bf4f7b4dfc13125449bb10f8ec054, 9368 whitespace words at intake. No native Lean, rh_scan, rh_prune, rh_reduce, rh_auto or independent peer audit executed for this delta, no synthetic test claimed, no new CI dispatch. Manager reports zero verified native subtraction and original cached-entry comparator only, not clean full build. Exact terminal mask and independent audit remain required. A1–C3 OPEN, D/E conditional, independent ten-page RH proof OPEN. Preserve accepted native baseline.

RESUME HERE: request independent audit of (K)/(S), local-base class-law payment and original/accepted terminal masks from manager/kernel; subject to manager assignment, follow the first unpaid actual consumer premise at CongruenceStep 113–120 (fpqc pairing descent with the SAME j), only if not already paid by another lane. Do not reopen the pending Nakayama audit or duplicate the universal-points isogeny construction. HANDOFF manager/editor/audit.
