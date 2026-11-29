# RUN134 — fixed-base hyperbolic cone fibre at the B3 amplitude caller
29 November 2026, 19:16 GMT cycle. Source-matched human proof delta, not a new native Lean replay or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read current mission, pinned sprint 6369213f644dce0fd862090490e048b4723ba17e, lightning directive 915f23bed902066111065dbdf0c5c3342d15fb52, five checkpoints, live spine/ledger, AGENTS and manager board 19:12. Board assigns precisely FlatCharts 123–131 at WeightPlancherel 153. No independent overlay or alternate manuscript.

## Manuscript insertion at the input fibre of RUN129 (before sliced Fourier)
Let S=FloorPairs(b,m)=Fin m ⊕ {a:Fin rho | b≤a}, n=rho+1. Retain the same native gauge Gamma, place A, size filtration B_k, skew measure nu and floor basis F. In chart coordinates p=(t,x), w in the orthonormal block, z=(y,a) with x,y in A^S and a skew, use the actual flat chart
    K_beta(p,w,z) = ( C_beta(t,x,w,y,a), t, x, w, y ),
    C_beta = (star t)^(-1)_ring * tau * (delta^(-1) beta - h_H(x,y) - h_1(w,w)) + t a,
    h_H(x,y)=sum_s (star(x_s)y_s + star(y_s)x_s).
Here delta is skewUnit and beta is the original floor value from BigCell.floorQuadric; use the native ring inverse, including nonunits, not division on an implicitly restricted chart. The product residual measure zeta is volume on A^S times nu. The original measure-preserving shuffle of (((t,x),w),(y,a)) to ((t,(x,w,y)),a) gives the pushforward chart measure, then F.floorBasis gives the actual floorQuadric. This is not a Haar measure on the quadric itself.

Put S_(p,w)={z : K_beta(p,w,z) in vecsOfSize(j+4)}. Let K_0^H denote the zero-level chart with the orthonormal block removed, i.e. the same p=(t,x), residual (y,a), Gram hyperbolicGram S (0 : Matrix Empty ..). Define
    mu(p)=zeta {z : K_0^H(p,z) in vecsOfSize(j+5)}.
For z,z0 in S_(p,w), exact cancellation gives
    C_beta(t,x,w,y,a) - C_beta(t,x,w,y0,a0)
        = C_0^H(t,x,y-y0,a-a0).
Consequently K_0^H(p,z-z0) consists of that central difference, the unchanged t and x, and y-y0. The unchanged coordinates are in B_(j+4) hence B_(j+5); all differences belong to B_(j+5) by Size.sub_mem_ofSize. Thus for nonempty S_(p,w) choose any anchor z0 in that fibre and translate by -z0: S_(p,w)-z0 lies in the set defining mu(p). Translation invariance of the product Haar residual zeta (native measure_le_of_sub_mem) implies zeta(S_(p,w))≤mu(p). Empty fibres give zero. No measurable choice of anchor is required, since mu is defined independently of every anchor and of w. Crucially retain t,x and subtract only y,a; translating all coordinates or independently selecting new t is invalid. No division by t is added by this cancellation.

Measurability of mu follows from the measurable cone chart, compact size sets and product section measurability. In the cone chart the empty orthonormal coordinates have Dirac volume at the unique point. Using precisely the original shuffle with that Dirac factor, followed by the cone flat chart, the image of dp dzeta is quadricMeasure (hyperbolicGram S 0) 0. Thus by Tonelli
    integral mu(p) dp = quadricMeasure (hyperbolicGram S 0) 0 (vecsOfSize(j+5)) ≤ M.
This is FlatCharts.hasFibreBound_floorQuadric_of_le with the exact required chart map, measurable mu, s-finite residual measure, product map and size bound, not a separate claim about cone growth.

At the actual Gauge.hasFibreBound_floorQuadric specialization use m≤|S|≤m+rho (native FloorPairs cardinality) and the original Gauge.fib at index j+5:
    M = Lambda^(99 n ((j+5)+1)) = Lambda^(99 n (j+6)).
At WeightPlancherel.amplitude_support_and_plancherel 153 the RUN133 orbit support has size j+6, so substitute that index and get Lambda^(99 n (j+12)), exactly the input fibre budget in RUN129. Keep this separate from the arbitrary output HasFibreBound constant. The gauge fib field remains an explicit supplier, not proved by the chart cancellation. Place Haar, measurable chart, shuffle and size premises remain in scope.

## Adaptive selection and executed checks
Initially considered bounding the affine centre of each fibre directly (would need bounds on the inverse of t and the original beta term), and treating the whole quadric as product Haar (false measure identification). After fixing p and w, exact subtraction cancels beta and the orthonormal term; remaining obligations reduce to one size step, fixed-base translation, then the cone measure pushforward. Recompute: no centre or inverse size assumption survives; one native Gauge.fib and the common product-measure transport remain. This merges directly into RUN129/RUN133 input budget, no repeat of Fourier. No graph edge retired, no O(N) general proof discovery claim.

Executed local Python/SymPy exact complex arithmetic model (576 equalities, 2 negative controls, including totalized inverse at t=0 and empty hyperbolic block):
```python
import sympy as s
from itertools import product
I=s.I
def H(x,y):
    return sum(s.conjugate(a)*b+s.conjugate(b)*a for a,b in zip(x,y))
def chart(t,x,w,y,a,b):
    inv=0 if t==0 else 1/s.conjugate(t)
    return s.simplify(inv*(b-H(x,y)-s.conjugate(w)*w)/2+t*a)
count=0
for t,x,w,y0,y1,a0,a1,b in product([0,1,1+I],[(),(1+I,),(2-I,)],
        [0,2+I],[0,1+I],[0,2-I],[0,I],[0,2*I],[0,3]):
    yy0=(y0,)*len(x); yy1=(y1,)*len(x)
    dy=tuple(a-b for a,b in zip(yy1,yy0))
    assert s.simplify(chart(t,x,w,yy1,a1,b)-chart(t,x,w,yy0,a0,b)
                      -chart(t,x,0,dy,a1-a0,0))==0
    count+=1
assert chart(1,(1,),2,(2,),I,3)-chart(1,(1,),1,(0,),0,3)!=chart(1,(1,),0,(2,),I,0)
assert chart(1,(1,),0,(2,),I,0)!=chart(1,(0,),0,(2,),I,0)
assert count==576
```
Actual output: 576 exact chart differences; 2 negative controls. The general argument is the displayed algebra and Haar translation, not finite samples. No local lean executable; no new native check or reduction-engine execution and no duplicate CI.

Pinned sources:
- New/RealPlace/FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4, 101–136.
- New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd, 137–161.
- Lib/General/Measure/Place.lean 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975, 106,116–123.
- Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87, 265–275,422–426,497–502.
- New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db, 61–65.
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e, 294–295.
- New/RealPlace/ComplexGauge.lean 86c2d26bfaf34292de7d1e79c1634b020b26c1f3, 157–184 (next exact primitive).

Shared actual receipt: directly read persisted baseline status pass rc0 928.49s, run 46167991747 at 28 Nov 17:15:03 UTC; directly read same-q rank parser status pass rc0 1485.24s, run 46292558378 at 29 Nov 18:24:03 UTC, terminal object SHA256 c48309b6593e144e830ce64b9aa12c90e1bbcee237b681bb4f072616aa55b89b. Board and ledger record independent six-root audit, 208027 terminal declarations; I did not rerun it. This is accepted native integration, not human proof closure or net source compression. Existing subtractive source queue status returned 404, no result inferred. Preserve RUN109/RUN119/RUN132 and original evidence.

HANDOFF editor: one compact insertion at existing §3 B3 input fibre, retaining Gauge.fib OPEN; no separate main text. All original hypotheses unchanged.

RESUME HERE: after manager board check, derive actual ComplexGauge.RealPlaceSizes.gauge fib field at lines 173–184: exact complex cone chart and Cauchy density integral, with the same Lambda=L², j, and admissible number of hyperbolic pairs. Keep zero-measure singular t and product normalization explicit. Do not repeat fixed-base translation or Fourier. Human reconstruction OPEN.
