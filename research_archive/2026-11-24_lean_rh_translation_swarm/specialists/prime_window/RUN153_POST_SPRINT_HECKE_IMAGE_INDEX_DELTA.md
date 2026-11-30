# RUN153 — actual Hecke image and index junction
30 November 2026. Source-matched human derivation conditional on the original deep suppliers; not native replacement or an independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 42380ca8f0a600ee380a038363819fefc16078f7, ledger 9d03274548a052e1fb219ffef968a0830d88dbc5, spine 52f97ca182b9a78a03852ad63f8ab0cffe5c88fa. Read both specified immutable mission revisions and five lightning checkpoints. The manager assigned the pairing premises; RUN152 cf88c27cf4c4e4efe4be42c3fd9dbda74bd4c634 already addresses precisely those, awaiting independent audit. Do not repeat: advance to their actual downstream caller 247–261.

## Exact image, not a second projector
Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207 grh-compact/src/New/TwistedHecke/ElementaryDivisors.lean 217–261 (blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307), especially 247–261; New/Core/ModuleIndex.lean blob 214cc116f97852925f444db42bfa36cf563af508 (IndexDvd.comp, .map, .of_det_dvd, HasType); New/TwistedHecke/Counting.lean blob 42f70c497698b45ac20533664cb50929222151b9 (index_mul_finrank_excessCond_le, sum_finrank_deepForms_le); TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144. Retain all original HasType hypotheses, all finite sets and original J, HeckeSizes, characteristic-zero valuation domain O, nonunit p, w²=p, the original two surjective depth frames, and both projector pairing conditions from RUN152.

Write monomial-letter index set B, D_b=diag(b), D_w=diag(w^depth), D_p=D_w². Reindex by the exact equivalence ε of line 247, identifying I with B×H via J. Outer frame e=(c,beta) has source src(e) and destination c, with beta a parahoric coset. Use U=blockDiagonal(u_e), not its inverse. Define A=the unscaled Hecke operator inside hY, acting on X→I→O. From hj and j' the two depth maps K=Qd and K'=Q'd' send input F respectively to D_w ρ(g_e^T) F_src(e) and D_w ρ(beta.out^-1) F_c, separately for each H-coordinate. The transpose in the first map is forced by hs; the second is not transposed before forming K'^T. This distinction is essential.

Since β=Q'^T(U⊗D_b), the entire composite is
    d'^T β Q d = K'^T (U⊗D_b) K.
For output (c,α,h) and input (s,δ,j) its coefficient is the sum over e with destination c and source s of
    u_e[h,j] [ρ(beta.out^-1)^T D_w D_b D_w ρ(g_e^T)]_{αδ}.
Use diagonal commutation and the actual hρ (D_b ρ(g_e^T)=ρ(g_e)^T D_b). The bracket is exactly
    [ρ(beta.out^-1)^T D_p ρ(g_e)^T D_b]_{αδ}
    = [ρ(g_e) D_p ρ(beta.out^-1)]_{δα} b_δ.
Consequently ε(d'^T β Q d)ε^-1=A D_b, where D_b on X→I→O multiplies the input by b_(J i).1 (the .2 in line 257 is the monomial coordinate in the reshuffled domain). In particular for every F, (f∘ε)(d'^T β Q d F)=Y(f(D_b ε F)). Thus the composite image lies in Y(im f). No inverse of b, Z, w, f, or d/d' used. This is an inclusion, not equality with Y(im f); b may be zero/nonunit. The p^m multiples map into p^m im f by O-linearity; f∘ε has image exactly im f. Therefore both premises of IndexDvd.map at 250 and 256–261 hold, and hY separately shows preservation of im f. Keep original hρ; it is unnecessary at RUN152's pairing premises but essential here.

## Exponent accounting at the same interface
Let E=|X||H||B|=|X||I|, t=number of parahoric cosets, V=dim excessCond in residue field, S=sum_{τ<x} dim deepForms in residue field. The paired dimensions are over the SAME residue field. Set D=|X||H| S and L=(k+k²)(o₀N)N, a=p^L, c=2L+2 as in RUN152. Both determinant bounds h₀,h₁ divide w^D (the second transpose leaves determinant unchanged). The generic of_pairing, with both actual premises, supplies l≥0 with E+l≤|X||H| t V and index a^E p^{ml} for im(βQ)+p^m top. Apply IndexDvd.of_det_dvd to d'^T and d; apply IndexDvd.comp twice, in order d'^T, βQ, d. Its hypotheses that each map preserves top are automatic for these integral matrices; the same p^m is used all three times. The resulting divisor is w^D a^E p^{ml} w^D = p^(D+LE+ml), exactly by w²=p. No rounding each w-exponent separately. By Counting, tV≤(1+κ)|B| and S≤(1+z)|B|, hence l≤κE and D≤(1+z)E. Thus
    D+LE+ml ≤ (z+κm+(L+1))E ≤ (z+κm+y)E,
using c/2=L+1≤y from original HeckeSizes. No division by E (empty sets allowed), no m>0 requirement, and no new assumptions. This is the original HasType conclusion at im f, under precisely the original hypotheses. In particular the only local work added here is the actual image+count junction; no new source cut.

## Adaptive route and evidence
First trace the image from both depth suppliers; reject commuting D_p with ρ or moving D_b to output, and reject inversion of D_b. After hρ moves D_b to the input, the image inclusion resolves without solving any linear system. Recompute frontier: two determinant powers use the same D and combine before converting w²=p; reject rounding each half separately. Merge at the single IndexDvd.comp chain, then push forward by the same f∘ε. The algebraic seam is ready for independent audit, not acceptance of all deep suppliers. Pending independent review of RUN152 and depth factorization, and the deeper projector/counting premises retain OPEN status in the human reconstruction. No edits to live spine, ledger, native baseline or protected workflows.

Executed exact BigInt finite matrix model and integer-scaled scalar guard regression below: {"images":600,"intertwining":3600,"zeroWeights":287,"wrongOrder":583,"scalar":91476}. The matrix model uses arbitrary integral S,U and pairs G,Gt satisfying hρ by construction, so it checks the algebraic junction in a broader algebraic setting but not all original Hecke hypotheses or general Lean validity. Wrong-order cases count trials where applying D_b on the output differs. Scalar check uses extremal integer l,D under the rational bounds and includes E=0,m=0; proof above is general. Direct current workflow job lists for 46167991747,46232195227,46292558378: nine completed/success; historical baseline, no fresh native replay. No scanner/pruner execution or actual source subtraction; no general O(N) proof-discovery claim. Human A1–C3 OPEN, D/E conditional. Reproducible test (Node.js, no dependencies):
```js
function regression(){
  let seed=123456789;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
  const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
  const tr=A=>mat(A[0].length,A.length,(i,j)=>A[j][i]);
  const mm=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,a,k)=>s+a*B[k][j],0n));
  const mv=(A,v)=>mm(A,v.map(x=>[x])).map(x=>x[0]);
  const eq=(A,B)=>A.every((x,i)=>x===B[i]);
  const flatEq=(A,B)=>eq(A.flat(),B.flat());
  const random=()=>BigInt(rnd(9)-4);
  let images=0,intertwining=0,zeroWeights=0,wrongOrder=0,scalar=0;
  for(let t=0;t<600;t++){
    const X=2,H=2,C=3,B=3,E=X*H*C,F=X*B*H*C;
    const w=BigInt(2+rnd(3)),p=w*w;
    const b=Array.from({length:C},()=>BigInt(rnd(5)));
    if(b.includes(0n))zeroWeights++;
    const depth=Array.from({length:C},()=>rnd(4));
    const D=mat(C,C,(i,j)=>i===j?b[i]:0n);
    const edges=Array.from({length:X*B},(_,e)=>{
      const K=mat(C,C,random),S=mat(C,C,random),U=mat(H,H,random);
      const G=mm(tr(K),D),Gt=mm(K,D);
      if(!flatEq(mm(D,Gt),mm(tr(G),D)))throw Error("intertwining");
      intertwining++;
      return {src:rnd(X),dst:Math.floor(e/B),S,U,G,Gt};
    });
    const idx=(x,h,a)=>(x*H+h)*C+a;
    const outer=i=>[Math.floor(i/(H*C)),Math.floor(i/C)%H,i%C];
    const J=mat(F,E,(i,j)=>{const [e,h,a]=outer(i),[x,k,d]=outer(j);return edges[e].src===x&&h===k?w**BigInt(depth[a])*edges[e].Gt[a][d]:0n});
    const Jp=mat(F,E,(i,j)=>{const [e,h,a]=outer(i),[x,k,d]=outer(j);return edges[e].dst===x&&h===k?w**BigInt(depth[a])*edges[e].S[a][d]:0n});
    const W=mat(F,F,(i,j)=>{const [e,h,a]=outer(i),[f,k,d]=outer(j);return e===f&&a===d?edges[e].U[h][k]*b[a]:0n});
    const v=Array.from({length:E},random);
    const got=mv(tr(Jp),mv(W,mv(J,v)));
    const want=Array(E).fill(0n),wrong=Array(E).fill(0n);
    for(const e of edges){
      const dp=mat(C,C,(i,j)=>i===j?p**BigInt(depth[i]):0n);
      const kernel=mm(mm(e.G,dp),e.S);
      for(let h=0;h<H;h++)for(let k=0;k<H;k++)for(let a=0;a<C;a++)for(let d=0;d<C;d++){
        const term=e.U[h][k]*kernel[d][a]*v[idx(e.src,k,d)];
        want[idx(e.dst,h,a)]+=term*b[d];
        wrong[idx(e.dst,h,a)]+=term*b[a];
      }
    }
    if(!eq(got,want))throw Error("image");images++;
    if(!eq(got,wrong))wrongOrder++;
  }
  // scaled rational guard (κ=kn/10, z=zn/10), no division by E.
  for(let E=0;E<=20;E++)for(let kn=0;kn<=10;kn++)for(let zn=0;zn<=10;zn++)
    for(let m=0;m<=5;m++)for(let L=0;L<=5;L++){
      const l=Math.floor(kn*E/10),D=Math.floor((10+zn)*E/10),y=L+1;
      if(10*(L*E+m*l+D)>(zn+kn*m+10*y)*E)throw Error("scalar");
      scalar++;
    }
  return {images,intertwining,zeroWeights,wrongOrder,scalar};
}
console.log(regression());
```

RESUME HERE: independently audit RUN152 and this exact image/index junction together against ElementaryDivisors.lean 236–261; if accepted, hand one integrated paragraph to editor, then locate the first still-unpaid supplier at New/Columns/TwistedHeckeType.lean, not another Smith/projector variant. HANDOFF manager/editor/formal audit; no duplicate build.
