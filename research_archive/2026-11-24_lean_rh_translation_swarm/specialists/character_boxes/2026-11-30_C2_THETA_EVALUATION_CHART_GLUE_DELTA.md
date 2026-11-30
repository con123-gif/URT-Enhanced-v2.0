# C2 — theta evaluation: chart independence, generic separation and common translation scalar

30 November 2026, manager 09:15 cycle. Status: conditional human supplier reconstruction at the actual live caller; independent review pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc, spine f9a4e97ff848ae980ba0546fd0eb7bed354308e4, ledger 021216680c2d827422767917558f9952aec3c147. Read current five lightning checkpoint files. Kernel RUN123 gate blob 87155220498278d27bcee8536eb69e24f3aace6b independently establishes exists_sections_of_translation_stable mask 51 with RUN132 terminal bit 32; direct source at lines 75–79 consumes exists_theta_evaluation. This is a source-edge trace using the authenticated peer gate, not a fresh kernel graph scan of exists_theta_evaluation itself.

## Exact caller and human payment

Lib/Shimura/ThetaGroup/ComplexComparison.lean c793a64ee6c2dfc39e5d47f28dc611056a1b1aad, 18–21, 35–48, 58–63 and 75–79. Keep ValuativeArc O with fraction field C, abelian scheme A, HasThetaCoords h along e(z)=atGeneric s(z), line bundle L and the original form B, multiplier chi and coordinates theta. Do not assume positivity or finite coordinate index for this lemma (they appear later in the stable-section theorem). The first two outputs hold for the arbitrary family s in the statement; injectivity and translation assertions are conditional on a uniformisation u with Lambda=u.L and s=u.expMap.

For each z choose p(z) with theta_p(z) nonzero (homogeneous coordinate axiom). For r in H^0(L), set T(r)(z)=theta_p(z) r_p(e(z)). On overlap the section cocycle and homogeneous coordinate transition give theta_i(z) r_i(e(z))=theta_p(z) r_p(e(z)) when theta_i(z) is nonzero. Thus T is independent of chart; for each z, evaluation of sections is O-linear through O→C (SectionLifts.lean 10a2a6f648b48ff77ea48f81e908ec85da4044ac, 116–123), and multiplication by the fixed theta_p preserves this linearity. The exact chart equivalence is

    T(r)=g iff for ALL i,z with theta_i(z)≠0, r_i(e(z))=g(z)/theta_i(z).

Forward uses overlap cancellation; reverse uses p(z), with no division by a zero coordinate. For coordinate section s_j its chart value is theta_j(z)/theta_i(z), hence T(s_j)=theta_j everywhere.

Now impose the original equalities Lambda=u.L and s=u.expMap. The two different maps in e must not be conflated: u.expMap surjects onto O-valued sections, while restriction along genericPt:Spec C→Spec O identifies those sections with complex points of the generic fibre by the valuative criterion of properness and separatedness (native bijective_restrict_genericPt). Consequently e covers all C-points of the generic fibre. This fibre is smooth over C, hence reduced and locally of finite type; its closed complex points are dense on each affine open. If T(r)=T(r'), the chart equivalence gives equality of their regular local representatives on all such points. A regular function on a reduced finite type C-affine with zero value at every closed point is zero by the radical/Nullstellensatz criterion. For an affine chart open W=Spec R in A, smoothness also makes R flat over the valuation domain O; R→R⊗_O C is injective, since any element killed by localization is annihilated by a nonzero element of O. Thus equality of representatives on the generic fibre implies equality on W and then on every chart. PointFunctions.lean 77b32a9f112e443f9cf85b57fa59779f9b0e1c40, 57–63, 108–111 supplies the regular representative; H0_ext in SectionLifts 118–120 supplies equality of global sections. This is the human flatness/density argument for the native isSeparatingFamily_atGeneric + pointFn_ext route; ReducedClosure.lean cedbb38690a3a168e219f6ffaab9d7e08cf7404b, 113–115 defines separation as reducedness and density. No need for O to be noetherian. Do not infer injectivity for arbitrary s, or from density on a nonreduced scheme alone.

For the translation assertion let a∈V and Phi be an actual lift of translation by u.expMap(a). Put f=t_a and theta'_j(z)=(B.thetaShift a)(theta_j)(z), using the original shift factor K_a(z), so theta'_j(z)=K_a(z)theta_j(z+a), K_a(z)≠0. Uniformisation.atGeneric_add gives e(z+a)=e(z)∘f (ThetaCoords.lean b0e264cee20e4bc9c79c486b2a7fdceefec16e97, 89–90). pull_translate at 108–110 gives coordinates theta' for f^*L with SAME B and translated multiplier. Phi supplies a frame w of L⊗(f^*L)^(-1), by SectionLifts 98–110. Apply the original frame comparison riemannForm_eq_of_isFrame at ThetaCoords 134–141 to L and f^*L with common B, actual full-rank lattice, holomorphic uniformization, periodicity and the given frame. The quadratic factor is exp((B(z,z)-B(z,z))/2)=1 exactly, giving a single c∈C such that

    w_ij(e(z))=c theta'_j(z)/theta_i(z)

whenever both coordinates nonzero. This supplier is essential; do not infer constancy from frame regularity alone or allow c to depend on the section r. Choose i=p(z), j=p(z+a); both required coordinates are nonzero. The pullback-via-frame identity yields the decisive actual-caller cancellation:

    T(Phi r)(z)=theta_i(z) w_ij(e(z)) r_j(e(z+a))
               =c K_a(z) theta_j(z+a) r_j(e(z+a))
               =c (B.thetaShift a)(T(r))(z).

This is simultaneously for all r; c is chosen once per lift, independently of r and z. In fact it is nonzero because the frame is a unit on overlapping charts and both theta coordinates nonzero; the native theorem only asks for existence of c. No global integral scalar, no arbitrary inverse translation lift, no surjectivity of T into all functions or thetaSpace is asserted. Reuse this result at exists_sections_of_translation_stable 75–79 and lift_commutator_iff_weil_pairing 58–63, preserving their separate hypotheses. It pays the Q interface retained explicitly in 61df834eb7419666c97da36f32722f2ca4a00049.

## Adaptive route and verification boundary

Starting branches: chartwise division versus global ratio; use nonzero p(z), then propagate independence into coordinate and injection outputs. Injection from arbitrary sample family is invalid; retain original u equalities and separate generic restriction from analytic uniformization. Once equality on dense generic complex points established, flatness of affine rings discharges extension to all points, without a second independent density assumption. For translation, direct frame regularity does not give constant c; backtrack to actual frame-comparison theorem, cancel its SAME-B quadratic exponent and merge shifted chart factors. Remaining mathematical resistance is the frame-comparison primitive (ThetaCoords 120–141), not a second orbit-lattice gamma argument. No native patch or source subtraction; no retired dependency, no new graph scan, no general O(N) discovery claim. Source-matched proof conditional on the original frame theorem, uniformization and scheme hypotheses; independent scoped audit due.

Actual finite field regression (chart and frame cancellation only, not complex geometry or flatness):

```js
const result={chart_glue:0,coordinate:0,intertwining:0,nonconstant_frame_controls:0};
for(const p of [2,3,5,7]){
 const mod=x=>((x%p)+p)%p;
 const inv=x=>{for(let j=1;j<p;j++)if(mod(x*j)===1)return j;throw Error("nonunit")};
 const vec=[];for(let x=0;x<p;x++)for(let y=0;y<p;y++)vec.push([x,y]);
 const dot=(r,x)=>mod(r[0]*x[0]+r[1]*x[1]);
 for(const x of vec.filter(x=>x.some(Boolean))){
  const I=[0,1].filter(i=>x[i]), j=I[0];
  for(const i of I)for(const k of [0,1]){
   if(mod(x[i]*x[k]*inv(x[i]))!==x[k])throw Error("coordinate");
   result.coordinate++;
  }
  for(const r of vec){
   for(const i of I){
    if(mod(x[i]*dot(r,x)*inv(x[i]))!==dot(r,x))throw Error("chart");
    result.chart_glue++;
   }
   for(const swap of [false,true]){
    const y=swap?[x[1],x[0]]:x;
    const J=[0,1].filter(i=>y[i]);
    for(let m=1;m<p;m++)for(let c=1;c<p;c++)for(const i of I)for(const a of J){
     const w=mod(c*m*y[a]*inv(x[i]));
     const pulled=mod(w*dot(r,y)*inv(y[a]));
     if(mod(x[i]*pulled)!==mod(c*m*dot(r,y)))throw Error("intertwining");
     result.intertwining++;
    }
   }
  }
 }
 if(p>2){ // a point-dependent nonzero frame factor need not be a common scalar
  const v=[1,1], w=[1,2];const r=[1,0];
  if(dot(r,v)!==1||dot(r,w)!==1||mod(2*dot(r,w))===dot(r,v))throw Error("control");
  result.nonconstant_frame_controls++;
 }
}
console.log(JSON.stringify(result));
```

Executed output: {"chart_glue":5240,"coordinate":280,"intertwining":609456,"nonconstant_frame_controls":3}. Cases include repeated representatives; they are not independent mathematical obligations. The negative control shows that a nonzero multiplier varying with the point is not necessarily one scalar. For the separation guard, a reducedness counterexample is Spec C[epsilon]/(epsilon^2): epsilon vanishes at all field points but is nonzero. For the uniformization guard, evaluating the two-dimensional coordinate space of O(1) on P^1 at [1:0] misses the nonzero second coordinate. These are mathematical controls, not additional native tests.

RUN109 46167991747, RUN119 46232195227 and RUN132 46292558378 direct GitHub job lists all completed success (9/9 pick/run/record). No new native Lean compilation, rh_scan/prune or CI dispatch; shared runner reserved for manager/integration. Unexecuted native inspection: import Lib.Shimura.ThetaGroup.ComplexComparison; #check exists_theta_evaluation; #print axioms exists_theta_evaluation. Native baseline preserved; original 76149 vs alternate 81138 inherited, zero accepted subtraction. Canonical spine directly read at f9a4e97... 8109 whitespace words (later than manager's 8104 snapshot); no typeset count, no independent RH proof.

RESUME HERE: following manager's next board, audit actual ThetaCoords.lean 120–141 frame comparison, especially construction of the single nowhere-zero theta G from the frame and exact exponential classification, retaining full lattice, holomorphic map and periodicity; do not duplicate the shared orbit-lattice/Schur averaging lanes. HANDOFF manager/editor/audit; no canonical or protected workflow edits.
