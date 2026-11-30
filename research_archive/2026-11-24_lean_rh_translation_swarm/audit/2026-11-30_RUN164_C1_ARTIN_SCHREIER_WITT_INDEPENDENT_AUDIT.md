# RUN164 — independent integral Artin–Schreier–Witt audit, 30 November 2026

AGREE with scoped RUN156 cd67db8fce2f25d827b3a9d1954565bc6919a330. PARTIAL for independent RH assembly. Standard mathematics, credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No native replacement.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board ffea57cb3fd4e7c57dc8b74a638b1309ce932972 (19:12 cycle, exact audit assignment), ledger 79fd6795ac86994ef78b997c8a1b5592b70dce2a, spine ea74f88d946eeb36a3fa63c8ea34eeeb6fa5b19e, AGENTS, swarm protocol and five linked URT checkpoints fetched. Preserve 921702303dfbfd75110c3411c1b6c263907b4feb denominator audit. No repeat of that derivation.

## Exact source and caller
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Independently read:
- Lib/PadicHodge/PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797: 21–42, 61, 209–210. p_dvd_iff, exists_map_sub_mul_map_eq, artin_schreier_witt, frobEnd_eq_frobenius, exists_frobEnd_sub_xi_pow_mul_eq.
- Lib/PadicHodge/PeriodRings/Ainf.lean d8c081552c611132f69033129f9a37dbd167484a: 26–32, 98–115, actual PreTilt perfect domain and OFlat.isAIC.
- Lib/PadicHodge/PeriodRings/CpIntegers.lean 5bdf800142b60f2e172f68769707df7dd3bae965: 65–79, 141, actual OC and IsAIC OC.
- Lib/General/Algebra/SuccessiveApprox.lean 1bcb1c8715abfd85113cc5a689fa53efeb9398ac: shiftDiff injectivity/surjectivity and mem_range_of_approx.
- Lib/PadicHodge/PeriodRings/BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5: 209–222, actual line 216 e.exists_frobEnd_sub_xi_pow_mul_eq m.

## Manuscript-ready delta, at existing C1 fundamental sequence supplier

Let A=O_C/p, R=lim_Frob A, S=W_p(R). Retain O_C a valuation ring with algebraically closed fraction field, quotient Frobenius onto, R perfect, Witt p-completeness and separation, constantCoeff kernel pS. Every monic polynomial splits in A by monic lifting and integrality of its roots over the integrally closed O_C; divisibility is total even though A may be nonreduced. For the degree-p polynomial F(T)=T^p-s_0 T-e_0 over R, choose roots r_j of its coordinate polynomials F_j inductively. Given r_j choose w^p=r_j and take r_(j+1) among the p roots of F_(j+1) so each w-u divides w-r_(j+1). Then F_(j+1)(w)^p=0 and F_(j+1)(w)|(w-r_(j+1))^p, hence (r_(j+1)^p-r_j)^p=0. Thus b_j=r_(j+1)^p satisfies b_(j+1)^p=b_j and F_j(b_j)=0; b is a root in R. For L_s(c)=phi(c)-sc, start c_0=0 and whenever a-L_s(c_j)=p^j e_j choose z_j^p-s_0 z_j=(e_j)_0. Put c_(j+1)=c_j+p^j[z_j]; the residual is exactly p^j(e_j-L_s([z_j])) in p^(j+1)S. L_s commutes with multiplication by p, so is continuous for the p-adic filtration. Completeness and separation give a=L_s(lim c_j). Apply s=xi^m, a=e in BdR line 216, including m=0 and p=2; retain the separate Amax contraction, faithful localization and all denominator hypotheses. No division by p in S or unit assumption on s_0.

## Independent checks and adaptive decision
Direct route: general AIC proof is valid, but at this caller degree exactly p means the single adjacent stabilized coordinate suffices; retain broader native theorem unmodified. Raw choices of roots need not commute with Frobenius; raising once repairs them. Derivative inversion rejected (s_0 may be nonunit), geometric inversion rejected (m=0, s=1), and ordinary reduction on a perfect finite field insufficient. After residue solvability, recompute remaining obligation as additive p-filtration lifting, merging all exponents at identical context; continuity follows from additivity and phi(p)=p rather than assumed Frobenius action on BdR. No full graph scan, no O(N) general discovery claim.

Independent certificate below actually executed in JS. Exact truncated polynomial rings F_p[t]/t^(p²+1) test nearest-factor and coordinate compatibility; explicit raw-choice negative controls use F_j=T^p and r_0=t^(p²), w=t^p, r_1=r_2=0. Exact unramified quadratic rings mod p^5 with nonidentity Frobenius (conjugation; polynomials X²+X+1, X²+1, X²-2 for p=2,3,5) check Teich lifts and residual steps, including s=1. Finite residue fields are not AIC: obstructed cases deliberately retained, not failures of the theorem. Models do not prove the infinite tilt theorem or native Lean. wrongSign/wrongScale count erroneous recurrence controls; sign can coincide at p=2. rawBad counts spontaneous raw mismatches in generated split triples, not required to be nonzero. Independent explicit rawCounter supplies the missing control.

Actual output: {"nearest":18000,"stable":9000,"rawBad":0,"rawCounter":3,"digits":20723,"teich":38,"phiChecks":4800,"completed":4117,"obstructed":683,"zeroTwist":6000,"wrongSign":12840,"wrongScale":17615}

```js
function certificate(){
let seed=0x164c1; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};const eq=(a,b)=>a.every((v,i)=>v===b[i]);const mod=(x,m)=>(x%m+m)%m;
let nearest=0,stable=0,rawBad=0,rawCounter=0,digits=0,teich=0,phiChecks=0,completed=0,obstructed=0,zeroTwist=0,wrongSign=0,wrongScale=0;
for(const p of [2,3,5]){
 const L=p*p+1, Z=Array(L).fill(0), U=Z.map((_,i)=>i===0?1:0);
 const sub=(a,b)=>a.map((v,i)=>mod(v-b[i],p));
 const mul=(a,b)=>a.map((_,i)=>mod(a.slice(0,i+1).reduce((s,v,j)=>s+v*b[i-j],0),p));
 const pow=(a,n)=>{let r=U;while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2)}return r};
 const val=a=>{let i=a.findIndex(x=>x!==0);return i<0?L:i};
 const rand=()=>Z.map(()=>rnd(p));
 for(let t=0;t<3000;t++){
   const top=Array.from({length:p},rand), mid=top.map(a=>pow(a,p)), bot=mid.map(a=>pow(a,p));
   let r0=bot[rnd(p)];
   let lift=mid.find(a=>eq(pow(a,p),r0));
   const perturb=a=>a.map((v,i)=>i>=Math.ceil(L/p)?mod(v+rnd(p),p):v);
   const choose=(roots,w,r)=>{const ds=roots.map(a=>sub(w,a));let i=ds.reduce((k,a,i)=>val(a)>val(ds[k])?i:k,0);const F=ds.reduce(mul,U);if(!eq(pow(F,p),Z)||!eq(pow(sub(pow(roots[i],p),r),p),Z)||val(pow(ds[i],p))<val(F))throw Error("nearest");nearest++;if(!eq(pow(roots[i],p),r))rawBad++;return roots[i]};
   const r1=choose(mid,perturb(lift),r0);
   const r2=choose(top,perturb(top.find(a=>eq(pow(a,p),r1))),r1);
   const b0=pow(r1,p),b1=pow(r2,p);
   if(!eq(pow(b1,p),b0)||!bot.some(a=>eq(a,b0))||!mid.some(a=>eq(a,b1)))throw Error("stable");
   stable++;
 }
 // F_j=T^p; r0=t^(p²), w=t^p, r1=r2=0. Raw roots need not be compatible.
 const r0=Z.map((_,i)=>i===p*p?1:0),w=Z.map((_,i)=>i===p?1:0);
 if(!eq(pow(w,p),r0)||!eq(pow(r0,p),Z)||eq(r0,Z)||!eq(pow(sub(Z,r0),p),Z))throw Error("raw negative");
 rawCounter++;
 const Q=p**5, B=p===2?1:0,C=p===2||p===3?1:-2;
 const add=(a,b)=>a.map((v,i)=>mod(v+b[i],Q)), minus=(a,b)=>a.map((v,i)=>mod(v-b[i],Q));
 const scale=(a,k)=>a.map(v=>mod(v*k,Q));
 const times=(a,b)=>[mod(a[0]*b[0]-C*a[1]*b[1],Q),mod(a[0]*b[1]+a[1]*b[0]-B*a[1]*b[1],Q)];
 const phi=a=>[mod(a[0]-B*a[1],Q),mod(-a[1],Q)];
 const power=(a,n)=>{let r=[1,0];while(n){if(n%2)r=times(r,a);a=times(a,a);n=Math.floor(n/2)}return r};
 const red=a=>a.map(v=>mod(v,p));const all=Array.from({length:p*p},(_,i)=>[i%p,Math.floor(i/p)]);
 const T=z=>{let a=z;for(let i=0;i<5;i++)a=power(a,p*p);if(!eq(red(a),z)||!eq(power(a,p*p),a))throw Error("Teich");teich++;return a};
 const lifts=all.map(T);
 for(let i=0;i<1600;i++){
   const s=i%4===0?[1,0]:i%4===1?[p,0]:i%4===2?[0,0]:[rnd(Q),rnd(Q)];
   const f=y=>minus(phi(y),times(s,y));
   const y0=[rnd(Q),rnd(Q)],x=i%2===0?f(y0):[rnd(Q),rnd(Q)];
   if(!eq(red(phi(y0)),red(power(y0,p)))||!eq(phi(phi(y0)),y0)||!eq(phi(times(y0,s)),times(phi(y0),phi(s))))throw Error("phi");
   phiChecks++;
   let y=[0,0],ok=true;
   for(let m=0;m<5;m++){
     const h=p**m,r=minus(x,f(y));if(r.some(v=>v%h))throw Error("residual");
     const e=r.map(v=>v/h),k=all.findIndex(z=>eq(red(f(z)),red(e)));
     if(k<0){obstructed++;ok=false;break}
     const v=scale(lifts[k],h),next=add(y,v);
     if(minus(x,f(next)).some(v=>v%(h*p)))throw Error("digit");
     if(minus(x,f(minus(y,v))).some(v=>v%(h*p)))wrongSign++;
     if(minus(x,f(add(y,scale(v,p)))).some(v=>v%(h*p)))wrongScale++;
     y=next;digits++;if(eq(s,[1,0]))zeroTwist++;
   }
   if(ok){if(!eq(f(y),x))throw Error("final");completed++}
 }
}
return {nearest,stable,rawBad,rawCounter,digits,teich,phiChecks,completed,obstructed,zeroTwist,wrongSign,wrongScale};
}
console.log(JSON.stringify(certificate()));
```

Historical GitHub job lists directly fetched 46167991747, 46232195227, 46292558378, 46437806433: each pick/run/record completed success, 12/12. No new CI or kernel replay; command -v lean and lake returned no executable. No rh_scan/prune/reduce/auto/frontier or new axiom/terminal audit. Existing smoke commands retained from cd67db8f, not executed. Original and matched source counts 76149/76144 from manager board, verified net native subtraction zero. No dependency retired. Canonical spine remains OPEN, not a ten-page proof.

RESUME HERE: editor replace the ASW placeholder within the existing crystalline fundamental-sequence paragraph using the degree-p adjacent-coordinate and digit-lift argument, retaining all hypotheses and previous simultaneous denominators; do not add a parallel proof. Manager select next distinct outstanding audit from live ledger. HANDOFF manager/editor.
