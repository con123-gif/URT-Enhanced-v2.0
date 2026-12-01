# Theta RUN169 — collision-sensitive Schur jet at the actual marked receiver
1 December 2026. DERIVED / independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70 (04:12 assignment), ledger 02aa6c8f0a44f609d4693f80e904f7e602489e25, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51. Read current mission, board, live spine/ledger, both pinned directives, five URT checkpoints, root AGENTS, swarm/handoff/expansion and RUN168. This is the existing A1 receiver, not a new theta dimension route or a native replacement.

## 1. Exact determinant budget for the existing null-coupling frame

Work over O=valRingCp(p), p prime, nonzero theta in O (the actual hπ gives |theta|=p^omega>0). Write N=card n', B=boxes κ N, S=allowed Frobenius indices, pr_e sigma the original partner, ev the original even-place set. For one ordered edge sigma→tau=pr_e sigma put P=p^e, and for each place x let t_x be the number of height-one columns if x not in ev, otherwise zero, r_x the number of columns of heights h!=1 below N, D_x their total boxes. Keep multiplicities κ(x,h), including h=0 which contributes no vector/box. In the following count r_x includes h=0 exactly as native couplingCount: a formal cost for a height-zero one-form constraint is permitted even though its domain is zero and its determinant is 1. The actual determinant cost is then at most the stated cost.

Let Y_x(a,j) be the actual integral evaluation array. Select an O-row lattice in O^h for each x,h and a matrix M_xh whose rows form its basis. Each required linear functional ell on O^h constrained by ell(u) in alpha O costs at most v_p(alpha) in determinant valuation: after pulling back to the current lattice, if all coefficients already lie in alpha O no change; otherwise use a coefficient c of minimum valuation, integral elementary column operations clear the others, and multiply that coordinate by alpha/c. This gives an explicit finite free sublattice; its determinant factor has valuation v(alpha)-v(c)<=v(alpha). Apply successively to all constraints. Full scaling means h coordinate constraints. This is the valuation-ring determinant-divisibility mechanism in JetDivisibility:34–47, restricted to nonzero theta as required at the jet caller.

For every edge, choose a P-th root alpha of theta in O (algebraic closedness of Cp). Impose the following three families, updating the row lattices by intersection, not choosing different frames for different factors:
* For both heights >1, scale every row coefficient at the cheaper end: source by alpha if D_sigma<=P D_tau, otherwise target by theta. Weighted cost min(D_sigma/P,D_tau) in units v(theta).
* For source height >1 versus target height 1, always impose on each source high row u the condition sum_a u·Y_sigma(a,·) * root_P(Y_tau(a,0)) in alpha O (choose integral roots individually). Cost at most r_sigma/P. In characteristic p, raising to P converts this to the desired pairing with the target height-one row, which is a scalar multiple of Y_tau(a,0). No target mark exemption is applicable to a source high row.
* For source height 1 outside ev, choose source scaling by alpha if t_sigma<=P(r_tau+t_tau); otherwise constrain each target high row, and each target height-one row outside ev, by sum_a Y_sigma(a,0)^P * (u·Y_tau(a,·)) in theta O. This costs min(t_sigma/P,r_tau+t_tau). If sigma is marked even, source height one is exempt; if target is marked even, the height-one/height-one pair is exempt. Height-zero constraints can be retained as harmless zero functionals, so the formula is exact as a charged budget even when actual cost is smaller.

For any homomorphism to any characteristic-p ring killing theta, the source-root constraints imply the pairings vanish after P-th power; target constraints vanish directly. No reduction to a domain or residue field. The three families cover all nonexempt pairs of existing positive heights, including self-partners, with no need for a symmetric orientation or invertible reduction. Intersecting for all edges preserves all previous constraints. Thus if C=sum_(e in S,sigma) couplingCount(p,κ,N,ev,sigma,pr_e sigma,e), then
    product_(x,h<N) |det M_xh|^κ(x,h) >= |theta|^C.
The cost is precisely the three summands in LiveSum:69–73, not a count of colliding boxes alone. Actual lattice determinants are nonzero. This reconstructs exists_null_coupling_frames at the hypotheses used by norm_schurJet_le; no claim for theta=0 or native deletion.

## 2. Pay the original Schur entry using one evaluated minor product

Keep FitsRanks n n' κ and the actual row i', column i. Let L(Q)=(Q(partial)Theta)(0), an additive linear functional on finite polynomials in the matrix variables. Use SchurMatrix:148–151: the product of tableau minors P_i'(XY) is the expansion of the Schur row against b_j(Y) times the original determinant powers. Apply L in X. The coefficient subgroup norm ball and coord_mem_of_coeff_mem (98–104, integral basis valid over every ring, not merely linear independence over Cp) bound |L(Schur_(i',i))| by the maximal coefficient norm of the resulting polynomial in Y. For this one polynomial choose integral Y where its evaluation attains the maximal coefficient norm: divide by a maximal nonzero coefficient, reduce modulo the maximal ideal, choose a point off the nonzero reduced polynomial over the infinite residue field, and lift. Zero polynomial is immediate. This is exactly exists_val_coeff_le_val_eval at IsogenyIntegrality:64–80; not a new generic evaluation premise.

Apply section 1 to this same Y. Write g for the native nonnegative integer charge with original guard hg in JetDivisibility:67–68, m_g=sum of g over the boxes of row i'. Introduce independent auxiliary variables U_(h,k,x,b) for h<N,k<h, x a place, b an output row label. For X_(x,b,a) substitute varpi times
    Z_(x,b,a) = sum_(h,k) p^g(x,h,b) (M_xh(k,·)·Y_x(a,·)) U_(h,k,x,b).
The constant coefficients vanish. In every map of the original power-series algebra into a characteristic-p ring killing C(theta), the expanded coupling sum of Z_(sigma,b,a)^P Z_(tau,b,a) vanishes: sum over a is exactly the frame pairing from section 1. Nonexempt terms vanish by that pairing; exempt terms vanish because hg makes one charge positive, so its p factor vanishes. Different b do not mix because the substitution uses the same b at both ends. This verifies the full quantified IsIntegralOnNullCone guard, not only its specialization to the residue field. Apply the original null-cone theorem for the same Theta and varpi; RUN168 three-term bound remains conditional pending prime-window independent audit.

In every h-minor of P_i'(XY), substituting Z amounts to right multiplication by M_xh^T and multiplication of its rows by varpi p^g(x,h,b). Hence the transformed product of minors has the exact scalar factor
    A=varpi^B p^m_g product_(x,h) det(M_xh)^κ(x,h),
up to the transpose determinant identity, with |A|>=p^(-rho B-m_g+omega C)>0. Here |varpi|=p^(-rho), |theta|=p^omega, and B counts the boxes in columns strictly below N. The transformed polynomial is a product of determinants of the auxiliary U variables, all coefficients integral and homogeneous degree B. Chain rule for constant-coefficient differential operators (jet_subst_linearSeries, JetDivisibility:93–99) gives A times the original evaluated minor-product jet as a sum of integral multiples of d! [U^d]Theta(varpi Z). The latter coefficient has norm <=1. Crucially the factorial is a product over multi-index support, not B!: the native auxiliary alphabet has cardinal |Phi| N sum_(h<N) h <= |Phi| N^3. For each d_x>0, Legendre's formula yields v_p(d_x!) >= d_x/(p-1)-(floor(log_p B)+1), because its base-p digit sum has at most floor(log_p B)+1 digits, each <=p-1. Sum over support using sum d_x=B; B=0 uses the empty support and native Nat.log zero convention. Ultrametric sum and division by the nonzero A give exactly
    |schurJet κ Theta i' i| <= p^(m_g - [(1/(p-1)-rho) B + omega C - |Phi| N^3 (floor(log_p B)+1)]).
No extra factorial, sign change, or determinant normalization. This is the exact original norm_schurJet_le, conditional only on its stated null-cone, charge and rank inputs. The source determinant expansion and integral coordinate extraction remain the same, not replaced by a new wrapper.

## 3. The actual marked receiver LocalStatement:115–143

Use exactly N=D.n(j+1), B=boxes D.κ N, S={e<=p.log B | Odd e or p=P.d}, pr_e(sigma)=placeOfInt(-p^e)*sigma, ev={sigma | inducedPlace sigma in Λ}, rho=nonsplitWeight, omega=(chiK-1)/2. The charge at (sigma,h,b) with w=inducedPlace sigma is
    g=1_[(w in Λ and h=1 and b not in J_w) or (star w in Λ and b in J_(star w))].
Keep disjoint Λ and star Λ, the actual J of LocalStatement:110–113, and the marked/served hypotheses. If Λ empty the guard hg is vacuous even in the ramified case. Otherwise the marked prime is inert, each allowed e is odd, and the induced partner place is star w by JetExponentBound:51–53. If sigma in ev, either b notin J_w (first charge) or b in J_w (partner's conjugate charge, for ANY h). If the partner is in ev and h=1, either b in J_(star w) (source conjugate charge) or b notin J_(star w) (partner first charge). This proves the actual guard, including h=0 for the first branch. The parenthesis in section 2 is now exactly Data.jetExponent p j (evenPlaces Λ) by JetExponentBound:115–118. For the same local standard-data jet series, use map_schurJet with isLiftWeight_kappa, thetaProducts_normal_form at delta=1 and r<=1 via original periodFactor norm-one and norm_star_piG_le_one, then norm_jetSeries_le on the same two projections. This pays the jet part of mem_raises, not its separate diagonal/branching charge balance at :131–143. Retain the latter original argument, and the index and global height suppliers. No new prime choices or independent witnesses across interfaces.

## 4. Executed exact combinatorial checks (JavaScript, finite regression only)

```js
let costChecks=0, coverageChecks=0, omitted=0, first=null, highTie=0, lowTie=0;
for(const p of [2,3,5,13])for(const e of [0,1,2,3]){
 const P=p**e;
 for(let a1=0;a1<=3;a1++)for(let a2=0;a2<=3;a2++)for(let a3=0;a3<=3;a3++)
 for(let b1=0;b1<=3;b1++)for(let b2=0;b2<=3;b2++)for(let b3=0;b3<=3;b3++)
 for(const evA of [false,true])for(const evB of [false,true]){
  const a=[0,a1,a2,a3],b=[0,b1,b2,b3],tA=evA?0:a1,tB=evB?0:b1,rA=a2+a3,rB=b2+b3,DA=2*a2+3*a3,DB=2*b2+3*b3;
  const leftHigh=DA<=P*DB,leftLow=tA<=P*(rB+tB);
  if(DA===P*DB)highTie++;if(tA===P*(rB+tB))lowTie++;
  let actual=0;
  for(let h=1;h<=3;h++){
    actual+=a[h]*(h===1?(!evA&&leftLow?1:0):1+(leftHigh?h:0));
    actual+=P*b[h]*(h===1?(!evB&&!leftLow?1:0):(!leftLow?1:0)+(!leftHigh?h:0));
  }
  const target=Math.min(tA,P*(rB+tB))+rA+Math.min(DA,P*DB);
  if(actual!==target)throw Error("cost");costChecks++;
  for(let h=1;h<=3;h++)for(let k=1;k<=3;k++){
   if(!a[h]||!b[k]||h===1&&(evA||k===1&&evB))continue;
   const viaHH=h>1&&k>1;const viaHL=h>1&&k===1;
   const viaLH=h===1&&(!evA)&&(leftLow||k>1||!evB);
   if(!(viaHH||viaHL||viaLH))throw Error("coverage");coverageChecks++;
   const coveredWithoutHL=viaHH||viaLH||(viaHL&&leftHigh);
   if(!coveredWithoutHL){omitted++;first??={p,e,a,b,evA,evB,h,k};}
  }
 }
}
let guard=0, dropped=0;
for(const mark of [-1,0,1])for(let bits=0;bits<32;bits++)for(let h=1;h<=5;h++)for(let b=0;b<5;b++)for(const w of [0,1]){
 const J=(bits>>b)&1,g=(w,h)=>Number((w===mark&&h===1&&!J)||(1-w===mark&&J));
 if(w===mark||h===1&&1-w===mark){
  if(!(g(w,1)||g(1-w,h)))throw Error("guard");guard++;
  if(!((w===mark&&!J)||(1-w===mark&&h===1&&!J)))dropped++;
 }
}
console.log({costChecks,coverageChecks,highTie,lowTie,omitted,first,guard,dropped});
```

Actual results: 262144 cost identities; 1069056 active nonexempt positive-height pair coverage checks; 6976 high cost ties, 10272 low cost ties; 60336 uncovered pairs if the high-to-low linear constraint is omitted (first p=2,e=0,a=[0,0,0,1],b=[0,1,0,0],both unmarked,h=3,k=1); 1920 marked charge guard checks, 960 failures after dropping the conjugate charge. These are combinatorial coverage/cost checks, not executions of Cp or Lean; the omitted cases show a failure of the proposed covering argument, not necessarily of the entire bound. The symbolic proof above covers arbitrary finite ranks, p,e and original coefficient-ring maps. 

Adaptive local search: first try choosing only the cheapest full endpoint; the source-high/target-low case is not covered when the target high block is empty, so backtrack, add the indispensable source linear constraint (cost r_sigma/P), then reprice and select the cheaper height-one orientation. Merge only the exact same row lattice and evaluation Y by intersection across edges. Propagate the resulting determinant budget into a single homogeneous minor-product jet, cancel scalar factors before norms, and reject B! in favor of the multi-index factorial. Keep the native conjugate charge after the guard control. This is a source-matched human reconstruction, not a performance benchmark or O(N) general proof discovery. No independent audit yet. Historical RUN109 46167991747 three jobs directly reread completed success (141049757839,141049807770,141054376890). No new native compile, rh_scan/prune/reduce/auto/frontier, CI dispatch, graph scan or deletion; native retirement STOP per manager. Actual canonical spine 13123 whitespace words; verified net native subtraction remains zero. 

Sources under grh-compact/src at compact pin: New/Curve/JetDivisibility.lean 5f6e6f63dc7bfc35aedc136ae8330510d3493f06:20–54,58–111; New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b:67–73; New/Curve/FormalParameter.lean 61130bd5600a2b1f1679cfe0a18123d2c458d425:99–105; New/Curve/ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda:86–143; Lib/GLn/SchurModule/SchurMatrix.lean 8c91b4b7888c99e604df5fa2dd38a130b4fea7bb:91–104,145–159; Lib/CM/LocalHeight/IsogenyIntegrality.lean 1b7411b4a950de12649c1f2cd171de834f8363fa:64–80; New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:106–143; New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:49–53,113–118.

RESUME HERE: independent prime-window audit of RUN169 at JetDivisibility:24–54,65–111 and LocalStatement:123–130, especially height-zero count, directed root constraints, same Y and same U variables, multi-index factorial, and original nonzero theta. If accepted, editor substitutes at the existing marked receiver only. Next unpaid theta receiver is exact row charge versus diagonal/branching cancellation at LocalStatement:131–143; retain RUN168 pending independent audit. HANDOFF manager/editor/prime-window audit. Do not open another native or human variant or change live baseline.
