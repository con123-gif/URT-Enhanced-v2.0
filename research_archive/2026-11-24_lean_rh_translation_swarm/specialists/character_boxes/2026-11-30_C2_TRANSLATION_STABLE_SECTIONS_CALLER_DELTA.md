# C2 — one scalar for integral sections and the orbit-vanishing submodule

30 November 2026, post-sprint. Source-matched conditional human proof of the actual caller, not a new native body or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 08:13 board aa3980d6f0a8918fe4d39b0c7a9d4083d63579af, live ledger 9f29b598133c1956099b0faead5f725a5fa77962, spine 842763faa7d9a010adacc644c85cb5e3cfa9e311. Read sprint and lightning directives at their requested pins and five current lightning checkpoints.

## Actual caller and premise map

Lib/Shimura/ThetaGroup/ComplexComparison.lean c793a64ee6c2dfc39e5d47f28dc611056a1b1aad, exists_sections_of_translation_stable 69–92; exists_theta_evaluation 35–48; isSeparatingFamily_atGeneric 18–21. Source supplier IsAppellHumbert.exists_proportional_orbit_lattice, GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028, 226–250, reconstructed in 1b5dfd5805cace05f4fdbb13a8118ae7196fad5e. SectionLifts.lean 10a2a6f648b48ff77ea48f81e908ec85da4044ac, 98–110 (frame pullback), 116–123 (coordinate sections, scalar action), 185–199 (composition). PointFunctions.lean 77b32a9f112e443f9cf85b57fa59779f9b0e1c40, 20–21 (cover over local rings); ThetaCoords.lean b0e264cee20e4bc9c79c486b2a7fdceefec16e97, Uniformisation.atGeneric_add. Retain the same abelian scheme over O with ValuativeArc O (fraction field C), uniformisation u, line bundle L, positive Appell–Humbert form B and multiplier chi, finite coordinate family theta_k, finite theta family f_j with one f_i nonzero, integer n unit in O and n Adual ⊂ u.L. For EVERY a in Adual choose the existing lift Phi_a of translation by u.expMap(a) preserving the given submodule N. This choice does not require every possible lift to preserve N.

Keep the original injective O-linear theta evaluation Q:H^0(L)→functions(V,C), with Q(s_k)=theta_k for s_k=coordSection(h.1,k), and Q(Phi_a r)=c(a) U_a Q(r) (U_a=thetaShift a). Its chart formula is r_i(atGeneric u.expMap z)=Q(r)(z)/theta_i(z) whenever theta_i(z)≠0. The existence, chart compatibility and injectivity of Q are the existing supplier at 35–48, not newly proved here.

## Manuscript-ready proof at 79–92

First pay the orbit-lattice unit guard: the composition Phi_a Phi_{-a} is a lift of the identity translation (composition of opposite shifts, no need for the chosen lifts to be exact inverses). The frame of that identity lift, evaluated in the same chart p at the O-point u.expMap(0), gives e_a∈O^×. Such a chart exists by the line-bundle cover, theta_p(0)≠0 by the homogeneous coordinate property, and the p-th coordinate section has local value 1 there. The analytic composition gives Q(Phi_a Phi_{-a}s_p)=c(a)c(-a)theta_p, since U_a U_{-a}=I. Evaluate at 0 using Q's chart formula and compare with e_a via the generic map O→C. Cancellation of theta_p(0) gives exactly c(a)c(-a)=image(e_a). This pays line 80–83 without asserting c(a) individually is integral or the composition is globally a fixed scalar over O.

Apply the orbit-lattice supplier with the finite families f_j and theta_k, the same c, positive form, dual torsion exponent and nonzero guards. It gives one gamma∈C^× independent of a stable module. For any O-submodule M⊆H^0(L) preserved by the CHOSEN Phi_a, Q(M) is stable under c(a)U_a: use the same preimage r∈M and the intertwining formula. By injectivity of Q and Q(s_k)=theta_k, the supplier says

    (all s_k ∈ M)  ⇔  (for every j there exists r∈M with Q(r)=gamma f_j).   (*)

No coefficient-wise rescaling, no choice of gamma after M. Apply (*) to N to obtain the r_j with Q(r_j)=gamma f_j; these have the claimed chart formula.

Now fix any field K and any K-point t of the scheme, with its actual structure map. Define M_t={r∈H^0(L): r evaluates to zero in the fibre of L at t_a for every a∈Adual}, where t_a=t composed with translation by u.expMap(a). This is exactly the native all-chart zero predicate: local representatives off their chart are zero by the section regularity convention, and on overlaps the transition is a unit. Thus fibre zero agrees with vanishing in all chart evaluations. M_t is an O-submodule by evaluation linearity using the given structure map O→K; no injectivity of this map is required.

For b∈Adual and a∈Adual, the lift is a pullback along translation followed by a frame isomorphism. On any chart at t_a and a chart at t_{a+b} (choose the latter by the cover), its value is the original section at t_{a+b} times the frame coefficient. Hence

    (Phi_b r)(t_a)=frame_b(t_a)·r(t_{a+b})=0   for r∈M_t. 

This is fibre notation; frames identify different fibres, not an assertion of a global scalar independent of t. Since a+b∈Adual, M_t is stable. If all r_j vanish on the whole orbit, the SAME r_j belong to M_t, so the right side of (*) holds for M_t, and every s_k belongs to M_t. At a=0 choose any chart k containing t. Its coordinate section s_k has value 1 in that chart, contradicting membership in M_t. This proves the exact quantifier negation in 74, simultaneously for all fields and points with the one gamma and the original r_j. No new good-reduction or noetherian assumption.

Actual external callers: Extension/ArcExtension.lean 26b4e18b5b6ca8cc1c1b9b2b10883bd921e64e8f, 39–44 needs orbit nonvanishing to construct projective map; ThetaGroup/RigidFibres.lean 14bbae52b66264c378408640299431ed179755ca, 71–77 needs the same gamma for the residue contradiction and integral coordinate span. Both retain their other geometric and scalar premises.

## Adaptive route and scope

Initial local alternatives: direct endomorphism-span coefficients leave integral denominator payment; already discharged by the prior exact orthogonality orbit-lattice supplier, so reuse its universal M quantifier instead. Next resistance is product unit and transfer; the opposite-translation frame at the same O-point pays the former, Q-image stability pays the latter. A point-only vanishing submodule is not stable under translations; backtrack to the full orbit and merge both applications of (*) in identical theta/scalar context. Once M_t is stable, use the coordinate value 1 at a=0, eliminating any need for a separate pointwise valuation comparison or a field-specific gamma. This is a source-matched human proof of the seam conditional on Q and the orbit-lattice theorem, not a proof of those remaining premises or an algorithmic O(N) theorem. Exact RUN132 terminal mask is assigned to kernel per manager board; not independently authenticated here, no editorial intake before that result. Do not retire any native edges.

## Executed finite chart regression

This dependency-free JavaScript checks the fibre-zero and translation-pullback rules on P^1 over F_p, p=2,3,5,7, with projective swap/sign action. It is only a model of the chart/stability argument; not a construction of the complex theta geometry. Outside-chart evaluations are defined to be zero, as in the native section convention.

```js
const result={chart_zero:0,lift_formula:0,orbit_stability:0,coordinate_witness:0,single_point_counterexamples:0};
for(const p of [2,3,5,7]){
 const mod=x=>((x%p)+p)%p,inv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("zero inverse")};
 const G=[[0,0],[0,1],[1,0],[1,1]],vec=[];
 for(let x=0;x<p;x++)for(let y=0;y<p;y++)vec.push([x,y]);
 const U=([a,b],[x,y])=>a?[y,mod((-1)**b*x)]:[x,mod((-1)**b*y)];
 const dot=(r,x)=>mod(r[0]*x[0]+r[1]*x[1]);
 const evalChart=(r,x,i)=>x[i]?mod(dot(r,x)*inv(x[i])):0;
 const orbZero=(r,x)=>G.every(g=>dot(r,U(g,x))===0);
 for(const x of vec.filter(x=>x.some(Boolean))){
  const i=x.findIndex(Boolean);
  if(evalChart(i===0?[1,0]:[0,1],x,i)!==1)throw Error("coordinate");
  result.coordinate_witness++;
  for(const r of vec){
   if([0,1].every(j=>evalChart(r,x,j)===0)!==(dot(r,x)===0))throw Error("chart");
   result.chart_zero++;
   for(const g of G){
    const y=U(g,x),pull=[dot(r,U(g,[1,0])),dot(r,U(g,[0,1]))];
    for(let a=0;a<2;a++)for(let b=0;b<2;b++)if(x[a]&&y[b]){
     if(evalChart(pull,x,a)!==mod(y[b]*inv(x[a])*evalChart(r,y,b)))throw Error("lift");
     result.lift_formula++;
    }
    if(orbZero(r,x)&&!orbZero(pull,x))throw Error("stability");
    result.orbit_stability++;
    if(dot(r,x)===0&&dot(pull,x)!==0)result.single_point_counterexamples++;
   }
  }
 }
}
console.log(result);
```

Actual output: chart_zero 3036; lift_formula 38592; orbit_stability 12144 (implication checks, including vacuous premises); coordinate_witness 83; single_point_counterexamples 948. These count vector/action cases, not distinct projective points or proof obligations.

Actual GitHub jobs for RUN109 46167991747 and RUN132 46292558378: pick/run/record all completed success (6/6); prior native baseline only. No new native Lean replay, scanner/pruner run, graph cut, or measured source subtraction. Existing statements untouched. Native audit commands for shared runner if approved: import Lib.Shimura.ThetaGroup.ComplexComparison; #check exists_sections_of_translation_stable; #print axioms exists_sections_of_translation_stable (unexecuted; not a certificate of the new exposition). Manager reports original 76149 vs alternate 81138 lines, zero accepted subtraction.

RESUME HERE: upon kernel's authenticated terminal-role report, follow the live external caller with manager approval; if ComplexComparison is live, inspect exists_theta_evaluation 35–48 for the exact remaining chart gluing/injectivity supplier, otherwise return to the live NormalGeneration norm-ball transport rather than extending a dead branch. HANDOFF manager/kernel/editor/audit; no edits to canonical files, native baseline or workflows.
