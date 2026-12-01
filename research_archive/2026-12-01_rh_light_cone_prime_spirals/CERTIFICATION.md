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

## C3 — 2026-12-01: exact signed rational-wave collision certificate and finite sign law

Scope: independent project; manager M2/A2b audited regrouping and SC2a finite inverse (peer numerical receipt, not independently rerun floating Bessel tests). Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), BOARD 809fdef2bc5a986ea7bffa681c156f68173a9b8a, own previous blob a496d40c19010162dd344b75537aef12807e0350, AUDIT 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19, ARITHMETIC_SPECTRUM c2c841127f0f616a7a7e32bd1ab058fe0b920ab6, SPIRAL_COMPUTATION 212473e87b13ef8ddd4c8c639e1398794c6f1c8b, OBLIGATIONS 586eeadae509eb834f3b5cdd0c851b4d07623205. Historical conversation summaries in BOARD used; raw older receipts not recovered. No old project, manager or integration file changed.

### Exact finite law (new local bound, no RH premise)
For independent positive integer cutoffs D,J in the original d,j sum, the signed coefficients of J1(2pi jy/d) and -(1-J0(2pi jy/d))/(pi y) are respectively mu(d)/(dj) and mu(d)/j^2. Group j/d=a/b in lowest terms. Writing d=b*l,j=a*l, both coefficients factor through the same finite number
C(b,M)=sum_(l<=M) mu(bl)/l^2, M=min(floor(D/b),floor(J/a)).
The grouped coefficients are C(b,M)/(ab), C(b,M)/a^2. Rectangular cutoff matters: M is not independent of a before the numerator cutoff is removed. Exact factorization proof is bijective, no limiting argument.

For every b and M>=1,
**C(b,M)=0 if b is not squarefree; otherwise 1/4 <= mu(b) C(b,M) <= 7/4.**
Proof: the l=1 term equals mu(b); all remaining terms have total absolute size <=sum_(l>=2)l^-2 <=1/4+int_2^infty t^-2 dt=3/4. If b contains a squared prime so does every bl. Also |C(b,K)-C(b,M)|<=1/M for K>=M, by the same integral comparison starting at M. Thus equal-frequency interference can reduce amplitudes but cannot extinguish any active squarefree reduced denominator, even for arbitrary finite rectangular cutoffs. Its sign is exactly mu(b). This strengthens the previous limiting Euler-product sign statement to every cutoff, including b comparable to y; it is NOT a sign assertion about the oscillatory Bessel functions or cross-frequency interference. For M>=1, the same bound also holds at infinity by absolute convergence. There is no assumption of random phases.

### Exact finite inverse and cutoff error
In SC2a let Y be the integer floor of y and 1<=D<=Y. Define z_q=(1/q)sum_(r<=D/q) mu(r) C(qr,floor(Y/(qr)))/r^2 for q<=D. Group m=rl:
q z_q=sum_(m<=Y/q) mu(qm)/m^2 * sum_(r|m, r<=D/q)mu(r).
At D=Y the inner divisor sum vanishes except m=1, so z_q=mu(q)/q exactly. The error for smaller D equals the negative of the omitted r>D/q terms from full inversion. By the uniform finite sign law, |z_q-mu(q)/q| <= (7/(4q)) sum_(r>floor(D/q))r^-2 <=7/(2D), since floor(D/q)>=D/(2q). This is an elementary uniform per-coefficient bound, not an estimate of the full signed sum. It cannot be summed absolutely to obtain an RH-scale bound; doing so loses cancellation. The exact finite inverse verifies that the high/constant sector must remain coupled, consistent with G1 and SC2a. No claim of publication novelty.

### Executed exact controls
BigInt arithmetic, common denominator Q=lcm(1,...,160)^2, two independent Mobius calculations, direct rectangular coefficient accumulation vs reduced rational grouping, all active modes and finite sign law, tail bound, and independent truncated divisor inversion. Absolute-value substitution deliberately removes sign and is rejected whenever it changes the coefficient (not a test of full physical energy). The actual JavaScript sandbox output:
```json
{
  "N": 160,
  "mobiusChecks": 160,
  "rectangles": 72,
  "pairs": 155448,
  "modeChecks": 96801,
  "signChecks": 97643,
  "tailChecks": 21154,
  "absoluteFailures": 45969,
  "inversionChecks": 20775,
  "fullChecks": 382
}
```
Reproduce in Node.js (no dependencies, no floating point coefficients or Bessel approximation):
```javascript
function certify(){
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const gb=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const N=160, mu=Array(N+1).fill(0), sieve=Array(N+1).fill(1); sieve[0]=0;
 for(let p=2;p<=N;p++){
   let prime=true;for(let k=2;k*k<=p;k++)if(p%k===0){prime=false;break}
   if(prime){for(let n=p;n<=N;n+=p)sieve[n]*=-1;for(let n=p*p;n<=N;n+=p*p)sieve[n]=0}
 }
 for(let n=1;n<=N;n++){
   let x=n,k=0,ok=true;
   for(let p=2;p*p<=x;p++){let e=0;while(x%p===0){e++;x/=p}if(e>1)ok=false;if(e)k++}
   if(x>1)k++;mu[n]=ok?(k%2?-1:1):0;assert(mu[n]===sieve[n],"mu")
 }
 let L=1n;for(let n=1;n<=N;n++)L=L/gb(L,BigInt(n))*BigInt(n);
 const Q=L*L, B=BigInt;
 const c=(b,m)=>{let x=0n;for(let l=1;l<=m;l++)x+=B(mu[b*l])*(Q/B(l*l));return x};
 let rectangles=0,pairs=0,modeChecks=0,signChecks=0,absoluteFailures=0,tailChecks=0;
 for(const D of [1,2,3,7,12,31,64,101,160])for(const J of [1,2,5,11,29,63,137,160]){
   const map=new Map();
   for(let d=1;d<=D;d++)for(let j=1;j<=J;j++){
     const g=gcd(d,j),key=(j/g)+"/"+(d/g),v=map.get(key)||[0n,0n,0n];
     v[0]+=B(mu[d])*(Q/B(d*j));
     v[1]+=B(mu[d])*(Q/B(j*j));
     v[2]+=B(Math.abs(mu[d]))*(Q/B(d*j));map.set(key,v);pairs++;
   }
   let modes=0;
   for(let b=1;b<=D;b++)for(let a=1;a<=J;a++)if(gcd(a,b)===1){
     const M=Math.min(Math.floor(D/b),Math.floor(J/a)),C=c(b,M),v=map.get(a+"/"+b);
     assert(v&&v[0]*B(a*b)===C&&v[1]*B(a*a)===C,"group mismatch");
     if(mu[b]===0)assert(C===0n,"nonsquarefree");
     else{const signed=C*B(mu[b]);assert(4n*signed>=Q&&4n*signed<=7n*Q,"finite sign");}
     if(v[0]!==v[2])absoluteFailures++;
     modeChecks++;signChecks++;modes++;
   }
   assert(modes===map.size,"coverage");rectangles++;
 }
 for(let b=1;b<=N;b++)for(let m=1;m<=Math.floor(N/b);m++){
   const C=c(b,m);
   if(mu[b]===0)assert(C===0n,"zero");
   else assert(4n*C*B(mu[b])>=Q&&4n*C*B(mu[b])<=7n*Q,"sign");
   signChecks++;
   for(let k=m;k<=Math.floor(N/b);k++){
     const d=c(b,k)-C;
     assert(B(m)*(d<0n?-d:d)<=Q,"tail");tailChecks++;
   }
 }
 // Check the independent full harmonic inversion SC2a, and its truncated form,
 // in units Q. r*l<=Y/q<=N, so every (r*l)^2 divides Q.
 let inversionChecks=0,fullChecks=0;
 for(const Y of [1,2,7,16,31,64,101,160])for(let D=1;D<=Y;D++)for(let q=1;q<=D;q++){
   let lhs=0n,rhs=0n;
   for(let r=1;r<=Math.floor(D/q);r++)for(let l=1;l<=Math.floor(Y/(q*r));l++)
     lhs+=B(mu[r]*mu[q*r*l])*(Q/B((r*l)**2));
   for(let m=1;m<=Math.floor(Y/q);m++){
     let inner=0;for(let r=1;r<=Math.min(m,Math.floor(D/q));r++)if(m%r===0)inner+=mu[r];
     rhs+=B(mu[q*m]*inner)*(Q/B(m*m));
   }
   assert(lhs===rhs,"truncated inversion");inversionChecks++;
   const diff=lhs-B(mu[q])*Q,abs=diff<0n?-diff:diff;
   assert(2n*B(D)*abs<=7n*B(q)*Q,"partial inversion bound");
   if(D===Y){assert(lhs===B(mu[q])*Q,"full inversion");fullChecks++;}
 }
 assert(absoluteFailures>0,"missing negative control");
 return {N,mobiusChecks:N,rectangles,pairs,modeChecks,signChecks,tailChecks,absoluteFailures,inversionChecks,fullChecks};
}
console.log(JSON.stringify(certify(),null,2));
```
No Lean or CI run. Tests are finite evidence for algebra, not evidence of RH.

## RESUME HERE (C3)
G1 OPEN. Next exact certification question: use the actual finite sign weights above to test determinant-neighbor signed cross terms in the unresolved high-denominator sector, with explicit comparison against unsigned weights and no substitution of random phases. Coordinate with arithmetic spectrum to avoid duplicate analytic work; independently test an existing proposed finite identity. The uniform nonextinction of individual modes does not preclude collective cancellation with other modes or the constant sector. No workflow, physical gate, manager or old project change.

## C4 — 2026-12-01: exact determinant–LCM selection rule for the signed high rational sector

Status: analytic derivation plus executed finite certificate; independent audit pending, G1 OPEN. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M3, own C3 blob 37707bcb79c98aaba841cce7428c4108bd7bebfe, Arithmetic Spectrum A6 64794fac39ec1462a057574ee3236548d1cb1aa2, Cone Energy C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39. Prior conversations as recovered in BOARD and current directive; no fresh raw historical receipts. A6 pays fixed narrow determinant bands and gives a logarithmic saving for macroscopic denominators; C3 identifies the joint scalar obstruction. Here certify a distinct arithmetic constraint on the growing coherence band, not another generic spacing argument. No claim of literature novelty.

### C4.1 Exact local selection rule
For squarefree positive denominators b,c, let g=gcd(b,c), L=lcm(b,c), u=b/g, v=c/g. Let a,a' be reduced numerators, and k=ac-a'b be their signed determinant. Then
  gcd(L,|k|)=g,   mu(b)mu(c)=mu(L/g).                (C4.1)
Indeed k is divisible by g. A prime dividing exactly one denominator cannot divide k, because the corresponding numerator is a unit mod that prime. Since L is squarefree this proves the first equality (also for k=0, with gcd(L,0)=L). The second equality follows because each prime shared by the denominators contributes two minus signs. This includes actual positive Bessel numerators, without a cutoff or a phase assumption.

For the A6 frozen high-original-divisor coefficient C_b=sum_(D<bl<=N) mu(bl)/l^2, restrict to b,c>D, b,c<=N. C3's finite sign law applies, since l=1 is retained; nonsquarefree modes vanish. Thus
  sign(C_b C_c)=mu(L/gcd(L,|k|)).
Grouping actual high reduced-denominator coefficient products at fixed L,k cannot yield cancellation of coefficient signs, irrespective of numerator cutoffs or additional positive weights. Kernel inner products need not have a fixed sign, so this is NOT an obstruction to cancellation of the full Bessel Gram form. Cancellation in the coefficients must cross L bins at fixed k, or cross k bins, or involve the kernel/zero sector. No conclusion for b<=D where the first term can be absent.

### C4.2 Exact periodic multiplicity
Define N_(b,c)(k) to count a mod b, a' mod c, each a reduced residue, satisfying ac-a'b congruent to k mod bc. These are periodic residue counts, NOT counts of positive numerator pairs at a particular exact determinant with a finite cutoff. Then
  N_(b,c)(k) = 0 if gcd(L,|k|)!=g;
  N_(b,c)(k) = product_(p|g) [p-1 if p divides k/g, else p-2] otherwise.     (C4.2)
Proof: if g divides k, divide congruence by g to obtain va-ua' congruent to h=k/g mod L. CRT separates primes of squarefree L. At a prime dividing u only, v is a unit and a is uniquely determined by h, admissible exactly when h is nonzero mod p. The prime dividing v only is symmetric. At p|g, both u,v are units; each nonzero a determines a', which is nonzero except for one forbidden nonzero a when h is nonzero. Hence p-1 or p-2. Multiply local counts. In particular when 2 divides g, k must be divisible by 4 for a pair to exist.

For exact determinant k, integer solutions (when g|k) to va-ua'=h have the form a=a0+ut, a'=a0'+vt. Reduction mod (b,c) gives g distinct solution residue pairs as t traverses a complete residue system mod g; this is bijective onto the solutions to the congruence, since the kernel generated by (u,v) has order g and the congruence map onto Z/L is surjective (CRT or Bezout). Consequently the count of admissible t in every full period of g is C4.2; for a contiguous interval of m integer values of t the error from (m/g)N_(b,c)(k) is at most N_(b,c)(k). This is an exact way of counting true determinant-neighbor pairs with arbitrary positive-numerator interval constraints, before any amplitude weighting.

### C4.3 Fixed-L aggregate (periodic control only)
For squarefree L, let g0=gcd(L,|k|), A=L/g0. For unrestricted ordered squarefree denominators b,c with lcm L, any active pair must share exactly g0, and each prime of A is allocated to exactly one denominator. There are 2^omega(A) such assignments. Therefore
  sum_(lcm(b,c)=L) mu(b)mu(c) N_(b,c)(k)
    = mu(A) 2^omega(A) product_(p|g0) [p-1 if p|k/g0, else p-2].          (C4.3)
The unsigned analogue drops mu(A). In the infinite absolutely convergent equal-frequency coefficient limit c_b*=mu(b)/zeta(2) product_(p|b)(1-p^-2)^-1, the coefficient product is also independent of the assignment at fixed L,k: it is mu(A)/zeta(2)^2 times product_(p|A)(1-p^-2)^-1 product_(p|g0)(1-p^-2)^-2. Finite C_b magnitudes need not be equal, and the actual Bessel amplitude includes numerator/denominator dependence; do not substitute C4.3 for that amplitude. High-cutoff restrictions reduce the assignment count. This is a structural selection law, not a bound on the coherent receiver or the joint constant.

### Executed certificate (JavaScript sandbox, exact integer and BigInt arithmetic; no CI or Lean)
Enumerate reduced residue pairs, compare every determinant bin with CRT formula; check full signed L aggregate for L<=48 and 0<=k<2L; independently use actual positive numerator pairs with finite C_b coefficients, not merely mu signs. Reproduce in Node.js:
```javascript
function check(){
 const N=48,H=120,D=8,J=14;
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const factors=n=>{const f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++}f.push([p,e])}if(n>1)f.push([n,1]);return f};
 const mu=n=>{const f=factors(n);return f.some(x=>x[1]>1)?0:(f.length%2?-1:1)};
 const sf=Array.from({length:N},(_,i)=>i+1).filter(b=>mu(b));
 const residues=b=>Array.from({length:b},(_,i)=>i).filter(a=>gcd(a,b)===1);
 const mod=(n,m)=>((n%m)+m)%m;
 const expected=(b,c,k)=>{const g=gcd(b,c),L=b*c/g;if(gcd(L,Math.abs(k))!==g)return 0;let n=1;for(const [p] of factors(g))n*=k/g%p===0?p-1:p-2;return n};
 let histChecks=0,residuePairs=0,zeroBins=0,groups=0,negativeGroups=0,activePairs=0,wrongUnsigned=0,actualChecks=0;
 const maps=new Map();
 for(const b of sf)for(const c of sf){
   const m=b*c,g=gcd(b,c),L=m/g,hist=new Int32Array(m);
   for(const a of residues(b))for(const ap of residues(c)){hist[mod(a*c-ap*b,m)]++;residuePairs++}
   for(let k=0;k<m;k++){assert(hist[k]===expected(b,c,k),"local count");histChecks++;if(!hist[k])zeroBins++}
   if(L<=H)maps.set(`${b},${c}`,hist);
 }
 for(const L of sf)for(let k=0;k<2*L;k++){
   const g=gcd(L,k),P=factors(g).reduce((v,[p])=>v*(k/g%p===0?p-1:p-2),1),A=2**factors(L/g).length;
   let count=0,signed=0;
   for(const b of sf)if(L%b===0)for(const c of sf)if(L%c===0&&b*c/gcd(b,c)===L){
     const hist=maps.get(`${b},${c}`),n=hist[k%(b*c)];count+=n;signed+=mu(b)*mu(c)*n;
   }
   assert(count===A*P&&signed===mu(L/g)*A*P,"group count/sign");groups++;if(signed<0)negativeGroups++;
 }
 let Q=1n;for(let n=1;n<=N;n++){let a=Q,b=BigInt(n);while(b)[a,b]=[b,a%b];Q=Q/a*BigInt(n)}Q*=Q;
 const C=b=>{let x=0n;for(let l=1;b*l<=N;l++)x+=BigInt(mu(b*l))*Q/BigInt(l*l);return x};
 const weights=new Map(sf.filter(b=>b>D).map(b=>[b,C(b)]));
 const bins=new Map();
 for(const [b,cb] of weights)for(const [c,cc] of weights)for(let a=1;a<=J;a++)if(gcd(a,b)===1)for(let ap=1;ap<=J;ap++)if(gcd(ap,c)===1){
  const k=a*c-ap*b;if(!k)continue;
  const g=gcd(b,c),L=b*c/g;assert(gcd(L,Math.abs(k))===g,"actual gcd");
  const sign=mu(L/g),v=cb*cc;assert(v*BigInt(sign)>0n,"actual sign");actualChecks++;
  const key=`${L},${k}`,r=bins.get(key)||[0n,0n,sign];assert(r[2]===sign,"mixed sign");r[0]+=v;r[1]+=v<0n?-v:v;bins.set(key,r);
 }
 for(const [s,u,sign] of bins.values()){assert(s===BigInt(sign)*u,"finite signed bin");activePairs++;if(s!==u)wrongUnsigned++}
 assert(wrongUnsigned>0,"negative control");
 return {N,highD:D,J,squarefree:sf.length,residuePairs,histChecks,zeroBins,groups,negativeGroups,actualChecks,activeBins:activePairs,wrongUnsigned};
}
console.log(JSON.stringify(check()));
```
Actual output (same function, sandbox text output instead of console.log):
```json
{"N":48,"highD":8,"J":14,"squarefree":31,"residuePairs":262144,"histChecks":547600,"zeroBins":306949,"groups":1480,"negativeGroups":890,"actualChecks":61752,"activeBins":53446,"wrongUnsigned":24950}
```
All assertions completed. The 24,950 changed finite coefficient bins are deliberate unsigned negative controls, not measurements of Bessel energy. Analytic derivation covers unrestricted squarefree denominators; finite tests do not establish RH.

## RESUME HERE (C4)
G1 OPEN. Next single action: independently verify a weighted across-L regrouping of the actual A6 growing-coherence sector, preserving Bessel amplitudes and the zero receiver; in particular test a proposed weight's dependence on prime allocation before summing signed L bins. C4 rules out cancellation by coefficient signs inside fixed (L,k) bins but does not rule out cancellation via kernels. Share with arithmetic spectrum and manager via this owned checkpoint; no peer file, old project, physical gate or workflow changed.


## C5 — 2026-12-01: exact M4/A7 cutoff audit and an actual slow-wave coefficient sign reversal

Status: analytic local result with executed exact certificate, independent review pending; G1 OPEN. Read AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, own C4 2c853ba94325bc3e21cb454080c6e2e206f37882, spectrum A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e and cone energy C4 56437d7b52c4df9be6f2c6df3cda4321a658d347. Prior discussion recovered through current directive and BOARD, not independently recovered raw transcripts. Follow M4 exact-certification handoff; no old translation, physical gate, protected workflow, or peer file modification.

### C5.1 Finite exact grouping, including strict cutoff

For real Y>=2, R>=1, N=floor(2Y), preserve every original d<=N with positive integer j and Yj/d<R. With a=j/gcd(j,d), b=d/gcd(j,d), l=gcd(j,d), this set is in bijection with reduced a,b with b<=N, Ya/b<R, and 1<=l<=floor(N/b). In particular exact equality to cutoff is excluded in both representations. The three coefficients of A(Ya/b), B(Ya/b)/(pi Y), D(rYa/b)/(pi r Y) (the sine term carries a minus sign in the residual) are respectively
  sum_l mu(bl)/(ab l²) = C_b/(ab),
  sum_l mu(bl)/(a² l²) = C_b/a²,
  sum_l mu(bl)/(a l) = C'_b/a.
This follows directly from original coefficients mu(d)/(dj), mu(d)/j², mu(d)/j; the common affine zero term must stay until A7.2 removes it jointly. The active bounds b>Y/R, a<2R, l<2R follow from a>=1 and b<=2Y. All strict cutoffs are independent of l. These facts certify the finite combinatorial regrouping, not the Bessel tail estimate. The coefficient sign law in C4 applies to C_b, not automatically to the new sine coefficient C'_b.

### C5.2 Actual retained frequency with opposite arithmetic signs

For squarefree b coprime to 30 and 5b<=N<6b, multiplicativity gives exactly
  C_b = mu(b)(1-1/4-1/9-1/25) = (539/900)mu(b),
  C'_b = mu(b)(1-1/2-1/3-1/5) = -(1/30)mu(b).
Thus C_b C'_b = -539/27000 < 0. For cutoff lengths 1,2,3,4 the normalized C'_b is positive; for length 6 the additional +1/6 restores it to 2/15. Choose Y=5b/2 (arbitrarily large prime b>5), a=1 and R>5/2, including M4's R=(log Y)^4 at large Y. This is an actual retained frequency x=5/2, not a fast mode or a synthetic sign sequence. The equality also holds for Y giving any N in the specified interval. Hence coefficient signs in the *difference of wave families* cannot be treated as one common sign from C4, even after exact cancellation of the two zero terms. No statement about the sign of integrated Bessel or sine kernels follows. Nor does the coefficient flip show that the total residual is large: cancellation across frequencies remains possible. A7's subtraction remains valid; only the proposed shortcut of a common arithmetic sign is falsified.

### C5.3 Check the repeated Bessel integration-by-parts algebra

For smooth endpoint-flat g and q>0, integration by parts using (d/dv)[v^(nu+1) J_(nu+1)(qv)] = q v^(nu+1) J_nu(qv) gives the first recurrence g_1=g'-(nu+1)g/v. Iteration yields g_(m+1)=g_m'-(nu+m+1)g_m/v, hence g_m=v^(nu+m+1)[(1/v)d/dv]^m[v^(-nu-1)g]. This proves the identity in M4 step 2 for finite m, no boundary terms if derivatives through order m-1 vanish. To independently test the factors, take g=v^(nu+1) P(v²) with P(x)=(x-1)^m(4-x)^m. Then g_m=2^m v^(nu+m+1) P^(m)(v²), and both sides' Bessel power series coefficient of q^(nu+2j) agrees iff
  int_1^4 x^k P(x) dx / k! = (-1)^m int_1^4 x^(k+m) P^(m)(x) dx / (k+m)!,  k=nu+j.
This follows from m ordinary integrations by parts (or exact polynomial primitives); verified below using rational primitives. It detects a missing 2^m from changing variables v² rather than v²/2. Polynomial tests do not certify the infinite-convolution density or its derivative estimates: M4's analytic Gevrey proof remains subject to independent audit.

### Executed certificate (JavaScript sandbox; exact integer/BigInt rational arithmetic)

The original divisor and reduced-mode loops are separate. A/B/D denote the actual M4/A7 kernel slots; no floating evaluation or assumption about the kernels. Rational Y,R test both integer and noninteger horizons and strict boundary equality. Bessel coefficient tests are separate from the grouping. Reproduce in Node.js:
```javascript
function certify(){
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const bg=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const rat=(n,d=1n)=>{if(d<0n){n=-n;d=-d}const g=bg(n,d);return [n/g,d/g]};
 const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const zero=()=>[0n,1n];
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mu=n=>{let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return n>1?-s:s};
 let cases=0,originalPairs=0,groupChecks=0,cutoffEqual=0,wrongSine=0,signCases=0,opposite=0,ibpChecks=0,wrongIBP=0;
 for(const [p,q] of [[2,1],[5,2],[7,3],[19,4],[16,1],[63,2],[40,3],[41,3],[64,1]])for(const [r,s] of [[1,1],[3,2],[2,1],[5,2],[3,1],[7,2],[4,1],[6,1],[11,3],[9,1]]){
  cases++;const N=Math.floor(2*p/q),orig=new Map(),B=BigInt;
  for(let d=1;d<=N;d++)for(let j=1;p*s*j<=q*r*d;j++){
   if(p*s*j===q*r*d){cutoffEqual++;continue}
   originalPairs++;const g=gcd(j,d),key=`${j/g},${d/g}`,v=orig.get(key)||[zero(),zero(),zero()],m=B(mu(d));
   v[0]=add(v[0],rat(m,B(d*j)));v[1]=add(v[1],rat(m,B(j*j)));v[2]=add(v[2],rat(m,B(j)));orig.set(key,v);
  }
  for(let b=1;b<=N;b++){
   let C=zero(),Cp=zero();for(let l=1;b*l<=N;l++){C=add(C,rat(B(mu(b*l)),B(l*l)));Cp=add(Cp,rat(B(mu(b*l)),B(l)))}
   for(let a=1;p*s*a<q*r*b;a++)if(gcd(a,b)===1){
    assert(b>p*s/(q*r)&&a<2*r/s,"cutoff bound");
    const key=`${a},${b}`,v=orig.get(key);assert(v,"missing reduced key");
    const want=[mul(C,rat(1n,B(a*b))),mul(C,rat(1n,B(a*a))),mul(Cp,rat(1n,B(a)))];
    for(let i=0;i<3;i++){assert(eq(v[i],want[i]),"group");groupChecks++}
    if(!eq(v[2],mul(C,rat(1n,B(a)))))wrongSine++;orig.delete(key);
   }
  }
  assert(orig.size===0,"extra original key");
 }
 for(let b=1;b<=300;b++)if(mu(b)&&gcd(b,30)===1){
  for(let k=1;k<=6;k++)for(const N of [k*b,(k+1)*b-1]){
   let C=zero(),Cp=zero();for(let l=1;b*l<=N;l++){C=add(C,rat(BigInt(mu(b*l)),BigInt(l*l)));Cp=add(Cp,rat(BigInt(mu(b*l)),BigInt(l)))}
   assert(C[0]*BigInt(mu(b))>0n,"C sign");
   assert(Cp[0]*BigInt(mu(b))*(k===5?-1n:1n)>0n,"Cp sign");
   if(k===5){assert(eq(Cp,rat(-BigInt(mu(b)),30n))&&eq(C,rat(539n*BigInt(mu(b)),900n)),"exact flip");opposite++}
   signCases++;
  }
 }
 const polyMul=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
 const diff=a=>a.slice(1).map((c,j)=>c*BigInt(j+1));
 const integ=(P,k)=>P.reduce((acc,c,i)=>add(acc,rat(c*(4n**BigInt(k+i+1)-1n),BigInt(k+i+1))),zero());
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 for(let m=1;m<=8;m++){
  let P=[1n];for(let i=0;i<m;i++)P=polyMul(P,[-4n,5n,-1n]); // (x-1)(4-x)
  let D=P;for(let i=0;i<m;i++){assert(D.reduce((x,c)=>x+c,0n)===0n&&D.reduce((x,c,j)=>x+c*4n**BigInt(j),0n)===0n,"endpoint");D=diff(D)}
  for(let nu=0;nu<=1;nu++)for(let j=0;j<=32;j++){
   const k=nu+j,sgn=m%2?-1n:1n;
   // after cancellation of common factors in Bessel power series
   const lhs=mul(integ(P,k),rat(1n,fact(k)));
   const rhs=mul(integ(D,k+m),rat(sgn,fact(k+m)));
   assert(eq(lhs,rhs),"IBP coefficient");ibpChecks++;
   if(!eq(lhs,mul(rhs,rat(1n,2n**BigInt(m)))))wrongIBP++;
  }
 }
 assert(wrongSine>0&&opposite>0&&wrongIBP===ibpChecks,"negative controls");
 return {cases,originalPairs,groupChecks,cutoffEqual,wrongSine,signCases,opposite,ibpChecks,wrongIBP};
}
console.log(JSON.stringify(certify()));
```
Actual executed output:
```json
{"cases":90,"originalPairs":9471,"groupChecks":19677,"cutoffEqual":120,"wrongSine":841,"signCases":912,"opposite":152,"ibpChecks":528,"wrongIBP":528}
```
All assertions completed. wrongSine counts reduced keys where replacing C'_b with C_b changes the actual sine coefficient, not an energy estimate. opposite counts tested endpoint horizons with exact sign flip (not distinct primes). wrongIBP counts changed coefficients under deliberately missing 2^m. No Lean or CI execution claimed.

## RESUME HERE (C5)
G1 OPEN. M4 finite grouping and IBP factors are now independently certified, and A7's sine coefficients exhibit an exact sign reversal on actual slow modes. Next single action: use the joint Bessel-minus-sine coefficient (with C_b and C'_b kept separate) to certify a proposed signed macroscopic block cancellation, or give a counterexample to the required coefficient inequality. Coordinate with spectrum and cone energy, which own analytic bounds. Do not infer global cancellation from finite tests; no RH proof, no physical inference, no previous research or other lane change.


## C6 — 2026-12-01: variable small-prime pruning preserves the signed pair obstruction

Status: analytic local lemma with executed finite exact certificate; independent audit pending, G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M5 41975ae864700f5be8a52911d28f8192afbbc001, own C5 d27e5b56158217b6837397c377f8de6c82668ad0, CONE_ENERGY C5 a96888df13dc93879f7f0d417fa22f5d7c7558a0, ARITHMETIC_SPECTRUM A8 7a23aaa109ad885d45e85da83ca59b4a6df15b84, MANUSCRIPT dc698d502f6e2c17d122aa33b2863beefc6d3b16. Current conversation and BOARD give prior-route provenance; raw older spiral transcripts not newly retrieved. A8 already handles largest-prime split, so do not duplicate it. M5 explicitly requests exact factorization, disjointness and C4 pairing controls. Only owned file appended.

### C6.1 Exact growing partition, and a safe JOINT cut for actual opposite-sign families

Set z=log Y, N=floor(2Y), a_z(d)=product of primes p<=z dividing squarefree d. For mu(d)!=0 the factorization d=a b with a=a_z(d), a|P_z=product_(p<=z)p, gcd(b,P_z)=1 is unique, with mu(d)=mu(a)mu(b); conversely any squarefree b and such a with ab<=N yields one original coefficient, no duplication. Thus M5.2 is exact coefficient-by-coefficient even with the variable cutoff a>=sqrt Y. Zero coefficients are immaterial.

For fixed squarefree c1=46, c2=47, Q=2162, squarefree t coprime to Q, set A_i=a_z(c_i), M=max(A_1,A_2). The two actual coefficients are +mu(t)/(46t) and -mu(t)/(47t), and a_z(c_i t)=A_i a_z(t). To keep both terms at the critical pruning threshold one must use

    M a_z(t) < sqrt Y.                                    (C6.1)

It is false to apply a_z(t)<sqrt Y to the pair as if the fixed multipliers carried no small primes. For z>=47, M=47 and the two individual retain indicators differ exactly when sqrt Y/47 <= a_z(t) < sqrt Y/46. For other z use min/max(A_i), allowing empty interval. No requirement that the two actual kernel values be equal.

Let V be the accepted actual bounded compact null-subtracted kernel in manuscript (7.1). Set P(Y)=sum_(gcd(t,Q)=1) mu(t)/t [V(46t/Y)/46 - V(47t/Y)/47], with inactive terms zero by support. Define P_ind(Y) by keeping each term only if its own a_z(c_i t)<sqrt Y, and P_joint(Y) by keeping both or neither using C6.1. Then for every eps>0,

    |P-P_ind| + |P_ind-P_joint| = O_eps(Y^(-1/2+eps)).      (C6.2)

Proof: for any fixed c>0, theta>0, the sum over squarefree d<=2Y with a_z(d)>=c Y^theta of 1/d is O_(c,theta,eps)(Y^(-theta+eps)). Indeed partition d=ab, discard the coprimality and squarefree restrictions on b for the upper bound, and use sum_(b<=2Y/a)1/b <=1+log(2Y). For 0<delta<1 the remaining sum over a|P_z is at most (cY^theta)^(-1+delta) product_(p<=z)(1+p^(-delta)); the product is exp(O_delta((log Y)^(1-delta)))=Y^o(1) by comparison with all integers. Choose theta delta<eps/2. This re-derives M5.3 including a fixed multiplicative change in threshold. The first difference uses c=1, theta=1/2; for the second, any additionally dropped active d=c_i t has a_z(d)>=a_z(t)>=sqrt Y/M>=sqrt Y/47. The fixed pair classes are disjoint (even/odd), so their absolute weights are bounded by the stated sum times ||V||_infty. This proof also applies if a partner lies outside V support, and to any fixed finite disjoint template of squarefree multipliers with common coprime t, replacing 47 by their maximum. It is not a uniform assertion for a growing template.

### C6.2 What this pays, and what it cannot pay

CONE_ENERGY C5.1 gives, initially Re s>0, the bilateral log-time Laplace transform of P(e^T) as

    [(46^(-1-s)-47^(-1-s))/prod_(p|Q)(1-p^(-1-s))]
    * Vhat(s)/zeta(1+s).

The finite multiplier is nonzero on Re s>-1: the numerator factors as 46^(-1-s)[1-(47/46)^(-1-s)] and the second term inside brackets has modulus <1. The denominator factors are similarly nonzero. The manuscript already establishes that Vhat(s)/zeta(1+s) retains shifted nontrivial zero poles. Consequently by C6.2 the SAME poles at s=rho-1 with Re rho>1/2 (if any) survive both growing-pruned versions: each error transform on T>=log(e^2) is holomorphic for Re s>-1/2 by absolute locally uniform convergence, choosing eps smaller than the distance from a compact subset to the boundary. Finite prehistory is entire (support bounded below), or one can define P_ind and P_joint equal to P at small Y. Analytic error cannot cancel a pole. No assertion about poles on the boundary or to its left. The proof works with the actual V, not an artificial wave model.

Thus restoring complete paired families costs only an already paid critical-size sector, but that restoration does not give a new zero-exclusion mechanism. Bounding the remaining complete pair alone at the desired rate still requires genuine cancellation; changing the order of growing small-prime pruning and fixed-multiplier grouping does not shift the possible off-line poles. This is a new compatibility statement for the M5 growing cut and the C5 fixed-pair obstruction, not an independent RH proof, a novel zero-free region, or a prohibition on cross-family cancellation. The full residual still requires its signed cross-family estimate.

### Actual exact finite certificate (JavaScript sandbox; reproduce in Node.js)

The direct squarefree entries use sieve mu checked against trial factors and the small part from trial factors. The grouped entries independently enumerate smooth squarefree products and coprime rough b. The pair tests compare actual entries rather than hypothetical signs. In addition to actual z=floor(log Y), deliberately larger integer z values stress both 23 and 47 regimes without claiming actual Y>=exp(47) was tested. All integer products fit exactly within JavaScript's safe integer range for the declared bounds. No numerical approximation to V, no CI/native test, no empirical evidence of asymptotic cancellation.

```javascript
function certify(){
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const N=65536, mu=new Int8Array(N+1).fill(1), lpf=new Int32Array(N+1),pr=[];
 mu[0]=0;
 for(let p=2;p<=N;p++)if(!lpf[p]){pr.push(p);for(let n=p;n<=N;n+=p){lpf[n]=p;mu[n]*=-1}for(let n=p*p;n<=N;n+=p*p)mu[n]=0}
 const factor=n=>{let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++}a.push([p,k])}if(n>1)a.push([n,1]);return a};
 const fs=Array.from({length:N+1},(_,n)=>n?factor(n):[]);
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let cases=0,actualCases=0,entries=0,roughChecks=0,excluded=0,pairChecks=0,mismatches=0,actualMismatch=0,wrongShared=0,wrongSign=0,jointDropped=0;
 for(const Y of [64,127,256,511,1024,2048,4096,8192,16384,32768]){
  const H=2*Y,actual=Math.floor(Math.log(Y));
  for(const z of new Set([2,5,actual,23,47,67])){
   cases++;if(z===actual)actualCases++;
   const aPart=d=>fs[d].reduce((a,[p,k])=>p<=z?a*p**k:a,1);
   const direct=new Map();
   for(let d=1;d<=H;d++)if(mu[d]){
    const f=fs[d];assert(f.every(([p,k])=>k===1)&&mu[d]===(-1)**f.length,"independent factor");
    const a=aPart(d),b=d/a;direct.set(d,[a,b,mu[d],a*a>=Y]);entries++;if(a*a>=Y)excluded++;
   }
   const as=[1];for(const p of pr){if(p>z)break;const L=as.length;for(let i=0;i<L;i++)if(as[i]*p<=H)as.push(as[i]*p)}
   const grouped=new Map();
   for(let b=1;b<=H;b++){
    if(!mu[b]||pr.some(p=>p<=z&&b%p===0))continue;
    roughChecks++;
    for(const a of as){if(a*b>H)continue;let d=a*b;assert(!grouped.has(d),"duplicate");grouped.set(d,[a,b,mu[a]*mu[b],a*a>=Y])}
   }
   assert(grouped.size===direct.size,"size");
   for(const [d,v] of direct)assert(String(v)===String(grouped.get(d)),"grouped entry");
   const A=aPart(46),B=aPart(47),M=Math.max(A,B);
   for(let t=1;47*t<=H;t++)if(mu[t]&&gcd(t,2162)===1){
    const a=aPart(t),u=direct.get(46*t),v=direct.get(47*t);
    assert(u&&v&&u[0]===A*a&&v[0]===B*a&&u[2]===mu[t]&&v[2]===-mu[t],"pair");pairChecks++;
    const keep1=!u[3],keep2=!v[3],joint=M*M*a*a<Y;
    assert(joint===(keep1&&keep2),"joint threshold");
    if(keep1!==keep2){mismatches++;if(z===actual)actualMismatch++;assert(M*M*a*a>=Y,"mismatch lower");}
    if(!joint){jointDropped++;assert(47*47*a*a>=Y,"paid support");}
    if(joint!==(a*a<Y))wrongShared++;
    if(v[2]===-u[2])wrongSign++;
   }
  }
 }
 assert(mismatches>0&&wrongShared>0&&wrongSign===pairChecks,"controls");
 return {cases,actualCases,entries,roughChecks,excluded,pairChecks,mismatches,actualMismatch,wrongShared,wrongSign,jointDropped};
}
console.log(JSON.stringify(certify()));
```

Actual executed output:
```json
{"cases":59,"actualCases":10,"entries":477376,"roughChecks":171259,"excluded":29063,"pairChecks":6374,"mismatches":474,"actualMismatch":7,"wrongShared":1197,"wrongSign":6374,"jointDropped":1762}
```
All assertions completed. Counts are comparisons across tested horizons and z, not unique integers. wrongSign counts the pairs for which deliberately making the signs equal would be wrong. The 7 actualMismatch cases use actual z; the remaining stress cases do not purport to be at the large-Y asymptotic. No failures of correct identities.

## RESUME HERE (C6)
G1 OPEN. M5.2 exact grouping and C4's signed pair now independently checked at finite horizons; C6.2 and its pole consequence pending independent review. The next single action: certify a proposed genuinely growing multiplier grouping that changes the full signed residual, with an explicit uniform dependence on maximum multiplier and the actual V; do not promote a fixed-template rearrangement to a decay mechanism. Coordinate with Cone Energy on the complementary Q-divisor classes and Arithmetic Spectrum on A8 beyond-all-orders remainder. No prior project, other lane, gate, workflow or schedule changed.


## C7 — 2026-12-01: independent physics control, conservative logarithmic-delay interferometer

Status: exact model-level spectral obstruction, executed finite numerical check, no external empirical validation or RH implication. Physics-first directive supersedes G1 arithmetic tasks. Manager handoff in this owned file; do not modify BOARD or other lanes. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630, CERTIFICATION C6 d98a3187c042a19592001783e8b1e1c27eb8f15c, URT_SPIRALS 787486a0b0a6593dd3365dd288f0b3628e8d5ba8, SPIRAL_INTERACTIONS 254efb9fb6cdfb9ad74929c248ee520b61f9c001, SCATTERING 8208cbcd193a9fe2079925d006446ac4ecccf601 and current SPIRAL_COMPUTATION graded-string control. Earlier raw spiral transcripts not recovered; current user prompt and manager ledger used, no old arithmetic premise imported. Distinct from peer's graded string: here two discrete causal delays and exact coherent unitary feedback, not a continuous variable-density wave equation. No prime/zeta inputs or fit, no use of Cathedral gates.

### Physical hypothesis and independent dynamics

Could local conservative wave splitting plus logarithmic propagation lengths, with a golden partition, produce a zeta-like resonance spectrum spontaneously? Test a closed two-loop ideal lossless waveguide with fixed 50:50 orthogonal scattering junction S = [[1,-1],[1,1]]/sqrt(2). Independently set the two positive flight times tau_1=-tau_0 log r and tau_2=-tau_0 log(1-r), 0<r<1. This is a hypothesized geometric rule (e.g. lengths v tau_i for a common speed v), NOT a law derived from measured physics. tau_0 has dimensions seconds; dimensionless frequency w=physical angular frequency times tau_0. Set a=tau_1/tau_0, b=tau_2/tau_0, D=diag(a,b). With convention exp(-i omega t), delayed signals acquire exp(i omega tau). Local junction rotates the two incoming complex amplitudes. U(w)=diag(exp(iwa), exp(iwb)) S. U*U=I exactly for real w. Energy/flux is conserved at the junction and there is no gain, dissipation or acausal delay. In the time-domain flux-normalized waveguide, total stored energy proportional to sum of integrals of |outgoing amplitude(t-u)|² over each flight interval is conserved: its derivative is outgoing total instantaneous flux minus incoming total flux, zero by S. The dimensionless frequency scale is arbitrary until tau_0 is physically fixed; the recurrence and count comparisons below are invariant statements.

### Exact two-loop spectrum and nulls

The resonance condition det(I-U)=0 reduces after removing the nonzero phase exp(iw(a+b)/2) to

    cos(A w) = (1/sqrt(2)) cos(B w),  A=(a+b)/2, B=(a-b)/2.  (C7.1)

Since A>|B|, every interval (k pi/A,(k+1) pi/A), k>=0, has a root (opposite signs at ends). At every root |sin(Aw)|>=1/sqrt(2), hence the derivative of the LHS-minus-RHS has sign -sin(Aw) since A>|B|. All roots in the same interval are transverse with the same derivative sign, so there can be only one (successive transverse roots must alternate). Thus the count N(W) of positive dimensionless resonances <=W satisfies |N(W)-AW/pi|<=1 for every W. No statistical assumption.

For r=1/phi, 1-r=r², hence b=2a and U(w+2pi/a)=U(w). There are exactly three positive roots per period (count half-open intervals, endpoints not resonances). But for EVERY integer m>=1, the unique r in (0,1) satisfying r+r^m=1 gives b=ma and precisely m+1 roots per period 2pi/a. Golden recurrence is therefore an ordinary commensurate-delay effect, not a unique physical selection law. Its spectrum is periodic and of linear density, unlike the leading W log W density of positive zeta-zero ordinates. Generic incommensurate splits also have linear density. No particular frequency comparison to zeta zeros is made. Controls: equal split, m=3 and m=4 alternative commensurate partitions, golden+0.001, power-law split r=1/(1+2^(-alpha)) with alpha=.5,1,2, and 16 seeded random geometry splits uniform on [.52,.90). Same scattering and units for all. No prime-based lengths or zeta amplitudes; no parameter optimized.

### General obstruction (model-level, no literature originality claim)

For ANY fixed finite d-channel closed lossless delay network with frequency-independent unitary junction S and positive dimensionless flight times a_j, let U(w)=exp(iw D) S, D=diag(a_j). Unwrapped continuous eigenphases theta_j(w) can be taken piecewise analytic on each compact real interval: locally avoid a spectral cut by choosing a branch of the matrix logarithm and use the ordinary analytic Hermitian eigenvalue theorem, then patch the labels continuously. At simple eigenvalues Uv=exp(i theta)v, differentiation and U'=iDU give theta'=v*Dv in [min a_j,max a_j]. At a multiple eigenvalue the first derivatives of the split phases are eigenvalues of the compression of D to that eigenspace, obtained by differentiating the eigenvector equation and projecting onto that eigenspace; the same positive bounds apply. Thus all phases strictly increase; there are no reverse crossings of 1. The sum of their unwrapped increments equals w tr(D) by det U(w)=exp(iw tr D)det S and continuity (subtract at zero). Counting crossings of each phase through 2pi Z on (0,W], with multiplicity, differs from its increment divided by 2pi by <1. Therefore

    |N(W) - W sum_j a_j/(2pi)| <= d.                       (C7.2)

This includes arbitrary unitary mixing, not merely the chosen 2-loop scattering. The physical prediction is linear resonance density determined by total fixed flight time (in physical angular frequency, coefficient sum tau_j/(2pi)), regardless of golden or random topology in this class. Consequently a fixed finite nondispersive passive network of this type cannot produce the zeta-zero counting law under a fixed linear frequency identification: Riemann-von Mangoldt has leading term W log W/(2pi) (classical comparison, already used in SCATTERING S5). A finite model could still fit a limited band, but that is not independent emergence. To evade this obstruction one needs physically justified frequency-dependent active volume/number of paths, dispersion, or infinite geometry, not simply a different fixed split or unitary S. This is not a general no-go for all physical systems or for the user's fundamental-law hypothesis. If comparing a frequency-dependent S the positivity derivative proof would need a new premise. It also does not exclude logarithmic time as an independent geometric coordinate.

### Reproduction (executed JavaScript V8, 64 energy-flux checks per model, no CI or native Lean claim)

Bisection on the provably complete brackets avoids FFT spectral leakage, missed modes or peak picking. Count checks at W=100,500,2000; residual threshold 1e-9 and energy error threshold 1e-12 are numerical controls only. Recurrence diagnostic is RMS[(w_(j+k)-w_j-P)/P], P=2pi/a; k=3 is golden-pattern test, own k=m+1 for commensurate models. This is not a random phase control for zeta: it is random geometry at fixed conservative junction. The actual executed output below contains all 24 model results. Only this sandbox execution is claimed; no physical measurements.

```javascript
function experiment(){
 const c=Math.SQRT1_2, pi=Math.PI, H=[100,500,2000];
 let state=246813579;
 function random(){state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296}
 function fraction(m){let l=.5,h=1;for(let j=0;j<55;j++){let x=(l+h)/2;if(x+x**m>1)h=x;else l=x}return (l+h)/2}
 function model(label,r,m=null){
  let a=-Math.log(r),b=-Math.log1p(-r),A=(a+b)/2,B=(a-b)/2;
  const f=w=>Math.cos(A*w)-c*Math.cos(B*w);
  let roots=[],res=0,unit=0;
  for(let k=0;k<Math.ceil(A*H[2]/pi);k++){
   let l=k*pi/A,h=(k+1)*pi/A,fl=f(l);
   if(fl*f(h)>=0)throw Error("bracket");
   for(let j=0;j<48;j++){let x=(l+h)/2;if((f(x)>0)===(fl>0))l=x;else h=x}
   let w=(l+h)/2;
   res=Math.max(res,Math.abs(f(w)));
   if(w<=H[2])roots.push(w);
  }
  for(let k=0;k<64;k++){
   const w=H[2]*k/63,x=Math.sin(k+1),y=Math.cos(3*k+1),u=Math.cos(2*k+1),v=Math.sin(5*k+1);
   const x1=c*(x-u),y1=c*(y-v),u1=c*(x+u),v1=c*(y+v);
   const e1=Math.cos(w*a),s1=Math.sin(w*a),e2=Math.cos(w*b),s2=Math.sin(w*b);
   let out=(e1*x1-s1*y1)**2+(s1*x1+e1*y1)**2+(e2*u1-s2*v1)**2+(s2*u1+e2*v1)**2;
   unit=Math.max(unit,Math.abs(out-(x*x+y*y+u*u+v*v)));
  }
  const count=H.map(h=>roots.filter(w=>w<=h).length),density=A/pi;
  if(count.some((n,j)=>Math.abs(n-H[j]*density)>1.00000001)||res>1e-9||unit>1e-12)throw Error("validation");
  function recurrence(k){let P=2*pi/a,n=roots.length-k;if(n<=0)return null;return Math.sqrt(roots.slice(0,n).reduce((s,w,j)=>s+((roots[j+k]-w-P)/P)**2,0)/n)}
  return {label,r,delayRatio:b/a,count,density,maxCountError:Math.max(...count.map((n,j)=>Math.abs(n-H[j]*density))),golden3RecurrenceRMS:recurrence(3),ownRecurrenceRMS:m===null?null:recurrence(m+1),maxRootResidual:res,maxEnergyError:unit}
 }
 const phi=(1+Math.sqrt(5))/2;
 let results=[model("golden",1/phi,2),model("golden + 0.001",1/phi+.001),model("equal",.5,1),model("m=3",fraction(3),3),model("m=4",fraction(4),4)];
 for(const alpha of [.5,1,2])results.push(model("power-law alpha="+alpha,1/(1+2**(-alpha))));
 let controls=Array.from({length:16},(_,i)=>model("random "+i,.52+.38*random()));
 if(results[0].ownRecurrenceRMS>1e-10||results[3].ownRecurrenceRMS>1e-10||results[4].ownRecurrenceRMS>1e-10)throw Error("periodic control");
 return {H,results,randomControls:controls,random3Range:[Math.min(...controls.map(x=>x.golden3RecurrenceRMS)),Math.max(...controls.map(x=>x.golden3RecurrenceRMS))]};
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output:
```json
{
  "H": [
    100,
    500,
    2000
  ],
  "results": [
    {
      "label": "golden",
      "r": 0.6180339887498948,
      "delayRatio": 1.9999999999999993,
      "count": [
        23,
        115,
        460
      ],
      "density": 0.22976172189752483,
      "maxCountError": 0.47655620495032736,
      "golden3RecurrenceRMS": 1.2952828521737037e-14,
      "ownRecurrenceRMS": 1.2952828521737037e-14,
      "maxRootResidual": 2.674305086899076e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "golden + 0.001",
      "r": 0.6190339887498948,
      "delayRatio": 2.0122080476076682,
      "count": [
        23,
        115,
        460
      ],
      "density": 0.2299216313386345,
      "maxCountError": 0.1567373227310327,
      "golden3RecurrenceRMS": 0.0043282116576459665,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.6510738049267957e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "equal",
      "r": 0.5,
      "delayRatio": 1,
      "count": [
        22,
        111,
        441
      ],
      "density": 0.2206356001526516,
      "maxCountError": 0.6821999236742045,
      "golden3RecurrenceRMS": 0.5590169943749463,
      "ownRecurrenceRMS": 1.6183714884657404e-14,
      "maxRootResidual": 1.6053824936079764e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "m=3",
      "r": 0.6823278038280194,
      "delayRatio": 3.000000000000001,
      "count": [
        25,
        122,
        487
      ],
      "density": 0.2433447795361101,
      "maxCountError": 0.6655220463889897,
      "golden3RecurrenceRMS": 0.2585555386182339,
      "ownRecurrenceRMS": 1.0157397621416076e-14,
      "maxRootResidual": 2.7594593277058266e-13,
      "maxEnergyError": 1.7763568394002505e-15
    },
    {
      "label": "m=4",
      "r": 0.7244919590005157,
      "delayRatio": 4.000000000000002,
      "count": [
        26,
        128,
        513
      ],
      "density": 0.25646594857131316,
      "maxCountError": 0.3534051428686844,
      "golden3RecurrenceRMS": 0.4052925115344478,
      "ownRecurrenceRMS": 8.336651795048209e-15,
      "maxRootResidual": 3.0559957289276313e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "power-law alpha=0.5",
      "r": 0.585786437626905,
      "delayRatio": 1.6480433664788192,
      "count": [
        23,
        113,
        451
      ],
      "density": 0.22539102613142717,
      "maxCountError": 0.4608973868572832,
      "golden3RecurrenceRMS": 0.14315245031597681,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.3630489925929865e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "power-law alpha=1",
      "r": 0.6666666666666666,
      "delayRatio": 2.709511291351454,
      "count": [
        24,
        120,
        479
      ],
      "density": 0.23938135248973397,
      "maxCountError": 0.3093237551330219,
      "golden3RecurrenceRMS": 0.198523285834609,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.831623824306462e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "power-law alpha=2",
      "r": 0.8,
      "delayRatio": 7.2125674390107815,
      "count": [
        29,
        146,
        583
      ],
      "density": 0.2916643985741246,
      "maxCountError": 0.328797148249123,
      "golden3RecurrenceRMS": 0.635564973945835,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 3.46153661290316e-13,
      "maxEnergyError": 1.3322676295501878e-15
    }
  ],
  "randomControls": [
    {
      "label": "random 0",
      "r": 0.6863098730612547,
      "delayRatio": 3.079886894189058,
      "count": [
        24,
        122,
        489
      ],
      "density": 0.24442629102638555,
      "maxCountError": 0.4426291026385556,
      "golden3RecurrenceRMS": 0.2720166711062562,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.9148905511533485e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 1",
      "r": 0.5911631145281717,
      "delayRatio": 1.7015435771546734,
      "count": [
        23,
        113,
        452
      ],
      "density": 0.22601630355191982,
      "maxCountError": 0.3983696448080174,
      "golden3RecurrenceRMS": 0.11884873255525241,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.612979277394345e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "random 2",
      "r": 0.5529158347100019,
      "delayRatio": 1.3585505193359402,
      "count": [
        22,
        111,
        445
      ],
      "density": 0.22242824796693275,
      "maxCountError": 0.24282479669327373,
      "golden3RecurrenceRMS": 0.29352442130561607,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.287614542240135e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 3",
      "r": 0.6794764956692234,
      "delayRatio": 2.944367429286546,
      "count": [
        25,
        121,
        485
      ],
      "density": 0.24258910583761376,
      "maxCountError": 0.7410894162386228,
      "golden3RecurrenceRMS": 0.24681437783973798,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.9887203822909214e-13,
      "maxEnergyError": 1.1102230246251565e-15
    },
    {
      "label": "random 4",
      "r": 0.803659643707797,
      "delayRatio": 7.447661602010969,
      "count": [
        29,
        147,
        588
      ],
      "density": 0.293877221811959,
      "maxCountError": 0.38772218119590107,
      "golden3RecurrenceRMS": 0.6457976015264044,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 3.8556657866450905e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "random 5",
      "r": 0.8181485503679142,
      "delayRatio": 8.49261926131026,
      "count": [
        31,
        151,
        606
      ],
      "density": 0.30323417180973916,
      "maxCountError": 0.6765828190260841,
      "golden3RecurrenceRMS": 0.6844521894868393,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 3.691214001122489e-13,
      "maxEnergyError": 1.7763568394002505e-15
    },
    {
      "label": "random 6",
      "r": 0.8855069819651544,
      "delayRatio": 17.82345127883757,
      "count": [
        36,
        182,
        728
      ],
      "density": 0.3642796226481089,
      "maxCountError": 0.5592452962177958,
      "golden3RecurrenceRMS": 0.8406218312016198,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 6.658423812311298e-13,
      "maxEnergyError": 1.7763568394002505e-15
    },
    {
      "label": "random 7",
      "r": 0.5388613783242181,
      "delayRatio": 1.2519172473343863,
      "count": [
        22,
        111,
        443
      ],
      "density": 0.22159994327066385,
      "maxCountError": 0.2000283646680714,
      "golden3RecurrenceRMS": 0.35761470960031755,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.2057355941740298e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 8",
      "r": 0.6254609488043934,
      "delayRatio": 2.092754225531699,
      "count": [
        23,
        116,
        462
      ],
      "density": 0.23098564150871562,
      "maxCountError": 0.5071792456421917,
      "golden3RecurrenceRMS": 0.03185900336433845,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.4991120284312274e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "random 9",
      "r": 0.8555144626228139,
      "delayRatio": 12.396972730511639,
      "count": [
        33,
        166,
        665
      ],
      "density": 0.33273380330445546,
      "maxCountError": 0.4676066089109554,
      "golden3RecurrenceRMS": 0.7761909421996473,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.208056208516609e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 10",
      "r": 0.8806030689552427,
      "delayRatio": 16.715141072075216,
      "count": [
        36,
        179,
        717
      ],
      "density": 0.3584885646324176,
      "maxCountError": 0.24428231620879615,
      "golden3RecurrenceRMS": 0.8307017800489086,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.688782778179302e-13,
      "maxEnergyError": 1.3322676295501878e-15
    },
    {
      "label": "random 11",
      "r": 0.6330585549259559,
      "delayRatio": 2.192847229162893,
      "count": [
        23,
        116,
        465
      ],
      "density": 0.23232568829057448,
      "maxCountError": 0.348623418851048,
      "golden3RecurrenceRMS": 0.06393670061460102,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 2.653433028854124e-13,
      "maxEnergyError": 1.7763568394002505e-15
    },
    {
      "label": "random 12",
      "r": 0.8608439563121647,
      "delayRatio": 13.16159028663107,
      "count": [
        34,
        169,
        675
      ],
      "density": 0.3377270097412913,
      "maxCountError": 0.4540194825825665,
      "golden3RecurrenceRMS": 0.7882422266957669,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.846989559188387e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 13",
      "r": 0.8560863355686888,
      "delayRatio": 12.475808997270416,
      "count": [
        33,
        167,
        667
      ],
      "density": 0.3332586352330658,
      "maxCountError": 0.48272953386833706,
      "golden3RecurrenceRMS": 0.7775387086243264,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.306310946195936e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 14",
      "r": 0.8774183014221489,
      "delayRatio": 16.05073459650253,
      "count": [
        36,
        178,
        710
      ],
      "density": 0.3548755713681437,
      "maxCountError": 0.562214315928145,
      "golden3RecurrenceRMS": 0.8240771715291133,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.899725152858082e-13,
      "maxEnergyError": 8.881784197001252e-16
    },
    {
      "label": "random 15",
      "r": 0.8878805321501568,
      "delayRatio": 18.40082081925953,
      "count": [
        36,
        184,
        734
      ],
      "density": 0.36718770290343633,
      "maxCountError": 0.7187702903436346,
      "golden3RecurrenceRMS": 0.8453353451790306,
      "ownRecurrenceRMS": null,
      "maxRootResidual": 5.968558980384842e-13,
      "maxEnergyError": 8.881784197001252e-16
    }
  ],
  "random3Range": [
    0.03185900336433845,
    0.8453353451790306
  ]
}
```

Golden has 23,115,460 positive modes at the three cutoffs; its normalized three-gap recurrence residual is 1.30e-14. m=3,4 controls have own-period residuals 1.02e-14 and 8.34e-15, respectively; the golden+0.001 perturbation already gives three-gap recurrence residual 0.00433. Generic power-law control three-gap residuals span 0.143–0.636, seeded random splits span 0.0319–0.845. All agree with linear count within 1 and flux errors within 1e-12. This validates the discrete spectrum calculation, not empirical physics. The observed golden resonance has no privileged status once its commensurability is accounted for.

### RESUME HERE (C7)

Manager: model-level negative control, not a new fundamental physical discovery. Preserve this finite-network no-go when assessing branching-network experiments. Next single action for this lane: certify a physically independent growing-volume (frequency-accessible geometry) model, preferably a conservative waveguide with independently derived turning points, and test whether its mode count can obtain W log W **and** a nontrivial unfolded two-point statistic without prime/zeta data. Coordinate with Spiral Computation's planned fixed network return-length experiment; this lane owns verification of conservation and spectral-counting predictions rather than duplication of graph construction. No prior route, other owner, physical gate, workflow or schedule edited. User requested private checkpoint only for routine controls.

