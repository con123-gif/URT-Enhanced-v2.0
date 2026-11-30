# RUN150 — Cayley derivative via generator energy, at the actual formal-degree tail
30 November 2026. Positivity geometry, manager 02:14 allocation. Conditional human reconstruction, not a native replacement or source deletion. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read pinned sprint directive and five URT checkpoints, current mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, live spine faed1f369a408f5305cd1a2f896fc6f85e8b17d8 and ledger c16c69d41c5db9dbbe3eba38f0b5dd0332138bae. Reuse RUN149, no packing/layer or isolation repeat.

## Manuscript-ready delta for TailBounds.norm_dsCoeff_sub_le (18–42)
Fix original n>=1, signs J=diag epsilon, parameter l with HasLargeGap B and |l_i|<=L, beta=n+L+1, coefficient psi=l.dsCoeff, x,g in G=U(J), A=g-I, a=||A|| (operator norm). If a>=1, use |psi|<=1 twice. Otherwise set
  Q_t=I+(1-t)A/2, P_t=I+(1+t)A/2, C_t=P_t Q_t^{-1}=I+t A Q_t^{-1}, 0<=t<=1.
Neumann gives ||Q_t^{-1}||<=2. Since A*J+JA+A*JA=0 (star denotes conjugate transpose), expansion gives P_t*JP_t-Q_t*JQ_t=t(A*J+JA+A*JA)=0. Thus C_t*JC_t=J, C_t in G, C_0=I, C_1=g. Inverses and path are smooth on an open real neighborhood of [0,1] where Q_t invertible. Differentiate in the original ambient matrix topology:
  C'_t=A Q_t^{-1}+(t/2) A Q_t^{-1} A Q_t^{-1}.
So ||C'_t||<=2a+2t a^2<=4a, and ||C_t^{-1}||=||C_t||<=1+2ta<=3 by J being a Hermitian involution. The actual right-derivative tangent is Y_t=C_t^{-1}C'_t; differentiating C_t*JC_t=J proves Y_t*J+JY_t=0. Hence ||Y_t||<=12a. In particular no inverse bound on P_t separately is needed. Smooth coefficient and the tangent of x C_t exp(s Y_t) at s=0 give (d/dt)psi(x C_t)=(rho(Y_t)v)(x C_t), where rho=l.dsAction is the complexified right-derivative action and v=l.dsGenerator. This is the original hasDerivAt_curve seam, not differentiation of an arbitrary L2 representative.

For this caller only the generator v is differentiated, so the entire positive-depth Casimir filtration growth argument is unnecessary locally. Retain the original isUnitaryCasimirGe_dsAction (signed invariant inner product, full Casimir lower bound c_l, ||v||=1 and |y(h)|<=||y|| on the SAME smooth module), and isKHighest_dsGenerator (weight Lambda=l.lowestKType). Let S_+=sum_{epsilon_i=epsilon_j}||rho(E_ji)v||^2 and S_-=sum_{epsilon_i!=epsilon_j}||rho(E_ji)v||^2. The signed adjoint identities give
  S_+=Re<v,Omega_K v>=c_K(Lambda),
  S_+-S_-=Re<v,Omega v>>=c_l.
The first equality uses the compact highest-weight Casimir identity on v, not a bound on an arbitrary vector of M_s. Thus
  sum_{i,j}||rho(E_ji)v||^2 = 2S_+-(S_+-S_-) <= 2c_K(Lambda)-c_l.
Write M=L+n. The exact native weight formulas give |Lambda_i|<=M, |2rho_{c,i}|<=n and |2rho_i|<=n, so c_K(Lambda)=sum Lambda_i(Lambda_i+2rho_{c,i})<=nM(M+n) and c_l=sum (l_i^2-(2rho_i)^2)/4>=-n^3/4. In consequence the total energy is <=2nM(M+n)+n^3/4<=5n beta^2. Expand rho(Y) in matrix units and apply Cauchy-Schwarz and |Y_ij|<=||Y||:
  ||rho(Y)v|| <= n||Y|| sqrt(5n) beta <= 3n^2 beta ||Y||.
With the pointwise evaluation bound the derivative is <=36 n^2 beta a<=100 beta^5 a. Integrate from 0 to 1 (ordinary fundamental theorem for a complex-valued smooth path), obtaining precisely the original Lipschitz conclusion for every x,g. Use this inside RUN149 to retain the same D=200 beta^5 and the same layer constant; do not change the original theorem or its two-weight sparse-tail caller. The stronger intermediate bound is not a competing native theorem.

## Route and source evidence
- TailBounds.lean blob 3c13565c8bfecf91497747b0fe7cd7e39e50369c, norm_dsCoeff_sub_le 18–42 (actual local consumer of general filtration at s=0); half_le_norm_dsCoeff and integral_tail_le remain original.
- Lib/DiscreteSeries/Rigidity/CasimirGrowth.lean 46e437f11a82ea966051cc0edec3d6eaa2f9496b: general norm_apply_le_of_mem_filtration with arbitrary s; not needed for this local human bound, not claimed removable globally.
- Lib/DiscreteSeries/Rigidity/CasimirBound.lean f47bbb602c8e77086cbc4506f6580739716dd2b7: IsUnitaryCasimirGe, abs_twoRho_le, abs_lowestKType_le, casimirK_eq_smul, inner_casimir, apply_eq_sum.
- Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea: unitaryLie, lowestKType, casimirValue (division by 4), E, right-derivative convention.
- Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean 7be5411c2c4c3662db6f10be4c7fda7f63c27287: isKHighest_dsGenerator, norm_dsCoeff_le_one, isUnitaryCasimirGe_dsAction and toL2_spec.
- Lib/DiscreteSeries/FlenstedJensen/PsiSmooth.lean 20038b48ae632f46b951bdce6e3283308b8ff645: smooth coefficient.
- Lib/DiscreteSeries/Rigidity/HighestVectors.lean 05e2716ad17f0ae4dc6043a359ff16f22687e7cb: finite filtration and lowering words, reviewed to distinguish the broader result.
- Lib/DiscreteSeries/FlenstedJensen/CasimirOnPsi.lean cab16656f94119a04d3e39249c16b3ef17f5316c: casimir_dsCoeffSmooth, retained supplier.

Adaptive route: reject straight-line I+tA (not generally J-unitary); reject a global matrix logarithm or independent exponential-length estimate (unneeded). After the Cayley tangent was bounded, the remaining cost was only a generator action. Recomputed route at s=0: signed Casimir energy and compact highest-weight identity replace the full general filtration argument locally; no spectral decomposition on M_s. Merge the established smooth coefficient, signed adjoint, unit norm and evaluation only on the same l, v and rho. Preserve original large-gap assumption, smooth extension, group topology, signed adjoint and full Casimir lower bound; do not assert the latter on all representations without its original proof. Schur/smearing and Casimir eigenfunction suppliers remain OPEN for independent human assembly. This is a mathematical simplification of the local argument conditional on those suppliers; no new native proof, no terminal mask change, no source subtraction, no general O(N) proof discovery. Manager currently forbids new dispatch absent positive-net audited patch, so no Lean job queued.

Executed 512 exact BigInt scalar comparisons for n=1..128, L=0,1,17,10^13 (bounds checked by cross multiplication, not operator or Lean verification):
```js
let count=0;
for(let n=1n;n<=128n;n++)for(const L of [0n,1n,17n,10n**13n]){
 let M=L+n,b=M+1n,fourEnergy=8n*n*M*(M+n)+n**3n;
 if(!(fourEnergy<=20n*n*b*b&&5n*n<=9n*n*n&&36n*n*n*b<=100n*b**5n))throw Error("bound");
 count++;
}
if(count!==512)throw Error("count");
```
Direct GitHub jobs read for native RUN109 46167991747 and RUN132 46292558378: pick/run/record all completed success in both. These are frozen baseline receipts only. No new native replay or dependency graph extraction.

RESUME HERE: at SchurOrthogonality.lean isUnitaryCasimirGe_dsAction, inspect the exact toL2_spec evaluation/normalization supplier (same v, same Haar and smooth module); derive or identify the first unresolved smearing/product-formula premise, checking manager reassignment and existing notes before proceeding. HANDOFF editor/manager/audit: replace the local derivative guard at the RUN149 tail seam with the generator energy argument above; preserve the full filtration theorem for other consumers. No native candidate submitted.
