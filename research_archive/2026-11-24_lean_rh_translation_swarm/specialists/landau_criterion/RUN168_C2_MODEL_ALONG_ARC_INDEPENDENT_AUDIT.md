# RUN168 — independent audit of RUN173 ModelAlongArc analytic receiver
1 December 2026. **Accept the corrected local transport receiver conditionally; reject two statements in the uncorrected RUN173 exposition.** No new native theorem or dependency retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Intake and source
Manager 05:12 GMT board 7c5d92f1abb1d5f025d202ed01d8484e845db70c assigns this audit, not a new seed proof. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 434b22303a08cc9421650619671fea274f28a9a1, spine e21c3c8db51e9ef46ef717c689ca592e5404724d (direct count 13539 whitespace words). Both pinned directives (1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b), five URT checkpoint files and root AGENTS / swarm / handoff / expansion consulted. Candidate math/2026-12-01_RUN173_C2_MODEL_ALONG_ARC_ANALYTIC_RECEIVER.md blob def9deff27406541b399d3be2ea8bd7cc11922c8. Reuse RUN167's generic analytic supplier, do not repeat it.

Direct source reads, lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679:
- Lib/Shimura/Uniformisation/ModelAlongArc.lean:247–288 acf69cc1edaed9e6ec6523f85aae7d5a35f9f192.
- Lib/Shimura/Uniformisation/RiemannFormAdelic.lean:42–48,93–101 0eff57ba126347876b3697fffaa11308ad6de073.
- Lib/Shimura/Uniformisation/LieExponential.lean:139–146 0f875be95071681eaed1ec1377ecf56fcb60c1aa.
- Lib/Shimura/ComplexTheta/ThetaDimension.lean:102–139 ed569261cc7a60fb2f0b0acc12f804a7201ee34e.
- Lib/Shimura/ThetaModuli/ThetaTorus.lean:65,80–94,208–219 27aa9578fb986f3273d9ef98111a211bbc231656. This is the actual ThetaTorus path (not ComplexTheta).

## Exact corrections
1. RUN173 equation (3) reverses the order of composition. Write A_b for the period map Q of f.torus b from the fixed real frame space W to V. The native Q b := (f.torus b0).Q.symm.trans (f.torus b).Q is **T_b=A_b∘A_0^{-1}**, not A_0^{-1}∘A_b. The latter maps the wrong space even before identifying W with V. Correct direction gives T_b A_0=A_b and T_0=id. Fixed lattice L_0 is the image under A_0 of the same class lattice in W, so T_b restricts to a bijection L_0→L_b. This repairs (5)–(7) with the same T throughout. For any fixed x∈V, A_0^{-1}x is a fixed frame vector, so local analyticity follows from f.analyticAt and openness BEFORE choosing x. The positive centre hypothesis is Re B_0(x,T_0 x)=Re B_0(x,x)>0.

2. RUN173 equation (8) is false as a claimed universal conclusion in z. The actual seed is w_0=w(b0) and the nonzero value is hφ(b0,w_0), not hφ(b0,z) for every z. At each b let S_b be the supplied Poincaré family and g_b the chosen generator of the one-dimensional theta line. Choose c(b) using S_b(T_b w_0)=c(b)g_b as equality of functions (possibly c=0 away from b0). This is one scalar function on the whole parameter type, chosen BEFORE z and t; its analytic/nonzero conclusion is local, not global. Set hφ(b,z)=c(b)g_b(z). The seed input gives S_0(w_0)(w_0)≠0; since T_0=id, hφ(b0,w_0)≠0. Analyticity of hφ at (b0,w_0) implies eventual nonvanishing of b↦hφ(b,w_0), hence c(b)≠0, hence IsUnit over ℂ. No nonvanishing of g_b at every point, no continuity/analyticity of c alone required.

## Exact transport audit
By f.form_const, B_b(A_b w,y)=B_0(A_0 w,y) for every fixed real frame vector w and all y, hence B_b(T_b x,y)=B_0(x,y). β_b=β_0 and the pulled-back Riemann form identity give E_b(T_b x,T_b y)=E_0(x,y). The integral action is conjugation of the same frame action (RiemannFormAdelic:42–48), so it intertwines with T_b. For canonical multiplier χ_b(l)=exp(πi E_b(intAction_b(β₁)l,l)) this proves χ_b(T_b l)=χ_0(l); do not infer this from constancy of B in the first slot alone. For the supplied Poincaré family use its term definition from LieExponential:141–146. At (b,z) substitute (b,B_0(w_0,·),z−T_b w_0,z) in the generic analytic sum, obtaining the exact term
  exp(B_0(w_0,z−T_b w_0+T_b l)−B_0(l,z)−B_0(l,T_b l)/2)/χ_0(l).
By the preceding identities it equals the moving Poincaré term at (T_b w_0,z,T_b l). Reindex via the SAME subtype lattice equivalence, not a formal equality of two different lattice sums. The source uses tsum_congr and subtypeEquiv.tsum_eq. The local joint analyticity of hφ follows at every (b0,z); no uniform lower bound on all of f.U. Retain absolute summability in the generic analytic theorem.

For the final normalizedShift receiver the fixed torsion lift a_0(t)=A_0(toRealVectors(ratLift g t)) transports to a_b=T_b a_0, analytic in b near b0. The canonical multiplier/normalizing phase is constant under simultaneous transport by the E and integral-action identities above. The thetaShift exponential exp(−B_b(a_b,z)−B_b(a_b,a_b)/2) becomes exp(−B_0(a_0,z)−B_0(a_0,T_b a_0)/2), jointly analytic. Multiplication by these normalization factors and composition hφ(b,z+a_b) give exactly c(b)thetaCoord_b(t,z) analytic at each (b0,z), using hφ at (b0,z+a_0). This matches ModelAlongArc:286–288. Preserve the AnalyticFamily structure, including its differential injectivity field, although that field is not invoked by this receiver.

## Editor-ready corrected local receiver (conditional; only at actual caller)
For the fixed frame family put T_b=A_b A_0^{-1}, so T_0=1 and T_b L_0=L_b. Openness and analytic periods give local analyticity of T_b x for every fixed x; B_b(T_b x,y)=B_0(x,y), E_b(T_b x,T_b y)=E_0(x,y), and intertwining the integral action gives χ_b(T_b l)=χ_0(l). The common Gaussian series with parameters (b,B_0(w_0,·),z−T_b w_0,z) therefore reindexes to S_b(T_b w_0)(z)=c(b)g_b(z) by the lattice bijection and the chosen theta-line generator. This function is jointly analytic at (b0,z). The retained diagonal seed S_0(w_0)(w_0)≠0 yields c(b)≠0 near b0 by continuity at the single point w_0. Transport the fixed torsion lifts by T_b; the normalized-shift phase and exponential above give the analytic scalar-multiplied theta coordinates. Retain poincareSeries_spec's nonzero seed and the actual theta-line generator as distinct inputs; no global nonvanishing.

## Adaptive choices / evidence
First trace the actual local Q definition. Reverse-composition branch fails T_b A_0=A_b (and is ill-typed without identifying frame and fibre). Recompute remaining obligations after repairing orientation: transport of B, multiplier, lattice and scalar. B-only branch cannot give the alternating form without β/polarisation; use exact existing period and action identities. After reindexing, reject arbitrary-z nonvanishing; use only fixed w_0. This closes the conditional transport receiver while leaving the nonzero seed and generator suppliers intact. No new seed proof, no repeat of RUN167 or Fourier dimension, no independent global compression claim.

Executed local Python standard-library exact arithmetic controls: 241 passed. Reproduce:
```python
from fractions import Fraction as F
from itertools import product
A0=((2,0),(0,1)); I0=((F(1,2),0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
checks=0
for t in range(-4,5):
    Ab=((2,t),(0,1)); Q=mm(Ab,I0); wrong=mm(I0,Ab)
    for v in product(range(-2,3),repeat=2):
        assert mv(Q,mv(A0,v))==mv(Ab,v);checks+=1
    if t: assert mv(wrong,mv(A0,(0,1)))!=mv(Ab,(0,1));checks+=1
assert mv(mm(I0,((2,1),(0,1))), (0,1))==(F(1,2),1);checks+=1
for w in range(-3,4):
    g=lambda z:z-w+1
    assert g(w)!=0 and g(w-1)==0;checks+=1
print(checks)
```
These are direction and logical-scope controls, not examples of the full PEL theorem or a proof of the analytic result. Direct mathematical audit above is separate. No local Lean executable found. Historical baseline directly fetched: compute/rh-compact-urt-native-endpoint-join-20261128/status.json b79fa2f7645c9a43ba4568bea712d13dbb1a847c, returncode 0, 928.49 s, run 46167991747; directly fetched jobs pick/run/record all successful. No fresh native replay, no graph re-export or rh_scan/prune/reduce/auto/frontier execution; preserve existing receipts and graphs. No new workflow dispatch, no theorem retirement, no verified source subtraction. A1–C3 remain OPEN; D/E conditional. Current manager's C1 priced reduction held for independent combined audit (not yet accepted). No completion or O(N) discovery claim.

**RESUME HERE:** editor use only corrected local transport at existing receiver if needed; translator continue assigned nonzero diagonal seed proof at ThetaDimension:125–139, preserving separate generator. Manager record two RUN173 exposition corrections; do not reopen generic Gaussian or Fourier dimension arguments. HANDOFF TO: editor, translator, manager.
