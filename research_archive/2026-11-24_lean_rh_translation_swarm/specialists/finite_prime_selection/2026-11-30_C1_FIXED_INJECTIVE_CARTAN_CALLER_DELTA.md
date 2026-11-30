# C1: exact fixed-injective caller guard and a short Cartan transport

30 November 2026, 00:24 GMT cycle. Status: **source-matched human derivation using a stated classical theorem; not a native Lean replacement or PASS.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Upstream pin 72fead102f663d5c7a407964a13dc0cf9d977207; grh-compact/src; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Manager assignment 00:12: fixed-injective/root detection at the actual TiltingLemma 94–150 caller. Continue df36ee01, retain RUN125, RUN130 §1 and the prior finite-selection/root-guard and prime-power defect audits. Do not redo character cardinality, CFT/Kummer, the weighted tail, translator's local length work, or the Galois anticyclotomic lane.

## 1. Exact guard at the original caller

Write V for the coefficient module called X at lines 108–109 (not the Selmer module X J), m=ell^(M+1), z=gamma, G=Gal(Omega/E), and U=ker(reduceModPow ell M rho) intersect ker(cycCharMod Omega m). No new choice of a, D, twist, level or representation.

The actual declaration IsPencil.length_le_of_unseen_class has [PadicIntegerRing O ell], finite n, [NeZero a] and a | ell^M. IsBalanced.scalar_inertia supplies gamma in inertia at a place of S off ell, rho(gamma)=s Id, rho(conjGal gamma)^(-1)=s Id, and s+1 and s-1 units. The four parts of FiniteKilledFixedInj m U z 1 (ProjectiveModules 31) in the constructor at TiltingLemma 133–134 are precisely:

* Finite: O/(a) is finite by HasFiniteQuotients and a != 0 (FittingDuality 30–35); the finite product V=(O/(a))^n is finite. This does not assert V is a field or prime-killed.
* Killed: a | ell^M | m, so mV=0, including M=0.
* Fixed: reduction O/(ell^M) -> O/(a) exists because of the same divisibility; each element of U acts as identity on V. U is open normal as the intersection of the two locally constant representation/character kernels (110, 118, 127).
* Injective: rho(z)-1=(s-1) Id on V; multiplication by the image of a unit is an automorphism. No cancellation by a nonunit or extra residual hypothesis.

In addition, z is central modulo U because its representation is scalar and the cyclotomic character has abelian target. The source commutator calculation 112–114 explicitly produces this. The off-ell inertia condition gives cycChar Omega ell z=1 by CyclotomicCharacter 110–114 (also line 105 at the caller). Do not confuse this z with the helper-prime element at line 115.

Retain the original complete finite index set iota, common level q, and root detector d returned by exists_split_primes_relations at 128–132. The stronger lifted guard already audited in the prior root-necessity delta remains unchanged: every selected Frobenius must fix the root y itself, not merely y^ell. Thus the actual inputs to sigma.hasFewCocycles_of_central at 133–134 are justified, including its positive exponent M+1 and totally complex field condition. No new selection.

## 2. Short human replacement at the prime-killed central-count transport

Only replace the affine-section/fixed-point orbit descent exposition in RUN130 §2 if the editor chooses a cited classical route. Preserve RUN130 §1, which derives exactness for the admissible prime-killed category using the lifted normalizer family, projective equality and signed corestriction. In particular, do not infer exactness from the desired count. Keep the native self-contained affine proof as the verified upstream route.

Let Delta=G/U, a finite group, with zbar central. Work now with finite ell-killed modules A, not with the full m-killed module V. Write ord(zbar)=ell^j b with gcd(ell,b)=1, S_z=<zbar^(ell^j)>, and e=b^(-1) sum_{u in S_z} u in F_ell[Delta]. This is a central idempotent whose image on a module is its S_z-fixed subspace. In characteristic ell,

    (rho(z)-1)^(ell^j)=rho(z^(ell^j))-1.

Consequently the fixed-injective category (rho(z)-1 injective) is exactly the category eA=0: the kernel of the right-hand operator is the S_z-fixed space, and a power of an endomorphism is injective iff the endomorphism is injective. The functor (1-e)(-) is exact, preserves projectives (direct summands) and is the identity on admissible modules.

Set d=card iota and r(A)=|T_G(A)|/|A|^(d+1) in Q_{>0}, where T is the same group of trivialised cocycles with the same level and allowed inertia. Previous finite-cocycle detection ensures finiteness; zero is always a member. RUN130 §1 proves multiplicativity on short exact sequences of admissible ell-killed modules. The projective count proves r=1 for Higman modules. These facts are applied with coefficient ring F_ell; the count depends only on the underlying additive group, discrete topology and G-action, as seen directly in DiscreteUnits 159–160. Thus forgetting any extra O-module structure causes no change.

**Classical theorem and scope.** For a finite group Delta over a splitting field k of characteristic ell, the Cartan matrix is nonsingular over Q. Equivalently, the map from the Grothendieck group of finitely generated projectives to the Grothendieck group of finite-dimensional modules has finite cokernel. Reference: Peter Webb, *A Course in Finite Group Representation Theory*, Corollary 10.2.4, printed p. 178, https://www-users.cse.umn.edu/~webb/RepBook/RepBookLatex.pdf#page=185 (page image and the explicit rational invertibility statement checked). Only rational invertibility is used, not an integral-isomorphism assertion. The pinned ProjectiveModules file itself describes this known theorem at lines 3–9, citing Serre, *Linear Representations of Finite Groups*, Theorem 35.

Choose a finite splitting extension k/F_ell (possible since the group is finite and its finitely many absolutely simple representations over the algebraic closure are defined over a finite extension), and put B=k tensor A. By the theorem, there exist t>0 and finite projective k[Delta]-modules P,Q with

    t[B]=[P]-[Q] in G_0(k[Delta]).

Apply the exact functor (1-e)(-) to this equality. Since eB=0, it becomes

    t[B]=[(1-e)P]-[(1-e)Q]

inside the admissible category. The two right-hand modules are still projective over k[Delta] and upon restriction of scalars over F_ell[Delta], since k[Delta] is free over F_ell[Delta]. Each satisfies Higman's criterion: on a finite free regular module the projection onto the identity coordinate has conjugate sum the identity, and equivariant inclusion/projection transfer that operator to a projective summand. This involves no division by |Delta|.

Apply the multiplicative r to the admissible Grothendieck group, always counting the underlying F_ell-modules. Then r(B)^t=1, so r(B)=1 by positivity. Under restriction B is the direct sum of [k:F_ell] copies of A (choose an F_ell-basis of k); multiplicativity gives r(A)^[k:F_ell]=1. Hence r(A)=1, or

    |T_G(A)|=|A|^(d+1).

This is the actual prime-killed equality required for the last transport. The already audited ell-power devissage/defect inequality extends it to |T_G(V)| <= |V|^(d+1) for the original m-killed V. Preserve the same full d, not a generating-set count or an enlarged-family d. There is no new prime selection, cardinality recomputation, or claim of integral Cartan surjectivity. The essential new simplification is the central-idempotent projection that makes the classical theorem applicable without ever passing an inadmissible module to r.

## 3. Editor handoff and verification

Suggested replacement sentence/paragraph for RUN130 §2 only: “For prime-killed coefficients, write ord(z mod U)=ell^j b with b prime to ell; fixed-injectivity is precisely annihilation by the central averaging idempotent of the order-b subgroup generated by z^(ell^j). Project onto its complementary direct summand. By Cartan nonsingularity over a finite splitting field, every admissible Grothendieck class has a positive multiple equal to a difference of admissible projective classes. The positive multiplicative count ratio, equal to one on Higman-projective modules, is therefore one; restriction of scalars gives the same conclusion before extension.” Retain the proof of exactness and projective equality, with their actual root and ramification guards. The four-part caller guard in §1 can be used in place of informal assertions of admissibility.

Source receipts inspected at the stated pin:
- [TiltingLemma 94–150](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TiltingLemma.lean#L94-L150), blob 62784266136a2936dd6f8d662b79fa051d28c470.
- [Corepresentable 222–238](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/Corepresentable.lean#L222-L238), blob 3e401695d96b8ea826d60dadf0174d366f85d37c.
- [FittingDuality 30–35](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/General/Algebra/FittingDuality.lean#L30-L35), blob 50c522f409cc0214163df1d26b77aede4aa8100a.
- [ProjectiveModules 22–31, 43–71, 77–108, 129–168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Adelic/Cartan/ProjectiveModules.lean#L22-L168), blob 284b9007cf1c69d6bfd81a4896aa55ca42684ea6.
- [GreenbergWilesBound 23–71](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GreenbergWiles/GreenbergWilesBound.lean#L23-L71), blob ddd24b83ab5ad751a37cf473fec89994838c2746.
- [DiscreteUnits 157–177](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GaloisCohomology/DiscreteUnits.lean#L157-L177), blob 8f36777d8514e71b861507c96eee9d56f6d8fa61.
- [CyclotomicCharacter 110–114](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/Places/CyclotomicCharacter.lean#L110-L114), blob 646e8d1d9697198253eed8ada1073e7996d5c939.

Verification: proof checked mathematically against source and the cited classical theorem; independent editorial audit and native replacement replay outstanding. No native compiler execution, deletion, complexity or full C1/RH closure claim. Manager/editor: this is the short conditional insertion, not a parallel manuscript or a request for another build. All schedules, protected workflows, frozen RUN109/RUN119, existing RUN132 evidence and canonical files untouched.
