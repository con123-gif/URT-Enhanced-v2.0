# RUN165 — exact profile/Gram chart unfolding at the Rallis majorant
1 December 2026. PARTIAL, source-matched mathematical reconstruction for independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec and lightning c894234c49cf82dac100631755fe71fc01127a7b directly retrieved; five checkpoint blobs 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read. Manager 02:12 board c2dcd607840e640e9e25053b457826189900a02c; current spine b3d21acb331b95b8055fcc6a8531d4654271f5c0 (12644 whitespace words), ledger 9023be88378cf376235c11dd66eb741196c1d09a. Reuse RUN142,143,144,145,146,147 and RUN164, not a second doubling proof. No new native source change.

## Actual missing measure chart at Defs:82–106
Retain the original CM space V=(J,x), G=G(E,s), left Haar mu, rational subgroup Gamma=V.Gamma, counting Haar on Gamma, and the exact native cutoff quotient measure beta mu. The move is y_g=x g (matrix notation for G.mat); the rational embedding is gamma -> x^{-1} gamma x. For the SAME compact enlarged profile set N from RUN146 and Defs:76–77, let D_z be dyadicDiag(z), and for rational invertible Z set B_g(Z)=y_g^{-1} Z_A D_z^{-1}. For each occurring label (z,Q), Q=Z*JZ, choose ONCE a rational basis Z0 of Gram Q and an adelic point a with B_a(Z0) in N. The set of labels is countable (E countable; finite matrix size). No measurable choice of a reduced basis depending on g is needed.

Define E_(z,Q)={g:B_g(Z0) in N}. For every rational invertible Z of Gram Q, gamma=Z0 Z^{-1} is a rational isometry: gamma*J gamma=(Z^{-1})* Q Z^{-1}=J. Conversely every such isometry determines exactly one Z=gamma^{-1} Z0. In the actual moving frame,
    B_(ratEmbed(gamma) g)(Z0)=B_g(Z),
    B_a(Z0) B_g(Z)^{-1}=G.mat(a^{-1} ratEmbed(gamma) g).
Thus the precise chart count is
    # {Z : Z*JZ=Q, B_g(Z) in N} = sum_(eta in Gamma) 1_E(eta g).
There is no stabilizer factor: the rational basis is invertible, and the rational embedding injective. The second displayed identity gives E subset a K, with K=G.mat^{-1}(val(N N^{-1})), the uniform compact in Defs:82, because G.mat is a closed embedding. E is closed by continuity of B_g(Z0) and compactness of N, hence compact. Therefore by nonnegative cutoff unfolding and left Haar invariance,
    integral_(beta mu) # {Z : Z*JZ=Q, B_g(Z) in N} = mu(E) <= mu(K) < infinity.
This is an exact reconstruction of the upper-bound step at Defs:84–106, not a new alternate native theorem. Note that the native indicator uses a^{-1} eta g, not g eta a^{-1}; left Haar is sufficient. Do not set quotient volume to one or assume finite quotient volume in this proof. The cutoff property sum_eta beta(eta g)=1 is enough: by Tonelli and left invariance the orbit sum unfolds even when neither the quotient volume nor the signed integral is yet known finite. Proper-action cutoff existence and discrete rational embedding are original named inputs, not assumed consequences of finite covolume.

## Pay the same two callers, with no circular volume assumption
Use RUN146's original point-count bound U_z=C1 b^(2t A_z), profile multiplicity lower bound L_z=c3 b^(2D_z)>0 at any eligible selected profile z, and Gram count C2 b^H_z, where in these scalar exponents D_z abbreviates the positive-difference sum (not the diagonal matrix above). Let B_z(g) count all enlarged profile bases; let I be the countable set of profiles satisfying the original sum/pairing bounds. The measurable envelope
    pointCount(g) <= sum_(z in I) (U_z/L_z) B_z(g)
is valid by choosing ONE eligible profile at g, with B_z(g)>=L_z, then including all nonnegative terms. This is why no measurability of the selected profile is required. Every occurring Gram label satisfies the normalized compact Gram-entry condition, so integrating and using the chart estimate just proved gives
    integral pointCount <= (C1 C2 / c3) mu(K) sum_(z in I) b^(H_z+2t A_z-2D_z) < infinity.
The final summability is exactly the existing RUN146 positive-part argument (r>2t) and is not repeated. All constants independent of g,z; rank-zero native trivial group branch retained. In particular the t=0 case for positive rank yields finite quotient volume because the empty-column matrix count is identically one (Defs:129–131); no prior finite volume is used. This pays the measure/Gram chart receiver for C_N at ZeroTermHeight:133 and the finite-volume input at SharpData:177–178. Keep the distinct C_E bound from RUN144/145 and the same doubled datum I_d; together with the prior RUN143 exact cutoff unfolding and RUN142 two majorants, the absolute integrals are bounded by C_E I_d and C_N I_d separately. The signed doubling equality still requires the original normalized Siegel–Weil equality, clean graph, Weil covariance and rapid operator bound. No independent proof of those or of compact-profile/Minkowski primitives here.

## Compact editor replacement after audit
Replace only the phrase “quotient charts OPEN” in the C_N measure-chart portion by a link and the following: “For fixed profile z and Gram Q, choose one occurring Z0 at a. With B_g(Z)=(xg)^−1 Z_A D_z^−1, gamma=Z0 Z^−1 gives B_(gamma g)(Z0)=B_g(Z); the count is an orbit sum of one chart indicator. Its integral is the chart Haar mass <=mu(K), K=G.mat^−1(val(N N^−1)); t=0 gives finite quotient volume without assuming it.” Here gamma g uses the rational embedding. Keep proper-action cutoff existence, compact-profile/Minkowski, separate majorants, Siegel–Weil equality and classwise span explicitly scoped. This is local gap payment, not net compression. No proposed duplicate manuscript or additional native wrapper.

## Adaptive navigation and evidence
Rejected a direct integrability claim from pointwise finite counts; rejected probability quotient or a measurable moving choice of Z. Once the exact same-Gram bijection was established, resistance reduced to one compact chart mass rather than a new global estimate. Unfold with original cutoff and retain separate nonnegative majorants; merge the finite-volume and C_N receiver at the same Defs theorem using t=0. No full new graph scan, no rh_scan/prune/reduce/auto/frontier execution, no new CI dispatch or source retirement; integration owns that. No general O(N) proof-search claim. Direct baseline 46167991747 job receipt: pick 141049757839, run 141049807770, record 141054376890 all success; historical only, not a new replay. Latest manager's matched original source 76149/76144 lines and zero verified net subtraction unchanged; RH independent human proof OPEN.

Source authentication and 33 literal source assertions executed against the following nine blobs, all matched (connector reads; not proof verification):
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5 (73–131; hN, choose! A r a hr, lintegral_orbitMeasure_lintegral, injection, t=Empty).
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e (138–140).
- Lib/Adelic/Witt/SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a (224–225).
- Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd (toRatCoords, ratEmbed).
- Lib/Adelic/QuotientMeasure/Packing.lean 498aaa596eb8176d0ee865c61f94e8391a478f7a (IsCutoff.measurePreserving, measurePreserving_orbitMeasure, lintegral_orbitMeasure_lintegral).
- Lib/General/Measure/SubgroupIntegral.lean 9b2f5dd8d960b8efe9f7545b6affe463de4d274f (IsCutoff, qms).
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8 (126–142).
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5 (150–195).
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea (20–29).
MahlerForms e9813ececc420c3d83b2dce1f134a2eb8020b124 also directly read; not counted in nine-file certificate.

Finite noncommutative regression (S3, not actual adelic proof): 54,432 exact count cases, 9,072 exact weighted unfolding cases, 13,824 wrong-inverse individual hits rejected. Unequal cutoff weights on each left orbit; not Haar probability or equal weights. Reproduce with node:
```js
const P=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(new Set([a,b,c]).size===3)P.push([a,b,c]);
const key=a=>a.join(""),idx=new Map(P.map((p,i)=>[key(p),i]));
const m=(a,b)=>idx.get(key(P[b].map(j=>P[a][j]))),id=idx.get("012"),inv=a=>P.findIndex((_,b)=>m(a,b)===id);
const G=P.map((_,i)=>i),s=idx.get("102"),c=idx.get("120"),subs=[[id],[id,s],[id,c,m(c,c)],G];
let point=0,integral=0,wrong=0;
for(const H of subs){const w=Array(6).fill(0);
 for(const g of G)if(!w[g]){const orb=H.map(h=>m(h,g)).sort((a,b)=>a-b);orb.forEach((v,i)=>w[v]=i+1)}
 const den=H.length*(H.length+1)/2;
 for(let mask=1;mask<64;mask++)for(const z0 of G)for(const d of G){
  const N=b=>Boolean(mask&(1<<b)),B=(g,z)=>m(m(inv(g),z),inv(d)),E=g=>N(B(g,z0));
  const a=G.find(E);if(a===undefined)throw Error("empty chart");let I=0;
  for(const g of G){let n=0,k=0;
   for(const h of H){const z=m(h,z0),gamma=m(z0,inv(z));const hit=N(B(g,z));
    if(hit!==E(m(gamma,g)))throw Error("orbit orientation");
    if(hit&&!E(m(inv(gamma),g)))wrong++;
    if(hit)n++;if(E(m(h,g)))k++;}
   if(n!==k)throw Error("count");point++;I+=w[g]*n;}
  if(I!==den*G.filter(E).length)throw Error("unfolding");integral++;
 }}
if(point!==54432||integral!==9072||wrong!==13824)throw Error("coverage");
console.log({point,integral,wrong});
```
The incorrect inverse can reindex a whole orbit sum harmlessly, but it is false as the individual basis-to-chart correspondence; the negative controls are only for that individual identity. No inference of analytic convergence from finite tests. Actual adelic proof is the preceding exact bijection and nonnegative Haar unfolding.

RESUME HERE: at MahlerForms.lean:54–61, pay exists_isCompact_profileBases by tracing the precise MinkowskiSecond.minkowski_second output, determinant lower bound and sum-of-profile upper bound with the same moving y=xg. Do not repeat the chart count; preserve the compact normal-form and Siegel–Weil equality as OPEN. HANDOFF TO manager/editor and independent audit: replace only the measure-chart gap, reuse all existing majorants.
