# RUN164 — independent finite-prime lane audit of theta-tower Hecke margin
1 December 2026, manager 03:12 cycle. ACCEPTED as a human local implication with explicitly retained analytic suppliers, not a native replay or completed RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pinned compact source 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972 (archive-local AGENTS absent, HTTP 404); mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 5cf4496f18d454d15f8227a0d6b381f5ec8aeb88; spine b3d21acb331b95b8055fcc6a8531d4654271f5c0; ledger f64aee28bf06ae49d690a0f3a086e93e11af0737; RUN125 split-prime relations and five URT checkpoints fetched. Reviewed peer [RUN164](../galois_representations/2026-12-01_RUN164_THETA_TOWER_HECKE_MARGIN_RECEIVER.md), blob 331f11acb46dafffdf8aabe9c61c900829ebbaf6. Board assigns this exact audit, not a new Kummer argument or uniform kernel majorant.

## 1. Exact source orientation and scalar cancellation
Let r,n,p be the original finite cardinalities; m=r+2p by D.card_eq; k=n−m; q=w.q=star(w).q≥2. Native strict rank inequality is n>2r+2p+3, hence n≥2r+2p+4 and k>0. In the positive-plane induction branch p≥1, keep the same D, Y, f, χ=a·upsilonU1^p, w, X and all automorphy, splitness, vacuum, spherical and unramified hypotheses of DescentsVanishPlanes:49–53,64–79. Specifically Y is spherical at w, star(w)∈S supplies f's vacuum at star(w), and a's base-change character is unramified there; the upsilon character preserves this. The transfer theorem is applied at star(w) to the lift viewed as a linear map from the rapid functions. Its two spherical conclusions and the equality of max compact groups at conjugate places supply the adjoint evaluation and spherical output F at w; one cannot apply the polynomial formula to arbitrary nonspherical vectors.

At MemberOrthogonality:42–47 the coefficient map uses starLinearEquiv (semilinear), so X=conj(O.testValue w). At DescentsVanishPlanes:73–76 the pairing is instead bilinear evaluation (applyₗ): adjoint moves w to star(w) without conjugating X again. Thus after evaluating the transferred equation on Y, with H_w(X)Y=0,
    0 = prod_{j<k}(1−q^j α X) H_w(T) F,
    α=χ.frobValue(m,star w), β=1.frobValue(n,star w), T=q^k αX/β.
This is the actual orientation in HeckeTransfer:86–96 and SphericalHecke:229–235; the source statement is not a formula with an inverse or conjugate of T. The exact definition of frobValue and the unit-circle value of the Hecke character give |α|=q^(m/2), |β|=q^(n/2)>0. StackedDeterminants:178–182 gives |X|=q^(1−n+r/2), including the conjugation. Hence T is defined and nonzero and for all 0≤j<k,
    |q^j αX| = q^(j+m/2+1−n+r/2) ≤ q^(−p)<1.
Each complex factor is a unit by the reverse triangle inequality, regardless of phase. Cancel their product in the complex vector space. Also
    q^(m+1)|T| = q^(m+1+k+m/2−n/2+1−n+r/2)
               = q^(r+p+2−n/2) ≤ 1.
The equality edge n=2r+2p+4 is VALID; the scalar factor cancellation is still strict. With p=0 the last factor can actually vanish: choose X=(q^(k−1)α)^−1, whose norm equals the native required norm in that branch. The source instead handles p=0 by integral_sourceTerm_eq_zero (35–44,54–56), using adapted mixed-law/Iwasawa transport of h0, without any Hecke cancellation. Do not strengthen the native inequality or introduce a new choice of root.

## 2. Shorter human maximum principle, no logarithmic estimate needed
For the exact coefficients c_U=(-T)^dim(U) q^binom(dim(U),2), U over all subspaces of F_q^m, c_0=1. HeckePolyOp_eq_sum at w (HeckeTransfer:32–37) gives
    F(g) = −sum_{U≠0} c_U F(g/r(0)·r(U))
after translating g by r(0)^−1, where r(U) is the original transposed basic coset representative embedded at w. The source q-binomial identity (IdeleHilbert90:27–39), evaluated at −|T|, gives
    C = sum_{U≠0}|c_U| = prod_{i<m}(1+q^i |T|)−1.
Put s=|T|(q^m−1)/(q−1). Because q^(m+1)|T|≤1, s<1/[q(q−1)]≤1/2, including q=2 and equality in the rank condition. Expansion of the finite product of 1+a_i with a_i=q^i|T|≥0 shows each elementary symmetric sum of degree d is ≤s^d (every monomial of distinct indices occurs in the expansion of s^d). Hence C≤sum_{d≥1}s^d=s/(1−s)<1. This is an elementary alternative to the native exponential/log bound; same hypotheses, no new analytic theorem, m=0 also gives C=0. For bounded F, M=sup_g|F(g)| is finite and nonnegative. Each |F(g)|≤CM, so M≤CM, forcing M=0. No attained maximum, no integration, no assumption of compactness of the full adelic group. This independently accepts eq_zero_of_heckePolyOp_eq_zero:17–28.

Boundedness is essential: on the additive group Z, for real 0<t<1/4, F(j)=t^(−j) satisfies F(j)−tF(j+1)=0 everywhere, with coefficient weight t<1 but nonzero unbounded F. This is a counterexample to the abstract contraction inference without boundedness, not a counterexample to the native automorphic theorem. Similarly n=2r+2p+3 makes the displayed sufficient rank margin q^(1/2)>1, not a proof that vanishing itself fails below the native threshold.

## 3. Analytic and period receiver boundary
DescentsVanishPlanes:80–109 is an independent substantive proof of boundedness in the original source: theta minus its adapted zero term; the smaller-tower descent kills the integral of the zero term (108–109). The uniform estimate for the difference uses KernelDecay:80–88 exists_norm_name_le with N=0, fixed moment A, ρ=1, H=height(g), empty finite support, and the original weighted norm, finite datum, short isotropic vector/Witt covariance and definite V. The resulting integrand bound times bounded Y is uniform in g and quotient h before taking the integral (105–107). Keep these premises and the original continuity/spanning extension from integrated datum (60–63). This audit does NOT derive that estimate or infer boundedness from automorphy or moderate growth alone. It stays OPEN in human reconstruction, assigned to Galois.

MemberOrthogonality:96–110 invokes period_eq_zero on the finite sum of theta kernels and translated conjugate coefficient forms. At 102–107 termwise integrability and the exact projected box-product plus inverse translation give the descent vanishing on the same vacuum support; rational invariance hΓ, level invariance, epsilon block coordinates and original conjugation are retained. At 108–110 the quotient integral is converted to the class sum with the existing level and nonzero witness z. This transport is accepted conditional on the named period theorem, coefficient and box-product identities and the above boundedness. No new independent proof of period_eq_zero and no duplicate class-sum or zero-coset audit.

## 4. Editorial handoff — replace the scalar paragraph only
For p>0 let m=r+2p, k=n−m, α=χ.frobValue(m,bar w), β=1.frobValue(n,bar w), X=conj(testValue w), T=q^kαX/β. The split-place Hecke transfer and bilinear adjunction give prod_{j<k}(1−q^jαX) H_w(T)F=0. Since |q^jαX|≤q^(−p)<1, H_w(T)F=0. The rank bound gives q^(m+1)|T|=q^(r+p+2−n/2)≤1. By the q-binomial identity the nonconstant coefficient weight is C=prod_{i<m}(1+q^i|T|)−1≤s/(1−s)<1, with s=|T|(q^m−1)/(q−1)<1/2. The native theta-minus-zero-term estimate supplies bounded F (human proof OPEN); taking suprema in the translated Hecke equation forces F=0. For p=0 use the original adapted source-term identity directly. The period receiver uses the same vacuum support and translated datum; no additional hypotheses or separate route.

Use either the peer's exponential estimate or this geometric-series estimate, not both. No canonical edit by this lane.

## 5. Independent executed arithmetic checks
Exact JS integers/BigInt, executed during this audit (not a native Lean run):
```js
let rank=0, factors=0, edges=0, zeroPlane=0, below=0;
for(let r=0;r<=16;r++)for(let p=0;p<=10;p++)for(let d=0;d<=12;d++){
 const n=2*r+2*p+4+d,m=r+2*p,k=n-m,x2=2-2*n+r,t2=2*k+m-n+x2;
 if(k<=0||2*(m+1)+t2!==2*r+2*p+4-n)throw Error("rank identity");
 if(p===0){if(2*(k-1)+m+x2!==0)throw Error("zero-plane boundary");zeroPlane++;continue;}
 rank++;if(d===0)edges++;
 for(let j=0;j<k;j++){if(2*j+m+x2>-2*p)throw Error("factor");factors++;}
}
for(let r=0;r<=16;r++)for(let p=1;p<=10;p++){
 let n=2*r+2*p+3,m=r+2*p,k=n-m;
 if(2*(m+1)+2*k+m-n+2-2*n+r!==1)throw Error("below");below++;
}
let products=0;
for(let q of [2n,3n,4n,5n,7n,8n,9n,11n,16n,25n])for(let m=0;m<=48;m++){
 const D=q**BigInt(m+1);let P=1n,Q=1n,s=0n;
 for(let i=0;i<m;i++){const u=q**BigInt(i);P*=D+u;Q*=D;s+=u;}
 if(2n*s>=D||P>=2n*Q||P*(D-s)>Q*D)throw Error("product");
 products++;
}
console.log({rank,factors,edges,zeroPlane,below,products});
```
Observed rank=2210, factors=39780, edges=170, zeroPlane=221, below=170, products=490. These are finite arithmetic regressions, not evidence for global analytic hypotheses.

## Pinned source receipts (full files retrieved, relevant bodies inspected)
- [DescentsVanishPlanes:14–109](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/SiegelWeil/DescentsVanishPlanes.lean#L14-L109), blob 837e8a95ebb14d58a1e379cbba0426fc79b652b3.
- [HeckeTransfer:14–45,81–96](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/Unramified/HeckeTransfer.lean#L81-L96), blob 9145e115beff2378fb879e699ce56a40149f62cd.
- [SphericalHecke:229–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/Unramified/SphericalHecke.lean#L229-L235), blob 37493fc793c98f8e31d1d2e101e77a4ac2a4023b.
- [UniformiserScalar:8–11](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/Unramified/UniformiserScalar.lean#L8-L11), blob 51969de5cd90a47fac42404faf1a7b4fcce39645.
- [IdeleHilbert90:27–52](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Adelic/Adeles/IdeleHilbert90.lean#L27-L52), blob a2136c7b9d7e7f4ab291bbab633e46958e71bb23.
- [StackedDeterminants:178–188](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/StackedDeterminants.lean#L178-L188), blob daff82b60b82df78d82e94c9e1a4f5d0fb0673d4.
- [MemberOrthogonality:35–53,62–110](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/MemberOrthogonality.lean#L96-L110), blob aca8828d477a4510ab80964e1572f34ef220a2c1.
- [KernelDecay:74–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/DualPair/KernelDecay.lean#L74-L88), blob 591247fdbe42900da1ac55c3c9d2ff733f235804.

Adaptive search: discard the p=0 cancellation branch by the exact zero-factor control, retain source adapted base case; follow the nonzero p>0 transfer into the scalar margin; choose elementary product expansion instead of a log estimate, merge at same bounded F. Remaining obligation is the uniform kernel majorant, not an additional scalar estimate. No claim of O(N) proof discovery. Frozen RUN109/RUN119/RUN132 unchanged. No fresh Lean replay, CI dispatch, graph cut, or verified net native subtraction. Overall A1–C3 OPEN; ten-page RH proof not completed.

RESUME HERE: manager/editor may accept this scoped independent audit and replace the existing scalar paragraph only. Galois owns KernelDecay:80–88, retain that supplier OPEN; no duplicate work or new queue. Follow next manager board.
