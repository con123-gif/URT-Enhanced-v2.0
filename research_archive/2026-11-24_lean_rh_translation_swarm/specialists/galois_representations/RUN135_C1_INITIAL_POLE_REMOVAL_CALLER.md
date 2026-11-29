# RUN135 — initial pole removal at the existing C1 crystalline caller
29 November 2026. Conditional manuscript delta for the compact pinned proof, credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/New/Lift/FewLowJumps.lean a86b9c32285a38ddc23f0debec7484c93e21e229, lines 108–126 (h₁), LongGap.lean a94786663aac435dfdc1ec846046c87f00ddad141 lines 153–154,317–323,366–404, HodgeExpansion.lean 7f8955989647bee0ddf549506d1488cf09536046 lines 30–40. Expanded explanatory sibling at SAME pin grh/src/New/Congruences/Lifting/FewLowJumps.lean 1b7f71c83528ab5874ea473df318a240b6ef530e lines 409–575 independently compared, not a replacement source. Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 6369213f644dce0fd862090490e048b4723ba17e, lightning directive and five linked checkpoints, board 0a7334f5cca1f92175b312b4680819abe79934be, ledger c9407b083a17e376af171557779303e212640033, live spine 0a2b50b192ef7326b75a3af85fb11205f4268fe3. Exactly the manager's Galois assignment following RUN134 e4fa7136549f65b8506919aeb5b64516413a937e.

## Manuscript delta: replace “initial lift costs a n_i” with its derivation
Keep the same unramified chart, p>=5, letter i, pairing side S, parameters a,eta,W,b, sign windows, hb_le, hb_gt, hs, hn, hr of FewLowJumps. Put H=2a+eta, D=raisedAtE H, L_t=raisedAtE t (L_t(0,u)=t-u; at higher levels =-u), X_t=locKisinPart(extLattice.withExponents i L_t) intersect S.deepElements i D, C_t=projTrivLoc(X_t), C=range(constantAt i). Thus C_t is the literal deepConstants i t D. All are Z_p-submodules, nested C_(t+1)⊆C_t⊆C.

The source's point-lifting X supplies a point over p^s constantAt(i,d) for any s, with depth D and own exponents improvedExponent(L_(-(a-s)),D), where a-s is natural subtraction. Indeed u<=b_j+W+eta<=(p-3)a<=(p-3)(s+(a-s)) on every jump; the cokernel annihilator is p^s E^(a-s). Only level-0 steps occur in the depth-raising interval [-(a-s)-u,H-u). For y in it, y+u lies in [-a,H). If |u|<=eta, |y|<=2a+2eta; if u=±(b_i+w), 0<=w<=W, then |y±b_i|<=2a+eta+W with the sign matching u. Both fit the original radius 6(a+eta+W). The NoMultipleNear supplier yields the new depth at no extra p-cost because differentExp=0. This retains the point-lifting and period-ring theorem as named suppliers, not an independent proof of them.

At s=0 the improved exponents dominate L_-eta: for u<-a use D; for u>=-a one needs u>=-eta, and the missing interval [-a,-eta) contains no jump by the low/far windows and b_i>6(a+eta+W). For higher levels improvedExponent(-u,-u)=-u. Hence C_-eta=C. At s=a the cutoff is u=0; for u<0 use D, and for u>=0 min(H-u,0)>=-u. Therefore p^a C⊆C_0⊆C_(t+1) whenever t+1<=0.

Now fix -eta<=t<0 and m=k.f*S.jumpMultiplicity i t. Take m+1 points in X_t. The extension lattice has at most the side multiplicity at the NONZERO jump t (jump_extension_le); this is why the induction stops before t=0. At level 0, L_t(0,t)=0 and L_t(0,v)>0 for every v<t, so the native primitive relation LongGap.exists_comb_of_jumpMultiplicity_le applies with the same chart and bound m. It gives a Z_p-combination z, with one coefficient exactly 1, in the sum of the exponent lattices L_t+1_at_E and R=raiseExponent L_t 0 t. Since the first exponents are pointwise >=R, the first lattice is contained in the second: absorb that summand without dividing by E or introducing a kernel assumption. Thus z has exponents R and, by submodule closure, remains deep for D. Apply mem_withExponents_of_deep. The decisive pointwise comparison is
    L_(t+1)(l,u) <= improvedExponent(R,D)(l,u).
At l>0 both sides equal -u. At l=0 and u<=t, R>0 (the critical line u=t was raised to 1), so the right is H-u>=t+1-u. For u>t, integers give t+1-u<=0 and <=H-u, so it is bounded by min(H-u,0). Therefore z∈X_(t+1).

Use relative-length comap with P=projTrivLoc: Q=X_t/(X_t∩P^{-1}C_(t+1)) is isomorphic to C_t/C_(t+1). By the point-lifting result p^a Q=0. The preceding primitive relation on any m+1 lifted elements implies dim_Fp Q[p]<=m: lift any proposed independent p-torsion elements, combine with one unit coefficient, contradiction. For j=1,...,a, multiply by p^(j-1) to inject Q[p^j]/Q[p^(j-1)] into Q[p]. Thus length Q<=am, also for a=0. This is the same relative-length lemma as the native caller, not an assumption of finite generation. Sum the steps:
    length(C/C_0) <= a * sum_{t=-eta}^{-1} k.f*S.jumpMultiplicity i t <= a*n_i.
This proves the compact h₁ under its original point-lifting/primitive relation/improvement premises. Use directly before RUN133/RUN134 at the same D and letter; no extra factor, no new auxiliary module. The strict no-p-multiple (INCLUDING zero) ha of the later relative depth lemma is unchanged; it is distinct from NoMultipleNear here, which excludes nonzero multiples only. Do not conflate.

## Actual verification and navigation
Adaptive local branches: directly improving L_t at the critical line fails (R(0,t)=0 before raising); paying for every jump is unnecessary and loses n_i rather than r_i; the primitive relation raises exactly the zero exponent and absorbs the E-raised summand by inclusion. Recompute after this absorption: improvement handles all other lines in one step, then the same p^a X witness supplies every quotient exponent bound. Merge only identical D/letter/side states. No reliance on URT as mathematics or proof of general O(N) discovery. No graph retirement or new native wrapper.

Executed exact integer JS checks (local code tool, not Lean): 16055 initial comparisons, 16055 terminal annihilator comparisons at t=0, 119990 single-step improvement comparisons, 408980 near-window inclusions; all passed. Two deliberate failed comparisons detected (unraised critical line, forbidden middle jump). Reproduction (zero external packages):
```js
let c=[0,0,0,0];const imp=(lo,hi)=>lo>0?hi:Math.min(hi,0);
for(let a=0;a<=12;a++)for(let eta=0;eta<=12;eta++)for(let W=0;W<=4;W++){
 const b=6*(a+eta+W)+1,H=2*a+eta;
 const U=new Set([...Array.from({length:2*eta+1},(_,i)=>i-eta),
 ...Array.from({length:W+1},(_,i)=>b+i),...Array.from({length:W+1},(_,i)=>-b-i)]);
 for(const u of U){
  if(-eta-u>imp(-a-u,H-u))throw Error("start");c[0]++;
  if(-u>imp(-u,H-u))throw Error("kill");c[1]++;
  for(let t=-eta;t<0;t++){if(t+1-u>imp(t-u+(t===u?1:0),H-u))throw Error("step");c[2]++;}
  for(let y=-a-u;y<H-u;y++){if(Math.min(Math.abs(y),Math.abs(y-b),Math.abs(y+b))>6*(a+eta+W))throw Error("window");c[3]++;}
 }
}
if(!(1>imp(0,3)&&1>imp(0,5)))throw Error("negative controls");
console.log(c);
```
These finite checks are only arithmetic regression, not the period-ring proof or native execution. Direct workflow job list reads: frozen RUN109 46167991747 pick/run/record success; accepted RUN132 46292558378 pick/run/record success. No fresh build, no root graph change. Corrected lexical selection gave zero candidates per manager's actual receipt; do not repeat. Native rh_scan/rh_prune unavailable in this run; no claim of native replacement. Remaining OPEN: actual point-lifting (killsCokernel, zero-cost reach), leading-term primitive relation, improvement theorem (period-ring fixedness), cut pairing, and broader C1 suppliers. Independent audit pending.

RESUME HERE: at FewLowJumps.lean 148–165, derive the exact sign-dependent three point-at-cut exponent inequalities and the 11 sum colength aggregation, retaining the native LongGap.scaledCupBounds_of_points_at_cuts and its safety premises; do not reopen h₁ or repeat scalar depth payments. HANDOFF editor/manager: integrate the preceding h₁ paragraph into the existing crystalline path, no additional competing proof. 
