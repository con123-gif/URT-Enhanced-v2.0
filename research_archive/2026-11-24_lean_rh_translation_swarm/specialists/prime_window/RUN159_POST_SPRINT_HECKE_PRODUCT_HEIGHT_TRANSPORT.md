# RUN159 — exact two-family Hecke product count and conductor transport
30 November 2026, after the 19:12 manager cycle. Source-matched human caller delta, finite model regressions executed; independent audit pending. No new Lean replay or source subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Actual interface and premises
Manager board 19:12 assigns prime_window HeckeValueHeight:223–237, not the previous depth interface or URT inverse-ratio witness or translator K. Read mission, spine, ledger, board, root AGENTS, five URT checkpoints. Pinned sources directly fetched:
- New/Rows/HeckeValueHeight.lean 154–155,223–237, blob f61d2e3c521863d4f814e3338e37c4e2c2fd1f84.
- New/Rows/Separation.lean 43–65, cbd60ebb20b771dc6107f3d54df0397ee7707e4d.
- New/Exchange/TriangleLevelExponent.lean 125–127,148–173, e1b3a17423c1f003c1d5311ef484638973750ac4.
- New/Selmer/FitTwists.lean 239–263, c62935a73ccbef6c7fc42f45c83f111e811a5825.
- New/Exchange/LValueRatio.lean 20–48, 6572e057107f38d8ca6a1e057b4b216b730a0bf4.
- New/Seesaw/IndexTypes.lean 186–203, 10e0416c5d653fedde38fcd6bf895a2127a3e1a0.
- New/Heights/Heights.lean 21–23,36–60, a18a99e1f76a6e963113cae8f906ddc99814f518.
- New/Rows/LiftVolumeHeight.lean 118–121, 87938141d4103b485fd5a7125721798f65f973f1 (exact downstream consumer).

Fix D, hf : D.IsFitFamily θ, j : D.LiftIndex throughout, m=D.m, k=D.k both even as native, X=D.x^999, c=6D.B₀−D.dirCost. Retain the rank-one guard at lines 226–227 (HasLiftRank, m<z≤r, j and tame part ω^j, both inequalities on c-weight; original simp/grind proof using linePair, heckeCount and le_m), and ramified guard at 229–230 (p.ψ(w)≠1 iff chosen, original omega_zpow_ne_one using signed nonzero j or equivalent native exponent). No claim of newly discharging those guards or deriving heightLe_inv_ratio: use exactly those existing suppliers. The two product families are of inverse ratios, NOT ordinary ratios.

## Manuscript-ready substitution at heightLe_inv_heckeValueProd_div
Let h=7(m/2), z_0=h+k/2, z_+=m, z_-=m/2, and signs s_0=s_+=1,s_-=-1. Here 0 denotes none, not the unit zero. The Option ℤˣ tags are distinct. Put p_i=linePair j i, R_{i,u}(ι)=(p_i.lowerPoint u).ratio((θ ι).powTwist j,s_i). For 1≤u≤z_i, lowerPoint has point u exactly by clamp. Partition the full tagged index set F=⋃_i {(i,u):1≤u≤z_i} into A={(0,u):h<u≤z_0} and B={(0,u):1≤u≤h} ∪ {(+,u):1≤u≤m} ∪ {(-,u):1≤u≤m/2}. Disjointness uses the tags, not the integer u alone. The exact cardinalities are |A|=k/2, |B|=h+m+m/2=5m. Use heightLe_inv_ratio on A and hf.height_le on B with their native guards. HeightLe.prod, mul, pow give for T=(∏_A R^{-1} ∏_B R^{-1})²:
    HeightLe(2[(k/2)c+5m X], T) = HeightLe(k c+10m X, T)
as an equality of bound parameters (no sign condition on c).

Let L(ι)=(θ ι).levelNorm. The tame power retains exactly Q (LValueRatio 20–40); IndexTypes 195 defines levelNorm as the product of Q's norms, so ((θ ι).powTwist j).levelNorm=L(ι), not L(ι)^j. hf.coprime gives l∤L(ι), hence |ι(L(ι))|_l=1. At trivial twist Q=∅ and the character is 1; let C_i=lValueProd(chosen,ν_i^{-1},z_i). Pair.lValueProd_eq at each tag yields Γ(ϑ)=∏_i [L^{z_i²} C_i ∏_{u=1}^{z_i} R_{i,u}²], Γ(1)=∏_i C_i, where ϑ=(θ ι).powTwist j and Γ=heckeValueProd j. For Y=(Γ(ϑ)/Γ(1))^{-1}≠0, both Γ(ϑ) and Γ(1) are nonzero in the native field division convention. Cancel the identical untwisted product, join the disjoint intervals, then invert:
    Y = L(ι)^{-E} T(ι),   E=Σ_i z_i²=(h+k/2)²+m²+(m/2)².
This is the exact integer witness −Σ_i z_i² in lines 232–237; the sum of squares is not the square of the sum, and is not the number of factors. The transport lemma IsFitFamily.heightLe_of_eq_zpow_mul only requires the identity when Y≠0; if Y=0 its local norm bound is automatic. Since L is an l-adic unit, the same common global multiplier and archimedean budget in HeightLe work, and the local norm bound is unchanged. Thus HeightLe(10m X+k(6B₀−dirCost),Y) exactly at the original receiver. The same hf and j are used by LiftVolumeHeight:118–121. Do not erase either quantitative factor family; the rank-one inverse-ratio witness and denominator estimate remain separate live work.

## Adaptive local decisions
Start from three routes: expanding every L-value, bounding the conductor factor independently, or exact tagged product partition. Partition closes the count and leaves only the conductor transfer. Recompute: merge the same untwisted product before inversion; reject a separate global conductor bound because the modulus varies with ι and the fit condition already makes it a unit locally. Reject using L^j (same Q), positive exponent, linear exponent, collapsing tags and unsigned ramified ratios. No graph rescan, no retirement, no new helper or overlay. This is local algebraic consolidation of existing mathematics, not an independent new theorem or proof of O(N) general discovery. The original native endpoint 46167991747 job list directly checked 3/3 completed success; historical verification only. No new CI, native scanner/pruner or kernel replay performed here.

## Executed finite-model regressions
Exact JS arithmetic in this run, F_101 model for product identities, not evidence for analytic height estimates. Results: 1200 tagged partitions; 1800 exact even count/cost checks (including negative c); 900 odd-parity count failures; 3528 nonzero transport identities; 3300 failures of positive exponent; 3312 failures of negative linear exponent; 588 zero-target cases (transport witness not required). Reproduce with Node:
```js
let count=0,partition=0,odd=0,transport=0,wrongSign=0,wrongLinear=0,zero=0;
const assert=(x)=>{if(!x)throw Error("check failed")};
const p=101n,mod=x=>(x%p+p)%p;
function pow(a,n){if(n<0n)return pow(pow(a,p-2n),-n);let x=1n;for(a=mod(a);n;n>>=1n,a=mod(a*a))if(n&1n)x=mod(x*a);return x}
const inv=a=>a===0n?0n:pow(a,-1n);
for(let m=1;m<=30;m++)for(let k=1;k<=40;k++){
 let h=7*Math.floor(m/2),z=[h+Math.floor(k/2),m,Math.floor(m/2)],A=[],B=[],F=[];
 for(let s=0;s<3;s++)for(let t=1;t<=z[s];t++){let q=s+":"+t;F.push(q);(s===0&&t>h?A:B).push(q)}
 assert(new Set([...A,...B]).size===F.length&&F.every(q=>A.includes(q)||B.includes(q)));partition++;
 if(m%2===0&&k%2===0){assert(A.length===k/2&&B.length===5*m);for(let c of [-9,0,11])for(let d of [0,3]){assert(2*(A.length*c+B.length*d)===k*c+10*m*d);count++}}
 else if(2*A.length!==k||2*B.length!==10*m)odd++
}
for(let m=2;m<=12;m+=2)for(let k=2;k<=14;k+=2)for(let L=2;L<=15;L++)for(let t=1;t<=7;t++){
 let h=7*m/2,z=[h+k/2,m,m/2],a=1n,b=1n,base=1n,tw=1n;
 for(let s=0;s<3;s++){
  let r=1n;for(let u=1;u<=z[s];u++){let v=BigInt(1+(m*7+k*11+L*13+t*17+s*19+u*23)%100);r=mod(r*v);if(s===0&&u>h)a=mod(a*inv(v));else b=mod(b*inv(v))}
  let c=BigInt(1+(s*11+t*5)%100);if(t===7&&s===1)c=0n;base=mod(base*c);tw=mod(tw*c*pow(BigInt(L),BigInt(z[s]**2))*r*r)
 }
 let Y=inv(mod(tw*inv(base))),E=BigInt(z.reduce((v,w)=>v+w*w,0));
 if(Y===0n){zero++;continue}
 let product=mod((a*b)**2n);assert(Y===mod(pow(BigInt(L),-E)*product));transport++;
 if(Y!==mod(pow(BigInt(L),E)*product))wrongSign++;
 if(Y!==mod(pow(BigInt(L),-BigInt(z.reduce((v,w)=>v+w,0)))*product))wrongLinear++;
}
console.log({count,partition,odd,transport,wrongSign,wrongLinear,zero});
```

## RESUME HERE
Manager/editor/audit: independently check exact signed tagged partition and same-Q transport, then substitute at actual HeckeValueHeight:223–237 only if net prose reduction and all guards retained. Next prime-window step: trace the rank-one guard at 226–227 to its precise scale/weight premises (unless manager reassigns). Do not self-audit two-frame RUN158; Theta lifts owns it. Keep the original native baseline and all graph dependencies. A1–C3 OPEN, D/E conditional, ten-page proof and verified net Lean subtraction not achieved.
