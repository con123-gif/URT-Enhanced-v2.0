# RUN157 — independent selected-orbit audit at the two actual C2 receivers

30 November 2026. ACCEPT the scoped RUN165 human specialization (not native replacement). Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact upstream pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, historical sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec and lightning c894234c49cf82dac100631755fe71fc01127a7b; five linked checkpoints consulted. Board 2dd926a74030e80c29fe089c814dcde3042e3ddf (18:12); ledger 579684f886a93a910e144181f93cd0e64d883cbe (18:54); spine bad1b726c69f0e8d392c7639b5a4e1fc12c0cb39 (10340 whitespace words). RUN165 candidate blob 0c331d45d4a650a5fbbd0a81f11c715b5171827a read at its actual path. Prior RUN156 cusp and RUN154 fixed-witness audits retained. Do not change manager's separate primary native height/comparison target.

## Exact source anchors directly read
All upstream paths relative to grh-compact/src at the compact pin.
- New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53:62–84: universal H is called only in the theta-indexed choice, and K 0 is the sole witness in the joint integrand.
- New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d:199–236: H is for star F, selected g from near maximum, M _ (hl _ a) supplies approximation; actual reproducing formula and classwise zero pairing retained.
- Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd:124–126,189–204,268–303: G=GInf × Gf, matrix components, rational frame, vecAtPoint and baseLattice.
- Lib/Adelic/Witt/SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a:224–225: move is right frame multiplication.
- Lib/Adelic/Reduction/FirstMinimum.lean 701ad5475dc3fe1156447ce513009f9a57be6525:23–34: inverse acts on the left of vecAtPoint; exact cutoff and quantifiers.
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:65–77: EuclideanSpace over infinite place × index; infimum inserts 1.
- Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea:185–188: diagTorus entries lie in Circle.
- Lib/DiscreteSeries/Holomorphic/HolomorphicExtension.lean 2cfbf29e001ad5906736dcadbecc9a3cde9b538d:80–82; HolomorphicMinor.lean 5c575a5f24dd97262f53303026d552a866a20960:43–51: exact right covariance and circle mean.
- Lib/DiscreteSeries/Holomorphic/NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1:27–79: original nonzero rapid-level hypotheses and depth contradiction.
- New/Rows/NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8:64–79,99,136–141: separate carrier context; xl only directly consumed at its chosen x.
- New/Exchange/GridModuli.lean fcd137da01a82d43834ba2ac248a6049a5d569e8:32–36,78–80: original weights and gap.

## Manuscript-ready replacement (one paragraph, conditional on retained suppliers)
Choose the same nonzero near-maximum point z, with |F| <= 2|F(z)|, and apply the existing cusp contradiction only there. Put D_theta=(diag(theta.toCircle^o),1) at the infinite/finite components. For each rational y, vecAtPoint(V.move(z D_theta),y)=D_theta^(-1) vecAtPoint(V.move z,y). Its finite component is unchanged, and every complex coordinate is multiplied by a unit-modulus scalar; hence the rational base lattice and its Euclidean length function coincide, and so do their first minima (including the cutoff 1). Right covariance gives F(z D_theta)=chi_theta F(z), |chi_theta|=1. Thus the SAME depth bound (Bc)^(-1/2) at z holds at every z D_theta, with B=5b,c=b^23 for Separation. The same fixed K0,C,epsilon therefore admits the original witness K_theta and zero pairing at every point of this orbit, by the retained approximation and classwise reproduction inputs. The existing fixed-witness circle-mean proof uses H exactly there (including theta=0) and gives |K0(1)| <= (4 B^(7m)+1)epsilon, contradicting its strict reverse. No measurable family of witnesses or depth estimate at other points is needed in this human caller. At NaturalFormNear the distinct carrier x has B=5b,c=D.x1; only xl _ le_rfl is used, so retain that single carrier depth, the global factor-two bound and the separate moving-input depth hl.

## Scope and adaptive decisions
Initial state had three routes: repeat universal depth proof (already accepted), retain native isolation unchanged (valid fallback, requires universal H), or weaken the human isolation interface to the actual orbit. Source inspection of H at SparseThetaSum:68–71 shows only orbit obligations. Next state required exact depth transport and phase: inverse frame formula and identity finite component close the lattice condition; diagonal ordinary unitary preserves the Euclidean norm, not just the signed hermitian form. Both orbit obligations now merge at the same chosen point and weights. Reject left rotation (generally changes lengths), arbitrary indefinite-unitary isometry (false), and single-point pairing alone (other theta pairings are required). After this discharge, the separate carrier needs only its own reflexive threshold; do not merge carrier and moving input or replace D.x1 with b^23. Preserve level inclusion using piGBar_mul_star.symm and sqrtNegDInE, conjugation, rapidness, original weight/level/gap/numerical hypotheses, common K0,C,epsilon, all-i all-zeta orthogonality, stable range and highest-vector/Fock/nabla span and integrability I. No new primitive approximation, reproduction, or Hom-lattice scale theorem is paid. Retain universal H and depth interfaces if using native isolation as written; no native deletion or replay. This is premise specialization at actual human callers, not measured net source reduction or general O(N) proof discovery.

## Independently executed exact regression
Different from RUN165's scalar regression: noncommuting indefinite-unitary boost and two independent rational complex diagonal phases. A boost inverse has numerator [[5,-4],[-4,5]], denominator 3, and preserves the signed form diag(1,-1), not the ordinary norm. Phase numerators have denominator 5; correct inverse ordering applies rotation AFTER the boost to the vector. Wrong-order and arbitrary indefinite-unitary controls must actually fail. This tests coordinate algebra only, not global adelic lattice geometry, analytic theorem or Lean.

```js
function orbitCertificate(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sc=(k,a)=>[k*a[0],k*a[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], norm=a=>a[0]*a[0]+a[1]*a[1], n=v=>v.reduce((s,a)=>s+norm(a),0n), boost=v=>[add(sc(5n,v[0]),sc(-4n,v[1])),add(sc(-4n,v[0]),sc(5n,v[1]))], phases=[[5n,0n],[-5n,0n],[0n,5n],[0n,-5n],[3n,4n],[3n,-4n],[-3n,4n],[-3n,-4n]], rotate=(v,p,q)=>[mul(p,v[0]),mul(q,v[1])], ck=(b,m)=>{if(!b)throw Error(m)};
 let models=0, right=0, wrongOrder=0, noncompact=0;
 for(let a=-2n;a<=2n;a++)for(let b=-2n;b<=2n;b++)for(let c=-2n;c<=2n;c++)for(let d=-2n;d<=2n;d++){
  let v=[[a,b],[c,d]];if(n(v)===0n)continue;models++;
  const w=boost(v);
  if(n(w)!==9n*n(v))noncompact++;
  for(const p of phases)for(const q of phases){
   ck(n(rotate(w,p,q))===25n*n(w),"right rotation failed");right++;
   if(n(boost(rotate(v,p,q)))!==25n*n(w))wrongOrder++;
  }
 }
 ck(noncompact>0&&wrongOrder>0,"negative controls failed");
 return {models,right,wrongOrder,noncompact};
}
console.log(orbitCertificate());
```

Actual executed result: {"models":624,"right":39936,"wrongOrder":30016,"noncompact":600}. Historical direct actual job-list checks for 46167991747,46232195227,46292558378,46437806433 each returned pick/run/record completed/success (12/12). These are accepted baseline/comparator job receipts only, not replay of RUN157. No native Lean environment, scanner/pruner/auto/frontier run, new CI dispatch, root graph cut or source removal this cycle. Canonical spine directly counted at 10340 words; verified native net subtraction zero per manager. A1–C3 OPEN; D/E conditional; independent ten-page assembly OPEN.

## RESUME HERE
Editor/manager: substitute the above one paragraph into the existing C2 cusp and isolation text only if net prose decreases; retain original full native fallback. Next acceleration action: independently audit the positivity lane's forthcoming quantitative Hom-lattice scale at NaturalFormNear:136–141, only after its peer derivation and manager approval, preserving distinct carrier x and moving g. No repeat of orbit, cusp or signed Gram arithmetic.
