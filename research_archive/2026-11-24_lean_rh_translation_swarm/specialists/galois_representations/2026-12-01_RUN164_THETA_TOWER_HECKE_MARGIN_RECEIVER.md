# RUN164 — exact theta-tower Hecke margin at the comparison-form receiver
1 December 2026. Derived source-matched receiver, independent audit pending; not a proof of the remaining analytic majorant. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager 02:12 assigned Galois the actual descentsVanish_add_planes receiver; finite-prime owns independent RUN163 audit. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 874edb0b4fdac904b7131bfd6368184643939c2b, spine 137620155b2b9b4e45639785c1cd7b5c89046c2a. Pinned mission revisions 6369213f644dce0fd862090490e048b4723ba17e, 915f23bed902066111065dbdf0c5c3342d15fb52 and five linked checkpoint files fetched. RUN163 b08944bd retained pending independent audit.

## One manuscript-ready receiver (replace, do not append a competing proof)
Let r=rank W, n=rank V, p=number of added hyperbolic planes, m=r+2p, k=n−m, q=Nw≥2. For the comparison-form test vector Ξ assume good projection, orthogonality to goodLift, and H_w(testValue)Ξ=0 at the split off-level w. The existing comparison-form caller supplies FitsParams, nontrivial Q characters, reflection annihilation, θΞ=0 and n>2r+2p+3 (MemberOrthogonality:20–45; ComparisonForms:170–183). The scalar dim(WeylIndex)·stdLevelIndex in theta_eq_smul_star_lift_swap is nonzero, so the highest-vector descent vanishes. The real convolution/Weil equivariance identity and highestVector_cyclic then kill all coefficient descents with the auxiliary datum; the three-branch reflection argument extends this to every datum vacuum on S=O.places.conjClosureᶜ. Put Y=conj(algFormCoeff(gramForm u,Ξ)), X=conj(testValue), χ=aυ^p. This Y is automorphic and w-spherical and H_w(X)Y=0 by coefficient equivariance and semilinearity.

In the induction step p>0, let F(g) be the lift of Y to W'=W⊕H^p with a fixed S-vacuum datum. The native Hecke transfer at star w and bilinear adjunction give
    0 = [∏_{j<k}(1−q^j αX)] H_w(T) F,
    α=χ.frobValue(m,star w), β=1.frobValue(n,star w), T=q^k αX/β.
The native unitary characters give |α|=q^(m/2), |β|=q^(n/2), |X|=q^(1−n+r/2). Thus every scalar factor is nonzero since |q^j αX|≤q^(−p)<1. The decisive remaining margin is the exact identity
    q^(m+1)|T| = q^(r+p+2−n/2) ≤ 1.
The last inequality uses integer ranks, n≥2r+2p+4; equality is permitted. For a bounded spherical F the constant Hecke term is isolated at the translate by r(⊥); all other coefficients have total absolute weight
    ∏_{i=0}^{m−1}(1+q^i |T|)−1
    ≤ exp(|T|(q^m−1)/(q−1))−1 < 1
because the exponent is <1/(q(q−1))≤1/2<log 2. Supremum over the whole group, not attainment of a maximum, gives ||F||∞≤c||F||∞ with c<1; hence F=0. For p=0 use the adapted zero-term identity directly, never cancel the product at p=0. For p>0, the inductive smaller-tower vanishing removes the integrated zero term along D' (one extra plane). The named bounded theta-minus-zero-term majorant below then gives boundedness of F; without it the maximum principle is not applicable. By continuous lift and integrated-datum spanning, descend for every S-vacuum datum.

At MemberOrthogonality:96–110 the period theorem now applies to the finite sum of theta kernels times translated conjugate coefficients, with each summand's test function obtained by the exact box-product source projection and supported translation (104–107). Keep the rational invariance, Kf-supported invariance, block frame, covariance and integrability hypotheses at 62–109. The subsequent weighted class-sum cancellation, principal level M² and adjoint tableTheta receiver are already covered in RUN162 and its separate audit; reuse, not rederive. This is a receiver chain with an explicitly unpaid analytic supplier, not a new variant or an independent global proof.

## Exact remaining majorant and hypothesis boundaries
- Source DescentsVanishPlanes:35–44 uses Iwasawa and adapted mixed-law zero term to pass the lower descent into the integrated source term. At 54–56 handles p=0. At 64–79 chooses the adapted decomposition with one hyperbolic plane and stage of p−1, transfer at star w, and evaluation pairing on rapidFunctions. Here the adjunction for Y and K uses a bilinear evaluation: parameter X does NOT receive another complex conjugate in that step. The single conjugation is at MemberOrthogonality:44–45 mapping the algebraic form by starLinearEquiv; using the original testValue rather than its conjugate without justification is wrong. The absolute-value calculation does not discard the actual complex root in the equation.
- DescentsVanishPlanes:80–109 boundedness is substantive. For ℓ=θ−θ∘zeroTerm, periodic quotient averaging bounds |ℓφ| by a uniform bound for |θφ−θ(ϱ(kb)φ)|. The native short isotropic vector and Witt transport supply k at each g, definite V has height 1, moderate growth controls the translated θ, and exists_norm_name_le with N=0, empty place support, finite Heisenberg datum, fixed polynomial moment, ρ=1 and H=height(g) yields uniform bound for the integrand after multiplying bounded Y. This is used at 105–109 after subtracting the integral of the zero term (zero by induction) and applying the norm-integral bound. Exact first unpaid theorem in this lane: Lib/Weil/DualPair/KernelDecay.lean:80–88 exists_norm_name_le, including its conditional adelic displacement estimate and growth bound; also retain the short-isotropic/Witt/zeroTerm covariance suppliers. Do not substitute a finite matrix test, mere automorphy, moderate growth alone or finite-volume quotient for the needed uniform bound. No claim that the source theorem has been independently re-proved here.
- MemberOrthogonality:39–53 uses FitsParams.isEdge.2.lift_isForm_and_eq_realConv, highestVector_cyclic, pairWeil_integrated and lift_omega_left for the all-coordinate h0 receiver; retain these cited suppliers. Nonempty r is original; n>2r+2p+3 includes strict stable range and the zero-plane case. Off-level w is outside O.places.conjClosure, so star w∈S and character is unramified there; retain the actual unramified baseChange and spherical premises.
- At ComparisonForms:174–181, x=good projection membership gives reflectionSum_mul_e₀, a=Hecke kernel membership is the SAME root, z=orthogonal to goodLift gives zero θ via central idempotent and inner_self_eq_zero, not arbitrary orthogonality to all forms. The actual row sizes (rank_bounds_card_bigIndex and card_V) give the strict stable range at line 181; no extra rank hypothesis inserted. At 184–192 use adjoint_inner_right, the single i component and the genuine class sum (with classAut trivial at the native level), not an unweighted sum over arbitrary representatives. No new proof for this already supplied suffix.

## Adaptive navigation and actual verification
Start from RUN163 and current manager's live receiver. Rejected premature scalar cancellation at p=0: factor j=k−1 can have norm 1. Use native p=0 adapted source-term case, then recompute positive-plane path. Cancel trivial string only after |q^j αX|≤q^(−p). Reuse the same complex X in both adjoint and transfer. This exposes the exact rank margin, including equality at n=2r+2p+4; reject unnecessarily stronger strict margin. Weighted Hecke sum estimate then leaves one substantive obligation, boundedness of the theta-minus-zero-term lift; no repeated local coset proof, no new branch or wrapper. Local states merged only at identical Y, S, X, W, W', and datum context. Existing graph and root closure unchanged. The demonstrated O(N) graph traversal does not imply O(N) discovery of this analytic bound.

Direct source reads (compact relative paths; blob IDs):
- New/SiegelWeil/AuxPairVanishing.lean 139–158 8613d2aaed78ee56e6866907ddda2d7a8e951eee.
- New/Rows/MemberOrthogonality.lean 20–53,62–110,126–138 aca8828d477a4510ab80964e1572f34ef220a2c1.
- New/SiegelWeil/DescentsVanishPlanes.lean 14–28,35–44,49–109 837e8a95ebb14d58a1e379cbba0426fc79b652b3.
- Lib/Weil/Unramified/HeckeTransfer.lean 81–96 9145e115beff2378fb879e699ce56a40149f62cd.
- New/Rows/StackedDeterminants.lean 177–188 daff82b60b82df78d82e94c9e1a4f5d0fb0673d4.
- New/Forms/AuxiliaryPair.lean 166–179 0133ff2b5d6fd5937eb267026ed1959c8788c312.
- Lib/Weil/DualPair/KernelDecay.lean 74–88 591247fdbe42900da1ac55c3c9d2ff733f235804.
- Lib/Shimura/ComplexTheta/PeriodVanishing.lean 17–28 0cdc82478a980a49506166275445304b76fdb530.
- New/Rows/ComparisonForms.lean 170–192 14ef893c54f5db837ea7e4f143b2b1a444b89b5a.
- Connector excerpts located exact declarations heckePolyOp_adjoint (SphericalHecke), frobValue (UniformiserScalar), highestVector_cyclic (WeightParameter), trivialHecke (IdeleHilbert90); these excerpts are not native execution.

Actual exact JS scalar checks, reproducible:
```js
let ranks=0,edge=0,fac=0,controls=0;
for(let r=1;r<=12;r++)for(let p=1;p<=12;p++)
for(let n=2*r+2*p+4;n<=2*r+2*p+20;n++){
  let m=r+2*p,k=n-m,x2=2-2*n+r,t2=2*k+m-n+x2;
  if(k<=0||2*(m+1)+t2>0)throw Error("rank");
  ranks++;if(2*(m+1)+t2===0)edge++;
  for(let l=0;l<k;l++){if(2*l+m+x2>-2*p)throw Error("factor");fac++}
}
let series=0;
for(let q of [2n,3n,4n,5n,7n,11n])for(let m=1;m<=40;m++){
  let d=q**BigInt(m+1),s=0n;
  for(let j=0;j<m;j++)s+=q**BigInt(j);
  if(2n*s>=d)throw Error("series");series++;
}
for(let r=1;r<=12;r++)for(let p=1;p<=12;p++){
 let n=2*r+2*p+3,m=r+2*p,k=n-m;
 if(2*(m+1)+2*k+m-n+2-2*n+r!==1)throw Error("boundary");controls++;
}
console.log({ranks,edge,fac,series,controls});
```
Observed 2448 rank cases, 144 equality boundaries, 45288 factor checks, 240 exact geometric-sum tests, 144 one-rank-below negative controls. Negative controls show the native scalar maximum-principle sufficient bound fails one rank below, not that descent vanishing is false there. These tests only check arithmetic, not the analytic or Lean obligations.

Historical native endpoint 46167991747 jobs 141049757839,141049807770,141054376890 directly read: completed success. No fresh Lean replay, native rh_scan/prune/reduce/auto/frontier, CI dispatch, graph audit or deletion. Canonical intake 12233 whitespace words, net native subtraction 0 (manager), independent ten-page RH proof OPEN. No canonical spine or ledger edit by this lane.

RESUME HERE: after manager assignment, pay the uniform bound in DescentsVanishPlanes:80–109 by tracing KernelDecay:80–88 to its exact weighted-norm/displacement receiver; keep distinct acceleration SharpData work and finite-prime independent coset audit. HANDOFF manager/editor/formal audit; the exact Hecke rank margin is ready for scoped independent review, not a claimed proof of all descent.
