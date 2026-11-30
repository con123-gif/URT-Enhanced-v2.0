# Theta RUN148 — unit CM discriminant from a finite two-isogeny cycle

30 November 2026. Human source-matched proof delta for the actual A1/A2 supplier CMLattice.norm_disc_eq_one. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 07:12 board d7df1201eefa2a71d914173a955836ee761a124a assigns this exact seam. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 134f9443b6a925068df117fb40c928f5476345c2, ledger 3e0b0ddbb33da08a50a69986d154d6db8cbe2d4e read; prior RUN147 81deede8d4aa141ecec60326b1f2889e55be982c reused. Five lightning checkpoints consulted and both pinned mission revisions checked.

## Actual statement and shared callers
For d prime 7 mod 8, C : CMLattice d, p any prime and any embedding iota : C -> C_p, prove |iota(a1(C))^4 - 64|=1. Source IntegralParameter.lean 106–145 blob 9dc955b1e8a0650c27c8eda49f6e4adaf94680bd. Same conclusion feeds norm_a1_le_one, naiveHeight_spec (RUN147), and via coefficient integrality the formal phiSeriesRing. Do not add p odd, ordinary reduction or a continuity assumption on iota.

## 1. Exact two-isogeny identities
Set omega=(1+sqrt(-d))/2, t=C.t, T=omega*t, R=t-T modulo Lambda. Since omega(1-omega)=(d+1)/4 is even, omega acts as an idempotent on the two-dimensional F2-vector space E[2]=(1/2 Lambda)/Lambda. The CMLattice guards say t,T,R are nonzero and distinct: t=T would give R=0, T=R would give t=0. Thus T and R span respectively the image and kernel of omega, each of dimension one. The fractional ideal J=O+O*(-omega/2) acts on Lambda by forming Lambda+Z*T: indeed omega/2 Lambda modulo Lambda is the image of omega on E[2]. This is the coset identity hf in the native proof.

For any D with Lambda_D=u J Lambda_C, u nonzero, the image of t under z->uz is a nonzero point of order 2 killed by omega; by the identical guards on D it equals t_D-omega*t_D modulo Lambda_D. Hence u(t-T) represents this same point. Write S_L(z)=sum_{lambda in L}(lambda-z)^(-4) away from L, G4(L)=sum_{lambda in L,lambda!=0}lambda^(-4). Splitting the larger lattice into two cosets, then scaling, gives
    u^4 G4(D)=G4(C)+S_C(T),
    u^4 S_D(t_D-omega*t_D)=S_C(t-T)+S_C(t).
This is absolute convergence at exponent four, and is the source S y z reindexing (lines 134–140). In particular the scale u cancels from the ratio.

Put e=wp(t), f=wp(T), g=wp(t-T). They are three distinct cubic roots: wp'=0 at nonzero half periods; distinctness follows from sigma addition since both sum and difference of distinct nonzero half periods are outside Lambda. Thus e+f+g=0 and g2=12e^2-4 by the CMLattice normalization. Set r=g-e, s=f-e. Differentiating the cubic or comparing its derivative at e gives (g-e)(f-e)=1, so s=1/r and e=-(r+1/r)/3; r!=0 and r^2!=1 (distinct roots). The original wp'' identity and fourth-power sum give S(z)=wp''(z)/6 at nonzero half periods. Therefore
    S_C(t)=1/3, S_C(T)=s(s-r)/3, S_C(t-T)=r(r-s)/3.
Use g2=60G4. Define v_C=240G4(C)/S_C(t-T)-16 and b_C=a1(C)^4-64=144e^2-64. With the source normalization and same D as above, substitution gives the exact rational expressions
    v_C = 16/[r^2(r^2-1)],
    b_C = 16(r^2-1)^2/r^2,
    v_D = -256(r^2-1)/r^4.
Here v_D=(4g2+240S_C(T))/(S_C(t)+S_C(t-T))-16, and its denominator before scaling is r^2/3, nonzero. Consequently the two actual native identities are
    v_D = -b_C v_C,
    (48+v_C+b_C)(-v_D)=4096.
Every v and b here is nonzero. No p-adic division by 2 has occurred: this calculation is in characteristic zero before applying iota.

Source: CurveTheta.lean cd276f383c2768ee6039051e407ecac800a7f0d7 lines 53–62 (wp' zeros and derivative), 81–91 (normalizations and guards), 196–239 (existence of normalized CM representatives and principal-class scaling), 296–308 (cubic/discriminant), 369–373 (half-point relation); SigmaFunction.lean 08de17d5fa2f0e4c4cbc61c22d99a85ec367294e 169–181 (sigma zero and addition). Retain the classical elliptic identities wp'^2=4wp^3-g2 wp-g3, g2=60G4, wp''=6 sumInvPow(z,4), their convergence, and normalized CM representative theorem as original suppliers, not derived here from first principles.

## 2. One short valuation-cycle argument, including p=2
The class of J has finite order h in the imaginary quadratic ideal class group. Use the original normalized representative existence to choose C0=C,C1,...,C_(h-1), successive scaled J multiples, and choose the final C_h=C0 literally: J^h is principal and the accumulated nonzero scalar can be absorbed in the last scaling u. This works also h=1; no assumption that J generates the whole class group or that different representatives have equal v is required. This replaces the native repeated-product induction in the human exposition.

Write x_i=|iota(v_i)|>0, B_i=|iota(b_i)|>0 and c=|4096|, with 0<c<=1 and |48|<=1. Indices modulo h. The two identities imply
    x_(i+1)=B_i x_i,    c=x_(i+1)|48+iota(v_i)+iota(b_i)|.
First all x_i<=1: if a maximum x_i>1 then B_i<=1, so the unique largest summand in the absolute value is v_i and x_(i+1)=c/x_i<1. A step from x_j<=1 to x_(j+1)>1 is impossible: B_j>1, hence the unique largest summand is b_j and c=x_(j+1) B_j>1. Following the finite cycle back to the maximum is a contradiction.
Next all x_i>=c: if a minimum x_(j+1)<c, then the second equation forces the sum to have norm >1. As x_j<=1 and |48|<=1 this forces B_j>1, so x_j=x_(j+1)/B_j<x_(j+1), contrary to minimality.
Finally if any B_i>1 the unique-largest-summand rule gives x_(i+1)=c/B_i<c, already excluded. Thus B_i<=1 for every i, and
    product_i B_i = product_i (x_(i+1)/x_i) = 1.
Every B_i is exactly one. In particular the desired discriminant of C is a p-adic unit. For p=2 c=2^(-12), not 1: the proof expressly retains this lower bound rather than treating 4096 as a unit. No estimate relies on a discrete value group.

## Adaptive navigation and verification
Route 1: attempt direct bound of b_C from the two local identities. Obstructed because a single edge can have a nonunit b; retain full original finite class cycle. Route 2: use maximum to eliminate x>1; this changes the state to x<=1 simultaneously over the entire cycle. Recompute: lower-bound failure now forces a strictly smaller predecessor, so eliminate it by minimum. Merge the common interval state c<=x<=1 with the product telescoping, proving the exact unit result. Route 3: derive the two identities with separate theta expressions; pivot to shared half-period roots and coset sum, cancel u before estimates. No retranslation of RUN147 or Tate bound; both consume the same discriminant. This is local adaptive mathematical reasoning, not an executed general graph-search benchmark.

Executed locally: Python/SymPy exact rational simplification, both identity residuals zero. Reproduction:
```python
import sympy as S
r=S.symbols('r',nonzero=True); s=1/r
e=-(r+s)/3; f=e+s; g=e+r
g2=12*e**2-4; b=144*e**2-64
ST=(f-e)*(f-g)/3; St=S.Rational(1,3); Sg=(g-e)*(g-f)/3
v=S.factor(4*g2/Sg-16); w=S.factor((4*g2+240*ST)/(St+Sg)-16)
assert S.cancel(w+b*v)==0
assert S.cancel((48+v+b)*(-w)-4096)==0
for p,a,c in [(2,4,12),(3,1,0),(5,0,0),(7,0,0)]:
    states=list(range(-20,21)); edges=[]
    for x in states:
        for y in states:
            vals=[a,x,y-x]; low=min(vals); target=c-y
            if target>=low and (vals.count(low)>1 or target==low):
                edges.append((x,y))
    reach={x:{x} for x in states}
    for x,y in edges: reach[x].add(y)
    for k in states:
        for x in states:
            if k in reach[x]: reach[x]|=reach[k]
    cyclic=[(x,y) for x,y in edges if x in reach[y]]
    assert all(x==y and 0<=x<=c for x,y in cyclic)
    print(p,len(edges),len(cyclic),sum(x!=y for x,y in edges))
```
Outputs (p, possible edges, cyclic edges, nonunit edges): (2,35,2,33), (3,41,1,40), (5,41,1,40), (7,41,1,40). Total 6724 candidate ordered pairs; 158 allowed edges, only 5 cyclic edges, all units. 153 nonunit edges demonstrate why local upper/lower bounds without cycle closure are insufficient in this valuation relaxation. Finite test is an overapproximation of valuation possibilities, not actual CM points; the symbolic cycle proof covers arbitrary real-valued valuations. No new Lean replay, scanner/pruner execution or dependency deletion. Actual GitHub job lists for RUN109 46167991747, RUN119 46232195227 and RUN132 46292558378 reread, 9/9 completed success. No duplicate dispatch. Human proof delta conditional on classical named original elliptic/CM suppliers, pending independent audit and integration. No native patch or source-reduction claim. Canonical manuscript remains OPEN.

RESUME HERE: at CurveTheta.lean 196–222 inspect the normalized CM representative existence supplier (the exact fourth-root scaling and proof that both split half-points survive); derive a short human version or identify its first unpaid geometric lemma. Do not repeat the finite-cycle proof. HANDOFF editor/integration/audit/manager for the existing A1/A2 CM seam only.
