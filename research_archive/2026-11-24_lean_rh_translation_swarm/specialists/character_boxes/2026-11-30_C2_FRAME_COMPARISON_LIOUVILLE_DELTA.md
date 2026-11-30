# C2 frame comparison — one global theta ratio and Liouville classification

30 November 2026, manager 10:12 cycle. SOURCE-MATCHED human derivation, independent scoped audit pending; no native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697, spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1, ledger f7054ddac31dbd2a37422135f112e13960862c8d. Follow prior evaluation delta 618181e4fc30bf897a877efca65f60db5caade8b. The actual path is Lib/Shimura/Uniformisation/ThetaCoords.lean (not ThetaGroup); authenticated by recursive pinned tree and direct file read, blob b0e264cee20e4bc9c79c486b2a7fdceefec16e97, lines 120–141. Other direct pinned reads: ComplexComparison.lean c793a64ee6c2dfc39e5d47f28dc611056a1b1aad lines 35–48,58–83; ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e lines 73–98; LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa lines 35–82; RigidFibres.lean 14bbae52b66264c378408640299431ed179755ca lines 53–73. Peer RUN123 gate supports terminal reach of exists_sections_of_translation_stable, which calls exists_theta_evaluation, which calls this frame comparison. No fresh constructor-inclusive scan of this individual supplier.

## Manuscript-ready payment of the actual supplier

Keep the native finite-dimensional complex space V, common lattice L, two HasThetaCoords families (N,B,chi,theta) and (M,B',chi',theta'), common holomorphic e, and the section w of N tensor M^(-1). For the general frame conclusion require L discrete full rank, e L-periodic and w a frame. Neither positive Riemann form nor finite coordinate index is assumed here. Put D=B-B', eta=chi/chi' on L. D is real-linear first, complex-linear second; Re D is symmetric and |eta(l)|=1 on L by the original Appell–Humbert hypotheses.

At each z choose one chart pair (i,a) containing e(z); both theta_i(z) and theta'_a(z) are nonzero there by the homogeneous-coordinate axioms. Define G(z)=w_(i,a)(e(z)) theta_i(z)/theta'_a(z). The transition cocycle of N tensor M^(-1) gives w_(j,b)=w_(i,a)(theta_i/theta_j)(theta'_b/theta'_a) on overlapping charts evaluated along e. Thus the two ratios are equal, including when w vanishes. On a neighbourhood of each z keep the same chart pair: holomorphicity of e and regularity of w give a holomorphic local representative, the two coordinates are entire and the denominator is nonzero near z. Consequently G is one globally entire function, not a separately chosen G for each chart. The section periodicity premise of exists_theta_of_isSection and the nonzero common theta automorphy multipliers allow the same chart at z and z+l; hence

    G(z+l)=eta(l) exp(D(l,z)+D(l,l)/2) G(z).

In the frame case section periodicity follows from e(z+l)=e(z); the frame is a unit on each chosen chart, so G never vanishes. This pays the full section supplier, which does not need w to be a frame and must be retained at RigidFibres 58–62.

For the frame classification use the same bounded-modulus Liouville argument as the pinned ThetaDimension 73–98, with exact sign. The function M(z)=|G(z)| exp(-Re D(z,z)/2) is continuous and L-periodic: expansion of Re D(z+l,z+l) cancels Re D(l,z)+Re D(l,l)/2 since Re D is symmetric and |eta(l)|=1. A compact fundamental parallelepiped gives a global finite bound. Write E=riemannForm(D), t=a+ib for real a,b. Real-linearity in the first variable and complex-linearity in the second give

    Re[D(tu,tu)-t^2 D(u,u)] = 2*pi*b^2 E(u,iu).

Indeed D(tu,tu)-t²D(u,u)=tb(D(iu,u)-D(u,iu)), and the bracket is purely imaginary, equal to -2*pi*i E(u,iu). If E(u,iu)<=0 then the entire function exp(-t²D(u,u)/2)G(tu) has modulus M(tu) exp(pi*b² E(u,iu)), bounded by the global bound. Liouville makes it constant G(0). If E(u,iu)>0, apply the same argument to 1/G, which is entire, of type (-D,eta^-1), and has the opposite Riemann form; invert the resulting equality. Thus for every u,t,

    G(tu)=G(0) exp(t² D(u,u)/2).

Compare (u,t=i) with (iu,t=1). Since G(0)≠0, equality of moduli gives Re D(iu,iu)=-Re D(u,u). Therefore 2*pi E(u,iu)=Re D(u,u)+Re D(iu,iu)=0. The real bilinear form E(u,iv) is symmetric, because 2*pi E(u,iv)=Re D(u,v)+Re D(iv,iu); polarize its zero diagonal to get E(u,iv)=0 for all u,v, hence E=0 since i is invertible. Additivity of riemannForm gives riemannForm(B)=riemannForm(B'). At z=0 the lattice automorphy law now compared with the t=1 identity gives eta(l)=1, so chi=chi' on L only (not arbitrary V). Finally the single c=G(0)≠0 satisfies

    w_(i,a)(e(z))=c exp((B(z,z)-B'(z,z))/2) theta'_a(z)/theta_i(z)

for every z and both nonzero coordinates. No division at zeros, no assumption that D itself vanishes in the general case.

### Actual caller compression, not a new competing general theorem

At ComplexComparison 47–48 the pulled family has the SAME B by pull_translate. Thus after the section-gluing step D=0, |G| itself is periodic and bounded, and multivariable Liouville (or restriction to every complex line through 0) gives G=G(0) in one step. This directly supplies the section-independent scalar c for T(Phi r)=c U_a T(r) in 618181e4. For this scalar alone one does not need to classify nonvanishing theta functions for arbitrary D. Keep the native general lemma and all other callers: no retirement or native subtraction until a literal in-place candidate, complete type match and terminal audit. The general proof above pays the manager-requested supplier, while the one-step specialization is the shorter human explanation at this particular caller.

### Adaptive route and verification

Read latest mission and linked five lightning checkpoints (source/output preflight); select manager's frame task, not Schur/orbit regressions. Initial alternatives were taking a logarithm of a chart-dependent frame, bounding G directly, or forming the transition-invariant ratio. First is invalid before gluing; second fails with nonzero D because ordinary modulus need not be periodic. After gluing, remaining obligations are entire G, automorphy and one scalar: same-B caller now takes direct Liouville, whereas general branch retains native signed normalized bound and reciprocal when positive. Merge the identical radial conclusion for both signs and propagate its exact consequence through polarization and lattice law. An alternate logarithmic-Hessian route would introduce derivative/integration machinery not necessary here. No positivity imported, no lattice weakening, no general O(N) discovery or dependency retirement. Counterexamples: with L=Z in C, D=0, eta=1, G(z)=exp(2*pi*i*z) is nonconstant and nonvanishing; full rank is essential for this compactness argument. With L=Z+iZ, D=0, G(z)=exp(z), eta(l)=exp(l) has nonunit modulus on l=1; dropping |eta|=1 invalidates boundedness. These are exact mathematical controls.

Executed exact integer arithmetic in the JS tool for the sign and polarization only (not a test of complex holomorphicity, compactness or native code). Reproducible:

```js
const result={radial:0,polarization:0,opposite_sign_rejections:0};
const J=x=>[-x[1],x[0],-x[3],x[2]], add=(x,y)=>x.map((v,i)=>v+y[i]),
 scale=(x,a)=>x.map(v=>v*a), cmul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const vectors=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,-2,3,-1],[-2,1,1,2]];
for(let k=0;k<17;k++){
 const S=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>((k+3)*(Math.min(i,j)+2)+7*(Math.max(i,j)+1)+i*j)%13-6));
 const q=(u,v)=>u.reduce((s,x,i)=>s+x*v.reduce((t,y,j)=>t+S[i][j]*y,0),0),
 D=(u,v)=>[q(u,v),-q(u,J(v))], E2=(u,v)=>D(u,v)[1]-D(v,u)[1];
 for(const u of vectors){
  for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
   let tu=add(scale(u,a),scale(J(u),b)), diff=D(tu,tu)[0]-cmul(cmul([a,b],[a,b]),D(u,u))[0], rhs=b*b*E2(u,J(u));
   if(diff!==rhs)throw Error("radial sign");result.radial++;
   if(diff!==-rhs)result.opposite_sign_rejections++;
  }
  for(const v of vectors){
   let uv=add(u,v);
   if(E2(u,J(v))!==E2(v,J(u))||E2(uv,J(uv))-E2(u,J(u))-E2(v,J(v))!==2*E2(u,J(v)))throw Error("polarization");
   result.polarization++;
  }
 }
}
console.log(result);
```

Actual output {"radial":2550,"polarization":612,"opposite_sign_rejections":1880}. E2 represents 2*pi E; finite synthetic integer forms check the sign algebra only. Not independent theorem counts. Direct GitHub job lists for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 all 9 pick/run/record completed success. No fresh native replay, no rh_scan/prune execution, no CI dispatch (manager owns runner), no new axiom check; no dependency retirement. Suggested shared audit check: import Lib.Shimura.Uniformisation.ThetaCoords, #check HasThetaCoords.riemannForm_eq_of_isFrame, #print axioms HasThetaCoords.riemannForm_eq_of_isFrame; not executed here. Original 76149 vs alternate 81138 source lines inherited, zero verified subtraction; manager's latest canonical spine 8415 words. No typeset count or RH proof closure.

RESUME HERE: after manager approval, at actual RigidFibres.lean 53–73 inspect the translation-sum periodicity permutation in 60–62 that pays the section (not frame) interface, preserve the same c-isogeny and chosen representatives; confirm terminal reach and check existing coverage before work. HANDOFF manager/editor/audit, no canonical/ledger or protected workflow edit.
