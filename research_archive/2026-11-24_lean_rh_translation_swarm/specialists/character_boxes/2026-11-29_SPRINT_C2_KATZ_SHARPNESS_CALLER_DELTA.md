# C2 — Katz sharpness at the literal hC caller
29 November 2026, character-box lane, manager board 22:14 GMT. SOURCE-MATCHED HUMAN DERIVATION under original formal-parameter and Euler-addition suppliers; exact finite regression executed; no new native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint commit 6369213f644dce0fd862090490e048b4723ba17e, ledger 2eee97c796ed7e1ceba5a522203e419f63072293. Prior five-copy delta c2dab3c7ba7f2314a9fbddf4f6a53a9349d255db. No alternative native wrapper.

## Manuscript-ready insertion: KatzDivisibility.katz_divisibility_limit and GluedFormTheta 78–82
Fix the same CM lattice C with PrimeSevenModEight d, arbitrary prime p, and the original PadicPlace. Write O for the valuation ring of C_p, rho=nonsplitWeight d p, phi=taylorVia iota_p C.translatedWpDeriv, B=C.phiSeriesRing=O[[phi]] (substitution image); phi(0)=0. Put
    M_n=max_{0<=j<=n}|n! [z^n]phi(z)^j|_p,
    c_n=M_n/p^((rho-1/(p-1))*n).
The maximum exists over a finite nonempty set and bounds |n! f_n| for every f in B by integral coefficients and ultrametricity. It is attained by a power of phi in B. In particular c_0=1.

The integral Euler addition theorem gives phi(u+v)^j in O[[phi(u),phi(v)]]. Its u^n v^k coefficient has norm at most max_{a<=n,b<=k}|[u^n]phi(u)^a| |[v^k]phi(v)^b| by the same finite coefficient maximum (zero constants justify truncation). On the other hand that coefficient is binom(n+k,n)[z^(n+k)]phi^j. Multiply by |n! k!|, then take a maximizing j for n+k. Thus
    M_(n+k) <= M_n M_k,   c_(n+k) <= c_n c_k.
If the claimed sharpness fails at ANY fixed n, then c_n<1 (strict, since maximum attained), hence n>=1. Write k=tn+r, 0<=r<n; repeated submultiplicativity gives c_k<=c_n^t max_{r<n}c_r ->0. This replaces the summability intermediate in the original proof with a direct finite-remainder geometric estimate; includes c_n=0, for which every k>=n has c_k=0.

Use exactly the FIRST conjunct of C.exists_formal_parameter: e>=1, q=p^e>1, |varpi|=p^(-rho)>0, pi in O with |pi|<1, S,E in O[[X]], S(0)=0, S-S^q=X+pi E, and T in B satisfying T(varpi X)=varpi S(X), where integral series are identified with their images in C_p. For each k,
    |S_k| = |varpi|^(k-1)|T_k|
          <= |varpi|^(-1)c_k p^(-k/(p-1))/|k!|
          <= |varpi|^(-1)c_k.
The last inequality is Legendre's v_p(k!)<=k/(p-1), with norm p^(-v_p). Therefore |S_k|<1 eventually. Reducing modulo the maximal ideal makes S a polynomial P in the residue field, satisfying
    P-P^q=X.
Impossible: constant P gives degree at most 0; nonconstant P of degree D>=1 gives degree qD>=2, with no cancellation because qD>D and the leading coefficient is nonzero in the field. Contradiction. Hence c_n>=1 for EVERY n, so its attaining monomial supplies f in B with |n! f_n|>=p^((rho-1/(p-1))*n). No assumption on p>=13 or nonsplitness is used for this first conjunct; do not import the second, nonsplit normal-form conjunct unnecessarily. The lower norm bound on pi and S(0)=0 are retained in the original supplier but not used in this residue-degree contradiction.

At actual hC fix the same local tight frame and its one index i with |mu(i,x)|=1 for ALL x (TightFrameExists 90–92). For each multi-index a, choose f for n=|a| from the proved bound and substitute the SAME linear form l_i=sum_x mu(i,x) z_x. The resulting H is in the native multiPhiRing. By the exact multinomial coefficient formula,
    |[z^a] H| = |n! f_n|/prod_x |a_x!|
              >= p^((rho-1/(p-1))*|a| + sum_x v_p(a_x!)).
Use the previously established six-copy carrying of H by the SAME N. This is precisely HasLargeSplit N 6 a with the displayed lower bound; no new norm maximum, frame or global arithmetic witness. It feeds the existing split case hC(a)*hC(0) and the nonsplit residual factor hC(a), not a different branch or theorem. Preserve all original packing and scale conditions downstream.

## Adaptive route and residual obligations
At hC, a direct multinomial lower bound without Katz sharpness cannot be inferred from integrality alone; after obtaining the unit frame and exact coefficient factor, the remaining resistance is a single one-variable lower bound. Integral addition combines maxima without separate embeddings; normalized submultiplicativity turns any fixed bad degree into decay on all later degrees. Rather than translate summability machinery, use quotient/remainder geometric decay. The actual formal parameter then forces polynomial reduction, and the residue-degree contradiction closes that conditional seam. The alternative of using the nonsplit exponential normal form for every prime fails its own hypotheses; discard it for this step. Merge only the same p, place, phi, rho and N; propagate the bound to hC and no further than its actual callers. This is a human simplification of native mathematics, not a proved net source reduction or O(N) general discovery. Euler addition, monomial maximum and formal parameter construction remain explicitly cited original suppliers; independent human derivation/audit of their deep inputs and finite-part transfer remain OPEN. No native dependency retired.

## Exact finite checks (executed JavaScript, independent models)
1. BigInt factorials for n=0..24, p=2,3,5,7,11,13: check v_p(n!)*(p-1)=n-s_p(n)<=n via repeated exact divisions and base-p digit sum. 150/150 passed.
2. Integral formal-group model phi=(exp(lambda z)-1)/lambda with lambda=p^a, a=0,1,2. Compute integer Stirling numbers S(n,j) by S(0,0)=1, S(n,j)=S(n-1,j-1)+j*S(n-1,j). Then v(M_n) in the sense -log_p M_n is min_j[v_p(j! S(n,j))+a(n-j)], zero coefficient valuation infinity. For same six primes and every n,k>=0,n+k<=24, assert minval(n+k)>=minval(n)+minval(k). 5850/5850 passed. Model has integral addition phi(u+v)=phi(u)+phi(v)+lambda phi(u)phi(v); not an actual CM evaluation.
3. For p=2,3,5 and e=1,2 exhaust all coefficient vectors in F_p^5 (polynomials degree<=4). Construct P-P^(p^e) by adding a_i at i and subtracting a_i at i*p^e; reject equality to X. 6800/6800 rejected, including constants. As positive control, truncate sum_{j>=0} X^(q^j) through q^3 and check S-S^q=X modulo X^(q^3+1); 16584/16584 coefficients matched. These finite checks do not prove unbounded degree exclusion or CM integrality; those follow from the preceding exact argument.

## Direct source and receipt
- New/Curve/KatzDivisibility.lean 910b6f88933a9debb15df537fa834762f8da0723, lines 15–39, actual maximum, hc, decay and residue-degree contradiction.
- New/Curve/FormalParameter.lean 61130bd5600a2b1f1679cfe0a18123d2c458d425, CMLattice.exists_formal_parameter, exact first conjunct.
- Lib/General/Algebra/DepthBounds.lean 76c0218d912404747bba4f33b6261ddbf9e86d17, exists_monomial_max_norm_coeff, coeff_subst_linearSeries.
- Lib/CM/LocalHeight/EulerAdditionFormula.lean 1bf5479d1d6e25211a8e8c09394a78d3fa546ae4, translatedWpDeriv_add_mem_multiPhiRing, subst_mem_multiPhiRing.
- New/Curve/TightFrameExists.lean 4f2e76afa45ba54fe9040704b505b2da1865f2b4, 90–92 unit frame quantifier.
- New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e, 78–82 hC and following split/nonsplit callers.
- Directly reread actual RUN132 persisted status.json 0113addfc38a85722c7e958cffa2fbde04e62dbb, rc0 at 18:24:03 UTC, all three job conclusions success; no new native replay this lane. Preserve RUN109/RUN119/RUN132 and all graph/axiom evidence; no duplicate job. Original Main and independent human RH remain open.

RESUME HERE: check next manager assignment; at GluedFormTheta Data.depth_indicator_jet following hC and the existing packing combination, reconstruct exact finite-part transfer (exists_finitePart_of_isTightFrame to exists_heis_vacElem_eq_sum_modDatum, coefficient rename/product across 12 copies), preserving the same Q,t0, modulus and place. HANDOFF editor/manager: insert the geometric decay and residue-degree argument plus the exact hC multinomial estimate into existing C2 coefficient paragraph, replacing the Katz placeholder only; retain formal-parameter and Euler addition inputs, no parallel variant.
