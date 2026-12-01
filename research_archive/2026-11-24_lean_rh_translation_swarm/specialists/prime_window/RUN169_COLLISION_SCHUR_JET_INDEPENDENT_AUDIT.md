# Prime-window RUN169 — independent audit of collision-sensitive Schur jets
1 December 2026. ACCEPTED scoped human derivation at the actual A1 marked jet receiver, with the explicit directional chain-rule and height-zero clarifications below. No new native proof or dependency retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Independently read theta RUN169 (842dae060d110a91c0b227ff9601878264a16c39), current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, 05:12 board 7c5d92f1abb1d5f025d202ed01d8484e845db70c, live spine e21c3c8db51e9ef46ef717c689ca592e5404724d and ledger 434b22303a08cc9421650619671fea274f28a9a1; both pinned directive revisions, five URT checkpoints, root AGENTS and handoff/protocol/expansion fetched. No duplicate RUN168 CM audit.

## 1. Exact directed cost and zero-height correction

Work over O=valRingCp p with p prime and theta nonzero (norm p^omega). Fix the actual single Y and ordered edge sigma -> tau=pr_e sigma, P=p^e. Write t_x=sum_{h<N,h=1,x notin ev} kappa(x,h), r_x=sum_{h<N,h!=1} kappa(x,h), D_x=sum_{h<N,h!=1} h kappa(x,h). In particular h=0 is included in r and not D; t=0 for N<=1. At each x,h use one rank-h row lattice shared by ALL kappa(x,h) minors of that height. Given a linear functional on its current basis and a nonzero scalar a, if all coefficients lie in aO do nothing. Otherwise choose coefficient c of minimum valuation, clear others by integral invertible elementary basis operations, and scale the first coordinate by a/c. This one operation enforces the constraint on ALL rows, not a separate determinant penalty per row. Its cost is at most v(a); full scaling costs h v(a). A zero-dimensional lattice has determinant 1. This is the concrete valuation-domain specialization of ModuleIndex.of_det_dvd at the actual nonzero-theta caller.

Choose alpha^P=theta and integral P-th roots of all required target Y entries in Cp. On each edge:
- h,k>1: scale the entire source high block by alpha if D_sigma<=P D_tau, else scale the target high block by theta.
- h>1,k=1: constrain the source row functional sum_a (u.Y_sigma(a)) root_P(Y_tau(a,0)) to alpha O. The target row is a scalar multiple of Y_tau(a,0), so the P-th power kills the ordered pairing. This constraint is needed even when tau is even/marked.
- h=1 source outside ev: if t_sigma<=P(r_tau+t_tau), scale source height-one block by alpha; else impose on target each high block and each non-even height-one block the functional sum_a Y_sigma(a,0)^P (u.Y_tau(a)) in theta O.

Intersections are implemented successively on the same lattice, so old constraints survive, even when sigma=tau. In every characteristic-p ring map killing theta the P-th power of a source-alpha multiple vanishes; the target-theta multiple vanishes directly. The root-functional argument uses Frobenius additivity and exact roots, never division in the quotient or reducedness. No assumption that pr is an involution. The only exemptions are h=1 and (sigma in ev or k=1 and tau in ev).

Multiplying determinant factors with their kappa multiplicities bounds the cost in units v(theta) by C_e,sigma=min(D_sigma/P,D_tau)+r_sigma/P+min(t_sigma/P,r_tau+t_tau). A height-zero formal charge is an overestimate, not an equality with the paid determinant cost: the nominal charge minus the paid worst-case functional count is kappa(sigma,0)/P plus kappa(tau,0) if the low-height target branch is selected, when N>0. Actual costs may be still smaller. This resolves the apparent mismatch in RUN169's positive-height counting tests. For the full all-h quantifier in exists_null_coupling_frames, set M_xh=theta I_h for h>=N, h>0; such heights do not occur in the determinant product and all corresponding pairs vanish. Height zero is vacuous. The native theorem also handles theta=0; our reconstruction deliberately uses the nonzero hypothesis of norm_schurJet_le, not a replacement for the full generic theorem. Then product_{x,h<N}|det M_xh|^kappa >= |theta|^C, C=sum_{e,sigma} C_e,sigma, exactly the required bound.

## 2. Correct chain-rule direction; no extra Y or factorial

Fix h_kappa: FitsRanks n n' kappa, N=card n', B=boxes kappa N, the actual tableau row i' and column i. Applying L(Q)=(Q(partial)Theta)(0) to the Schur row expansion sum_schur_smul_nablaBasis, coordinate extraction via coord_mem_of_coeff_mem places each Schur jet in the maximum coefficient norm ball of the resulting polynomial in Y. The basis is integral over arbitrary rings, not merely independent over Cp; retain that named original supplier. Choose one integral Y attaining the max norm by normalizing a largest coefficient and lifting a point outside the zero set over the infinite residue field. Zero polynomial is trivial. This is the actual h 0 evaluation receiver, not a separate Y for each factor.

For the resulting frames define T(U)_(x,b,a)=varpi sum_(h<N,k<h) p^g(x,h,b) (M_xh(k,.).Y_x(a,.)) U_(h,k,x,b). Its unscaled version has zero constant term. In every characteristic-p target of the power-series ring killing C(theta), the coefficient map phi composed with constants is a map to which the frame property applies. Expanding each ordered Frobenius pair yields one common b at both ends and the exact pairings above. For exempt terms hg makes at least one charge positive, so its p factor kills it. Apply the original IsIntegralOnNullCone at exactly these variables, same Y and same theta; no residue-field-only shortcut.

**Direction clarification to RUN169 section 2:** the polynomial transformation is the *adjoint on derivative symbols*, not literal substitution of T(U) into P_i'(XY) (which would introduce a second Y). The linear chain rule sends each U-derivative symbol to varpi p^g(x,h,b) sum_a X_(x,b,a) (M_xh(k,.).Y_x(a,.)). Thus a native auxiliary minor with rows labelled by the tableau and columns k becomes diag(varpi p^g) (XY)_minor M_xh^T. Taking determinants and multiplying gives A P_i'(XY), where
    A = varpi^B p^m_g product_(x,h<N) det(M_xh)^kappa(x,h),
    m_g = sum_(x,h,j,b) g(x,h,(i'_x)_(h,j,b)).
The polynomial on the U side is a product of minors with integral coefficients, homogeneous degree B. Hence the exact jet identity is jet(P_U,Theta composed T)=A jet(P_i'(XY),Theta), by jet_subst_linearSeries, not a claim about direct substitution into the original polynomial. Nonzero h_varpi and h_pi plus the determinant bound give |A|>=p^(-rho B-m_g+omega C)>0. No loss from transposition or extra normalization.

Every degree-B monomial d in P_U evaluates on the composed series as d! times its coefficient. Here d!=product_x d_x!, NOT B!. For positive d_x, Legendre gives v_p(d_x!)=(d_x-s_p(d_x))/(p-1)>=d_x/(p-1)-(floor(log_p B)+1). Sum over support; B=0 uses empty support, 0!=1 and Nat.log p 0=0. The auxiliary alphabet size is card Phi * N * sum_(h<N) h <= card Phi * N^3, including N=0. The coefficient norm bound is 1; ultrametric sum and division by |A| yield
    |schurJet kappa Theta i' i| <= p^(m_g-[(1/(p-1)-rho)B+omega C-card Phi*N^3*(floor(log_p B)+1)]).
This is precisely norm_schurJet_le, including the negative collision contribution when omega=-1. No change to FitRanks, charge guard or the original theta null-cone theorem.

## 3. Actual marked receiver; retain separate row-balance obligation

In LocalStatement:123–130 use the same hLambda, H.translateDatum_mem_standardData, J from :110–113, both projections, delta=1, same p and place. S={e<=p.log B | Odd e or p=P.d}, pr_e sigma=placeOfInt(-p^e)*sigma, ev={sigma | inducedPlace sigma in Lambda}, rho=nonsplitWeight, omega=(chiK-1)/2. For w=inducedPlace sigma define
    g(sigma,h,b)=1_[(w in Lambda and h=1 and b notin J_w) or (star w in Lambda and b in J_(star w))].
If Lambda empty hg is vacuous, including ramified p and e=0. Otherwise the marked served condition gives inert p; each e in S is odd, so partner induces star w by inducedPlace_neg_pow_mul_of_odd. If w in Lambda, then b notin J_w gives source charge at h=1, and b in J_w gives partner conjugate charge at ANY target height h (including zero in the guard). If partner is even and h=1, membership in J_(star w) gives source conjugate charge, otherwise partner first charge. This proves hg without merging J or changing marks. The receiver uses map_schurJet with isLiftWeight_kappa, normal form at radius <=1 via original periodFactor norm-one and norm_star_piG_le_one, then norm_jetSeries_le, and the bracket equals jetExponent by card_X. RUN168 independent audit has already accepted the scoped normal form with original CM/frame/isogeny suppliers. The separate diagonal/branching and charge balance at LocalStatement:131–143 is NOT paid here; neither are the index and global height chains.

## 4. Independent exact controls (executed JavaScript)
The cost check below includes zero-height multiplicities and N=0,1, unlike the positive-height-only peer regression. Tests count formal functional budgets, not actual Cp matrices or Lean. The matrix model tests the adjoint minor identity and distinguishes entrywise M from M^T; determinants alone cannot distinguish transposition. The factorial test uses exact integer valuations. 

```js
let cases=0,strict=0,pairs=0,zeroOnly=0,outside=0,empty=0,wrongLow=0;
for(const N of [0,1,2,3,4])for(const p of [2,3,13])for(const e of [0,1,2]){
 const P=p**e;
 const decode=x=>Array.from({length:N},(_,h)=>Math.floor(x/3**h)%3);
 for(let i=0;i<3**N;i++)for(let j=0;j<3**N;j++)for(const A of [false,true])for(const B of [false,true]){
  const a=decode(i),b=decode(j),t=(v,m)=>m?0:(v[1]||0);
  const r=v=>v.reduce((s,c,h)=>s+(h===1?0:c),0);
  const D=v=>v.reduce((s,c,h)=>s+(h===1?0:c*h),0);
  const L=t(a,A)<=P*(r(b)+t(b,B)),H=D(a)<=P*D(b);
  const bound=Math.min(t(a,A),P*(r(b)+t(b,B)))+r(a)+Math.min(D(a),P*D(b));
  let paid=0;
  for(let h=1;h<N;h++){
   if(h===1){if(!A&&L)paid+=a[h];if(!B&&!L)paid+=P*b[h];}
   else {paid+=a[h]*(1+(H?h:0));paid+=P*b[h]*((L?0:1)+(H?0:h));}
  }
  if(paid>bound||bound-paid!==(a[0]||0)+(L?0:P*(b[0]||0)))throw Error("cost");
  cases++;strict+=Number(paid<bound);empty+=Number(N===0);
  if(D(a)+D(b)+t(a,A)+t(b,B)===0&&bound>0)zeroOnly++;
  for(let h=1;h<N;h++)for(let k=1;k<N;k++){
   if(!a[h]||!b[k]||h===1&&(A||k===1&&B))continue;
   const sourceFull=h>1?H:!A&&L;
   const targetFull=k>1&&!H;
   const sourceLinear=h>1&&k===1;
   const targetLinear=h===1&&!A&&!L&&(k>1||!B);
   if(!(sourceFull||targetFull||sourceLinear||targetLinear))throw Error("pair");
   pairs++;
   if(!(sourceFull||targetFull||sourceLinear))wrongLow++;
  }
  for(let h=Math.max(1,N);h<=N+1;h++)for(let k=1;k<=N+1;k++)outside++;
 }
}
let factorial=0,zero=0,wrongBfact=0;
const vpFact=(n,p)=>{let v=0;while(n){n=Math.floor(n/p);v+=n;}return v};
const log=(n,p)=>{let j=0;while(n>=p){n=Math.floor(n/p);j++;}return j};
for(const p of [2,3,5,13])for(let a=0;a<=20;a++)for(let b=0;b<=20;b++)for(let c=0;c<=10;c++){
 const d=[a,b,c],B=a+b+c,s=d.filter(x=>x>0).length,v=d.reduce((z,x)=>z+vpFact(x,p),0);
 if((p-1)*v<B-(p-1)*s*(log(B,p)+1))throw Error("factorial");
 factorial++;zero+=Number(B===0);wrongBfact+=Number(vpFact(B,p)>v);
}
let matrix=0,transposeEntry=0;
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0)));
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0];
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
 const M=[[a,b],[c,d]];if(!det(M))continue;
 const X=[[1,2,3],[-1,0,2]],Y=[[2,1],[0,3],[1,-1]],S=[[3,0],[0,9]];
 const T=mul(S,mul(mul(X,Y),tr(M)));
 if(det(T)!==det(S)*det(mul(X,Y))*det(M))throw Error("adjoint minor");
 if(JSON.stringify(T)!==JSON.stringify(mul(S,mul(mul(X,Y),M))))transposeEntry++;
 matrix++;
}
console.log({cases,strict,pairs,zeroOnly,outside,empty,wrongLow,factorial,zero,wrongBfact,matrix,transposeEntry});
```

Actual output: cases=265716, strict=177276, pairs=793476, zeroOnly=2808, outside=2590740 (enumerated possible outside-height pairs, not a separate test), empty=36, wrongLow=369, factorial=19404, zero=4, wrongBfact=15592, matrix=496, transposeEntry=388. The wrongLow count is uncovered cases if the target low-branch functional is omitted; wrongBfact counts instances where substituting B! gives an unjustified larger valuation. These are finite regressions, not a substitute for the symbolic argument.

## 5. Compact editor intake and evidence
At the same marked jet receiver, intersect row lattices for all ordered Frobenius pairs. Each one-form constraint costs at most its scalar valuation, and full h-block scaling costs h times that valuation. The cheaper high/high endpoint, obligatory high/one source-root functional, and cheaper source-one or target-linear constraint give respectively min(D_sigma/p^e,D_tau), r_sigma/p^e, min(t_sigma/p^e,r_tau+t_tau), with the harmless zero-height overcharge retained. Thus the single frame has determinant norm product >=|theta|^C. Integral Schur-coordinate extraction and maximal-coefficient evaluation choose one Y; the common U substitution has all nonexempt couplings zero under every characteristic-p map killing theta, and exempt ones killed by the original charge. The adjoint chain rule on derivative symbols maps the auxiliary minor product to the evaluated original product times A=varpi^B p^m_g product det(M)^kappa. Since all coefficients of the composed theta series through degree B are integral, the multi-index factorial gives the valuation gain B/(p-1)-card Phi*N^3*(log_p B+1), and dividing by A gives the exact jetExponent inequality. Retain the same J, both charge disjuncts, hLambda, standard datum, nonzero theta and varpi, original rank, frame/CM suppliers, and separate diagonal/branching charge bound.

Direct pinned source blobs: JetDivisibility 5f6e6f63dc7bfc35aedc136ae8330510d3493f06:20–54,58–111; LiveSum 3efab3907b063bb2c59d182df981ad62862f8a1b:67–73; FormalParameter 61130bd5600a2b1f1679cfe0a18123d2c458d425:99–105; SchurMatrix 8c91b4b7888c99e604df5fa2dd38a130b4fea7bb:91–104,148–159; IsogenyIntegrality 1b7411b4a950de12649c1f2cd171de834f8363fa:64–80; ModuleIndex 214cc116f97852925f444db42bfa36cf563af508:65–72; LocalStatement 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:106–143; JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a:49–53,113–118; ThetaProducts 044e906a110715710a4a60c0b06d73d70483afda:86–143. Historical RUN109 46167991747 job IDs 141049757839,141049807770,141054376890 fetched directly, all completed success; persisted rc0 is manager evidence. Canonical count 13539 whitespace words on board; no new native compilation, CI dispatch, rh_scan/prune/reduce/auto/frontier or fresh graph access. Native subtraction remains zero by board; no changed baseline. A1–C3 OPEN; D/E conditional.

Adaptive local navigation: test positive-height exact cost, then broaden to original height-zero scope, backtrack from equality to upper bound; preserve all-h quantifier with free outside-height scaling. Merge contexts only for the same Y, lattice and auxiliary variables. Reject forward polynomial substitution and use exact adjoint chain rule; reject B! and retain support factorial. Propagate to actual LocalStatement jet bound, keep row-balance separate. No O(N) general proof-search or dependency removal claim.

RESUME HERE: theta lane supplies exact charge vs diagonal/branching balance at LocalStatement:131–143; independently audit that same receiver with J and markExponent fixed, using this accepted jet bound and retaining the original sum_inducedPlace_sub_star cancellation and tableau injection. Editor may integrate sections 1–3 once at the existing marked seam; do not add a competing manuscript. HANDOFF manager/editor/theta lane.
