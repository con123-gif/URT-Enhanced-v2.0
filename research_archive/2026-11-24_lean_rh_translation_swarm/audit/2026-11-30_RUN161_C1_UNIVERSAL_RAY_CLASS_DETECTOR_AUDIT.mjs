/*
# C1 universal small-prime detector — independent formal-audit checkpoint

30 November 2026, following manager 16:15 board. **AGREE with scope correction**, human classical-citation supplier; **PARTIAL** full reconstruction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read root AGENTS (8db0201d), mission (d659bda3 and both directive pins), board 6fc8ae42, current ledger 2852bd0d, spine, handoff and five URT checkpoints. Candidate specialists/finite_prime_selection/2026-11-30_C1_UNIVERSAL_SMALL_PRIME_RAY_CLASS_DETECTOR.md blob 14a705011e790c4236325c41b1ac65323433bc0a. Direct source: Lib/ClassField/Global/Avatars.lean blob dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa lines 11–49, 209–235; Lib/General/NumberTheory/ClassNumberBound.lean blob e0078b852468ddabc3c288509bd9a45a79dc4aee lines 11–25; Lib/Cyclotomic/OddSha/OddShaBound.lean blob 71e1148ba135da7530abe211af57ba8a0d63f195 lines 19–57, 80–85. Direct read of Sharifi [Ch 6](https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html), Props 6.3.4/9, and [Ch 10](https://www.math.ucla.edu/~sharifi/notes/algnum-ch10.html), 10.4.4/9/11/14; these classical local structure and reciprocity/existence results are explicit inputs, not RH.

## Manuscript-ready delta (replace universal detector placeholder, not common receiver)

The peer assumed finite S at the general Avatars interface, which actually assumes only finite [J:A]. Restore full scope as follows. Here J is the finite ideles, A the local m-power condition at every v in S, B the units off S, U the everywhere units, P the principal finite ideles. B contains the open U, even for infinite S. For m=0, any v in S yields an infinite-index valuation condition, so finite index forces S empty; A=J then. For m=1, A=J for any S and every target hom killed by 1 is zero. For m>=2, any finite subset T of S gives a surjection of J/A onto (Z/m)^T via valuations (uniformizers supported separately). Thus m^|T| <= [J:A] forces S finite. Local power subgroups are open by local structure. In every admitted case H=P(A cap B) is open and finite index.

The chain H<=PB<=J gives [J:H]=[J:PB][PB:H]. The first factor divides h_K=[J:PU]; the second is a quotient of B/(A cap B) which embeds into J/A. Hence [J:H] divides h_K [J:A] (mere inequality is not enough). Since K totally imaginary, adjoining the connected complex factors to H gives the corresponding open finite-index idele class subgroup. Global existence and reciprocity identify J/H with one finite abelian Galois quotient Q. Every locally constant additive hom x of G killed by m and unramified off S has finite image by compactness, hence a finite abelian quotient; its reciprocity composite kills H by principal reciprocity, local powers at S and local units off S (use finite-extension local-product formula; no infinite sum assumption). Thus it factors through this same Q, using the finite-quotient compatibility of global reciprocity, independent of target or x. Write Q as a product of cyclic groups of orders n_i>=2; arbitrary lifts of the generators detect x, n_i x(b_i)=0, product n_i=|Q| divides h_K I. No group splitting, no field target, no Chebotarev required at this human interface. For S empty and m=0 this is the class group quotient, retaining the zero-twist class-number factor.

For positive m, local structure K_v^* = Z x finite roots of unity x Z_p^d_v implies the exact index m |mu_m(K_v)| p^(d_v v_p(m)), with d_v=[K_v:Q_p]=e_v f_v, equivalently m |mu_m| |m|_v^-1 with norm-normalized absolute value |pi|_v=1/#k_v. It is <= m^2 |m|_v^-1, not equality without all m-th roots. For finite S independent local coordinates yield product I<=m^(2|S|+d), d=[K:Q]. In the actual OddShaBound caller M=N*l^2>=4, d=phi(M)<=M, |S|<=d, |disc K|<=M^d. With r cyclic generators, 2^r<= h_K I <= (2^d M^d)^(d+1) M^(3d); r+d <= d(d+1)(1+log2 M)+3d log2 M+d <= M^3+5M^2+2M <= M^4. The last inequality follows for M>=4 from M^2(M^2-M-5)-2M>=0. Since M<=y^5, adding the representatives gives at most y^20 elements. Class number bound exactly as in source; retain classical Minkowski/ideal count and cyclotomic discriminant.

Finally choose the same arbitrary image representatives for f:G_E→(Z/M)^*, and lifts of Q generators in ker f=G_K. Off-image invFun values never used in transport, but can only increase set size to the original d+r bound. If z vanishes at all these points, induct on k with l^k z=0 in the same coefficient module: lz has the same Selmer hypotheses and zeros, hence is zero by induction. On G_K, action is trivial on l-torsion since cyclotomic character is 1 mod l; restriction is a locally constant additive hom, killed by M and unramified outside places over l by inertia restriction. The universal generators then kill the restriction, and for any g=h a (h in ker f, a a chosen image representative), z(g)=z(h)+rho(h)z(a)=0. Base k=0 trivial; n=0 included. Same O,n,e and original Selmer guards; no arbitrary twist change.

## Adaptive trace / controls
First try finite quotient directly rather than count individual cocycles; local factorization resolves common generator budget. Recompute: general S finite assumption is not in native signature, so branch m=0,1,>=2 and recover finite support when needed. Merge empty-S class quotient with general construction but preserve separate zero-twist receiver. Reject residue-degree-only local exponent (ramification factor essential), replacing torsion bound by equality, size-only divisibility, missing generator, or demanding splitting of f. After the index proof the remaining numerical burden is the shared count; after count, same-twist cocycle transport uses the accepted previous receiver and no new conditions. Classical theorems remain explicit. These exact finite models test algebraic seams, not global CFT, full Lean equivalence or a complexity claim for URT.

Actual executed independent finite checks: {"quotient":250045,"cyclic":3032,"local":7680,"missingRoots":7008,"residueOnly":1656,"polynomial":33679,"valuationSupport":35,"missingLift":704}. Reproduce with Node on this .mjs. Direct GitHub job lists: 46167991747 (141049757839,141049807770,141054376890), 46292558378 (141439225567,141439291679,141446926342), 46437806433 (141914401369,141914570532,141921071080): all nine completed/success. Original comparator is cached-entry acceptance only per manager. No new Lean, native scanner/pruner or candidate build; no source retirement. Frozen baseline and canonical files untouched. Human A1–C3 remain OPEN as overall interfaces, D/E conditional. Ten-page proof not achieved.

**RESUME HERE:** editor integrate the corrected universal detector at OddShaBound 19–57 and the empty-S application 80–85, referencing RUN160 receiver rather than duplicating it; retain the named classical inputs and y^20 scope. Manager assign next distinct live audit. HANDOFF editor/manager. No independent RH closure.

*/
function audit(){
const c={quotient:0,cyclic:0,local:0,missingRoots:0,residueOnly:0,polynomial:0,valuationSupport:0,missingLift:0};
const ok=(x)=>{if(!x)throw Error("assertion failed")};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const range=n=>Array.from({length:n},(_,i)=>i);
for(let n=2;n<=6;n++)for(let m=2;m<=6;m++){
 const N=n*m,elts=range(N),add=(a,b)=>(a%n+b%n)%n+n*((Math.floor(a/n)+Math.floor(b/n))%m);
 const cyc=elts.map(a=>{let s=[0],b=a;while(b){s.push(b);b=add(b,a)}return s});
 const sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>add(x,y))))].sort((x,y)=>x-y);
 const key=a=>a.join(","), map=new Map();
 for(const a of cyc)for(const b of cyc){const s=sum(a,b);map.set(key(s),s)}
 const H=[...map.values()], idx=new Map(H.map((a,i)=>[key(a),i]));
 const join=H.map(a=>H.map(b=>idx.get(key(sum(a,b)))));
 const meet=H.map(a=>H.map(b=>idx.get(key(a.filter(x=>b.includes(x))))));
 for(let p=0;p<H.length;p++)for(let a=0;a<H.length;a++)for(let b=0;b<H.length;b++){
   const pb=join[p][b],h=join[p][meet[a][b]],I=N/H[a].length;
   const first=N/H[pb].length,second=H[pb].length/H[h].length,Q=N/H[h].length;
   ok(Q===first*second&&I%second===0);
   for(let u=0;u<H.length;u++)if(meet[u][b]===u){const hk=N/H[join[p][u]].length;ok(hk%first===0&&(hk*I)%Q===0);c.quotient++}
 }
}
for(let a=2;a<=9;a++)for(let b=2;b<=9;b++)for(let t=2;t<=12;t++)
for(let x=0;x<t;x++)for(let y=0;y<t;y++)if(a*x%t===0&&b*y%t===0){
 const values=range(a).flatMap(i=>range(b).map(j=>(i*x+j*y)%t));
 ok(values.every(v=>v===0)===(x===0&&y===0));c.cyclic++;
 if(x===0&&y!==0)c.missingLift++;
}
for(const p of [2,3,5,7])for(let e=1;e<=4;e++)for(let f=1;f<=3;f++)for(let m=1;m<=40;m++){
 let w=m,v=0;while(w%p===0){w/=p;v++}const trunc=p**(v+1);
 const index=trunc/new Set(range(trunc).map(x=>m*x%trunc)).size;
 ok(index===p**v);
 // Finite torsion orders are algebraic models, not assertions all occur as local fields.
 for(const t of [1,p-1,p*(p-1),p*p*(p-1)]){
 const mu=range(t).filter(x=>m*x%t===0).length;
 ok(mu===gcd(m,t)); const exact=BigInt(m)*BigInt(mu)*BigInt(index)**BigInt(e*f);
 const upper=BigInt(m*m)*BigInt(p)**BigInt(e*f*v);
 ok(exact<=upper);
 if(mu<m)c.missingRoots++;
 if(e>1&&v>0){ok(exact>BigInt(m*mu)*BigInt(p)**BigInt(f*v));c.residueOnly++}
 c.local++;
 }
}
for(let M=4;M<=220;M++){
 const B=BigInt(M),lg=BigInt((M-1).toString(2).length);
 ok((1n<<lg)>=B&&lg<=B);
 for(let d=1;d<=M;d++){const D=BigInt(d),upper=D*(D+1n)*(1n+lg)+3n*D*lg+D;
 ok(upper<=B**3n+5n*B**2n+2n*B&&B**3n+5n*B**2n+2n*B<=B**4n);c.polynomial++}
}
for(let y=1;y<=100;y++)for(let l=2;l<=y*y;l++){if(l>100&&l!==y*y)continue;const M=BigInt(y)*BigInt(l)**2n;ok(M**4n<=BigInt(y)**20n);c.polynomial++}
for(let m=1;m<=5;m++)for(let s=0;s<=6;s++){const vectors=m**s;ok(m===1?vectors===1:s===0?vectors===1:vectors>1);c.valuationSupport++}
ok(5<=6&&6%5!==0); // size alone does not imply divisibility
return c;
}
console.log(JSON.stringify(audit()));
