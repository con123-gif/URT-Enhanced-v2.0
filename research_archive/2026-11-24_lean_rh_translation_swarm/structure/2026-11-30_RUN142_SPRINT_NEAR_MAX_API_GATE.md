# RUN142 — original K in-place replacement gate, signed Gram API audit
30 November 2026, 00:24 GMT cycle. Source-matched algebra and executed exact complex-integer regressions; **no native replacement, no source subtraction**. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read current mission, pinned sprint/lightning/allocation revisions, five lightning checkpoints, live spine/ledger, manager 00:12 board, prior RUN141 and handoff/protocol. Manager requests smaller exact K body or documented API blocker; this is the latter, with a concrete algebraic comparison. Preserve all native fallback and source. 

## Exact gate at original caller
NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1: K declaration 32–35, use at 58–60, body 80–118 = 39 nonblank noncomment physical lines. No change to any of these. The order is injective into the integers, positive signs first; s_i in {+1,-1}; v*Sv=0; M=I-t vv*S; tau=2Re(t); 1-Re(t)||v||²=y-eta; y>1, 0<eta<=1/2; B>=2, original integer weight bound and holomorphic gap. Need upper triangular invertible b for this order, h in USign(s), M=hb and the same diagonal character estimate. RUN141 human pivot paragraph already supplies the mathematical factorization and character bound: do not duplicate in the live manuscript.

Adaptive route search:
1. Try an existing signed factorization interface. Pinned compact tree returned 1950 entries, not truncated. Inspect relevant files and source declarations; supplementary default-branch code searches for IsBorelMatrix, exists_orthonormal_mul, LDL, Cholesky, exists_unitary_mul_triangular_of_pos, principalMinor IsBorelMatrix, and Mathlib LDL, LU decomposition, leading principal minors, indefinite Gram Schmidt, cholesky. Searches not exhaustive and not proof of universal API absence. Every positive interface checked against pinned file, not search snippets.
2. Pinned Mathlib/Analysis/Matrix/LDL.lean:44–51,94–120 requires hS:S.PosDef. Compact SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a:65–77, exists_orthonormal_mul assumes HasLeftInv X but returns (Xb)* (Xb)=1, not S. Neither supplies signed congruence for mixed signature. Concrete feasible K datum S=diag(1,-1), v=(1,1), t=-1/2, y=9/4, eta=1/4: tau=-1, G=M*SM=[[2,-1],[-1,0]], det G=-1. G is indefinite; left multiplication SG=[[2,-1],[1,0]] is not Hermitian. Congruence cannot change inertia. Ordinary positive-definite LDL or orthonormalization, or just left-multiplying by S, is not a valid direct substitution. This is distinct from the previously tested missing-gap and zero-pivot controls. Splitting into two positive block decompositions would also require cross-block Schur elimination, diagonal pivot ratios and order transport; no supplied exact one-call API.
3. Compact ExpSurjective.lean deeeab7538decdb54fc968a3ca9d762ca75b94e8:82–102 supplies determinant/inverse/diagonal operations on an ALREADY triangular matrix. SectorBound.lean 8fa7e1889713067e4297a286360bbaf0def6660b:16,20–24,54–60 defines openOrbit and proves uniqueness given two factorizations or locally around an EXISTING factorization; 101–102 uses ordinary orthonormalization for signature 1. Cannot use these to assume existence at M. Pinned long source grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean 36ff48a8afb3a8bbfb0695a4175538148241e8b8:94–161 has the exact signed construction exists_unitary_mul_triangular_of_pos, but it is outside compact source, 63 nonblank non-line-comment physical lines (including declaration), uses the same explicit c, and does not include K's scalar bound. Importing it does not meet original-scope subtraction. No direct reusable exact signed interface found in inspected compact/Mathlib candidates.

## Remaining valid algebraic alternative — direct b, not another Lean overlay
Recompute resistance: rather than importing a stronger unavailable theorem, compare the direct triangular factor to the original inverse factor. Order coordinates i=1..n; P_i=1-tau sum_{k<i} s_k|v_k|², P_1=1, P_{i+1}=P_i-tau s_i|v_i|²; all positive by original guards, P_(n+1)=1. Set D_i=sqrt(P_i P_(i+1)). Let B0_ii=P_(i+1), B0_ij=-tau v_i s_j conj(v_j) for i<j, zero for i>j, and b=diag(D_i^-1) B0. Then the reciprocal telescope
    tau sum_{k<i} s_k|v_k|²/(P_k P_(k+1)) = 1/P_i - 1
holds even for tau=0 (no division by tau), since every summand equals 1/P_(k+1)-1/P_k.

For i<j, the (i,j) entry of b* S b is
    s_i s_j v_i conj(v_j) [tau² sum_{k<i} s_k|v_k|²/(P_k P_(k+1)) - tau/P_i]
  = -tau s_i s_j v_i conj(v_j).
For i=j it is
    s_i P_(i+1)/P_i + |v_i|² tau(1/P_i-1) = s_i-tau|v_i|².
Conjugate symmetry gives the other entries. Hence b* S b = S-tau Svv*S=M*SM. Nonzero diagonal gives invertible b, h=M b^-1 is in USign(s), and b_ii=sqrt(P_(i+1)/P_i) gives the exact RUN141 scalar estimate without changing any hypotheses. Gaps in the integer order cause no issue: use the actual finite sorted indices or telescope across skipped integers with unchanged P.

This exact direct formula eliminates the explicit inverse c from the HUMAN matrix factorization, but not the need to formalize reciprocal telescoping and ordered finite sums, square roots/casts, triangular inverse, and original diagonal-character transport. Original compact implementation already integrates these in 39 lines. No compiled smaller K body or measured source saving; direct formula is an optional check on the existing RUN141 human argument, not another chosen native variant. Stop additive coding here. Source-removal acceptance gate fails for every examined route; no proof dependency retired, no new CI registered.

## Actual exact regression and reproducibility
Connector JS BigInt computation, no Lean execution. Seven fixture families (complex entries as real/imaginary integer pairs, signs in coordinate order): 
- [(1,0),(1,0)] ; (+,-)
- [(1,1),(1,-1)] ; (+,-)
- [(1,2),(2,1),(2,-1),(1,-2)] ; (+,+,-,-)
- [(3,0),(0,4),(3,4)] ; (+,+,-)
- [(0,0),(1,2),(-2,1),(0,0)] ; (+,+,-,-)
- [(0,0),(0,0)] ; (+,+)
- [(0,0),(0,0)] ; (-,-).

For q=128 and r=-8..8, tau=r/q, set integer p_1=q and p_(i+1)=p_i-r s_i |v_i|²; retain all p_i>q/2. Define integer Gaussian matrix C=q B0 by C_ii=p_(i+1), C_ij=-r v_i s_j conj(v_j) for i<j. Put d_i=p_i p_(i+1), Q=prod_i d_i. For each i,j assert exact Gaussian-integer equality
    sum_k q s_k (Q/d_k) conj(C_ki) C_kj
      = Q [q s_i delta_ij - r s_i s_j v_i conj(v_j)].
For each i assert (sum_(k<i) r s_k |v_k|² q Q/d_k) p_i=Q(q-p_i). Executed: 111 retained cases, 883 full matrix entry equalities, 297 reciprocal telescopes; zero mismatches. Negative variants replacing s_j by 1 in strict upper C yielded 276 entry mismatches; replacing d_k by p_k² yielded 506 mismatches (cross-multiplied by extra product of all p_i). The tests cover nonreal complex coordinates, zero coordinates, both signs and tau=0; finite regression is not a Lean certificate.

Pinned source checks: four NearMaximum anchors at 32,94,102,118; three ExpSurjective at 82,91,102; two SpaceOperations at 67,69; three SectorBound at 16,20,101; three long Peaks at 94,113,250. All 15 found. Pinned Mathlib LDL file independently retrieved. Direct GitHub jobs API reread: baseline 46167991747 and same-q RUN132 46292558378, each pick/run/record completed success. No fresh kernel/mask replay. No O(N) general proof discovery claim. No other lane's sparse-tail assignment taken.

RESUME HERE: manager/integration should mark original-K in-place intake **NO CANDIDATE / NO SAVING** for this cycle; keep RUN141 human pivot proof, do not register a new build. Next URT action: obtain manager's authenticated marginal projection for the detection chain and select next nonduplicative root-reachable supplier (positivity already owns formal-degree tail). HANDOFF manager/integration/audit/editor. Independent human RH proof remains OPEN.
