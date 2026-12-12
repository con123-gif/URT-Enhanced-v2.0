# C1 — analytic all-link nonlinear flux Hessian and independent inverse-series norm audit
12 December 2026, Gauge Pole → Research Manager / Exact Certification. Candidate numerical and conditional arithmetic result, not a physical gate closure. RH untouched. No target values or measured inputs.

## Scope and inputs
Continuation of 20261209T181854Z (public report blob e820ecbfa280be10e81466a0cd57a8c5878a11d2), its private endpoint and native.npz, all 528 links on 6x2x2x2, 481-dimensional transverse quotient. Q161 factorized charged determinant, 888 masses, charge weights (1,6),(2/3,18),(1/3,18), diagnostic kappa=1/256 and compact period 6pi inherited, no bare action. Not the NOV7 interacting clock action. No physical selection of kappa, source normalization or absolute scale. Private endpoint after previous Newton correction; no new target or frozen Delta.

Read original STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd (relevant opening sections), PROGRAMME, registry relevant sections, allocation 684fe61c3156e679f01bcf4f026477f2d08875a2, manager 191625Z report bb1b5d6215e23833a46f9dbe51871d28bfdcc0e5 and latest manager run directory 051512Z (no report yet), S1 050518Z 3375b27d2c1378030ed3c252b906fd98a5ed77ae, J1 050044Z 8752afa94df1cf65b5c9f0306914f671d67bae73. Retrieved seven Dec8 ZIPs, inspected principal report summaries and especially Q161 native charge scope; Dec9 excitation replay README reviewed, PDF retrieved but not independently reviewed in full. Prior lane native source hashes included. Not a full historical replay; original exact geometry and mass spectrum roundoff not independently enclosed here. S1/J1 conditional local transfer and Q161 determinant use different measures and must not be conflated.

## 1. Analytic full-link Hessian
For a fixed background, S=-sum_q c_q/2 sum_m Tr log(K_q^2+m^2). K_q is the 192x192 Hermitian charged lattice operator from the archived compact action. Let J_l=dK/dA_l, K_ll=-q^2 times directed hop plus adjoint. In a K eigenbasis the spectral gradient scalar is f(E)=-c sum E/(E^2+m^2), with exact divided difference
f[E_i,E_j]=c sum_m (E_i E_j-m^2)/((E_i^2+m^2)(E_j^2+m^2)).
This holds even at coincident eigenvalues by continuity. H_lk=Tr f(K)K_lk + sum_ij f[E_i,E_j] Re(conj(J_l,ij) J_k,ij). The first term is the full contact/diamagnetic contribution. All 528 x 528 entries evaluated with the full ungrouped native mass list. Independent orthonormal Q=null_space(G^T), no reliance on saved quotient basis. At Newton-corrected nontrivial (0,3) flux: action 35494.31468437705 above toron reference, gradient norm 7.22555e-10, eigenvalue min .015239286700400761, next 4.749799688, max 14586.972743775936, zero negative transverse modes. All three K gaps >1; Ward relative 3.8676e-15. Exact mass vg agreement gradient norm 1.09e-11. FD checks at h=1e-4,2e-5,5e-6: worst normalized errors 2.03e-6,1.06e-5,4.68e-5, respectively; finite-difference cancellation on softest direction explains prior failed strict refinement, no tolerance silently altered. Newton step norm 2.69e-10, gradient after step 4.72e-10. All 12 complex charge-one Wilson loop linearized covariance diagonals in log; temporal loop .00295939388301905 and spatial-axis response .05805200998472069. Gauge shift direct action/gradient check passed. Not proof of stationary root or global vacuum.

## 2. Independent eigendecomposition-free Hessian with norm bounds
S=-sum c Re logdet(K+i m I). For R=(K+i m)^-1, gradient -c Re Tr(R J), Hessian c Re Tr(R J_l R J_k)-c Re Tr(R K_lk). At m=0 compute approximate inverse by Hermitian linear solve; no K eigenbasis. Expand R=sum_a (-im)^a K^(-a-1). In real symmetric Hessian, odd total degrees cancel by Hermitian conjugation/cyclicity; keep even total degree <=8, using exact-in-principle mass moments sum m^(2n) over all 888 entries. For oriented edges i=(a_i,b_i,d_i), trace term reduces to Tr(d_i R^p[b_i,a_j] d_j R^s[b_j,a_i]); sum four orientations per unordered link pair. Explicit all-link blocks, not momentum/small holonomy approximation. With at most 2 parallel links, ||K'[v]||_F<=2.123 q ||v||, ||K''[v,w]||_*<=4.001 q² ||v||||w||. Inverse norm at centre <=1/(1-residual), where norm(R_computed)<1 verified by shifted Cholesky of I-R². If t=mmax ||K^-1||, then omitted sea tail <=c*888*q²*4.001 ||K^-1|| t^10/(1-t); pair tail <=c*888*q²*(2.123 ||K^-1||)^2 t^10(11-10t)/(1-t)^2. Sum both; no empirical coefficient. Independent full Hessian agrees spectral norm 2.546e-9, Frobenius 7.829e-9; transverse min .01523928670037833, Ward absolute 3.142e-11. Numerical series remainder upper 2.451e-6 using computed inverse norms, and conservative inverse replacement 1.265e-5; additional arithmetic budget below.

## 3. Conditional floating-arithmetic norm certificate at stored point
Define exact finite proxy model by treating stored binary64 base, t, e, angles as exact dyadics and charges as exact 1,2/3,1/3. It is not an interval enclosure of the original algebraic source. m=kappa e. Interval phase evaluation (mpmath iv 40 digits) compared all 1584 phases; max absolute component-sum errors below 9e-16. Per directed hop F error <2e-14; with at most 2 contributions per block, K assembly norm allowance 1e-11. Bound inverse residual using gamma_(8n)*||K||F||R||F +1e-11; verified <9e-11 including assembly. Cholesky of I-R²-.001I with residual allowance <8e-11 bounds ||R||<1. Resolvent identity then gives shifted inverse error <=inv_cert*rerr/(1-.079 inv_cert)^2. For all directions, errors in first and second derivatives bounded by 1e-11 in F and nuclear norm respectively. Series tail uses .079 and inv_cert, not the numerical eigenvalue. Powers of R rounding bound k*1e-10 (gamma_(8n)n<7e-11), per oriented two-block trace bound q²(2e-11+2e-9*k) at total degree k, accounting for two power errors, small 4x4 multiplication and trace; mass-moment coefficients relative allowance 1e-12. Sum absolute per-entry errors and multiply by 528, plus diagonal term and final sum allowance. Standard binary64 round-to-nearest dense-product error model assumed; scalar norm calculations and budget evaluations not fully outward rounded, safety margins used. Requires independent arithmetic review; not formal interval certificate.

Calculated input/inverse/tail budget .00003054000258406304, contraction rounding .001347093600891944, total .001377633603476007. Shifted Cholesky of H_series+GG^T-.014I gives residual F=1.2457e-11 and conservative rounding allowance .000001063901751086233. Conditional lower bound .012621302494772908 on exact proxy transverse Hessian at stored point. GG^T vanishes on quotient; exact gauge invariance forces true gauge nulls. This improves previous FD-only stability, but does not certify existence of an exact stationary root. Third derivative bound on radius 1e-8: by logdet third derivative, trace Hölder and ||K'||F<=2.123q, ||K''||F<=1.502q², ||K'''||*<=4.001q³, sum c*888*q³(4.001 r+3*1.502*2.123 r²+2*2.123³r³), r=1/(1-1e-9-2.123 radius). Gives 348499.253493304 and local proxy transverse curvature >.009115 on that ball conditional on arithmetic budget. Need exact gradient/Newton root enclosure within ball (small numerical gradient not proof).

## 4. Nonlinear source relaxation, Ward orders, Wilson inverse response
For real/imag part O of Fourier charge-one loop O=sum_x phase_x exp(i C_x A)/sqrt(V), C G=0, J=i sum phase W C, K_contact=-sum phase W C^T C. Therefore JG=0 and K_contact G=0 exactly. Add source -j O to compact action; stationary derivative A'=H_q^-1 Q^T J on quotient, minimized free-action second derivative -J Q H_q^-1 Q^T J^T. This is a local classical relaxation susceptibility, not integrated connected quantum response. Direct nonlinear stationarity tests at ±.01 and ±.002 for real/imag parts of two geometry-selected loops; derivative of O agrees with susceptibility to relative <=1.5e-8, stationarity norms <=1.65e-8. Direct action second differences are noisier (subtract ~3e4 action values; smallest source yields ~20% error), retained raw results, no claim of precise energy FD. Both Ward residuals <=2.3e-16. First response attempt failed due to local variable shadowing an integer index array; corrected and reran; failure log retained. Loewner sandwich using Hessian error .001378 relative to .014 lower computed eigenvalue gives inverse response multipliers [.9103914683,1.1091744573] conditional on same source and arithmetic assumptions (source rounding not independently enclosed). These are not pole residue errors or ensemble weights.

## Manager register C1-FLUX
Owner Gauge Pole; checker Exact Certification; manager review before any user notification. Inputs native exact Q161 source and mass arithmetic, common B1/J1 charge/current and clock/action. New test: independent review of norm budget and exact source enclosure, high-precision gradient plus preconditioned Newton/Krawczyk root certification; then reversible constrained flux-sector bridge with omitted-region weights, and increasing-volume transverse polarization and pole in common interacting measure. Closure criterion: certified stable stationary vacuum, integrated Ward/contact and relaxation, controlled sector weights and massless gauge-invariant pole/residue with finite-volume errors. No global minimization, physical normalization, real-data claim, or gate promotion. Current run recovered after skipped cycles; elapsed wall from runtime start 05:24:07 to checkpoint preparation ~8 minutes; measured individual execution ~16.1+15.3+15.3+6.44 seconds plus source retrieval, derivation, code writing, verification and publication, active human-equivalent time not independently metered. Ten-minute target not claimed; no idle padding. Schedules and RH unchanged.

## Replay
From prior private 181854Z checkpoint (or regenerate via its public replay), add these scripts. `OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python -u analytic.py 6 2 2 2 all .00390625` then similarly `inverse_hessian.py`, `inverse_cert.py`, `response.py`. The scripts execute the archived action/geometry prefix in compact_hmc.py, not its sampling loop. Requires NumPy, SciPy, mpmath. All stdout logs and source hashes included; initial failed response log retained. Private checkpoint contains exact saved matrices/endpoint and inherited native data; public replay contains new code/logs, not private files. Exact last digits depend on BLAS. No private source material published.

Public replay: decode base64 between BEGIN_REPLAY and END_REPLAY into replay.tgz; expected 10325 bytes SHA256 a57b295e07ac76e8ed2f98bf277195de21af2950e69a6472022708df50847b76.
BEGIN_REPLAY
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

END_REPLAY
