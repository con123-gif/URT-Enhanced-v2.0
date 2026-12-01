# C2 — literal deformation receiver cost gate (no native patch)
1 December 2026, character boxes. Source-matched cost/blocker, not new theorem or verified compression. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: manager board c2dcd607840e640e9e25053b457826189900a02c (02:12), spine 137620155b2b9b4e45639785c1cd7b5c89046c2a, ledger 874edb0b4fdac904b7131bfd6368184643939c2b; read latest mission, pinned sprint 6369213f and lightning 915f23be and five checkpoint files, root AGENTS, SWARM_PROTOCOL, HANDOFF_QUEUE, EXPANSION_15_LANES. Previous deformation candidate a0963b3548200e147f1e4abce3120d46988ae369 remains pending independent positivity audit; do not self-accept. Follow board's literal in-place dimension receiver task; no reopening shared parameter theorem or duplicating translator theta multiplicity-one.

## Exact matched costs
Read full compact Lib/Shimura/Deformation/DrinfeldLifting.lean (f1c25ba3a3888e19dbf558aeb1b116c3ed5f6daa), TangentBound.lean (e913ea6c0867b2412b82cee67db9bd64734af60e). Reuse integration/RUN157_MATCHED_REVERSE_CACHE_STAGE.mjs comment-aware lexer (eed3a0476621f65b78029c41de7ab995d117e64e), lex whole source before slicing. Inclusive windows:
| D lines | Count | Required scope |
|---|---:|---|
| 34–40 | 7 | unchanged signature: good place, full lift, all local k-algebras, naturality, semilinearity, tangent vanish, separation over finite tests |
| 41–66 | 26 | finite kernel ring, universal point, localization, tangent and same tau |
| 67–70 | 4 | dual functional and normalization of other hypotheses |
| 71–78 | 8 | principal ideal, power basis, nonzero tangent coordinate |
| 79–82 | 4 | lifts of all tangent vectors |
| 83–91 | 9 | quotient field F, cardinality, strict exponent range |
| 92–94 | 3 | product-linear-map dimension receiver |
| 95–106 | 12 | leading divisibility induction, scalar/additive power test |
| 107–110 | 4 | finite-test decomposition and separation |
| 67–106 | 40 | candidate window retaining setup and final receiver |
| 67–110 | 44 | entire post-tau suffix |
| 34–110 | 77 | full theorem including signature |
| 20–27 | 8 | separate exponent theorem; no deletion credit |

With matched RH-only comparator 76144 lines, strict positive local saving requires <=43 replacement lines for 67–110, or <=39 for 67–106, including any helpers/imports/other new costs. If retaining lines 71–78 and 83–91 in the 40-line window, only 22 lines remain for the rest, including retained normalization from 70 and the replacement dimension map. Whole-theorem replacement preserving signature allows <=69 body/helper lines. Equal counts are zero saving; no cosmetic packing. No candidate actual line count because no literal elaboratable candidate established. No speculative credit for 20–27; shared callers would need audit.

## Adaptive attempt, exact blocker and retained route
At 66 we have the same tau, not a new coordinate per test. The prior human proof replaces dual annihilators and tangent lifts by leading coefficient extraction from the existing PowerBasis at 74. First attempt: use its coordinate linear maps and a universal comultiplication on B tensor B. This needs actual local-ring instance and a representable sum map into the tensor algebra, polynomial substitution/leading-degree comparison, plus the exact product dimension map. These are not discharged merely by the human identity; no literal Lean proof within the budget available. Backtrack to already available fac, hdiv, pb, hs, rho and mem_powers_card_of_isLinearMap_pow instead of importing a second Hopf algebra framework.

The exact bridge needed for that lower-cost route is the filtered substitution coefficient equality: for a map phi:B->B with phi(tau) congruent to a*tau modulo (tau^2) and v in (tau^i),
    phi(v) congruent to a^i*v modulo (tau^(i+1)).
Indeed v=tau^i*g, phi(g) congruent to g modulo (tau) because the map respects augmentation, and (a*tau+tau^2*h)^i congruent to a^i*tau^i modulo (tau^(i+1)), by the binomial formula. This identity is valid also when tau^(i+1)=0. The hypotheses are obtained in the existing context from fac z, hdiv and hs; for y with tangent Z(a), the representing map phi has s(phi(tau))=a*s(tau), hence phi(tau)-a*tau lies in (tau^2) using the principal augmentation ideal twice and s(tau) nonzero. In the power basis, for i below nilpotence index, the identity transports the i-th coordinate of v by a^i, provided all lower coefficients vanish. Thus applying it to rho a+rho b and c*rho a, plus naturality, gives the source's existing field-linear power test rather than introducing a new exponent theorem. This is the same proof mechanism already paid by the native key at 97–104, not a new independent mathematical result. Exact unpaid *native* bridge for a coordinate patch: construct the coordinate-linear map from pb.basis and prove this substitution equality in the actual localized algebra, including its index transport and vanishing of coefficients below i; then replace 67–106 without increasing total cost. Merely writing a helper with that statement does not pay it.

Recompute after identifying this shared identity: direct native dual proof already handles the substitution without constructing coefficient maps and a local tensor algebra. No verified shorter branch; retain original 40 lines instead of adding wrapper. No isolated new variant. Retain tangent_bound at 60–81 and its actual finrank_le_of_placeTorsion call at 73, separation proof at 81 onward. Reuse RUN139 authenticated incidence: tangent_bound -> finrank_le_of_placeTorsion -> exists_param_pow_card_eq_zero -> exists_ker_parameter; all 57 selected named/helper records both-root live; no fresh scan or retirement. Human exposition candidate remains only conditionally derived and awaiting independent audit.

## Actual checks and status
34 fail-on-error JavaScript assertions executed against the retrieved pinned sources: 2 lexical states, 2 blob hashes, exact window vector [7,26,4,8,4,9,3,12,4,40,44,77,8], 19 source anchors (D lines 34,42,50,57,64,66,67,70,71,74,78,79,86,92,95,97,102,107,110), 2 T anchors (73 and 81), 8 strict/equality budget checks. Reproduce with count(a,l,r)=lex(a).slice(l-1,r).filter(x=>x.trim()).length; for (old,fixed,max)=(77,33,43),(77,37,39),(77,7,69),(40,17,22) assert fixed+max=old-1 and fixed+max+1=old. Historical Actions job queries 46167991747,46232195227,46292558378,46437806433 each returned pick/run/record completed success (12/12 historical, not new checks of this candidate). No lean/lake executable in local PATH or elan bin. No new native rh_scan/prune/reduce/auto/frontier, no CI dispatch, no native patch, no verified net source reduction, no independent audit or RH closure. No changes to protected workflows, original sources or canonical spine. Local URT branch choices and merged hypotheses recorded above; no O(N) discovery or new benchmark claim.

RESUME HERE / HANDOFF manager: retain the existing native dimension proof; do not authorize a build without a literal <=39-line replacement of 67–106 (all costs counted). Await assigned positivity audit for human exposition, then follow next manager-selected distinct live supplier rather than repeat the same coefficient argument.
