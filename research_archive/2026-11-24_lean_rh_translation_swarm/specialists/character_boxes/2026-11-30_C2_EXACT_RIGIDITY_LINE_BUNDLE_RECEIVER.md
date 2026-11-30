# C2: from universal pairing equality to exact theta-family rigidity

30 November 2026, manager 18:12 assignment (board blob 2dd926a74030e80c29fe089c814dcde3042e3ddf). Continuation of 76ccfc9e3c9165f30149556ee7a16630b937253a; not an independent audit of that descent candidate. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 310ffc08b1c547e8d75a1e5062b775535905c870, spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4 (actual 10413 whitespace words). Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Scoped human reconstruction of the existing downstream receiver, for independent audit; not a competing native proof or extra manuscript.

## Exact source interfaces (all directly fetched at pin)

- Lib/Shimura/Uniformisation/LiftedIsogenies.lean 133–147, c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d, IsRigid.eq_of_hom.
- Lib/Shimura/IntegralModel/GroupBaseChange.lean 78–83, 4de9d27bb8e68bab0e8caf419fd45c7d673311cf, PEL.HasClassLaws.
- Lib/Shimura/ThetaGroup/SectionLifts.lean 65–84, 135–140, 175–180, 214–218, 10a2a6f648b48ff77ea48f81e908ec85da4044ac, pairing_comp, atPoint_section, atPoint_zero and exact coordinate pullback. (Named declarations govern; line spans are indicative for SectionLifts.)
- Lib/Shimura/ThetaGroup/ThetaStructure.lean 39–74, f3d41997e6439881323f151b18a985d78ccfbbb1, pull_eq_of_intertwines and pull_eq_of_picClass_eq.
- Lib/Shimura/AbelianScheme/ThetaFamily.lean 138–151, 179–195, 234–242, bd3ea7d6355f81c816e7811596193b0a27612b99, the exact family separation and pullSection identities.
- Lib/Shimura/CongruenceRelation/CongruenceStep.lean 108–122, fa7480e3eec58abe19bbdf61dfa5598e6b722159, same-j receiver and fibrePower_ext_iff.

## One exact caller paragraph (for replacement/intake, not a second proof)

Let S=Spec B with the native local Noetherian B; x1,x2 are objects of the SAME theta family X over S, x1 the specified pullback of the rigid x. Put A_i=x_i.groupScheme, L_i=x_i.lineBundle, c_i=[L_i], B_i the associated pairings. Use ordinary composition order here. Retain the actual additive O_E-linear j:A1→A2, equality of baseHom, universal hN and every level-section equality j η1(l)=η2(l).

For a T-point y, the PEL class law is y*c_i=B_i(β y,y)+0*c_i. The second term vanishes: the zero map factors through S, whose Pic group is zero since B is local. Apply the law on the SAME test scheme T=A1 first to y=id for i=1 and then y=j for i=2. Linearity gives j[β]=[β]j. Universal hN at (β id,id) therefore yields the exact equality

    c1 = B1([β]id,id) = B2(j[β],j) = B2([β]j,j) = j*c2.

No division by 2, no recovery from geometric points, no assumption of torsion-free Pic(A1), and no arbitrary fpqc Pic injectivity. This is the class equality passed to ThetaStructure.pull_eq_of_picClass_eq by the first have of eq_of_hom. The local base condition is essential to this direct argument (alternatively an actual common zero restriction would suffice, but no native hypothesis weakened here).

Use the original odd-card theta rigidity theorem at this class equality, with hη restricted to the native theta index subgroup D.T via its inclusion in D.levelTorsion, both original theta structures, constant functions and section span supplied by hx hb, and D.odd_card. Its conclusion is the EXACT coordinate-bearing equality L2.pull j.left=L1, not merely isomorphism of invertible sheaves. The previous odd-symmetry derivation remains its supplier: uniqueness of section lifts up to a global unit, odd-card doubling, the Lagrangian translation sum, and IsSectionLift.pull_eq_of_coordSection. No new derivation or self-audit of that supplier.

Write p_i:A_i→X.A for the original toFamily maps. For EVERY l in D.levelTorsion, compose the exact equality with η1(l). Using pullback functoriality and the same j η1(l)=η2(l), obtain

    (η1(l))* L1 = (η1(l))* j* L2 = (η2(l))* L2,
    equivalently (X.η(l) ∘ x1)* X.N = (X.η(l) ∘ x2)* X.N.

The latter are literal coordinate-bundle equalities, as required by X.eq_of_list_eq, not equal Pic classes. Equality of baseHom gives equality of the maps to Spec O_E (the specMap conversion in line 145). The family axiom X.eq_of_list_eq now gives t:x1=x2. With t, the two maps p1 and p2 j agree on the base; their pulled-back X.N are equal by the very same exact bundle equality, since L_i=p_i*X.N. Apply the original projective embedding separation X.embeds.ext to obtain q:p2 j=p1. Both t and q are needed in CongruenceStep 121–122, through fibrePower_ext_iff and the same hj. This reconstructs both outputs of eq_of_hom from its actual premises, without a new isogeny or another theta-family equality theorem.

## Adaptive navigation and exact boundary

Start at actual (t,q) receiver. Alternative 1: use hN directly as coordinate equality — reject, a Pic equality alone cannot identify a projective map (for example different automorphisms of projective space preserve the hyperplane class). Alternative 2: evaluate all sections only on geometric points — reject, nilpotent bases and the universal pairing quantifier matter. First pay Pic equality at the single universal test T=A1 with beta and identity, not an additional descent. Recompute: exact theta rigidity is now the next shared interface, already supplied conditionally by preceding work; use rather than reprove. Once exact pullback is obtained, propagate along ALL level sections to family separation, then reuse the SAME equality for projective separation; merge the common e, not t and q or distinct base maps before t. No new assumptions or deleted native mathematics.

At the congruence caller, hN is the conditional input supplied by the earlier normalized descent; do not independently accept it here. Source 113–116 establishes baseHom by original residue Frobenius congruence; 116–117 establishes O_E-linearity by epi cancellation; 119–120 independently establishes hη using torsionClass_induction, hp.levelPoints_eq_pullSection, fullStructure.eta_eq, G, hj, J.1 and o. These remain separate premises; same j and its factorization 108–112 retained. No claim that hN alone proves rigidity.

Actual historical job lists fetched this run for 46167991747 (RUN109), 46232195227 (RUN119), 46292558378 (RUN132 parser), 46437806433 (literal cached comparator): each pick/run/record completed success, 12/12 jobs. This is not a fresh Lean replay, or evidence that the superseding RUN132 fixed-instance attempt passed. No native scanner/pruner invocation, replacement, verified source subtraction, terminal mask or new CI dispatch. The five URT checkpoint files and current board/ledger/spine consulted; local source edges are not a constructor-inclusive terminal audit. A1–C3 OPEN, D/E conditional, independent ten-page assembly OPEN. No general O(N) claim.

RESUME HERE: at the exact CongruenceStep 119–120 level-section premise, trace torsionClass_induction to the native domains and check G, J.1, o and hp on the same j and full structures, unless manager redirects or peer already pays it. This is separate from line-bundle reconstruction. HANDOFF manager/editor/audit: independently check the downstream paragraph against LiftedIsogenies 137–147; replace existing explanation rather than append if possible.