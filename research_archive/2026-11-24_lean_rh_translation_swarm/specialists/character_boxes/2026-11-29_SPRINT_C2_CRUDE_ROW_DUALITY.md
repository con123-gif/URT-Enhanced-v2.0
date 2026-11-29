# 29 November sprint — C2 crude-row duality at the existing paired first-height caller

**Status:** source-linked human derivation of the coordinate/Gram-norm bridge inside `Data.crude_rows`, conditional on its actual upstream representation, period and short-spanning suppliers. No new Lean theorem, no new dependency retirement, no independent RH proof. Insert into the existing C2 manuscript paragraph; do not create another terminal branch.

## Selection and scope

Read current ONE_EQUATION_MISSION, LIVE_PROOF_SPINE and LIVE_OBLIGATIONS, five URT checkpoints and lane protocols. Compact source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Frozen RUN109 remains unchanged. RUN131 common-family handoff is 871832a83b90428a2e6ded97cc4b54fc15e28c01. The new peer RUN107 handoff 2aa24f5bd39636103028eb47b82f3ce1c160fbd3 already specifies transporting accepted RUN106 geometry into the paired C caller; repeating that transport independently would duplicate work. Recomputed the live frontier: the quantitative crude-row bridge remains in C2 and directly feeds the first signed height. Of the local alternatives, bounding the inverse pairing matrix by its denominator adds a needless local valuation cost; exact field cancellation of the hook factor avoids that cost. Retain the archimedean hook factor. Reuse the short-spanning proof at integration/2026-11-26_COMPACT_SHORT_SPANNING_COLUMNS.md (blob 576e1b4f592a01ef3147eba7815b39fdef8fd9a6), rather than redo lattice transference. This is an adaptive choice with explicit rejected routes, not a complexity claim for proof discovery.

## Manuscript-ready argument (same data, same route, same scalar)

Fix D. Use the existing grid-period identity with surjective complex-linear r, and the one route from 0 to m with units c(vartheta), cost 2m^2, and final tidy data Phi(vartheta). Use the existing denominator N>0, N<=exp(x^99 b^2), simultaneously for all twists and eligible embeddings. The source chooses beta including the initial scalar alpha and a unit t with Associated beta (beta/beta); this is possible also if beta=0, since Lean's division by zero is zero. No division by beta as a nonzero number is assumed. Set epsilon=beta/beta in {0,1}. The integer h is hookNumber of the opposite weight at the actual ranks, strictly positive. Let q_W be card(WeylIndex(D.Y m,D.columnsY)), positive. For a short spanning grid form phi, use exactly the source's common nonzero scalar

    y_phi = (t * c(1) * h * N / q_W) r(phi).

Here t denotes the unit chosen in CrudeRows, not the numerical parameter D.t. Since r is surjective and the short phi span, these y_phi span the original principal form space. No twist-dependent change of basis is made.

The actual opposite-weight pairing A has integral entries. DualWeights constructs it as G' J, with G' the integral opposite Weyl Gram matrix and J the integral complementary-minor dual isometry. The dual-isometry, Fock-pairing and Gram identities supply an integral C with CA=h I; do not assume A is unimodular. The same source gives invariance under the two opposite representations, the algebraic-form coefficient identity, and, for each v, a w with Q'(w)=Q(v) and u^T A v=gramForm(w,u) for all u (Q and Q' are the corresponding squared Weyl norms). Its witness is star(Jv); the isometry and symmetry of G' give the norm equality. Retain the exact complementary-minor isometry and Fock identities as representation-theoretic suppliers.

At a class representative x write z_vartheta for the coefficient vector of (c(vartheta)/c(1)) iota_vartheta(y_phi) at x. Write P_vartheta,x(u,phi) for the end period of the source's delta-test form Xi(vartheta,x,u) paired with phi, with Phi(vartheta) fixed. The source's identity delta, using eta=h, reads for every test u:

    u^T A z_vartheta = h epsilon N P_vartheta,x(u,phi).       (1)

This is the exact identity after the original classIntegral/classSum/delta normalization. In particular q_W is already canceled in (1); it must not be charged a second time.

### Off-conductor integrality

Fix a rational prime p coprime to vartheta.levelNorm and its chosen embedding, and x integral above p. For coordinate i use the integer vector u_i equal to row i of C (as a test column). Its gauge at x is <=1 by the coordinate criterion. The delta form has gauge <=1 everywhere by weylGauge_deltaForm_le, and the original short phi has the same property for every prime and embedding. The fixed-level condition E in CrudeRows applies to these tests, so the common denominator theorem gives N P_vartheta,x(u_i,phi) integral at this embedding. By CA=hI, (1) is

    h (z_vartheta)_i = h epsilon N P_vartheta,x(u_i,phi).
    Therefore (z_vartheta)_i = epsilon N P_vartheta,x(u_i,phi).  (2)

Cancel the nonzero h in the characteristic-zero field **before** applying the norm. This proves integrality even when p divides h. Merely observing that h z is integral and then dividing by h inside the valuation ring is invalid; the exact equality is essential. Weak approximation moves any adelic point to one integral above p; rational equivariance and weylGauge_embFin transport the gauge unchanged, yielding the required global integralForms condition. Do not assume that p is coprime to the hook or that the inverse pairing matrix is integral.

### Uniform archimedean bound

Fix an arbitrary complex field automorphism sigma, and x. Put v=sigma applied entrywise to z_1, S=Q(v)>=0. Since c(1)/c(1)=1, this is the required untwisted row. Choose w by the dual norm identity above, so Q'(w)=S and w^T A v=gramForm(w,w)=S. In (1) choose u=sigma^{-1} applied entrywise to w. Since A has integer entries, sigma(u^T A z_1)=w^T A v. This avoids assuming sigma commutes with complex conjugation. The delta test has conjugate squared norm <=S at every point: the source's bound has a class-automorphism factor, which is exactly 1 by the actual chosen-level trivial-stabilizer hypothesis. The other form has squared norm <=exp(x^99 b^2) by the reused short spanning argument. The same end-level condition E holds. Apply endPeriod_le for the trivial twist, final tidy order 4m+2m^2, B_false=S and B_true=exp(x^99 b^2). Taking absolute values in (1), since |epsilon|<=1,

    S <= h N exp(x^200 b^2) sqrt(S) exp(x^99 b^2/2).

If S=0 the conclusion is immediate; otherwise divide by sqrt(S) and square, obtaining

    S <= h^2 N^2 exp(2 x^200 b^2 + x^99 b^2)
      <= exp(2 log h + 3 x^99 b^2 + 2 x^200 b^2)
      <= exp(x1^2 b^2).

The last inequality uses exactly the source's boxes_endWeightData_le (box count <= D.b1*D.r^4), hookNumber_le (h<=L^(3L) for the box bound L) and D.le_of_hasLogBound numerical budget; do not remove these hypotheses or claim an improved constant. Thus the same spanning y_phi satisfy both local integrality and the all-conjugate bound. No independent choice per embedding, prime, twist or C determinant.

At the paired first-height caller, retain the existing extension by d-N_rows crude rows and projection to the row space. Equation (2) adds no extra hook valuation term; the actual arch contribution per extra row is x1^2 b^2. The route's squared reciprocal costs still contribute 4m^2 D.t x^999 per extra row (existing CostsSquares proof). This is the same established overhead U=x1^2 b^2+4m^2 D.t x^999, not an improvement to U. The paired determinant, common fit theta, reciprocal second height, and final star remain the existing manuscript's argument. Here N is the common end-period denominator, not the number N_rows of selected independent rows.

## Source/evidence

All upstream paths below relative to grh-compact/src at the pin:
- New/Exchange/CrudeRows.lean (e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c)
- Lib/GLn/Dual/DualWeights.lean (733b85a1a0ea0d7998ae6d22434ef619c1f23579)
- Lib/Adelic/CuspForms/ClassReps.lean (ae1cca5dba16666224c91ff6a90eaaec2e1e5b33)
- Lib/GLn/SchurModule/Hook.lean (ab7abf3a41078f15118fab5fc04a07523a0c1c2f)
- New/Endgame/LongForms.lean (9eff36cf003ac398fbd24361e80e95a03d0b0e05); paired caller source fd3d545283ab85e01f9e74dbb7d5473808f87b1e.
- New/Exchange/CostOfSquares.lean (3842be43cd82966d3398d9929f72dd7667a62f4d).
- Reuse the actual grid-period, end-period and class-size suppliers, not a substitute toy matrix model.

Executed this run: 24 exact source-blob and literal anchor checks against four pinned files; 204 exact rational positive cancellation checks and 204 negative controls with p dividing h (h z integral but z not). Reproduction of arithmetic sanity check: for p in {2,3,5,7}, j=1,2,3, a=-8,...,8, let h=p^j. Verify h*(a*h)=h*a*h for z=(a*h)/h and z integral; separately z=1/p gives h z=p^(j-1) integral but z not. This is only a check of the cancellation distinction, not a proof of the native suppliers. No local lean/lake executable available, no new CI run claimed. Existing native RUN106 receipt 46232703813: 207860 reachable declarations, 8752286 edges, no missing and standard three axioms; relative parent 207837, removed 15, added 38, net +23. RUN119 receipt 46232195227 retained (207937 declarations); RUN106 transport into the actual paired C remains the peer integration task, not proven by this note.

Replay guard for the shared authenticated workspace (prepared, not executed):
```lean
import New.Exchange.CrudeRows
#check exists_dual_pairing_of_isHCParam
#check weylGauge_le_one_of_integralAbove
#check hookNumber_ne_zero
#check Data.exists_mul_endPeriod_mem_embValRing
#check Data.endPeriod_le
#check Data.crude_rows
#print axioms Data.crude_rows
```
Do not interpret these checks alone as a terminal audit. The quantitative end-period denominator, endPeriod_le, representation identities, short-basis application and CostsSquares remain explicit suppliers; no claim of new native closure or discovery of a shorter RH proof.

**RESUME HERE (single next action):** at the actual C2 crude-row caller audit the common N witness in Data.exists_mul_endPeriod_mem_embValRing against endPeriod_mem and the native endBranching/jet raises inputs, with the same D and all off-conductor embeddings. Supply only the manuscript delta and exact missing premises to integration; no alternate C endpoint. Preserve RUN109 and accepted descendants.
