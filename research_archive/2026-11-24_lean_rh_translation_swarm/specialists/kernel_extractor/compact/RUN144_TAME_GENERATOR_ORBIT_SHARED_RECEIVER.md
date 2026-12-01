# RUN144 — prescribed inertia generator from one orbit product

Date: 2026-12-01. Lane: kernel extractor. Status: human mathematical delta, conditional on the existing local-order supplier; source-linked, awaiting independent audit. No native source retirement.

## Intake and route choice

Current mission and manager 05:12 assignment: trace Kolyvagin derivative family and large-prime detector to Ribet, identify a distinct shared prerequisite, do not rescan full graph. Sprint directive 6369213f644dce0fd862090490e048b4723ba17e; lightning directive 915f23bed902066111065dbdf0c5c3342d15fb52; compact upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src. Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Observed live ledger blob 45b884db5e0179e94c7171e0e643565d4fbb28a7. Latest spine readback blob 11dfd1957cc08a63a94b91b051c6adfb2a26fda5, 13446 whitespace-separated words (not a formatted page count).

Reuse RUN143_ODDSHA_SHARED_WITNESS_KERNEL_CALLERS.md, commit 19c13822719d1a9c05030090d6530f01b2d8fec3. Its authenticated literal graph is from run 46437806433, artifact 15389471717, 207754 nodes, raw SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb. Previously confirmed value-reference route: exists_kolyvagin_cocycles -> exists_detecting_points_component -> exists_length_shaOdd_le -> ribet_columns -> denominatorLe_rowBudget -> exists_isFitFamily -> Data.integral_forms_long -> star_inequality -> eventually_primeError_le_rpow -> New.grh -> riemannHypothesis. Independent generic detector -> exists_isPrimeTriangle -> denominatorLe_rowBudget also survives. Do not infer new kernel edges from source search.

Recompute local search after reading existing work: rebuilding Gauss sums has higher cost and would duplicate prior derivations; redoing offset hE would duplicate audited work (RUN153 inertia/integral/bottom audit expressly retains hE). Removing the large-prime detector or replacing it by an annihilator fails the receiver's evaluation-injectivity contract. Select the explicit remaining generator prerequisite at ComponentBound:109; after recovering its local-order input from the existing decomposition/extension argument, propagate to both odd-Sha and triangle caller contexts. No new overlay, global O(N) discovery assertion, or competing proof.

## Exact local prerequisite and compact proof

SelmerBasic:20 defines IsTameGeneratorFor m B tau by tau in inertiaGroup G B and existence of a base uniformizer pi and nonzero algebraic y with m*y = ofBase(pi), unitsRep tau y - y = rootPowHom(Omega,m)(1), using additive notation for multiplicative units. SelmerBasic:26–30 proves existence, with embedded number field K, profinite Galois action G on Omega over K, B above finite place v and m nonzero. The existence statement does NOT require m prime to the residue characteristic. Later tame-inertia rigidity has its own additional hypotheses.

Use multiplicative notation in the following manuscript-ready argument. Write ord_B for normalized rational order, I for inertia at B, and choose a base uniformizer pi of order 1 using DecompositionLocal:134–141. Choose y with y^m=pi in the algebraic closure, m>0. Its finite nonempty orbit S=I*y consists of roots of T^m-pi, hence 1 <= d=|S| <= m. Each z in S has order 1/m. Since inertia permutes S, the nonzero product w=product_{z in S} z is inertia-fixed. The existing integer-order lemma (DecompositionLocal:169–171; local extension order proof RUN153) gives

    ord_B(w) = d/m in Z,     1 <= d <= m.

Consequently d=m. The orbit contains every root of T^m-pi (the polynomial is separable in characteristic zero). In particular, with the prescribed primitive root zeta=rootPowHom(Omega,m)(1), zeta*y belongs to S. Choose tau in I with tau(y)=zeta*y. This proves the exact requested witness, not merely existence of some generator or of an element with an unspecified root ratio.

This is a human compression of TameInertia:49–69's orbit/index argument and SelmerBasic:26–30, not a new arithmetic theorem. It handles m=1. No normality of a stabilizer is required; the orbit product is fixed by permutation. The division above is in Q, never in a coefficient quotient. Retain the local-order theorem's hypotheses and base-uniformizer comparison: without integer order of inertia-fixed elements, the divisibility inference is unjustified. Do not infer prime-to-residue root rigidity or a tame quotient assertion when m is divisible by the residue characteristic.

## Two actual receivers

1. ComponentBound:109, inside exists_kolyvagin_cocycles (64 onward), invokes exists_isTameGeneratorFor Gal(Omega/Q) for m=ell^n at the fixed B above p. Instantiate with its same B and base Q; use the returned pi, y, tau together. This supplies the exact normalized root displacement used in the derivative construction. The remaining Jacobi-family fields, local congruences, global reciprocity and derivative/vanishing conditions are retained. ComponentBound:438 uses the complete derivative family, not just this generator. OddShaBound:127 uses the complete detector. RibetElement:206 consumes the odd length bound. The tail of this route is the authenticated RUN143 graph, not a new graph export.

2. ReciprocityLaw:174 independently invokes the same existence lemma in exists_isLaw with base K=maximalRealSubfield E and m=ell^r at the corresponding selected place. TrianglePrimes:63 uses exists_isLaw; DenominatorBound:98 uses exists_isPrimeTriangle, and :129 ribet_columns. Thus the shared generator supplier is independently required by the triangle route at source level. This is not a license to identify the places, base fields, or exponents of the two instantiations. A single conditional proof can serve both; both actual caller contexts remain. Keep the independent TrianglePrimes:31 generic detector.

## Actual checks and exact source anchors

23/23 source anchors checked in the eight pinned files below (line numbers, declaration/call anchors, and returned blob SHAs). DecompositionLocal additionally inspected at 134–141 and 169–171.

| Compact source path | Blob | Anchors |
|---|---|---|
| Lib/ClassField/Places/TameInertia.lean | 73d1e596cdb684fcd4eca9c934cb46434b250b73 | 49 exists_valuation_pow_inertia_index; 58 exists_inertia_smul_eq_of_orbit_subset; 66 exists_inertia_smul_eq_of_pow_eq |
| Lib/ClassField/GreenbergWiles/SelmerBasic.lean | 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e | 20 IsTameGeneratorFor; 26 exists_isTameGeneratorFor; 28 orbit call |
| Lib/Cyclotomic/Kolyvagin/ComponentBound.lean | 61d0f229eda03e81c8d89372f05f7444ca45b09b | 64 exists_kolyvagin_cocycles; 109 generator; 387 exists_detecting_points_component; 438 derivative family call |
| Lib/Cyclotomic/OddSha/OddShaBound.lean | 71e1148ba135da7530abe211af57ba8a0d63f195 | 69 exists_length_shaOdd_le; 127 component detector; 19 generic detector |
| New/Selmer/RibetElement.lean | 188eeb68d437bfa58bcc30042d4eee66c2111e18 | 36 rowBudget; 122 ribet_columns; 206 odd length |
| New/Selmer/ReciprocityLaw.lean | 7b82ced3dd3ff2be7eedbfa63f92f2f743093223 | 48 exists_isLaw; 174 generator |
| New/Selmer/TrianglePrimes.lean | b827965b6067ce391e85efd83fcc919fcd75848c | 24 exists_isPrimeTriangle; 31 generic detector; 63 exists_isLaw |
| New/Selmer/DenominatorBound.lean | 5889d96fe1a6ad7926e0df09a7d183232f91c534 | 98 triangle; 129 Ribet |

DecompositionLocal.lean blob 8d8afd07cba175e74c5d7f7b1794179509fc26ac. Existing local-order proof: math/2026-11-30_RUN153_C1_LOCAL_EXTENSION_EF_ORDER.md, blob 59f751a1a74e04af134968cbb0b62c81a38523d8. Reproduce source checks by fetching each exact pin, comparing blob, and inspecting the listed lines, not by counting names from a different revision.

Actual job listing reconfirmed 6/6 completed-success historical jobs across native endpoint run 46167991747 and literal graph run 46437806433. No fresh Lean execution: no lean/lake in available local runtime. No new graph scan, native replacement, or new kernel PASS. No source lines deleted. Original accepted native artifacts, original axioms and all remaining human obligations preserved. Do not equate prior successful native execution with independent completion of this human reconstruction.

## RESUME HERE

Formal audit: check the orbit-product integer-order inference against DecompositionLocal:169–171 and the exact SelmerBasic:20,26–30 contract, then check its distinct instantiations at ComponentBound:109 and ReciprocityLaw:174. On acceptance, editor may reference this one supplier at both callers without introducing a parallel manuscript or deleting unproved premises.
