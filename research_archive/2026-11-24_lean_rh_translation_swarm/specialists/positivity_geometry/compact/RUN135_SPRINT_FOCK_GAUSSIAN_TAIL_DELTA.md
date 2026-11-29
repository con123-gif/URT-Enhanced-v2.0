# RUN135 positivity — homogeneous Fock decay at the shared sparse comparison caller
29 November 2026. Human derivation of the quantitative estimate conditional on scoped oscillator model identities, not a new native theorem. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; board cfc5bc886eebd65012297d4ae3a37c27c9881fee (11:14 cycle); spine b8b2afb75df1a135ebc0b308a5a0a83948ff35a8; ledger 988c99e73d30c8da4e87b468418cc86ec383961f. This is the assigned RUN134 continuation, not a new branch or canonical edit.

## Manuscript delta: insert into RUN134 at norm_realInner_realHeisOp_le
Retain the actual sign vector, nonempty complex index set I of size l, homogeneous polynomial P of degree d, v=polyVector P, sigma in USign, A>=d+l, A>0, integer n>=0 and y!=0. Write U=||sigma||_op>=1, r=||x||_2, s=||sigma x+y||_2, E=Re realInner(v,v)=integral |v(x)|^2 dmu(x). Here mu is the native normalized Lebesgue measure on C^I (real dimension 2l). The native oscillator integral, vacuum pairing and unit modulus Heisenberg phase give
    |realInner(v, realHeisOp(y,realWeil(sigma,v)))|
       <= U^l integral |v(x)| |v(sigma x+y)| dmu(x).
This uses the actual integrated action, not a pointwise equality for realWeil. The native multiplier is conjugate determinant of the negative block and its norm is <=U^l. The map x->sigma x+y preserves mu; sigma is indefinite-unitary and the preservation here is Lebesgue, not Euclidean isometry. Both facts are scoped inputs from FockVacuum and FockAction. They also give ||y||/U <= r+s, hence ||y||^2/U^2 <=2(r^2+s^2). The two integrands are integrable in the estimates below by scaled L2 and measure preservation.

For n=0 the integral is <=E by 2ab<=a^2+b^2 and affine measure preservation. For n>0 let
    c=sqrt(1+n/A), t=n/(2(A+n)), T=r^2+s^2.
Homogeneity and the native Gaussian exp(-||x||_2^2/2) give exactly
    |v(x)| = c^d exp(-t r^2) |v(x/c)|.
The same scaling applies to sigma x+y, with s in place of r. Apply 2ab<=a^2+b^2 only after factoring out these two Gaussian terms:
    (||y||/U)^(2n) |v(x)| |v(sigma x+y)|
      <= c^(2d) (2T)^n exp(-tT)
         (|v(x/c)|^2+|v((sigma x+y)/c)|^2)/2.
The scalar maximum for T>=0 is (2T)^n exp(-tT) <= (4(A+n)/e)^n (differentiate, or use z exp(-z)<=1/e at z=T/(2(A+n))). No division by T is needed at T=0. The two squared integrals on the right both equal c^(2l) E by the real 2l-dimensional change of variables and affine measure preservation. The remaining scale factor satisfies
    c^(2(d+l))=(1+n/A)^(d+l)<=exp(n(d+l)/A)<=exp(n).
Thus the exponential loss cancels the scalar maximum exactly at the bound level, giving
    |realInner(v, realHeisOp(y,realWeil(sigma,v)))|
      <= U^(l+2n) E [4(A+n)]^n ||y||^(-2n).
This is the native coefficient estimate, including the n=0 case and all nonzero y. It does not require a separate bound for the coefficients of P, nor a different choice of c at each lattice point.

At the actual SparseThetaSum.norm_modKernel_sub_realInner_le call set A=d+l, n=q (q>l), y=z_y in the SAME moved Hom space, U=||pairHomInf(u,u')||. The RUN134 separated-lattice majorant sums ||z_y||^(-2q) <= (5/M)^(2q). Multiplying by the displayed estimate, replacing E by |realInner(v,v)|, using d+l+q<=d+2q and U^(l+2q)<=U^(3q) yields exactly
    error <= |realInner(v,v)| [100(d+2q)/M^2]^q
               maxOpNorm(u)^(3q) maxOpNorm(u')^(3q).
Here pairHomInf's operator norm comparison and each maxOpNorm>=1 remain the actual native inputs. Together with RUN134 Fourier cancellation and RUN133 radius/degree bound (M=b^7 x, q=2 nStar), this supplies the analytic tail at the existing strict margin without any additional fit, carrier or test selection. The Gaussian decay and geometric packing inequalities now have elementary human derivations. The oscillator construction/integrated pairing, adelic theta summation, support and Hom minimum/coordinate facts, radius and degree estimates, carrier nonzero and holomorphic reproduction/weighted integral/isolation premises remain scoped inputs; no independent closure of all comparison-form or C2 arithmetic, and no supplier retirement.

## Adaptive route and actual evidence
Compared (a) expanding the homogeneous polynomial into monomials, which would introduce coefficient/count estimates, (b) estimating the unscaled Gaussian directly, which would need a new coefficient moment bound uniform in d, and (c) rescaling the same v and using its own L2 mass. Chose (c) using the native c. After the scale identity, the open local majorants reduced to the elementary scalar maximum and the volume scaling, both discharged above. The remaining shared model identities are retained at their actual interface rather than reproved in a new Fock construction. Propagate to RUN134 and RUN133 without revisiting the carrier lower bound or alternate determinant path. No O(N) general proof discovery claim, native engine execution, synthetic test or new CI job.

Actual fetched sources: New/Weil/FockCoeffDecay.lean c0227b0795c824d1cbfe815bb33e30f153defba5 (norm_realInner_realHeisOp_le full proof, c, norm_realMultiplier_le, scaled v identity, add_sq_le); New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53 (exact call A=d+l, n=q); Lib/Weil/Fock/FockAction.lean f2a0545bf5c404049acfd55205c8b19b6841dc0a (realAction measure-preserving, unitary_smul_eq_mulVec); FockVacuum.lean 1588e00d7d10acc78160d31ae357fe4f4dc117cc (realMultiplier, norm_realMultiplier_le); FockTensor.lean 120f531824514a1f9b1352cb7110312cffd5642b (integrated Weil action/Gaussian); MixedFockModel.lean a2617ad4e9dd8d0a5fc48f535464511e658bdf91 (native normalized measure); FockHarmonicCoeff.lean a2d4e8450b0f5daea826885ad4ec55ddbc3bf076 (import chain). Reproduce by following the native FockCoeffDecay proof from let c through final add_sq_le and matching the above steps; no native Lean replay claimed.

Actual shared receipt re-read: 46254891679 status 3b136baefb554ffdc8383018f30bc93210e81bbf at 11:14:18 UTC, exit 1, 908.92s. URTActualQMargin.log d76941aee3da11ead1b552ec9479bc6da30b3b4a first error at 111:15 missing D.HasLogLower (f logB^2 (a/p)); upper instance and p membership present. Local prime/NeZero repair is manager/integration assignment, not this lane; no terminal graph or proof acceptance inferred. Accepted confluence RUN119 receipt 9e0f7f8ddd15c7af360d72208e82dfc23bee423b remains exit 0 (run 46232195227). RUN109 frozen. No duplicate replay.

HANDOFF: editor / manager / audit — incorporate the Gaussian scaling paragraph and final coefficient estimate into the existing RUN134/RUN133 section in live spine §4. Keep all other native hypotheses and open primitives. RESUME HERE: if assigned by newest board, follow the remaining weighted integral estimate integral_mul_holMinorsPi_le at the same carrier/isolation caller, separating exact formal-degree cancellation from the native discrete-series tail bound integral_tail_le; no alternate determinant or standalone Fock project.
