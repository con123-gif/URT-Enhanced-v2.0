# Adaptive cyclotomic valuation descent at the actual Selmer supplier
28 November 2026. Human proof candidate, independently executed exact finite model regression; no Lean replay or new RH closure. Pinned compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators for the native theorem. No historical novelty claim.

## 1. Follow the actual mathematical terrain, not a static ranking
Existing verified RH endpoint retained. The last joint-cut search selected C fit-family and reciprocal height. Reopened actual New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14, TwistForRows.lean (exists_mFoldTwist_selmerLengthLe), and RootsOfUnityPoints.lean (exists_root_of_unity_eval_large and exists_roots_of_unity_ellVal_le). The latter feeds the twist construction, not the CM derivative denominator problem. The actual primitive one-variable lemma requires finitely many integral polynomials of arbitrary degree, with Gauss norm at radius r >= y_k > 0; for all sufficiently large N and coefficient rings O there must be a p^N-th root of unity zeta with |F_k(zeta-1)| >= r*y_k simultaneously. Native proof uses interpolation, product over polynomials, divisibility of an interpolation error and a harmonic divergence across levels. We take the alternative route: factor each polynomial, count roots by valuation, then descend adaptively inside a single shell. This is a different proof of that existing degree-free supplier, not an independent proof of all Selmer machinery.

## 2. Valuation budget, with arbitrary polynomial degree
Normalize v(p)=1, r=p^-s, 0<s<1/(p-1), B_k=-log_p y_k. A feasible F_k is nonzero with B_k>=0 because its coefficients are integral. Work in an algebraically closed valued extension, factor F_k(T)=a_k product_i(T-alpha_ki), counting multiplicity. The radius-s Gauss valuation is
    G_k(s)=min_j(v(coeff_j F_k)+j*s)
          =v(a_k)+sum_i min(s,v(alpha_ki)).
Use min(s,+infinity)=s. This is multiplicativity of the nonarchimedean Gauss norm, already native input. G_k(0)>=0 and G_k(s)<=B_k, hence
    sum_i max(0,min(s,v(alpha_ki))) = G_k(s)-G_k(0) <= B_k.
Let t_n=1/((p-1)*p^(n-1)) be the valuation of zeta-1 for primitive p^n-th roots. Choose n0 with t_n0<=s. Let M_n count all alpha_ki with v(alpha_ki)=t_n across the family. Thus sum_(n>=n0) t_n*M_n <= sum_k B_k, independent of all degrees. For x=zeta-1 on shell n, the only possible excess over G_k(t_n) is from its roots on that shell, and G_k(t_n)<=B_k. For each such root let w_alpha(zeta)=min(s,v(zeta-1-alpha)-t_n), clipped at s; v(0)=infinity. If the sum of these clipped excesses across the ENTIRE family is strictly less than s then each individual excess is unclipped, and v(F_k(zeta-1)) <= B_k+s for every k.

## 3. Adaptive descent inside a shell
For an arbitrary alpha on shell n choose a primitive zeta_b maximizing v(zeta_b-1-alpha) (finite set). For every primitive zeta_a the ultrametric inequality and maximality imply v(zeta_a-1-alpha)<=v(zeta_a-zeta_b). Proof: if the latter is less than the maximum, equality holds by unequal valuations; if it is at least the maximum, the bound follows from maximality. Thus the clipped excess is bounded by the clipped excess of an obstacle at zeta_b-1 itself. Assign all M_n obstacles to these centers, with multiplicity. Fix primitive generator, write a,b as units mod p^n. Their quotient has order p^(n-k) if k=v_p(a-b)<n, and distance valuation t_(n-k); at a=b distance infinity. Let
    f_0=0,
    f_j=min(s,t_(n-j)-t_n) for 1<=j<n,
    f_n=s,
    Delta_j=f_j-f_(j-1)>=0.
The sum of the bounding clipped excesses at a is exactly
    P_n(a)=sum_(j=1)^n Delta_j * C_j(a),
where C_j(a) counts centers congruent to a mod p^j. Choose a mod p among the p-1 nonzero classes with fewest centers. Then at each step choose one of the p child congruence classes with fewest centers among the remaining centers. This is the local branching path: after each digit selection the remaining obstacle multiset shrinks, no fixed global ranking. Since children partition the parent, C_j(a)<=M_n/phi(p^j). Also Delta_j<=t_(n-j)-t_(n-j+1) for j<n, and Delta_n<=s. For j<n,
    (t_(n-j)-t_(n-j+1))/phi(p^j) = t_n.
For j=n, 1/phi(p^n)=t_n. Consequently the selected primitive root satisfies the exact sufficient bound
    P_n(a) <= (n-1+s) t_n M_n.
This derivation includes p=2 and n=1 (empty sum for n=1). No assumption that arbitrary algebraic roots are themselves cyclotomic points; nearest-center domination handles them. Strict inequality matters at the clipping threshold.

## 4. Pick a shell with low resistance
Choose N large enough, BEFORE seeing the polynomials or their degrees, such that
    s * sum_(n=n0)^N 1/(n-1+s) > sum_k B_k.
Harmonic divergence guarantees such N. Since sum t_n M_n <= sum B_k, there exists n in [n0,N] with (n-1+s)t_n M_n < s. Select any such shell, then perform the adaptive digit descent in §3. All F_k satisfy v(F_k(zeta-1)) <= B_k+s; zeta^(p^N)=1. Equivalently |F_k(zeta-1)|>=r*y_k. This establishes the native one-variable mathematical conclusion by elementary valuation budget and root-tree descent, with an explicit degree-free sufficient N. The only field-size requirement for the conclusion is containing the p^N-th roots of unity (factorization may be performed in its algebraic closure). Infeasible y_k>1 is vacuous. Empty family is trivial. This is a human replacement proof, not yet a Lean-verified replacement declaration. Factoring arbitrary polynomials may be computationally costly; no general complexity or speed claim.

## 5. Actual execution (local sandbox)
Exact Fraction Python /mnt/data/urt_cyclotomic_lightning.py, final SHA256 ddbac3db4ed50e94be9a852a0336a5601aaf51f8a98492e5c4a9b6c01efe6433. Run actual output:
distance_checks=23188, configurations=300, guaranteed_shells=299, successful_selections=300, unresolved_finite_budget=0, root_evaluations=721492, greedy_child_checks=3765, greedy_good=300, failures=0.
Tests: p=2,3,5,7 and several depths; exact cyclotomic distance distribution; random multisets of actual cyclotomic-root offsets over multiple shells with arbitrary multiplicities, monic polynomials represented by their factors. Shell choice by min (n-1+s)t_n M_n, then digitwise least occupied child. Direct exhaustive valuation comparisons confirm all greedy choices when guarantee holds, and all 300 test families happen to succeed. 721492 direct factor-distance evaluations versus 3765 child inspections are DIFFERENT operations, not a runtime or speedup comparison. General noncyclotomic-center and unbounded-degree validity comes from the proof, not the tests.

## 6. Next actual proof movement
At RootsOfUnityPoints.lean exists_root_of_unity_eval_large replace only the one-variable interpolation proof with the above theorem, using native Gauss multiplicativity and primitive-root valuations plus factorization over algebraic closure and finite nearest-center choice. Then retain the existing multivariate coordinate induction of exists_roots_of_unity_ellVal_le, which consumes this exact same theorem, including all m-th powers and monic auxiliary polynomials; audit the actual caller of exists_anticyclotomic_twist. There is no need to replace the already working coordinate induction to gain this reduction. No claim of transitive dependency removal until native original-type replay and full graph audit. Other Selmer existence and height suppliers remain required; no overall ten-page proof closure. This is a genuine alternative proof path through the terrain, not a static score or an imposed assumption.