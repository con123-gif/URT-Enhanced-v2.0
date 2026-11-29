# RUN136 — complex Gauge.com polar integral at its actual caller
29 November 2026, 21:21 GMT cycle. Source-matched human proof of the integral supplier in the existing Gauge.com field; not a new native declaration, verified source subtraction, or proof of RH. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read pinned sprint directive, latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 0a7334f5cca1f92175b312b4680819abe79934be, spine 0a2b50b192ef7326b75a3af85fb11205f4268fe3, ledger c9407b083a17e376af171557779303e212640033, five URT checkpoints and prior RUN135. Board assigns exactly this integral, not Gauge.fib or Fourier again.

## Manuscript-ready insertion at B3 (complex Gauge.com, integral part only)
Retain the same RealPlaceSizes, complexLevel (m=0), L≥ρ≥4 and Λ=L². In exists_orthonormal_ker_lintegral_le let M=card ι=s+1+3n≤L, rank C≤3n, d=s+1, k=3n, n=ϱ+1≥1. Select d orthonormal vectors from ker C (dimension ≥d), as columns O of a unitary Q, using the native eigenbasis of C* C and its zero eigenvalues. Then CO=0 and O*O=I_d. Complete to Q with remaining k columns. For u in the coordinate box |u_i|≤L^j, write (a,b)=Q* u with a=O* u. Unitarity gives ||a||²+||b||²=||u||²≤M L^(2j)≤T=L^(2j+1). Hence (a,b) lies in the product of the ball ||a||²≤T and k disks |b_i|²≤T. The rotation and coordinate split preserve native complex Lebesgue measure. By its squared-radius density π^d t^(d−1)/(d−1)! dt on t>0, the projected integrand (36/t)^s cancels the entire power t^s, since d=s+1. The locus a=0 has measure zero (d≥1); s=0 gives integrand 1 including the ENNReal convention. Tonelli gives
    ∫_box (36/||O* u||²)^s du
      ≤ [π^(s+1) 36^s / s!] T · (π T)^k
      ≤ 4·3^144 · π^k · T^(k+1)
      ≤ L^[146+6n+(6n+2)j]
      ≤ Λ^[99n(j+1)].
Indeed (36π)^s/s!≤exp(36π)≤exp(144)<3^144; 4·3^144≤L^145 and π≤L. The last exponent difference is (192n−146)+(192n−2)j≥0 for n≥1, j≥0. This sharper intermediate bound is obtained using total Euclidean energy instead of a separate estimate for each rotated coordinate; the actual native conclusion is unchanged. It proves exactly the integral clause for every j for one O fixed by C, not a j-dependent choice.

## Caller and unchanged premises
ComplexGauge.lean 130–156 is exists_orthonormal_ker_lintegral_le, called in RealPlaceSizes.gauge at the final Gauge.com field (same C formed by stacking v, N*x⁻¹*e, N*(xy)⁻¹*e; N=(1−J₁) restricted as in source, e=complexLevel.orthonormalPart). The native cardinality of ι follows from k_eq and volumeExponent, rank via row count, and card ι≤L from eight_mul_r_le_rho and hρ. Keep ALL RealPlaceSizes fields (rho_eq, eight_mul_r_le_rho, k_eq, mul_cube_lt_s, pow_seven_le_k, ten_pow_le_varrho, two_le_b) and hρ in the gauge caller. Keep same x in boxSet, y in positions, v arbitrary and W defined using closePairs. The majorant φ(u)=(ofReal(||O* u||²/36))⁻¹ is measurable and its s-power is the integrand. The two pointwise image-volume/dual-coefficient inequalities after this call, including disk inclusion, norm_inner_J₁_le, and closePairs geometry, remain separate retained native suppliers: this delta proves neither of those. No identification with Gauge.fib, no change to the gauge normalization, no source deletion. Other places and other B3 primitives stay OPEN.

## Adaptive navigation / verification
Candidates: (1) coordinatewise unitary entry estimates, as in native source; (2) direct Euclidean total-energy containment; (3) exact full-ball convolution of radial densities. Initially (2) needs only unitarity and original cardinality, whereas (1) incurs a separate sum bound per rotated coordinate and (3) needs another ball-volume identity. Select (2). After the energy equality, recompute: both coordinates now share the same T, merge only these identical context-bound upper bounds, not the two distinct projected dimensions; radial supplier reduces to one constant. Reject using s kernel vectors rather than s+1: density then yields a divergent t⁻¹ for s≥1. Reject replacing T by L^(2j) without M: a unitary can align several input coordinates. The complement disk route avoids extra sphere constants and already meets the original budget; no reason to explore (3) further. Preserve original native proof and all graph edges; no O(N) proof-discovery claim. Native Lean executable not found locally, so no rh_prune/rh_scan or native replacement replay. No independent replay claimed, no compute dispatch or duplicate build.

Executed local Python exact Fraction and integer regression (not a Lean certificate):
```python
from fractions import Fraction as F
from itertools import product
from math import factorial
vals=[(F(a),F(b)) for a,b in product(range(-2,3),repeat=2)]
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
scale=lambda c,x:tuple(c*a for a in x)
norm=lambda x:sum(a*a for a in x)
rot=lambda x:(-x[1],x[0])
count=0
for u,v in product(vals,repeat=2):
    a=add(scale(F(3,5),u),scale(F(4,5),v))
    b=rot(add(scale(F(-4,5),u),scale(F(3,5),v)))
    assert norm(a)+norm(b)==norm(u)+norm(v)
    R2=max(norm(u),norm(v))
    assert norm(a)<=2*R2 and norm(b)<=2*R2
    count+=1
assert 144**144 <= 3**144*factorial(144)
assert 4*3**144 <= 4**145
assert F(36)**0/factorial(0)==1
exp=0
for n in range(1,257):
    for j in (0,1,2,6,14,100,10000):
        assert 146+6*n+(6*n+2)*j <= 198*n*(j+1)
        exp+=1
for s in range(1,257):
    assert (s+1)-1-s==0 and s-1-s==-1
u=(F(1),F(0)); a=add(scale(F(3,5),u),scale(F(4,5),u))
assert norm(a)>1
print(f'unitary/containment={count}; exponent checks={exp}; radial exponent checks=256; negative controls=2; factorial boundary=2')
```
Actual output: unitary/containment=625; exponent checks=1792; radial exponent checks=256; negative controls=2; factorial boundary=2. The finite rotation is only a regression of the general algebraic identity, not verification of the full mathematical theorem. General dimensions follow from unitarity, rank-nullity and the pinned polar pushforward.

## Source and receipts
Direct source reads:
- New/RealPlace/ComplexGauge.lean 86c2d26bfaf34292de7d1e79c1634b020b26c1f3 (130–156 and gauge caller; full file).
- Lib/DiscreteSeries/Bruhat/ComplexPlace.lean 74d2fd4581e30ba76a2c6dbd7604848bf7e6f3d0 (53–66, exact squared-radius pushforward; complexPlace normalization).
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e (81, 296–301).
- New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db (size box).
- Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean d91b5cc6f018256da1d1c7869bd1ef88bdf0f775.
- Lib/DiscreteSeries/Bessel/RealMeasures.lean 4978795502441b9137a2caf7234b7b0beef8db34 (import context).
- Previous lane RUN135 blob 50426501d0775f28afae58367a3a04dfc4892e7a.

Direct API job lists confirm pick/run/record all success for frozen RUN109 46167991747 and accepted RUN132 46292558378; this is reconfirmation, not replay. Corrected selection-only run 46310078274 likewise all three jobs success, but actual persisted selection_results.json blob 53b4688ca4d34dc4f4f3db8858b2d6437b187952 says 794 files, 76149→76149 code lines, zero candidates, all seven restored, verified_net_reduction=false, graph_authenticated=false, eligible_for_cold_replay=false. No further lexical pruning or cold build. Canonical spine directly counted 5133 whitespace words at blob 0a2b50b192ef7326b75a3af85fb11205f4268fe3, not a mathematical completion percentage or verified page count.

HANDOFF editor/manager: use the above single paragraph at the existing complex Gauge.com B3 supplier, keeping the two pointwise clauses and original geometry separate and explicit; RUN135 cone estimate is a distinct field. No parallel proof overlay. Independent review pending.

RESUME HERE: after newest manager assignment, at the existing ComplexGauge.gauge com caller immediately following exists_orthonormal_ker_lintegral_le, derive the same-W disk inclusion using w=O(t/r)O* u, r=||O* u||²>0, and the two preserved Hermitian norm equalities; then identify the exact coefficient-disk upper bound, including the r=0 ENNReal case. Do not repeat polar integral, cone or Fourier. RH human reconstruction remains OPEN.
