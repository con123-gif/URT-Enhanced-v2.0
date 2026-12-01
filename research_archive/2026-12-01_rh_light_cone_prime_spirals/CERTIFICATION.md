# Exact certification C2 — finite permutation receiver for the critical cone law
2026-12-01. Independent RH light-cone/log-time/prime-spiral project only. Status: exact mathematical derivation, independent audit pending; exact finite integer checks executed in JavaScript sandbox; no Lean or CI execution and no RH implication.

Preflight: AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972; BOARD.md c3a5883fe802b5178b4b022c49185b0b08c1f13a; PRIME_GEOMETRY.md 1d38f748d7cd71d9e0556ef016c3b826498837b4; AUDIT.md 13ce6d7ecf85bd1a320240c77e9ff9778c75a50a; ZERO_EXCLUSION.md 32f19f869901d476572b425ea2e1c7f4d9b2757d; CONE_ENERGY.md c457c368e7ec59c5a7a1e70e322506a230f95bd0 read. CERTIFICATION.md and certificate.py absent at intake. Recovered prior conversations (1 Dec 06:14, 13:12, 13:22, 13:47) confirm cone identity, mixed moments and audited logarithmic correction; no earlier exact permutation certificate or raw test receipt recovered. No old project or peer files changed.

## C2a. Exact finite model and a rate independent of arithmetic zero locations
For an integer m>=J>=1, take a uniform permutation of {1,...,m}. Delete labels above J from each cycle and remove empty cycles. The resulting permutation of J labels is uniform: extending a permutation of r labels to r+1 has exactly r+1 equally counted choices (insert the new label immediately after any old label, or make a singleton). Deletion is the inverse operation. Iterating proves uniformity. For any *specified* set partition pi of J labels into blocks of sizes j_i, the probability that the induced cycle partition equals pi is exactly

P(pi)=prod_i (j_i-1)! / J!.

Indeed each block admits (j_i-1)! cycles and there are J! equally likely permutations. This is exactly the mixed moment of the limiting arithmetic prime-weight partition (peer G2), without replacing the arithmetic proof by a model. It gives a finite combinatorial realization of every limiting mixed moment simultaneously, not just the variance. No fitted scale enters.

More explicitly, for permutation cycle lengths L_i, sample J labels independently with replacement, and let pi record equal cycle membership of the J sampled labels. Its probability conditional on lengths is sum over distinct i_1,...,i_r of prod_b (L_{i_b}/m)^{j_b}. Conditioned on no repeated label, the ordered sample is uniform over distinct labels; permutation symmetry and deletion give exactly P(pi) above. The probability of any repeated label is at most binom(J,2)/m by the union bound. Therefore the total variation distance (supremum over events of absolute probability differences) between the full sample partition law and limiting law on J labels is at most min(1,J(J-1)/(2m)). This estimate applies to the finite permutation receiver, NOT to integer factorization at finite s or signed zeta phases.

The square cone statistic U=sum w_i^2 is the conditional probability that two independent prime-weight samples select the same prime. For k independent pairs, E U^k equals the probability all k pairs are internally in the same block. Their permitted partitions are exactly set partitions of the k pairs, giving numerator c_k=sum_{pi partition of k} prod_{B in pi}(2|B|-1)! and denominator (2k)!. By distinguishing the block containing pair 1, c_0=1 and c_k=sum_{b=1}^k binom(k-1,b-1)(2b-1)! c_{k-b}. This supplies an independent finite integer recurrence for the entire unsigned cone moment sequence. The finite permutation model approximates every kth moment with absolute error <=min(1,k(2k-1)/m). The already audited arithmetic limit still needs its Euler-product/Tonelli argument; its finite-distance corrections are separate. The permutation cycle law is classical; no literature novelty asserted.

## C2b. Exact finite certificate and controls
Cone polynomial identity checked coefficient by coefficient with formal variables X_p standing for log p, where a_p are integer valuations: (sum a_p X_p)^2-sum a_p^2 X_p^2=2 sum_{p<q}a_pa_q X_p X_q. No floating logarithms enter. Independent trial division and smallest-prime-factor sieve agree, and exact integer reconstruction is checked. Null iff one distinct prime for n>1 follows because logs of primes are positive; n=1 separately the origin. Permutations exhaustively enumerated for 1<=m<=8, induced cycle partitions checked for every 1<=J<=m, including Bell-number coverage and exact cross-multiplied probability checks. Numerator recurrence checked against first four explicit values. Initial run correctly rejected a mistyped fourth numerator 5841; direct partition count 5040+480+108+36+1=5665 repaired the expected value, not the recurrence. All checks fail by exception. Actual corrected output:
```json
{
  "N": 20000,
  "nulls": 2328,
  "interiors": 17671,
  "coeffs": 95327,
  "perms": 46233,
  "restrictionChecks": 362879,
  "partitionChecks": 6838,
  "momentNumerators": [
    "1",
    "1",
    "7",
    "139",
    "5665",
    "397081",
    "42817831",
    "6585944947",
    "1369280938369"
  ]
}
```
Reproduce using Node.js (copy the following into a .js file and execute node file.js; no dependencies, exact BigInt factorial and probability arithmetic). Executable embedded in single checkpoint, not separately uploaded as certificate.py.
```javascript
function certificate(){
 const N=20000, spf=new Int32Array(N+1), assert=(v,m)=>{if(!v)throw Error(m)};
 for(let p=2;p<=N;p++)if(!spf[p])for(let n=p;n<=N;n+=p)if(!spf[n])spf[n]=p;
 let nulls=0,interiors=0,coeffs=0;
 for(let n=1;n<=N;n++){
   let x=n,a=new Map();while(x>1){const p=spf[x];a.set(p,(a.get(p)||0)+1);x/=p;}
   let y=n,b=new Map();for(let d=2;d*d<=y;d++){while(y%d===0){b.set(d,(b.get(d)||0)+1);y/=d;}}if(y>1)b.set(y,1);
   assert(JSON.stringify([...a])===JSON.stringify([...b]),"factor mismatch "+n);
   let reconstructed=1n;for(const [p,k] of a)reconstructed*=BigInt(p)**BigInt(k);
   assert(reconstructed===BigInt(n),"reconstruction "+n);
   const P=[...a], lhs=new Map(),rhs=new Map();
   for(const [p,k] of P)for(const [q,l] of P){const key=p<=q?`${p},${q}`:`${q},${p}`;lhs.set(key,(lhs.get(key)||0)+k*l);}
   for(const [p,k] of P){const key=`${p},${p}`;lhs.set(key,lhs.get(key)-k*k);}
   for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)rhs.set(`${P[i][0]},${P[j][0]}`,2*P[i][1]*P[j][1]);
   for(const key of new Set([...lhs.keys(),...rhs.keys()])){assert((lhs.get(key)||0)===(rhs.get(key)||0),"coefficient "+n);coeffs++;}
   if(n>1){if(P.length===1)nulls++;else interiors++;}
 }
 const fact=n=>{let a=1n;for(let k=2;k<=n;k++)a*=BigInt(k);return a};
 const bell=[1n],binom=(n,k)=>fact(n)/(fact(k)*fact(n-k));
 for(let j=1;j<=8;j++){let b=0n;for(let k=1;k<=j;k++)b+=binom(j-1,k-1)*bell[j-k];bell.push(b);}
 let perms=0,partitionChecks=0,restrictionChecks=0;
 for(let m=1;m<=8;m++){
   const counts=Array.from({length:m+1},()=>new Map()),p=Array.from({length:m},(_,i)=>i);
   function visit(k){if(k===m){
     perms++;const cycle=Array(m).fill(-1);
     for(let i=0;i<m;i++)if(cycle[i]<0){let j=i;do{cycle[j]=i;j=p[j];}while(j!==i);}
     const labels=new Map();let key="";
     for(let J=1;J<=m;J++){const c=cycle[J-1];if(!labels.has(c))labels.set(c,labels.size);key+=String(labels.get(c));const map=counts[J];map.set(key,(map.get(key)||0)+1);restrictionChecks++;}
     return;
   }for(let j=k;j<m;j++){[p[k],p[j]]=[p[j],p[k]];visit(k+1);[p[k],p[j]]=[p[j],p[k]];}}
   visit(0);
   for(let J=1;J<=m;J++){assert(BigInt(counts[J].size)===bell[J],"Bell count");for(const [key,num] of counts[J]){
     const sizes=new Map();for(const c of key)sizes.set(c,(sizes.get(c)||0)+1);
     let ways=1n;for(const s of sizes.values())ways*=fact(s-1);
     assert(BigInt(num)*fact(J)===fact(m)*ways,"partition probability");partitionChecks++;
   }}
 }
 const moments=[1n];for(let k=1;k<=8;k++){let c=0n;for(let b=1;b<=k;b++)c+=binom(k-1,b-1)*fact(2*b-1)*moments[k-b];moments.push(c);}
 assert(moments[1]===1n&&moments[2]===7n&&moments[3]===139n&&moments[4]===5665n,"moment numerators");
 return {N,nulls,interiors,coeffs,perms,restrictionChecks,partitionChecks,momentNumerators:moments.map(String)};
}
console.log(JSON.stringify(certificate(),null,2));
```

## RESUME HERE
G1 remains OPEN: signed arithmetic interference, not unsigned partition moments, must pay the RH-scale tail. Next certification action: derive and execute an exact rational control for a genuinely phase-sensitive finite identity from cone-energy/spiral lanes, preserving signed terms and testing a deliberately invalid positivity replacement. Do not assume the permutation model describes prime phases or gives a rate for arithmetic s->1; it does not imply RH. No physical gate, old project, workflow, manager board or other lane modified.