# RUN137 — all-letter cut Frobenius walk and the four safe pairs
29 November 2026. Manuscript-ready conditional human reconstruction at the existing C1 caller, not a native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board bfae45a4a063c949c8454adab05087e54297be9c, 23:12 assignment, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine cb0ac00cf5e862c0e3a61821d2b2bed5c31fdab1, ledger 4945b9182833599bd3a13e3690ca48954be2ae3e, RUN136 8026c671. Five lightning checkpoints consulted; no repeated integer/colength tests or alternate wrapper.

## Actual caller and notation
Direct pinned source reads: New/Lift/FewLowJumps.lean a86b9c32285a38ddc23f0debec7484c93e21e229:148–163; New/Lift/LongGap.lean a94786663aac435dfdc1ec846046c87f00ddad141:69–100,208–309; New/Lift/CupProductBound.lean a5dfa3dc1372433af295f751c4bd4917ed3e323c:60–67,80–122; New/Lift/ExponentLattices.lean 0549f09387b53f33790c7af7fc923fa71ca347dd:127–128,170–172; Lib/PadicHodge/WachGamma/KisinModuleDefs.lean 344ef024f5ddaee84ab62c0753b8beafbfd602cb:198.

In FewLowJumps take P:T.SidePairing S, every letter a cut, l=1, Q_i iff epsilon_i=+1, e=e'=kappa=E=0. Use the SAME chosen points A_i (T, over c), B_i (S, over d in V), C_i (third side over 1) from RUN136; no new point choice. Write j=letterFrob^{-1}i, bar A_i=phi A_j, bar B_i=phi B_j. Denote own exponents F_i,O_i and depths D^T_i,D^S_i, third exponents Z_i, exactly as RUN136. For any exponent function f write Sh_b f(a,u)=b if a=0, otherwise f(a-1,u); at a>=1 the relevant jump is in letter j.stepBack(a-1)=i.stepBack(a). LongGap 218–227 transports each point with own exponents Sh_0 and depth Sh_1. It does NOT transport both with Sh_0. stdExponent(1)=0 at a=0, -u above. Use the native strict exponent tests and antitone Z (no nonnegative relaxation).

The walk in 280–293 now needs no distance search: d_top=0, d_bottom=1, d_Q=0 on Q and 1 otherwise. Put x=sum_i A_i, y=sum_i B_i, w=sum_i W_i with W_i=A_i on Q, bar A_i otherwise. By permutation reindexing phi x=sum_i bar A_i and phi y=sum_i bar B_i; phi commutes with sums. Each bar point has the SAME projection at i as its unshifted point by LongGap 218–221. Summing letter projections gives x,w over 1 tensor c and y over 1 tensor d. Thus the three projection premises of CupProductBound.of_isSafe hold at exactly the original E=0.

## Four safe pairs, one shared mechanism
The four exact premises of CupProductBound 85–87, at each i, are
(I) (gA_i-A_i, g(hB_i-B_i));
(II) (W_i-A_i, gB_i-B_i);
(III) (gW_i-W_i, g(bar B_i-B_i));
(IV) (bar A_i-W_i, gbar B_i-bar B_i).
Here g,h range over the original Galois monoid; do not identify them. Use two existing rules LongGap 244–267: for one deep point, its Galois difference divided by zTauUnit has the depth and zero projection; differences of two points with equal projection have the pointwise minimum of their own exponents (208–216). The safe theorem places zTauUnit on either side, then Galois transport on the other argument keeps its exponent/kernel conditions. For II and IV use its second conclusion (zTauUnit on the S difference); signs of kernel differences do not affect smallPart. Same-letter ordinary tests use Z_i and min(-opposite jump, opposite own exponent). The leading tests use the appropriate shifted third exponent and the meet of own exponents of the resting side.

I, both signs: hB_i-B_i has zero projection and own exponent O_i by Galois stability (ExponentLattices 170–172). Weaken to min(-v,O_i) on S jumps v. Apply ordinary T at i with C_i. This does not require an independent depth assumption on h.

If Q_i=true:
II is zero.
III: W_i=A_i; bar B_i-B_i has exponent min(O_i,Sh_0 O_j). Apply leading T at i, with third C_i (r_T=0) and this exact meet.
IV: bar A_i-A_i has exponent min(Sh_0 F_j,F_i); S deep point is bar B_i and third bar C_i. At a>=1, leading T gives F_i(a,u)>=-u. Therefore min(Sh_0 F_j,F_i)>=Sh_0 min(F_j,-u) there, so the ordinary S test at j transports directly. At a=0 the meet is 0 since leading T gives F_i(0,u)>=0, shifted third own exponent is 0 and shifted S depth is 1. Strict total 1>0. Apply the safe theorem's second conclusion to this kernel difference and the Galois difference of bar B_i.

If Q_i=false:
II: W_i=bar A_i. Apply leading S at i with third bar C_i (r_S=1), resting T meet min(Sh_0 F_j,F_i). The second safe conclusion gives the needed orientation.
III: W_i=bar A_i; resting S meet min(Sh_0 O_j,O_i). At a>=1, leading S gives O_i(a,v)>=-v; hence this meet is >=Sh_0 min(O_j,-v) there. Apply ordinary T at j transported to i with third bar C_i and shifted T depth. At a=0 leading S gives O_i>=0, so meet=0, shifted third own=0, shifted T depth=1. Again strict total 1>0.
IV is zero.

The two transported ordinary cases are identical only AFTER exchanging the side and retaining its actual leading premise; they must not be merged across different signs or jump windows before this check. No assumption that epsilon_j=epsilon_i. Third antitonicity is preserved by Sh_0.

Finally each difference remains in its letter part. For i!=j the Witt pairing of those parts vanishes: both sides' zeta multiplication is self-adjoint for the pairing, so the mixed term is annihilated by the difference of distinct Teichmuller units, which is a unit (LongGap 91–100). Consequently the pairing of sums is exactly the sum of same-letter pairings, and smallPart is closed under addition. Summing (I)–(IV) therefore supplies the four global hypotheses of the ORIGINAL ScaledCupBounds.of_isSafe, with no increased scaling. This completes the walk/assembly exposition conditional on the original point and local safety primitives; it is not a proof of the cup-product coboundary theorem itself.

## Adaptive selection and remaining mathematical suppliers
First attempt a uniform ordinary-cut argument for the two nonzero transition cases; it stalls because the meet of shifted and unshifted own exponents need not dominate the ordinary threshold. Recompute after using the leading standard-exponent premise: the transported ordinary case then works at all a>=1; the inserted level closes by the depth-1 versus own-0 distinction. The two local transition obstructions are resolved by the SAME mechanism; the other two nonzero cases use the already established leading tests, no new period-ring theorem. Dropping the leading guard fails abstractly (F_i(0,u)=-1, shifted own 0, shifted depth 1, third 0 gives total 0); using Sh_0 for depth fails even with guard. These are direct algebraic negative controls, not claimed executed Lean or arithmetic regression suites. The general nearest-cut search is unnecessary at this caller; do not remove the general native theorem or its consumers.

Native verification: direct job list reads this cycle of 46167991747 and 46292558378, each pick/run/record completed success; prior accepted receipts retained. No new Lean build, rh_scan/rh_prune or graph replay; no new numerical suite per manager, no source/graph cut. Human audit only; URT navigates, no O(N) general proof discovery. OPEN: LongGap 244–259 (strictness, Hodge pairing into tate lattice and tau/smallPart), 218–227 (Frobenius period-ring transport), and CupProductBound 89–122 (smallPart-to-continuous-coboundary descent). Other C1 suppliers remain OPEN. No independent RH completion.

RESUME HERE: at LongGap 244–259 derive the precise local safety interface, tracing the strictness and Witt pairing exponent target 1-Sh_0(Z)(a,-v-1) into the tate-lattice tau/smallPart step; isolate the exact remaining primitive rather than redoing the walk. HANDOFF editor/manager: replace only the all-letter walk placeholder using the four pairs above under the retained premises.
