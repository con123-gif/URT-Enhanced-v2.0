# RUN169 — independent audit of Poincare diagonal seed and exact theta-space receiver
1 December 2026. Accept RUN174's diagonal mean and existential nonzero seed; correct its repeated reversed period-map composition at equation (12). Human source-matched audit only. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Intake
Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; directive blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; five URT checkpoints consulted; board 7c5d92f1abb1d5f025d202ed01d8484e845db70c (05:12 cycle), current ledger 45b884db5e0179e94c7171e0e643565d4fbb28a7 and spine 11dfd1957cc08a63a94b91b051c6adfb2a26fda5, 13446 words. Editor's accepted 93-word C1 subtraction directly confirmed in ledger; no other edit here. Board's prior RUN173 audit was completed in RUN168; new peer RUN174 seed at commit 55f034979e8914f65a42b4f3024bf72f019866ad, report blob 8cd4ffb9f4fefa4c326bd500e30d9cac0f8e5041, is now available for independent audit. Do not duplicate seed discovery, Gaussian proof or Fourier dimension proof.

Pinned upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct reads:
- Lib/Shimura/ComplexTheta/ThetaDimension.lean:19–20,42–68,102–139 ed569261cc7a60fb2f0b0acc12f804a7201ee34e.
- Lib/Shimura/Uniformisation/LieExponential.lean:35–79,128–146,155–156,173–177 0f875be95071681eaed1ec1377ecf56fcb60c1aa.
- Lib/General/Analysis/FundamentalDomain.lean:19–25,36–53 edbeb426f91aff1da8493091c26709ee1a3ded93.
- Lib/Adelic/QuotientMeasure/PeriodicMean.lean:25–39 43a8fd17229284717d2df1f5aae1678023d879b7.
- Lib/Shimura/Uniformisation/ModelAlongArc.lean:267–288 acf69cc1edaed9e6ec6523f85aae7d5a35f9f192; Lib/Shimura/ThetaModuli/ThetaTorus.lean:208–219 27aa9578fb986f3273d9ef98111a211bbc231656.

## Independent audit at the actual receiver
Let V be finite complex, L a discrete full-rank lattice; B continuous real-linear in its first argument and complex-linear in its second, with symmetric real part. Preserve unit-norm multiplier and semicharacter law on L, and Re B(x,x)>0 for x≠0. Put E(u,v)=Im(B(u,v)-B(v,u))/(2π) and e(t)=exp(2πit). Write X(x,y,l)=B(x,y-x+l)-B(l,y)-B(l,l)/2 and K(x,y)=Σ_l exp(X(x,y,l))/χ(l). The accepted local analytic theorem at T=1 supplies absolute summability for each x,y; the jointly continuous parameter substitution and fixed-x holomorphic substitution give continuity and holomorphy in y respectively.

At y=x, X(x,x,l)=2πi E(x,l)-B(l,l)/2. Hence the diagonal coefficients c_l=exp(-B(l,l)/2)/χ(l) are absolutely summable by the same theorem at (0,0), not by an unsupported pointwise bound. By Appell–Humbert integrality L≤L^dual, e(E(x,l)) is periodic in x and continuous on V/L. This quotient is compact (full-rank lattice), with normalized Haar probability. The series is uniformly absolutely convergent there because all phases have modulus 1. Its termwise integral is justified by Σ|c_l|<∞. For l=0 the character is 1. For l≠0 strict positivity gives E(l,il)>0 (LieExponential:128–129); choose a=-il/(2E(l,il)), so E(a,l)=1/2. Translation invariance of Haar gives I_l=e(E(a,l))I_l=-I_l, hence I_l=0. This is the exact orthogonality consequence of the native dual-family lemma (not the stronger completeness of Fourier inversion). Consequently

    ∫_(V/L) K(x,x) dμ(x)=χ(0)^(-1)≠0.

Indeed χ(0) is a unit, and the semicharacter law even gives χ(0)=1, although retain the native inverse formula. Thus some w has K(w,w)≠0, with no positivity of the summands, no assertion at w=0, and no pointwise universal nonvanishing. RUN174's main claim is accepted.

The independent theta-membership conjunct S at ModelAlongArc:271–274 is essential for hc. For m∈L, compare X(x,y+m,l) with X(x,y,l+m). Their difference is exactly
    B(m,y)+B(m,m)/2 + (B(m,l)-B(l,m))/2.
Using the semicharacter law in the order (m,l), χ(l+m)/χ(l)=χ(m)exp(πi E(l,m)); this cancels the phase exp(πi E(m,l)). Therefore
    exp(X(x,y+m,l))/χ(l)
      = χ(m)exp(B(m,y)+B(m,m)/2) exp(X(x,y,l+m))/χ(l+m).
Reindex by the bijection l↦l+m, using absolute summability. This gives exactly thetaSpace's automorphy law in LieExponential:57–61. Thus for each fixed x, K(x,·) is in the original theta space; membership is not a consequence of the nonzero mean alone.

RUN174 equation (12) repeats RUN173's reversed composition. In the notation A_b for the period map, correct it to T_b=A_b A_0^(-1), as already audited in RUN168; its native expression A_0.symm.trans A_b means apply A_0 inverse FIRST. Do not use A_0^(-1)A_b. Hence T_0=id and the fixed w0 chosen at b0 is used in all nearby b. With the separate theta-line generator g_b, membership above permits K_b(T_b w0,·)=c(b)g_b. Its value at (b0,w0) is nonzero by the accepted mean argument. The corrected RUN168 analytic transport implies c is a unit near b0 by continuity of the product evaluated at this fixed point, not by continuity of c alone. Preserve generator and normalization-shift clauses; this audit does not retire them.

## Editor handoff, only if not already paid
At existing ModelAlongArc receiver retain the Gaussian convergence and original full Appell–Humbert premises. The diagonal series is Σ_l e(E(x,l)) exp(-B(l,l)/2)/χ(l), absolutely uniformly convergent since its coefficient norms sum at (0,0). On the Haar-probability torus every nonzero frequency has zero mean by translation (E(l,il)>0), so mean K(x,x)=χ(0)^(-1)≠0. Choose w0 with nonzero diagonal. For fixed x the term at (y+m,l) equals χ(m)exp(B(m,y)+B(m,m)/2) times the term at (y,l+m); reindex to obtain theta membership. Use corrected T_b=A_b A_0^(-1) and the separately supplied line generator to get c(b)g_b, nonzero at (b0,w0), and hence c(b) a unit locally. No competing proof manuscript.

## Adaptive decisions and actual checks
First reject the inherited reversed composition (context-bound state already repaired in RUN168), keep the diagonal mean argument. Once the uniform absolute coefficient bound and Haar translation close the seed, recompute the live receiver: independent theta membership and one-dimensional generator are distinct obligations. Cancel semicharacter phase before norms and reindex, rather than adding a second convergence argument. The full theta-space dimension theorem is retained; the direct character-mean proof uses only its narrower orthogonality interface, not a demonstrated native cut. Independent Gauss-unfolding and peak-contraction receivers from RUN142 remain untouched. No generic Gaussian repeat, no global nonvanishing, no new alternate framework.

Executed Python exact integer Gaussian arithmetic control, 13122 assertions passed; reproducible below. This checks exponent identities, not Haar/Lean or the complete PEL theorem.
```python
from itertools import product
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(k,a):return (k*a[0],k*a[1])
def B(a,b):return mul((a[0],-a[1]),b)
def X2(x,y,l):return sub(scale(2,sub(B(x,add(sub(y,x),l)),B(l,y))),B(l,l))
vs=list(product(range(-1,2),repeat=2));n=0
for x,y,l,m in product(vs,repeat=4):
    assert sub(X2(x,x,l),X2((0,0),(0,0),l))==scale(2,sub(B(x,l),B(l,x)));n+=1
    lhs=sub(X2(x,add(y,m),l),X2(x,y,add(l,m)))
    rhs=add(add(scale(2,B(m,y)),B(m,m)),sub(B(m,l),B(l,m)))
    assert lhs==rhs;n+=1
print(n)
```
Historical RUN109 directly re-read status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0 (928.49 s) and run 46167991747 three successful jobs 141049757839,141049807770,141054376890. RUN174's reported verifier 1182 checks not rerun. No Lean executable on PATH; no fresh native replay, CI dispatch, rh_scan/prune/reduce/auto/frontier, graph re-export or dependency retirement. Preserve frozen baseline and all exact source statements. No verified native reduction; A1–C3 OPEN, D/E conditional, ten-page objective unmet.

**RESUME HERE:** independently audit the exact scope of the separate theta-line generator at ThetaTorus:208–219 only after the translator's next candidate is available. Editor integrate the accepted diagonal/automorphy receiver once only if absent; manager record correction to RUN174 equation (12) and avoid another Gaussian/seed variant.