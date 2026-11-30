# RUN153 independent Hecke image / index audit — acceleration lane
30 November 2026, post-sprint. Manager board 817689d830e10917e9995944b3430552f0201f8f, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, current spine eef6da5b2e131015b399082e7e271615cceda170. Both dated mission revisions and five checkpoints read. Audit prime RUN153 at dc8e250e15d6ceaf274fa7f05a9528d0b52eddb5, not a repeat of RUN152 h/hn. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source pin 72fead102f663d5c7a407964a13dc0cf9d977207. Exact source blobs and anchors: [["New/TwistedHecke/ElementaryDivisors.lean","1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307",["∀ γ α β, b β * T.letterRep n (transposeGL γ) β α = b α * T.letterRep n γ α β","T.exists_depth_factorization c ha.le hm _ _","T.exists_depth_factorization c ha.le hm (.map","Q'ᵀ * blockDiagonal (u · |>.1) ⊗ₖ diagonal b","(IndexDvd.of_det_dvd (d'.det_transpose ▸ h₁) le_sup_left).comp le_top","(key.comp le_top (.of_det_dvd h₀ le_sup_left))","this.map (f ∘ₗ ε) (by simp)","⟨ε ((b ·.2) * F), ?_⟩","simp [hY]; erw [hj, j']","clear * - hρ; grind","(T.p : O) ^ T.depth k n r","((k + k ^ 2) * (T.o₀ * N) * N)","d.det ∣ T.w ^ ∑ τ ∈ range x","card E + l ≤"]],["New/Core/ModuleIndex.lean","214cc116f97852925f444db42bfa36cf563af508",["M' ≤ M.map f ⊔ N' → N.map f ≤ N'","N.map f ⊔ a • M","M.map y ≤ M ∧ ∃ l : ℕ","A.det ∣ z"]],["New/TwistedHecke/Counting.lean","42f70c497698b45ac20533664cb50929222151b9",["(1 + κ) * Fintype.card (Monomials (Fin k) n) ^ N","(1 + z) * Fintype.card (Monomials (Fin k) n) ^ N","6 * (2 * ((k + k ^ 2) * (d * N) * N) + 2 :) + 2"]]]. 21 source anchors and three exact blob comparisons passed.

## Verdict: scoped acceptance at ElementaryDivisors 247–261, under original suppliers

Use the original two depth factorizations Qd=K, Q'd'=K', with distinct source/destination maps and original surjectivity. Write B=ZMod N → Monomials(Fin k)n, W=diag(w^depth), P=W²=diag(p^depth), D=diag(b). The original hρ states b_j ρ(g^T)_{ji}=b_i ρ(g)_{ij}; hence Dρ(g^T)=ρ(g)^T D. The β in the actual of_pairing call is Q'^T(U⊗D), with U blockDiagonal of u (not u inverse); the other inverse block is in M, not β. Thus d'^T βQd=K'^T(U⊗D)K. For fixed edge (c,β), source s and H indices h,j, the monomial coefficient is u_e[h,j] times [ρ(β.out^-1)^T W D W ρ(g_e^T)]_{αδ}. The diagonal factors commute, and hρ moves D across only ρ(g_e^T); this gives u_e[h,j] [ρ(g_e) P ρ(β.out^-1)]_{δα} b_δ. No commutation of P with ρ is asserted. Summing over edges gives exactly the native hY operator A applied to input weighted by D. Under the actual linear equivalence ε, the witness in line 257 is ε((b ·.2)*F), i.e. D on the input in reshuffled coordinates, not D on output. Hence (f∘ε)(d'^T βQd F)=Y(f(ε((b ·.2)*F))). Image inclusion suffices; equality is not implied, no invertibility of D or f assumed.

IndexDvd.map first premise follows from range(f∘ε)=range f by surjectivity of ε; second follows from the proved image inclusion into Y(range f) and linearity on p^m top. The preservation range f.map Y≤range f is independently supplied by hY. No surjectivity of f onto M needed.

For the exponent, put E=|X||H||B|=|X||I|, t=parahoric index, S=sum over τ<x of residue dim deepForms, V=residue dim excessCond. Both determinant exponents are D0=|X||H|S: the domain of both depth maps is H×X×B; only the outer frame differs. Their determinants divide w^D0, transpose does not alter the first determinant. L=(k+k²)(o₀ N)N with o₀ N here multiplication (o₀*N), c=2L+2, pairing a=w^(2L)=p^L. The actual key gives E+l≤|X||H|tV and index a^E p^(ml) at the SAME p^m. Apply IndexDvd.of_det_dvd twice and IndexDvd.comp twice in native order d'^T, βQ, d. Each map preserves top, no inversion. Multiply BOTH factors before using w²=p:
    w^D0 p^(LE) p^(ml) w^D0 = p^(D0+LE+ml).
Counting gives tV≤(1+κ)|B| and S≤(1+z)|B|, so l≤κE and D0≤(1+z)E. With m≥0, E≥0 and L+1=c/2≤y from HeckeSizes (indeed 6c+2≤y),
    D0+LE+ml ≤ (z+κm+L+1)E ≤ (z+κm+y)E.
The integer exponent remains D0+LE+ml; real bounds do not require rounding, division by E, or m>0. Pairing h,hn and all HeckeSizes/characteristic-zero valuation-domain, nonunit p, w²=p, exact same-frame assumptions remain. No new native theorem or changed premises.

## Adaptive audit
First choose hρ (one unresolved matrix transport), reject output weighting and P commutation; once resolved, propagate same ε to both map premises, retaining hY for preservation. Merge the two determinant exponent contexts only after confirming same x, H×X domain and residue field; reject separate half-exponent rounding. Remaining resistance is in original projector/depth/counting suppliers, not this local assembly. No new alternate body, no actual graph cut, no scanner/pruner or Lean execution. Independent symbolic audit accepted under those premises; ready for editor intake once, not a claim that deep A1 is closed.

Independent exact finite certificate, executed in JS: {"entry":24720,"block":6400,"zero":692,"badOrder":882,"badCommute":297,"powers":12672,"scales":25600}. Scalar/block tests include Z/4,Z/6,Z/8 (zero divisors) and solve the entry relation exhaustively/directly, unlike peer factorized construction. Wrong-order and wrong-P controls count failed coefficient equalities; these are algebraic diagnostics, not counterexamples satisfying all Hecke conditions. Exact BigInt paired determinant factors and scaled integer bounds include E=0,m=0. Reproduce with Node.js, no dependencies (finite arithmetic only):
```js
function regression(){
  const require=(x,m)=>{if(!x)throw Error(m)};
  let entry=0,block=0,zero=0,badOrder=0,badCommute=0,powers=0,scales=0;
  // All scalar solutions of the actual intertwiner over small rings, including zero divisors.
  for(const q of [2,4,6,8]){
    const mod=x=>((x%q)+q)%q;
    for(let bi=0;bi<q;bi++)for(let bj=0;bj<q;bj++)for(let g=0;g<q;g++)for(let t=0;t<q;t++){
      if(mod(bj*t)!==mod(bi*g))continue;
      for(let w=0;w<q;w++)for(let d=0;d<3;d++){
        const W=w**d;
        require(mod(W*bj*W*t)===mod((w*w)**d*g*bi),"scalar intertwiner");entry++;
      }
    }
    // Construct legal entries by solving the scalar relation directly, not the peer's factorized construction.
    let seed=7193+q; const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>12)%n};
    for(let trial=0;trial<400;trial++){
      const b=[rand(q),rand(q)], w=rand(q), ds=[rand(3),rand(3)];
      if(b.includes(0))zero++;
      const G=[[0,0],[0,0]],T=[[0,0],[0,0]],S=[[rand(q),rand(q)],[rand(q),rand(q)]];
      for(let i=0;i<2;i++)for(let j=0;j<2;j++){
        const a=[];for(let g=0;g<q;g++)for(let t=0;t<q;t++)if(mod(b[j]*t)===mod(b[i]*g))a.push([g,t]);
        [G[i][j],T[j][i]]=a[rand(a.length)];
      }
      for(let a=0;a<2;a++)for(let d=0;d<2;d++){
        let lhs=0,rhs=0,wrong=0,wrongP=0;
        for(let j=0;j<2;j++){
          lhs+=S[j][a]*w**ds[j]*b[j]*w**ds[j]*T[j][d];
          rhs+=G[d][j]*(w*w)**ds[j]*S[j][a]*b[d];
          wrong+=G[d][j]*(w*w)**ds[j]*S[j][a]*b[a];
          wrongP+=(w*w)**ds[d]*G[d][j]*S[j][a]*b[d];
        }
        require(mod(lhs)===mod(rhs),"block");block++;
        if(mod(lhs)!==mod(wrong))badOrder++;
        if(mod(lhs)!==mod(wrongP))badCommute++;
      }
    }
  }
  // Exact two determinant factors, incl. odd D, no separate rounding.
  for(let w=2n;w<=4n;w++)for(let D=0n;D<=10n;D++)for(let E=0n;E<=5n;E++)for(let L=0n;L<=3n;L++)for(let m=0n;m<=3n;m++)for(let l=0n;l<=3n;l++){
    const p=w*w;require(w**D * p**(L*E) * p**(m*l) * w**D===p**(D+L*E+m*l),"power");powers++;
  }
  for(let E=0;E<=15;E++)for(let kn=0;kn<=7;kn++)for(let zn=0;zn<=7;zn++)for(let m=0;m<=4;m++)for(let L=0;L<=4;L++){
    const l=Math.floor(kn*E/7),D=Math.floor((7+zn)*E/7),y=L+1;
    require(7*(D+L*E+m*l)<=(zn+kn*m+7*y)*E,"scale");scales++;
  }
  require(badOrder>0&&badCommute>0&&zero>0,"negative coverage");
  return {entry,block,zero,badOrder,badCommute,powers,scales};
}
console.log(regression());
```

Historical job list directly fetched for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: nine completed/success; no new native replay. No accepted net subtraction. Original literal Main export remains manager/integration-owned. Human A1–C3 OPEN, D/E conditional, ten-page independent proof OPEN.

RESUME HERE: editor integrate this scoped RUN153 image/index junction once with already accepted RUN152 pairing and depth paragraphs; retain the deeper projector/counting and frame suppliers. Acceleration next read manager board for a new distinct audit; prime lane owns upstream TwistedHeckeType projector trace. No duplicate dispatch or repeated local h/hn/image regression. HANDOFF manager/editor.
