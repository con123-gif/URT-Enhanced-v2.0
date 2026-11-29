# RUN128 — B3 weighted floor integral: one centered chart induction
29 November 2026. Manuscript-ready source-matched conditional derivation at the actual RUN127 weighted-contribution caller; credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager board 5c0a3d04df12b6f5857909f1339edf286ffc2c9c, spine 5951c3624c0fd12a950ca5db5f40b48f5ea73086, ledger f3f51831b1ffa0b5f49f6523f71385b82fd50082, RUN127 aac14e63e51bcb37fd466ab64306283feaca0ca7. All five URT checkpoints inspected. This does not replace the independent sliced Fourier theorem or close B3.

## Exact caller and notation
Gauge.lintegral_floorWeight_le, New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd lines 62–90. SAME level F, gauge Gamma, shape n=r+1, r=shape.rho, finite iota, native Place and Hermitian split form. Write u=F.g (unit, star u=u), s=F.volumeExponent, T=Gamma.positionsOfSize, Q_j=unitriGroup j, N_j=unipotentBelow j, H_j=ascConv heisenbergMeasure j, eta_j=heisenbergMeasure j, fl_j=F.floorModulus j u. Let
    B_j(g,y)=integral_Hj 1_T(g^-1 nu y) floorWeight(j,g,g^-1 nu y),
    P_j=product_{a<j} (fl_a c_place^{card iota} Lambda^{4600 n}).
The theorem is B_j(g,y)<=P_j for j<=r and F.IsNear j g, for every y; no near assumption on y. Retain all Gauge fields, measurability, nonnegative extended integral convention, and group decomposition/invariance.

## Normalize and center only when support exists
If xi*g=g0 in F.boxSet, xi in Q_j, decompose xi=gamma*n0 with gamma in the relevant floor group and n0 in N_j by exists_floorGroup_mul_unipotentBelow. The floor-weight invariance in the first variable, H_j invariance under N_j, and H_j Dirac commutation at gamma give B_j(g,y)=B_j(g0,gamma*y). This is a change of integration coordinates, not a claim that arbitrary Haar factors are probability measures. Hence prove the bound for box g and all y. At j=0, H_0=delta_1, weight=1, so B_0<=1.

Suppose the bound is known for j<r and consider B_{j+1}. If zero, there is nothing to prove. Otherwise H_{j+1} is supported on N_{j+1}; choose tau in N_{j+1} with x0=g^-1 tau*y in T using the nonzero integral witness. Right invariance of H_{j+1} permits replacing y by tau*y=g*x0. Let t=heisenbergElem j(t_vec,t_centre) and set v=inclMatrix*(t_vec). Write
    U(t)=integral_Hj 1_T(g^-1 nu*t*g*x0) floorWeight(j+1,g,g^-1 nu*t*g*x0).
Associativity/Tonelli give B_{j+1}(g,y)=integral_eta_j U(t). The order H_j*eta_j is essential. For U(t)>0 choose nu in N_j with x1=g^-1 nu*t*g*x0 in T. Then
    (g*x0)(g*x1)^-1 = t^-1 nu^-1 = (t^-1 nu^-1 t)t^-1.
Since t normalizes N_j, the first factor is in N_j. FlatCharts.conj_mul_inv_close_to_one (186–192) gives size 14 of u^-1 times the difference from identity. Its eStar_j column is exactly the support witness for lintegral_heisenbergMeasure_le at size 14 and scale u. No bound is imposed on unsupported t, and no single nu is presumed to work for all t.

## One chart majorant pays the whole new floor
Choose the SAME chart from Gamma.com(g,x0,0). Put O=F.orthonormalPart, J=T_form.splitGram, pi(v)=O^H J v, and
    W={w': (g^-1 O w', (g*x0)^-1 O w') in F.closePairs}.
The zero auxiliary matrix is permitted; this is the volume (second) clause of com, NOT the inverse-volume first clause. The chart supplies measurable phi and for all z,
    volume{c: for every w' in W there are pairs A,B in F.closePairs with
       star(c*z) dot w' = u^-1*(h(A_1,B_1)-h(A_2,B_2))} <= phi(z),
    integral_{vecsOfSize k} phi(z)^s <= Lambda^{99 n(k+1)}.
Here h is the native Hermitian pairing. For nu in N_j with x1 in T, any c in floorValues(j,g,x1) has a witness w with c=w(eStar j), earlier eStar entries zero, and A=(g^-1 w,(nu*t*g*x0)^-1 w) in closePairs. For every w' in W take B=(g^-1 O w',(g*x0)^-1 O w'). Unitary invariance of h transforms the difference into h(w-t^-1 nu^-1 w,O w'). The lower-unipotent coordinate rule and heisenbergElem_inv give the identity after orthonormal projection
    pi(w-t^-1 nu^-1 w)=c*pi(v).
Indeed nu^-1 preserves the relevant orthonormal block and eStar_j coordinate on vectors whose earlier eStar entries vanish; the inverse Heisenberg shear subtracts c*v in the lower-floor block, and its remaining e_j/earlier isotropic components pair to zero with O. Consequently, using star u=u,
    u^-1*(h(A_1,B_1)-h(A_2,B_2))=star(c*pi(u^-1 v)) dot w'.
This is the exact set-inclusion calculation of WeightPlancherel 83–89 (floorWeight_succ, measure_mono, star_mulVec_dotProduct, form_mulVec_mulVec, heisenbergElem_inv, inverse_star_unit, star_g, unipotentBelow_mulVec_apply); it uses the native block coordinate identities, not a new estimate on individual coefficients. Therefore volume(floorValues(j,g,x1))<=phi(pi(u^-1 v)) for every supported nu, with ONE chart independent of t and nu. Combining floorWeight_succ with this inclusion, nonnegativity, and the induction hypothesis at (g,t*g*x0),
    U(t) <= P_j * Psi(u^-1 v),  Psi(v')=phi(pi(v'))^s.
It remains valid at U(t)=0 without division. This proves precisely the pointwise majorant required by the chart measure lemma, not just an average comparison.

## Actual volume/fibre factor; no duplicate Plancherel loss
For the floor j+1 volume chart, hasFibreBound_floorVolume at size 14 contributes Lambda^{99 n(14+6)}. The orthonormal projection estimate setLIntegral_orthonormalPart_le uses radius 14+4, so com contributes Lambda^{99 n(14+4+1)}. Thus
    integral_{vecsOfSize 14} Psi d floorVolume(j+1)
      <= Lambda^{99 n(20+19)} = Lambda^{3861 n}.
The Heisenberg size-14 integration lemma adds fl_j and Lambda^(14+2), not another floorModulus or Fourier factor. Hence
    integral_eta_j U <= P_j fl_j Lambda^{3861 n+16}
                     <= P_j fl_j c_place^{card iota} Lambda^{4600 n}
                     = P_{j+1}.
The last inequality uses n>=1 (r>=0), 1<=Lambda, 1<=c_place, and 3861 n+16<=4600 n. The exponent comparison is explicit algebra, not a numerical test or a native tightened theorem. This finishes the same statement at j+1; do not alter the selected floorConst. The factor c_place^{card iota} is slack at this particular weight-only step, and remains mandatory in the separate RUN127 sliced Parseval recurrence. At rank zero the base case already suffices.

## Editor insertion and adaptive decisions
At RUN127's B_l weighted contribution (not at a second independent norm estimate), replace the opaque citation by the two sentences: near-box reduction and positive support centering make every contributing Heisenberg parameter admit a size-14 column witness; one common Gamma.com chart majorizes the next volume factor for all lower radical variables. The fibre and chart integrals cost Lambda^{3861 n}, and Heisenberg integration adds fl_l Lambda^16, absorbed by the existing C_l; therefore B_l<=P_l inductively. Retain the exact chart hypotheses and source citations in the detailed archive.
Explored direct global product-of-volume bound (blocked: no uniform chart on unsupported positions), separate chart at each lower nu (blocked: cannot pull out a uniform majorant before the inner integration), and supported recentering with common phi. After obtaining the size-14 support witness, recomputed remaining obligations as one chart inclusion and one volume integration; after the inclusion the two contexts of RUN127 reuse the same conditional theorem, without identifying distinct pairing kernels or Weyl factors. The remaining independent human frontier now contains the underlying chart construction Gamma.com, volume/fibre/disintegration and the sliced Plancherel amplitude bound. No branch retired, no general O(N) proof-search claim.

Source evidence inspected: WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd (56,62–90); LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e (63–89,283–308); FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 (19–26,68–77,101–118,138–192); LocalTheorem.lean 671350f97491467f09b80eafa0df13685dd8ddc6 (120–175,326–337); FloorKernels.lean 594b1553ed02ba5c074180fb32d0f5215918ad52. Human source-matched derivation for review; no local Lean/kernel/graph-engine run, no replacement declaration, no new numerical experiments. Native baseline retained.

## Shared integration receipt — tail budget now locally accepted, full continuation fails
Actual run 46265323836, persisted status 9ef907f1ecb2b997ca14275d37ce5ee9495096e8, utc 2026-11-29T13:17:51Z, error/rc1, 894.62s, first failed phase run92. Wrapper jobs pick/run/record all success. Actual outputs/run92/URTActualTailBudget.log blob 288352845f231c0bbb3a27d06115bffc4e9e8282: ordered if warnings only, RUN132_TAIL_SOURCE_LOADED, all three Data.urt_prime_J_le_x_allowedLoss, Data.urt_prime_J_weighted_budget, Data.urt_integral_selected_tail_budget report exactly propext, Classical.choice, Quot.sound; no error or sorryAx in the retrieved log. Status lists tail olean in artifact-only output (not downloaded/authenticated here). Actual q margin and prime gauge logs reread, standard axioms and guards unchanged. Nested-family and aggregate compiler log paths returned 404; do not infer their first diagnostic or terminal acceptance. Integration owns receipt repair, no duplicate replay. Preserve frozen 46167991747 and accepted 46232195227.

RESUME HERE: at Gauge.amplitude_support_and_plancherel (WeightPlancherel.lean 132ff), derive the common sliced orthonormal-coordinate Fourier L2 estimate with its exact fibre support and (c_place/md xi)^card iota factor, then connect it to RUN127's existing parseval caller; do not repeat the weight induction or infer native acceptance. HANDOFF manager/editor: integrate the above at B3 weighted contribution; local tail probes now clean but run92 failed, exact later failure unavailable from committed logs. All independent human RH gaps remain OPEN.
