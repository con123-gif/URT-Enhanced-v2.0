# RUN148 — shared Jacobi distribution: NO CANDIDATE for native subtraction

30 November 2026, after the 06:15 GMT sprint milestone. SOURCE-MATCHED local mathematical audit, no new Lean replay, no net source cut. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Scope and provenance

Manager 06:12 board e54dd29347470d784801c5351a6b9587203826bf assigns ONLY distribution, not the Stickelberger order proof (translator), Frobenius-to-inertia (finite-prime), or caller/graph audit (integration/kernel). Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine d4f50b658ece981798dafcab6991909968f59f9b, ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85. Read mandatory five URT checkpoints and binding directives; reuse RUN120_JACOBI_SHARED_CLAUSE_GATE.md 629e288766c9a91e32d216103c2bed176649bd4e and existing HUMAN_PROOF_COMPACT.md §6f (619ae01be98c32e053eef1c8bcd44ccddd0664e7), not a new competing derivation.

Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct read of grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf:
- 29–37 sum_floorDiff, 41–45 isOfFinOrder_of_norm_eq_one;
- 96–101 full uniform six-clause interface; 114–126 already pays torsion-range, equivariance, off-p unit, order and all-embedding norm; 127–132 principal-unit shift;
- 133–138 distribution, SIX nonempty lines including intro, FIVE core lines 134–138.
- LocalBasics.lean e84c602a3a319450901d7d889b00089477f85579, 21–24 place-over-prime bridge.
- ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b, 89 chooses D T V Q _ W; 114–120 uses D to derive exact derivative sum after applying X. Torsion distribution is required by the actual caller; merely equality of one valuation is not sufficient.

## Adaptive route and exact first obstructions

Work multiplicatively in Omega. For the SAME J, p prime, B above p, M>0 with M|(p-1), Mx=0, r>0 dividing M and gcd(c,r)=1, set
    U(x,r) = product_(b mod r) J(x+b/r) / J(rx).
All arguments remain M-torsion. At B, v_B(U)=sum_b floorDiff_c(x+b/r)-floorDiff_c(rx)=0. First candidate: terminate with this one-place computation and complex norm 1. Reject: finite valuations at other places over p are not determined by one chosen place. Concrete negative control below.

Propagate via the ALREADY PAID equivariance: if A=sigma B, put a=cyc_M(sigma^(-1)) represented by a unit mod M. Then sigma^(-1) U(x,r)=U(a*x,r): multiplication by a permutes b mod r because r|M. Hence v_A(U)=v_B(U(a*x,r))=0. This uses the same M, not a fresh Jacobi family or an assumption that arbitrary Galois automorphisms commute with complex conjugation. At A not over p, each factor is already a unit, so U is a unit. This merges all finite-place obligations with the existing uniform floor identity rather than invoking extra Gauss-sum mathematics. Recompute remaining obligations: one all-embedding norm and Kronecker, both paid by earlier fields/the existing lemma. Since |tau J(y)|=1 for every complex embedding and every relevant y, |tau U|=1. Kronecker yields torsion, exactly the first clause of exists_jacobi_family.

Second candidate: replace norm-to-torsion by unit status only. Reject: (1+sqrt(5))/2 is an algebraic unit (inverse = itself minus 1), hence all finite orders zero, but real norm >1 and not torsion. This is a counterexample to weakening the FINAL criterion, not to the full Jacobi family. Anti-invariance under complex conjugation in a chosen embedding only is not enough without the all-embedding argument; the native 124–126 already uses the correct embedding-specific conjugation lift. Reconstructing that proof inside distribution increases code, not a cut.

Third candidate: dispense with coprimality by direct permutation cancellation. Reject: p=17, M=8, r=c=2, x=1/8; sum of floorDiff_c(x+b/r) is 0, floorDiff_c(rx)=-1. Thus the native order formula forces v_B(U)=1, impossible for torsion. This negative control lies within M|(p-1), Mx=0 and r|M, and violates only gcd(c,r)=1 among the distribution guards. The original floor-sum API is exactly sufficient.

The direct Hasse–Davenport product theorem is not an established replacement in the inspected compact source: GaussSums itself proves the quotient distribution up to torsion. No verified importable shorter theorem found in the inspected paths; importing/assuming the theorem under construction is not an accepted subtraction. A quotient-by-roots-of-unity reformulation merely relocates the finite-place and archimedean kernel proof. No literal positive-net complete patch including imports was established; therefore no dispatch and no retirement. The first obstruction to a simpler proof is the actual transport of zero order to ALL p-places, followed by the archimedean criterion. Both are already compressed in 134–138. The source is not claimed globally minimal.

### Explicit one-place obstruction

Let z=primitive eighth root of unity, K=Q(z), alpha=(2+z)/(2+z^(-1)). Norm_K(2+z)=Phi_8(-2)=17 and its conjugate has the same norm. Thus both numerator and denominator are integral with valuations supported over 17, and alpha is a unit away from 17. Every complex embedding has |tau(alpha)|=1, since tau(z^(-1))=overline(tau(z)). Mod 17, X^4+1 splits into distinct roots 2,8,9,15; the numerator and denominator residues respectively are (4,11),(10,0),(11,4),(0,10). Hence alpha has zero order at the prime labelled 2 (also 9), strictly negative order at 8 and strictly positive order at 15. Nonzero order rules out torsion. Extend the chosen places to Omega. This disproves single-place + off-p + all-embedding norm as a general torsion criterion; it does NOT contradict the original uniform equivariance and floor identity, which pay the missing transport.

## Actual verification and reproducibility

Executed JavaScript directly on pinned connector source and exact small integers. First attempt had incorrect anchor 125 for j(-t); corrected to 126, no source changed. Final 22 assertions passed: blob and 16 line anchors, four residue roots, residue pairs, absolute norm 17, coprimality counterexample and core line count. To reproduce, split fetched GaussSums content on newline, assert one-based anchors (29 sum_floorDiff, 41 isOfFinOrder_of_norm_eq_one, 96 exists_jacobi_family, 97 IsOfFinAddOrder, 98 galUnitsRep, 99 floorDiff, 100 q divides p-1, 101 principalUnits, 118 forall₂_and, 124 exists_smul_emb_eq, 126 j (-t), 134 isOfFinOrder_of_norm_eq_one, 135 exists_smul, 136 ordRat_smul, 137 sum_floorDiff, 138 toMul_sub). Enumerate t=0..16 with (t^4+1)%17==0, find inverse s with s*t%17==1 and form (t,(2+t)%17,(2+s)%17); assert exact table above and 2^4+1==17. Define f(c,j,M)=floor(c*(j mod M)/M)-floor(c*((-j) mod M)/M) with nonnegative residues, assert f(2,1,8)+f(2,5,8)==0 and f(2,2,8)==-1. Assert five nonempty lines 134–138. These finite checks corroborate controls/anchors, not Lean verification or universal proof by testing.

Direct RUN109 46167991747 receipt: jobs 141049757839, 141049807770, 141054376890 completed/success. RUN119/RUN132 successful 9/9 joint receipts from manager/integration (not independently replayed here). No new native compilation, exact graph cut, or O(N) general proof discovery claim. Manager's 06:12 deadline snapshot: canonical conditional draft 7297 words at editor intake, no independent ten-page proof; A1–C3 OPEN, D/E conditional, original Main and independent human assembly OPEN; 76149 original vs 81138 alternate code lines, zero verified net subtraction. No changes to baselines, workflows or canonical manuscript.

**RESUME HERE:** report NO CANDIDATE to manager/integration; retain the original six-clause supplier and actual five-line core. At next cycle select the next distinct board-assigned root-reachable supplier; do not reopen this transport or the already audited character assembly unless a literal positive-net replacement is supplied. No new CI registration.
