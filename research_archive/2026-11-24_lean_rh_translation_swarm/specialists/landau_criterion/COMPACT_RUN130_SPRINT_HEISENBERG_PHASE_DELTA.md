# RUN130 — exact recentered Heisenberg phase and support at B3 caller
29 November 2026. Manuscript-ready conditional human derivation, source-matched; credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 15:14 GMT board explicitly assigns WeightPlancherel 202–220; mission, spine, ledger, protocol and five URT checkpoint files retrieved. Continues RUN129 dab56b0e505fd8474d5bfda2c95f15ec1ab46553 at the same caller, not an alternate theorem.

## Exact caller and recentering
Use all premises of Gauge.parseval_heisenbergMeasure_of_box, WeightPlancherel.lean 194–202. Write H(v,beta)=heisenbergElem a (v,beta), U=floorUnipotent a, L=GT(a+1), eta=heisenbergMeasure a, J=T.splitGram, I=inclMatrix for the floor a+1 coordinate block, h_J(X,Y)=star(X) dot J Y. Let B_l=F.upperPairing l k; let fw=simpleRootSum. Retain hk:F.IsPairingKernel(a+1) k d, unit xi and u, epsilon a natural number, the exact twist identity e for every s in U, and the pointwise support and size hypotheses o,h. In particular no assumption that d commutes with U. If the nonnegative integral is zero the conclusion is immediate; otherwise its a.e. U support gives m in U with Phi(m) nonzero and hence m in S. Choose the SAME witness s in unitriGroup(a+1) intersect GT a and q in unipotentBelow(a+1) from h(m). Factor s=t r with t in L, r in U, and write m=H(z,gamma), r=H(w,alpha), using BigCell 169–172 and the native parametrization.

For W=H(v,beta), the exact substitution in the two convolution rewrites is
    n(W)=r^-1 t^-1 W t r m = s^-1 W s m.
Indeed delta_r * eta = eta * delta_(r m) by the two Haar translations, and delta_t * eta = eta * delta_t. BigCell lintegral_eq_of_dirac_mconv_eq gives first r^-1 n r m and then n=t^-1 W t. Thus integral Phi d eta = integral Phi(n(W)) d eta(W). Normality under L and group closure give n(W) in U. Crucially,
    s m (s n(W))^-1 = W^-1.
This is exact as a group identity, not just after taking the horizontal coordinate. Therefore whenever Phi(n(W)) != 0, o places n(W) in S and the original h(m) supplies a nu in unipotentBelow a with u^-1 ((nu W^-1)-1)eStar(a) of size j. This is exactly the size premise of Gauge.lintegral_heisenbergMeasure_le. No new witness or rescaling of S.

## Phase at the actual recentered kernel
For sigma in L (theta_(a+1)-a.e.), write c=sigma n(W) sigma^-1. FloorGroups 154–156 puts c in U, hence both c^epsilon and c lie in unipotentBelow(a+1). The power identity sigma n(W)^epsilon sigma^-1=c^epsilon holds including epsilon=0. Applying Level.IsPairingKernel.law at floor a+1 to the integrand of hk.upperPairing_eq_integral_succ gives
    B_(a+2)(sigma n(W)^epsilon x, sigma n(W) y)
      = psi(g^-1[fw(d c d^-1)-fw(c^epsilon)]) B_(a+2)(sigma x,sigma y)
      = psi(xi fw(c)) B_(a+2)(sigma x,sigma y).
The second equality uses e on c itself, not on n(W) or on W. The order d c d^-1 and the subtraction sign are retained.

The horizontal projection of H is a homomorphism into the additive floor block (BigCell 144–146), so conjugation by r changes only its central coordinate. By the inverse and L-action identities (BigCell 138–146,211–218), the embedded horizontal vector of n(W) is
    X = t^-1 I v + I z.
The central coordinate may include nonzero skew cross terms; no claim that they cancel as group elements. The lemma simpleRootSum_conj_heisenbergElem instead makes the central coordinate irrelevant to fw(c):
    fw(c) = -h_J(X, orbitPoint(a+1,sigma)).
Since t preserves J, put V=u^-1 I v, Y0=u^-1 t I z and O=t orbitPoint(a+1,sigma). Then tX=u(V+Y0), so
    xi fw(c) = -xi h_J(tX,O)
              = (-xi star(u)) h_J(V+Y0,O).
This follows from the Hermitian first-slot scalar rule, not by replacing star(u) with u. The embedding transport is FloorGroups 181–184. It is the exact frequency and translation of RUN129's amplitude at WeightPlancherel 210–212. Integrating the a.e. equality using the existing hk integrability gives the exact complex identity
    B_(a+1)(n(W)^epsilon x,n(W)y)
      = integral psi((-xi star(u)) h_J(V+Y0,O)) B_(a+2)(sigma x,sigma y) d theta_(a+1).
This retains all phase information until after integration; the modulus can now be squared. Do not discard a sigma-dependent phase merely because it has modulus one.

## Propagate into the same integral, no repeated induction
Because r q lies in unipotentBelow(a+1) and t^-1(s q)=r q, the original size-i assumption on s q x supplies RUN129 amplitude support using t and s q, not t q x. Apply that amplitude bound to the output floorVolume(a+1) of size j with the native fibre budget, frequency -xi star(u) and translation Y0. Its frequency modulus is md(xi u) by the place identities. The majorant for Phi(n(W)) is C times the squared amplitude at V. The exact support identity above supplies the other premise of lintegral_heisenbergMeasure_le (FlatCharts 153–158), yielding the stated floor modulus, skew-fibre budget and exponent. Reuse RUN129's exponent comparison and RUN127's two actual residual kernels without another induction. The epsilon=0 caller at LocalTheorem 161–171 and epsilon=1 caller 436–449 use the same phase result but distinct twist and support witnesses.

## Adaptive choices and remaining frontier
Directly applying hk.law before conjugation fails because sigma and n(W) need not commute. Taking only the horizontal shift before the support step fails because h asks for an exact group product with its central coordinate. Choose the exact s^-1 W s m substitution; the support constraint becomes one exact inverse. Recompute the remaining obligations: central terms are irrelevant only to fw by the native simple-root identity, then unitary covariance reduces the whole phase to the existing one-slice amplitude; propagate into that caller once. Rejected replacing -xi star(u) by -xi u, omitting r in the substitution, or taking absolute values of the integrand before Fourier integration. No new native replacement, dependency retirement or general O(N) discovery claim.

Pinned source inspected: New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd (194–220); LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e (248–255); FloorKernels.lean 594b1553ed02ba5c074180fb32d0f5215918ad52 (upperPairing_eq_integral_succ); Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87 (127–146,169–172,211–222,356–395); FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac (151–156,181–184); FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 (mem_vecsOfSize_of_heisenbergElem,153–173); LocalTheorem.lean 671350f97491467f09b80eafa0df13685dd8ddc6 (161–175,436–449). Source-matched human algebra, not Lean execution; no rh_scan/prune/auto invocation or separate CI dispatch.

Native evidence actually read: frozen run 46167991747 API completed success; persisted 46275673409 status error/rc1 at 15:13:47 GMT, 924.84s. Retrieved URTNestedHybridFamily.log: URT_HYBRID_FAMILY_GUARDS_OK, urt_nested_short_basis, Data.urt_hybrid_family_of_sets and Data.urt_hybrid_star_of_sets each report only propext, Classical.choice, Quot.sound. Same-q log direct read 404; manager's authenticated artifact report identifies URTSameQRankFamilyJunction line 111:4 and sorryAx in two probes. Same-q span transport continuation status path 404 at check, not acceptance or failure. No terminal graph or retirement. Preserve frozen RUN109/RUN119.

HANDOFF editor/manager: insert the exact recentering, support identity and phase equation at the existing B3 sliced-Plancherel paragraph. Conditional on the native group laws, chart/measure and character primitives; no claim all B3 or RH is closed.
RESUME HERE: derive the central skew-fibre measure budget in FlatCharts 153–173 from Size.mem_vecsOfSize_of_heisenbergElem and skewMeasure_le_of_sub_mem at the same lintegral_heisenbergMeasure_le caller; retain the quadratic correction tau h(v,v), the u-scaling, and exact support, without reopening the phase or sliced Plancherel.