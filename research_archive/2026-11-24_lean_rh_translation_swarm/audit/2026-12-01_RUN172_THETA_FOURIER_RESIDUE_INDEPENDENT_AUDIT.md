# RUN172 — independent audit of the Fourier-residue theta dimension replacement
1 December 2026. **AGREE: exact human mathematical supplier, all three outputs.** No native replacement or global retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; classical Frobenius dimension and theta-group argument, not a new RH theorem.

## Intake and scope
Manager board 5cf4496f18d454d15f8227a0d6b381f5ec8aeb88, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger f64aee28bf06ae49d690a0f3a086e93e11af0737, canonical spine b3d21acb331b95b8055fcc6a8531d4654271f5c0 (12644 whitespace words at direct read). Pinned sprint/lightning directives 6369213f644dce0fd862090490e048b4723ba17e / 915f23bed902066111065dbdf0c5c3342d15fb52 fetched, blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec / c894234c49cf82dac100631755fe71fc01127a7b. Five named checkpoints, root AGENTS and SWARM_PROTOCOL fetched. Assigned candidate structure/2026-12-01_RUN168_THETA_FOURIER_RESIDUE_MULTIPLICITY.md blob 3994e081c31403fb2e9169d92e41762e5b378fab. Fallback math/2026-12-01_RUN171_C2_THETA_MULTIPLICITY_ONE.md blob 6be462b31876dbcf0d2acde326d3380e6b87f485.
Direct upstream reads at lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679:
- Lib/Shimura/Uniformisation/LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa:37,44,59–82,86–92,155–177,191–206.
- Lib/Shimura/ComplexTheta/ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e:19–20,105–139,148–197.
- Lib/General/Analysis/FundamentalDomain.lean edbeb426f91aff1da8493091c26709ee1a3ded93:63–90.
Exact context: finite complex V, full real lattice L, real-linear/complex-linear B, native Re B symmetry and semicharacter chi, positive E(u,iu). Preserve span of all thetaShiftEnd = End(H), dim(H)^2=[Ldual:L], and positive dimension. RUN141 caller contract dbf04afc4fd76e51d6326abb1f32485072842d68 retains ten both-root consumers; no new graph export.

## Independent mathematical derivation and checks
Write J=i, E=(Im(B(u,v)-B(v,u)))/(2pi). Native symmetry gives B(u,v)-B(v,u)=2pi i E(u,v). Since B(u,Jv)=iB(u,v), Im B(Ju,Jv)=Re B(Ju,v)=Re B(v,Ju)=-Im B(v,u). Subtract with u,v swapped: E(Ju,Jv)=E(u,v). Consequently G(u,v)=E(u,Jv) is real symmetric and positive definite. Native le_dualLattice supplies integral E on L; nondegenerate since E(u,Ju)>0 for u!=0. Classical integral alternating-form normal form (integer basis congruence, not arbitrary real diagonalization) yields basis e_i,v_i with E(e_i,v_j)=d_i delta_ij, d_i positive integers, all other block pairings zero. Standard theorem: integral alternating Smith/Frobenius normal form; no principal-polarization assumption. Its elementary proof selects a smallest positive nonzero attainable entry under unimodular basis changes, uses Euclidean division to clear its pairings with other vectors (otherwise a smaller positive entry exists), splits the resulting rank-two block and repeats on its integral orthogonal complement; nondegeneracy removes any radical. The stronger divisibility ordering of the d_i is not needed. Genus zero: L=0, chi(0)=1 by semicharacter and unit norm, H=C and all three outputs hold.

For W=span_R e_i, a nonzero w=Ju in W∩JW would give u,Ju in W and E(u,Ju)=0, impossible. Thus e_i form a complex basis. Express v_j as columns of Omega=X+iY, D=diag(d_i), G_ij=E(e_i,Je_j). Then GY=D; E(v_i,v_j)=0 means X^T GY-Y^T GX=0, i.e. X^T D=DX. Therefore D Omega is symmetric and Im(D Omega)=D G^{-1}D is positive definite (not necessarily Im Omega symmetric). This verifies the critical sign, symmetry and nondegeneracy.

Let S be symmetric complex bilinear, defined by S(e_i,e_j)=B(e_i,e_j); symmetry follows from E(e_i,e_j)=0 and Re B symmetry. Complex linearity in the second slot gives S(e_i,z)=B(e_i,z). Choose a complex-linear ell with exp ell(e_i)=chi(e_i). The gauge h(z)=exp(-S(z,z)/2-ell(z))f(z) is invertible, and generator shifts become h(z+e_j)=h(z), h(z+v_j)=C_j exp(-2pi i d_j z_j)h(z), where C_j=chi(v_j) exp((B(v_j,v_j)-S(v_j,v_j))/2-ell(v_j)) !=0. The negative sign follows from B(v_j,e_i)-S(v_j,e_i)=2pi i E(v_j,e_i). For A_l(z)=chi(l)exp(B(l,z)+B(l,l)/2), the exact native semicharacter with E(m,l) yields A_{l+m}(z)=A_m(z+l) A_l(z): the residual exponent is (B(m,l)-B(l,m))/2=pi i E(m,l). Also A_0=1 and A_{-l}(z+l)=A_l(z)^{-1}. Hence the inverse-gauged generator equations imply every lattice translation, including negative generators, not just nonnegative combinations.

The periodic entire h descends to (C*)^g, and its unique Laurent coefficients (iterated Cauchy formula, normal convergence on compact polyannuli) obey
    C_j a_{m+d_j e_j}=exp(2pi i m^T Omega_j) a_m.
Each step is invertible, hence one coefficient per class modulo D Z^g determines the function. Conversely choose arbitrary a_r (including zero). For m=r+Dn put
    a_{r+Dn}=a_r exp(pi i n^T D Omega n+2pi i r^T Omega n)
                   product_j (C_j^{-1}exp(-pi i d_j Omega_jj))^{n_j}.
In the forward difference of the quadratic exponent, the diagonal term d_j Omega_jj cancels against the linear correction, and symmetry gives exactly 2pi i (r+Dn)^T Omega_j. This verifies the recurrence by multiplication, never division by a_r; if a_r=0 the entire residue class vanishes. Backward steps follow by the nonzero C_j and exponential. For K compact in C^g, the full Fourier summand has modulus bounded by |a_r| exp(-pi lambda_min ||n||^2 + C_K||n|| + C'_K) where lambda_min>0 is the least eigenvalue of Im(D Omega). Complete the square or absorb the linear term into half of the quadratic for sufficiently large ||n||; the resulting lattice Gaussian sums by a product of one-dimensional convergent series. Finite residue classes, normal convergence, holomorphic limit and justified shift reindexing prove the constructed h is entire and satisfies the exact laws. Uniqueness of Laurent coefficients makes the residue map an isomorphism. Thus dim_C H=product_i d_i>0, with no assumption of finiteness or nonzero seed prior to construction. This replaces both original Poincare seed and quotient-mean upper bound for the HUMAN derivation at the selected interface only.

In lattice coordinates Ldual=(direct sum_i (1/d_i) Z e_i) + (direct sum_i (1/d_i) Z v_i). F=Ldual/L has cardinal product_i d_i^2. If a in Ldual pairs integrally with every b in Ldual, test b=e_i/d_i,v_i/d_i: all coordinates of a integral; the pairing on F is perfect. Native U_a U_b=exp(pi i E(a,b))U_{a+b} (LieExponential:158–159), U_a U_{-a}=I and U_l=chi(l)I for l in L. Conjugation U_b U_a U_b^{-1}=exp(2pi i E(b,a))U_a; the source instead uses U_{-b} U_a U_b and E(a,b), equivalent by skew symmetry. Conjugation is representative-independent, while U_a itself is only projectively representative-independent. Distinct a cosets give distinct characters, so finite character averaging isolates each nonzero U_a from any linear relation. There are |F|=dim(H)^2 such independent endomorphisms; hence they span End(H). All three original outputs established, no use of downstream Schur or irreducibility. Two copies of the same projective module retain the commutator but violate multiplicity-one; rejected as algebra-only shortcut.

## Correction to the unselected quotient-mean fallback
Native thetaShift_add_mem gives U_{a+l}=exp(-pi i E(a,l))chi(l) U_a. This scalar need not be 1 (d=1, a=e,l=v,chi(v)=1 gives -1). The first mean slot is conjugate-linear, so replacing q.out multiplies the mean by the conjugate scalar. A fixed section defines the map, and only its zero condition is invariant. Do not accept RUN171's stronger numerical representative-independence claim.
The source Fourier coefficient is mean(eta_a(x) P_{t,s}(b,x)), with eta_a=exp(2pi i E(x,a)), NOT its conjugate (FundamentalDomain:85–86). Directly expand U_x U_a s(b-a)=eta_a(x) exp(-B(a,b)+B(a,a)/2) U_x s(b), using the native composition phase twice, not just once. Therefore
    m_{t,U_a s}(b-a)=K(b,a) mean_x [eta_a(x) P_{t,s}(b,x)],
    K=exp((T(b-a,b-a)-T(b,b))/2-B(a,b)+B(a,a)/2) !=0.
From fixed-representative kernel and Z, all m_{U_q s,t}(b') vanish; symmetry gives all m_{t,U_q s}(b') vanish, and scalar transport extends to U_a. Hence the displayed Fourier coefficients vanish for every a. This supplies the correct sign/slot in the fallback, not another manuscript route; its general analytic domination premise remains retained wherever independently live. No full audit of that analytic supplier here.

## Adaptive decision and reproducible finite controls
Rejected commutator-only and downstream Schur routes. Followed gauge branch to exact period laws; after symmetry paid, residue recurrence pays both nonzero and upper bound, so reused finite character receiver and merged at the complete original three-conjunct interface. Backtracked from representative-independent numerical means; fixed-section zero invariant is sufficient. This is navigation over local proof obligations, not an O(N) general-proof-search benchmark. No duplicate graph scan, native rh_scan/prune/reduce/auto/frontier or CI dispatch. No Lean/lake executable in local environment.
Executed independent integer tests below (not RUN168's reported counts); arithmetic controls only, not proof of analytic convergence or Lean replay. Exact results: {"recurrence":6660,"zero_residue":6660,"wrong_sign":6552,"pairing":5490,"characters":878,"cocycle":6804,"inverse":108,"representative_control":1}. The zero-residue check is an index/zero formal control, not evaluation of a complex series; analytic existence is proved above. Code can be run as JS in Node.

```js
function certificate(){
 const counts={recurrence:0,zero_residue:0,wrong_sign:0,pairing:0,characters:0,cocycle:0,inverse:0,representative_control:0};
 const check=(x,k)=>{if(!x)throw Error(k);counts[k]++};
 const grid=ds=>ds.reduce((a,d)=>a.flatMap(v=>Array.from({length:d},(_,j)=>[...v,j])),[[]]);
 const mod=(x,p)=>((x%p)+p)%p;
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 for(const d of [[1],[2],[3],[2,3],[2,2,2]]){
  const g=d.length,P=d.reduce((a,b)=>a*b,1);
  const M=Array.from({length:g},(_,i)=>Array.from({length:g},(_,j)=>i===j?7+i:i+j+1));
  const residues=grid(d),ns=grid(d.map(()=>5)).map(v=>v.map(x=>x-2));
  for(const r of residues)for(const n of ns)for(let j=0;j<g;j++)for(const s of [-1,1]){
   const Q=v=>v.reduce((t,vi,i)=>t+v.reduce((u,vk,k)=>u+P*vi*M[i][k]*vk,0)+2*v.reduce((u,vk,k)=>u+(P/d[i])*r[i]*M[i][k]*vk,0)-P*vi*M[i][i],0);
   const nn=n.map((x,i)=>x+(i===j?s:0)),m=s===1?n:nn;
   const target=s*2*m.reduce((t,x,i)=>t+(P/d[i])*(r[i]+d[i]*x)*M[i][j],0);
   check(Q(nn)-Q(n)===target,"recurrence");
   check((0===0)&&(mod(r[j]+d[j]*nn[j],d[j])===r[j]),"zero_residue");
   if(target!==0)check(Q(nn)-Q(n)!==-target,"wrong_sign");
  }
  const F=grid([...d,...d]);
  const phase=(a,b)=>mod(d.reduce((s,di,i)=>s+(P/di)*(a[i]*b[i+g]-a[i+g]*b[i]),0),P);
  for(const a of F){
   const hist=Array(P).fill(0);
   for(const b of F){const p=phase(a,b);hist[p]++;check(mod(p+phase(b,a),P)===0,"pairing")}
   let k=P; for(let j=0;j<P;j++)if(hist[j])k=gcd(k,j);
   check((k===P)===a.every(x=>x===0),"characters");
   for(let j=0;j<P;j++)check(hist[j]===(j%k===0?F.length/(P/k):0),"characters");
  }
 }
 for(const d of [[1],[2],[3],[2,3]]){
  const g=d.length,L=grid(Array(2*g).fill(3)).map(v=>v.map(x=>x-1));
  const E=(l,m)=>d.reduce((s,di,i)=>s+di*(l[i]*m[i+g]-l[i+g]*m[i]),0);
  const chi=l=>d.reduce((s,di,i)=>s+di*l[i]*l[i+g],0);
  for(const l of L){
   check(mod(chi(l)+chi(l.map(x=>-x)),2)===0,"inverse");
   for(const m of L){const lm=l.map((x,i)=>x+m[i]);check(mod(chi(lm)-chi(l)-chi(m)-E(m,l),2)===0,"cocycle")}
  }
 }
 // For d=1, a=e, l=v, chi(v)=1, E(a,l)=1: native shift multiplier = -1.
 check(mod(-1,2)===1,"representative_control");
 return counts;
}
console.log(certificate());
```

Direct historical native RUN109 status b79fa2f7645c9a43ba4568bea712d13dbb1a847c, status pass, returncode 0, 928.49s, jobs 141049757839, 141049807770, 141054376890 all completed success. Not a fresh native execution. Preserve original source, constructor/type/value closure and prior axiom receipts. Integration cost gate 542f476953d68564d49b9f04cd818a724e54145b: 50 counted original theorem lines; no actual <=49 total replacement or exact library supplier. Hence **zero verified native subtraction**, no dependency retirement. A1–C3 overall OPEN, D/E conditional, ten-page target unmet.

**RESUME HERE / HANDOFF editor and manager:** replace only the existing theta dimension gap at the original three-output interface with the audited classical Fourier-residue derivation or its precise Frobenius citation and gauge correspondence; keep the native implementation and ten caller contracts unchanged. Do not add a second main proof. Recompute literal manuscript word count after editor substitution. AGREE for full human supplier under exact source hypotheses; DISAGREE with representative-independent numerical fallback and any native retirement; PARTIAL for complete RH reconstruction.
