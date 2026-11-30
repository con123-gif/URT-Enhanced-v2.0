# RUN139 — C1 safe pairs give the continuous cup coboundary
30 November 2026. Manuscript-ready human reconstruction at the actual native caller, not a new Lean declaration. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 355f82df26d729ba819a6bd4dd269e0626b3dda9, spine 15d4770bc95aa38083e3d91d790166a2c5791e50, ledger 6292351650b581eea630a60fee6f5bba5e41c223. Read pinned sprint and adaptive URT directives and five linked checkpoints. Manager assignment RUN138 8af156a9 -> CupProductBound 89–122; actual LongGap 274–306 calls of_isSafe with the assembled points.

## Exact normalization
KummerChart.zTau is tau*k.z (KummerChart 104–105); zTauUnit is the unit in W(C^flat) of this SAME product (116–119), using primality of p in A_inf and neither tau nor z divisible by p. Letters 93 gives zTauUnit_smul by rfl. Thus RUN138's z*q(tau*Z)=(z*tau)*q(Z)=zTauUnit*q(Z) exactly: no unidentified unit ratio, quotient or extra power of p. Unit in W(C^flat) does NOT imply unit in A_inf. The latter distinction allows z to land in the Witt maximal-ideal image. Retain chart nonunit and frame hypotheses.

## One existing proof route: exact two cancellations
Fix the original chart subgroup G=Gamma', pairing P, modulus p^m and x,w,x' from of_isSafe, with projections p^e1 c,p^e1 c,p^e2 c' respectively. For the arbitrary topology in ScaledCupBounds retain the open embedding j. Write X,W,Y for the three Witt first components. Let b=p^e3 times the base-changed modPairing, T=Z/p^m(1), M=W(C^flat) tensor T, J=smallPart(m), iota(t)=1 tensor t. This J is an A_inf-submodule, not a W(C^flat)-submodule. Use equivariance under g and phi and the extension first-projection formula wittFst_smul. For g in G put A_g=1 tensor p^e1 alpha(c)(g), C_g=1 tensor p^e2 alpha'(c')(g) in the two kernel tensors. These are fixed by phi and satisfy A_gh=A_g+g A_h and C_gh=C_g+g C_h. Define D_g=gY+C_g-Y and D'_g=g phi Y+C_g-phi Y. All four original safe-pair hypotheses are exactly
  H1(g,h)=b(gX+A_g-X,g D_h) in J,
  H2(g)=b(W-X,D_g) in J,
  H3(g)=b(gW+A_g-W,g(phi Y-Y)) in J,
  H4(g)=b(phi X-W,D'_g) in J.
No choice of new points, no invariance assumption on X,W,Y.

Artin–Schreier–Witt (TateTwist.smallPart_spec) gives y in M with (phi-1)y=b(W,phi Y-Y). This is the native hd, not a solution to a Galois coboundary equation. Define the *same* expression as the native h_kappa argument, expanded using wittFst_smul:
  q_g=b(A_g,gY)-b(X,D_g)+(g-1)y.
Since phi commutes with G and fixes A_g,C_g, equivariance and bilinearity give
  (phi-1)q_g
   = b(A_g,g(phi Y-Y))-b(phi X,D'_g)+b(X,D_g)
      +b(gW,g(phi Y-Y))-b(W,phi Y-Y)
   = H3(g)-H4(g)-H2(g) in J.
Here D'_g-D_g=g(phi Y-Y)-(phi Y-Y). Therefore by the fixed-mod-J clause and J intersect iota(T)=0, there is a UNIQUE kappa(g) in T with q_g-iota(kappa(g)) in J. This uses no W-linearity of J. A second exact cancellation, using the two cocycle laws and delta(g->(g-1)y)=0, gives
  (delta q)(g,h)=g q_h-q_gh+q_g=b(A_g,g C_h)-H1(g,h).
Indeed the A terms combine to -b(A_g,ghY-gY); the X terms combine to -b(gX-X,gD_h); gD_h=ghY-gY+gC_h. As J is G-stable, subtract the three representative errors and use J intersect iota(T)=0. Hence
  delta kappa(g,h)=p^(e1+e2+e3) modPairing(alpha(c)(g), rho'(g)alpha'(c')(h)).
For e>=e1+e2+e3 multiply by r=p^(e-e1-e2-e3); keep the SAME modulus and points. No extra scaling and no division of a torsion class.

## Continuity and restriction-to-global (not merely algebraic coboundary)
NearOne equals nhds 1 under the supplied open embedding j. The crystalline-cocycle continuity lemma (CocycleContinuity 68–78) says cocycle values, including ordinary coboundaries of kernel lattice elements, are divisible by p^m near 1. Consequently A_h,C_h vanish in the *pairings* mod p^m near 1; not necessarily in the untorsioned input tensors. Apply the near-one clause of smallPart_spec to the linear map b(X,-) and Y; it yields b(X,hY-Y) in J near 1. Apply the same clause with identity on the torsion Tate module to y (the mod p^m cyclotomic action is trivial near 1), giving (h-1)y in J near 1. Thus q_h in J, hence kappa(h)=0 near 1. For fixed g, delta kappa(g,h) also vanishes near h=1 because alpha'(c')(h) is divisible by p^m. The preceding exact identity implies kappa(gh)=kappa(g) there. Hence kappa is locally constant everywhere, and zmodPowToUnits(r*kappa) is a continuous cochain on G with the prescribed coboundary. Merely knowing existence of a set-theoretic representative would not prove continuity.

The global cup is a continuous 2-cocycle: the cocycle laws and equivariance give the 2-cocycle identity; near-one p^m divisibility of both cocycles and of the ordinary coboundary of each fixed alpha'(c')(h) gives local constancy on Gamma x Gamma. Use the native coefficient module of algebraic p-adic units via the equivariant homomorphism zmodPowToUnits, as in GaloisLattices 62–65, not a claim that all units are p^m-torsion. Its cup class F is killed by p^m pointwise and restricts to zero on G. G is open (chart nearOne_le) and of finite index n prime to p (KummerChartExists 147–154). The continuous restriction/corestriction identity index_smul_eq_zero_of_resH2 gives n F=0 in H^2(Gamma,units). Bezout for gcd(n,p^m)=1 implies F=0. This is exactly CupBounds, hence ScaledCupBounds for every original topology. Normality of G is not needed. Keep the continuous Shapiro/transfer result in its compact-group, open-subgroup context; the native isLocalGalois_localFieldOf hj supplies the group setting. This establishes the caller under the named Artin–Schreier–Witt, continuity, and chart suppliers, not an independent proof of those foundations.

## Editor substitution (short)
At the four safe pairs keep the same x,w,x', modulus and chart. With b=p^e3 pairing, Witt first components X,W,Y, and extension cocycle terms A_g,C_g, set D_g=gY+C_g-Y and solve (phi-1)y=b(W,phi Y-Y). For q_g=b(A_g,gY)-b(X,D_g)+(g-1)y, exact expansion gives (phi-1)q_g=H3-H4-H2 and delta q=b(A_g,gC_h)-H1. All H_i lie in J=smallPart; fixed-mod-J and J intersect T=0 give unique representatives kappa in T and the scaled cup identity delta kappa=b(A_g,gC_h). Near-one smallPart and crystalline divisibility imply kappa=0 near 1, hence local constancy via delta kappa. Multiply by p^(e-e1-e2-e3); restriction/corestriction and the chart's prime-to-p index kill the p^m-torsion global class. No new loss. Retain original ASW, chart, continuity and transfer suppliers. Scalar normalization zTauUnit acts by tau*z definitionally.

## Adaptive choice / checks
First follow chart scalar definition instead of a generic unit-normalization theorem: discharged by existing rfl, reducing the frontier to the four-pair caller. At that caller reject trying to solve the Galois coboundary directly; the single existing phi-1 solution suffices. Expand q in the fixed context, then both residuals vanish formally; reuse the same fixed-part map for every g rather than choose more lifts. Remaining obstruction changes from coboundary algebra to named ASW and near-one primitive suppliers. Reuse transfer rather than open another global cohomology proof. No new branch retired. Executed exact symbolic bilinear expansion over Z (independent formal left/right symbols; distribute b across sums and collect coefficients): (phi-1)q-(H3-H4-H2) and delta q-(b(A_g,gC_h)-H1) each gave empty coefficient dictionary. Negative controls omitting H2 and omitting A_g in H1 gave respectively six and three nonzero formal coefficients. Reproduce directly from displayed expansions; these check signs, not period rings or Lean. No numerical sweep, graph scan, new native compilation, verified source subtraction or O(N) general proof-discovery claim.

Direct pinned source reads:
- New/Lift/CupProductBound.lean a5dfa3dc1372433af295f751c4bd4917ed3e323c, 58–122 (wittFst_smul and of_isSafe).
- New/Lift/LongGap.lean a94786663aac435dfdc1ec846046c87f00ddad141, 244–259 and 269–306 (actual calls).
- Lib/PadicHodge/WachKisin/KummerChart.lean 8c3d7ca027e653f9a125e0cec6fd477c5ce6f791, 104–119; Lib/PadicHodge/WachGamma/Letters.lean 236f8df0a5d35cfbc18a0a70797a8929b8fec41d, 93.
- Lib/PadicHodge/WachGamma/KisinModuleDefs.lean 344ef024f5ddaee84ab62c0753b8beafbfd602cb, 80–127 (smallPart, stability, ASW package).
- Lib/PadicHodge/BlochKato/CocycleContinuity.lean 5eff1d2845333289d7cb4dfb130c86630b92641d, 68–78; Lib/PadicHodge/WachKisin/KummerChartExists.lean f90f19a17f77be0aff920a5db18ae389d5898561, 147–154.
- Lib/PadicHodge/Herr/GaloisLattices.lean 06895c9ea5507db84c35375988d2e36acdb90788, 62–65,90–92; Lib/ClassField/GaloisCohomology/SylowReduction.lean 6382a7e01d1f673dbc87e663c195f05b6839abca, 58–97.

Fresh actual job-list receipts: frozen 46167991747 jobs 141049757839,141049807770,141054376890 and accepted 46292558378 jobs 141439225567,141439291679,141446926342 each completed success. Existing endpoints only, not replay of this note. Independent human RH OPEN; no native dependency removed.

RESUME HERE: subject to next manager board, audit the exact fixed-mod-smallPart and near-one clauses of TateTwist.smallPart_spec (KisinModuleDefs 100–127), in particular the integral Witt maximal-ideal phi-1 solver and residue representative (a.exists_frobEnd_sub_xi_pow_mul_eq); retain finite modulus and the actual near-one topology. Do not repeat the two cancellations or chart scalar. HANDOFF editor/manager: substitute the short paragraph into the existing C1 exposition, keep named primitive suppliers OPEN unless independently discharged. No competing manuscript.
