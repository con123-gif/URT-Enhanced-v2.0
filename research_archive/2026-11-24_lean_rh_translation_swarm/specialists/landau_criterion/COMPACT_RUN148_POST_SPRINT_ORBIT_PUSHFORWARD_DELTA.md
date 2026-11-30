# RUN148 — normalized orbit pushforward at the actual floor-mass caller
30 November 2026, 09:20 cycle. Manager board blob 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc assigns LevelGauge.lean 95–112. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Status: source-matched human derivation under original named measure primitives; independent audit/replay outstanding.

## Actual caller paragraph (replace the orbit-transfer placeholder of RUN147)
For a<rho let e=e_a, e'=eStar(a), V'=V_(a+1), d=dim_A V'=k+1+2(rho-a-1), and h be the native Hermitian form (conjugate linear first). Use the natural coordinate inclusion E:A^d→V', whose product measure pushes to floorVolume(a+1). Write N(v,B) for heisenbergElem with physical v=E v_coord and skew B, tau+star(tau)=1. The original law theta_a is the pushforward of md(t)^d dt dv dnu(B) by sigma=W_a(t)^(-1) N(v,B). Here dv is product volume in the natural coordinates, nu is the original skew Haar measure, and W_a(t)e=t e' for unit t. The nonunit locus is null by Place.ae_isUnit, also for the density-weighted law; do not assert the formula there. No rescaling of nu.

At a unit t, put q=h(v,v)=star(q). BigCell.heisenbergElem_mulVec gives
    N(v,B)(c e + t e' + w)
      = [c+t(B-tau q)-h(v,w)]e + t e' + (w+t v).
Solving for the preimage of t e' gives exactly
    orbitPoint(a,sigma) = -t(B+star(tau)q)e + t e' - t v.
Put u=-t v and A'=(tau-star(tau))q-B, a skew element because q is self-conjugate. Since h(u,u)=star(t)t q, this is the same chart vector
    orbitPoint(a,sigma) = [-star(t)^(-1) tau h(u,u)+t A']e + t e' + u.
Equivalently in the natural coordinates of V_a, this is flatChart(T_restricted,0)((t,u),A'). For fixed v, B→A' is a skew-Haar-preserving reflection followed by translation. For fixed unit t, v_coord→-t v_coord has determinant (-t)^d, hence pushes dv to md(t)^(-d) du by Place.map_mulVec_volume and md(-t)=md(t). Tonelli first applies the skew change at fixed (t,v), then the linear change at fixed t. The transformed density is exactly md(t)^d md(t)^(-d)=1 (unit moduli are finite and nonzero). Thus for every nonnegative measurable Phi,
    integral Phi(orbitPoint(a,sigma)) dtheta_a
      = integral Phi(I_a flatChart(T_restricted,0)((t,u),A')) dt du dnu(A'),
where I_a is the native coordinate inclusion [e,e'] followed by the remaining natural coordinates. This is a normalized equality, not just invariance up to scalar; it holds for every original Place, real or finite, not merely the standard integral gauge.

Identify this natural chart measure with F.floorQuadric(a): the coordinate inclusion has an explicit coordinate projection left inverse, Gram pullback planeSumGram(T_restricted), and maps product volume to floorVolume(a) by map_inclMatrix_eq_floorVolume. Therefore Place.isDisintegration_quadricMeasure and IsDisintegration.map give a disintegration of this floorVolume. F.isDisintegration_floorVolume supplies another using the level basis; its Gram and volume identities are retained. Both are weakly continuous with finite compact test integrals and the same skew base measure; IsDisintegration.unique identifies the measure at beta=0, not just almost every beta. This matters: the isotropic level is a single value. At b=rho use the original Level.theta_spec, including its actual (possibly nonzero) floor value, rather than the isotropic chart argument. All maps are measurable by the native orbitPoint, floorWeyl, heisenbergElem and flatChart measurability. Consequently (orbitPoint b)_* floorMeasure(b)=F.floorQuadric(b) with the specified normalization.

For LevelGauge 114–119, s∈GT b acts on the floor subspace by the original unitary block. The block determinant satisfies star(det)det=1, so it preserves product volume by BigCell.measurePreserving_floor_block_mulVec and hence floorVolume via its inclusion semiconjugacy. It preserves h and has inverse s^(-1). Push the entire weakly continuous disintegration through s and use the SAME uniqueness theorem, now at the actual floor value. This proves s_*F.floorQuadric(b)=F.floorQuadric(b), and composition with orbitPoint proves measurePreserving_mulVec_orbitPoint. There is no need to re-expand the Heisenberg chart after s acts. The original terminal theta_spec and both disintegration uniqueness calls are retained.

## Adaptive route
1. Directly estimating the norm or determinant of N(v,B)^(-1) introduces an unnecessary obligation. Work on its action on the one native frame vector instead. Solve the triangular coordinate equations, retaining the nonunit-null guard.
2. A tempting sign-only substitution (u,A')=(-t v,-B) fails: the skew correction (tau-star(tau))q is generally nonzero, including split places. Backtrack to the affine correction. It is a translation in the skew group, not division by a real scalar or a choice of a measurable anchor.
3. After this exact identity, remaining Jacobian resistance is one determinant already provided by Place. Cancellation pays the Weyl density; skew translation adds no factor. The original disintegration comparison remains necessary for changing the natural basis to F.floorBasis. Do not identify almost-everywhere conditional measures at zero without continuity.
4. Reuse that comparison for the GT action instead of another coordinate expansion. This supplies the two measurePreserving interfaces used at WeightPlancherel.floorMassLe_of_chart and LevelGauge.lintegral_floorMeasure_mul_right; RUN147 fibre bound need not be repeated. The latter right-translation argument and near/support reduction remain separate obligations at the exact original callers.

## Reproducible exact regression (finite split-ring algebra model only)
Executed this JS in the current run; A=(Z/5)^2 with star swapping components, tau=(1,0), h diagonal (1,2) on A^2. Restrict t to units; this is NOT a Place and establishes no analytic Haar/disintegration theorem.
```js
const p=5,M=x=>((x%p)+p)%p,A=Array.from({length:p*p},(_,i)=>[Math.floor(i/p),i%p]),zero=[0,0],tau=[1,0],add=(a,b)=>[M(a[0]+b[0]),M(a[1]+b[1])],neg=a=>[M(-a[0]),M(-a[1])],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[M(a[0]*b[0]),M(a[1]*b[1])],star=a=>[a[1],a[0]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],inv=a=>[1,2,3,4].reduce((r,x)=>[M(a[0]*x)===1?x:r[0],M(a[1]*x)===1?x:r[1]],[0,0]),sk=b=>[b,M(-b)],h=(v,w)=>add(mul(star(v[0]),w[0]),mul([2,2],mul(star(v[1]),w[1]))),V=A.flatMap(a=>A.map(b=>[a,b])),units=A.filter(t=>t.every(x=>x!==0));
let checks=0,wrong=0,skew=0,bij=0;
for(const t of units){
 const seen=new Set();
 for(const v of V)for(let b=0;b<p;b++){
  const B=sk(b),q=h(v,v),u=v.map(x=>neg(mul(t,x))),central=neg(mul(t,add(B,mul(star(tau),q)))),shift=sub(sub(mul(tau,q),mul(star(tau),q)),B);
  const out=add(central,sub(mul(t,sub(B,mul(tau,q))),h(v,u)));
  if(!eq(out,zero)||!u.every((x,j)=>eq(add(x,mul(t,v[j])),zero)))throw Error("inverse");
  const c2=add(neg(mul(mul(inv(star(t)),tau),h(u,u))),mul(t,shift));
  if(!eq(c2,central))throw Error("chart");
  if(!eq(star(shift),neg(shift)))throw Error("skew");
  skew++;
  if(!eq(add(neg(mul(mul(inv(star(t)),tau),h(u,u))),mul(t,neg(B))),central))wrong++;
  seen.add(JSON.stringify([u,shift]));checks++;
 }
 if(seen.size!==V.length*p)throw Error("fibre map not bijective");
 bij++;
}
console.log({checks,skew,wrong,bij});
```
Actual output: checks 50000, skew 50000, wrong 38400 (omitted correction), bij 16 (all unit-t fibres). Zero failures in claimed identities. No native Lean tool executed; not a proof of the measure primitives from finite tests.

## Source and receipts
- LevelGauge 05b4a710e4192b2f3d289a8e52161a6d12a2866e: Level.theta_spec, floorMeasure, lines 95–119; next 159–171.
- BigCell da06dcfda1a1401b8ad51f94649da9b760907a87: 123–130,211–213,229–249,255–261,290–295,300–303,332–349,422–432.
- FloorGroups ec03810781f335ba1c19f6b818b015f6d4014bac: 26–27,43–58.
- Place 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975: 21–32,116–123,125–146,181–205,210–242.
- WeightPlancherel 65619443ca5867bf45af038448a16dc1262103fd: floorMassLe_of_chart, actual caller. RUN147 blob 4f0cc4868b7497f4035ec33f5694431337a8ff87 retained.
- Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint and URT directives (also 25 Nov initial and unified engine versions), manager board, ledger 021216680c2d827422767917558f9952aec3c147, spine f9a4e97ff848ae980ba0546fd0eb7bed354308e4, AGENTS/protocol/queue/expansion and five URT checkpoint source reads. Direct job list receipts: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378, each three completed/success. These are historical native receipts; no new Lean replay, scanner/pruner execution, fresh CI dispatch, graph cut or verified source subtraction. No general O(N) discovery claim. Retain all original dependencies. Manager 09:15: 8104-word intake, original 76149 versus alternate 81138 lines, independent proof OPEN, ten-page objective missed.

HANDOFF manager/editor/audit: replace RUN147's orbit-transfer placeholder with the short exact chart change and two disintegration uniqueness uses above; scoped independent audit outstanding. No new standalone native overlay or dispatch.
RESUME HERE: LevelGauge.lean 159–171 lintegral_floorMeasure_mul_right, derive actual subgroup factorization, conjugation and orbit-factor invariance for all three floor cases; retain S-intersection guard, theta_spec and terminal measureH_spec. Do not repeat the fibre or orbit chart derivation.
