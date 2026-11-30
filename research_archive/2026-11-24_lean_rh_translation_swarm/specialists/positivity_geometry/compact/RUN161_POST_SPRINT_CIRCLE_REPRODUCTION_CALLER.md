# RUN161 — one circle mean and inverse-phase transport at the actual callers
30 November 2026. Positivity lane, manager 13:13 GMT assignment. Human source-matched derivation, independent audit pending. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint pin 1bcc460bf4a9049ab7897dba26b610ab463236ec, lightning pin c894234c49cf82dac100631755fe71fc01127a7b; five URT checkpoints read. Spine 52f97ca182b9a78a03852ad63f8ab0cffe5c88fa, ledger 9d03274548a052e1fb219ffef968a0830d88dbc5, 8885 words at manager intake. Reuse RUN156 (7fe51a5a0a4f8ebb1df88f67f716492f3061b8bb) and RUN160 (76a0fdc4abb129d0058982e23cd42ce677f2c401). No competing manuscript or native replacement.

## One common supplier, three actual uses
Pinned Holomorphic/HolomorphicMinor.lean blob 5c575a5f24dd97262f53303026d552a866a20960 (isHolOfWeight_holMinorsPi, circle_mean_holMinorsPi, integral_mul_conj_holMinorsPi, eq_holMinorsPi_mul). RepresentationDefs.lean 151–183 blob 94fea15fbc65ed74c2a44e83dda2cd423d39fbea; HolomorphicExtension.lean blob 2cfbf29e001ad5906736dcadbecc9a3cde9b538d; MinorEquivariance.lean blob 062b3ebed0519f48edeb7853533ed8ccdda4370a. Actual receivers: HolomorphicChamber.lean 16–39 (40b0c1c4f678a012baee14defd3144bcd92299fd), SparseThetaSum.lean 30–55, 62–84 (7c3ab33ebfb2e34b81e79db63a2decc029146d53). Keep each independent k,w context and all chamber/gap/normalization hypotheses.

Fix finite n and finite Φ, G=U(J)^Φ, J=diag ε, order o injective and positive signs first, weights uτ decreasing along o within each sign block. For a complex number s on the unit circle put d(s)=diag(s^{o_i}) simultaneously at all places and χ_u(s)=∏_{τ,i}s^{o_i uτi}. Let M_a(h)=∏τ weightMinors(aτ)(hτ); χ_a(b)=∏τ diagChar(aτ)(bτ). Let vτi=2Σ_j|uτj| for ε_i=+1, zero otherwise, and w=u+v, m=M_w/M_v=holMinorsPi ε u. (The symbol w in this paragraph is the shifted weight, not the independent SparseThetaSum w.) Both v and w are dominant for the FULL order o: within signs the shifts are constant, across signs the positive shift dominates any difference of u entries by the triangle inequality. For g in U(J), its positive block A satisfies A* A=I+C* C, so det A≠0, also for empty positive block (det=1). The native weightMinors_ite_eq_zpow gives M_v(g)=∏τ det(Aτ)^{2Σ|uτj|}≠0. On the entire product of group times invertible Borel matrices, M_v(gb)=M_v(g)χ_v(b)≠0 by full dominance and minor covariance. Thus the quotient has an analytic extension there (local denominator nonzero) with weight w−v=u; m(1)=1. This pays the model-function holomorphy at SparseThetaSum 40,84 without using the coefficient identity or its integrability.

## Exact mean at its selected full-block caller
For any original F of weight u, H=F M_v has weight w for the FULL block. Choose its one extension H' analytic at every product gb, with H'(gb)=χ_w(b)H(g), as in RepresentationDefs 171–174. Reuse RUN156's local ordered LU and polynomial Aτ(s) for x near 1, xτ in U(J): d(s)xτ=Aτ(s)d(s)Bτ, Aτ(0)=I, Aτ(s) all sufficiently near I for |s|≤1, M_w(x)=χ_w(B). Choose the common neighbourhood at the identity where H' is analytic in ALL places (finite Φ). The character identity gives on the circle
    H(d(s)x) χ_w(s)^(-1)=χ_w(B) H'((Aτ(s))τ).
The function on the right is analytic on an open neighbourhood of the closed disc: RUN156 gives uniform inclusion in the common open set and Aτ is entire. Thus Cauchy's mean-value formula gives its mean as M_w(x) H(1). This is the native circle_mean_weightMinors with q=1, ε'=1 at THIS caller; no new generic variant.

For arbitrary h∈G take each entire matrix path cτ(t) from RUN156, real t in U(J), c(0)=1, c(1)=h. Define the left mean as a function of real t. At any t0∈R, the compact set K0={(d(s)cτ(t0))τ : |s|=1} lies in the open analytic locus of H' (each point has Borel factor 1). For each s, the jointly continuous map (s,t)↦(d(s)cτ(t))τ has image in this locus on a product neighbourhood of (s,t0). Finite subcover of the circle yields a COMMON complex disc about t0, on whose smaller closed disc the image is compact in the analytic locus. H' on this compact image is continuous and bounded. Hence Cauchy's formula on that smaller disc, uniform coefficient bounds and termwise integration show the circle mean is holomorphic in t there; equivalently use Morera and Fubini. χ_w(s) has modulus one and introduces no singularity on the circle. The right M_w(c(t))H(1) is real analytic on R since each cτ(t) is invertible for real t and the weight-minor function is analytic on GL (native analyticAt_weightMinors); shrink complex disc when needed. The real-analytic identity theorem on connected R now propagates the local equality to t=1. Do NOT assume H' is entire or that c(t) belongs to the group for complex t. This proves the retained analytic-family input for the original full-block q=1 use; general q and ε'=ε are preserved in the native baseline.

Finally M_v(d(s)h)=χ_v(s)M_v(h) by diagonal covariance, so divide the mean of H by the SAME nonzero M_v(h), use χ_w=χ_uχ_v and H(1)=F(1):
    ∫_{|s|=1} F(d(s)h)χ_u(s)^(-1) ds = m(h) F(1).
Here ds denotes normalized circle Haar, not complex contour differential. This is circle_mean_holMinorsPi with all original premises.

## Inverse-phase and reproduction, no extra analytic continuation
Right equivariance follows from the same extension at b=d(s): F(hd(s))=χ_u(s)F(h). For inversion-Hermitian F, F(h^-1)=conj F(h), compute
    F(d(s)h)=conj F(h^-1 d(s)^(-1))
            =conj(χ_u(s)^(-1) F(h^-1))
            =χ_u(s) F(h).
Thus the circle integrand is identically F(h); the normalized mean gives F(h)=m(h)F(1). This is eq_holMinorsPi_mul at HolomorphicChamber 39, with F=dsCoeff, singleton Φ, native dsCoeff_inv, dsCoeff(1)=1 and RUN159/160 highest-vector/analytic premises. No need to assume F(1) nonzero in the general statement.

For the second actual receiver, diagonal covariance gives m(d(s)h)=χ_u(s)m(h). If F·conj(m) is integrable for the given left-invariant product group measure ν, left translation preserves its integral for each s. The joint absolute integral is finite by Tonelli and that same invariance, and Fubini gives
    ∫_G F(h)conj(m(h)) dν = ∫_G [∫_circle F(d(s)h)χ_u(s)^(-1) ds] conj(m(h)) dν
                           = F(1)∫_G |m(h)|² dν.
If F(1)≠0 the averaged integrand implies square-integrability of m; if F(1)=0 the integrand after averaging is zero, and Lean's totalized Bochner integral still gives the displayed equality (do not infer separate square-integrability in this case). At SparseThetaSum 83–84 use F=K(0)·holMinorsPi(s,w_original), weight (k−w_original)+w_original=k, and reproduce with m=holMinorsPi(s,k); the integrability witness j and strict positivity I are separate original hypotheses/suppliers. At lines 70–71 use F(h)=F_ad(z·(h,1)), weight k, conjugate the mean; the phase must conjugate too. This local payment neither replaces the later isolation Fubini estimate nor conflates weights k and w_original. Model-function continuity, chamber identity and sparse reproduction now share one exact mean.

## Adaptive decisions, actual evidence, boundaries
Initial branches: direct global holomorphic continuation in complex t, quotient F without a dominance shift, or shift then local entire factor. Reject global continuation because the extension's analytic locus is only local; reject unshifted full dominance because the chamber specifically allows increasing weights across signs. Once shift pays dominance, recompute remaining obligation to uniform complex neighbourhood along the compact rotation set, not separate analytic extension for each s. RUN156 closes local factor and entire path; compactness plus Cauchy closes joint continuation; inverse-Hermitian symmetry then removes the mean immediately at its own caller. Merge the model-function and reproduction contexts only for identical u, preserve independent k,w_original. No O(N) discovery claim, no graph suppression or new variant.

Executed exact local phase regression in Python, roots of unity represented by exponents mod 11 (tests phase arithmetic only; no analytic or Lean validation):
```python
from itertools import product
n=bad=zero=0
for o in [(-3,2),(0,1),(1,4),(-4,-2)]:
 for u in product(range(-3,4),repeat=2):
  for s in range(11):
   C=(s*sum(a*b for a,b in zip(o,u)))%11
   for f in [0,1,7]:
    right_inv=(-C-f)%11
    left=(-right_inv)%11
    assert (left-C)%11==f
    n+=1
    if (left+C)%11!=f: bad+=1
    if C==0:zero+=1
print(n,bad,zero)
```
Actual output: 6468, 5280, 1188 (all correct inverse-phase cases, wrong positive phase rejected in every nontrivial-character case). Direct GitHub job lists RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: 9/9 completed/success. Neither lean nor lake available on local PATH. No new native proof body, build, rh_scan/prune, or independent audit; manager explicitly prohibits duplicate replay. Prior source counts not a matched comparison, zero accepted native subtraction. Human RH proof and ten-page target OPEN.

## RESUME HERE
Manager/editor/audit: independently check the shared mean and inverse phase at HolomorphicMinor.lean, especially the nonzero M_v denominator and common complex disc, and substitute into the existing RUN158–160 chamber/Schur chain and SparseThetaSum isolation at exact callers only if accepted. Next positivity cycle, subject to board, inspect Holomorphic/NearMaximum.lean and actual SparseThetaSum.isolation 68–84 joint measurable selection/integrability seam (first retained dependency only, no repeat circle mean). HANDOFF manager/editor/formal audit.