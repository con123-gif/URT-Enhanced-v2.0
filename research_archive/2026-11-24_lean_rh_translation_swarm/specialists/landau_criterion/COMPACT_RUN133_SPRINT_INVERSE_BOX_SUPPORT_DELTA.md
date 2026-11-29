# RUN133 — inverse-box support at the actual B3 amplitude caller
29 November 2026, 18:16 GMT cycle. Source-matched human derivation, not an independent Lean replay or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission 0a6bd9bd7c38851ac3134ecf1dbaaaf607699a60; directly read sprint and lightning directive revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52, five linked URT checkpoints, live spine/ledger and manager board 18:12. Board assigns this exact B3 support; its line numbers 185–188 for FlatCharts were stale, actual pinned lines 194–199.

## Manuscript-ready insertion at RUN129, before the existing slice estimate
Retain the native Size filtration B_i, invertible hermitian split Gram J, group G of its isometries, fixed gauge Gamma and level F, b in Fin n (n=rho+1). Write f_b for the coordinate unit vector at besselFrame b (including z when b=rho), H_b=GT b, Q_{b+1}=unitriGroup (b+1), and P_b for coordinate projection that kills precisely the indices of floor < b. In particular P_b is only a coordinate mask, not an additional analytic projection requiring norm estimates.

If a in H_b, g has matrix size i, and F.IsNear (b+1) (a g), choose the native witness eta in Q_{b+1} with K=eta a g in the SAME box. Then
    a^{-1} f_b = P_b (g K^{-1} f_b).
Indeed g K^{-1}=a^{-1} eta^{-1}. Both inverses lie in their original subgroups. The Q condition on the column f_b says eta^{-1} f_b=f_b+w with w supported on earlier primal frame vectors. H_b fixes every earlier column, hence a^{-1}w=w; moreover a^{-1}f_b has zero earlier coordinates by floorGroup_apply. Thus P_b removes exactly w. This is floorGroup_apply_besselFrame with a^{-1} and eta^{-1}, not an equality of whole matrices or of the unmasked column. Includes last floor b=rho, and b=0 where w=0.

The box axiom gives all K entries in B_1. By the exact unitary inverse identity K^{-1}=J^{-1} K^* J, and Size.HasMatSize.mul (product sizes r+s+1), K^*J has size 3 and J^{-1}K^*J size 5. The two Gram matrices have size 1 and the star preserves size; thus no inverse determinant estimate or norm of a is needed. Consequently g K^{-1} has size i+5+1=i+6. Selecting its f_b column adds no sum cost (it is a coordinate vector), and masking only introduces zeros, which already belong to every B_i. Therefore orbitPoint b a = a^{-1}f_b is in vecsOfSize(i+6), exactly the native bound.

At WeightPlancherel.Gauge.amplitude_support_and_plancherel 141–152, for almost every sigma in H_b, f(sigma) != 0 yields IsNear(b+1)(sigma x) by the original pairing-kernel hypothesis. Put a=sigma t^{-1} in H_b, g=q x (size j), r=t^{-1}q in unipotentBelow b. The exact identity
    a g = (sigma r sigma^{-1})(sigma x)
uses the same t,q,x,sigma. Normalization by H_b gives sigma r sigma^{-1} in unipotentBelow b, hence in Q_{b+1} by the native subgroup inclusion. Nearness is invariant under left multiplication by Q_{b+1} (witness changes by right multiplication with inverse); therefore IsNear(b+1)(a g). Applying the preceding result gives
    t sigma^{-1} f_b = orbitPoint b a in vecsOfSize(j+6).
The same almost-everywhere premise, pairing-kernel support, Haar measure and all original gauge hypotheses survive. This supplies the precise support used in the RUN129 slice bound; no repeat of Fourier, no changed t or new normalization. The later floor-quadric fibre budget at size j+6 then has exponent 99 n (j+12), as in the native caller; its primitive mass/disintegration premises are retained.

## Adaptive path and evidence
Initially considered controlling a^{-1} as a full matrix (missing size hypothesis) and eta^{-1} separately (missing box membership). Both routes blocked. After substituting g K^{-1}, residual obligations became the protected column and size of one box inverse. The subgroup column identity closes the first with exact masking; the inverse formula closes the second using the same Gram and two products. Recomputed residual at the amplitude caller: one conjugacy and one near-equivalence, both already available in the native context. These merge with RUN129 support rather than opening a second proof. Unmasked equality and reversed matrix order are false, as the following executed exact rational model shows. No removal of dependencies, no general linear proof discovery.

Executed local Python/SymPy (10 group/column assertions including two negative controls, then 50 index checks):
```python
import sympy as s
J=s.zeros(5); J[0,4]=J[4,0]=J[1,3]=J[3,1]=J[2,2]=1
I=s.eye(5); f=I[:,1]; e=I[:,1]; v=2*I[:,2]; z=-v
H=I+e*(z.T*J)-(z+2*e)*(e.T*J)
N=I.copy(); N[0,1]=3; N[3,4]=-3
T=s.diag(1,2,1,s.Rational(1,2),1)
B=I.copy(); B.row_swap(0,4); B.row_swap(1,3)
S=J*H*J
assert all(M.T*J*M==J for M in (S,N,T,B))
sigma=S; a=sigma*T.inv(); q=T*N; g=a.inv()*N.inv()*B; x=q.inv()*g
assert N*a*g==B
assert g*B.inv()==a.inv()*N.inv()
P=s.diag(0,1,1,1,0)
assert a.inv()*f==P*g*B.inv()*f
assert a.inv()*f==T*sigma.inv()*f
assert g*B.inv()*f!=a.inv()*f
assert P*B.inv()*g*f!=a.inv()*f
u=sigma*N*sigma.inv()
assert a*g==u*sigma*x
assert all(u[:,k]==I[:,k] for k in (0,))
assert (N*u)*sigma*x==B
for i in range(50): assert i+6==i+(1+4)+1
```
These model checks are not proof of general ring/filtration or Haar statements; the algebra and pinned native lemmas above supply the human implication. Local lean executable absent. No fresh native reduction-engine or proof compilation, no duplicate CI registration. Existing native declarations remain unchanged.

Pinned source read:
- New/RealPlace/FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 (28–29,123–136,194–199).
- New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd (137–161).
- New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db (15–22,47–50,75–101).
- Lib/DiscreteSeries/Bruhat/FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac (26–27,64–99,151–152,186–191).
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e (63–64,288–295).

Shared evidence: directly reread baseline compute/rh-compact-urt-native-endpoint-join-20261128/status.json b79fa2f7645c9a43ba4568bea712d13dbb1a847c (pass rc0 928.49s, 28 Nov 17:15:03 UTC, run 46167991747), and three workflow job success labels. Parser continuation compute/rh-compact-run132-rank-parser-20261129/status.json returned 404, so no result inferred; board attributes preceding scalar failure to a sole parser error and one registered repair, integration/audit own receipt. No new terminal acceptance. Preserve RUN109/RUN119 and all original graphs.

HANDOFF editor/manager: insert the masked inverse-box column and recentering argument immediately before RUN129 Fourier slice at B3. Human proof still OPEN; no new claim of full rank or quantitative spread.

RESUME HERE: after manager board check, expand FlatCharts.hasFibreBound_floorQuadric_of_le 123–131 at its actual WeightPlancherel 153 caller: exact fixed-base fibre difference in the hyperbolic cone chart, size j+5 and original measure-preserving shuffle; retain the native gauge fib axiom as a separate premise. Avoid repeating the amplitude support or Fourier estimate.
