# RUN125 — Shared chain and common-q caller junction (29 November 2026)

Status: manuscript-ready consolidation; source checked, not a new Lean proof. For editor/integration, retain the RUN132 selected route and all its open premises. No new replay or workflow change.

## Insert once in the human A section

Fix the actual D, the selected seesaw data, and the native jointly invariant finite tensor combination with coefficient function Ψ. The chain expansion (ChainValuation.lean, exists_chain_eq_sum) has one index i per tuple of level classes, and at each g takes the form

    chainComb(g) = Σ_i Σ_{x∈supp Ψ} Ψ(x) β_i(⊗_{j<m} Φ_xj).

If the stage size function N_j increases by at most r_j≥0 and initial size is at most B0, each β_i term has size at most B0 ∏_{j<m}r_j. This is the native finite-class expansion with stage freeness; use the shared freeness proof of RUN124 at the levels in question. Retain the actual joint invariance, class decomposition, jet matrices, stage-size inequalities and the initial size bound. The β_i witnesses may depend on the size functions and the datum; no identity of these witnesses across different norms is required.

Two consequences of this same expansion principle suffice for the selected callers:

* Archimedean: use N_j = square root of the Weyl squared norm after the selected complex embedding σ. The triangle inequality bounds the final size by |I| (Σ_x |σΨ(x)|) B0 ∏r_j, where I indexes the class tuples. Square only after this bound. The native class-count, coefficient-size and per-stage norm estimates give weylNormSq_Bmu_le (see the existing RUN64 derivation). In audit_common_q_short_only, the input is q times a short column: log squared size ≤ 2 log q + B. With B=D.budget, G=Σ_{p∈S} gain(p) log p, and S the actual nonsplit prime set, the native rational normalization and floor bound give log q≤B−G. Write H=mainHeight, R=remainder, L=logB. The native height estimate is heightPerRow≤H−mR+B. Thus the normalized output exponent is at most

      2 log q + B + heightPerRow + 2G + B
        ≤ H−mR+5B ≤ H−mR+LB.

  The gain cancels exactly. The final inequality uses the native logB scale guard and nonnegative budget. Apply the native good-projection norm inequality and span supplier. This is for twist 1, all required σ and the selected short generators, not an assertion about arbitrary integral columns.

* Nonarchimedean: use N_j(g,v)=weylGauge(...,g*d_j,v), with the actual shifted levels d_j and level-commuting modifications t_j. For primes coprime to the twist level, the good-datum coefficients are integral. The ultrametric triangle inequality therefore removes the class-count and coefficient-count factors altogether. For initial gauge ≤1 and r_j=p^{a_j}, the bound is p^{Σ a_j}; this is IsGoodDatum.gaugeLe_chain, not an additional estimate. Keep all standard-data, CM/jet/Hecke and level-commutation hypotheses. The level-N branch specifically retains the previously derived scalar bound N^{2mfb} and m stage bounds N^{fb}, giving N^{3mfb}. Do not conflate the archimedean and p-adic estimates, or require the same β_i for both.

## The one rational q serves BOTH local index callers

Use the normalization already chosen in the short-only statement. At every prime p put e_p=floor(allowedLoss(p)−gain(p)·1_{p∈S}), so |q|_p=p^{-e_p}. The prefix's required local threshold is β_p=ceil(gain(p)·1_{p∈S}−allowedLoss(p))=−e_p; the strict hypothesis β_p<gain(p)·1_{p∈S}−allowedLoss(p)+1 follows from the ceiling inequality. Therefore integrality of p^{-β_p} times the native output implies integrality of q times the same output, since q/p^{e_p} is a p-adic unit. The actual marked prefix index uses IndexDvd.sup over the selected translates; its loss is controlled by the translate count times the native index budget, not by multiplying that budget anew by the number of output vectors. Preserve its existing integral recombinations, local-place and coprime-twist quantifiers.

For the tail keep the same q and actual integralRamified inputs, not a new rational normalization. The selected RUN129/130 case split is ordered:

    p∈S:         J_p=jetCeil(p), C_p=loss(p)−gain(p).
    p∉S, p=N:    J_p=(ϱ+2)fa, C_p=3mfb.
    otherwise:   J_p=0, C_p=0.

The actual prime-gauge caller bounds the gauge of p^{J_p} times the output by p^{C_p}; the existing q-margin proof supplies C_p≤e_p. Hence q p^{J_p} times the output is integral. On a k-generator tail the scalar diagonal recombination costs k J_p log p; sum using the actual weighted-J budget ≤xB. The tail budget is kxB, not kB unless an additional bound is proved. Combine with the marked prefix using the existing nested-rank/index junction. No new assumptions may be inferred from this summary; the level-N Fourier direction, marked elementary divisors, actual q-margin and same-context rank/height integration remain subject to their existing proofs and replay.

## Evidence and adaptive selection

Source pin lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; mission 1bcc460bf4a9049ab7897dba26b610ab463236ec; live spine b55b97803890ff1bc33b99f66d3b693350c1d753; obligations 82cde4e8320b751e9972b5b0bebe4fccd3b8ada9. Read the mission's URT checkpoints and follow current consolidation sprint.

Actual source: New/Columns/ChainValuation.lean 19e853dfa8c645bfcdf3b3e21183f9b432620ef7 lines 299–335; LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547; TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48. Reused previous theta RUN64 archimedean derivation (11b88ad1), prime level-chain derivation (ac8374d8), ordinary gauge RUN72 (7023ef7b), RUN124 freeness (22680fd97c16a50b10b8fa74ddc38fe64095318e). Rejected redoing these separate arguments or adding an isolated freeness replay during the active shared replay; instead integrated their actual common-q consumers into one manuscript passage.

Connector source checks: all 16 textual anchors located across audit/2026-11-29_COMMON_Q_SHORTNESS_PREFIX_SPLIT.lean (8baecc7249749355a1d61be3a29bb2a7a1d2d090; normalization, weylNormSq_Bmu_le, heightPerRow_le, Int.floor_le, sum_allowedLoss_mul_log_le, Int.ceil_lt_add_one, IndexDvd.sup, Int.floor_neg), integration/2026-11-29_RUN129_ACTUAL_PRIME_GAUGE_JUNCTION.lean (82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c; three gauge calls, urt_prime_J, urt_prime_C) and integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean (8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a; weighted budget, actual margin, integral selected tail). These are text checks, not elaboration. JS bounded sign regression: for integers a=-100..100, b=1..30, check floor(a/b)=-ceil(-a/b) and ceil(-a/b)<-a/b+1. All 6030 passed; replacing the negative sign by positive rejected 5565 cases. Mathematical identity follows directly from floor/ceiling definitions, independent of test.

Re-read actual native endpoint run 46167991747 rc0 and older-family confluence 46232195227 rc0. Theta local run113.json records all seven checks passed but terminal/fullRH false. RUN132 stage ee77e557f4894bf9188dbb429eb29e411f559882 and shared runner bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4 already stage the chosen common-q substitutions. RUN132 state status path returned 404 this run; neither success nor failure inferred. No duplicate job, no new Lean execution, no retired theorem or new global audit claimed. Native baseline frozen.

RESUME HERE: editor may insert the single chain/common-q passage into the canonical A section; theta next inspect actual RUN132 receipt, trace any first failing caller to its precise premise, or audit the successful shared caller chain. Retain original graph and every unresolved primitive supplier. Do not claim a complete independent human RH proof.
