# RUN137 — finish the pointwise clauses of complex Gauge.com at its actual caller
29 November 2026, 22:15 GMT cycle. Source-matched human reconstruction, conditional on retained native geometric/measure primitives. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 0a7334f5cca1f92175b312b4680819abe79934be, spine 5b374cf701680e85f149249365f12042cc4a6cf4, ledger e075e5cae453ea467ae81a0b2de56e96723dde84. Read pinned sprint directive, five URT checkpoints and previous RUN136 b14a7ba9114f885b2c5e9470be6858eca5ebb7e5. Board's integral task is already executed in RUN136; complete its outstanding pointwise clauses, not another integral or Fourier variant.

## Manuscript-ready replacement at the single complex Gauge.com caller
Retain the original RealPlaceSizes and L≥rho, complexLevel with g=1, ball of Euclidean radius 1/4, same x∈boxSet, y∈positions and arbitrary v. Let e=orthonormalPart, J=J₁=the complex split Gram, N the restricted rows of 1−J specified in ComplexGauge.gauge. Stack C=[v; N x⁻¹ e; N (xy)⁻¹ e]. Choose the SAME O with CO=0 and O*O=1 supplied by the RUN136 polar integral. Write a=O*u, R=||a||², φ(u)=(ofReal(R/36))⁻¹. W is the original set in LevelGauge.com, i.e. vw=0 and (x⁻¹ew,(xy)⁻¹ew) is a close pair. For R>0, every complex t with |t|≤√R/9 has the witness w=O(t/R)a. Then u*w=t, ||w||=|t|/√R≤1/9, vw=0. For each h=x⁻¹,(xy)⁻¹, Nhew=0 implies Jhew=hew (the native restricted-row identity), and h preserves J while e*Je=1. Therefore ||hew||²=w*e*Je w=||w||². Both vectors have norm≤1/9; their difference has norm≤2/9<1/4. Thus w∈W, and the image u*W contains the closed disk of radius √R/9. Ordinary planar area implies its inverse volume is ≤81/(πR)≤36/R.

For the second pointwise clause, take any c satisfying the native universally quantified coefficient condition and choose the above w with t=√R/9. The native condition supplies z,z'∈closePairs with conjugate(c)t=z₁*Jz'₁−z₂*Jz'₂. Split the difference EXACTLY as z₁*J(z'₁−z'₂)+(z₁−z₂)*Jz'₂. Each close pair has first vector and difference norm<1/4, hence second vector norm<1/2. The native norm_inner_J₁_le bound (J is a Hermitian involution) gives modulus ≤1/16+1/8=3/16. Consequently |c|≤27/(16√R)≤3/√R, and the entire coefficient set has area≤9π/R≤36/R. For R=0, φ=∞ in ENNReal and both pointwise inequalities hold automatically; no division by zero and no assumption that W has finite positive image measure. The same measurable φ and fixed O now satisfy both pointwise clauses and RUN136's integral bound for all j: ∫φ^s≤Λ^{99n(j+1)}. This completes the complex Gauge.com human seam under the native rank/cardinality, Hermitian-coordinate, measure and size inputs, not the full Gauge construction, other-place fields or RH.

## Exact source and surviving dependencies
- New/RealPlace/ComplexGauge.lean blob 86c2d26bfaf34292de7d1e79c1634b020b26c1f3, final Gauge.com proof after exists_orthonormal_ker_lintegral_le: C, O, N, e, r=star(O* u) dot (O* u), r=0 split, disk witness, norm equality, coefficient bound.
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e, lines 66–81 and 283–301: exact closePairs, volumeExponent and BOTH pointwise inequalities.
- New/Filling/StableCells.lean 236a41919b3697e1e30c4be840140f6452642599, splitGram_mulVec; New/RealPlace/SobolevCell.lean e17e4a553395ce74293990336836cafe0b60d519 import context. Retain restricted N-row identity, e*Je=1, group preservation and norm_inner_J₁_le as native geometric inputs, as verified by direct inspection of the actual ComplexGauge proof, not separately replayed.
- Retain all seven RealPlaceSizes fields, original gauge normalization, x,y,v quantifiers, exact rank/cardinality and ordinary complex Lebesgue normalization (RUN136). Do not infer the coefficient property from the disk inclusion alone; the original bilinear-difference condition is essential. Do not conflate s and dim ker or use a different O in each clause.

## Adaptive navigation, evidence, handoff
Explore (a) bounding the full inverse operators, (b) exact kernel direction plus J-preservation, (c) separate norm bounds of both bilinear terms. Route (a) needs unavailable inverse operator bound in the pointwise context; choose (b). After the two exact norm equalities, the same disk witness pays both clauses. Recompute: (c) bounds the terms by 1/16+1/4=5/16, already enough but weaker; exact subtraction before norms pays 3/16 with the already available close-pair difference. Select this same-context route. R=0 branch discharged by ENNReal top, not by artificial positivity. No duplicate build, no graph/source retirement or O(N) general proof-discovery claim.

Executed local Python exact rational complex scalar checks (600 nonzero cases) and a conjugation negative control; five rational radius/area checks. Reproduce:
```python
from fractions import Fraction as F
from itertools import product
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def star(x): return (x[0],-x[1])
def scale(a,x): return (a*x[0],a*x[1])
def sq(x): return sum(t*t for t in x)
vals=[(F(a),F(b)) for a,b in product(range(-2,3),repeat=2)]
count=0
for u,t in product(vals,repeat=2):
    r=sq(u)
    if not r: continue
    w=mul(scale(1/r,t),u)
    assert mul(star(u),w)==t and sq(w)==sq(t)/r
    count+=1
assert mul(star((F(0),F(1))),(F(1),F(0))) != mul((F(0),F(1)),(F(1),F(0)))
assert F(2,9)<F(1,4) and F(1,4)*F(1,4)+F(1,4)*F(1,2)==F(3,16)
assert 9*F(3,16)<3 and F(81,3)<36 and 9*4==36
print(f'complex scalar identity and squared norm: {count}; conjugation negative control: 1; exact radius/area budget checks: 5')
```
Actual output: complex scalar identity and squared norm: 600; conjugation negative control: 1; exact radius/area budget checks: 5. These are regressions, not proof of general geometry. General argument above uses exact linear algebra and measure monotonicity. No local Lean executable (command -v lean produced no path); no native rh_scan/prune or new replay. Independent review remains outstanding. Direct API reconfirmed all three jobs success for 46167991747 and 46292558378; accepted integration receipt 37e4ee3ae599bfbebc7365056f7509e6900e85cb. Not a fresh native replay, no accepted subtractive change. Canonical editor's 21:58 ledger reports 5870 words (necessary scope additions, not proof completion or ten-page count).

HANDOFF editor/manager: combine RUN136 and this paragraph at the existing complex Gauge.com reference, replacing the corresponding pointwise OPEN marker only with a conditional source-matched derivation. Preserve geometric/measure primitives, other-place Gauge.fib/com, Haar/chart, size and other B3 gaps. Do not add a competing lemma or retire source.

RESUME HERE: read next manager board; if no reassignment, identify the actual non-complex Gauge.com supplier in the pinned real-place dispatch and isolate its differing native measure/field hypotheses before attempting a parallel pointwise reduction; do not extrapolate the complex disk argument or repeat it. Human RH remains OPEN.
