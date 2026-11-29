# RUN135 — complex cone Cauchy density at the existing Gauge.fib caller
29 November 2026, 20:22 GMT cycle. Source-matched human derivation of the existing native field, not a new native replacement or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board f961c9112856aa449d9b06f9565d72a6efcf800d, spine 735a7b1dcbbdb86653fb6aa1f884aa6af60e8d12, ledger 104c4414488b6ca3df7ecf8303aae5866bc3dbf7, five URT checkpoints and swarm instructions. Board assigns this exact supplier, no separate overlay.

## Manuscript insertion: replace the retained complex Gauge.fib premise in RUN134 with the following argument
Use the SAME complexLevel (m=0), n=varrho+1, Lambda=L², L>=rho>=4, j>=0, R=L^j, finite sigma of cardinal k<=varrho. Here rho is the numerical radius parameter, varrho the number of floors. In the zero-level cone for hyperbolicGram sigma 0, write w=(x,y) in C^sigma × C^sigma (the empty orthonormal block has unit Dirac mass). Its Hermitian quadratic form h(w)=2 Re sum_s conjugate(x_s)y_s is real. The native complex place has tau=1/2, delta=i/2 and skewMeasure the image of ordinary real Lebesgue dr under r↦ir, NOT the law of a probability variable or a rescaled skew measure. Complex volume is ordinary planar Lebesgue; product volume on the 2k residual coordinates. By the native flatChart and quadricMeasure definitions the cone mass in the size-j box is the pushforward of dt dw dr under
    (t,w,r) ↦ (C,t,w), C=−h(w)/(2 conjugate(t))+irt,
where inverse is totalized at t=0. The measurable set t=0 has zero product measure by sigma-finiteness and planar Lebesgue, even though its r-section is unbounded. The following estimate also holds there without dividing by t.

For a point in the size box, |C|,|t|,|w_s|<=R. Since h is real, exact cancellation before norms gives Im(conjugate(t) C)=r|t|² (also true at t=0). Hence for t≠0, |r||t|<=|C|<=R; the same inequality is trivial at t=0. Combining with |t|<=R yields
    |t| sqrt(1+r²) <= |t|(|r|+1) <= 2R.
For each fixed r, the preimage section therefore lies in the product of the t disk of radius 2R/sqrt(1+r²) and the 2k-coordinate polydisk of radius R (with the singleton empty block if k=0). No estimate of the real part of C or inverse t is necessary. The chart is measurable; Tonelli and area pi a² give
    quadricMeasure(hyperbolicGram sigma 0,0)(B_j)
      <= 4 pi^(2k+1) R^(4k+2) integral_R dr/(1+r²)
      = 4 pi^(2k+2) R^(4k+2)
      <= L^(2k+3+(4k+2)j)
      <= L^(198 n(j+1)) = Lambda^(99 n(j+1)).
The density is exactly the standard Cauchy PDF 1/[pi(1+r²)], whose integral is 1 (equivalently arctan endpoints); it arises from the shrinking t disk, not from changing dr normalization. The penultimate bound uses pi<=4<=L and k<=n−1, so 2k+3<=3n and 4k+2<=4n. This is the original Gauge.fib budget at its full complex-level quantifiers; no new hypotheses, even k=0 and j=0. At RUN134 the same j+5 cone and actual amplitude index j+6 give Lambda^(99n(j+12)) as before. The existing real-place chart and measure prerequisites are used, not derived anew; this does not prove a corresponding nonarchimedean gauge or the distinct com field.

## Adaptive choice and verification
Initially considered direct integration of the singular inverse t and separately bounding the residual hyperbolic form. Both require unnecessary control of h or the real coordinate; the imaginary-part identity cancels h exactly. Recompute frontier: only t disk cap, product measure and one Cauchy integral remain. The cap plus native |t|<=R merges with existing RUN134 context (same complex gauge), then Tonelli completes its exact local numerical supplier. Dropping the r-dependent cap would leave an infinite dr integral; treating dr as Cauchy probability is incorrect. No dependency edge retired, no native overlay, no general O(N) proof discovery. Native Lean not present locally; no rh_scan/rh_prune or new Lean execution. Existing source remains in selected route; independent human review pending.

Reproducible local Python exact Fraction complex model (not actual Lean execution):
```python
from itertools import product
from fractions import Fraction as F
mul=lambda a,b:(a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
add=lambda a,b:(a[0]+b[0],a[1]+b[1])
conj=lambda a:(a[0],-a[1])
sq=lambda a:a[0]**2+a[1]**2
C=lambda t,h,r:add((0,0) if sq(t)==0 else tuple(-h*a/(2*sq(t)) for a in t),mul(t,(0,r)))
vals=[(F(a),F(b)) for a,b in product(range(-2,3),repeat=2)]
count=inside=0
for t,x,y,r,R in product(vals,vals[::4],vals[::4],range(-4,5),[1,2,4]):
    h=2*mul(conj(x),y)[0]; c=C(t,h,r)
    assert mul(conj(t),c)[1]==r*sq(t)
    count+=1
    if max(sq(c),sq(t),sq(x),sq(y))<=R*R:
        assert sq(t)*(r*r+1)<=4*R*R
        inside+=1
assert C((F(1),F(0)),0,4)==(0,4)
assert mul((1,0),C((F(1),F(0)),0,4))[1]!=-4
exp=0
for n in range(1,60):
    for k in range(n):
        for j in [0,1,2,5,10,100]:
            assert 2*k+3+(4*k+2)*j<=198*n*(j+1)
            exp+=1
print(f'exact chart identities={count}; accepted box points={inside}; exponent checks={exp}; sign negative control=1')
```
Actual output: exact chart identities=33075; accepted box points=5243; exponent checks=10620; sign negative control=1. The finite model has one hyperbolic pair; all dimensions follow from the reality of h and product measure, not from samples. No new CI PASS claimed.

Pinned sources (all directly read):
- New/RealPlace/ComplexGauge.lean 86c2d26bfaf34292de7d1e79c1634b020b26c1f3, 157–184 (actual fib field), complexLevel at 29 onward.
- Lib/DiscreteSeries/Bruhat/ComplexPlace.lean 74d2fd4581e30ba76a2c6dbd7604848bf7e6f3d0, complexPlace definition.
- Lib/General/Measure/Place.lean 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975, 13–16 and 116–123.
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e, 294–295.
- New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db, vecsOfSize.
- Previous caller COMPACT_RUN134_SPRINT_CONE_FIBRE_DELTA.md b81809d46cd5a2a19d1fa3541673f8db33983a55.

Shared receipts: directly read RUN109 API run 46167991747 success; RUN132 actual persisted status 0113addfc38a85722c7e958cffa2fbde04e62dbb rc0 at 18:24:03 GMT, run 46292558378. Integration and independent audit notes 37e4ee3ae599bfbebc7365056f7509e6900e85cb / f19268abcff7aa2669bfe1fcf354ebf1cbfc078f record the six-root audit, 208027 terminal declarations and standard axioms; not rerun here. Directly fetched RUN133 subtractive_results.json 2ef020bd216757b5a82652a2c6602e1b82a32cc2: original 76149 code lines, attempted 76135, seven candidate deletions; actual fresh_pruned_build rc1, verified_net_reduction=false. The wrapper run 46298252918 success is not build success. Manager reports all seven deletions invalid due to apostrophe tokenizer; no accepted reduction. Do not rerun it. Current spine directly counted 4764 whitespace words, not a mathematical completion percentage or measured page count.

HANDOFF editor: replace the complex Gauge.fib OPEN clause at the existing B3 fixed-base fibre paragraph by this short Cauchy argument with exact original normalization; retain other-place gauge and other deep premises as OPEN, this human argument pending independent review. No separate main text.

RESUME HERE: after board check, derive the next actual complex Gauge.com supplier at ComplexGauge.lean 130–156 (exists_orthonormal_ker_lintegral_le): kernel dimension s+1, unitary projection, polar density cancels inverse power and exact original factorial/size budget. Keep the existing com geometric-volume input and all RealPlaceSizes premises; no repeat cone/Fourier work. Human reconstruction OPEN.
