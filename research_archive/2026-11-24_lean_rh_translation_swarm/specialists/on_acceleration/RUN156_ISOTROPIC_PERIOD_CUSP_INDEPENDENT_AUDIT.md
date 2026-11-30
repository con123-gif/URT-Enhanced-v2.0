# RUN156 — isotropic period, cusp disk and depth: independent scoped audit

30 November 2026. ACCEPT RUN164 at the exact existing exists_near_max caller, conditional on the original hypotheses and the already accepted RUN155 local K. No native replacement or new independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint and lightning versions, five linked checkpoints, current manager board 17:12 cycle, ledger bf175b08ae4d2ff68950fb7b401d77b004074fbf, editor spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4 (10413 words per ledger). RUN164 candidate 561d7a3d891b2de85f3cac6f9032c1efab2253af and RUN155 audit db3c5158a6f7cc1d900016f2bcfdd5a19ae693b8 directly read. Pinned NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1:27–79 and 32–35 local K; Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d:216–222; Staircase.lean 85b742026fe81e98b70d7750e17b0e99741c2a4e:45–54. Supporting blobs directly fetched from upstream: FirstMinimum 701ad5475dc3fe1156447ce513009f9a57be6525:18–34,64–70; SpaceBasic 19d59578d74a8844eacf0394acde89645e53f836:51–68,81; SpaceDefs d1a1e309a47cc3184b7a8697544f5ac4b38c50bd:124–126,189–190,268–303; SpaceOperations 42d0ff55145da26c116891f9822c3a3dfddec57a:224–225; MinkowskiSecond cc0f8a639dfe23caf2ca91b348a09628e60f814e:18–20,65–77; CongruenceLevel 07e6502ac533d1868d68f817a00bdd2ac95f4616:61–64; RepresentationDefs 94fea15fbc65ed74c2a44e83dda2cd423d39fbea:169–174.

## Independent derivation and compact editor delta
Retain the original CM field, finite nonempty index, framed hermitian space, positive-first order, gap 1, weight cap B>=2, c>=1, antihermitian integral level sigma with 0<Im Phi_w(sigma)<=c, nonzero rapid automorphic F of that level, and IsAdelicHol. Set M=sup |F| (finite by boundedness, positive by nonzero F); choose z0 with |F(z0)|>M/2. Suppose |F(g)|>=|F(z0)| but firstMinimum(V.move g)<1/sqrt(Bc). The cutoff <=1 permits FirstMinimum's exact iff to choose nonzero y in the moved base lattice with length L<1/sqrt(Bc). Write X=xg, Y=X^-1 y, D=stdForm. The rational pairing y*Jy=Y*DY is integral at every finite place and has absolute value <=L²<1 at every infinite embedding; the original integral-house lemma forces zero. Each Y_w is nonzero by FirstMinimum's coordinate injectivity (not merely global nonzero). No rationality of X is presumed.

With N=YY*D, N²=0 and N*D=DN, so t=I-sigma N is unitary, inverse I+sigma N. The actual rational-coordinate test X t X^-1=I-sigma yy*J gives t in the moved Gamma and g t g^-1 in the original Gamma. At finite places D=I and both Y and its conjugate are integral in the full finite adeles, so t_f is integral and t_f-I lies in sigma O-hat entrywise, exactly principalLevel. For h in the archimedean group,
 F(g(t_inf h,1))=F(g t(h,1)(1,t_f^-1))=F(g t(h,1))=F(g(h,1)).
Only finite/archimedean factors commute; t_inf and h need not. No additional level or prime condition.

For z in upper half-plane let x_w(z)=I-Phi_w(sigma)(z-i)Y_wY_w*J_sign and a_w=Im Phi_w(sigma)||Y_w||². All a_w>0; sum a_w<=cL²<1/B<=1/2. Hence exact local K parameters eta=a_w, y_K=1+Im(z)a_w give 1-Re(Phi_w(sigma)(z-i))||Y_w||²=y_K-eta. This uses the original eta>0, eta<=1/2, y_K>1 at every w. Choose h_w,b_w supplied by K at each z; use one fixed extension phi from IsHolOfWeight at the same g, with default block parameter 1. No analytic or measurable factor choices: phi is analytic at the product x(z) by definition and x is affine. Set f(z)=phi(x(z)); nilpotence gives t_inf x(z)=x(z+1), and use the unchanged b and left-translated h in the same extension identity and the established period of F. Thus f(z+1)=f(z), f(i)=F(g). The common estimate is
    |f(z)| <= M exp(2B sum a_w) product_w (1+Im(z)a_w)^(-1/2) <= M exp(2).
For decay retain one infinite place w0: product <= (1+Im(z)a_w0)^(-1/2), uniformly in Re(z); the set of infinite places is nonempty for the CM field. Via q=exp(2 pi i z), period one and local logarithms give a well-defined holomorphic H on 0<|q|<1. Uniform decay yields removable zero with H(0)=0. Schwarz for H/(M exp(2)) gives |F(g)| <= M exp(2-2pi)<M/2, contradiction. The bounded closed disk formulation is valid by maximum modulus; no boundary extension at |q|=1 required. If one uses the native all-complex cuspFunction, extend by zero for Im z<=0; adding real 1 preserves that region. This does not assert global analyticity of that extension. Conclude the exact existing depth >=1/sqrt(Bc) for every g satisfying the SAME z0 threshold. At Separation:216–222 this gives hl(z,a) from the actual selected g and threshold a; no substitute witness, no weakened threshold, no extra level rescaling. Downstream quantitative separation remains assigned to positivity. Editor may replace the period/cusp paragraph once; retain local K, not duplicate it.

Adaptive frontier: reject selecting an archimedean unipotent alone (finite congruence and rationality missing); use integral isotropy to discharge both via the same N. After those checks, merge only the same g/frame/level context, recompute to the exact eta,y_K gate and fixed extension. Reject commuting h and t_inf, reject choosing analytic Borel factors, reject mere pointwise decay without Re-uniform control. With period and envelope, Schwarz closes the depth; no global graph retirement. No repeat of RUN155 signed Gram. Native rh_scan/prune/auto unavailable in this run; no new Lean replay or dispatch, no source compression. Direct jobs read for 46167991747,46232195227,46292558378,46437806433: all 12 pick/run/record completed success, historical only. Preserve accepted endpoint and original/reduced graphs. No general O(N) proof-search claim. A1–C3 remain OPEN; D/E conditional.

## Executed independent finite regression
Exact Gaussian integer matrices in dimension 4, complex vectors, antihermitian levels, and cross-multiplied K scalar gate. This differs from RUN164 real-vector and split-finite models; it is a regression only, not a check of the global CM field, holomorphic theorem or Lean. Actual output: {"models":74,"nilpotence":148,"unitarity":444,"period":4440,"scalar":4440,"controls":2}.
```js
function certificate(){
 const R=x=>[BigInt(x),0n], C=(x,y)=>[BigInt(x),BigInt(y)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],norm=a=>mul(a,cj(a))[0];
 const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j))), sum=a=>a.reduce(add,R(0)), mm=(A,B)=>mat(A.length,(i,j)=>sum(A[i].map((x,k)=>mul(x,B[k][j])))),star=A=>mat(A.length,(i,j)=>cj(A[j][i])),ma=(A,B)=>mat(A.length,(i,j)=>add(A[i][j],B[i][j])),sc=(a,A)=>mat(A.length,(i,j)=>mul(a,A[i][j])),meq=(A,B)=>A.every((row,i)=>row.every((x,j)=>eq(x,B[i][j]))),diag=d=>mat(d.length,(i,j)=>i===j?d[i]:R(0)),ck=(b,m)=>{if(!b)throw Error(m)};
 const S=[1n,1n,-1n,-1n],I=diag(S.map(()=>R(1))),J=diag(S.map(R)),O=sc(R(0),I);let stats={models:0,nilpotence:0,unitarity:0,period:0,scalar:0,controls:0};
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let d=-1;d<=1;d++){if(a===0&&b===0&&d===0)continue;
  let v=[C(a,b),C(d,0),C(b,-a),C(0,d)], N=mat(4,(i,j)=>mul(mul(v[i],cj(v[j])),R(S[j]))),L=v.reduce((s,x)=>s+norm(x),0n);
  ck(meq(mm(N,N),O)&&meq(mm(star(N),J),mm(J,N)),"rank one");stats.models++;stats.nilpotence+=2;
  for(let k=1;k<=3;k++){let u=C(0,k),t=ma(I,sc(neg(u),N)),ti=ma(I,sc(u,N));ck(meq(mm(mm(star(t),J),t),J)&&meq(mm(t,ti),I),"unitary and inverse");stats.unitarity+=2;
   for(let r=-2;r<=2;r++)for(let y=1;y<=4;y++){let z=C(r,y-1),z1=C(r+1,y-1),x=ma(I,sc(neg(mul(u,z)),N)),x1=ma(I,sc(neg(mul(u,z1)),N));ck(meq(mm(t,x),x1),"period");stats.period++;
    // v/q gives actual small length squared L/q²; common denominator q².
    let Q=4n*BigInt(k)*L+1n,A=BigInt(k)*L;ck(2n*A<Q&&Q-mul(u,z)[0]*L===Q+BigInt(y)*A-A,"K scalar with strict scale");stats.scalar++;
   }
  }
 }
 const v=[R(1),R(0),R(1),R(0)],N=mat(4,(i,j)=>mul(mul(v[i],cj(v[j])),R(S[j]))),t=ma(I,sc(C(0,-1),N)),h=diag([C(0,1),R(1),R(1),R(1)]);
 ck(!meq(mm(t,h),mm(h,t)),"cannot commute arch h");stats.controls++;
 const bad=ma(I,sc(R(-1),N));ck(!meq(mm(mm(star(bad),J),bad),J),"antihermitian scalar required");stats.controls++;
 return stats;
}
console.log(certificate());
```

## RESUME HERE
Manager/editor: accept the above once at NearMaximum:41–79 (period/depth only, no competing wrapper), preserve the exact selected g and threshold at Separation:216–222. Next acceleration action: read the next manager assignment; do not duplicate positivity's current downstream separation receiver. No verified source reduction or independent RH closure.
