# C2 — canonical multiplier and positive Appell–Humbert datum at the finite-part caller
30 November 2026, manager 02:14 GMT assignment. SOURCE-MATCHED human reconstruction, not a new native body. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207 (Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679). Continue 6b8b00dc0f05ffb092341e040a1fa89e38c598bc; prior dual lattice/orthogonality arguments unchanged. Manager board 5d27e8826a625d0f60ffe62ef18da255a385d610; mission d659bda372380d2f4ce11ced0abb469a0bff9e64; spine faed1f369a408f5305cd1a2f896fc6f85e8b17d8; ledger c16c69d41c5db9dbbe3eba38f0b5dd0332138bae. Read original sprint and lightning directives at 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 and the five named integration checkpoints (blobs 99916ed1a2060ab6df89ed2c5e98304e71e887e3, 52b7e4ba0f017c3a381cfa300db940b6cbe514bc, e3ffa2510895ddfda715a50fed35d11c9a1d5352, d1222a0c4b223842a4364dae820ff8caf80e2aee, da755b6ca49f64b39a6c97c120ceb68b8f956cb8).

## Preferred manuscript substitution at Space.exists_entireTheta_eq, lines 55–87
Keep the standard Weil space V, finite coordinate set n, CM field E and original WeilData (j, alpha, c0=traceOne, with c0 integral and c0+bar(c0)=1). Put r(gamma)=realImage gamma, x(gamma)=finiteImage gamma=alpha^-1 gamma, O=standard finite lattice. Both commute with multiplication by field elements, r coordinatewise through the CM embeddings. The positive Hermitian form B(u,v)=sum bar(u_i)v_i is the SAME form as the tight-frame pullback at FrameSections. Write R(u,v)=Im(B(u,v)-B(v,u))/(2pi)=Im B(u,v)/pi, b=coordinatewise multiplication by conjugate of the CM embedding of c0, chi(l)=exp(pi i R(bl,l)), sc(x)=psi0(c0 x*x/2) (the half is in the field, not assumed integral).

For every rational gamma, set Z=sum_{tau,i} tau(c0)|r(gamma)_{tau,i}|^2. The archimedean cocycle on (r(c0 gamma),r(gamma)) is exp((Z-bar(Z))/2)=exp(i Im Z)=chi(-r(gamma)); the two minus signs disappear in the quadratic expression. The finite cocycle on (x(c0 gamma),x(gamma)) is psi0(c0 x*x/2)=sc(x). The actual beta_vecAtPoint_eq_one on (c0 gamma,gamma), split by the original adelicSum, therefore gives
    chi(-r(gamma)) sc(x(gamma)) = 1.
This is exact for ALL gamma, not just integral gamma; no separate choice of character or appeal to a norm. Keep the native rational additive-character product formula and CM/Weil coordinate normalization as sourced premises.

For the SAME d integral, d bar(d)=N != 0, the actual full lattice is L={-r(bar(d)gamma): x(gamma) in O}. Full rank and discreteness come from PeriodLattice with the classLattice/scalar alpha frame and the invertible real coordinate map (d!=0); do not assume an arbitrary lattice. Let T=entireTheta and f=T vac. The native injectivity of T and nonzero vacuum give f!=0; f is entire. For l=-r(bar(d)gamma) in L, y=x(bar(d)gamma) lies in O because bar(d) is integral. By finHeisOp_vacElem, sc(y) rho(finVec y)vac=vac. Transport by the native finite-image translation identity T rho(finVec y)=U_l T (U=thetaShift). The product identity yields
    U_l f = sc(y)^(-1) f = chi(l) f.
Hence f lies in the desired theta space, equivalently the normalized shifts fix f. B has symmetric real part and chi has complex modulus one. Expanding the shift definition for this Hermitian B gives U_l U_m=exp(pi i R(l,m)) U_(l+m), independent of any Appell–Humbert assumption. Apply this to the SAME nonzero f, using closure l+m in L and its three eigenvalue identities:
    chi(l+m)=chi(l)chi(m) exp(pi i R(m,l)).
This is exactly the native semicharacter clause, with the reversed (m,l) orientation, not a circular invocation of the desired datum. Comparing the two orders also gives exp(2pi i R(l,m))=1, hence R(l,m) integral. Finally R(u,iu)=sum|u_i|^2/pi>0 for u!=0. Thus (L,B,chi) is the required positive Appell–Humbert datum, with the SAME nonzero vacuum theta. The previously checked dual lattice and quotient arguments can now use H and positivity at their original caller. No p-adic unit assertion about N, d, or 2.

## Adaptive branch decisions and independent algebra check
Initially considered asserting the semicharacter condition from chi's absolute value, or using the general Appell–Humbert theorem as a black box. Both fail to pay the phase clause for this actual L. The product formula pays the finite-to-real multiplier, leaving only lattice eigenvectors and positivity. After the integral vacuum transport, the nonzero f is already the common eigenvector, so the two shift orders supply exactly the missing semicharacter identity; no new geometry or independent vacuum needed. Prefer this native route over the following alternative; do not add both to the manuscript.

Cross-check / stronger direct arithmetic route in the identical context (not proposed as a new Lean wrapper): write l=-r(u), m=-r(v) with u=bar(d)gamma, v=bar(d)eta; x(u),x(v) integral. Since c0 is integral, the squared finite cocycle on (x(u),x(c0 v)) is psi0(star(x(c0 v)) dot x(u))=1 by dot_mem and psi0_eq_one_of_mem. The squared real cocycle on (r(u),r(c0 v)) is exp(-2pi i R(bl,m)), by conjugate-first pairing. The rational product formula therefore gives R(bl,m) in Z. Moreover R(bl,m)+R(l,bm)=R(l,m) since c0+bar(c0)=1. These meet exactly isAppellHumbert_canonicalMultiplier's adjoint, real-symmetry, and integral-pairing premises. This is an independent local derivation of H, but does not remove the vacuum needed by the next span argument. No source pruning is asserted.

Exact integer-coordinate regression (executed in JS; finite algebra model, not the actual adelic product formula). Use Gaussian integer coordinates, with c=(1+it)/2 and b=conj(c). All tested expressions are integer numerators before division by 2 or 4. Actual output: diag=100, pairs=2500, adj=2500, wrong=64, wrongOrder=2112. The wrong count is a deliberately periodic numerator-mod-16 model, not a claim about the actual transcendental phases. The wrongOrder count is a nonzero cross-exponent sign reversal. Reproduce:
```js
let diag=0,pairs=0,adj=0,wrong=0,wrongOrder=0;
const vals=[-2,-1,0,1,2],vec=[];
for(const a of vals)for(const b of vals)vec.push([a,b]);
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b],
add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-c,b-d];
const B=(x,y)=>mul(conj(x),y),mod=(x,n)=>(x%n+n)%n;
for(const t of [-3,-1,1,3])for(const x of vec){
 const c=[1,t],bc=conj(c),s=B(x,mul(c,x)),q=B(mul(bc,x),x)[1];
 const beta=sub(B(x,mul(c,x)),B(mul(c,x),x));
 if(beta[0]!==0||beta[1]!==2*q||q!==s[1])throw Error("diagonal phase");diag++;
 if(mod(beta[1],16)!==mod(-2*q,16))wrong++;
 for(const y of vec){
  const r=B(mul(bc,x),y)[1],z=B(x,mul(bc,y))[1];
  if(r+z!==2*B(x,y)[1])throw Error("adjoint");adj++;
  const xy=add(x,y),qxy=B(mul(bc,xy),xy)[1],qy=B(mul(bc,y),y)[1];
  if(qxy-q-qy-2*B(y,x)[1]!==2*r)throw Error("semichar expansion");pairs++;
  const betaCross=sub(B(mul(c,y),x),B(x,mul(c,y)));
  if(betaCross[1]!==-2*r)throw Error("cross sign");
  if(r!==0)wrongOrder++;
 }
}
console.log({diag,pairs,adj,wrong,wrongOrder});
```
These tests check conjugation, exponent signs and bilinear expansion; universal proof is the algebra above, with the explicitly retained native premises.

## Source and evidence
Direct compact pinned reads:
- Lib/Weil/Construction/FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4, 40–59 translation and product, 64–87 exact caller T,L,hv,H, 88 onward dual representatives and span.
- Lib/Weil/Construction/ThetaFunctional.lean b21b5f01564922bbd2ed309ef614111698b2384a, 189–190 beta_vecAtPoint_eq_one.
- Lib/General/LinearAlgebra/HuaIntegral.lean d62ceebe4b3b49aae6bc6eb3d247280abbbd8a37, 22–27 realHeis.
- Lib/Weil/Construction/FiniteHeisenberg.lean be448ff4db1da9bfa0fe7bd637272be079be2285, definitions psi0, traceOneAdele, semichar, finHeis, and traceOneAdele_mem, psi0_eq_one_of_mem.
- Lib/Weil/Construction/FiniteVacuum.lean b775c3efc7afae92b21402691f615e0dfbf73ee1, smul_mem_stdLattice, dot_mem.
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1, 140 normalized finite operator.
- Lib/Weil/Construction/Projections.lean 7a187f8be18a00b889082b56818393f20a7f88e4, 131–134 finite vacuum invariance.
- Lib/Shimura/Uniformisation/LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa, 66–88 definitions and 158 shift composition.
- Lib/Shimura/ComplexTheta/CanonicalMultiplier.lean f0648bf8e9109ca31c541d499f677f2791b5b479, canonical multiplier, normalized shift, isAppellHumbert_canonicalMultiplier.
- Lib/Shimura/Uniformisation/PeriodLattice.lean 824270590e45ed08d656f2a424b200de63795eb1, classLattice full rank/discrete instances.
- New/Curve/FrameSections.lean 6bc331571971534045115e265473cfa148de9f14, exists_finitePart_of_isTightFrame actual caller; preserves tight frame, same delta, area equation and integral torsion values.
- Lib/Weil/Construction/ConjugateJetDefs.lean bdc5981f77f6b2e3f94b757118ea664a7a1f1f08, VacuumExpansion data.
- Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028, downstream sum_shift_mul_shift.
- Lib/Weil/Construction/AdelicHeisenberg.lean 6d56fe0aa1762a56778d40f9086f69e721f91b14, global cocycle.

Actual GitHub jobs rechecked 46167991747 and 46292558378, each pick/run/record completed success, IDs 141049757839/141049807770/141054376890 and 141439225567/141439291679/141446926342. No new Lean replay, no graph edits, no retired dependency or source savings. No O(N) general proof-search claim. Native probes for an authenticated workspace (not executed): import Lib.Weil.Construction.FockThetaFunctions; #check semichar_finiteImage; #check isAppellHumbert_canonicalMultiplier; #print axioms Space.exists_entireTheta_eq. No duplicate dispatch; manager/integration own native gate. The human RH proof remains OPEN; standard Weil construction, injectivity and translation law, CM normalization, lattice/frobenius and other quantitative primitives retain exact source scope.

RESUME HERE: after manager confirmation, pay the actual thetaSpace_le_of_thetaShift_mem span seam in FockThetaFunctions 94–100 using the SAME nonzero vacuum and finite-part linear image; identify the underlying Frobenius irreducibility statement and prove the orbit-span consequence without conflating all entire functions with the fixed theta space. HANDOFF editor/manager: replace the C2 multiplier/Appell–Humbert placeholder by the preferred five short equations above; retain original lattice/vacuum and all hypotheses, no new variant or closure claim.
