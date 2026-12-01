# RUN170 — independent audit of the primary Frobenius rank and direct nonzero-line route
1 December 2026. Audit lane; source-matched classical mathematical audit, not a kernel replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 1 December 01:12, ledger 63a651af8378992ff6891586273c9a0cfd9c12a2, spine 3c7d4943ea8614adcd36c7556e0f62849a40f6a3. Pinned directives 6369213f and 915f23be, five linked lightning checkpoints, SWARM_PROTOCOL and root AGENTS fetched. Candidate structure/2026-12-01_RUN166_PRIMARY_FROBENIUS_RANK_TRANSPORT.md blob 508011495b282b36eb47195008310473077254cf; predecessor RUN165_PRIMARY_KERNEL_LENGTH_GATE and authenticated kernel lane RUN139_COMMON_PARAMETER_DEFORMATION_AND_PAIRING_GATE blob c4f7239ea134c265a0147f6e793973f6eea04e4d consulted. No repeat local ideal audit or graph scan.

## Verdict
AGREE for the two congruence-specific mathematical receivers, with the precise scope below. DISAGREE with any inference that these replace the shared universally quantified parameter theorem or license retirement. PARTIAL for the full RH reconstruction. No new native proof or reduction.

## Exact source anchors
Relative to grh-compact/src/Lib/Shimura/:
* CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159: 41–43 cardinal/nonzero torsion and arithmetic, 47 hM, 48–57 F/Hg/G and polarization, 65–83 kappa/Z/K/Phi, 90–101 Y and scaled factorization, 102–122 pairing/unscaling/rigidity (retain P).
* CongruenceRelation/KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9: 25–54 generic closure, 59–67 good-place generator, 92–101 full torsion closure, 112–136 signature, 147–200 universal parameter, 207–226 cardinal/zero specialization.
* IntegralModel/GroupBaseChange.lean 4de9d27bb8e68bab0e8caf419fd45c7d673311cf: 85–96, 115–124 exact linear point equivalence, all-point and pulled-section identity. IntegralModel/UniversalPoints.lean 351bd08e69b067f029357acbe4de7e87d6ac: 97–113, J.2 holds for every exponent N, not just N=1.
* AbelianScheme/ThetaFamily.lean bd3ea7d6355f81c816e7811596193b0a27612b99: 30–42 local finite Noetherian test receiver. Classical smooth relative Frobenius finite flat: Stacks 0FW2 (50.19.5) and 0CC6 (33.36.2,4–6), read directly this run. Use these as named classical geometry, not a claim of native Lean correspondence.

## 1. Same-source transport and primary rank
Keep original V valuation subring of C, onto V→k with algebraically closed k of characteristic l, original good/safe split place, full structures and original isogenies psi_A. Let X=x0.groupScheme, h=m(bottom), r=m(A), d=(beta-b)^h, ebar=(star beta-b)^h, Q=l^r, mu=l^h. By hq and hM, h>=r and Q|A|=mu (|A| uses residue cardinal, not arithmetic norm of beta-b).

On T-points the F component precomposes by absolute Frobenius on T, with the twisted base compatibility. Naturality and the base-change universal property (GroupBaseChange:115–124, evaluate also at identity T=X) identify g_A=psi_(A,r)∘f_r, where f_r:X→X^(l^r) is relative Frobenius and psi_(A,r) is the twisted reduction of the SAME original psi_A. For a k-algebra coordinate ring R the relative map R⊗_(k,F^r)k→R sends a⊗c to a^Q c. In particular do not replace it with the k-linear power map on unchanged target coefficients. Frobenius twist is an equivalence here because k is perfect. For smooth X, f_r is finite faithfully flat and universally homeomorphic (r=0 identity); its identity kernel J is local of algebra k[[t_1,...,t_n]]/(t_i^Q) using smooth parameters, length Q^n. No smoothness assumption on X[d] or on finite torsion.

Let K_A=ker g_A and L_r=ker psi_(A,r). The original K+Y kills K_A by debar*d on all its finite local coordinate algebra components; these are valid native tests, hence scheme annihilation. Therefore also J. L_r is killed by the same product by faithful flat descent along K_A→L_r or by generic closure as below. Coprimality gives primary products on all three groups. For r>0, df_r=0, so Lie J=Lie X. The nonzero k-line from exists_lie_line lies in Lie J[d], since beta-b kills that line. Conversely star beta-b is invertible on J[d] by Bezout with d, and sends all Lie X into that line. Thus t_d=1, t_ebar=n-1. The factors' augmentation ideals have Q-th power zero elementwise by pullback to J and the split projection. For each factor with embedding dimension t, cotangent lifts generate its algebra (nilpotence and Nakayama), so length≤Q^t. Since the two lengths multiply to Q^n and t_d+t_ebar=n, equality holds in both bounds; len J[d]=Q. If r=0, J is the identity scheme and len J[d]=1 without a tangent claim. If h=0, d=ebar=1, |A|=1 and r=0.

For the integral kernel L=ker psi_A, generic torsion is covered by fullStructure; Z kills it by mu and Y by debar*d. Generic finite flat closure extends this annihilation, giving primary products over V. Each factor is finite flat because its coordinate algebra is a V-module retract of the finite free full kernel. Cartier (char 0) makes the generic fibre reduced. J.2 and kappa identify the generic d-primary sections precisely as sigma(A), hence len L_r[d]=|A|. Support specializes onto all special k-points: for a prime P of the finite flat coordinate algebra over maximal ideal of V, flat going-down gives Q0⊂P over 0; the finite integral domain modulo Q0 localizes to C, and integral closedness of V forces that quotient to be V. All generic points extend by the same integrality. This uses original V fraction field C, not a general non-algebraically-closed fraction field.

The base-changed map K_A→L_r is fppf and the exact primary sequence follows by fppf-local lifting and applying the Bezout idempotent onto d-torsion. It is a J[d]-torsor, therefore
    len(K_A[d]) = len(J[d]) len(L_r[d]) = l^(m A)|A| = mu.
Relative Frobenius is bijective on geometric k-points, and naturality on pulled sections maps each original reduction to the corresponding twisted reduction. The primary points therefore satisfy K_A[d](k)=range(Phi A) in the actual common X. No arbitrary identification of distinct Hecke targets.

The previous RUN165 local-ring lemma is valid: X[d] has tangent dimension ≤1 by the same line argument (h=0 trivial); translations reduce to local Artinian k-algebras k[t]/(t^s), whose ideals are precisely powers of (t). For any subgroup scheme, translation by its own k-points identifies its local lengths. Hence same support AND total length determine the subgroup as an embedded scheme. Equal range Phi gives K_A[d]=K_A'[d]. Primary decomposition now shows ebar*g_A' kills K_A on all tests; the exact factorization receiver supplies the scaled morphism. Retain both directions, pairing P, unscaling and rigidity. This is a scoped substitute at the congruence caller only, not a new preferred parallel proof.

## 2. Direct nonzero-line receiver and arbitrary test points
Let w=ker baseHom. Original good-place data give 0≠c∈w, t−1∈w and t w⊂(c). In E_c=ker[c], the endomorphism [t] is idempotent because t(t−1)∈(c). On EVERY V-scheme test point, a[t]x=0 for a∈w, and [t]x=x whenever w kills x. Its image is the closed fixed locus ker(1−[t]), hence E_w, and the inverse of the product inclusion is x↦([t]x,(1−[t])x). This is an all-test group-scheme splitting, not just a count of rational points. Projection/inclusion split the coordinate module of E_w off the finite flat E_c; finite flat over local V is free. No Noetherian assumption on V. The generic fibre is finite reduced, fullStructure identifies its |T| points, and the special fibre has the same length. The nonzero signature line is w-killed, so special E_w is not reduced at identity; it has strictly fewer than |T| k-points. Consequently the original additive reduction on T has a nonzero kernel by pigeonhole. Surjectivity onto all special points is unnecessary here. This supplies exactly the nonzero input at CongruenceStep:41–43/104–107, retaining sigma and arithmetic Bezout guards.

## 3. Fail-closed quantifier and cost gate
The rank route says something about the particular Hecke isogenies g_A and a particular ambient X[d]. The actual exists_ker_parameter at KernelReduction:147–155 chooses tau BEFORE every isogeny psi, every injective family c, every ring map G:B→B' (B' not assumed local or reduced), base-compatible arbitrary test a, and multiplier upsilon/u with upsilon*u=z. The rank identity does not prove either of those uniform implications for general psi and upsilon. For example a nonzero dual-number point in alpha_l has the same field reduction as zero; counts alone do not prove the required implication for such tests. And the two alpha_l axes in alpha_l×alpha_l have equal lengths/support but distinct subobjects: the one-dimensional ambient hypothesis is indispensable. These are scope negative controls, not counterexamples to the native theorem.

RUN139's authenticated literal graph has an independent deformation path tangent_bound→finrank_le_of_placeTorsion→exists_param_pow_card_eq_zero→exists_ker_parameter, root mask 3, and separate lift consumers of generic factorization/pairing. No re-extraction here. Even changing both congruence callers cannot remove that path. Manager's current same-signature shared theorem cost gate 54 old counted lines, at most 53 new including all helpers, has no literal candidate. Discard the prior optimistic 92-line gross deletion estimate; no authorization to delete shared suppliers. Current selected common-parameter proof remains the fallback and is already integrated in the live manuscript. Do not add this alternative to it unless a real positive-net same-signature replacement and replay are obtained.

Adaptive decisions: reject smoothness of finite torsion; take the truncated-product rank path and propagate the exact result through fppf primary projection. Merge same-context support and rank at the congruence receiver. Recompute resistance for the other caller: use all-test idempotent rather than universal parameter. After independent deformation incidence, backtrack on the proposed global cut; no shared obligation was discharged by changing just those receivers. No proof of O(N) general discovery.

## 4. Executed controls and receipt
The following JS was executed in this run. Counts are arithmetic/cyclic-group regression examples, NOT native algebraic geometry tests, kernel proofs or proof-discovery timings. Nonreduced test controls count nonzero tangent coefficients in dual-number examples; the scheme argument is above. F4 controls make the base twist visible on coefficients. Results: {"truncated_monomial_rank":80,"primary_rank_products":320,"primary_exactness":543,"idempotent_points":3371,"missing_guard_controls":5430,"nonreduced_test_controls":13,"twisted_coefficient_controls":8}. No Lean/lake binary found in local environment. No CI dispatch per manager. Direct historic workflow 46167991747 jobs pick, run (rh-compact-urt-native-endpoint-join-20261128), record: completed/success 3/3; not newly compiled. No native rh_scan/prune/reduce/auto/frontier or dependency retirement. Native matched comparator 76144, verified net subtraction ZERO; manager spine 11996 words (proof-only 11588), A1–C3 OPEN, D/E conditional. Ten-page proof outstanding.
```js
function certificate(){
  const assert=(b,m)=>{if(!b)throw Error(m)};
  let c={truncated_monomial_rank:0,primary_rank_products:0,primary_exactness:0,idempotent_points:0,missing_guard_controls:0,nonreduced_test_controls:0,twisted_coefficient_controls:0};
  for(const p of [2,3,5,7])for(let r=0;r<=3;r++){const Q=p**r;
    let a=1;for(let t=0;t<=4;t++){if(t>0){let b=0;for(let j=0;j<Q;j++)b+=a;a=b;}assert(a===Q**t,"monomial rank");c.truncated_monomial_rank++;}
    for(let n=1;n<=5;n++)for(let t=0;t<=n;t++){assert(Q**t*Q**(n-t)===Q**n,"product");c.primary_rank_products++;}
  }
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  for(let d=1;d<=12;d++)for(let e=1;e<=12;e++)if(gcd(d,e)===1){
    const N=d*e; const proj=Array.from({length:N},(_,i)=>i).find(i=>i%d===1%d&&i%e===0);
    assert(proj!==undefined,"CRT");
    for(let k=1;k<=N;k++)if(N%k===0){const image=new Set(),ker=[];for(let x=0;x<N;x++){
      if((d*x)%N===0){assert((proj*x)%N===x,"primary fix");image.add(x%k);if(x%k===0)ker.push(x);}
      else assert((d*proj*x)%N===0,"primary land");
    }
    const target=Array.from({length:k},(_,i)=>i).filter(i=>(d*i)%k===0);
    assert(target.length===image.size&&target.every(i=>image.has(i)),"onto");
    assert(ker.length*image.size===d,"rank mult");c.primary_exactness++;
    }
  }
  for(let m=2;m<=12;m++)for(let h=1;h<=12;h++){let n=m*h;for(let t=0;t<n;t++){
    const good=(t-1)%m===0&&(t*m)%n===0;
    if(good){for(let x=0;x<n;x++){let y=t*x%n;assert(t*y%n===y,"idempotent");assert(m*y%n===0,"land");if(m*x%n===0)assert(y===x,"fix");assert((y+((1-t)*x%n+n)%n)%n===x,"sum");c.idempotent_points++;}}
    else if((t*t-t)%n!==0)c.missing_guard_controls++;
  }}
  for(const p of [2,3,5,7])for(let a=1;a<p;a++){assert(a%p!==0,"nonzero tangent coefficient");c.nonreduced_test_controls++;}
  const mul4=(x,y)=>{let z=0;for(let j=0;j<2;j++)if((y>>j)&1)z^=x<<j;if(z&4)z^=7;return z;};
  for(let a=0;a<4;a++)for(let b=0;b<4;b++){const sq=x=>mul4(x,x);assert(sq(a^b)===(sq(a)^sq(b))&&sq(mul4(a,b))===mul4(sq(a),sq(b)),"F4 naturality");if(sq(a)!==a)c.twisted_coefficient_controls++;}
  return c;
}
console.log(certificate());
```

RESUME HERE / HANDOFF manager and integration: retain existing shared parameter theorem and its deformation consumer. Only reconsider the Frobenius route if a concrete same-signature, all-test replacement is supplied within the 53-line gate; otherwise redirect formal audit to the newly isolated Schur/valuation rigidity supplier on manager assignment, without reopening the already approved local parameter ideal. AGREE scoped conditional Frobenius and idempotent receivers; DISAGREE with shared retirement inference; PARTIAL full RH reconstruction.
