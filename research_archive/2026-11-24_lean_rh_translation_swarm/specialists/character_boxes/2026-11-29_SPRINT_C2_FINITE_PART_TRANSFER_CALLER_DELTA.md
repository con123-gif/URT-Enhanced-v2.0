# C2 — finite-part transfer at the literal depth_indicator_jet caller
29 November 2026, character-box lane, manager board 23:12 GMT. SOURCE-MATCHED conditional human reconstruction, exact finite-model checks executed; no new native replay, no source deletion. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Sprint directive 6369213f644dce0fd862090490e048b4723ba17e, preceding Katz delta 0f488b775ee3c134be1d7926a09ba5781b19f4b3. Manager assignment is finite transfer, not the separate Separation/Filling task.

## Manuscript-ready replacement at GluedFormTheta 116–143
Fix the original D,m, nominal-weight interval, V=Hom(std rank 1,std rank 12). BEFORE the choice of modulus, prime or PadicPlace, choose y with T0=intVacuum(V)(finVec y) != 0, using exists_intVacuum_ne_zero. Write K0=gProd^(2*(f*12)), L0=prod_s depthLossInt(m_s), Q=K0 L0 and t=Q T0. These are the actual global witness and integer factors from lines 39–47; keep the native all-conjugate bound |sigma(t)|<=exp(f*m/k*b) and Q nonzero. Now fix the original modulus with ideal (conj piG), p, and embedding iota. The prior 12-copy packing gives exponents alpha_b, b in Fin 12, with sum_b alpha_b(s,())=m_s and
    prod_b N(alpha_b) >= p^(-forcedPart(p)-v_p(L0)+sum_s v_p(m_s!)).
No new packing or maximum. Define gamma(s,b,())=alpha_b(s,()). This gives exactly the required sigma-weight equality, not just total degree.

Use the same tight frame (w_i,c_i). Its monomial exponents are (c_i-3 e(alpha_b)_i,0,e(alpha_b)_i); 3 e<=c_i follows from the maximum's degree bound, hc and sum alpha_b=a as in lines 118–119. The original norm piG*conj(piG)=gProd, Omega0 lattice membership and area identity provide every premise of Parameters.exists_finitePart_of_isTightFrame. It gives one F in finitePart, with zero-translate jet product, all finite values |iota(F(finVec z))|<=1 and VacuumExpansion at delta=piG, N=gProd. Preserve the complete frame/CM hypotheses; this is an invocation of the original supplier.

Let ell(F)=[z^gamma]V.jetSeries(conj(piG)*jetScale)F. At zero translate the common scale in the frame formula simplifies to the original periodFactor S (line 129). Apply iota to coefficients. MonomialSection_eq then gives the exact series identity
    map iota (jetSeries F)=prod_b rename_b(Phi(alpha_b)).
Here Phi(alpha_b) is precisely the earlier monomial maximum times Theta, not a different local series. Each renaming injects into the disjoint variable block (s,b,()). Thus in coefficient convolution the ONLY tuple which can contribute at gamma has b-th exponent alpha_b: projecting the sum of renamed exponents onto block b forces it. No binomial or multinomial factor across blocks. Therefore
    |iota ell(F)|=prod_b |coeff_(alpha_b) Phi(alpha_b)|=prod_b N(alpha_b).
This replaces the explicit antidiagonal reindexing at lines 135–139 in the human text, with no replacement of its mathematical hypotheses. The within-block monomial/linear-substitution identities at lines 140–143 are still those of the native supplier.

Write J for VacuumExpansion.Index, u_j for its shift and h for its natural multiplier. The SAME expansion has #J=K0, piG*u_j integral, and for every complex-linear ell,
    sum_j h ell(rho(u_j)vac) rho(-u_j)F = K0 ell(F) vac.
Apply theta after rho(y), then multiply by kappa0^12. In the original finite translation convention, the resulting F-value factors are F(finVec(y-u_j)); equivalently read this step through Space.rho_finVec as in GluedFormTheta 124–127. They have local norm <=1 by the frame supplier. The shift integrality and SAME modulus ideal allow Staircase.exists_heis_vacElem_eq_sum_modDatum for each u_j:
    rho(u_j)vac = sum_x psi0(z_(j,x)) M_x,
where M_x=modDatum(std1,std12,modulus,1_x,vacVector) and every psi0 value has local norm 1 (finite-order character; FrameSections.norm_map_psi0). No averaging/dividing by #J in the residue ring. Applying ell and iota yields the finite-sum equality
    iota(K0 T0 ell(F)) = sum_(j,x) iota(h psi0(z_(j,x)) F(finVec(y-u_j)) kappa0^12 ell(M_x)).
By ultrametricity choose one pair (j,x) whose term has norm at least the norm of the sum. Since h is a natural number, its local norm is <=1 even if p divides h. All other multipliers except kappa0^12 ell(M_x) have norm <=1. Hence
    |iota(kappa0^12 ell(M_x))| >= |iota(K0 T0)| prod_b N(alpha_b).
The finite sums are nonempty; the strictly positive packed lower bound and nonzero K0,T0 also ensure the chosen indicator coefficient is nonzero. Crucially, we need not assume K0 is a local unit, nor choose a prime-dependent global witness.

Multiply by the norm of prod_s m_s! / t. Exact cancellation of the SAME K0,T0 gives
    |iota(kappa0^12 (prod_s m_s!) ell(M_x) / t)|
      >= p^(-sum_s v_p(m_s!)+v_p(L0)) prod_b N(alpha_b)
      >= p^(-forcedPart(p)).
This is the literal Data.depth_indicator_jet conclusion with gamma and x, for each modulus and place under the fixed nonzero t. It uses one orthogonality expansion and one ultrametric selection, not a second frame, a new modulus, an average of indicators or an additional local denominator. All conjugate bounds on t remain the original ones.

## Adaptive navigation / scope
At the 12-copy split the first branch was to bound the full translated theta sum directly, but this lacks a lower bound because of cancellation. The disjoint block restriction forces a unique coefficient product; after that deduction the remaining resistance is transfer to an indicator in the actual modulus. Reuse the exact VacuumExpansion, not an independent spanning argument whose coefficients may cost p-adic denominators. Expanding the shifted vacuum into finite-order phases allows the nonarchimedean maximum to select a term; only then cancel the cardinal factor against Q. Reject the shortcut that assumes K0 a unit or a predetermined indicator works. Merge only identical frame, modulus, p, embedding, gamma, K0 and T0. This is local mathematical seam consolidation, not O(N) general proof search or a verified net Lean subtraction. Original deep Appell–Humbert/theta realization, finite orthogonality, CM integrality, primitive frame existence, packing, uniform conjugate estimate, and exact source identities remain cited/OPEN for independent human reconstruction; no native dependency retired.

## Executed exact finite-model regression (JavaScript BigInt)
- 32 models, 12 disjoint blocks each with a degree-1 polynomial a_b+c_b z_b; a_b=(s+7b mod 9)-4 and c_b=(2s+5b mod 11)-5 (s=1..32, b=0..11). Here mod applies to the whole parenthesized numerator s+7b or 2s+5b. Iteratively multiply a sparse map, appending digit 0 or 1 for each new block. Independently recompute the product of prescribed block coefficients for every one of 4096 exponent vectors. 131072/131072 matched (including zero coefficients). Shared-variable control: [z](1+z)^12=12, not a single prescribed product 1.
- p=2,3,5,7,11; s=1..30; f=0..3. K=p^f(s+1), T=3p^(s mod 5), D=5p^(s mod 4), A=7p^(s mod 7), W=KTA. Split W into B=p^((s+f) mod 5) and W-B; select term of minimal valuation (zero has infinity). Check v(selected)<=v(W) and v(selected)-v(KDT)<=v(A)-v(D) by repeated exact integer division. 600/600 passed, including nonunit K,T. For each same model use terms pW,(1-p)W: first term fails target, second meets it, 600/600 negative controls rejected the fixed-first-term shortcut. These are exact arithmetic model checks only, not CM data or Lean replay.

## Direct source and evidence
- New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e:33–47,116–143; actual caller and exact normalization.
- New/Curve/FrameSections.lean 6bc331571971534045115e265473cfa148de9f14:82–126; unit phase and finite-part existence including the jet product and local integral values.
- Lib/Weil/Construction/ConjugateJetDefs.lean bdc5981f77f6b2e3f94b757118ea664a7a1a1f08:27–36; cardinal and universal linear-form identity.
- Lib/Weil/Lift/Staircase.lean 85b742026fe81e98b70d7750e17b0e99741c2a4e:147–166; same-modulus indicator expansion.
- Lib/Weil/Construction/FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4:61–112; actual analytic realization and orthogonality supplier.
- New/Curve/IntegralVacuum.lean c34fe7625b03009fbd5954ea00209b425ca603b1:48–49,74–98; global scaled vacuum and nonzero evaluation.
- Direct RUN132 GitHub API read: run 46292558378 success, updated 2026-11-29T18:24:32Z; pick, run (rh-compact-run132-rank-parser-20261129), record all success. No new native check or inner-log reread. Manager's original/alternate code scope 76149/81138 remains unchanged; no safe deletion accepted. Original Main and independent human RH OPEN.

RESUME HERE: after checking next manager board, reconstruct the next unresolved primitive in the actual depth_indicator_jet chain: the finite orthogonality sum in FockThetaFunctions.lean 98–112, tracing sum_shift_mul_shift and its exact quotient/normalization, without revisiting the indicator extraction or Separation. HANDOFF editor/manager: replace the final finite-transfer placeholder in the C2 coefficient paragraph with the unique-block coefficient product and K0 T0 cancellation above; retain the original realization, frame and orthogonality suppliers and all scope guards.
