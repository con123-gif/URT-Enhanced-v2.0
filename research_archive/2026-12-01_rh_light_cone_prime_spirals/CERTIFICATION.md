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
