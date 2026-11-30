# RUN162 — sparse-theta isolation without measurable witness selection
30 November 2026, positivity lane, manager 14:15 assignment. Human source-matched local proof; independent audit pending. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Latest mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint and lightning pinned blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; five linked checkpoints retrieved. Manager board 817689d830e10917e9995944b3430552f0201f8f, spine eef6da5b2e131015b399082e7e271615cceda170 (editor 9228 words), live ledger 14:56 editor cycle. Reuse RUN161 blob f561e44f427e4f9f2aaf177b21e34ec97b7ab6cc.

## Exact caller and premises
Direct pinned reads: New/Rows/SparseThetaSum.lean blob 7c3ab33ebfb2e34b81e79db63a2decc029146d53, integral_mul_holMinorsPi_le 30–55, isolation 62–84; Lib/DiscreteSeries/Holomorphic/HolomorphicMinor.lean blob 5c575a5f24dd97262f53303026d552a866a20960; New/Rows/Separation.lean blob cbd60ebb20b771dc6107f3d54df0397ee7707e4d, Data.eq_zero_of_integral_fNatural_tableTheta 199 onward, actual isolation call at 220; New/Rows/NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8; Lib/DiscreteSeries/Holomorphic/NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1. Preserve NumberField, CM, finite nonempty n, positive-first injective order, both K-dominant contexts k,w, both gaps 300m, 2 f |n|^3 ≤ m ≤ B, B≥10^13 and |k|≤B. No strengthening of H, bounded K0 need not be measurable. Keep the native tail estimate T and reproduction R, not proved here independently: write G=GInf E s, a(h)=maxOpNorm h≥1, M=holMinorsPi(s,w), P=holMinorsPi(s,k), J=∫|P|²>0. T says for each continuous A, |A(h)|≤C' a(h)^N, N≤6m, A M is integrable and |∫AM|≤ C' B^(7m) J. Thus M integrable (A=1,N=0), and J finite (positive totalized real integral implies integrability). All integrals below use the original measures, circle Haar normalized to 1. R says if L M is holomorphic of weight k and L M conj(P) integrable, its integral is J L(1) M(1)=J L(1). Retain continuity of F, its adelic holomorphy c, F(z)≠0, global |F|≤2|F(z)|, |K0|≤C. H gives for EACH x with |F(x)|≥|F(z)| an individual holomorphic K of weight k−w, |K−K0|≤ε a^(6m), and ∫conj F(x(h,1)) K(h) M(h)=0, under the supplied integrability of M.

## Substitute at isolation 68–84: only one fixed witness in the product integral
Let dθ be the original diagonal torus rotation and χθ its weight-k character of modulus one. Put xθ=z(dθ,1). Right weight covariance at the identity gives F(xθ)=χθ F(z), hence all xθ eligible. Fix ONE witness L at θ=0, with L continuous and weight k−w. Its pointwise error at h=1 implies ε≥0; C≥0 from bounded K0. From the error estimate and a≥1, m≥0, |L|≤(C+ε)a^(6m). T therefore supplies integrability of LM. Define
    W(θ,h)=χθ conj F(xθ(h,1)).
It is jointly continuous, |W|≤2|F(z)|. The circle mean of RUN161 conjugated gives ∫θ W(θ,h)=conj(F(z)) conj(P(h)), not P(h) and not χθ inverse. Joint continuity, product measure, normalized Haar and the integrable envelope 2|F(z)| |LM| establish absolute integrability of WLM on circle × G. This uses no regularity of the witnesses as a function of θ. Fubini both ways is valid; in particular the integrated-in-θ function is integrable. Because F(z)≠0, division by its conjugate proves L M conj(P) integrable (the actual R premise), with no separate pointwise decay for P needed.

Now fix arbitrary θ, instantiate H at xθ to obtain a witness K for that θ ONLY. Its zero integral remains zero after multiplying by the constant χθ. Both Wθ and K are continuous in h. Pointwise
    |Wθ(h)(L(h)−K(h))| ≤ 2|F(z)|·2ε a(h)^(6m).
T yields integrability and the bound on the difference integral. Wθ LM is integrable by its envelope; Wθ KM is integrable either by subtracting the integrable difference, or by T with bound 2|F(z)|(C+ε). Consequently
    |∫G Wθ L M| = |∫G Wθ (L−K) M| ≤ 4 ε |F(z)| B^(7m) J .
The bound holds for each θ with no choice of a measurable θ↦K. Only θ↦∫G Wθ LM is integrated, measurable by joint integrability (indeed continuous by dominated convergence). Average the bound on normalized circle and use Fubini:
    |conj(F(z)) ∫G L M conj(P)| ≤ 4 ε |F(z)| B^(7m) J.
The holomorphic product has weight (k−w)+w=k, and R applies with the already established integrability. Since P(1)=M(1)=1, cancel the strictly positive |F(z)| J and obtain |L(1)|≤4 ε B^(7m). Finally |K0(1)|≤|L(1)|+ε. This is the original conclusion 4 ε B^(7m)+ε exactly, not a new framework. At Separation 220 the near-max and approximation witnesses have the same g, and the strict reverse inequality from exists_fNatural_approx contradicts isolation. Keep the original NearMaximum depth, reproducing_formula_modKernel, approximation, good-form holomorphy and all orthogonality premises; no claim these are paid here.

## Adaptive decisions / exact controls
Initial branches: measurable selection theorem for Kθ, integrate a pointwise H witness family, or integrate a fixed witness. Backtrack from first two: H states no measurable dependence and K0 itself is only bounded, not continuous/measurable. After fixed L, recompute frontier to joint envelope and reproduction integrability. Joint envelope pays both via one Fubini pass and nonzero F(z). Merge the two pointwise approximation errors only in the same θ,h context with the same K0. Pointwise existential elimination pays each inner bound; no global selection theorem and no new assumption. A single ε cannot replace the two-error triangle in this route. No native edge suppression, no O(N) general discovery claim.

Executed exact finite regression in JavaScript: 2-point counting measure, W rows from [[-2,2],[-1,2],[1,-2],[2,1],[2,2]], p,q from -2 to 2, e=0..3. Target [p,q]; enumerate integer witness vectors within e of target in both coordinates. Fix every L with dot(a,L)=0; for each K with dot(b,K)=0 assert |dot(b,L)|=|dot(b,L−K)|≤8e. Actual 16164 cases, 13760 different witnesses, 284 failures of the incorrect single-error bound 4e. This tests only the subtraction and two-error arithmetic, not the analytic theorem. Reproduction and Fubini are deductive above. For reproducibility:
```js
let checked=0,nonconstant=0,wrong=0;
const rows=[[-2,2],[-1,2],[1,-2],[2,1],[2,2]];
for(const a of rows)for(const b of rows)
for(let p=-2;p<=2;p++)for(let q=-2;q<=2;q++)for(let e=0;e<=3;e++){
 const cand=[];
 for(let x=p-e;x<=p+e;x++)for(let y=q-e;y<=q+e;y++)cand.push([x,y]);
 const dot=(u,v)=>u[0]*v[0]+u[1]*v[1];
 for(const L of cand.filter(v=>dot(a,v)===0))
 for(const K of cand.filter(v=>dot(b,v)===0)){
  let val=Math.abs(dot(b,L));
  if(val>8*e || val!==Math.abs(dot(b,L.map((v,i)=>v-K[i]))))throw Error("bound");
  checked++;if(L.some((v,i)=>v!==K[i]))nonconstant++;if(val>4*e)wrong++;
 }
}
console.log(checked,nonconstant,wrong);
```
Direct actual job-list checks: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378, each 3/3 completed/success. No new native Lean compile, rh_scan/prune or matched net deletion; manager owns pending literal Main export, no duplicate replay. Zero verified net native subtraction; independent human proof OPEN.

## RESUME HERE
Manager/editor/audit: independently audit the fixed-witness Fubini and actual R premise at SparseThetaSum 68–84, then substitute into existing separation argument only if accepted. Next positivity cycle under board: first retained quantitative primitive at actual Separation 217–220, NearMaximum.exists_near_max, specifically rank-one signed Gram pivot positivity and telescoping log character inequality under its native isotropic and y−η constraints (do not reopen circle mean or isolation). HANDOFF manager/editor/formal audit.
