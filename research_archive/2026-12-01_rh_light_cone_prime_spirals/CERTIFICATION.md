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



## C8 — independent PCE1/PCE2 conservation and gauge-response certification (2026-12-01)

Manager handoff: latest BOARD cb3bdd4483349350bda917e54c671865cfdcf591 assigns this lane independent reproduction of physical peer invariants, with a wrong-sign control. This takes precedence over C7's provisional growing-volume experiment; integration's OBLIGATIONS 96fd0099e07bae1a3457e449b5c17f258c20255c already tests growing transverse volume. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, research state 98b95e4879e9dd82606e0a7623229722d02de10b, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, CONE_ENERGY 7fa56a671886dd13dfbcb58d49c594a29f4dd926 (PCE1/PCE2), SPIRAL_COMPUTATION 7e1cdf4c6cf2e132b92e1f756a7e8aae53429089 and prior C7. User's latest physics-first directive controls; no Cathedral gates/workflows or old mathematics modified. Historical full conversation transcripts not re-retrieved. Prior PCE1 uses expm_multiply and PCE2 DOP853; here independent explicit RK4 with real-component local edge updates. No zeta values, primes or fitted constants.

Physical hypothesis: actual triangle flux (not shell count or arbitrary coordinate phase) changes early-time root intensity; dynamical local phase feedback must exchange rotor and wave energy with the canonical sign. Binary tree depth >=3, hopping J/sqrt(2) and sibling hopping J/2 with uniform phase theta; use J=1 frequency unit, t=J*t_physical. Carrier removed, so reported energy is reduced energy H_wave+K, in units J times unit action; restore common positive carrier if desired. For static fixed flux A Hermitian, m_k=(A^k)00; root probability = |sum_k (-it)^k m_k/k!|². To compute exact moments, each root-to-root walk has equal up/down tree steps; replace symmetric sqrt(1/2) tree factors by oriented 1 and 1/2 (diagonal similarity), and multiply every edge by 2. Sibling edges then carry z or z^-1 with z=e^(i theta). Integer Laurent-polynomial walk recurrence from root gives numerators over 2^k: m1=0, m2=4/4, m3=2(z+z^-1)/8, m4=36/16, m5=42(z+z^-1)/32, m6=(444+12(z²+z^-2))/64. Depth >=3 suffices since a closed walk of <=6 steps cannot reach deeper. In particular m6=105/16+(3/4)cos²(theta). The intensity coefficient at t^6 is -m6/360 -m2*m4/24 +m3²/36. Hence the first flux-dependent intensity term is

    P_root(t;theta)-P_root(t;pi/2) = (7/1440) cos²(theta) t^6 + O(t^8).

Even powers only since static Hermitian return probability is even in t. This is a concrete sixth-order time-domain prediction distinct from PCE1's third complex spectral moment; measure intensity only, no phase-sensitive detector needed. It is an exact model identity, not a newly established fundamental law or a new empirical result. Static tests reproduce PCE1's mean root intensity at theta=0,pi/2,pi, plus random sibling flux and pure gauge controls. Gauge transforms on every link change no root return.

For PCE2 put H_wave=sum_edges 2 Re(conj(a_u) g exp(i theta) a_v) plus real tree terms, K=sum p²/(2I), i a'=A(theta)a, theta'=p/I, p'=+2 Im(conj(a_u) g exp(i theta) a_v). Here I=1 in normalized units; canonical equations give H_wave'=-sum theta' 2 Im(bond), K' opposite, total energy conserved. Action is conserved for any theta(t) by Hermiticity. If the rotor force alone has incorrect sign, H_wave-K is instead conserved, and with root excitation initial reduced energy zero, H_wave+K=2K, an exact falsification control even while action stays conserved. At the first sibling pair a_u=a_v=-i J_tree t+O(t²); for real tree links the leading torque is 2g J_tree² sin(theta0)t², so phase shift = g J_tree² sin(theta0)t^4/(6I)+O(t^5), kinetic energy of that pair's rotor = 2g² J_tree^4 sin²(theta0)t^6/(9I)+O(t^7). Other rotors contribute at higher order to total kinetic energy for a binary root. This gives a short-time energy-transfer calibration independent of a long-run integrator. Gauge, phase-frozen, wrong-sign, binary and ternary randomized-flux controls were predeclared. The model's classical action is not an RH spectral parameter. No empirical device or CI/Lean execution.

### Reproduce (executed local JavaScript V8; assertions completed)
```javascript
function C8(){
 const pi=Math.PI, g0=.5;
 function moments(L){
  let N=2**(L+1)-1,edges=Array.from({length:N},()=>[]);
  for(let c=1;c<N;c++){let p=(c-1)>>1;edges[p].push([c,1,0]);edges[c].push([p,2,0]);}
  for(let u=1;u<N;u+=2){edges[u].push([u+1,1,1]);edges[u+1].push([u,1,-1]);}
  let x=new Map([["0,0",1]]), out=[];
  for(let k=1;k<=6;k++){let y=new Map();for(let [key,v] of x){let [i,z]=key.split(",").map(Number);for(let [j,w,d] of edges[i]){let h=`${j},${z+d}`;y.set(h,(y.get(h)||0)+v*w);}}x=y;out.push(Object.fromEntries([...x].filter(([s])=>s.startsWith("0,")).map(([s,v])=>[s.split(",")[1],v])));}
  return out;
 }
 let exact=moments(3);if(JSON.stringify(exact)!==JSON.stringify(moments(7))||exact[5]["0"]!==444||exact[5]["2"]!==12||exact[5]["-2"]!==12)throw Error("moments");
 function model(b,L,mode,seed,theta,stop,h,sampleEvery,gauge=false){
  const N=(b**(L+1)-1)/(b-1), E=[], J=1/Math.sqrt(b),g=b===2?.5:.25;
  let st=seed>>>0;function rng(){st=(Math.imul(st,1664525)+1013904223)>>>0;return st/4294967296}
  let chi=Array.from({length:N},()=>gauge?2*pi*rng():0);
  for(let c=1;c<N;c++){let p=Math.floor((c-1)/b);E.push([p,c,J,chi[p]-chi[c],-1]);}
  let q=[];
  for(let p=0;b*p+b<N;p++){
   let k=b===2?1:b;
   for(let i=0;i<k;i++){let u=b*p+1+i,v=b*p+1+(i+1)%b;let a=theta===null?2*pi*rng()-pi:theta;q.push(a);E.push([u,v,g,chi[u]-chi[v],q.length-1]);}
  }
  const M=q.length,D=2*N+2*M, y=new Float64Array(D);y[0]=1;q.forEach((z,i)=>y[2*N+i]=z);
  function evaluate(x,dx){
   if(dx)dx.fill(0);
   let H=0,K=0,action=0;
   for(let [u,v,w,a,l] of E){
    let th=a+(l<0?0:x[2*N+l]),c=w*Math.cos(th),s=w*Math.sin(th),ur=x[u],ui=x[N+u],vr=x[v],vi=x[N+v];
    let zr=c*vr-s*vi,zi=s*vr+c*vi;
    H+=2*(ur*zr+ui*zi);
    if(dx){dx[u]+=zi;dx[N+u]-=zr;dx[v]+=c*ui-s*ur;dx[N+v]-=c*ur+s*ui;
     if(l>=0&&mode!==0){dx[2*N+M+l]=mode*2*(ur*zi-ui*zr);dx[2*N+l]=x[2*N+M+l];}}
   }
   for(let i=0;i<N;i++)action+=x[i]**2+x[N+i]**2;
   for(let i=0;i<M;i++)K+=x[2*N+M+i]**2/2;
   return [H,K,action,x[0]**2+x[N]**2];
  }
  let k1=new Float64Array(D),k2=k1.slice(),k3=k1.slice(),k4=k1.slice(),tmp=k1.slice();
  let n=Math.round(stop/h),skip=Math.round(sampleEvery/h),maxN=0,maxE=0,maxWrong=0,ret=0,ct=0,maxK=0;
  for(let i=0;i<=n;i++){
   let [H,K,A,R]=evaluate(y);
   maxN=Math.max(maxN,Math.abs(A-1));maxE=Math.max(maxE,Math.abs(H+K));maxWrong=Math.max(maxWrong,Math.abs(H-K));maxK=Math.max(maxK,K);
   if(i%skip===0){ret+=R;ct++}
   if(i===n)break;
   evaluate(y,k1);for(let j=0;j<D;j++)tmp[j]=y[j]+h*k1[j]/2;
   evaluate(tmp,k2);for(let j=0;j<D;j++)tmp[j]=y[j]+h*k2[j]/2;
   evaluate(tmp,k3);for(let j=0;j<D;j++)tmp[j]=y[j]+h*k3[j];
   evaluate(tmp,k4);for(let j=0;j<D;j++)y[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
  }
  let [H,K,A,R]=evaluate(y);
  return {b,L,mode,seed,theta,stop,h,meanRoot:ret/ct,root:R,actionError:maxN,energyError:maxE,wrongEnergyError:maxWrong,maxK,K,rootPhaseChange:y[2*N]-q[0]};
 }
 const frozen=[0,pi/2,pi,null].map(theta=>model(2,7,0,1201,theta,14,.005,.05));
 const fine=model(2,7,0,1201,pi/2,14,.0025,.05);
 const gauge=model(2,7,0,1201,pi/2,14,.005,.05,true);
 if(Math.abs(frozen[0].meanRoot-.1698710834)>1e-7||Math.abs(frozen[1].meanRoot-.06510256492)>1e-7||Math.abs(frozen[2].meanRoot-frozen[0].meanRoot)>1e-9||Math.abs(gauge.meanRoot-frozen[1].meanRoot)>1e-9)throw Error("PCE1");
 const short=[.1,.2,.4].map(t=>{let a=model(2,3,0,1201,0,t,.00025,t),b=model(2,3,0,1201,pi/2,t,.00025,t);return [t,(a.root-b.root)/t**6,7/1440]});
 const dynamic=[];
 for(let b of [2,3])for(let seed of [1201,1202,1203,1204])for(let mode of [0,1,-1])dynamic.push(model(b,3,mode,seed,null,6,.0025,.05));
 let d=dynamic.find(x=>x.mode===1&&x.b===2),df=model(2,3,1,d.seed,null,6,.00125,.05);
 for(let x of [...frozen,fine,gauge,...dynamic,df]){if(x.actionError>1e-7)throw Error("action");if(x.mode!==-1&&x.energyError>1e-7)throw Error("energy");if(x.mode===-1&&(x.wrongEnergyError>1e-7||Math.abs(x.energyError-2*x.maxK)>1e-7||x.energyError<1e-3))throw Error("wrong sign");}
 const early=[.05,.1,.2].map(t=>{let a=model(2,3,1,1201,pi/3,t,.00025,t);let th=pi/3;return {t,phaseRatio:a.rootPhaseChange/(g0*.5*Math.sin(th)*t**4/6),kineticRatio:a.K/(2*g0**2*.25*Math.sin(th)**2*t**6/9)}});
 return {exact,frozen,fineDelta:Math.abs(fine.meanRoot-frozen[1].meanRoot),gaugeDelta:Math.abs(gauge.meanRoot-frozen[1].meanRoot),short,dynamic,dynamicFineDelta:Math.abs(df.meanRoot-d.meanRoot),early};
}
console.log(JSON.stringify(C8(),null,2));
```

Actual output (full reproducible values):
```json
{
  "exact": [
    {},
    {
      "0": 4
    },
    {
      "1": 2,
      "-1": 2
    },
    {
      "0": 36
    },
    {
      "1": 42,
      "-1": 42
    },
    {
      "0": 444,
      "2": 12,
      "-2": 12
    }
  ],
  "frozen": [
    {
      "b": 2,
      "L": 7,
      "mode": 0,
      "seed": 1201,
      "theta": 0,
      "stop": 14,
      "h": 0.005,
      "meanRoot": 0.16987108336627418,
      "root": 0.05831678117075431,
      "actionError": 4.444111745272039e-12,
      "energyError": 7.460082031285342e-12,
      "wrongEnergyError": 7.460082031285342e-12,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 7,
      "mode": 0,
      "seed": 1201,
      "theta": 1.5707963267948966,
      "stop": 14,
      "h": 0.005,
      "meanRoot": 0.06510256492310311,
      "root": 0.0046713554166934,
      "actionError": 3.98825417136095e-12,
      "energyError": 4.5706722543203785e-28,
      "wrongEnergyError": 4.5706722543203785e-28,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 7,
      "mode": 0,
      "seed": 1201,
      "theta": 3.141592653589793,
      "stop": 14,
      "h": 0.005,
      "meanRoot": 0.16987108336627413,
      "root": 0.058316781170754256,
      "actionError": 4.446665258228677e-12,
      "energyError": 7.460217773397337e-12,
      "wrongEnergyError": 7.460217773397337e-12,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 7,
      "mode": 0,
      "seed": 1201,
      "theta": null,
      "stop": 14,
      "h": 0.005,
      "meanRoot": 0.0657231989689893,
      "root": 0.006655648783797442,
      "actionError": 3.966049710868447e-12,
      "energyError": 5.638367377158726e-13,
      "wrongEnergyError": 5.638367377158726e-13,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    }
  ],
  "fineDelta": 7.755462938519031e-13,
  "gaugeDelta": 1.3877787807814457e-17,
  "short": [
    [
      0.1,
      0.004838832778908396,
      0.004861111111111111
    ],
    [
      0.2,
      0.004772583328538358,
      0.004861111111111111
    ],
    [
      0.4,
      0.004515909242391737,
      0.004861111111111111
    ]
  ],
  "dynamic": [
    {
      "b": 2,
      "L": 3,
      "mode": 0,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.1759219411101096,
      "root": 0.012187358957358795,
      "actionError": 5.229150445984487e-14,
      "energyError": 7.743805596760467e-15,
      "wrongEnergyError": 7.743805596760467e-15,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 3,
      "mode": 1,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.1762963063486417,
      "root": 0.03045694817811699,
      "actionError": 2.7422508708241367e-14,
      "energyError": 2.395098008811658e-13,
      "wrongEnergyError": 0.10039996450697725,
      "maxK": 0.0501999822534298,
      "K": 0.028782162609296575,
      "rootPhaseChange": 0.9907943069739775
    },
    {
      "b": 2,
      "L": 3,
      "mode": -1,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.18591854460208085,
      "root": 0.021165318226843574,
      "actionError": 7.127631818093505e-14,
      "energyError": 0.10236686489355726,
      "wrongEnergyError": 2.3783752745032416e-13,
      "maxK": 0.051183432446727586,
      "K": 0.041410396830464304,
      "rootPhaseChange": -0.9517039970238973
    },
    {
      "b": 2,
      "L": 3,
      "mode": 0,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.18427205400173394,
      "root": 0.013488128052270431,
      "actionError": 5.595524044110789e-14,
      "energyError": 1.9071549894889017e-14,
      "wrongEnergyError": 1.9071549894889017e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 3,
      "mode": 1,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.17839980697226726,
      "root": 0.0073818407565850695,
      "actionError": 5.240252676230739e-14,
      "energyError": 2.071537386072464e-13,
      "wrongEnergyError": 0.07764008948803144,
      "maxK": 0.038820044743915316,
      "K": 0.038820044743915316,
      "rootPhaseChange": 0.9704014156133716
    },
    {
      "b": 2,
      "L": 3,
      "mode": -1,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.1957271366384551,
      "root": 0.03735078062348998,
      "actionError": 6.195044477408373e-14,
      "energyError": 0.0597535758374263,
      "wrongEnergyError": 1.7475604296990355e-13,
      "maxK": 0.02987678791862603,
      "K": 0.02987678791862603,
      "rootPhaseChange": -0.8892596529677319
    },
    {
      "b": 2,
      "L": 3,
      "mode": 0,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.2007035194957516,
      "root": 0.03139502760236702,
      "actionError": 5.5067062021407764e-14,
      "energyError": 4.121442770399497e-14,
      "wrongEnergyError": 4.121442770399497e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 3,
      "mode": 1,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.19881240670458486,
      "root": 0.03215833812377496,
      "actionError": 5.950795411990839e-14,
      "energyError": 3.0472846468398984e-13,
      "wrongEnergyError": 0.10205076066399116,
      "maxK": 0.051025380331864996,
      "K": 0.051025380331864996,
      "rootPhaseChange": 1.135658191758623
    },
    {
      "b": 2,
      "L": 3,
      "mode": -1,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20868586286750743,
      "root": 0.035346700454808935,
      "actionError": 5.1514348342607263e-14,
      "energyError": 0.07963220217563688,
      "wrongEnergyError": 9.964945535401171e-14,
      "maxK": 0.03981610108780894,
      "K": 0.029513518521796834,
      "rootPhaseChange": -1.0112378944668456
    },
    {
      "b": 2,
      "L": 3,
      "mode": 0,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.16304069355987807,
      "root": 0.0009560256314363256,
      "actionError": 5.4289905904170155e-14,
      "energyError": 3.044786645034492e-14,
      "wrongEnergyError": 3.044786645034492e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 2,
      "L": 3,
      "mode": 1,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.16062329782392726,
      "root": 0.0006152637417375305,
      "actionError": 5.3734794391857577e-14,
      "energyError": 1.609302968663684e-13,
      "wrongEnergyError": 0.0612997918854853,
      "maxK": 0.030649895942715267,
      "K": 0.02406749437465743,
      "rootPhaseChange": 0.8839268522014381
    },
    {
      "b": 2,
      "L": 3,
      "mode": -1,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.1696162096432682,
      "root": 0.004248312631752184,
      "actionError": 4.6407322429331543e-14,
      "energyError": 0.05782770948371251,
      "wrongEnergyError": 1.2620460232426467e-13,
      "maxK": 0.0289138547418464,
      "K": 0.019488863031261933,
      "rootPhaseChange": -0.8197955720424002
    },
    {
      "b": 3,
      "L": 3,
      "mode": 0,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20184310691381513,
      "root": 0.09928338548791833,
      "actionError": 5.007105841059456e-14,
      "energyError": 1.2818088604427125e-14,
      "wrongEnergyError": 1.2818088604427125e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 3,
      "L": 3,
      "mode": 1,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20334151282340937,
      "root": 0.10412741790661312,
      "actionError": 4.873879078104437e-14,
      "energyError": 7.681355551625302e-14,
      "wrongEnergyError": 0.04279842401601096,
      "maxK": 0.021399212007967877,
      "K": 0.021399212007967877,
      "rootPhaseChange": 0.3290145036273515
    },
    {
      "b": 3,
      "L": 3,
      "mode": -1,
      "seed": 1201,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.2016087896766909,
      "root": 0.10005711897046567,
      "actionError": 5.051514762044462e-14,
      "energyError": 0.051575151272925224,
      "wrongEnergyError": 1.290079154614432e-13,
      "maxK": 0.025787575636398358,
      "K": 0.025787575636398358,
      "rootPhaseChange": -0.32144321363298856
    },
    {
      "b": 3,
      "L": 3,
      "mode": 0,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.2043654468634197,
      "root": 0.11550133102514341,
      "actionError": 4.674038933671909e-14,
      "energyError": 1.6601303665098044e-15,
      "wrongEnergyError": 1.6601303665098044e-15,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 3,
      "L": 3,
      "mode": 1,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20378551934904537,
      "root": 0.11265010219165589,
      "actionError": 4.618527782440651e-14,
      "energyError": 1.1089740237224532e-13,
      "wrongEnergyError": 0.060737319683131355,
      "maxK": 0.030368659841510572,
      "K": 0.030368659841510572,
      "rootPhaseChange": 0.27296661251006427
    },
    {
      "b": 3,
      "L": 3,
      "mode": -1,
      "seed": 1202,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20564225118643958,
      "root": 0.12125253940394261,
      "actionError": 4.951594689828198e-14,
      "energyError": 0.060051263712673136,
      "wrongEnergyError": 1.188424358922191e-13,
      "maxK": 0.030025631856277588,
      "K": 0.030025631856277588,
      "rootPhaseChange": -0.2701139364951882
    },
    {
      "b": 3,
      "L": 3,
      "mode": 0,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.2371650055141745,
      "root": 0.15712226798347953,
      "actionError": 5.218048215738236e-14,
      "energyError": 4.6015274923760785e-14,
      "wrongEnergyError": 4.6015274923760785e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 3,
      "L": 3,
      "mode": 1,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.23473953287104718,
      "root": 0.15097942092716726,
      "actionError": 5.517808432387028e-14,
      "energyError": 1.1332601523861285e-13,
      "wrongEnergyError": 0.031769078662276906,
      "maxK": 0.01588453933108182,
      "K": 0.01588453933108182,
      "rootPhaseChange": 0.3503126046649294
    },
    {
      "b": 3,
      "L": 3,
      "mode": -1,
      "seed": 1203,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.24001458391848562,
      "root": 0.1657977727914821,
      "actionError": 4.9404924595819466e-14,
      "energyError": 0.03189223903521123,
      "wrongEnergyError": 1.8465697720904117e-14,
      "maxK": 0.01594611951760145,
      "K": 0.01594611951760145,
      "rootPhaseChange": -0.34336188838186243
    },
    {
      "b": 3,
      "L": 3,
      "mode": 0,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20489883949430795,
      "root": 0.06507061971138395,
      "actionError": 4.9404924595819466e-14,
      "energyError": 1.6747887798818084e-14,
      "wrongEnergyError": 1.6747887798818084e-14,
      "maxK": 0,
      "K": 0,
      "rootPhaseChange": 0
    },
    {
      "b": 3,
      "L": 3,
      "mode": 1,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20332751570083354,
      "root": 0.0633671788565657,
      "actionError": 4.796163466380676e-14,
      "energyError": 1.0358033875057515e-13,
      "wrongEnergyError": 0.04592424306368066,
      "maxK": 0.02296212153181008,
      "K": 0.022399519860765098,
      "rootPhaseChange": 0.4470511793687295
    },
    {
      "b": 3,
      "L": 3,
      "mode": -1,
      "seed": 1204,
      "theta": null,
      "stop": 6,
      "h": 0.0025,
      "meanRoot": 0.20856934804934527,
      "root": 0.07599018734748723,
      "actionError": 5.1736392947532295e-14,
      "energyError": 0.047051840319033075,
      "wrongEnergyError": 6.895525817007808e-14,
      "maxK": 0.02352592015948675,
      "K": 0.02352592015948675,
      "rootPhaseChange": -0.405045922601469
    }
  ],
  "dynamicFineDelta": 1.7763568394002505e-15,
  "early": [
    {
      "t": 0.05,
      "phaseRatio": 0.9991879120339101,
      "kineticRatio": 0.9975656849729576
    },
    {
      "t": 0.1,
      "phaseRatio": 0.9967565183209208,
      "kineticRatio": 0.9903008186199742
    },
    {
      "t": 0.2,
      "phaseRatio": 0.9871037952064733,
      "kineticRatio": 0.9618041757043909
    }
  ]
}
```

Interpretation: exact moment result and independent time integrator establish a non-arithmetic flux response and conservation sign test in this finite model. They reproduce and extend the peer's local model, not a significant discovery of RH as physical law. Random control is a finite small ensemble; no asymptotic physical inference. P1 remains OPEN.

RESUME HERE: manager audit C8's sixth-order intensity coefficient and canonical-sign negative control. Next lane task: certify independently specified conservative nonlattice physical model with a spectral observable beyond density, once a concrete peer generator is available; otherwise derive a predeclared controlled wave propagation test. Do not repeat generic half-exponent or abstract RH equivalents. No competing board edits, schedules, protected workflows or physical gates changed. Routine private checkpoint only.


## C9 — independent finite-element reproduction of manager P-M2 (2026-12-01)
Physics hypothesis: natural local logarithmic confinement yields a discrete multiplicative resonance network without arithmetic inputs. This is the manager's explicit next assignment, BOARD.md blob 0c6a06e0ce52d043476fe82101604c65c40ab082. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, LOG_TIME.md aa7c77ffd1ddcb6224ae408da37997b9e057b692 (L12 already establishes homogeneous local momentum obstruction, not repeated). Prior C8 preserved. No Cathedral gates or other lanes modified.

Independent discretization: half-line H/E0=-d²/dx²/2 + log(1+x²)/2, Dirichlet at zero and finite L. E0=hbar²/(m l0²), x in units l0, frequency unit E0/hbar and tau=384 dimensionless. Continuous operator is positive self-adjoint under the Dirichlet form. Uniform piecewise linear finite elements with consistent mass diag 2h/3, offdiag h/6, kinetic diag 1/h, offdiag -1/(2h), and three-point Gauss quadrature of potential hat products. Eigenvalues of K u=E M u located by LDL Sturm inertia of K-E M, not the manager's finite differences. Finite matrices symmetric, positive mass and potential; generalized Hamiltonian evolution i M du/dt=K u conserves u*Mu and u*Ku exactly. No time-evolution simulation claimed. 41 bisections from [0,10] each; floating-point brackets are NOT rigorous continuum enclosures. Potential quadrature not an exact Galerkin integration. L=600 and 800, h down to .0125, first 96 eigenvalues; same fixed diagnostics as PM2. Two independently prescribed references E1 and .5 log(2pi); reference is physical detuning for a 2-to-1 reaction, not a removable gauge. Prime labels used only for scoring. Ideal log(n) positive control, linear and square-root power controls, seeded sorted-uniform-log 32 random controls. Equal normalized matrix elements are a kinematic upper diagnostic only, no actual overlap computed.

Additional falsifiable prediction: even an adjustable *single* common reaction offset cannot place every true factor channel inside the half-power sinc² response at tau=384. If unshifted detunings d_ab=E_a+E_b-E_ab, shift r yields d_ab-r. Half-power requires |d_ab-r|<=2 x_half/tau, where x_half=1.391557378... is the first positive root of sinc²(x)=1/2; no later lobe reaches 1/2 (for x>=pi, 1/x²<=1/pi², first lobe strictly decreasing). Consequently max(d)-min(d)<=4 x_half/tau is necessary and sufficient for a common reference to put all matched channels within half power. No offset fitted. This is an exact criterion for the finite spectrum, numerically tested on independent meshes. A sufficiently small continuum spectral error would preserve the gap, but no rigorous continuum enclosure supplied. Actual factor mismatch spread and extremizing channels printed below. This extends PM2's two chosen-reference failure to an offset-independent diagnostic for the stipulated factor channels, not every possible accidental bright channel or every physical log trap.

Executed in JS tool sandbox, assertions passed; exact code and complete output:
```javascript
function C9(){
 const N=96,tau=384,pi=Math.PI,ln=Math.log,ref=.5*ln(2*pi);
 const labels=Array.from({length:N-1},(_,i)=>i+2),prime=c=>{for(let d=2;d*d<=c;d++)if(c%d===0)return false;return true;};
 function metrics(w){
  let pd=0,cb=0,np=0,nc=0,maxP=0,minC=1,matched=[];
  const sinc2=z=>Math.abs(z)<1e-10?1:(Math.sin(z)/z)**2;
  for(let c of labels){
   let max=0;
   for(let a=2;a<c;a++)for(let b=a;b<c;b++){
    const det=w[a-1]+w[b-1]-w[c-1];
    max=Math.max(max,sinc2(tau*det/2));
    if(a*b===c)matched.push({a,b,c,det});
   }
   if(prime(c)){np++;pd+=max<.5;maxP=Math.max(maxP,max);}
   else{nc++;cb+=max>=.5;minC=Math.min(minC,max);}
  }
  matched.sort((x,y)=>x.det-y.det);
  let m=matched.map(x=>Math.abs(x.det)).sort((a,b)=>a-b),j=m.length>>1;
  return {pd,cb,np,nc,medianAbs:m.length%2?m[j]:(m[j-1]+m[j])/2,maxAbs:m.at(-1),maxP,minC,range:matched.at(-1).det-matched[0].det,lo:matched[0],hi:matched.at(-1),factorCount:m.length};
 }
 function fem(h,L){
  let cells=Math.round(L/h),n=cells-1,diag=new Float64Array(n),off=new Float64Array(n-1);
  // Three-point Gauss-Legendre quadrature on each cell; integrate potential times hat products.
  const q=[.5*(1-Math.sqrt(3/5)),.5,.5*(1+Math.sqrt(3/5))], weights=[5/18,4/9,5/18];
  diag.fill(1/h);off.fill(-.5/h);
  for(let j=0;j<cells;j++){
   let a=0,b=0,c=0;
   for(let k=0;k<3;k++){let u=q[k],x=(j+u)*h,v=.5*Math.log1p(x*x)*weights[k]*h;a+=v*(1-u)**2;b+=v*u*(1-u);c+=v*u*u;}
   if(j>0)diag[j-1]+=a;
   if(j<cells-1)diag[j]+=c;
   if(j>0&&j<cells-1)off[j-1]+=b;
  }
  function count(E){
   let d=diag[0]-E*2*h/3,neg=d<0?1:0;
   if(Math.abs(d)<1e-250)d=-1e-250;
   for(let i=1;i<n;i++){
    let t=off[i-1]-E*h/6;
    d=diag[i]-E*2*h/3-t*t/d;
    if(Math.abs(d)<1e-250)d=-1e-250;
    if(d<0)neg++;
   }
   return neg;
  }
  if(count(0)!==0||count(10)<N)throw Error("bracket");
  let eig=[];
  for(let k=1;k<=N;k++){
   let l=0,r=10;
   for(let i=0;i<41;i++){let m=(l+r)/2;if(count(m)<k)l=m;else r=m;}
   eig.push((l+r)/2);
  }
  if(eig.some((x,i)=>i&&x<=eig[i-1]))throw Error("order");
  return eig;
 }
 let grids=[],prev=null,medium=null;
 for(let [h,L] of [[.1,600],[.05,600],[.025,600],[.0125,600],[.025,800]]){
  let e=fem(h,L);
  let d=prev?Math.max(...e.map((x,i)=>Math.abs(x-prev[i]))):null;
  if(h===.025&&L===600)medium=e;
  grids.push({h,L,first:e[0],last:e.at(-1),previousMaxDiff:d,domainDiff:L===800?Math.max(...e.map((x,i)=>Math.abs(x-medium[i]))):null,ground:metrics(e.map(x=>x-e[0])),weyl:metrics(e.map(x=>x-ref))});
  prev=e;
 }
 let seed=20261201;
 function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;}
 let random=[];
 for(let i=0;i<32;i++){let a=Array.from({length:N},()=>1+(N-1)*rnd()).sort((a,b)=>a-b);random.push(metrics(a.map(x=>ln(x/a[0]))));}
 let mean=k=>random.reduce((s,x)=>s+x[k],0)/random.length;
 let halfwidth=2*1.39155737825151/tau;
 const result={N,tau,ref,halfwidth,grids,ideal:metrics(Array.from({length:N},(_,i)=>ln(i+1))),linear:metrics(Array.from({length:N},(_,i)=>i*ln(N)/(N-1))),sqrt:metrics(Array.from({length:N},(_,i)=>(Math.sqrt(i+1)-1)*ln(N)/(Math.sqrt(N)-1))),random:{meanPrimeDark:mean("pd")/24,meanCompositeBright:mean("cb")/71},offsetImpossible:grids[3].weyl.range>2*halfwidth};
 if(result.ideal.pd!==24||result.ideal.cb!==71||!result.offsetImpossible)throw Error("control");
 if(grids[3].ground.pd!==grids[2].ground.pd||grids[3].ground.cb!==grids[2].ground.cb||grids[3].weyl.pd!==grids[2].weyl.pd||grids[3].weyl.cb!==grids[2].weyl.cb)throw Error("classification convergence");
 if(grids[4].domainDiff>1e-7)throw Error("domain convergence");
 return result;
}
console.log(JSON.stringify(C9(),null,2));
```
```json
{
  "N": 96,
  "tau": 384,
  "ref": 0.9189385332046727,
  "halfwidth": 0.0072476946783932815,
  "grids": [
    {
      "h": 0.1,
      "L": 600,
      "first": 0.9773732615690278,
      "last": 5.483476651559158,
      "previousMaxDiff": null,
      "domainDiff": null,
      "ground": {
        "pd": 10,
        "cb": 48,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.06062411476250418,
        "maxAbs": 0.06686626180908206,
        "maxP": 0.9998923003919638,
        "minC": 0.0014532488852083947,
        "range": 0.0317165352498705,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.06686626180908206
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": -0.03514972655921156
        },
        "factorCount": 138
      },
      "weyl": {
        "pd": 18,
        "cb": 53,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.0077296148742422854,
        "maxAbs": 0.02328500180514359,
        "maxP": 0.9491406849365599,
        "minC": 0.01335885055435288,
        "range": 0.03171653524987095,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.008431533444727357
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": 0.02328500180514359
        },
        "factorCount": 138
      }
    },
    {
      "h": 0.05,
      "L": 600,
      "first": 0.977109134944385,
      "last": 5.4825611671572005,
      "previousMaxDiff": 0.0009154844019576558,
      "domainDiff": null,
      "ground": {
        "pd": 10,
        "cb": 49,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.060907534257239604,
        "maxAbs": 0.06725946383085102,
        "maxP": 0.9999767934090735,
        "minC": 0.0015049783284224708,
        "range": 0.03206319428500137,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.06725946383085102
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": -0.035196269545849646
        },
        "factorCount": 138
      },
      "weyl": {
        "pd": 18,
        "cb": 53,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.008108492024839986,
        "maxAbs": 0.02297433219386269,
        "maxP": 0.9397058777536857,
        "minC": 0.019942414352136343,
        "range": 0.03206319428500182,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.009088862091139127
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": 0.02297433219386269
        },
        "factorCount": 138
      }
    },
    {
      "h": 0.025,
      "L": 600,
      "first": 0.9770430344838132,
      "last": 5.4823312921894285,
      "previousMaxDiff": 0.00022987496777204797,
      "domainDiff": null,
      "ground": {
        "pd": 10,
        "cb": 48,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.0609789031773289,
        "maxAbs": 0.06735798966928996,
        "maxP": 0.9999992326888183,
        "minC": 0.001517410921424512,
        "range": 0.03215014045508724,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.06735798966928996
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": -0.035207849214202724
        },
        "factorCount": 138
      },
      "weyl": {
        "pd": 18,
        "cb": 53,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.008067385363119906,
        "maxAbs": 0.02289665206493785,
        "maxP": 0.9484704058661486,
        "minC": 0.021823858365610904,
        "range": 0.032150140455087683,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.009253488390149833
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": 0.02289665206493785
        },
        "factorCount": 138
      }
    },
    {
      "h": 0.0125,
      "L": 600,
      "first": 0.9770265050633498,
      "last": 5.482273760296721,
      "previousMaxDiff": 0.000057531892707629595,
      "domainDiff": null,
      "ground": {
        "pd": 10,
        "cb": 48,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.060996752586106595,
        "maxAbs": 0.0673826351567186,
        "maxP": 0.9999947105977575,
        "minC": 0.0015204865405985207,
        "range": 0.032171894563362,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.0673826351567186
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": -0.035210740593356604
        },
        "factorCount": 138
      },
      "weyl": {
        "pd": 18,
        "cb": 53,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.008067474157124277,
        "maxAbs": 0.022877231265320486,
        "maxP": 0.9505621463518005,
        "minC": 0.022309305302553376,
        "range": 0.032171894563362446,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.00929466329804196
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": 0.022877231265320486
        },
        "factorCount": 138
      }
    },
    {
      "h": 0.025,
      "L": 800,
      "first": 0.9770430344838132,
      "last": 5.4823312921894285,
      "previousMaxDiff": 0.000057531892707629595,
      "domainDiff": 0,
      "ground": {
        "pd": 10,
        "cb": 48,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.0609789031773289,
        "maxAbs": 0.06735798966928996,
        "maxP": 0.9999992326888183,
        "minC": 0.001517410921424512,
        "range": 0.03215014045508724,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.06735798966928996
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": -0.035207849214202724
        },
        "factorCount": 138
      },
      "weyl": {
        "pd": 18,
        "cb": 53,
        "np": 24,
        "nc": 71,
        "medianAbs": 0.008067385363119906,
        "maxAbs": 0.02289665206493785,
        "maxP": 0.9484704058661486,
        "minC": 0.021823858365610904,
        "range": 0.032150140455087683,
        "lo": {
          "a": 8,
          "b": 8,
          "c": 64,
          "det": -0.009253488390149833
        },
        "hi": {
          "a": 2,
          "b": 2,
          "c": 4,
          "det": 0.02289665206493785
        },
        "factorCount": 138
      }
    }
  ],
  "ideal": {
    "pd": 24,
    "cb": 71,
    "np": 24,
    "nc": 71,
    "medianAbs": 0,
    "maxAbs": 8.881784197001252e-16,
    "maxP": 0.15312692528573107,
    "minC": 1,
    "range": 1.7763568394002505e-15,
    "lo": {
      "a": 2,
      "b": 28,
      "c": 56,
      "det": -8.881784197001252e-16
    },
    "hi": {
      "a": 3,
      "b": 22,
      "c": 66,
      "det": 8.881784197001252e-16
    },
    "factorCount": 138
  },
  "linear": {
    "pd": 1,
    "cb": 71,
    "np": 24,
    "nc": 71,
    "medianAbs": 1.7296477357141273,
    "maxAbs": 3.699524323610772,
    "maxP": 1,
    "minC": 1,
    "range": 3.6514785531742686,
    "lo": {
      "a": 8,
      "b": 12,
      "c": 96,
      "det": -3.699524323610772
    },
    "hi": {
      "a": 2,
      "b": 2,
      "c": 4,
      "det": -0.04804577043650353
    },
    "factorCount": 138
  },
  "sqrt": {
    "pd": 7,
    "cb": 66,
    "np": 24,
    "nc": 71,
    "medianAbs": 1.1980539154738854,
    "maxAbs": 2.3374003442456637,
    "maxP": 0.9999764623440173,
    "minC": 0.0038850591780127397,
    "range": 2.2483889786051576,
    "lo": {
      "a": 8,
      "b": 12,
      "c": 96,
      "det": -2.3374003442456637
    },
    "hi": {
      "a": 2,
      "b": 2,
      "c": 4,
      "det": -0.08901136564050594
    },
    "factorCount": 138
  },
  "random": {
    "meanPrimeDark": 0.3971354166666667,
    "meanCompositeBright": 0.7117077464788732
  },
  "offsetImpossible": true
}
```
Interpretation: fine-grid independent FE reproduces PM2 classification (ground 10/24 prime dark, 48/71 composite bright; Weyl 18/24, 53/71), despite distinct consistent mass and quadrature. Compare manager finest FD E1=.9770154845, E96=5.4822353916; FE convergence and domain extension above. The finite matched-channel offset obstruction is robust to measured mesh changes; this is a scoped numerical falsification, not physical validation or RH proof. No lab data, no zeta inputs, no universal no-go, no CI run or rigorous continuum bound. Status P1 OPEN; prior C8 not superseded.

RESUME HERE: manager audit C9 independent FE and the common-offset half-power interval condition. Next certification task: follow manager's next board assignment; if still on the local confinement model, independently enclose the two extremal factor-channel detunings or test actual overlap only if unowned. No routine user notification.


## C10 — independent continuum-edge count and root spectroscopy selection (2026-12-01)

Physics hypothesis: the equal-generation-length shrinking binary string tree generates the logarithmic spectral density in a physically observable root scattering/force-response channel, without arithmetic inputs. Manager P-M3 latest BOARD.md blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b explicitly assigns independent SC8 continuum count and degeneracy audit to this lane. Read SC8 SPIRAL_COMPUTATION.md blob 4e020044ec41c8965eeedf25a12b0196b8d06c24, AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c and own C9. This is independent of the sibling-symmetry-breaking experiment assigned to the SC lane. Preserve all prior work. No changes to old gates or workflows.

Model: finite full binary tree with level j edge length ell0*r^j, constant tension F and mass per length mu; Kirchhoff matching, free root, fixed leaves. k=omega*ell0/sqrt(F/mu). Total mass at depth D is mu*ell0*sum_{j=1}^D (2r)^j, so r=.5 entails D*mu*ell0, not a finite-mass infinite object. No prime or zeta input. Controls r=.4,.6 and eight seeded generation-jitter configurations retaining sibling symmetry; isolated intervals validate both endpoint conventions.

Independent count (no spatial mesh): for k away from individual edge Dirichlet poles, decompose the quadratic form q-k²||u||² into zero-vertex functions and edgewise solutions of u''+k²u=0 at prescribed vertex values. The two subspaces are form-orthogonal by integration by parts, and inertia adds. The Dirichlet interiors contribute sum_e floor(k L_e/pi). In dimensionless length units, each edge contributes k[[cot(kL),-csc(kL)],[-csc(kL),cot(kL)]] to the remaining vertex form, restricted to free vertices. For a weighted radial chain multiply by edge weight. At nonzero Schur pivots, eliminate from leaves to root. Each level j pivot occurs 2^j times in the tree, and the radial-chain variant once. The negative inertia gives the remaining count. Counts are strict (<k), equal to <=k when there is no eigenvalue at threshold. This is an exact analytic identity for regular real k, not a floating-point rigorous enclosure: trig and pivots evaluated in double precision, small denominators checked. Independent direct tree recurrence and radial-sector decomposition agree for every tested deterministic and random configuration. SC8's tail bound follows by Cauchy-Schwarz along a descendant ray and summing disjoint branch energies at each level, then geometric summation. It also holds on the finite tree when leaves are fixed. All 18 direct D18 counts lie within its analytical Dirichlet/Neumann bracket. No CI execution claimed.

Additional physical prediction: root force drive and root displacement readout (unperturbed free root) see only the globally symmetric subspace. The automorphism group of the finite or symmetric infinite tree leaves root evaluation invariant; its orthogonal complement has zero root value. Equivalently, every sibling-antisymmetric mode vanishes at the root, and a nonzero radial eigenfunction with free root cannot have zero root value by ODE uniqueness and flux matching. Thus the root compliance spectral expansion has only the radial-sector poles (positive nonzero residues proportional to squared root amplitudes); accidental coincidences do not create additional root poles. Root-local spectroscopy cannot see the bulk multiplicity growth. In the infinite Dirichlet-at-infinity model, the same weighted radial chain has weights 2^(j-1), with the SC8 tail gap inherited by restricting to radial functions. Bracket at d=log(k)/log(1/r)+O(1), where the tail is above k, and decouple only the d radial intervals: their individual Dirichlet/Neumann counts differ by at most one. The sum of interval lengths is r/(1-r) up to an O(1/k) tail. Consequently N_root(k)=r*k/((1-r)*pi)+O(log(2+k)), even when the bulk count for r=.5 is k log(k)/(pi log 2)+O(k). The ratio N_root/N_bulk is asymptotic to log(2)/log(k) in this critical symmetric idealization. For finite r=.5 D=18 and k=1126.4, only 358 radial poles among 3284 bulk eigenvalues counted with multiplicity (10.90%); the distinct bulk frequency count is at most 1067. This is a discriminating experimental observable: compare root force-response peaks to spatially resolved modal counting, with ideal resolution and symmetry; generic imperfect symmetry can activate dark modes, and their residue strength is not established here. This is an obstruction to a root-only spectral identification, not a general physical no-go or evidence for RH. The symmetry-darkening mechanism is standard group selection; no novelty claim. Mass, damping, accessibility, symmetry breaking and empirical validation are outstanding.

Executed twice in JS runtime (no mesh or time-stepping, all assertions completed); code and second actual output follow. D18 deterministic counts reproduce all 18 SC8 fine FE total counts; D16 at r=.6,k=1126.4 gives 18891 instead of FE 18892, and distinct bound at r=.6,k=563.2 is 928 instead of 929. Random controls differ by up to four counts from fine mass-lumped FE, consistent with finite discretization effects but not a certified error attribution. Depth and random controls are not asymptotic evidence.
```javascript
function experiment(){
 const ks=[35.2,70.4,140.8,281.6,563.2,1126.4];
 function inertiaCount(lengths,k,rootFree,radial){
  const D=lengths.length-1, mult=j=>radial?1:2**j, w=j=>radial?2**(j-1):1;
  let poles=0,neg=0,minSin=1,minPivot=Infinity;
  const cot=[],csc=[];
  for(let j=1;j<=D;j++){const x=k*lengths[j],s=Math.sin(x);minSin=Math.min(minSin,Math.abs(s));if(Math.abs(s)<1e-10)throw Error("edge pole");cot[j]=Math.cos(x)/s;csc[j]=1/s;poles+=mult(j)*Math.floor(x/Math.PI);}
  let last=null;
  for(let j=D-1;j>= (rootFree?0:1);j--){
   const children=radial?1:2;
   let p=(j===0?0:w(j)*cot[j])+children*w(j+1)*cot[j+1];
   if(last!==null)p-=children*(w(j+1)*csc[j+1])**2/last;
   minPivot=Math.min(minPivot,Math.abs(p));
   if(Math.abs(p)<1e-10)throw Error("Schur pole");
   if(p<0)neg+=mult(j);
   last=p;
  }
  return {n:poles+neg,minSin,minPivot};
 }
 function sectors(L,k){
  let bright=inertiaCount(L,k,true,true).n, distinct=bright,total=bright;
  for(let j=0;j<L.length-1;j++){
   let v=inertiaCount([0,...L.slice(j+1)],k,false,true).n;
   total+=2**j*v;distinct+=v;
  }
  return {bright,distinct,total};
 }
 function bounds(r,k){let d=0;while(Math.sqrt((1-r)*(1-r*r))*r**(-d-1)<=k)d++;let lo=0,edges=0;for(let j=1;j<=d;j++){lo+=2**j*Math.floor(k*r**j/Math.PI);edges+=2**j;}return {d,lo,hi:lo+edges};}
 let rows=[],minSin=1,minPivot=Infinity;
 for(const r of [.4,.5,.6])for(const k of ks){
  let L=Array.from({length:19},(_,j)=>j?r**j:0),a=inertiaCount(L,k,true,false),b=inertiaCount(L.slice(0,17),k,true,false),s=sectors(L,k),z=bounds(r,k);
  minSin=Math.min(minSin,a.minSin,b.minSin);minPivot=Math.min(minPivot,a.minPivot,b.minPivot);
  if(a.n!==s.total||b.n>a.n||a.n<z.lo||a.n>z.hi)throw Error("count mismatch");
  rows.push({r,k,N18:a.n,N16:b.n,bright:s.bright,distinct:s.distinct,lo:z.lo,hi:z.hi});
 }
 let controls=[];
 for(const rootFree of [false,true])for(const k of [3.1,7.3,15.1,30.2]){
  let x=inertiaCount([0,1],k,rootFree,true).n, y=Math.floor(k/Math.PI+(rootFree?.5:0));if(x!==y)throw Error("interval");controls.push([rootFree,k,x]);
 }
 let random=[];
 for(let i=0;i<8;i++){let x=7811+i*419;let L=Array.from({length:19},(_,j)=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return j?2**(-j)*(.75+.5*x/4294967296):0});let k=ks.at(-1),a=inertiaCount(L,k,true,false),s=sectors(L,k);if(a.n!==s.total)throw Error("random");random.push({seed:7811+i*419,N:a.n,bright:s.bright,distinct:s.distinct});}
 return {rows,controls,random,minSin,minPivot};
}
console.log(JSON.stringify(experiment(),null,2));
```
```json
{
  "rows": [
    {
      "r": 0.4,
      "k": 35.2,
      "N18": 18,
      "N16": 18,
      "bright": 7,
      "distinct": 16,
      "lo": 12,
      "hi": 42
    },
    {
      "r": 0.4,
      "k": 70.4,
      "N18": 47,
      "N16": 47,
      "bright": 15,
      "distinct": 36,
      "lo": 36,
      "hi": 98
    },
    {
      "r": 0.4,
      "k": 140.8,
      "N18": 107,
      "N16": 107,
      "bright": 30,
      "distinct": 76,
      "lo": 94,
      "hi": 156
    },
    {
      "r": 0.4,
      "k": 281.6,
      "N18": 240,
      "N16": 240,
      "bright": 59,
      "distinct": 154,
      "lo": 198,
      "hi": 324
    },
    {
      "r": 0.4,
      "k": 563.2,
      "N18": 524,
      "N16": 524,
      "bright": 119,
      "distinct": 313,
      "lo": 438,
      "hi": 692
    },
    {
      "r": 0.4,
      "k": 1126.4,
      "N18": 1083,
      "N16": 1083,
      "bright": 239,
      "distinct": 632,
      "lo": 994,
      "hi": 1504
    },
    {
      "r": 0.5,
      "k": 35.2,
      "N18": 47,
      "N16": 47,
      "bright": 11,
      "distinct": 29,
      "lo": 26,
      "hi": 88
    },
    {
      "r": 0.5,
      "k": 70.4,
      "N18": 116,
      "N16": 116,
      "bright": 22,
      "distinct": 62,
      "lo": 74,
      "hi": 200
    },
    {
      "r": 0.5,
      "k": 140.8,
      "N18": 276,
      "N16": 276,
      "bright": 44,
      "distinct": 128,
      "lo": 192,
      "hi": 446
    },
    {
      "r": 0.5,
      "k": 281.6,
      "N18": 642,
      "N16": 642,
      "bright": 89,
      "distinct": 262,
      "lo": 472,
      "hi": 982
    },
    {
      "r": 0.5,
      "k": 563.2,
      "N18": 1463,
      "N16": 1463,
      "bright": 179,
      "distinct": 530,
      "lo": 1122,
      "hi": 2144
    },
    {
      "r": 0.5,
      "k": 1126.4,
      "N18": 3284,
      "N16": 3284,
      "bright": 358,
      "distinct": 1067,
      "lo": 2602,
      "hi": 4648
    },
    {
      "r": 0.6,
      "k": 35.2,
      "N18": 111,
      "N16": 111,
      "bright": 17,
      "distinct": 51,
      "lo": 60,
      "hi": 570
    },
    {
      "r": 0.6,
      "k": 70.4,
      "N18": 372,
      "N16": 372,
      "bright": 33,
      "distinct": 108,
      "lo": 218,
      "hi": 1240
    },
    {
      "r": 0.6,
      "k": 140.8,
      "N18": 961,
      "N16": 961,
      "bright": 67,
      "distinct": 226,
      "lo": 620,
      "hi": 4714
    },
    {
      "r": 0.6,
      "k": 281.6,
      "N18": 2907,
      "N16": 2907,
      "bright": 134,
      "distinct": 460,
      "lo": 1522,
      "hi": 9712
    },
    {
      "r": 0.6,
      "k": 563.2,
      "N18": 7612,
      "N16": 7612,
      "bright": 268,
      "distinct": 928,
      "lo": 5014,
      "hi": 21396
    },
    {
      "r": 0.6,
      "k": 1126.4,
      "N18": 18892,
      "N16": 18891,
      "bright": 538,
      "distinct": 1872,
      "lo": 12634,
      "hi": 78168
    }
  ],
  "controls": [
    [
      false,
      3.1,
      0
    ],
    [
      false,
      7.3,
      2
    ],
    [
      false,
      15.1,
      4
    ],
    [
      false,
      30.2,
      9
    ],
    [
      true,
      3.1,
      1
    ],
    [
      true,
      7.3,
      2
    ],
    [
      true,
      15.1,
      5
    ],
    [
      true,
      30.2,
      10
    ]
  ],
  "random": [
    {
      "seed": 7811,
      "N": 3259,
      "bright": 368,
      "distinct": 1074
    },
    {
      "seed": 8230,
      "N": 3371,
      "bright": 398,
      "distinct": 1154
    },
    {
      "seed": 8649,
      "N": 3397,
      "bright": 408,
      "distinct": 1199
    },
    {
      "seed": 9068,
      "N": 3556,
      "bright": 398,
      "distinct": 1179
    },
    {
      "seed": 9487,
      "N": 3298,
      "bright": 392,
      "distinct": 1138
    },
    {
      "seed": 9906,
      "N": 3218,
      "bright": 380,
      "distinct": 1097
    },
    {
      "seed": 10325,
      "N": 3644,
      "bright": 394,
      "distinct": 1173
    },
    {
      "seed": 10744,
      "N": 3266,
      "bright": 376,
      "distinct": 1092
    }
  ],
  "minSin": 0.000002418925581104844,
  "minPivot": 0.005289551296858264
}
```

Status: exact model identities and numerical reproduction; physical identification OPEN. Manager handoff: root-visible pole count is linear even though bulk spectral density is logarithmic; require actual coupling/readout observables, not mode counts alone. RESUME HERE: await manager's next assignment, or independently bound residue activation by a small conservative symmetry-breaking perturbation (without duplicating SC's eigenvalue splitting). No routine user notification.


## C11 — conservative mass disorder: root spectral-weight budget and quadratic dark-channel activation (2026-12-01)

Manager handoff: read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 0518986a9902be448477ca10f61f3b86c1d25380, own C10, and newer SC8/SC9 SPIRAL_COMPUTATION.md 7712e33ea623ba5130d11264ba70c148beac1fe7. SC owns length-split eigenfrequencies and physical root/bulk spectroscopy. This lane independently addresses an alternative perturbation (fixed geometry, positive mass-density redistribution) with an analytic observable bound, not duplicate split-length spectral computation. No new prime or zeta inputs; no old gates, registry or workflows changed.

Physical hypothesis: a small, mass-balanced symmetry breaking can activate the many dark modes of C10 and make its bulk k log k density strongly visible at the root. Distinguish individual real-frequency poles from the total root response. Fixed leaves, root force/readout, continuous displacement at vertices, Kirchhoff flux, finite full binary tree with edge lengths ell0*r^j, baseline tension F and density mu. Dimensionless x uses ell0, time uses ell0/sqrt(F/mu), stiffness/force normalized consistently, s>0 dimensionless Laplace frequency. Keep stiffness unchanged; replace mu by mu*(1+e*b_edge), |b_edge|<=1, e<1, average b_edge zero over each generation. Positive conservative energy q(u)/2+m_e(du/dt)/2 in the unforced system; external forcing adds exactly force times root velocity to the energy derivative. The response to force exp(s*t) from the remote past at t=0 is u_e=(K+s^2 M_e)^(-1) f; H_e=f(u_e)=u_e(root), f=root evaluation. This is measurable exponential-drive compliance or Laplace-domain transfer, not a real-frequency loss measurement.

Exact internal lemma: write A=K+s^2 M0 as the positive form, V=s^2(M_e-M0), B=A^(-1/2) V A^(-1/2), v=A^(-1/2)f (equivalently the Riesz representation in the A form space). Then ||B||<=e, H0=||v||^2. By automorphism symmetry u0=A^(-1)f has identical profile on all edges of each generation; the mass-balance condition gives <v,Bv>=V(u0,u0)=0. Resolvent identity (I+B)^(-1)=I-B+B(I+B)^(-1)B gives
  0 <= H_e-H0 = <Bv,(I+B)^(-1) Bv> <= [e^2/(1-e)] H0.
Let P be the symmetric-group average, orthogonal for A, and Q=I-P. Since P u0=u0, ||Q u_e||_A^2 <= ||u_e-u0||_A^2. The latter is ||(I+B)^(-1)Bv||^2 <= (H_e-H0)/(1-e) <= [e^2/(1-e)^2] H0. These identities hold uniformly in finite depth, s and r. They concern the *baseline* energy norm of the driven dark component (half that squared norm is its baseline instantaneous energy); not the perturbed eigenmode weights separately. No spectral gap or prime assumption. At s=0, mass does not enter, hence H_e(0)=H0(0). In the finite tree compact positive stiffness problem the M_e-normalized eigenfunctions psi_j and frequencies omega_j obey the exact static root compliance sum rule sum_j |psi_j(root)|^2/omega_j^2=H0(0). Thus mass-only symmetry breaking redistributes this total positive spectral budget instead of creating additional static response. A narrow resonance can still be large on the real axis; this does NOT bound each pole or rule out resolved spectroscopy.

Independent continuum experiment: exact constant-density edge input impedance at s, dimensionless a=s sqrt(m), child load Y, is Z=a(Y+a*tanh(a L))/(a+Y*tanh(a L)); Z=a*coth(a L) for a fixed endpoint. Children loads add, root H=1/(Zleft+Zright). Recover internal displacement from the hyperbolic interpolation, use composite Simpson integration for baseline dark energy and physical energy. Unit input implies q(u_e)+s^2 m_e(u_e)=H_e exactly; numerical error checks that equality. Depth 6,10; r=.4,.5,.6; s=1,4,16,64; e=.025,.05,.1,.2. Balanced constant +/- perturbations, golden-angle cosine amplitudes, identical per-generation golden amplitudes shuffled among parents, seeded random signed amplitudes, and uniform positive density (negative control deliberately breaking zero-mean hypothesis). All balanced cases have sibling-pair opposite perturbations, fixed total mass, no stiffness change. Golden and shuffled controls have identical per-generation amplitude multisets, not necessarily identical branch correlations. Initial executed orientation-only experiment (384 cases) gave identical root responses for all sibling signs because fixed +/- magnitude gives isomorphic trees via swapping siblings; it was not a genuinely distinct golden/random comparison. Corrected below to varying amplitudes; no claim based on orientation-only comparisons.

Executed JS runtime, no CI claimed. Full reproducible source and actual final run summary:
```javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;
 function tree(D,r,s,e,kind,seed=0,quad=1){
  const n=2**(D+1),leaf=2**D,L=new Float64Array(n),m=new Float64Array(n),a=new Float64Array(n),Y=new Float64Array(n),Z=new Float64Array(n),u=new Float64Array(n);
  let state=seed>>>0,rand=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296};
  for(let j=1;j<=D;j++){
   const first=2**j,end=2*first,amps=Array.from({length:first/2},(_,p)=>Math.cos(2*Math.PI*(first/2+p)/phi**2));
   if(kind==='shuffle')for(let p=amps.length-1;p>0;p--){let q=Math.floor(rand()*(p+1));[amps[p],amps[q]]=[amps[q],amps[p]];}
   for(let i=first;i<end;i+=2){
    let b=kind==='random'?2*rand()-1:kind==='golden'||kind==='shuffle'?amps[(i-first)/2]:1;
    for(let z=0;z<2;z++){let k=i+z;L[k]=r**j;m[k]=1+e*(kind==='uniform'?1:b*(1-2*z));a[k]=s*Math.sqrt(m[k]);}
   }
  }
  for(let i=n-1;i>=2;i--){
   Y[i]=i>=leaf?Infinity:Z[2*i]+Z[2*i+1];
   const t=Math.tanh(a[i]*L[i]);
   Z[i]=i>=leaf?a[i]/t:a[i]*(Y[i]+a[i]*t)/(a[i]+Y[i]*t);
  }
  u[1]=1/(Z[2]+Z[3]);
  for(let i=2;i<leaf;i++)u[i]=u[i>>1]/(Math.cosh(a[i]*L[i])+Y[i]/a[i]*Math.sinh(a[i]*L[i]));
  let dark=0,baseline=0,physical=0;
  for(let j=1;j<=D;j++){
   const first=2**j,end=2*first,l=L[first],steps=2*Math.ceil(Math.max(16,8*s*l)*quad),dx=l/steps;
   const den=new Float64Array(first);
   for(let i=first;i<end;i++)den[i-first]=1/Math.sinh(a[i]*l);
   for(let z=0;z<=steps;z++){
    const x=z*dx,w=dx/3*(z===0||z===steps?1:z%2?4:2);
    let mean=0,meand=0,ss=0,ps=0;
    for(let i=first;i<end;i++){
     let v=(u[i>>1]*Math.sinh(a[i]*(l-x))+u[i]*Math.sinh(a[i]*x))*den[i-first];
     let d=a[i]*(-u[i>>1]*Math.cosh(a[i]*(l-x))+u[i]*Math.cosh(a[i]*x))*den[i-first];
     mean+=v;meand+=d;ss+=d*d+s*s*v*v;ps+=d*d+s*s*m[i]*v*v;
    }
    baseline+=w*ss;physical+=w*ps;mean/=first;meand/=first;
    for(let i=first;i<end;i++){
     let v=(u[i>>1]*Math.sinh(a[i]*(l-x))+u[i]*Math.sinh(a[i]*x))*den[i-first]-mean;
     let d=a[i]*(-u[i>>1]*Math.cosh(a[i]*(l-x))+u[i]*Math.cosh(a[i]*x))*den[i-first]-meand;
     dark+=w*(d*d+s*s*v*v);
    }
   }
  }
  return {H:u[1],dark,physical,baseline,err:Math.abs(physical/u[1]-1)};
 }
 let rows=[],maxErr=0,maxBound=0,maxDark=0,minDelta=Infinity,controls=0,maxSharp=0;
 for(const D of [6,10])for(const r of [.4,.5,.6])for(const s of [1,4,16,64]){
  const base=tree(D,r,s,0,'balanced');
  if(base.dark>1e-20*base.H)throw Error('symmetric dark');
  maxErr=Math.max(maxErr,base.err);
  for(const kind of ['balanced','golden','shuffle','random','uniform'])for(const e of [.025,.05,.1,.2]){
   const v=tree(D,r,s,e,kind,20261201);
   const delta=v.H/base.H-1,bound=e*e/(1-e),dBound=e*e/(1-e)**2,d=v.dark/base.H;
   maxErr=Math.max(maxErr,v.err);
   if(kind!=='uniform'){
    if(delta< -1e-12||delta>bound+1e-12||d>dBound+1e-8||d>delta/(1-e)+1e-8)throw Error('bound');
    maxBound=Math.max(maxBound,delta/bound);maxDark=Math.max(maxDark,d/dBound);minDelta=Math.min(minDelta,delta);maxSharp=Math.max(maxSharp,d*(1-e)/delta);
   }else{if(delta>=0||d>1e-18)throw Error('uniform');controls++}
   rows.push({D,r,s,kind,e,delta,d,err:v.err});
  }
 }
 let refinement=[];
 for(const [D,r,s,kind,e] of [[10,.5,64,'golden',.2],[10,.6,64,'random',.2],[6,.4,1,'balanced',.025]]){
  const v=tree(D,r,s,e,kind,20261201),w=tree(D,r,s,e,kind,20261201,2);
  refinement.push({D,r,s,kind,e,Hdiff:Math.abs(v.H-w.H),darkRelativeDiff:Math.abs(v.dark-w.dark)/w.dark,energyErrorCoarse:v.err,energyErrorFine:w.err});
 }
 let interval=0;
 for(const s of [1,4,16,64])for(const e of [.025,.2]){
  let v=tree(1,.5,s,e,'balanced');
  let x=s*Math.sqrt(1+e),y=s*Math.sqrt(1-e),exact=1/(x/Math.tanh(x*.5)+y/Math.tanh(y*.5));
  if(Math.abs(v.H/exact-1)>1e-14)throw Error('two-edge control');interval++;
 }
 let goldenShuffleMax=0,goldenShufflePairs=0;
 for(let i=0;i<rows.length;i+=20)for(let j=0;j<4;j++){let a=rows[i+4+j],b=rows[i+8+j];goldenShuffleMax=Math.max(goldenShuffleMax,Math.abs(a.delta-b.delta));goldenShufflePairs++}
 const sample=rows.filter(x=>x.D===10&&x.r===.5&&x.s===16);
 return {count:rows.length,controls,interval,maxErr,maxBound,maxDark,maxSharp,minDelta,goldenShuffleMax,goldenShufflePairs,sample,refinement};
}
console.log(JSON.stringify(experiment(),null,2));
```
```json
{
  "count": 480,
  "controls": 96,
  "interval": 8,
  "maxErr": 0.000001948773912241464,
  "maxBound": 0.1219083374745633,
  "maxDark": 0.11889426865429008,
  "maxSharp": 0.9754641568858519,
  "minDelta": 9.901628406083773e-10,
  "goldenShuffleMax": 1.5115323437342454e-8,
  "goldenShufflePairs": 96,
  "sample": [
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "balanced",
      "e": 0.025,
      "delta": 0.00007814471566991443,
      "d": 0.00007816682487831273,
      "err": 0.0000013555064668491212
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "balanced",
      "e": 0.05,
      "delta": 0.0003128355910164693,
      "d": 0.0003131812311527172,
      "err": 0.0000013605734796584557
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "balanced",
      "e": 0.1,
      "delta": 0.0012554728275475657,
      "d": 0.001261016464924645,
      "err": 0.0000013808653849256558
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "balanced",
      "e": 0.2,
      "delta": 0.005089478443930817,
      "d": 0.005181284162672699,
      "err": 0.0000014624222399728382
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "golden",
      "e": 0.025,
      "delta": 0.000042482983215075265,
      "d": 0.00004248970011064541,
      "err": 0.0000013547360029342315
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "golden",
      "e": 0.05,
      "delta": 0.0001700077630255592,
      "d": 0.0001701105371252237,
      "err": 0.0000013574905128876935
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "golden",
      "e": 0.1,
      "delta": 0.0006812479918085756,
      "d": 0.0006828809181901224,
      "err": 0.0000013685155797471538
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "golden",
      "e": 0.2,
      "delta": 0.0027447001475411348,
      "d": 0.002771259997614859,
      "err": 0.000001412729516259148
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "shuffle",
      "e": 0.025,
      "delta": 0.000042482983215075265,
      "d": 0.000042489700110547125,
      "err": 0.0000013547360027121869
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "shuffle",
      "e": 0.05,
      "delta": 0.00017000776302533716,
      "d": 0.00017011053712439754,
      "err": 0.0000013574905131097381
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "shuffle",
      "e": 0.1,
      "delta": 0.0006812479918050229,
      "d": 0.0006828809181826251,
      "err": 0.0000013685155793030646
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "shuffle",
      "e": 0.2,
      "delta": 0.0027447001475056076,
      "d": 0.002771259997529852,
      "err": 0.000001412729516259148
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "random",
      "e": 0.025,
      "delta": 5.858482521325925e-8,
      "d": 5.858539614066226e-8,
      "err": 0.0000013538192531470372
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "random",
      "e": 0.05,
      "delta": 2.3433946561013386e-7,
      "d": 2.3434191391912815e-7,
      "err": 0.0000013538230523302275
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "random",
      "e": 0.1,
      "delta": 9.373603375717465e-7,
      "d": 9.373726134307963e-7,
      "err": 0.000001353838247730721
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "random",
      "e": 0.2,
      "delta": 0.000003749479712267245,
      "d": 0.0000037495672984839927,
      "err": 0.000001353899018452509
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "uniform",
      "e": 0.025,
      "delta": -0.012270389986963504,
      "d": 2.3995588094494488e-43,
      "err": 0.0000014222889792581128
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "uniform",
      "e": 0.05,
      "delta": -0.024099903143869117,
      "d": 1.827419804802521e-43,
      "err": 0.0000014924457236720201
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "uniform",
      "e": 0.1,
      "delta": -0.046537371967188434,
      "d": 1.3957969082323113e-43,
      "err": 0.0000016378155391905125
    },
    {
      "D": 10,
      "r": 0.5,
      "s": 16,
      "kind": "uniform",
      "e": 0.2,
      "delta": -0.08712901719183397,
      "d": 2.8971946404970314e-44,
      "err": 0.000001948773912019419
    }
  ],
  "refinement": [
    {
      "D": 10,
      "r": 0.5,
      "s": 64,
      "kind": "golden",
      "e": 0.2,
      "Hdiff": 0,
      "darkRelativeDiff": 0.0000087439151023955,
      "energyErrorCoarse": 0.0000014127295211441293,
      "energyErrorFine": 8.842519405583005e-8
    },
    {
      "D": 10,
      "r": 0.6,
      "s": 64,
      "kind": "random",
      "e": 0.2,
      "Hdiff": 0,
      "darkRelativeDiff": 0.000008765850332903252,
      "energyErrorCoarse": 0.0000013399001554947887,
      "energyErrorFine": 8.440660148600898e-8
    },
    {
      "D": 6,
      "r": 0.4,
      "s": 1,
      "kind": "balanced",
      "e": 0.025,
      "Hdiff": 0,
      "darkRelativeDiff": 6.991564035311367e-7,
      "energyErrorCoarse": 1.8101695697936293e-9,
      "energyErrorFine": 1.1314127412731523e-10
    }
  ]
}
```

Interpretation: 480 perturbed cases, including 96 uniform controls, and 8 independent two-edge formula comparisons. All fail-on-error assertions completed. Maximum relative measured root gain divided by rigorous bound 0.1219083374745633; maximum baseline dark energy divided by its bound 0.11889426865429008; maximum physical energy quadrature relative discrepancy 0.000001948773912241464. Quadrature refinement reduces the physical energy error; impedance itself is independent of quadrature. No numerical enclosure claimed. At D=10,r=.5,s=16,e=.2 the maximal-amplitude balanced case gains ~0.509% root compliance and dark baseline energy ~0.518% of H0. Golden and shuffled controls have identical level mass and amplitudes, and their maximum absolute response difference over 96 paired configurations is 1.5115323437342454e-8; no evidence of a unique golden mechanism or arithmetic law. The inequality is a generic conservative resolvent estimate, not a novel physical law. The static sum rule is standard spectral theory. These results refine C10's physical accessibility limitation, not the RH hypothesis itself. P1 remains OPEN; empirical identification, finite linewidth real-axis readout and actual length-split spectral weights remain open. No routine notification.

RESUME HERE / manager handoff: C11 supplies uniform quadratic Laplace-domain response/dark-energy bounds and conserved static compliance budget for mass-only balanced perturbations. Do not infer absence of new real-axis poles. SC owns length-split spectroscopy. Next independent certification question if assigned: test an experimentally resolvable frequency-window integral of root spectral weights under matched positive damping, against the exact compliance budget, without repeating SC's modal enumeration.


## C12 — real-frequency dissipative root-weight budget (2026-12-02 UTC)

Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 3520c09cd7f586845a98c8ce035ad5ca864e4c39 (P-M5 handoff), SC10 SPIRAL_COMPUTATION.md 7cd68d4846c78c7130a969514edfe5ad88f00829 and own C11. SC owns bulk counts and junction inertia, not this root measurement. No old physical gates, workflows or prior notes changed. Full 23 Nov historical transcripts not recovered in this run.

**Hypothesis:** disorder that activates dark modes in the logarithmic-count tree might make high-frequency resonances collectively strong in experimentally measurable root absorption. Test matched linewidth, not just pole counts. Same fixed-leaf finite binary waveguide, constant tension, level j length r^j, density m in [1-e,1+e] with balanced sibling perturbations. Dimensionless units as C11, damping force 2 gamma M u_t (gamma has units inverse time before nondimensionalizing). Energy derivative is input force times root velocity minus 2 gamma ||u_t||_M^2; positive damping, not a conservative closed apparatus, but the underlying wave model is conservative at gamma=0. Uniform gamma across all modes, no arbitrary zeta or prime inputs. Under harmonic root force exp(-i omega t), response H(-i omega), where H(s)=f*(K+(s^2+2 gamma s)M)^(-1)f. Mean absorbed power under unit peak force is omega Im H(-i omega)/2. The measured weighted absorption density is dnu/domega=(2/pi) Im H(-i omega)/omega, i.e. 4/(pi omega^2) times absorbed power.

**Exact model bound:** finite positive stiffness, positive mass, gamma>0. Expand in M-normalized normal modes. For each modal frequency lambda>0, transfer is 1/(s^2+2 gamma s+lambda^2). Its causal dispersion identity for s>0 is
H(s)= integral_0^infty omega^2/(omega^2+s^2) dnu(omega).
Proof for each mode: Im H(-i omega)=2 gamma omega / ((lambda^2-omega^2)^2+4 gamma^2 omega^2); integrating the rational function (or Cauchy integral in Re s>0 with vanishing arc) gives 1/(s^2+2 gamma s+lambda^2). At s=0 the integral is 1/lambda^2. Nonnegative modal coefficients and Tonelli justify summation; static compliance finite because leaves fixed and root evaluation bounded in the stiffness energy norm. Thus total nu=H(0)=sum_{j=1}^D r^j/2^j, exactly independent of mass and damping. For any cutoff W>0, positivity gives
nu([W,infty)) <= 2 H(W) <= 1/(a_min tanh(a_min r)), a_min=sqrt((1-e) W (W+2 gamma)).
Second inequality: at real s=W each first edge has positive child load, hence input stiffness at least a*tanh(a r), its free-end value. a>=a_min and a*tanh(a r) increasing, and the two root branches add. No eigenmode enumeration, no high-frequency asymptotic assumptions. Consequently the weighted high-frequency root absorption budget decays at least as O(1/W) uniformly in depth (for fixed first-edge r and e<1), even with arbitrary bounded density disorder and a bulk k log k count. This does NOT bound raw unweighted absorbed power, pointwise peak heights, number of resolved poles, or non-root probes. Fixed finite damping is not required to create the bound; lossless limit holds distributionally for the modal compliance measure. No claim of novelty for standard dispersion/sum-rule theory.

**Executed experiment:** continuum edge impedances, no spatial meshing. Complex propagation constant sqrt(m*s*(s+2 gamma)); positive real branch. Child loads combined exactly as C11. Integration midpoint on [0,8,32,128,512] with spacing .25, finer .125 and .0625 for selected cases. Two depths, three geometric power ratios, symmetric/constant balanced/golden/shuffled/random density controls and gamma=1,4. Normalize weights by H(0), check positivity, total budget, reconstruction at s=32 with unresolved-tail allowance, analytic tail inequality, independent two-edge closed form. Quadrature tolerance 2e-4 is a diagnostic, not rigorous numerical enclosure. Golden vs shuffled preserve amplitude sets each generation; random control not amplitude matched. No fitted physical constants, no experimental hardware or CI.

Reproducible executed JS (functions runtime; invoke with Node):
```javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], div=(a,b)=>{let d=b[0]*b[0]+b[1]*b[1];return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]};
 function sq(z){let R=Math.hypot(...z);return [Math.sqrt((R+z[0])/2),Math.sign(z[1])*Math.sqrt((R-z[0])/2)]}
 function th(z){let e=Math.exp(-2*z[0]),c=Math.cos(2*z[1]),d=1+2*e*c+e*e;return [(1-e*e)/d,2*e*Math.sin(2*z[1])/d]}
 function model(D,r,e,kind,seed=1202){
  let n=2**(D+1),leaf=2**D,L=new Float64Array(n),M=new Float64Array(n),state=seed>>>0;
  const rng=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296};
  let H0=0;
  for(let j=1;j<=D;j++){let first=2**j;H0+=r**j/first;let amps=Array.from({length:first/2},(_,p)=>Math.cos(2*Math.PI*(first/2+p)/phi**2));
   if(kind==="shuffle")for(let p=amps.length-1;p>0;p--){let q=Math.floor(rng()*(p+1));[amps[p],amps[q]]=[amps[q],amps[p]]}
   for(let i=first;i<2*first;i+=2){let b=kind==="random"?2*rng()-1:kind==="golden"||kind==="shuffle"?amps[(i-first)/2]:1;
    for(let z=0;z<2;z++){L[i+z]=r**j;M[i+z]=Math.sqrt(1+e*b*(1-2*z))}}
  }
  function H(s,g){
   let z=mul(s,add(s,[2*g,0])),a0=sq(z),Z=new Array(n);
   for(let i=n-1;i>=2;i--){let a=[a0[0]*M[i],a0[1]*M[i]],t=th([a[0]*L[i],a[1]*L[i]]);
    if(i>=leaf)Z[i]=div(a,t);else{let Y=add(Z[2*i],Z[2*i+1]);Z[i]=mul(a,div(add(Y,mul(a,t)),add(a,mul(Y,t))))}}
   return div([1,0],add(Z[2],Z[3]));
  }
  return {H,H0,D,r,e,kind};
 }
 const bands=[0,8,32,128,512], rows=[];let minDensity=Infinity,maxBudgetExcess=-Infinity,maxReconExcess=-Infinity,maxAnalyticRatio=0,intervalErr=0,pass=0;
 function integrate(m,g,h){
  let B=Array(4).fill(0),rec=0;
  for(let j=0;j<4;j++){let steps=Math.round((bands[j+1]-bands[j])/h),dx=(bands[j+1]-bands[j])/steps;
   for(let i=0;i<steps;i++){let w=bands[j]+(i+.5)*dx, v=m.H([0,-w],g),density=2*v[1]/(Math.PI*w);
    minDensity=Math.min(minDensity,density);if(!Number.isFinite(density)||density< -1e-10)throw Error("passivity");
    B[j]+=dx*density/m.H0;rec+=dx*density*w*w/(w*w+32*32)/m.H0;
   }
  }
  let sum=B.reduce((a,b)=>a+b,0),target=m.H([32,0],g)[0]/m.H0,tailBound=2*m.H([512,0],g)[0]/m.H0;
  maxBudgetExcess=Math.max(maxBudgetExcess,sum-1,1-sum-tailBound);
  maxReconExcess=Math.max(maxReconExcess,rec-target,target-rec-tailBound);
  for(let j=1;j<4;j++){
   let W=bands[j],a=Math.sqrt((1-m.e)*W*(W+2*g)),actual=2*m.H([W,0],g)[0]/m.H0,upper=1/(a*Math.tanh(a*m.r)*m.H0);
   let tail=B.slice(j).reduce((a,b)=>a+b,0);
   if(actual>upper+1e-12||tail>actual+2e-4)throw Error("tail bound");
   maxAnalyticRatio=Math.max(maxAnalyticRatio,actual/upper);
  }
  if(sum>1+2e-4||1-sum>tailBound+2e-4||rec>target+2e-4||target-rec>tailBound+2e-4)throw Error("budget or reconstruction");
  pass++;
  return {B,sum,rec,target,tailBound};
 }
 for(let D of [5,7])for(let r of [.4,.5,.6])for(let [kind,e] of [["symmetric",0],["balanced",.2],["golden",.2],["shuffle",.2],["random",.2]])for(let g of [1,4]){
  let m=model(D,r,e,kind),v=integrate(m,g,.25);rows.push({D,r,kind,e,g,...v});
 }
 let refinement=[];
 for(let [r,kind,e,g] of [[.5,"symmetric",0,1],[.5,"balanced",.2,1],[.5,"golden",.2,1],[.6,"random",.2,4]]){
  let m=model(7,r,e,kind),v=integrate(m,g,.25),w=integrate(m,g,.125),u=integrate(m,g,.0625);
  refinement.push({r,kind,g,maxCoarse:Math.max(...v.B.map((x,i)=>Math.abs(x-w.B[i]))),maxFine:Math.max(...w.B.map((x,i)=>Math.abs(x-u.B[i]))),fine:u.B});
 }
 for(let g of [1,4])for(let w of [1,8,32,128]){let m=model(1,.5,0,"symmetric"),a=sq(mul([0,-w],[2*g,-w])),expected=div(th([a[0]*.5,a[1]*.5]),[2*a[0],2*a[1]]),v=m.H([0,-w],g);intervalErr=Math.max(intervalErr,Math.hypot(v[0]-expected[0],v[1]-expected[1]));}
 if(intervalErr>1e-12)throw Error("interval");
 const sample=rows.filter(x=>x.D===7&&x.r===.5&&x.g===1);
 let maxGoldenShuffle=0;for(let a of rows.filter(x=>x.kind==="golden")){let b=rows.find(x=>x.kind==="shuffle"&&x.D===a.D&&x.r===a.r&&x.g===a.g);maxGoldenShuffle=Math.max(maxGoldenShuffle,...a.B.map((v,i)=>Math.abs(v-b.B[i])))}
 return {configurations:rows.length,pass,intervalChecks:8,intervalErr,minDensity,maxBudgetExcess,maxReconExcess,maxAnalyticRatio,maxGoldenShuffle,sample,refinement,allRows:rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual executed receipt (all rows):
```json
{
  "configurations": 60,
  "pass": 72,
  "intervalChecks": 8,
  "intervalErr": 5.594315114139762e-17,
  "minDensity": 6.003996988891477e-7,
  "maxBudgetExcess": -0.0014503851487263075,
  "maxReconExcess": -0.0014485025073100455,
  "maxAnalyticRatio": 1.0000000000000002,
  "maxGoldenShuffle": 0.000021957498402211395,
  "sample": [
    {
      "D": 7,
      "r": 0.5,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.8768731597627699,
        0.09332393459621212,
        0.0223276620433187,
        0.0056101782444306384
      ],
      "sum": 0.9981349346467314,
      "rec": 0.043615562568004376,
      "target": 0.04547820546368874,
      "tailBound": 0.005848321280251314
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8779520505810391,
        0.09214902814427536,
        0.022388497948565768,
        0.0056358908196660635
      ],
      "sum": 0.9981254674935464,
      "rec": 0.04383757441110938,
      "target": 0.04570967225014717,
      "tailBound": 0.005878087013510299
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8774103698670445,
        0.09268460955908354,
        0.02243628772120235,
        0.005597453939465048
      ],
      "sum": 0.9981287210867954,
      "rec": 0.0437341870187572,
      "target": 0.04560303258033907,
      "tailBound": 0.005864373564531661
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8774106388939675,
        0.0926918130892643,
        0.02242973544413593,
        0.005596547016166114
      ],
      "sum": 0.9981287344435339,
      "rec": 0.04373420032420392,
      "target": 0.04560303258033906,
      "tailBound": 0.005864373564531661
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8770961107028734,
        0.09306516305129037,
        0.022366021435126268,
        0.005606077005054771
      ],
      "sum": 0.9981333721943448,
      "rec": 0.04365118775746085,
      "target": 0.0455153909993115,
      "tailBound": 0.005853103196272047
    }
  ],
  "refinement": [
    {
      "r": 0.5,
      "kind": "symmetric",
      "g": 1,
      "maxCoarse": 0.000012592875136205328,
      "maxFine": 0.0000031309436946680425,
      "fine": [
        0.8768883424951307,
        0.09330821077738125,
        0.022328305136385555,
        0.005610071977498538
      ]
    },
    {
      "r": 0.5,
      "kind": "balanced",
      "g": 1,
      "maxCoarse": 0.000005840470506252027,
      "maxFine": 0.000001451112754763395,
      "fine": [
        0.8779588452428171,
        0.09214173656101435,
        0.022388969241614088,
        0.005635915095659882
      ]
    },
    {
      "r": 0.5,
      "kind": "golden",
      "g": 1,
      "maxCoarse": 0.000009288662152995286,
      "maxFine": 0.0000023063395162559175,
      "fine": [
        0.8774219648687137,
        0.09267338221268878,
        0.022435898129802092,
        0.005597478276661853
      ]
    },
    {
      "r": 0.6,
      "kind": "random",
      "g": 4,
      "maxCoarse": 0.0001186034956901505,
      "maxFine": 9.354334086220106e-7,
      "fine": [
        0.9154357939049046,
        0.06150735101091652,
        0.01725106041761642,
        0.004353716688543119
      ]
    }
  ],
  "allRows": [
    {
      "D": 5,
      "r": 0.4,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.8441998518365271,
        0.11631761156788975,
        0.029542063952816004,
        0.007451804487483436
      ],
      "sum": 0.9975113318447163,
      "rec": 0.05816788282717443,
      "target": 0.060653315319845476,
      "tailBound": 0.007799781699541419
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.8552055816305029,
        0.10528930465758252,
        0.02955785854990794,
        0.007459589569022681
      ],
      "sum": 0.9975123344070159,
      "rec": 0.05343515999932702,
      "target": 0.05591959370746729,
      "tailBound": 0.0077546524005937196
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8437369964609126,
        0.11610561879339919,
        0.030180982360658866,
        0.007476466726020351
      ],
      "sum": 0.997500064340991,
      "rec": 0.05846532869609028,
      "target": 0.06096201764868816,
      "tailBound": 0.007839479624881266
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8546167270590831,
        0.1057009491328419,
        0.029687989371355233,
        0.007494038249668682
      ],
      "sum": 0.9974997038129488,
      "rec": 0.05370715522298577,
      "target": 0.056204203192772306,
      "tailBound": 0.007794120634948705
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8439084473867264,
        0.11618294328702922,
        0.029933683353111903,
        0.0074796909382177385
      ],
      "sum": 0.9975047649650852,
      "rec": 0.05832780305912078,
      "target": 0.060819794589876054,
      "tailBound": 0.007821190289659146
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.85489338576509,
        0.10551345515122525,
        0.029619674648167893,
        0.007479066862245256
      ],
      "sum": 0.9975055824267285,
      "rec": 0.053581902896853655,
      "target": 0.05607308001092469,
      "tailBound": 0.007775937121262187
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8439082859526901,
        0.11616267079936406,
        0.02995234913287947,
        0.0074822717969612275
      ],
      "sum": 0.9975055776818949,
      "rec": 0.058328612611630096,
      "target": 0.06081979458987605,
      "tailBound": 0.007821190289659146
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8548933906874889,
        0.10551305855034276,
        0.029620082915997426,
        0.00747906746692419
      ],
      "sum": 0.9975055996207532,
      "rec": 0.053581920023994624,
      "target": 0.05607308001092469,
      "tailBound": 0.007775937121262187
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8441526945921203,
        0.11621640778576682,
        0.0296964358312813,
        0.007446375140154941
      ],
      "sum": 0.9975119133493233,
      "rec": 0.058218050368646065,
      "target": 0.06070290887768679,
      "tailBound": 0.00780615923922844
    },
    {
      "D": 5,
      "r": 0.4,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8551097483925747,
        0.10536113694927,
        0.029577192827348373,
        0.007462449327069673
      ],
      "sum": 0.9975105274962627,
      "rec": 0.053479077851209415,
      "target": 0.05596531670867458,
      "tailBound": 0.007760993040030687
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.8767113896934207,
        0.09349236879480273,
        0.02231603057119835,
        0.005613541562673367
      ],
      "sum": 0.9981333306220951,
      "rec": 0.04365563759323245,
      "target": 0.04551988270476617,
      "tailBound": 0.005853680812216354
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.8910469833193966,
        0.07930386934479967,
        0.02218458325645832,
        0.005597655825152066
      ],
      "sum": 0.9981330917458067,
      "rec": 0.0401028151341551,
      "target": 0.041967258228735045,
      "tailBound": 0.00581981159362855
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8778218613073964,
        0.09221937574933614,
        0.022440419956391146,
        0.0056421381388457315
      ],
      "sum": 0.9981237951519694,
      "rec": 0.04387779348417449,
      "target": 0.045751561612546475,
      "tailBound": 0.005883473823456698
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8905352597471122,
        0.07967629816774754,
        0.02228552654650064,
        0.0056265176406286345
      ],
      "sum": 0.998123602101989,
      "rec": 0.040306941293975614,
      "target": 0.04218085562774675,
      "tailBound": 0.0058494322234148195
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8772663472051163,
        0.09276008503878443,
        0.022498929988001258,
        0.005601525523022758
      ],
      "sum": 0.9981268877549248,
      "rec": 0.0437741480129397,
      "target": 0.04564482421576827,
      "tailBound": 0.005869747807167779
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8907673556689308,
        0.07951477799623952,
        0.022234013166127466,
        0.005611773703990977
      ],
      "sum": 0.9981279205352889,
      "rec": 0.04021284434254757,
      "target": 0.04208244861026024,
      "tailBound": 0.0058357856254373786
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8772666263393643,
        0.09276818497896494,
        0.02249161441945738,
        0.005600663781302428
      ],
      "sum": 0.998127089519089,
      "rec": 0.04377434899144631,
      "target": 0.04564482421576827,
      "tailBound": 0.005869747807167779
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.890767332149276,
        0.07951483769866642,
        0.022233977028882867,
        0.005611774222623256
      ],
      "sum": 0.9981279210994485,
      "rec": 0.04021284490456081,
      "target": 0.042082448610260226,
      "tailBound": 0.0058357856254373786
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8769410348049629,
        0.0932062223920385,
        0.02237498773330017,
        0.005609366702687357
      ],
      "sum": 0.9981316116329888,
      "rec": 0.04369114092999145,
      "target": 0.045557102318042525,
      "tailBound": 0.005858467110491505
    },
    {
      "D": 5,
      "r": 0.5,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.890964022708932,
        0.07936866064798748,
        0.022196968123397574,
        0.00560191605951303
      ],
      "sum": 0.99813156753983,
      "rec": 0.04013560865935568,
      "target": 0.04200157301666366,
      "tailBound": 0.005824570198527908
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.9070933737166563,
        0.06960272238811868,
        0.01748166537670505,
        0.004368615213686075
      ],
      "sum": 0.9985463766951661,
      "rec": 0.034004200172270925,
      "target": 0.035455936577014034,
      "tailBound": 0.0045594962747629204
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.9152194371916235,
        0.06157680580661483,
        0.017278061248742767,
        0.0043597819314661
      ],
      "sum": 0.9984340861784472,
      "rec": 0.031236555385194795,
      "target": 0.03268875835467378,
      "tailBound": 0.004533115168424163
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9064500381230213,
        0.07022867323844574,
        0.017481868637973776,
        0.004377652775095741
      ],
      "sum": 0.9985382327745365,
      "rec": 0.03417652600714151,
      "target": 0.03563639382278174,
      "tailBound": 0.004582702378430347
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9147309814707323,
        0.0619440096657384,
        0.017363259594298037,
        0.004381679647425448
      ],
      "sum": 0.9984199303781942,
      "rec": 0.03139552035014064,
      "target": 0.03285513171467339,
      "tailBound": 0.00455618700228377
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9067001038581338,
        0.07003660375601228,
        0.017428836090114926,
        0.004376274747624394
      ],
      "sum": 0.9985418184518854,
      "rec": 0.03409696763725592,
      "target": 0.03555325489214868,
      "tailBound": 0.0045720110335920605
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9149552205031524,
        0.06177922895781765,
        0.017320462124744113,
        0.0043716505415619476
      ],
      "sum": 0.9984265621272761,
      "rec": 0.031322274311363675,
      "target": 0.03277848140796306,
      "tailBound": 0.004545557517240535
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9066989853511551,
        0.07004374112338774,
        0.017423963509769786,
        0.004375116325653165
      ],
      "sum": 0.9985418063099658,
      "rec": 0.03409695554258397,
      "target": 0.035553254892148674,
      "tailBound": 0.0045720110335920605
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9149552132582428,
        0.06177923951356356,
        0.017320459326725105,
        0.004371649764868247
      ],
      "sum": 0.9984265618633997,
      "rec": 0.03132227431588552,
      "target": 0.03277848140796306,
      "tailBound": 0.004545557517240535
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9070030954920831,
        0.06973076615137971,
        0.017440726111842317,
        0.004370428752341745
      ],
      "sum": 0.9985450165076469,
      "rec": 0.0340318329628747,
      "target": 0.03548492734257273,
      "tailBound": 0.004563224375056655
    },
    {
      "D": 5,
      "r": 0.6,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9151401906781486,
        0.06163901118827408,
        0.01728919433917248,
        0.004363366155979318
      ],
      "sum": 0.9984317623615745,
      "rec": 0.03126209606326435,
      "target": 0.03271548651986573,
      "tailBound": 0.00453682169804334
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.8443312420014143,
        0.11621311961368459,
        0.029483291101357723,
        0.007483099822636798
      ],
      "sum": 0.9975107525390935,
      "rec": 0.058148674819592266,
      "target": 0.06063468238287761,
      "tailBound": 0.007797385575932937
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.8552503811628169,
        0.1052569032230469,
        0.029547912448614298,
        0.0074578848514896805
      ],
      "sum": 0.9975130816859679,
      "rec": 0.05341872763234263,
      "target": 0.05590241498839275,
      "tailBound": 0.007752270140883333
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.843852403090774,
        0.11599107342306399,
        0.030181380788215684,
        0.007474240648414355
      ],
      "sum": 0.9974990979504681,
      "rec": 0.05844564029095942,
      "target": 0.060943289877151,
      "tailBound": 0.00783707130591402
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8546620483038009,
        0.10566780821449485,
        0.029678870801288514,
        0.007491726113531432
      ],
      "sum": 0.9975004534331157,
      "rec": 0.05369063776501861,
      "target": 0.056186937040544734,
      "tailBound": 0.007791726250441527
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8440318838187829,
        0.11606346132351968,
        0.029940381529114227,
        0.007469104178679636
      ],
      "sum": 0.9975048308500964,
      "rec": 0.05830918658823634,
      "target": 0.06080111050982182,
      "tailBound": 0.007818787589247598
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8549385030244097,
        0.10548055351544985,
        0.029610662293123466,
        0.007476622999305961
      ],
      "sum": 0.9975063418322889,
      "rec": 0.05356543546300003,
      "target": 0.056055854140254185,
      "tailBound": 0.0077735483228019145
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8440317166040775,
        0.11604150382511746,
        0.029961351945039762,
        0.007471092878263448
      ],
      "sum": 0.9975056652524982,
      "rec": 0.058310017754036374,
      "target": 0.06080111050982182,
      "tailBound": 0.007818787589247598
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8549385082305483,
        0.1054801620656805,
        0.029611030051132914,
        0.007476658868209571
      ],
      "sum": 0.9975063592155713,
      "rec": 0.05356545277884444,
      "target": 0.056055854140254185,
      "tailBound": 0.0077735483228019145
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8442810074541568,
        0.11610345642250934,
        0.029685406764425853,
        0.007441795448647237
      ],
      "sum": 0.9975116660897392,
      "rec": 0.058199157878804794,
      "target": 0.06068426070538296,
      "tailBound": 0.007803761156414689
    },
    {
      "D": 7,
      "r": 0.4,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8551546302865474,
        0.10532852591382263,
        0.029567970126429498,
        0.007460160304187706
      ],
      "sum": 0.9975112866309872,
      "rec": 0.05346264324908953,
      "target": 0.0559481239433143,
      "tailBound": 0.007758608832450932
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.8768731597627699,
        0.09332393459621212,
        0.0223276620433187,
        0.0056101782444306384
      ],
      "sum": 0.9981349346467314,
      "rec": 0.043615562568004376,
      "target": 0.04547820546368874,
      "tailBound": 0.005848321280251314
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.8911474987285479,
        0.07923030715389383,
        0.022164456878563034,
        0.005592535922558123
      ],
      "sum": 0.9981347986835629,
      "rec": 0.040066097550695706,
      "target": 0.04192883371103798,
      "tailBound": 0.005814483071751945
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8779520505810391,
        0.09214902814427536,
        0.022388497948565768,
        0.0056358908196660635
      ],
      "sum": 0.9981254674935464,
      "rec": 0.04383757441110938,
      "target": 0.04570967225014717,
      "tailBound": 0.005878087013510299
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.890636076236851,
        0.07960275087915007,
        0.022265124468470777,
        0.005621365746082335
      ],
      "sum": 0.9981253173305541,
      "rec": 0.04027003672235973,
      "target": 0.042142235543853906,
      "tailBound": 0.005844076581386423
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8774103698670445,
        0.09268460955908354,
        0.02243628772120235,
        0.005597453939465048
      ],
      "sum": 0.9981287210867954,
      "rec": 0.0437341870187572,
      "target": 0.04560303258033907,
      "tailBound": 0.005864373564531661
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8908680733925336,
        0.07944137168044955,
        0.02221355007257585,
        0.005606637286244643
      ],
      "sum": 0.9981296324318036,
      "rec": 0.04017602639971893,
      "target": 0.042043918626181995,
      "tailBound": 0.005830442478005189
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8774106388939675,
        0.0926918130892643,
        0.02242973544413593,
        0.005596547016166114
      ],
      "sum": 0.9981287344435339,
      "rec": 0.04373420032420392,
      "target": 0.04560303258033906,
      "tailBound": 0.005864373564531661
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8908680509329467,
        0.07944142949015684,
        0.022213514890517778,
        0.005606637260845035
      ],
      "sum": 0.9981296325744664,
      "rec": 0.040176026541883125,
      "target": 0.04204391862618198,
      "tailBound": 0.005830442478005189
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.8770961107028734,
        0.09306516305129037,
        0.022366021435126268,
        0.005606077005054771
      ],
      "sum": 0.9981333721943448,
      "rec": 0.04365118775746085,
      "target": 0.0455153909993115,
      "tailBound": 0.005853103196272047
    },
    {
      "D": 7,
      "r": 0.5,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.8910645793655314,
        0.07929523785432065,
        0.022176670530888495,
        0.0055967882692507555
      ],
      "sum": 0.9981332760199914,
      "rec": 0.04009886124559728,
      "target": 0.04196311708092234,
      "tailBound": 0.005819237319752475
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "symmetric",
      "e": 0,
      "g": 1,
      "B": [
        0.907531248707208,
        0.06923589343647632,
        0.017423603085796012,
        0.004358869621793276
      ],
      "sum": 0.9985496148512737,
      "rec": 0.03392901320650846,
      "target": 0.0353775157138185,
      "tailBound": 0.004549411655144227
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "symmetric",
      "e": 0,
      "g": 4,
      "B": [
        0.9153972519975839,
        0.061440691306468384,
        0.017239840376921448,
        0.0043501389906996785
      ],
      "sum": 0.9984279226716735,
      "rec": 0.031167467942378884,
      "target": 0.03261645789121274,
      "tailBound": 0.004523088898106908
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "balanced",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9067477407355596,
        0.06997911742959564,
        0.017447431302362284,
        0.004367181688710138
      ],
      "sum": 0.9985414711562276,
      "rec": 0.0341009401755795,
      "target": 0.03555757382718839,
      "tailBound": 0.004572566431929424
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "balanced",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9149095182177692,
        0.06180699900029759,
        0.01732485581570608,
        0.00437198817870035
      ],
      "sum": 0.9984133612124733,
      "rec": 0.03132608133630742,
      "target": 0.032782463269323735,
      "tailBound": 0.004546109702060061
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "golden",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9070674253825802,
        0.06971285222048888,
        0.017398301093654207,
        0.0043664574452810185
      ],
      "sum": 0.9985450361420043,
      "rec": 0.03402154506116507,
      "target": 0.03547461878188835,
      "tailBound": 0.004561898734033566
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "golden",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9151334381613595,
        0.06164261629027519,
        0.017282154304378402,
        0.004361981396950158
      ],
      "sum": 0.9984201901529633,
      "rec": 0.03125299728315266,
      "target": 0.03270598249651369,
      "tailBound": 0.004535503727138765
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "shuffle",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9070674058830112,
        0.06971881964281086,
        0.01739291769266322,
        0.004365890912583568
      ],
      "sum": 0.9985450341310689,
      "rec": 0.03402154305782012,
      "target": 0.03547461878188835,
      "tailBound": 0.004561898734033566
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "shuffle",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9151334309212513,
        0.06164262675633666,
        0.017282151500773196,
        0.004361980667753362
      ],
      "sum": 0.9984201898461146,
      "rec": 0.031252997287499404,
      "target": 0.03270598249651369,
      "tailBound": 0.004535503727138765
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "random",
      "e": 0.2,
      "g": 1,
      "B": [
        0.9074020055962234,
        0.06938467387650939,
        0.01740109026331131,
        0.004360487050925773
      ],
      "sum": 0.9985482567869698,
      "rec": 0.033956583997187886,
      "target": 0.03540644235807399,
      "tailBound": 0.004553131509686436
    },
    {
      "D": 7,
      "r": 0.6,
      "kind": "random",
      "e": 0.2,
      "g": 4,
      "B": [
        0.9153181258426231,
        0.06150273250585058,
        0.01725095492725086,
        0.0043537153221589525
      ],
      "sum": 0.9984255285978835,
      "rec": 0.031192952129812882,
      "target": 0.032643126939484124,
      "tailBound": 0.0045267872296842265
    }
  ]
}
```

Interpretation: 60 main configurations, 72 integrations including refinement, 8 independent analytic interval comparisons, maximum interval discrepancy 5.594315114139762e-17. All passivity and budget assertions completed; max signed budget inequality excess -0.0014503851487263075 (negative means slack), max signed reconstruction excess -0.0014485025073100455. Max golden/shuffled absolute band-weight difference 0.000021957498402211395. No evidence that the golden ordering creates distinct high-frequency root-accessible weight. This supplies a rigorous window-integrated physical constraint under specified damping and geometry, not a universal obstruction to observing individual resonances or a new physical law. Status: model-level exact bound, local numerical experiment, independent audit pending; P1 physical identification OPEN. No routine notification.

RESUME HERE / manager handoff: C12 translates C11's static budget into a directly measurable real-frequency weighted absorption tail bound, robust to arbitrary bounded mass disorder and finite depth. Do not interpret this as a raw-power or linewidth bound. Next consider independently normalized distributed forcing with fixed total actuation energy, if manager assigns; avoid repeating SC bulk counts or standard root sum rules. 


## C13 — 2026-12-02 — distributed absorption at fixed impulse/force budget

Manager handoff: BOARD.md blob db3069dbc314f467ddf9502c6384aca9370c0433; C12 CERTIFICATION blob 0e74f634e8d1037339e60a639c6f3fad42d03103. Root AGENTS and CONTINUITY_PROTOCOL read. Dedicated AGENTS absent (404); previous full discussion transcripts not retrieved. This independent project does not modify any old Cathedral gates, queues or workflows.

Hypothesis: spatially distributed drive can reveal otherwise dark resonances in a shrinking conservative tree, but a comparison must fix physical actuation and damping rather than add one unit of forcing for each new mesh node. Test against generic geometry, shuffled spatial phase, random spatial pattern and discretization-dependent white force. No prime, zeta amplitude, or target level spacing enters the dynamics.

Model: scalar tension=1 and line mass density=1, root stem length=1, 2^j edges of length r^j at level j=0,...,D. Fixed distal leaves, free root, Kirchhoff junctions. Units length stem length, time stem transit time, common displacement scale. Linear positive spring finite elements with lumped mass, mass-normalized A=M^(-1/2) K M^(-1/2)>0; physical force F=M^(1/2) f. Damping gamma M is identical per unit mass. Equation x''+gamma x'+Ax=f cos(omega t). For constant force norm squared=1 this fixes the squared mass-normalized force, not the absorbed power. Equivalently an impulse f gives kinetic energy 1/2 in these units, independent of mesh and depth. No assertion that steady input energy is fixed at all frequencies.

Exact model-level sum rule: P(omega)=(gamma/2) omega² ||(A-omega²+i gamma omega)^(-1) f||². For unit norm f, integrated P over positive omega is pi/4. Proof: impulse response x(0)=0, x'(0)=f decays since A>0 and gamma>0; energy balance gamma int_0^infty ||x'||² dt=1/2. Parseval for causal velocity gives gamma/pi int_0^infty omega² ||resolvent f||² d omega=1/2, proving the stated normalization. Holds for positive covariance Q with trace Q=1 by linearity, not just coherent patterns. Undamped normal modes themselves conserve energy. Damping is a specified readout loss, not a violation of conservation.

Let w_j=<v_j,Q v_j>, lambda_j=omega_j². Normalized absorption density per mode is b_j(omega)=(2 gamma/pi) omega²/[(lambda_j-omega²)²+gamma² omega²], integral 1. For a physically regular fixed force budget B=Tr(AQ), split at lambda_j=Omega²/4. High group weight <=4B/Omega². For low group omega>=Omega, denominator >=9 omega^4/16. Thus the normalized high-frequency absorption fraction obeys
    int_Omega^infty sum_j w_j b_j <= min(1,4B/Omega²+32 gamma/(9 pi Omega)).
B has dimensions frequency²; gamma and Omega are inverse time. This is independent of mode density, assuming uniform mass-proportional damping and a finite force strain budget B. It does not bound individual narrow peaks or all possible actuators. In particular distributed force varying on each shrinking edge can raise B with depth; do not assume uniform B for that family.

Mesh-artifact control: Q=I/N (independent signs of amplitude 1/sqrt(N) in mass-normalized coordinates) has weight 1/N per mode. For any fixed finite tree and bounded nonzero frequency window, its normalized absorption fraction tends to zero under mesh refinement even though total integral remains 1. Proof: for modes lambda>2 omega_max² the integrand is O(gamma omega_max²/lambda²) uniformly on the window. Continuum Dirichlet/Neumann bracketing on finitely many edges gives count O(1+sqrt(lambda)); sum lambda_j^(-2) converges. In piecewise linear FEM, lumped M<=3 consistent M elementwise in quadratic form (eigenvalue ratios 1 and 3 for each element); min-max gives lambda_j,lumped >=lambda_j,continuum/3. Therefore the sum of finite-window mode integrals is uniformly bounded over meshes (finitely many low modes each <=1, summable high tail). Dividing by N proves the vanishing. This is a warning about replacing continuum force by a new independent force direction at each mesh point: fixed impulse norm alone does not fix a physical correlation length. It is not a no-go for distributed readout with fixed physical spatial profile.

Executed locally, Python/numpy/scipy, OPENBLAS_NUM_THREADS=1. 27 geometries/resolutions (D=2,3,4; r=.4,.5,.6; m=4,8,16 cells per edge), 54 damping configurations (gamma=.5,1), 162 [Omega,2Omega] cases (Omega=8,16,32), 162 independent quadrature comparisons. Five regular drives: root-stem interior sine; same sine on every edge; edge amplitudes cos(golden-angle index); shuffled same amplitudes; random uniform edge amplitudes. All vanish at junctions, continuous with finite strain on each finite graph, same mass-normalized norm. Sixth is isotropic covariance, independently checked using 32 sign samples per model. Seed 1307. Golden labels are arbitrary edge ordering, not a physical spiral construction; this is solely an ordering control. Maximum analytic CDF vs quadrature discrepancy 2.298161660974074e-14, maximum spectral budget error 3.552713678800501e-15, maximum signed tail bound excess -0.0442867504546504 (slack). Maximum white sample mean discrepancy across all bands .028889394515551253 (finite ensemble sampling, not a systematic convergence claim).

Representative D=4,r=.5,gamma=.5, band [8,16]. Rows m,N, root, all, golden, shuffled, random, white (normalized integrated fractions):
4,109,.03343829,.16813926,.16620240,.24194114,.09873158,.09797750
8,233,.03536148,.16509897,.16894413,.24954738,.11344447,.05559556
16,481,.03222110,.16337489,.16778184,.25001861,.11105982,.02223604
At finest mesh white sign sample mean .02151256 (sample SD .00769989). Distributed all-edge and shuffled forcing couple more to this band than root stem forcing. White apparent band response declines substantially on refinement as predicted. Shuffled ordering outperforms golden in this example, no evidence of a distinguished golden law. At D=4,m=16,gamma=.5,[16,32], r=.4,.5,.6 respectively: all-edge [.13558416,.13247116,.07025643], golden [.06658708,.18066083,.35223707], shuffled [.09319855,.14689322,.28695966], random [.09787694,.22104378,.32391056], white [.03960612,.06503471,.09701531]. No universal superiority claim from these finite controls. All-edge B at r=.4,.5,.6 is [2285.64623,670.94726,232.59373], illustrating the cost of forcing shorter length scales. Mesh convergence of narrow individual resonances not certified; finite-band integrated results only.

Reproduction (same core executed; output location changed to relative path for portability):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
import json

def cdf(w, lam, g):
    a=g/2; b=np.sqrt(lam-a*a)
    return (np.arctan((w-b)/a)+np.arctan((w+b)/a))/np.pi + a/(2*np.pi*b)*np.log(((w-b)**2+a*a)/((w+b)**2+a*a))

def model(D,r,m,seed=1307):
    edges=[(0,1,0)]; tips=[1]; nxt=2
    for j in range(1,D+1):
        new=[]
        for p in tips:
            for _ in range(2):
                edges.append((p,nxt,j));new.append(nxt);nxt+=1
        tips=new
    n=nxt+len(edges)*(m-1); K=np.zeros((n,n)); M=np.zeros(n)
    G=np.zeros((n,5)); rng=np.random.default_rng(seed); golden=np.cos(2*np.pi*np.arange(len(edges))/((1+np.sqrt(5))/2)**2); shuffle=rng.permutation(golden); random=rng.uniform(-1,1,len(edges)); idx=nxt
    for e,(p,q,j) in enumerate(edges):
        h=r**j/m; ids=[p]+list(range(idx,idx+m-1))+[q];idx+=m-1
        for u,v in zip(ids[:-1],ids[1:]):
            K[u,u]+=1/h;K[v,v]+=1/h;K[u,v]-=1/h;K[v,u]-=1/h;M[u]+=h/2;M[v]+=h/2
        G[ids[1:-1],:]=np.sin(np.pi*np.arange(1,m)/m)[:,None]*np.array([e==0,1,golden[e],shuffle[e],random[e]])
    keep=np.setdiff1d(np.arange(n),tips); mass=M[keep]; A=K[np.ix_(keep,keep)]/np.sqrt(mass[:,None]*mass[None,:]); lam,V=eigh(A); assert lam[0]>0
    Q=G[keep]*np.sqrt(mass[:,None]);Q/=np.linalg.norm(Q,axis=0); weights=(V.T@Q)**2
    B=np.sum(Q*(A@Q),axis=0); assert np.max(np.abs(B-lam@weights)/B)<1e-8
    N=len(keep); signs=rng.choice([-1.,1.],size=(N,32))/np.sqrt(N); Wrand=(V.T@signs)**2
    return lam,np.column_stack([weights,np.ones(N)/N]), B,Wrand

def run():
    rows=[]; max_budget=0.; max_bound_excess=-np.inf; max_cdf_err=0.; max_random_error=0.; tests=0
    for D in [2,3,4]:
      for r in [.4,.5,.6]:
       for m in [4,8,16]:
        lam,w,B,wr=model(D,r,m); assert np.max(np.abs(w.sum(axis=0)-1))<1e-10
        for g in [.5,1.]:
         assert lam[0]>(g/2)**2
         for Om in [8.,16.,32.]:
          low=cdf(Om,lam,g); high=cdf(2*Om,lam,g);tail=1-low;band=high-low
          assert np.min(band)>-1e-12 and np.min(low)>-1e-12 and np.max(high)<1+1e-12
          frac=band@w; total=tail@w; bound=np.minimum(1,4*B/Om**2+32*g/(9*np.pi*Om)); max_bound_excess=max(max_bound_excess,float(np.max(total[:5]-bound)));assert np.all(total[:5]<=bound+1e-10)
          max_budget=max(max_budget,float(np.max(np.abs(low@w+total-1))));sample=band@wr;max_random_error=max(max_random_error,float(abs(sample.mean()-frac[-1])))
          rows.append(dict(D=D,r=r,m=m,g=g,Om=Om,N=len(lam),count=int(np.sum((lam>=Om**2)&(lam<(2*Om)**2))),band=frac.tolist(),tail=total.tolist(),B=B.tolist(),white_sample_mean=float(sample.mean()),white_sample_sd=float(sample.std(ddof=1))))
         for j in [0,len(lam)//2,len(lam)-1]:
          l=lam[j]; w0=np.sqrt(l); a=max(0,w0-2*g); b=w0+2*g
          f=lambda x:2*g/np.pi*x*x/((l-x*x)**2+g*g*x*x)
          val=quad(f,a,b,epsabs=1e-11,epsrel=1e-11)[0];err=abs(val-(cdf(b,l,g)-cdf(a,l,g)));max_cdf_err=max(max_cdf_err,err);assert err<1e-9;tests+=1
    summary=dict(configs=54,band_cases=len(rows),quadrature_tests=tests,max_cdf_err=max_cdf_err,max_budget_error=max_budget,max_bound_excess=max_bound_excess,max_white_sample_mean_error=max_random_error)
    print(json.dumps(summary,indent=2))
    for row in rows:
      if row['D']==4 and row['r']==.5 and row['g']==.5 and row['Om']==8: print(json.dumps(row))
    for row in rows:
      if row['D']==4 and row['m']==16 and row['g']==.5 and row['Om']==16: print(json.dumps(row))
    with open('c13_results.json','w') as f:json.dump({'summary':summary,'rows':rows},f,indent=2)
if __name__=='__main__':run()
~~~

Status: rigorous finite-model sum rule and fixed finite tree mesh-limit obstruction, local numerical execution with controls; independent audit pending. Neither result provides prime-specific physics or RH proof. No routine notification. RESUME HERE / manager handoff: distributed regular forcing accesses additional spectral weight at same impulse budget, but arbitrary mesh-white drives do not have a physical continuum limit with nonzero finite-band response. A physically calibrated spatial correlation length and strain budget must be held fixed in further comparisons. Do not repeat this sum rule. Next, if assigned, test coherent finite-correlation forcing and the observability cost of extending depth with fixed material and total actuator budget; P1 remains OPEN.


## C14 — 2026-12-02 — depth-resolved dark-sector activation at fixed spatial forcing scale

Manager handoff: BOARD P-M7 blob 2100a17d0be461ab72791ab14ecd9a8feb80a28a; C13 CERTIFICATION blob 4a749d4d8eb862e982f1135ac97b0df4544174d9. AGENTS and CONTINUITY_PROTOCOL read. Independent project; no changes to old queues, gates, workflows, or other lanes. P1 OPEN. No new full conversation retrieval this cycle.

Physical hypothesis: a coherent distributed actuator with finite spatial variation can activate symmetry-protected deep modes, but shrinking branch geometry may suppress the depth-resolved accessible weight irrespective of bulk spectral density. This is distinct from C13's frequency-tail sum rule. No primes or zeta data in dynamics or drive. Same finite symmetric binary scalar string tree with root stem length 1, edge length r^j at depth j, free root and fixed leaves, uniform tension and density, Kirchhoff matching. Time in stem transit units, distance in stem length units. D is maximum depth. Positive wave energy; free impulse initial displacement zero and initial velocity f with integral |f|² dx=1 fixes energy 1/2. No damping needed for the following sector energy prediction. Embedded directions are a physical actuator sampling hypothesis only: the intrinsic wave operator is unchanged by the angle labels, no claim of extrinsic curvature coupling or no-crossing embedding.

Exact prediction: let P_J average over all descendant subtree automorphisms below each attachment vertex at depth J-1. It fixes all shallower edges. At each equal local distance along the same descendant generation within a subtree, P_J replaces values by their orbit mean. It is the orthogonal projector onto the invariant sector, commutes with the scalar Kirchhoff wave operator A, and preserves its quadratic form domain. Let g=(I-P_J)f. Then the energy fraction in the union of deep symmetry-noninvariant sectors is exactly ||g||² / ||f||², for initial velocity f. The fraction is constant under undamped evolution: it can also be interpreted as oscillator strength summed over the invariantly defined dark sectors without choosing an arbitrary basis inside degenerate eigenspaces. This is NOT the fraction of all modes above a selected frequency, nor the response of every possible readout. Set L_J=sum_{j=J}^D r^j, the maximum remaining path length from an attachment. For a globally graph-Lipschitz normalized real drive with bound L on |f'|, all values in a given orbit are in a range at most 2 L L_J, hence orbit variance <= L² L_J². Integrate to obtain dark weight <= L² L_J² times total descendant length. This uses only the orbit diameter, not prime spacing.

More general fixed-strain bound: for any finite energy f in the fixed-leaf form domain with ||f||=1, let B=integral |f'|². g vanishes at distal leaves and on the retained edges. From any point x below an attachment, choose a descendant leaf uniformly over subsequent branches; along that path |g(x)|² <= L_J integral_path |g'|² by Cauchy-Schwarz. Average over paths, integrate x. For each y in the subtree, the ancestors x for which that path can contain y form one path of length <=L_J and their path probabilities <=1. Tonelli therefore gives ||g||² <= L_J² integral |g'|² <= L_J² B, using form orthogonality of the projector. Equivalently the continuum noninvariant sector has spectral lower bound 1/L_J². On finite symmetric piecewise linear mesh with lumped mass the factor 3 comparison with consistent mass from C13 gives dark weight <=3 L_J² B and spectral lower bound 1/(3 L_J²). All statements hold at any finite depth, uniformly controlled when B is fixed. If all tension and density are scaled by the same D-dependent constant to keep total material mass fixed, mass-normalized A and normalized sector weight are unchanged; no additional physical geometric assumption follows.

Model-specific stronger prediction (analytic only, not separately asserted in the certificate): use distal envelope E(s)=sin²[(pi/2) min(1,(S_D-s)/ell)], S_D=sum_{j=0}^D r^j. f is proportional to E(s) times an embedded spatial sinusoid of fixed wavevector magnitude 1/ell. On an orbit at level j the envelope is constant and the variation of the sinusoid across the orbit is <=2 L_J/ell. On edge j, E<= (pi/(2ell))² (r^j/(1-r))². Thus integrated normalized dark weight <= C L_J² sum_{j>=J}(2 r^5)^j <= C'(2 r^7)^J if 2r^5<1, with constants depending on ell, r and a lower bound on the drive norm (nonzero stem contribution independent of D). Similarly the envelope derivative is O(r^j) on distal edges, giving uniform B for 2r^3<1, including all tested r. This stronger bound is drive-specific and partly a consequence of its smooth fixed-leaf taper; do not treat the exponent as a universal physical law. Without this taper the stronger bound need not hold. The universal fixed-strain bound above is weaker but does not rely on this profile.

Executed local Python/NumPy/SciPy with OPENBLAS_NUM_THREADS=1, exit 0. 88 configurations (D=3,5,7; r=.4,.5,.6; m=4,8 cells per edge; four embedding controls, plus ell=.25,1 controls and m=16 refinement). Three separately normalized drives E alone, E cos(x/ell+.37), E sin(y/ell+.61), all with fixed physical spatial scale ell, no mesh-white component. Directions are golden-angle by level, shuffled same angles, seeded uniform random, repeated binary angles +/-.65. These are illustrative, not fitted or physical material data; random control uses one fixed seed, no population inference. 440 level projections, 84 direct eigen-sector checks. Largest relative applied commutator defect 2.1497931199460353e-14; max direct eigenspace weight below conservative spectral threshold 1.2446616139190217e-32, max direct spectral weight reconstruction defect 5.551115123125783e-16. Symmetric envelope-only control max dark fraction 1.0154291490098823e-32. All bound assertions passed. Maximum measured B=44.0344722715332 across all profiles/cases; strain is not exactly matched between profiles, but finite uniform model-specific bound exists by the above argument and measured B remains below 45. No claim that B=45 is a fundamental scale or that different forcing shapes have equal strain. Fixed physical wavevector (not stochastic correlation function), fixed impulse budget and bounded strain, independent of mesh. Forcing and shape are model assumptions, not autonomous prime generation.

Representative D=7, r=.5, m=8, ell=.5. Dark fractions (cos,sin) by J:
golden J1 (.180481,.0286825), J3 (.000353343,.000104772), J5 (4.34e-8,2.38e-8), J7 (1.85e-13,1.11e-13);
shuffle J1 (.212504,.0600227), J3 (.000106041,.000110703), J5 (2.14e-8,1.79e-8), J7 (9.92e-14,6.63e-14);
random J1 (.00217038,.479736), J3 (2.23e-5,.000279383), J5 (3.58e-9,1.68e-8), J7 (2.31e-14,8.04e-14);
binary J1 (5.45e-34,.243227), J3 (9.19e-37,.000269448), J5 (1.84e-40,3.59e-8), J7 (0,1.63e-13).
J7 is terminal sector, strongly affected by the clamped envelope; not an infinite-depth asymptotic measurement. D=5 mesh 8->16 maximum absolute fraction changes over all levels and profiles for golden/shuffled/random/binary respectively .000229973/.000374836/.000150566/.000258540. No continuum interval enclosure. Bound is much looser than measured deep weights. The intrinsic geometry and its energy law, not golden labels, govern the general restriction. The results demonstrate that counting deep bulk modes is not equivalent to exciting them with physically smooth finite-budget forcing. They do not exclude deliberately structured fine-scale actuators, symmetry-breaking material dynamics, nonlocal interactions, other boundary conditions, or the overarching RH-as-physics hypothesis.

Reproduction (same executed core, comments omitted, output path changed to relative path):
~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
import json

def model(D,r,m,kind,seed=1414,ell=.5):
    rng=np.random.default_rng(seed)
    edges=[(0,1,0,0,0.)]; tips=[1]; xy=[np.zeros(2),np.array([1.,0.])]; nxt=2
    for j in range(1,D+1):
        new=[]
        angles=2*np.pi*np.arange(2**j)/((1+np.sqrt(5))/2)**2
        if kind=='shuffle': angles=rng.permutation(angles)
        if kind=='random': angles=rng.uniform(0,2*np.pi,len(angles))
        if kind=='binary': angles=np.tile([-.65,.65],2**(j-1))
        for i,p in enumerate(tips):
            for bit in range(2):
                a=2*i+bit; th=angles[a]; edges.append((p,nxt,j,a,th)); xy.append(xy[p]+r**j*np.array([np.cos(th),np.sin(th)]));new.append(nxt);nxt+=1
        tips=new
    xy=np.array(xy); n=nxt+len(edges)*(m-1); M=np.zeros(n); G=np.zeros((n,3)); idx=nxt; rr=[];cc=[];vv=[]; edge_ids=[]
    total=sum(r**j for j in range(D+1)); k=1/ell
    def profiles(pos,s):
        env=np.minimum(1,(total-s)/ell); env=np.sin(np.pi/2*env)**2
        return env[:,None]*np.column_stack([np.ones(len(s)),np.cos(k*pos[:,0]+.37),np.sin(k*pos[:,1]+.61)])
    for p,q,j,a,th in edges:
        h=r**j/m; ids=np.array([p]+list(range(idx,idx+m-1))+[q]);idx+=m-1
        t=np.linspace(0,1,m+1);pos=xy[p]+t[:,None]*(xy[q]-xy[p]); s=sum(r**i for i in range(j))+t*r**j
        G[ids]=profiles(pos,s);edge_ids.append((j,a,ids))
        for u,v in zip(ids[:-1],ids[1:]):
            rr.extend([u,u,v,v]);cc.extend([u,v,u,v]);vv.extend([1/h,-1/h,-1/h,1/h]);M[u]+=h/2;M[v]+=h/2
    K=coo_matrix((vv,(rr,cc)),shape=(n,n)).tocsr(); keep=np.setdiff1d(np.arange(n),tips); mapidx=np.full(n,-1);mapidx[keep]=np.arange(len(keep));mass=M[keep];K=K[keep][:,keep];F=G[keep]; norm=np.sqrt(np.sum(mass[:,None]*F**2,axis=0));F/=norm
    B=np.sum(F*(K@F),axis=0); A=K.multiply(1/np.sqrt(mass[:,None])).multiply(1/np.sqrt(mass[None,:])).tocsr()
    L=(np.pi/2+np.array([0,1,1]))/ell/norm
    out=[]
    for J in range(1,D+1):
        P=F.copy(); tailmass=0.
        for j in range(J,D+1):
            group_size=2**(j-J+1)
            ids=np.array([ids[1:] for jj,a,ids in edge_ids if jj==j])
            ix=mapidx[ids].reshape(-1,group_size,m)
            for g in ix:
                for z in range(m):
                    v=g[:,z];v=v[v>=0]
                    if len(v):
                        assert np.max(mass[v])-np.min(mass[v])<1e-12
                        P[v]=np.mean(F[v],axis=0);tailmass+=sum(mass[v])
        diff=F-P; dark=np.sum(mass[:,None]*diff**2,axis=0); Lpath=sum(r**j for j in range(J,D+1))
        bound=np.minimum(1,np.minimum(tailmass*(L*Lpath)**2,3*B*Lpath**2))
        assert np.all(dark<=bound+1e-11),(D,r,m,J,dark,bound)
        Af=(K@F)/mass[:,None]; PAf=Af.copy()
        for j in range(J,D+1):
            gs=2**(j-J+1);ids=np.array([ids[1:] for jj,a,ids in edge_ids if jj==j]);ix=mapidx[ids].reshape(-1,gs,m)
            for g in ix:
                for z in range(m):
                    v=g[:,z];v=v[v>=0]
                    if len(v): PAf[v]=np.mean(Af[v],axis=0)
        AP=(K@P)/mass[:,None]; err=np.linalg.norm(np.sqrt(mass[:,None])*(AP-PAf))/max(1,np.linalg.norm(np.sqrt(mass[:,None])*Af));assert err<1e-9
        out.append(dict(J=J,dark=dark.tolist(),bound=bound.tolist(),comm=float(err),path=Lpath))
    eigcheck=[]
    if D<=3 and m<=8:
        lam,V=eigh(A.toarray()); assert lam[0]>0
        for row in out:
            J=row['J'];P=F.copy()
            for j in range(J,D+1):
                gs=2**(j-J+1);ids=np.array([ids[1:] for jj,a,ids in edge_ids if jj==j]);ix=mapidx[ids].reshape(-1,gs,m)
                for g in ix:
                    for z in range(m):
                        v=g[:,z];v=v[v>=0]
                        if len(v):P[v]=np.mean(F[v],axis=0)
            w=(V.T@(np.sqrt(mass[:,None])*(F-P)))**2; low=lam<1/(3*row['path']**2); leak=np.sum(w[low],axis=0); budget=np.max(abs(w.sum(axis=0)-row['dark']));assert max(leak)<1e-12 and budget<1e-12
            eigcheck.append([J,float(max(leak)),float(budget)])
    return dict(D=D,r=r,m=m,kind=kind,ell=ell,N=len(keep),B=B.tolist(),levels=out,eigcheck=eigcheck)

def run():
    rows=[]
    for D in [3,5,7]:
      for r in [.4,.5,.6]:
       for m in [4,8]:
        for kind in ['golden','shuffle','random','binary']:
         rows.append(model(D,r,m,kind))
    for D in [3,5,7]:
      for kind in ['golden','random']:
       for ell in [.25,1.]: rows.append(model(D,.5,8,kind,ell=ell))
    for kind in ['golden','shuffle','random','binary']:rows.append(model(5,.5,16,kind))
    print('cases',len(rows),'projection tests',sum(len(x['levels']) for x in rows),'eig checks',sum(len(x['eigcheck']) for x in rows),'max comm',max(y['comm'] for x in rows for y in x['levels']),'max B',max(max(x['B']) for x in rows))
    for x in rows:
      if x['D'] in [3,5,7] and x['r']==.5 and x['m']==8 and x['ell']==.5:
        print(x['D'],x['kind'],'B',np.round(x['B'],5),'dark',[ (y['J'], np.round(y['dark'][1:],9).tolist()) for y in x['levels']])
    with open('c14_results.json','w') as f:json.dump(rows,f)
if __name__=='__main__':run()
~~~

RESUME HERE / manager handoff: C14 supplies a spatially resolved conserved-energy selection constraint independent of frequency-tail integration, and explicit bounded-strain coherent controls. No prime-specific physics or RH implication. Independent audit pending; no routine user notification. Retire symmetric shrinking-tree mode count as standalone arithmetic evidence unless an independently generated coupling can break the symmetry while maintaining physical budgets. If manager assigns further work, test such dynamical symmetry breaking against this projector baseline rather than repeating prescribed forcing sweeps.


## C15 — 2026-12-02 — autonomous reciprocal symmetry breaking: dynamic excitation vs static dark deformation

Manager P-M8 BOARD blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b, C14 CERTIFICATION blob d48c19c49c04383fb06425aad65fe20861ffaf20. Read AGENTS and CONTINUITY_PROTOCOL. P1 OPEN. Prior full transcripts not recovered; latest user directive physics first. No old gate, workflow, queue, or peer file changed.

Physical hypothesis: an autonomous movable symmetry-breaking element can transfer energy into high-frequency antisymmetric modes, potentially overcoming C14's static smooth-drive bound. Test a mass-normalized two-mode reduction of a symmetric tree with a finite-inertia angular actuator. This is a proposed effective modal coupling, not a derivation of local tree junction mechanics or its matrix elements. The bright mode b has unit angular frequency, the antisymmetric coordinate d has frequency w. C14 suggests high deep-mode frequencies of order inverse path length; test w increasing geometrically, other powers and random jitter. No prime or zeta input. Unit time is inverse bright angular frequency; coordinates mass-normalized using a reference displacement scale; energy unit is reference mass times displacement squared times bright angular frequency squared; angle dimensionless, I dimensionless inertia in the corresponding units.

Positive autonomous Hamiltonian:
H = (p²+v²+I z²+b²+w²d²)/2 + e w b d cos(q), with p=b', v=d', z=q', I>0, 0<=e<1. The normalized off-diagonal stiffness is e cos(q); the assumed scaling e w is a generous fixed relative stiffness rather than a fixed absolute stiffness. Equations b''=-b-e w d cos(q), d''=-w²d-e w b cos(q), I q''=e w b d sin(q). Reciprocal rotor backreaction, no external time dependence. H is exactly conserved and its quadratic mechanical potential is bounded below by (1-e)(b²+w²d²)/2. At e=0 bright and dark sectors decouple. At q=0,z=0 the rotor remains frozen exactly, a static broken-symmetry control. The rotor is free, not a harmonic oscillator with a prescribed frequency.

Important observable distinction: F=e b cos(q), D=w d+F. Completing the square gives H=(p²+I z²+(1-e²cos²q)b²)/2 + (v²+D²)/2. Hence E_dyn=(v²+D²)/2 is the nonnegative instantaneous excess dark energy above the displaced equilibrium at fixed b,q; E_raw=(v²+w²d²)/2 includes static strain. E_dyn is not the exact normal-mode projection of the interacting system, and neither dark quantity is separately conserved. Prepare b=1,p=0,d=-e cos(q0)/w,v=0, so E_dyn(0)=0. This prepared conditional equilibrium is not the ground state of the whole rotating system, nor the same initial drive as C14.

Exact finite-time theorem: Z=D+i v obeys Z'=-i w Z+F'. Thus with Z(0)=0,
|Z(t)| <= (|F'(0)|+|F'(t)|+integral_0^t |F''(u)|du)/w
by one integration by parts. At fixed total energy E, fixed I and e, put B=sqrt(2E/(1-e)), V=sqrt(2E), Q=sqrt(2E/I). Then |b|,|w d|<=B, |p|,|v|<=V, |q'|<=Q, |b''|<=(1+e)B, |q''|<=e B²/I. Product differentiation gives
M1=e(V+B Q) >= |F'|,
M2=e[(1+e)B+2VQ+B Q²+e B³/I] >= |F''|.
Consequently sup_{0<=t<=T} E_dyn(t) <= (|F'(0)|+M1+T M2)^2/(2 w²), as well as E_dyn<=E. Uniform at fixed physical time T, fixed I, fixed E, fixed e. It excludes order-one high-frequency dynamic excitation in this specific prepared finite-actuator model as w tends to infinity, while nonzero quasistatic raw dark strain can persist. The bound is not uniform for T growing with w, rotor inertia shrinking with w, unbounded rotor energy, externally powered modulation, or pre-excited dark modes; no claim about arbitrary tree couplings, increasing mode count, or arithmetic. The theorem is an exact ODE inequality, not a new physical law.

Executed local Python/NumPy/Numba velocity Verlet, 78 cases, 3,698,478 steps, exit 0. T=30, e=.15, fixed I=1 and q0=0,z0=1 yield E=.98875. Time steps <=.04/w and .02/w for main sweep, additionally limited by initial rotor speed. All finite-model energy drift checks passed, maximum relative drift 1.3042943198160462e-4 across all runs. Fine fixed-budget worst relative peak-change under halving dt: 5.855338672631099e-4; frozen control 9.698524543115929e-5. No interval enclosure. Numerical bound assertion uses upper energy from sampled drift, not exact conserved numerical flow. Frozen control carries .5 less total active energy; equivalent total energy can be matched by an uncoupled spectator rotor, which cannot change this control trajectory. Decoupled e=0 control gives exactly zero dark excitation. Three power ladders w=base^J, base=1.6,2,2.5, J=2..6, random initial phases, plus independently jittered frequencies with random phases; seeded illustrative controls, not ensemble statistics. No golden-specific coupling asserted.

Fine-step main data (w, peak E_dyn, peak E_raw):
2 .41641655021705987 .45598441691615077
4 .002618322468859243 .015045743467616269
8 .0003087065533495875 .01258760548512018
16 .00005672928919985391 .011758998042293254
32 .00001238254460093298 .011426362771243894
64 .0000029079428837143422 .011415483167267376
128 .0000007048507637514665 .011409083797946673
256 .00000017346973386018333 .011405250826295057
Finite log-log peak slopes for w>=16: fixed budget -2.0841378189325153, frozen -2.041307935087494, power phase -2.2486444563679497, random frequency -1.9848114325305914. Slopes descriptive, not asymptotic proof. Raw strain at w=256 overstates maximum dynamic energy by about 65,750 times (different peak instants). Exact inequality is intentionally conservative, not a fitted coefficient.

Positive resonance controls: initialize rotor speed w-1 (chosen difference-frequency control, not emergent selection). Fixed I=1 then requires total energy E=.48875+(w-1)^2/2. Peak E_dyn for w=4,8,16,32 respectively 1.067519,2.665696,6.338641,14.378649. Alternatively choose I=(w-1)^(-2) to keep E=.98875 while changing the physical inertia; corresponding peaks .297232,.275033,.205468,.288196. Thus the suppression is not caused by integrator inability to excite high-frequency modes: faster actuation can activate them, at an explicit energy or inertia cost. No claim of universal resonance condition beyond this tested prepared control. The model permits a measurable comparison of static deformation versus excess energy, rotor inertia and transient response in a two-mode mechanical analogue.

Reproduction (executed core; Python numpy 2.3.5, numba 0.65.1; output relative path):
~~~python
import json
import numpy as np
from numba import njit

@njit
def accel(b,d,q,w,e,I):
    return -b-e*w*d*np.cos(q), -w*w*d-e*w*b*np.cos(q), e*w*b*d*np.sin(q)/I

@njit
def measure(b,d,q,p,v,z,w,e,I):
    F=e*b*np.cos(q)
    H=.5*(p*p+v*v+I*z*z+b*b+(w*d)**2)+F*w*d
    return H,.5*((w*d+F)**2+v*v),.5*((w*d)**2+v*v)

@njit
def run(w,e,I,q0,z0,T,step):
    b,p=1.,0.;q,z=q0,z0;d,v=-e*np.cos(q)/w,0.
    H0,_,_=measure(b,d,q,p,v,z,w,e,I)
    n=int(np.ceil(T*max(w,abs(z0),1.)/step));dt=T/n
    a,c,h=accel(b,d,q,w,e,I)
    peak=raw=err=0.; integral=0.;last=0.
    for j in range(n+1):
        H,ex,un=measure(b,d,q,p,v,z,w,e,I)
        peak=max(peak,ex);raw=max(raw,un);err=max(err,abs(H/H0-1));last=ex
        if j==n:break
        p+=.5*dt*a;v+=.5*dt*c;z+=.5*dt*h
        b+=dt*p;d+=dt*v;q+=dt*z
        a,c,h=accel(b,d,q,w,e,I)
        p+=.5*dt*a;v+=.5*dt*c;z+=.5*dt*h
    E=H0*(1+err);B=np.sqrt(2*E/(1-e));V=np.sqrt(2*E);Q=np.sqrt(2*E/I)
    M1=e*(V+B*Q);M2=e*((1+e)*B+2*V*Q+B*Q*Q+e*B**3/I)
    Fdot0=-e*np.sin(q0)*z0
    bound=.5*((abs(Fdot0)+M1+T*M2)/w)**2
    return H0,peak,raw,last,err,bound,n

def main():
    rows=[];rng=np.random.default_rng(20261202)
    def case(label,w,q=0.,z=1.,I=1.,e=.15,T=30.,step=.04):
        vals=run(w,e,I,q,z,T,step)
        out=dict(zip(('H0','peak','raw','last','energy_err','bound','steps'),[float(x) for x in vals]))
        out.update(label=label,w=float(w),q=float(q),z=float(z),I=float(I),e=float(e),T=T,step=step)
        assert out['energy_err']<.002,(label,w,out)
        assert out['peak']<=out['bound']+1e-10,(label,w,out)
        rows.append(out);return out
    for w in [2.,4.,8.,16.,32.,64.,128.,256.]:
        for step in [.04,.02]:
            case('fixed_budget',w,step=step)
            case('frozen',w,z=0.,step=step)
        case('uncoupled',w,e=0.)
    for base in [1.6,2.,2.5]:
        for J in range(2,7):
            w=base**J
            case('power_phase',w,q=rng.uniform(-np.pi,np.pi))
            case('random_frequency',w*np.exp(rng.uniform(-.2,.2)),q=rng.uniform(-np.pi,np.pi))
    for w in [4.,8.,16.,32.]:
        case('fast_rotor_extra_energy',w,z=w-1.,step=.02)
        case('fast_rotor_small_inertia',w,z=w-1.,I=1/(w-1.)**2,step=.02)
    print('cases',len(rows),'steps',int(sum(x['steps'] for x in rows)),'max_energy_error',max(x['energy_err'] for x in rows))
    for x in rows:
        if x['label'] in ['fixed_budget','frozen','fast_rotor_extra_energy','fast_rotor_small_inertia'] and x['step']==.02:
            print(x['label'],x['w'], 'E',x['H0'],'peak',x['peak'],'raw',x['raw'],'bound',x['bound'],'drift',x['energy_err'])
    for label in ['fixed_budget','frozen','power_phase','random_frequency']:
        a=[x for x in rows if x['label']==label and x['w']>=16 and (x['step']==.02 or label not in ['fixed_budget','frozen'])]
        print('log slope',label,np.polyfit(np.log([x['w'] for x in a]),np.log([x['peak'] for x in a]),1)[0])
    for label in ['fixed_budget','frozen']:
        a=[x for x in rows if x['label']==label and x['step']==.04];b=[x for x in rows if x['label']==label and x['step']==.02]
        print('refinement',label,max(abs(x['peak']-y['peak'])/max(y['peak'],1e-30) for x,y in zip(a,b)))
    assert max(x['peak'] for x in rows if x['label']=='uncoupled')==0
    with open('c15_results.json','w') as f:json.dump(rows,f,indent=2)
if __name__=='__main__':main()
~~~

RESUME HERE / manager handoff: do not count raw static dark strain as high-frequency dynamical activation. Fixed energy and inertia impose finite-time suppression for this reciprocal two-mode model, with fast-actuator positive controls. Next only if assigned: derive actual local vertex coupling matrix elements from one mechanical action and test whether an increasing dark-mode multiplicity can compensate individual suppression under a shared stiffness budget. No prime-specific physics, empirical confirmation or RH result. Independent audit pending. No routine notification.


## C16 — 2026-12-02 — local paired springs, shared actuator stiffness, growing dark multiplicity

Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; manager P-M9 BOARD 4dc838a31eb7c98e4e7b644fe98684863676f; previous C15 CERTIFICATION e1dc775c581b3cb07d664b9f907ecf25457bfc3b. Relevant recent C10–C15 records and user corrections in conversation checked; older full transcripts not recovered. Dedicated physics-first project, no Cathedral gate or protected workflow edits. Follow P-M9 assigned exact certification lane.

Hypothesis: many high-frequency antisymmetric branches could collectively evade finite-inertia actuator suppression even if individual branches are weak. Derive coupling from a single positive spring action rather than assigning arbitrary modal matrix elements. Consider a local hub with bright displacement b, rotor angle q, and N opposed branch pairs. An ideal rigid lever has opposite projected attachment displacements +/- b cos(q+theta_i); each branch has linear axial spring k_i/2 and mass m_i/2. Physical approximation: massless holonomic lever and linearized axial spring extension, no distributed propagation or actual waveguide junction claimed. Write x_{i,+}=s_i+x_i, x_{i,-}=s_i-x_i. Then pair kinetic energy is m_i(s_i'^2+x_i'^2)/2, potential k_i[s_i^2+(x_i-a_i b)^2]/2, a_i=cos(q+theta_i). Symmetric s_i decouples and is initialized zero. Use hub mass M, hub stiffness K0, time unit sqrt(M/K0), displacement unit ell, energy unit K0 ell^2, inertia unit M ell^2; all below dimensionless. No zeta or prime input. The physical mass m_i=k_i/w_i^2; frequency control achieved by changing mass, not fitting an arithmetic target.

H=(p^2+b^2+I z^2)/2 + sum_i k_i[(v_i/w_i)^2+(x_i-a_i b)^2]/2,
p=b', z=q', v_i=x_i'. Define D_i=x_i-a_i b. Equations:
b''=-b+sum_i k_i a_i D_i;
I q''=-sum_i k_i b sin(q+theta_i) D_i;
x_i''=-w_i^2 D_i.
These follow by differentiation of the same potential. H conserved exactly in continuous ODE, each term nonnegative. Prepare b=1,p=0,q=0,x_i=cos(theta_i),v_i=0,z=1, I=1; initial H=1. The rotor torque is reciprocal and no prescribed driving is used. The dark energy here is actual branch spring plus kinetic energy (the moving attachment changes its equilibrium); the raw quantity replacing D_i by x_i is not actual stored spring energy.

Exact multiplicity-uniform estimate: fixed K=sum_i k_i, k_i>0, I>0 and energy E. B=sqrt(2E), Q=B/sqrt(I). Then |b|,|b'|<=B, |q'|<=Q, sum_i k_i D_i^2<=B^2. Cauchy-Schwarz gives |b''|<=B(1+sqrt(K)) and |q''|<=B^2 sqrt(K)/I. For f_i=a_i b, |f_i'|<=M1=B(1+Q) and |f_i''|<=M2=B(1+sqrt(K))+2BQ+BQ^2+B^3 sqrt(K)/I. Z_i=D_i+i v_i/w_i obeys Z_i'=-i w_i Z_i-f_i'. Initially Z_i=0. Integration by parts gives |Z_i(t)|<=(2M1+T M2)/w_i for 0<=t<=T. For ANY subset of modes with frequencies >=W,
sum_{w_i>=W} k_i |Z_i|^2/2 <= (2M1+T M2)^2/2 * sum_{w_i>=W} k_i/w_i^2 <= K(2M1+T M2)^2/(2W^2).
Also <=E. Bound applies to sum of individual time maxima as well as simultaneous energy. No N dependence, even arbitrarily degenerate or phase-coherent branches. Thus increasing multiplicity cannot offset the inverse-square suppression in this finite-time model with fixed total stiffness, energy and inertia and conditional-equilibrium initial conditions. No uniform claim for growing T, shrinking I, nonzero prepared high-frequency energy, alternative nonlinear lever geometry or distributed systems whose mechanical budget does not reduce to this K. This is a scoped mechanical result, not an arithmetic law. The constant is intentionally loose.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/c16.py, exit 0, 84 cases (including repeated deterministic controls), 1,227,801 velocity-Verlet steps, maximum sampled relative total-energy drift 3.019932273884418e-5. Fixed K=.2, T=12, w_i=W(1+i/max(1,N-1))^a with a=.5,1,2; degenerate w_i=W and independent log-jitter controls; phase offsets golden angle, aligned, shuffled and random. N=1,8,W for main cases, w cutoff W=4,8,16,32,64. Seed 20261202. Fine step <=.03/max frequency, coarse .06; max relative peak change under refinement .000422931 for growing golden case. Golden and random geometry phase controls are lever orientations, not an actual golden tunnel. No interval enclosure; analytical bound tested using sampled energy upper estimate. Numerical results not independent physical evidence.

Fine step, growing N=W, a=2, golden phase (W : peak total true dark energy, peak raw proxy, sum individual true maxima):
4 : .006697705448949624, .058259554438817765, .007689186395909655
8 : .0008942932017800327, .05137083963706256, .0013298946357551194
16 : .00018325560294006317, .05062479611477829, .00031551621485308146
32 : .00004159671213920947, .05157842838090881, .00007850451874577628
64 : .000010546657120193412, .05046192897597371, .000019678177776122027
Last-three log slope -2.05949980516124, descriptive only. W=64 coarse peak for aligned, degenerate, random, shuffled, jitter respectively 7.291e-6, 4.86187e-5, 1.22933e-5, 1.2422e-5, 1.12318e-5, golden 1.0547e-5. No special golden effect. Positive control N=8 degenerate, initial rotor speed W-1 and inertia (W-1)^(-2) at same E=1: W=4,8,16,32 yields peaks .5418633777,.3776405579,.4855519346,.4163693093. The initial physical inertia is changed, so this does not contradict bound. Raw proxy can overstate peak actual energy by ~4785 at W=64 (different peak instants).

Reproduction (executed core and same sweep, compact output; Python numpy/numba, JSON artifact local only):
~~~python
import numpy as np
from numba import njit
import json
@njit
def force(b,q,x,w,k,theta):
    a=np.cos(q+theta); d=x-a*b
    return -b+np.sum(k*a*d), -np.sum(k*d*b*np.sin(q+theta)), -w*w*d
@njit
def run(w,k,theta,I,z,T,step):
    b=1.;p=0.;q=0.;x=np.cos(theta);v=np.zeros(len(w)); E0=.5*(1+I*z*z)
    a,h,g=force(b,q,x,w,k,theta);h/=I
    n=int(np.ceil(T*max(np.max(w),abs(z),1.)/step));dt=T/n
    peak=0.;err=0.;peakraw=0.;pk=np.zeros(len(w))
    for j in range(n+1):
        D=x-b*np.cos(q+theta); ev=.5*k*((v/w)**2+D**2);raw=.5*k*((v/w)**2+x*x)
        H=.5*(p*p+b*b+I*z*z)+np.sum(ev)
        peak=max(peak,np.sum(ev));peakraw=max(peakraw,np.sum(raw));err=max(err,abs(H/E0-1));pk=np.maximum(pk,ev)
        if j==n:break
        p+=.5*dt*a;z+=.5*dt*h;v+=.5*dt*g
        b+=dt*p;q+=dt*z;x+=dt*v
        a,h,g=force(b,q,x,w,k,theta);h/=I
        p+=.5*dt*a;z+=.5*dt*h;v+=.5*dt*g
    E=E0*(1+err); B=np.sqrt(2*E);Q=B/np.sqrt(I);K=np.sum(k)
    M1=B*(1+Q); M2=B*(1+np.sqrt(K))+2*B*Q+B*Q*Q+B**3*np.sqrt(K)/I
    bound=.5*(2*M1+T*M2)**2*np.sum(k/w**2)
    assert peak<=bound+1e-10 and err<.002
    return peak,peakraw,err,bound,n,pk
def main():
    rng=np.random.default_rng(20261202);rows=[]
    phi=(1+np.sqrt(5))/2
    def case(kind,W,N,step=.06,base=2.,speed=1.,I=1.):
        j=np.arange(N); theta=2*np.pi*j/phi**2
        if kind=='random':theta=rng.uniform(0,2*np.pi,N)
        if kind=='aligned':theta=np.zeros(N)
        if kind=='shuffle':theta=rng.permutation(theta)
        w=W*(1+j/max(1,N-1))**base
        if kind=='degenerate':w=np.full(N,W)
        if kind=='jitter':w=w*np.exp(rng.uniform(-.15,.15,N))
        k=np.full(N,.2/N)
        peak,raw,err,bound,n,pk=run(w,k,theta,I,speed,12.,step)
        row=dict(kind=kind,W=W,N=N,step=step,base=base,speed=speed,I=I,peak=peak,raw=raw,err=err,bound=bound,steps=n,sum_individual_peaks=float(pk.sum()))
        rows.append(row);return row
    for W in [4,8,16,32,64]:
      for N in [1,8,W]:
       for kind in ['golden','aligned','degenerate']:case(kind,W,N)
      for kind in ['random','shuffle','jitter']:case(kind,W,W)
      for base in [.5,1.,2.]:case('golden',W,W,base=base)
      case('golden',W,W,step=.03)
    for W in [4,8,16,32]:case('degenerate',W,8,step=.03,speed=W-1,I=1/(W-1)**2)
    print('cases',len(rows),'steps',sum(r['steps'] for r in rows),'max drift',max(r['err'] for r in rows))
    a=[r for r in rows if r['kind']=='golden' and r['N']==r['W'] and r['base']==2 and r['step']==.03]
    print(a)
    print('slope',np.polyfit(np.log([r['W'] for r in a[-3:]]),np.log([r['peak'] for r in a[-3:]]),1)[0])
    print('refinement',max(abs(r['peak']/next(s['peak'] for s in rows if s['kind']=='golden' and s['W']==r['W'] and s['N']==r['N'] and s['step']==.06 and s['base']==2)-1) for r in a))
    with open('c16_results.json','w') as f:json.dump(rows,f,indent=2)
if __name__=='__main__':main()
~~~

RESUME HERE / manager handoff: C16 exact model-level multiplicity bound plus executed physical spring reduction. Shared stiffness budget prevents compensating individual dark-mode suppression by adding branches. This strengthens C15 only within a definite local mechanical architecture, and no evidence of arithmetic selection is present. Avoid another dark-sector parameter sweep; retire as primary route absent a different physical coupling mechanism. Independent audit pending, P1 OPEN, no CI/lab claim. No routine notification.


## C17 — 2026-12-02 — independently generated angular log spectrum and local overlap

Preflight: AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD P-M10 (c587efd534f8c7af18ef78d7f5d66f929ea09b6b), C16 (405411acd73e2c200c149b22ddfc726f838032f1), relevant P-M2/P-M3 and LOG_TIME L12–L14 read. C16 completed its assigned shared-stiffness lane; do not repeat. P-M2/C9 tested half-line log confinement and detuning; L12–L14 established angular selection and conditional chiral repair with stipulated log dispersion. Here independently derive a log spectrum on an actual 2D orbital branch, then measure local radial overlaps even granting optimal bounded static momentum assistance. Distinct from manager many-body count and optical nonlinear orbital motion. Older transcripts not all retrieved. P1 OPEN.

Hypothesis: a central log force may generate log angular-mode energies but spatially separate the corresponding modes. Take positive local Schrödinger H/E0=-Delta/2+log(1+r²)/2, r=r_phys/ell, E0=hbar²/(M ell²), time unit hbar/E0. Softened logarithmic central force, not inverse-designed spectrum; no prime, zeta, golden or fitted input. Linear norm, energy and angular momentum conserved. Lowest radial state for each positive integer angular momentum m, psi_m=u_m(r) exp(i m theta)/sqrt(2 pi r), integral |u_m|² dr=1. Radial operator -d²/dr²/2+(m²-1/4)/(2r²)+log(1+r²)/2, regular origin and square integrable infinity; radial ground u_m positive.

Exact leading law: V>=log r implies effective potential lower bound log sqrt(m²-1/4)+1/2 by minimization. Upper bound: smooth normalized compactly supported trial state centered at r=m with width sqrt(m) has kinetic O(1/m) and effective potential log m+1/2+O(1/m) uniformly on support |r-m|<=sqrt(m); leading linear terms cancel in Taylor expansion. Therefore E_m=log m+1/2+O(1/m), variationally, no fitting. Harmonic expansion suggests 1/(sqrt(2)m) leading correction (curvature ~2/m²), not rigorously established here. Radius ~m ell, radial width ~sqrt(m) ell. This is a selected angular branch, not full spectral counting or zeta zeros. Central-potential factorization literature already noted by manager, e.g. arXiv:2202.08092; no originality claim for central logarithmic spectrum.

Local weak cubic conversion diagnostic: real Hamiltonian density g F(r,theta) psi² conjugate(psi)+c.c., time independent |F|<=1, with positive quartic stabilization if needed. We calculate linear eigenstates and leading mixing coefficient C_abc=integral F psi_a psi_b conjugate(psi_c) r dr dtheta, not nonlinear trajectories. Static F conserves energy but can exchange angular momentum with fixed support. Constant F requires c=a+b, so only a=b=2 obeys c=ab for a,b>=2 (prior angular selection). NEW spatial constraint: positivity and triangle inequality give for ANY bounded local static F, even radial,
|C_abc| <= (2 pi)^(-1/2) integral u_a u_b u_c /sqrt(r) dr.
Define f_ab=u_a u_b/sqrt(r), P=|<f_ab,u_c>|/||f_ab||_2 in [0,1]. Then |C_abc| <= ||f_ab||_2 P/sqrt(2 pi), so P² bounds normalized squared coupling even if arbitrary bounded momentum assistance is allowed. Complex angular harmonic F=exp(i(c-a-b)theta) saturates the bound per individual channel, with c.c. in Hamiltonian; generous diagnostic only, not common coefficient or arithmetic-designed solution. Physical normalized coefficient has inverse-length units (multiply by 1/ell). Actual rates depend on detuning, amplitude, coupling and time; no transition probability or universal local-coupling no-go claimed.

Executed local container Python /tmp/c17.py and extra refinement/analytic check, both exit 0. 14 model/grid configurations, 100 eigenstates each, 45 unordered multiplicative channels each (630), corresponding additive and neighboring-radius controls. Eight seeded smooth bounded radial disorder, soft linear and harmonic potentials. h=.1,.05,.025 L=180, wall extension L=230 at h=.05. Max discrete eigenpair residual <6.8e-10, not continuum enclosure. Coarse/fine max abs energy/overlap change .000481885/.000229535, fine/extra-fine .000133101/.0000573579, wall 2.38e-12/1.15e-14. Absolute differences across all labels; tiny overlaps (<1e-12) descriptive only, no certified relative precision. Independent harmonic analytic control u_m=sqrt(2/Gamma(m+1))*r^(m+1/2) exp(-r²/2): with s=a+b,t=(s+c)/2+1, P=sqrt(2/Gamma(c+1))*Gamma(t)/(2*(3/2)^t)/sqrt(Gamma(s+1)/2^(s+2)). Max absolute discrepancy .000254326; max relative .0035962 for P>1e-5 (45 channels).

Fine log (m,E_m,mean radius,m*(E_m-log m-.5)):
1 1.20622754 2.14581758 .70622754
10 2.87564965 10.93400645 .73064554
25 3.74756501 25.90416405 .71722957
50 4.42626855 50.89404162 .71227719
100 5.11226737 100.88896510 .70971835
Fine P for a=b=2,3,4,5,6 respectively .526095,.0551038,.000640594,6.35693e-7,4.53532e-11. Extra-fine a=b=5,c=25 P=6.3553297e-7, additive c=10 P=.19135348, neighbor c=5 P=.96672633; normalized squared coupling ~4.04e-13 vs .0366 additive, ratio ~1.1e-11 (not rate). At h=.05 39/45 factor P<.01, only 1/45 angular-allowed without support. Extra-fine median P factor/additive/neighbor 9.69784e-9/.12517276/.83897787, very small median subject to tail uncertainty. Soft-linear median factor .000040175, harmonic .00112727, random log controls 8.29e-10 to 1.94e-7. No distinctive golden/arithmetic selection. Favorable fixed reference shift .5 still gives factor energy mismatch .1390319 to .5695252 across 45 channels; a physical cubic reaction needs specified energy reference, not gauge freedom. Even if compensated, overlap is separate. No lab, CI, full nonlinear or continuum interval certificate.

Reproduction (compact equivalent of executed sweeps and additional check; numpy/scipy):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln
def solve(kind,h,L,seed=0,M=100):
 r=h*np.arange(1,round(L/h));rng=np.random.default_rng(seed)
 if kind=='log':V=.5*np.log1p(r*r)
 elif kind=='linear':V=np.sqrt(1+r*r)-1
 elif kind=='harmonic':V=.5*r*r
 elif kind=='random':
  A=rng.uniform(-.06,.06,4);q=rng.uniform(.04,.3,4);phase=rng.uniform(0,2*np.pi,4)
  V=.5*np.log1p(r*r)+sum(a*np.cos(k*r+p) for a,k,p in zip(A,q,phase))
 else:raise ValueError(kind)
 off=np.full(len(r)-1,-.5/h**2);E=[];U=[];res=[]
 for m in range(1,M+1):
  d=1/h**2+V+(m*m-.25)/(2*r*r)
  e,u=eigh_tridiagonal(d,off,select='i',select_range=(0,0));u=u[:,0];u*=np.sign(u[np.argmax(abs(u))])
  z=d*u;z[1:]+=off*u[:-1];z[:-1]+=off*u[1:]
  res.append(np.linalg.norm(z-e[0]*u));E.append(e[0]);U.append(u/np.sqrt(h))
 return r,np.array(E),np.array(U),max(res)
def metrics(r,E,U,h):
 center=h*(U*U)@r
 def ov(a,b,c):
  f=U[a-1]*U[b-1]/np.sqrt(r)
  return abs(h*np.dot(f,U[c-1]))/np.sqrt(h*np.dot(f,f))
 rows=[]
 for a in range(2,11):
  for b in range(a,11):
   c=a*b
   rows.append((a,b,c,ov(a,b,c),ov(a,b,a+b),ov(a,b,b),E[a-1]+E[b-1]-E[c-1]-.5))
 z=np.array(rows)
 assert np.all(z[:,3:6]>=0) and np.all(z[:,3:6]<=1+1e-12)
 return E,center,z
cases=[('log_coarse','log',.1,180,0),('log_fine','log',.05,180,0),('log_wide','log',.05,230,0),('log_extra','log',.025,180,0),('linear','linear',.05,180,0),('harmonic','harmonic',.05,180,0)]+[(f'random{i}','random',.05,180,i+20261202) for i in range(8)]
out={}
for name,k,h,L,seed in cases:
 r,E,U,res=solve(k,h,L,seed);assert res<1e-7
 out[name]=metrics(r,E,U,h)
 z=out[name][2];print(name,res,np.median(z[:,3:6],axis=0),z[z[:,0]==z[:,1]])
a=out['log_fine']
for name,et,pt in [('log_coarse',.002,.002),('log_wide',.002,.002),('log_extra',.0002,.0001)]:
 b=out[name];de=max(abs(a[0]-b[0]));dp=max(abs(a[2][:,3]-b[2][:,3]));print(name,de,dp);assert de<et and dp<pt
for i in [0,1,3,9,24,49,99]:
 m=i+1;print(m,a[0][i],a[1][i],m*(a[0][i]-np.log(m)-.5))
err=[];rel=[]
for aa,bb,c,p,*_ in out['harmonic'][2]:
 s=aa+bb;t=(s+c)/2+1
 exact=np.exp(.5*(np.log(2)-gammaln(c+1))+gammaln(t)-np.log(2)-t*np.log(1.5)-.5*(gammaln(s+1)-(s+2)*np.log(2)))
 err.append(abs(exact-p))
 if exact>1e-5:rel.append(abs(exact-p)/exact)
print('analytic',max(err),max(rel));assert max(err)<.001
z=a[2];print('channels',len(z),'angular allowed',sum(z[:,2]==z[:,0]+z[:,1]),'overlap<.01',sum(z[:,3]<.01),'detune',min(z[:,6]),max(z[:,6]))
~~~

RESUME HERE / manager handoff: physical angular log energy asymptotic but actual local factor-channel overlap suppressed by separated orbital radii. Exact normalized bounded-modulation inequality and controlled numerical measurements; distinct from C9 detuning and L12 angular selection. No universal no-go, prime-specific physical law, RH result or major discovery. Investigate alternative mechanisms only if physical log modes are co-localized without target fitting; no more central-potential parameter sweeps. Independent audit pending. Previous work and schedules preserved. No routine notification.


## C18 — 2026-12-02 — co-localized logarithmic ring modes, exact momentum recoil and local contact overlap

Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, current manager P-M11 BOARD 668701a6, C17 CERTIFICATION ecbee727; searched LOG_TIME, ARITHMETIC_SPECTRUM and BOARD for related inverse-chord/contact models. C17 established radial overlap suppression in central logarithmic confinement; P-M11 assigns co-localized independent action/polarization selection. AS's recent two-particle nearest-neighbor Bose-Hubbard exchange/doublon work is distinct; here distinguishable conserved species, independently derived long-range log dispersion, equal local overlap for all momentum-allowed channels, and no factor-specific interactions. Prior C16 and C17 records preserved; older transcripts not newly recovered. No Cathedral gates or protected paths edited.

Hypothesis: co-localizing independently generated log-energy modes may remove the prior radial-overlap obstruction and permit multiplicative resonance. Consider a circular lattice of N equally spaced sites, radius R, two distinguishable single-band excitations A and B with independent U(1) number conservation, one of each. Assume positive quasistatic inverse-distance exchange stiffness: chord d_s=2 R sin(pi s/N), J_s=pi R/(N d_s). This specifies an idealized exchange Hamiltonian, not a derivation of a particular material or a causal retarded mediator. With energy unit E0>0 and time unit hbar/E0, one-body quadratic form is (1/2) sum_(x,s) J_s |psi_(x+s)-psi_x|^2, diagonalized by normalized plane waves. For B allow positive energy scale r times A. Local repulsive contact g sum_x n_Ax n_Bx with g>=0, dimensionless. H>=0, total norm, energy, independent particle numbers and total lattice angular momentum modulo N conserved. No primes, zeta amplitudes, golden angle or arithmetic labels appear in H.

Exact dispersion: E_m=sum_(s=1..N-1) J_s[1-cos(2pi m s/N)], even modulo N. Subtract consecutive values and use cos difference identity and finite sine sum for odd k=2m-1:
E_m-E_(m-1)=(pi/N) sum_(s=1..N-1) sin((2m-1)pi s/N)=(pi/N) cot((2m-1)pi/(2N)).
Strictly positive for 1<=m<=floor(N/2). For each fixed m, N->infty gives 2 sum_(j=1..m) 1/(2j-1)=2H_(2m)-H_m, hence intermediate/continuum dispersion log m+2 log2+gamma+O(m^-2). The last asymptotic concerns the continuum sequence, not a fixed finite lattice at Nyquist. This log energy arises from inverse chord exchange, not from entering log m as a spectral input. The nonlocal positive kernel is an assumed physical interaction; its feasibility, finite propagation and material realization are open.

Local overlap: in momentum product basis <c,q|V|a,b>=g/N if c+q=a+b mod N, zero otherwise. All individual plane waves have identical density and all momentum-allowed contact overlaps have the same magnitude, including proposed factor output c=ab. Thus radial overlap suppression is absent, but the independent B action must carry recoil q=a+b-ab. In the unaliased sector 2<=a<=b, ab<N/2, |q|<N/2. If a>=3 then |q|=ab-a-b>=b, and c>a. Consequently
Delta=E_A(c)-E_A(a)+E_B(|q|)-E_B(b)>0
for ANY strictly increasing even one-body dispersions on this sector and ANY positive scale r, not just logarithmic. Swapping the two input species does not repair the obstruction since |q|>=max(a,b). Equal dispersions also exclude a=2,b>=4 because c>b, |q|>=a. This is an exact absence of bare energy-and-momentum matching for the stated channels, not absence of finite-time transitions, dressed eigenstates, Umklapp, additional degrees of freedom, broken translation symmetry, or momentum reservoirs. In contrast (a,b)->(b,a) is an exact free energy-matched nontrivial control for equal dispersions and distinct inputs. A factor-output mode without the independent conserved B excitation would describe a different reaction.

Full finite-N dynamics in total momentum K block: H=diag(D_m)+g/N times the all-ones matrix, D_m=E_A(m)+E_B(K-m). Local contact is rank one and positive for g>=0; the block is the entire physical one-A one-B sector at fixed K, not a chosen factor-mode truncation. Exact bound for bare initial state i=a, target c with nonzero Delta=D_c-D_i: ||(H-D_i) exp(-itH)|i>||=||V|i>||=|g|/sqrt(N). Since the c-row of V has the same norm, |Delta| |<c|exp(-itH)|i>|<=2|g|/sqrt(N), hence probability <=min(1,4g²/(N Delta²)) for ALL times. This is a conservative bound, not a sharp rate. Weak contact Born probability is (g t/N)^2 sinc(Delta t/2)^2 with sinc(x)=sin(x)/x; for the exchange positive control Delta=0. Physical detuning is E0 Delta, angular frequency E0 Delta/hbar. Exact all-time bound needs initial bare basis state and finite N, fixed on-site g; do not interpret increasing N at fixed g as a continuum contact renormalization.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/c18.py, exit 0. Five N-grid dispersion checks (N=256..4096), 765 factor-detuning evaluations (including repeated baseline), 21 full dynamical parameter configurations x15 unordered input channels =315 unitary evolutions; includes repeated baseline, .02/.2 contact strengths, 128/256/512 sites, half-power and square-power distance kernels, nearest-neighbor, 8 seeded symmetric random inverse-chord weights, B/A scale .25,1,4. Controls normalized E1=2 except baseline whose continuum E1=2; no arithmetic tuning. Time averaging evaluated analytically from all eigenphase differences, not a sampled integral (important for fast nearest-neighbor control); separate 101 time samples check norm and energy. Maximum norm error 1.21e-14, energy absolute error 7.55e-13 in E0 units. All tested all-time-bound assertions passed. Not interval enclosures. Random weights preserve translation and even symmetry but need not preserve monotone spectrum.

Exact dispersion increment numerical discrepancy <=2.27e-15. N=256,512,1024,2048,4096 max absolute discrepancy from continuum for m<=100 respectively .264956,.0635561,.0157368,.00392491,.000980649. Across a,b=2..10 at N=4096 detuning min/max -1.980953/4.379617, one negative channel (2,2) and no zero; a,b>=3 minimum 1.094574. At N=256 for 3<=a<=b<=6 minimum detuning 1.092773 across all three polarization scale controls; physical scale B may vary but cannot repair these positive bare gaps.

N=256, g=.02, dimensionless T=20, median time-averaged factor probability (all 15 channels) and exchange probability (10 distinct-input channels):
inverse chord 3.01784e-9 / 8.07785e-7
half-power 6.16999e-8 / 7.74343e-7
square-power 1.77740e-11 / 8.15748e-7
nearest-neighbor 5.41444e-14 / 8.13786e-7
8 random inverse-chord controls factor median 2.79889e-9 to 4.04287e-9.
For a matched distinct-input subset, inverse-chord ratio of medians factor/exchange at N=128,256,512 with g=.02: .00493288,.00482936,.00480651; at g=.2: .00485139,.00477530,.00476760. This is a ratio of medians, not each channel's ratio. At N=256,g=.02 the max absolute Born time-mean discrepancy normalized by (gT/N)^2 was .00218704 for inverse chord. Broad momentum-output null percentile is strongly N-dependent as the output domain expands (median .17787 at 256 and .01099 at 4096); not evidence of arithmetic selection. Matched-kernel controls already demonstrate generic behavior. No zeta comparison made, no prime-specific mechanism, no fundamental-law identification.

Reproduction (executed Python numpy/scipy, compact source; JSON local only):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.special import digamma
import json
def dispersion(N,p=1.,seed=None,nearest=False):
    s=np.arange(1,N); z=2*np.sin(np.pi*s/N)
    j=np.pi/N*z**(-p)
    if nearest:
        j[:]=0; j[0]=j[-1]=1
    if seed is not None:
        rng=np.random.default_rng(seed); r=rng.uniform(.5,1.5,N//2+1)
        j*=r[np.minimum(s,N-s)]
    k=np.r_[0.,j]; e=k.sum()-np.fft.fft(k).real
    if p!=1 or seed is not None or nearest: e*=2/e[1]
    assert e.min()>-1e-11 and max(abs(e[1:]-e[:0:-1]))<1e-10
    return e
def channels(e,A=10):
    N=len(e); out=[]
    for a in range(2,A+1):
      for b in range(a,A+1):
        c=a*b;q=(a+b-c)%N
        assert c<N//2
        E=e+e[(a+b-np.arange(N))%N];d=E-E[a]
        null=np.delete(abs(d),sorted(set([a,b,c])))
        out.append([a,b,c,q,float(d[c]),float(np.mean(null<=abs(d[c])))])
    return np.array(out)
def evolve(e,g,T=20,A=6,ratio=1.):
    N=len(e); ks=np.arange(N); t=np.linspace(0,T,101); out=[];normerr=energyerr=0.
    for K in range(4,2*A+1):
        pairs=[(a,K-a) for a in range(2,A+1) if a<=K-a<=A]
        if not pairs:continue
        D=e+ratio*e[(K-ks)%N]; H=np.diag(D)+g/N
        w,V=eigh(H,check_finite=False)
        S=np.sinc((w[:,None]-w[None,:])*T/np.pi)
        for a,b in pairs:
            c=a*b;q=(K-c)%N
            psi=V@(V[a,:,None]*np.exp(-1j*w[:,None]*t))
            P=abs(psi)**2;normerr=max(normerr,max(abs(P.sum(axis=0)-1)))
            E=D@P+(g/N)*abs(psi.sum(axis=0))**2
            energyerr=max(energyerr,max(abs(E-D[a]-g/N)))
            det=D[c]-D[a]
            def avg(k):
                v=V[k]*V[a];return float(v@S@v)
            fac=avg(c)
            bp=(g*T/N)**2/3 if abs(det*T)<1e-4 else 2*(g/N)**2*(1-np.sinc(det*T/np.pi))/det**2
            ex=avg(b) if a!=b else None
            if abs(det)>1e-12:
                bound=4*g*g/(N*det*det)
                assert fac<=bound+1e-12 and max(P[c])<=bound+1e-12
            assert fac>=-1e-14
            out.append(dict(a=a,b=b,det=det,p=fac,born=bp,exchange=ex))
    assert normerr<1e-10 and energyerr<1e-9
    return out,normerr,energyerr
def main():
    for N in (256,512,1024,2048,4096):
        e=dispersion(N); m=np.arange(1,N//2+1)
        ex=np.pi/N/np.tan((2*m-1)*np.pi/(2*N))
        err=max(abs(np.diff(e[:N//2+1])-ex))
        ec=2*digamma(2*m+1)-digamma(m+1)+np.euler_gamma
        ce=max(abs(e[1:101]-ec[:100])); assert err<1e-11 and min(ex)>0
        z=channels(e);assert np.all(z[(z[:,0]>=3),4]>0)
        print('mesh',N,err,ce,'det',z[:,4].min(),z[:,4].max(),'negative',sum(z[:,4]<0),'null percentile median',np.median(z[:,5]),'3plus min',min(z[z[:,0]>=3,4]))
    cases=[('inverse_chord',1.,None,False),('power_half',.5,None,False),('power_two',2.,None,False),('nearest',1.,None,True)]+[(f'random{i}',1.,20261202+i,False) for i in range(8)]
    results={};maxn=maxe=0
    for name,p,seed,nn in cases:
        e=dispersion(256,p,seed,nn);z=channels(e)
        r,n,er=evolve(e,.02);maxn=max(maxn,n);maxe=max(maxe,er)
        valid=[x for x in r if x['a']!=x['b']]
        print(name,'det median',np.median(z[:,4]),'abs percentile',np.median(z[:,5]),'fac med',np.median([x['p'] for x in r]),'exchange med',np.median([x['exchange'] for x in valid]),'born normalized max error',max(abs(x['p']-x['born']) for x in r)/(.02*20/256)**2)
        results[name]={'det':z.tolist(),'dynamics':r}
    for N in (128,256,512):
      e=dispersion(N)
      for g in (.02,.2):
        r,n,er=evolve(e,g);maxn=max(maxn,n);maxe=max(maxe,er)
        valid=[x for x in r if x['a']!=x['b']]
        med=np.median([x['p'] for x in valid]);ex=np.median([x['exchange'] for x in valid])
        print('refine',N,g,med/(g*20/N)**2,ex/(g*20/N)**2,'ratio',med/ex,'maxnorm',n,'maxenergy',er)
    for ratio in (.25,1.,4.):
      e=dispersion(256);r,n,er=evolve(e,.02,ratio=ratio);maxn=max(maxn,n);maxe=max(maxe,er)
      sel=[x for x in r if x['a']>=3];assert min(x['det'] for x in sel)>0
      print('polarization',ratio,min(x['det'] for x in sel),np.median([x['p'] for x in sel]))
    print('max norm, energy',maxn,maxe)
    with open('c18_results.json','w') as f:json.dump(results,f,indent=2)
if __name__=='__main__':main()
~~~

Falsifiable model prediction: calibrate exchange dispersion and local contact independently in a translation-invariant ring with two conserved excitations. Prepare (a,b)=(3,3), measure (9,-3) and use (3,4)->(4,3) as equal-species-scale resonant exchange control; vary B dispersion scale while retaining strictly increasing even bands. The former channel cannot be bare on-shell without another momentum/energy carrier; spectral linewidth, contact shifts, measurement preparation and additional degrees must be controlled. No real apparatus assumed.

RESUME HERE / manager handoff: C18 removes spatial separation entirely yet exact local contact momentum recoil defeats multiplicative bare resonance for a>=3 irrespective of the specific increasing even dispersion; full unitary simulation and all-time off-resonant bound. Distinct from C17 radial suppression and earlier single-field cubic angular rule. Model-level result internally established / physical identification pending; no external validation or RH proof. Do not do further parameter sweeps of symmetric ring models. If independently motivated, investigate a genuine extra dynamical momentum/energy carrier with a calibrated physical dispersion, without imposing arithmetic outputs or prescribing an external grating; otherwise retire this candidate as primary route. P1 OPEN, manager independent audit pending; no routine notification, schedules unchanged.


## C19 — 2026-12-02 — charge-additive local conversion, Landau-level product closure and collective dark states

Preflight: AGENTS 8db0201d, continuity protocol 61459cfd, manager P-M12 BOARD 7b17a2e9, prior C18 CERTIFICATION a55cc911. C17 separated orbital radii; C18 logarithmic ring co-localizes plane waves but has additive recoil obstruction. P-M12 assigns independent polarization/action selection and local products. Here use a different physical action: gauge-charge-additive conversion in a uniform magnetic field with two distinguishable atomic species and one molecule, no central log potential or inverse-chord interaction. Existing LLL/Feshbach physics context: https://doi.org/10.1103/PhysRevLett.100.030404 ; no originality claim for LLL or two-channel physics. Earlier full conversations not all newly retrieved. P1 OPEN.

Hypothesis: exact local product closure when gauge charges add could yield a distinct physical arithmetic mode composition, independently of log dispersion. Model: A,B have mass M and gauge charge q>0, C has 2M,2q. Uniform Bfield>0, symmetric gauge, cyclotron omega=q Bfield/M, magnetic length l=sqrt(hbar/(q Bfield)). Local conversion Hamiltonian g_phys integral C† A B + h.c. (real g_phys, units energy*length in 2D); molecular internal offset epsilon. Two independent conserved charges N_A+N_C and N_B+N_C, both set to 1. Total gauge charge and canonical angular momentum conserved, Hamiltonian time-independent and Hermitian; energy and norm conserved. The finite total angular momentum LLL block is bounded below; a constant shift makes its energy nonnegative. No claim of positive cubic energy on arbitrary occupation Fock space. Physical starting point is minimal coupling kinetic energy (p-qA)^2/(2M); no prime or zeta input.

For a>=0, normalized lowest Landau orbitals phi_a^l=(2pi l² a!)^(-1/2)(z/(sqrt(2)l))^a exp(-|z|²/(4l²)), z=x+iy. Molecular length l/sqrt(2) follows from gauge charge, not fitting. With s=a+b the local product is EXACTLY
phi_a^l phi_b^l = C_ab phi_s^(l/sqrt(2)),
C_ab = [binom(s,a) 2^(-s)/(4pi l²)]^(1/2).
All other molecular angular labels vanish and all higher molecular radial levels have zero overlap for this product. Local multiplication composes additive indices, not multiplicative integer labels. Product closure therefore can be physically realized, but does not imply logarithmic energies: each atomic LLL energy hbar omega/2 and molecular LLL energy hbar omega/2+epsilon independent of angular label. With identical positive isotropic harmonic trap frequency omega0 for all species, Omega=sqrt(omega0²+omega²/4), replace l by sqrt(hbar/(2M Omega)). Lowest radial positive-angular branch E_a=hbar Omega+(hbar Omega-hbar omega/2)a, linear. Product closure and angular-independent detuning epsilon-hbar Omega persist. Untrapped detuning epsilon-hbar omega/2. These are separate measured internal offsets, not arbitrary energy zeros in a conversion problem.

Exact projected dynamics in fixed total angular momentum s: s+1 pair states |a,s-a> and one molecular |C_s>. Subtract common pair energy. Matrix has zero pair block, molecular diagonal delta, off-diagonal vector v_a=g_phys C_a,s-a. Its norm G=|g_phys|/(sqrt(4pi) l) is EXACTLY independent of s by binomial theorem. One bright pair state couples to C_s, s orthogonal dark states do not. Eigenvalues (delta±sqrt(delta²+4G²))/2 plus zero with multiplicity s (if g nonzero). Define R=sqrt(G²+delta²/4). Starting from bare pair a, molecule probability = |v_a|²/R² sin²(R t/hbar). Starting molecule, total pair probability = G²/R² sin²(R t/hbar). On resonance, maximum conversion from central pair is binom(s,floor(s/2))/2^s ~ sqrt(2/(pi s)); edge pair max=2^-s, while bright superposition converts completely. Thus increasing pair multiplicity does not increase collective Rabi frequency or generate logarithmic lines. This is exact in the specified projected two-charge sector. It is not an exclusion of interacting higher Landau levels, finite boundaries, different species charges, or nonuniform fields. In particular, projection neglects coupling from C to higher atomic levels; zero overlap of a lowest-branch pair with higher molecular states does NOT imply all reverse transitions to higher atomic levels vanish. Full continuum point conversion can require regularization/renormalization. No lab realization or novel fundamental physical law claimed.

Independent geometric control: allow molecule oscillator length b=r*l/sqrt(2), e.g. different isotropic confinement, with trap frequencies calibrated independently. The normalized product has width b0=l/sqrt(2), angular s. Expanding in molecular radial oscillator states of width b at angular s, generalized Laguerre integral yields
|A_j|²=binom(s+j,j) p^(s+1)(1-p)^j, p=[2r/(1+r²)]².
Proof: set y=|z|²/(2b²); integral proportional to integral y^s exp(-c y) L_j^s(y)dy = Gamma(s+j+1)/j! * (c-1)^j/c^(s+j+1), c=(1+r²)/2; normalized prefactor r^(s+1)*sqrt(j!/[Gamma(s+j+1)Gamma(s+1)]). Sum over j is one by negative binomial generating function. Lowest molecular radial branch retains p^(s+1), exponentially decreasing for fixed r!=1. This diagnostic is spatial overlap only; no mismatched-trap full dynamics claimed. To physically achieve all tested r in harmonic confinement may need a nonzero atomic trap large enough that b is below the untrapped maximum length; this does not affect overlap identity.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/c19.py exit 0. 54 width/angular configurations, 1350 squared radial overlaps via independent generalized Gauss-Laguerre quadrature orders 48 and 80 vs negative-binomial expression; analytic max abs error 1.732e-14, refinement max 4.094e-15. Exact tail beyond j=24 included in normalization check. For s=64, r=.7,.85,1,1.15,1.4 lowest-level fractions .00030368948,.18099218,1,.28208159,.00072882227; for s=16 .12023200,.63951316,1,.71821067,.15116627. 24 additional seeded random widths among the 54 cases.

72 full projected Hamiltonian diagonalizations and three initial states each, 129 time samples each. Dimensionless l=1, energy unit hbar omega, g_phys/(hbar omega l)=.1, detunings 0,.02,.1; s=2,8,16,32,64,128. Compare physical binomial weights, uniform, generic power-law and seeded random weights with matched Euclidean coupling norm (latter three are synthetic star Hamiltonian controls, not alternative Landau materials). All have G=.0282094791774 and identical collective transfer; distinct individual pair weights. Max sampled norm error 7.55e-15, energy error 1.12e-16, exact probability comparison 6.44e-15. On resonance s=2,8,16,32,64,128 central pair peaks .5,.2734375,.19638062,.13994993,.09934675,.07038609; edge analytical peaks 2^-s. At s=128 numerical edge peak rounded to zero, not a certified relative value. s=64 molecular conversion maxima at detuning 0,.02,.1: 1,.8883647883,.2414530070; uniform central on-resonance .0153846154; power central .0063671519. Random vectors independently drawn at each detuning, not same-vector detuning sweep. No arithmetic-specific enhancement or independent log mode spectrum. No primes/zeta needed even to evaluate this exact result. Numerical residuals are not interval bounds.

Reproduction (executed Python core; full results regenerated by script; JSON local only):
~~~python
import numpy as np
from scipy.special import roots_genlaguerre, eval_genlaguerre, gammaln
from scipy.linalg import eigh
from scipy.stats import binom, nbinom
from math import pi
import json
def coefficients(s):
    a=np.arange(s+1)
    return np.exp(.5*(gammaln(s+1)-gammaln(a+1)-gammaln(s-a+1)-s*np.log(2)))/np.sqrt(4*pi)
def projection(s,j,ratio,order):
    t,w=roots_genlaguerre(order,s);c=(1+ratio**2)/2
    norm=np.exp(.5*(gammaln(j+1)-gammaln(s+j+1)+gammaln(s+1)))
    return ratio**(s+1)*c**(-s-1)*norm*np.dot(w/np.exp(gammaln(s+1)),eval_genlaguerre(j,s,t/c))
def analytic(s,j,ratio):
    p=(2*ratio/(1+ratio**2))**2
    return nbinom.pmf(j,s+1,p) if p<1 else float(j==0)
def dyn(s,kind,det,g,rng):
    c=coefficients(s)
    if kind=='uniform':c[:]=np.linalg.norm(c)/np.sqrt(s+1)
    elif kind=='random':
        c=rng.normal(size=s+1);c*=1/np.sqrt(4*pi)/np.linalg.norm(c)
    elif kind=='power':
        c=(1+np.arange(s+1))**(-.5);c*=1/np.sqrt(4*pi)/np.linalg.norm(c)
    v=g*c;G=np.linalg.norm(v);H=np.zeros((s+2,s+2))
    H[-1,:-1]=v;H[:-1,-1]=v;H[-1,-1]=det
    e,U=eigh(H);R=np.sqrt(G*G+det*det/4)
    t=np.linspace(0,pi/R,129);err=0.;enerr=0.;pred=0.;peak=[]
    for i in [0,s//2,s+1]:
        psi=U@(U[i,:,None]*np.exp(-1j*e[:,None]*t));p=abs(psi[-1])**2
        exact=(1-G*G/R**2*np.sin(R*t)**2) if i==s+1 else (v[i]**2/R**2*np.sin(R*t)**2)
        pred=max(pred,max(abs(p-exact)));err=max(err,max(abs(np.sum(abs(psi)**2,axis=0)-1)))
        enerr=max(enerr,max(abs(np.sum(psi.conj()*(H@psi),axis=0)-H[i,i])))
        peak.append(float(p.max()) if i!=s+1 else float(1-p.min()))
    assert pred<1e-10 and err<1e-10 and enerr<1e-10
    return [s,kind,det,G,*peak,err,enerr,pred]
def main():
    rng=np.random.default_rng(20261202);rows=[];ov=[];err=0.;ref=0.
    for s in [0,2,8,16,32,64]:
        c=coefficients(s);assert abs(c@c-1/(4*pi))<1e-14
        assert max(abs(4*pi*c*c-binom.pmf(np.arange(s+1),s,.5)))<1e-13
        for r in [.7,.85,1.,1.15,1.4,*rng.uniform(.7,1.4,4)]:
            v=[]
            for j in range(25):
                a=projection(s,j,r,48)**2;b=projection(s,j,r,80)**2;d=analytic(s,j,r)
                err=max(err,abs(b-d));ref=max(ref,abs(a-b));v.append(b)
            p=(2*r/(1+r*r))**2;tail=nbinom.sf(24,s+1,p) if p<1 else 0
            assert abs(sum(v)+tail-1)<1e-10
            ov.append([s,r,v[0],sum(v),float(tail)])
    for s in [2,8,16,32,64,128]:
        for kind in ['physical','uniform','random','power']:
            for d in [0.,.02,.1]:rows.append(dyn(s,kind,d,.1,rng))
    print('overlap cases',len(ov),'coefficients',len(ov)*25,'max analytic error',err,'refinement',ref)
    print('dynamics',len(rows),'max norm/energy/pred',np.max(np.array([x[-3:] for x in rows]),axis=0))
    for x in rows:
        if x[1]=='physical' and x[2]==0:print('resonance',x)
    with open('c19_results.json','w') as f:json.dump(dict(overlaps=ov,dynamics=rows,analytic_error=err,refinement=ref),f,indent=2)
if __name__=='__main__':main()
~~~

Falsifiable physical prediction: in weak conversion, with independently calibrated charge-additive magnetic lengths and internal detuning, measure conversion from a prepared molecule or coherent bright state across s; constant collective frequency 2G/hbar on resonance, contrasting the s-dependent peak from an individual atomic pair. With a molecular width mismatch, measure radial branching fractions at weak coupling after accounting for each radial energy mismatch; overlap sum rule predicts oscillator strengths, not raw off-resonant probabilities. Need actual gauge equivalence for both species and molecule, Landau gap, finite size and contact calibration, negligible additional interactions, and control of readout. This is a model-level exact result / physical identification pending. No claim of experimental confirmation or fundamental discovery.

Small C16 audit correction: simultaneous total dark energy is <=E by positivity, but sum of individual time maxima at different times need not be <=E. The derived inverse-square sum bound holds for both; the additional trivial E bound only for simultaneous energy. No change to C16 inverse-square result or executed values.

RESUME HERE / manager handoff: exact local product closure does arise from independent physical gauge-charge composition; however additive angular momentum and constant/linear bare energies plus s-independent collective conversion defeat a logarithmic-spectrum interpretation in this model. C19 is distinct from C18 recoil and C17 radius suppression. Retire this as a direct arithmetic generator absent a different independently specified physical mechanism; no repetitive width sweeps. P1 OPEN, independent audit pending, no routine notification. No schedule or protected workflow changes.


## C20 — 2026-12-02 UTC — reciprocal charge conversion into a dispersive two-particle continuum

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, manager P-M13 BOARD 8d91a45e, previous C19 CERTIFICATION 4aa63fdc, P-I14 OBLIGATIONS 2d0e52b5. Follow assigned independent gauge-charge exchange with actual dispersive transition energies. C19 exact local product in LLL had flat/linear energy and constant collective coupling; C18 angular recoil excluded multiplicative bare resonance; C16–C17 branch/radius suppression preserved. This is a new physical model, not another sweep of those architectures or generic three-wave rotor. Complete historical transcripts not retrieved. Dedicated physics project, no Cathedral gate/workflow edits. P1 OPEN.

Hypothesis: a charge-conserving two-species local conversion into dispersive relative motion could generate a logarithmic energy dependence autonomously. Use distinguishable atoms A,B and molecule C on a periodic d-dimensional rectangular lattice with spacing ell and N=L^d sites. Nearest-neighbor atomic hopping t_Ai,t_Bi>0 (energy units); local conversion g sum_R (C_R^dag A_R B_R + h.c.), g real, units energy. Molecule may have its own hopping; restrict to total crystal momentum zero so its bare energy relative to pair threshold is one independently specified detuning nu>0. Two exact conserved numbers N_A+N_C=N_B+N_C=1. Gauge charges may add q_C=q_A+q_B; no external gauge field needed. Subtract atomic threshold, set J_i=t_Ai+t_Bi. Pair dispersion epsilon(k)=2 sum_i J_i(1-cos(k_i ell)), molecule energy nu; local matrix element g/sqrt(N) for each pair (k,-k) from normalized Fourier transform. Finite sector Hamiltonian is Hermitian, bounded below by -|g| (and can be shifted by constant to be positive), energy and norm conserved; no imposed arithmetic. Set J=1 energy unit, time hbar/J, dimensionless k_i ell. No physical relation between g and J assumed.

Exact below-band molecular-pair bound energy -B: eliminating all pair amplitudes yields B+nu=g^2 I_d(B), I_d(B)=average_k 1/(B+epsilon(k)). Molecular spectral residue Z=1/[1+g^2 average_k (B+epsilon(k))^(-2)]. These are actual energy and molecular transition weight from bare molecule, not rank-unfolded labels. Strict monotonicity ensures at most one below-band pole, existence iff g² I_d(0)>nu (in infinite lattice); finite lattice has the k=0 pair and always has a below-band pole for any g!=0. This does not classify above-band poles or all eigenstates.

In infinite 1D, I_1(B)=1/sqrt(B(B+4J)). In 2D let D=(B+4J_x)(B+4J_y), m=16J_x J_y/D. Integrating one angle via integral (a-b cos y)^(-1) and the other with tangent half-angle gives I_2(B)=2 K(m)/(pi sqrt(D)), K uses parameter m not modulus. K(m)~log(4/sqrt(1-m)) gives I_2(B)=[1/(4pi sqrt(J_x J_y))] log[64J_x J_y/((J_x+J_y)B)]+o(1) as B->0. Therefore at fixed nu,J_i>0 as g->0,
 B ~ [64 J_x J_y/(J_x+J_y)] exp[-4pi sqrt(J_x J_y) nu/g²],
 Z ~ 4pi sqrt(J_x J_y) B/g².
In 1D B~g^4/(4J nu²), Z~2B/nu. In 3D I_3(0)<infinity since integral near k=0 behaves as integral r² dr/r²; a nonzero critical coupling squared nu/I_3(0) is necessary for a strictly below-band pole. Thus genuine logarithmic threshold dependence in 2D arises from ordinary quadratic dispersion and phase-space measure, not arithmetic. No infinite ladder, universal critical-line exponent, or zeta spectrum follows. These are standard lattice two-body threshold mechanisms independently derived here, not claimed original physics.

Exact finite-size diagnostic: zero momentum gives I_{d,L}(B)>=1/(L^d B), hence B(B+nu)>=g²/L^d. At fixed finite L and g->0, B~g²/(nu L^d) because other momenta have strictly positive gap. The limits of weak coupling and infinite size are nonuniform: a finite grid can overstate exponentially shallow 2D binding by orders of magnitude. Z can also be misleading; require convergence of both energy and spectral weight, rather than count an apparent isolated line. No continuum approximation used for finite dispersion.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/c20.py, final exit 0. 10 1D/2D continuum roots; six 3D coupling tests, nine anisotropy configurations (six seeded), 28 finite-grid roots L=16..1024, 12 synthetic power-law DOS tests, nine full finite Hermitian diagonalizations and 101 time samples per case, 15 independent angular quadratures. First run power DOS numerical endpoint integration warned; replaced that control by exact elementary integrals and reran all cases successfully. Maximum relative independent elliptic-integral comparison discrepancy 2.22e-16; max dynamic norm error 1.61e-14, energy error 1.71e-14; pole and residue assertion abs errors <1e-12 against full diagonalization. Numerical checks not interval bounds. Random control finite band energies uniform on [0,8] with one zero retained; shuffled dispersion exactly isospectral and same coupling weights, intentionally nonlocal synthetic control. Generic power-law threshold densities normalized on [0,1], synthetic controls with different bandwidth from lattice, only qualitative threshold class comparison. Seed 20261202.

Representative results nu=J=1 (g² : 1D B, 2D B, 2D Z):
 .5 : .05535011533, 3.891698104e-10, 9.780904033e-9
 .75 : .1108800446, 1.692241455e-6, 2.835288532e-5
 1 : .1738689288, .0001114208618, .001397992679
 1.5 : .3062292004, .006901115515, .05436980846
 2 : .4367498280, .04396990646, .2123286189
3D critical g²=3.956776023; at 0.9 times threshold no below-band pole, at 1.1 times threshold B=.03430798503. Nine anisotropy controls J_x J_y=1, g²=.75 agree with their predicted weak-coupling B asymptote ratio between .9999683 and .9999835. Generic DOS density proportional to epsilon^alpha has log divergence for alpha=0, power divergence for alpha<0, finite threshold for alpha>0; confirms nonspecific mechanism.

At g²=.5, L=16 finite B=.002573477264, a factor 6.61 million larger than infinite; L=1024 still 1.118688201e-6, factor 2874.55. At g²=.75, L=1024 B=4.789754288e-6 vs continuum 1.692241455e-6 (2.83042 times), even though Z=2.96638e-5 vs continuum 2.83529e-5. At g²=1, L=1024 B relative error 6.1453e-5; at g²=1.5, L=128 relative error 6.9777e-5. Thus the finite-size artifact can persist even when one spectral weight appears converged. Dense L=15 physical B=.005136858161, Z=.007813154772; shuffled same to rounding; random B=.005915341073, Z=.01024084285. No prime or zeta input, no arithmetic-specific outcome.

Reproduction (executed final Python):
~~~python
import numpy as np
from scipy.special import ellipkm1
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import eigh
rng=np.random.default_rng(20261202)
def I2(B,x=1.,y=1.):
    D=(B+4*x)*(B+4*y)
    return 2/np.pi/np.sqrt(D)*ellipkm1(B*(B+4*(x+y))/D)
def I1(B,J=1.):return 1/np.sqrt(B*(B+4*J))
def I3(B):return quad(lambda k:I2(B+4*np.sin(k/2)**2),0,np.pi,epsabs=2e-10,limit=250)[0]/np.pi
def bind(f,g2,nu=1):
    return brentq(lambda u:np.exp(u)+nu-g2*f(np.exp(u)),-80,5,xtol=2e-13)
def residue(f,B,g2):
    h=1e-4
    deriv=(f(B*np.exp(h))-f(B*np.exp(-h)))/(2*h*B)
    return 1/(1-g2*deriv)
def finite(B,L,x=1.,y=1.):
    e=4*np.sin(np.pi*np.arange(L)/L)**2
    return np.mean(1/(B+x*e[:,None]+y*e[None,:]))
for d,f in [(1,I1),(2,I2)]:
 for g2 in [.5,.75,1.,1.5,2.]:
    B=np.exp(bind(f,g2));Z=residue(f,B,g2)
    print('continuum',d,g2,B,Z,'asym ratio',B/(32*np.exp(-4*np.pi/g2)) if d==2 else 0)
crit=1/I3(0);print('3D critical g2',crit)
for g2 in [.5,1.,2.,.9*crit,1.1*crit,2*crit]:
 if g2>crit:
    B=np.exp(bind(I3,g2));print('3D',g2,B,residue(I3,B,g2))
 else:print('3D',g2,'no below-band root')
for x,y in [(1,1),(.5,2),(.25,4),*[(np.exp(v),np.exp(-v)) for v in rng.uniform(-1.4,1.4,6)]]:
 B=np.exp(bind(lambda b:I2(b,x,y),.75));A=64*x*y/(x+y)*np.exp(-4*np.pi*np.sqrt(x*y)/.75)
 print('anisotropy',x,y,B,B/A)
for g2 in [.5,.75,1.,1.5]:
 B=np.exp(bind(I2,g2));print('finite baseline',g2,B)
 for L in [16,32,64,128,256,512,1024]:
    b=np.exp(bind(lambda b:finite(b,L),g2));print('finite',L,b,b/B,b*L*L,residue(lambda b:finite(b,L),b,g2))
for a in [-.5,0,.5,1.]:
 def f(b):
    if a==-.5:return np.arctan(1/np.sqrt(b))/np.sqrt(b)
    if a==0:return np.log1p(1/b)
    if a==.5:return 3*(1-np.sqrt(b)*np.arctan(1/np.sqrt(b)))
    return 2*(1-b*np.log1p(1/b))
 for g2 in [.2,.5,1.]:
    crit=a/(a+1) if a>0 else 0
    if g2<=crit:print('power',a,g2,'no root');continue
    b=np.exp(bind(f,g2));print('power',a,g2,b,residue(f,b,g2))
for L in [5,9,15]:
 e=4*np.sin(np.pi*np.arange(L)/L)**2;e=(e[:,None]+e[None,:]).ravel();g2=.75
 for kind in ['physical','shuffle','random']:
    x=e.copy()
    if kind=='shuffle':rng.shuffle(x)
    if kind=='random':x=rng.uniform(0,8,len(e));x[0]=0
    H=np.diag(np.r_[1.,x]);H[0,1:]=H[1:,0]=np.sqrt(g2)/L
    E,U=eigh(H);b=-E[0];r=np.exp(bind(lambda b:np.mean(1/(b+x)),g2));z=1/(1+g2*np.mean(1/(b+x)**2));assert abs(b-r)<1e-12 and abs(U[0,0]**2-z)<1e-12
    p=U[0,:];psi=U@(p[:,None]*np.exp(-1j*E[:,None]*np.linspace(0,30,101)))
    n=np.max(abs(np.sum(abs(psi)**2,axis=0)-1));en=np.max(abs(np.sum(psi.conj()*(H@psi),axis=0)-1));assert n<1e-10 and en<1e-10
    print('dense',L,kind,b,z,n,en)
err=0.
for b in [1e-9,1e-6,.001,.1,1.]:
 for x,y in [(1.,1.),(.5,2.),(.25,4.)]:
    q=quad(lambda k:1/np.sqrt((b+4*x*np.sin(k/2)**2)*(b+4*y+4*x*np.sin(k/2)**2)),0,np.pi,epsabs=1e-11,epsrel=1e-11,limit=200)[0]/np.pi
    err=max(err,abs(q/I2(b,x,y)-1))
assert err<1e-9
print('independent quadrature max relative error',err)
~~~

Physical discriminator: calibrate atomic hopping and molecular detuning independently; measure molecule spectral weight and bound-pair energy relative to independently measured two-particle continuum, as local conversion is varied. In 2D weak conversion predict log B linear in 1/g² with absolute slope -4pi sqrt(J_x J_y) nu and residue scaling B/g²; matched 1D and 3D devices instead show power or finite threshold. Finite size, temperature, lifetime, trap, other interactions, contact model validity and resolution must be included before comparing to lab. In particular the tiny B and Z could be experimentally inaccessible. No lab experiment performed, no arithmetic specificity, no RH proof.

RESUME HERE / manager handoff: C20 established a physical logarithmic singularity without any arithmetic data, but it is the generic 2D threshold density-of-states mechanism and gives one below-band pole, not a logarithmic arithmetic ladder. Exact finite-grid lower bound and executed L refinement expose a large false enhancement of shallow binding. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; no claimed novelty or substantial fundamental discovery. Retire as direct arithmetic-spectrum generator; avoid additional g/mesh sweeps. If independently motivated next, use a different physical carrier that actually produces a hierarchy of multiple bound states and a distinct selection observable, not a prescribed spectral ladder or generic DOS alone. Manager audit pending; P1 OPEN, no routine notification or schedule changes.


## C21 — 2026-12-02 UTC — independent Coulomb hierarchy and contact spectral weight across the ionization threshold

Preflight: AGENTS 8db0201d, manager P-M14 BOARD 724c5791, C20 CERTIFICATION e3df2169. P-M14 assigns a genuine multi-bound-state carrier, local conversion overlap and continuum threshold, no imposed ladder or 2D single-pole repeat. Manager P-M5 and arithmetic lane already cover inverse-square scale symmetry; do not duplicate. C17-C20 covered angular log confinement, ring recoil, Landau product and dispersive local pair conversion; this is a different physical interaction with an infinite bound-state sequence. Earlier complete conversation records not all recovered. P1 OPEN.

Hypothesis: a long-range physical interaction can create an infinite hierarchy of resolved lines, and the actual local conversion strengths might exhibit a discriminating threshold law. Start from a two-body attractive Coulomb Hamiltonian, center-of-mass separated, reduced mass mu and attraction -C/r, C>0 (energy times length). Use a_B=hbar²/(mu C), E_B=hbar²/(mu a_B²), time hbar/E_B. Dimensionless s-wave reduced radial H=-1/2 d²/dr²-1/r on r>0 with u(0)=0, standard regular Coulomb realization. The operator is self-adjoint and lower bounded by -1/2, hence H+1/2 nonnegative. Physical interaction is fixed independently of arithmetic. No prime or zeta inputs. The infinite s-wave energies E_n=-1/(2n²) and normalized reduced radial eigenfunctions u_n(r)=2r n^(-5/2) exp(-r/n) L_(n-1)^1(2r/n) are ordinary hydrogenic states. They are not logarithmic energies, and log of orbital time or level rank would be a postprocessed observable, not independent physical frequency.

Probe: a normalized finite-radius conversion form factor f_a(r)=2r a^(-3/2) exp(-r/a), a dimensionless radius, 0<a<=1. For weak conversion from an auxiliary state, a reciprocal coupling g(|aux><f_a|+|f_a><aux|) is bounded, Hermitian, g has units energy; the total single-excitation norm and energy are conserved. The leading weak-probe spectral measure of the uncoupled pair Hamiltonian is d< f_a,P_H(E) f_a >, and actual transition line strengths carry g². A full finite-g conversion experiment is NOT claimed; executed time evolution below tests the pair Hamiltonian only. No arbitrary delta-function or mesh-dependent normalization.

Exact bound spectral weight: with s=1/a+1/n and t=2/n,
c_n=<u_n,f_a>=8(1/a-1)/(n^(3/2) a^(3/2) s^4) (1-t/s)^(n-2) for n>=2, and c_1=8 a^(3/2)/(1+a)^3. For a=1 all n>=2 vanish. Derivation: use integral r exp(-s r)L_(n-1)^1(t r)dr=n(s-t)^(n-1)/s^(n+1), differentiate negatively in s, simplify. Thus n³|c_n|² -> A(a)=64 a³(1-a)² exp(-4a). Since E_(n+1)-E_n~n^-3, the bound spectral density per energy tends to A(a). In particular sum_{-q<=E_n<0}|c_n|² / q -> A(a) as q->0 by integral comparison of n^-3. Infinite line count does not produce divergent local oscillator strength. Probe radius a=1 is exactly the ground state, and annihilates the entire threshold response while the bound-state hierarchy remains unchanged.

Independent positive-energy continuum: let k=sqrt(2E), eta=-1/k, C0²=2pi/[k(1-exp(-2pi/k))]. Regular Coulomb F0= C0 kr exp(-ikr) 1F1(1+i/k;2;2ikr); u_E=sqrt(2/(pi k)) F0 is energy-normalized, as follows from unit-amplitude asymptotic radial sine with Coulomb logarithmic phase and momentum-to-energy Jacobian. With s=1/a+ik, z=2ik/s, Laplace integral of r² exp(-s r) 1F1(A;2;2ikr) equals 2/s³ times 2F1(A,3;2;z), A=1+i/k. Use 2F1(A,3;2;z)=(1-z)^(-A-1)(1+(A/2-1)z); continue from small z along positive real k, using the continuous log of (1-z)=(1/a-ik)/(1/a+ik), with argument -2 arctan(ak). Then
dmu/dE = 64(1/a-1)²/[a³(a^-2+k²)^4] * exp[-4 arctan(ak)/k]/[1-exp(-2pi/k)].
As E↓0 this tends to the SAME A(a), including zero for a=1. Hence the two-sided integrated window average has an exact matching nonnegative threshold for this physical Hamiltonian and probe, not a logarithmic arithmetic spectrum. This is familiar Coulomb threshold physics, no originality claim; derivation and finite form factor are independently checked here. The numerical sum rule below tests normalization and branch choices. Actual finite resolution bound-window densities oscillate due to line edges, and finite boxes discretize the continuum.

Executed local OPENBLAS_NUM_THREADS=1 python /tmp/c21.py, final exit 0. First draft had removable 0/0 for n=a=1; corrected with explicit n=1 and a=1 branches, then reran all. 32 independent Laguerre quadratures, four complete bound+continuum sum-rule checks with n<=10000, 16 two-sided exact window comparisons, 12 radial finite-difference boxes including 7 controls, and three complete unitary time evolutions at 101 times. Max overlap quadrature absolute error 5.55e-16; bound+continuum normalization max deficit 1.49e-9 (omitted n>10000 tail order 1/n²). At a=.2,.4,.7,1 exact A=.147236114962,.297708529574,.120141224527,0 respectively. At a=.4,n=1000, n³w_n=.297708694703. Exact continuum window averages at q=.04,.02,.01,.005 are .29122625,.29443693,.29606502,.29688483; corresponding bound averages .30442525,.36802066,.26475663,.32996977, illustrating line-edge error. No fit parameters.

Box refinement R=200,400,800,800,1600; h=.1,.1,.1,.05,.05; Coulomb negative-state counts 12,17,25,25,35. At R=1600,h=.05, q=.005, negative/positive slopes .3287884/.2921179; q=.01 .2643031/.2979720. First five energy max abs discretization error at h=.1 is .001243789; at h=.05 .000312110. Weight error .001086023 vs .000286342. Selected-state eigen residual max across all cases 1.21e-13, not a continuum error bound. Three full unitary evolutions (Coulomb, screened, free) maximum norm error 2.67e-15, energy error 3.82e-14. All assertions succeeded.

Null controls R=800,h=.1: free, screened Coulomb V=-exp(-r/20)/r, generic power laws V=-r^-0.8 or -r^-1.2, and three deterministic phase-modulated attractive Coulomb potentials with positive factors (not stochastic ensembles). At q=.005, free had no negative levels and positive slope .043466; screened 5 negative levels, slopes .4768019/.3262959; power .8 (41 levels) .3550516/.3346232, power 1.2 (15) .1822017/.1901616. Phase-modulated controls 24-25 negative levels, positive slopes .2407623,.5243517,.3922411. The screened finite-window resemblance does not establish a nonzero threshold limit (finite-range threshold behavior can depend on near-zero poles). None of these finite-window controls proves a continuum asymptote, but they reject uniqueness of a near-threshold finite-window plateau to Coulomb. Power-law coefficients fixed in Coulomb units, not equal ground-state or bandwidth normalization.

Reproduction (executed final script, no external data):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.special import eval_genlaguerre
rng=np.random.default_rng(20261202)
def overlap(n,a):
    if n==1:return 8*a**1.5/(1+a)**3
    if a==1:return 0.
    s=1/a+1/n;t=2/n
    return 8*(1/a-1)/(n**1.5*a**1.5*s**4)*np.exp((n-2)*np.log1p(-t/s))
def asym(a):return 64*a**3*(1-a)**2*np.exp(-4*a)
def cont(E,a):
    k=np.sqrt(2*E)
    if k==0:return asym(a)
    return 64*(1/a-1)**2/a**3/(a**-2+k*k)**4*np.exp(-4*np.arctan(a*k)/k)/(-np.expm1(-2*np.pi/k))
def numerical(n,a):
    return quad(lambda r:4*r*r*np.exp(-r*(1/a+1/n))*eval_genlaguerre(n-1,1,2*r/n)/(n**2.5*a**1.5),0,np.inf,epsabs=1e-12)[0]
err=0
for a in [.2,.4,.7,1.]:
 for n in [1,2,3,5,10,20,40,80]:
    err=max(err,abs(overlap(n,a)-numerical(n,a)))
 print('analytic',a,asym(a),[(n,n**3*overlap(n,a)**2) for n in [10,100,1000]])
assert err<1e-10
for a in [.2,.4,.7,1.]:
    total=sum(overlap(n,a)**2 for n in range(1,10001))+quad(lambda E:cont(E,a),0,np.inf,epsabs=1e-10)[0]
    assert abs(total-1)<1e-8
    print('continuum sum rule',a,total)
    for q in [.04,.02,.01,.005]:
        ns=np.arange(int(np.ceil(np.sqrt(.5/q))),10001);bw=sum(overlap(int(n),a)**2 for n in ns)/q;cw=quad(lambda E:cont(E,a),0,q)[0]/q
        print('exact slopes',a,q,bw,cw)
print('overlap quad max',err)
def solve(R,h,kind,a=.4,phase=0):
 r=np.arange(1,round(R/h))*h;N=len(r)
 if kind=='coulomb':v=-1/r
 elif kind=='screen':v=-np.exp(-r/20)/r
 elif kind=='free':v=np.zeros_like(r)
 elif kind=='power08':v=-r**(-.8)
 elif kind=='power12':v=-r**(-1.2)
 elif kind=='random':v=-(1+.2*np.cos(np.log1p(r)*3+phase)+.1*np.cos(np.log1p(r)*7-2*phase))/r
 d=1/h**2+v;off=np.full(N-1,-.5/h**2)
 E,U=eigh_tridiagonal(d,off,select='v',select_range=(-2.,.12))
 f=2*r/a**1.5*np.exp(-r/a)*np.sqrt(h);f/=np.linalg.norm(f);w=(U.T@f)**2
 neg=E<0;windows=[.04,.02,.01,.005]
 slopes=[(float(w[(E>=-q)&(E<0)].sum()/q),float(w[(E>=0)&(E<q)].sum()/q)) for q in windows]
 k=min(5,neg.sum());res=[]
 for j in range(k):
    z=U[:,j];Hz=d*z+np.r_[0,off*z[:-1]]+np.r_[off*z[1:],0];res.append(np.linalg.norm(Hz-E[j]*z))
 assert max(res,default=0)<1e-8 and w.sum()<=1+1e-10
 if kind=='coulomb':
    eerr=max(abs(E[:k]+.5/np.arange(1,k+1)**2));werr=max(abs(w[:k]-np.array([overlap(n,a)**2 for n in range(1,k+1)])))
 else:eerr=werr=0
 print('box',R,h,kind,'negative',neg.sum(),'slopes',np.round(slopes,7),'res',max(res,default=0),'eerr/werr',eerr,werr,'weight',w.sum(),flush=True)
 return E,U,f,w,d,off
for R,h in [(200,.1),(400,.1),(800,.1),(800,.05),(1600,.05)]:solve(R,h,'coulomb')
for kind in ['free','screen','power08','power12','random']:
 for phase in ([0.,1.,2.] if kind=='random' else [0.]):solve(800,.1,kind,phase=phase)
for kind in ['coulomb','screen','free']:
 r=np.arange(1,400)*.1;v={'coulomb':-1/r,'screen':-np.exp(-r/20)/r,'free':np.zeros_like(r)}[kind];d=100+v;off=np.full(len(r)-1,-50.);E,U=eigh_tridiagonal(d,off);f=2*r/.4**1.5*np.exp(-r/.4)*np.sqrt(.1);f/=np.linalg.norm(f);c=U.T@f;t=np.linspace(0,10,101);psi=U@(c[:,None]*np.exp(-1j*E[:,None]*t));Hpsi=d[:,None]*psi+np.vstack([np.zeros((1,len(t))),off[:,None]*psi[:-1]])+np.vstack([off[:,None]*psi[1:],np.zeros((1,len(t)))]);ne=np.max(abs(np.sum(abs(psi)**2,axis=0)-1));en=np.max(abs(np.sum(psi.conj()*Hpsi,axis=0)-np.dot(c*c,E)));assert ne<1e-10 and en<1e-9;print('unitary',kind,ne,en)
~~~

Falsifiable laboratory discriminator: at fixed independently calibrated Coulomb strength and reduced mass, prepare or engineer a spatial conversion profile f_a; in linear response measure bound integrated strength per energy bin on approach to ionization, and energy-resolved continuum strength above ionization. Calibrate overall coupling g separately. Prediction is matched limiting strengths A(a)/E_B (times g² for coupling spectral measure), with complete dark threshold for a=1 in the ideal model. Local contact limit a->0 has A~64a³, hence fixed normalized probe radius cannot be shrunk without losing integrated strength. Finite lifetimes, screening, external fields, higher partial waves, auxiliary preparation, backreaction at finite coupling and lab resolution need separate modeling. No actual apparatus or experiment claimed.

RESUME HERE / manager handoff: C21 establishes that an infinite independently generated physical bound-state hierarchy can have a smooth matched bound/continuum threshold, and the measured coefficient can be tuned all the way to zero by probe geometry without changing the hierarchy. Exact standard Coulomb mechanism, not arithmetic-specific. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation, manager audit pending; no routine notification. Retire central Coulomb spectrum as direct arithmetic generator (no log energies); do not repeat mesh or radial-power sweeps. If warranted next, examine a distinct many-body collective carrier with experimentally measurable correlations, not another single-particle central potential. P1 OPEN; preserve prior files and schedules.


## C22 — 2026-12-02 UTC — collective Coulomb lattice: marginal logarithm, density response and disorder-independent static suppression

Preflight: AGENTS blob 8db0201d, BOARD 56512160 (P-M15 latest handoffs), CERTIFICATION 08e6e7df. C21 requests a distinct collective carrier and observable; C17-C20 log confinement, rotor/contact, Landau and 2D single-pole mechanisms retired as direct arithmetic generators. Manager prioritizes modular scattering in its own lanes, not duplicated here. No earlier Wigner/plasmon experiment found in CERTIFICATION headings or keyword scan; full history not recovered. Literature check: H.J. Schulz, Phys Rev Lett 71, 1864 (1993), https://doi.org/10.1103/PhysRevLett.71.1864; S. Akhanjee, https://arxiv.org/abs/0704.2088 (2007), explicitly gives the known longitudinal dispersion. No novelty claim for the marginal logarithm.

Physical hypothesis: long-range collective interactions can generate a logarithmic scaling and a measurable spectral threshold without encoding arithmetic. Test whether this is a logarithmic frequency ladder, and whether the log response survives independent changes in physical interaction or inertia. Start with N equal charges on a fixed circular guide of circumference Na; pair repulsion C/d, d chord distance, C energy*length. Units length a, mass m, energy C/a, angular frequency omega0=sqrt(C/(ma^3)); all calculations dimensionless. General power controls V=d^-p in units energy C/a, with independent screening V=d^-p exp(-s d). Positions x_j=j at equilibrium; R=N/(2pi); d=2R sin(delta/(2R)), delta in (0,N), d'=cos(delta/(2R)), d''=-d/(4R²). Hessian spring K(delta)=V''(d)d'^2+V'(d)d''>0 for p>0, s>=0. Hessian L is a circulant graph Laplacian; uniform translation exact zero mode, other modes positive. Nonlinear dynamics conserve total angular momentum (dimensionless sum of tangential momenta) and energy; harmonic model is derived locally, not assumed global. No prime or zeta inputs. In infinite unscreened straight chain, absolute energy per particle diverges; use finite ring or reference-energy subtraction/neutralizing uniform background with no longitudinal restoring force. No thermodynamic absolute-energy claim.

Infinite straight-chain exact result for equal masses: V''(r)=2/r³, omega²(q)=4 sum_(r>=1)(1-cos(qr))/r³, q=ka. Fourier series -log(2sin(q/2))=sum cos(rq)/r for 0<q<2pi (can regularize with Abel factor). Thus omega²''(q)=-4log(2sin(q/2)), omega²(0)=omega²'(0)=0. Twice integrating and expanding log(2sin(q/2))=log q - q²/24+O(q^4) yields
omega²(q)=2 q² log(1/q)+3 q²+q^4/72+O(q^6).
This is a logarithmic correction to an acoustic dispersion, NOT a ladder omega_n proportional log n. Integrated low-frequency mode count per site is asymptotic to omega/[pi sqrt(2 log(1/omega))] in dimensionless frequency, not the Riemann-von Mangoldt law. For V=r^-p, curvature p(p+1)r^(-p-2), the long-wave dispersion is O(q^(p+1)) with nonzero leading coefficient for 0<p<1 (rescaled integral of 1-cos), q² log(1/q) at p=1, and q² with finite nonzero sound speed for p>1 (dominated convergence). Screening makes the second moment finite. These are generic marginal-tail results. The instantaneous unscreened model has divergent group speed as q->0 and cannot be extrapolated to a relativistic causal regime; retardation and field energy omitted.

Independent observable: linearized normalized density Fourier probe g_j=q exp(iqj)/sqrt(N), phase i omitted as irrelevant to weights. For arbitrary positive diagonal mass matrix M, kinetic energy p^T M^-1 p/2, mass-normalized D=M^-1/2 L M^-1/2. Let w_n=|u_n^* M^-1/2 g|², D u_n=lambda_n u_n. Zero-mode weight exactly zero since sum g=0. Susceptibility to conjugate force is sum w_n/(lambda_n-(omega+i0)^2). Two identities: sum w_n=g^* M^-1 g; sum_(n>0) w_n/lambda_n=g^* L^+ g=q²/lambda_clean(q), where lambda_clean is equal-unit-mass eigenvalue. Proof: static equation L x=g has solutions L^+g+constant; g orthogonal to constant. Equivalently invert D on its positive subspace and map back. For classical temperature T, harmonic static density variance equals k_B T times this compliance (physical unit conversions understood). In the clean unscreened chain it tends to zero as 1/[2 log(1/q)], despite the increasing sound speed. Mass disorder redistributes spectral weight and changes the frequency moment but cannot affect the static compliance at fixed geometry and pair potential. This is an exact harmonic response identity, not a statement about nonlinear thermal equilibrium, position disorder, or prime-specific structure.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c22.py locally, exit 0. 25 straight periodic-image (Hurwitz-zeta used solely as numerical summation of spring images, not zeta zero input) vs independent logarithm quadrature comparisons, five ring sizes N=64..16384; 28 power-law/screening ring configurations, eight independent directional force-Hessian checks, three full nonlinear velocity-Verlet trajectories with 500/1000/2000 steps, 27 harmonic mass configurations (24 seeded random positive mass disorder controls). Max image/quadrature relative disagreement 2.2125e-10, max directional Hessian norm error 5.8621e-8, maximum relative excess energy drift 5.2459e-5 at dt=.02, dropping to 3.2779e-6 at dt=.005; max momentum drift 2.53e-16. All assertions succeeded. No lab or CI execution.

At fundamental q=2pi/N, N=64,256,1024,4096,16384, ring omega²/q²=7.56916596,10.34162917,13.11421005,15.88679828,18.65938697. Straight-chain counterparts 7.64214590,10.41460912,13.18719000,15.95977823,18.73236692; remainder after subtracting 2log(1/q) tends to 3 (at largest N: 3.00000000204). Ring geometry produces a finite offset ~-.07298 at this selected mode (numerical observation, no proof of limiting offset). Static compliance declines .13211495 to .05359233. At largest N, p=.5,.8,1,1.2,1.5 unscreened omega²/q²=125.14154,35.42451,18.65939,12.44947,9.69686; screened s=.1,.5 yields 7.60516,4.38642. Effective last-factor-four growth exponents .50634,.24282,.11604,.04413,.00744 and .00001569,.00000108, respectively. Finite q crossover can mimic an intermediate power; no fitted exponent used to define p. At N=64,128,256 with 8 random masses per size uniform [.5,1.5], clean and every disordered static compliance agree within relative 1e-8 (assertion); median normalized inertial moment changes from clean 1 to 1.08863,1.12741,1.09197. Median static weight within +/-5% of clean fundamental frequency .99512,.99802,.99924, minimum across ensembles .49803,.99679,.99888. Small finite ensemble is not a universal robustness law.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import zeta
rng=np.random.default_rng(20261202)
def kernel(N,p=1.,screen=0.):
    j=np.arange(1,N);R=N/(2*np.pi);s=2*R*np.sin(np.pi*j/N);sp=np.cos(np.pi*j/N);spp=-s/(4*R*R)
    v=s**(-p)*np.exp(-screen*s);vp=-(p/s+screen)*v;vpp=((p/s+screen)**2+p/s**2)*v
    return np.r_[0.,vpp*sp**2+vp*spp]
def eigs(k):return k.sum()-np.fft.fft(k).real
def exact(q):return -4*quad(lambda x:(q-x)*np.log(2*np.sin(x/2)),0,q,epsabs=1e-13)[0]
maxerr=0.
for N in [64,256,1024,4096,16384]:
    j=np.arange(1,N)/N;k=np.r_[0.,2*(zeta(3,j)+zeta(3,1-j))/N**3];E=eigs(k);ring=eigs(kernel(N))
    for l in [1,2,4,8,16]:
        q=2*np.pi*l/N;ref=exact(q);maxerr=max(maxerr,abs(E[l]/ref-1))
        if l==1:print('ring',N,'omega2/q2',ring[l]/q**2,'straight',ref/q**2,'asymptotic remainder',ref/q**2-2*np.log(1/q),'static q2/omega2',q*q/ring[l])
assert maxerr<1e-6
print('image sum vs quadrature max relative',maxerr)
for p,s in [(0.5,0),(0.8,0),(1,0),(1.2,0),(1.5,0),(1,.1),(1,.5)]:
    out=[]
    for N in [256,1024,4096,16384]:
        q=2*np.pi/N;out.append(eigs(kernel(N,p,s))[1]/q**2)
    print('control p,screen',p,s,'sound speed squared',out,'effective exponent',np.log(out[-1]/out[-2])/np.log(4))
N=16;R=N/(2*np.pi);x=np.arange(N,dtype=float);ii,jj=np.triu_indices(N,1)
def energy_force(x):
    d=x[jj]-x[ii];s=2*R*np.sin(d/(2*R));v=1/s;dv=-np.cos(d/(2*R))/s**2;f=np.zeros(N);np.add.at(f,ii,dv);np.add.at(f,jj,-dv);return v.sum(),f
K=kernel(N);H=np.diag(np.full(N,K.sum()))-K[(np.arange(N)[:,None]-np.arange(N)[None,:])%N]
assert np.max(abs(H.sum(1)))<1e-12
errs=[]
for j in range(8):
    u=rng.normal(size=N);u/=np.linalg.norm(u);h=1e-4;fd=-(energy_force(x+h*u)[1]-energy_force(x-h*u)[1])/(2*h);errs.append(np.linalg.norm(fd-H@u))
assert max(errs)<1e-6
print('force Hessian max error',max(errs))
for dt in [.02,.01,.005]:
    X=x+.01*np.cos(2*np.pi*np.arange(N)/N);v=.005*np.sin(4*np.pi*np.arange(N)/N);v-=v.mean();V,F=energy_force(X);E0=V+.5*(v@v);base=energy_force(x)[0];ee=0.;mom=0.
    for step in range(round(10/dt)):
        v+=dt/2*F;X+=dt*v;V,F=energy_force(X);v+=dt/2*F;ee=max(ee,abs(V+.5*(v@v)-E0)/(E0-base));mom=max(mom,abs(v.sum()))
    print('nonlinear dt',dt,'relative excess energy drift',ee,'momentum drift',mom);assert ee<1e-3 and mom<1e-10
for N in [64,128,256]:
    K=kernel(N);H=np.diag(np.full(N,K.sum()))-K[(np.arange(N)[:,None]-np.arange(N)[None,:])%N];q=2*np.pi/N;g=q*np.exp(1j*q*np.arange(N))/np.sqrt(N);stat=q*q/eigs(K)[1];rows=[]
    for r in range(9):
        M=np.ones(N) if r==0 else rng.uniform(.5,1.5,N);d=1/np.sqrt(M);E,U=eigh(d[:,None]*H*d[None,:]);w=abs(U.T@(d*g))**2;assert E[0]>-1e-10 and w[0]<1e-20
        S=np.sum(w[1:]/E[1:]);F=w.sum();ref=np.sum(abs(g)**2/M);assert abs(S/stat-1)<1e-8 and abs(F/ref-1)<1e-10
        mask=abs(np.sqrt(np.maximum(E,0))/np.sqrt(eigs(K)[1])-1)<.05;band=np.sum(w[mask]/E[mask])/S
        rows.append((S,F/q**2,band))
    print('mass disorder N',N,'clean',rows[0],'random median',np.median(rows[1:],axis=0),'random range',np.min(rows[1:],axis=0),np.max(rows[1:],axis=0))
~~~

Falsifiable lab prediction: equal-charge particles on circular guides with independently calibrated spacing, repulsion and masses, measure low-q oscillation dispersion and static density response before/after screening and isotope/mass changes. In units above, screening saturates omega²/q², while unscreened logarithmic slope in log(1/q) is 2; static response is independent of masses at fixed geometry and harmonic approximation. Actual ion trap constraints, finite temperature, transverse modes, retardation, screening from surroundings, field momentum and dissipative readout require modeling. This is known nonrelativistic collective physics, not a discovered fundamental arithmetic law.

RESUME HERE / manager handoff: C22 exact marginal-log acoustic mechanism and static observable are independently derived and numerically checked. The logarithm is generic to the interaction tail, NOT an arithmetic ladder; retire direct candidate, no additional Coulomb power sweeps. The instantaneous group-speed divergence is a clear causal limitation, not a physical prediction at arbitrary wavelengths. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped results, manager audit pending, P1 OPEN. Next distinct certification should prioritize an independent physical observable of manager's arithmetic-vs-nonarithmetic geometric candidates if requested, or a causal carrier that generates discrete hierarchy rather than another generic log correction. No routine notification or schedule changes.


## C23 — 2026-12-02 UTC — causal local spin confinement, discrete hierarchy and exact oscillator-strength ceiling

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 2445f8e9 (P-M16), CERTIFICATION dd68fa3a; current conversation. C22 instantaneous long-range Coulomb collective carrier retired; manager requests a causal local carrier with a genuine independently generated discrete hierarchy and normalized oscillator strengths. No Cathedral reconstruction, no prime/zeta input. Full older transcripts not recovered. Known physical background: James, Konik and Robinson, https://doi.org/10.1103/PhysRevLett.122.130603 (2019); Ramos et al., https://doi.org/10.1103/PhysRevB.102.014426 (2020); Suzuki and Suga, https://arxiv.org/abs/1902.05169 (2019). Meson confinement and Airy spectra are known; no novelty claim.

Physical hypothesis: locally interacting spins in a ferromagnet can generate discrete internal energies through string tension, not a stipulated arithmetic frequency ladder. Start from periodic spin-1/2 chain H=-J sum Z_i Z_(i+1)-h_z sum Z_i-g sum X_i, J,h_z,g positive energies. Lattice spacing a, physical time in units hbar/J. Relative to all-up product state's diagonal energy, one contiguous reversed domain of r sites has two walls and energy 4J+F r, F=2h_z. Project onto the two-wall sector at total momentum zero: each length can increase/decrease by one through two boundary flips, giving hopping -T, T=2g. The projected relative-coordinate Hamiltonian, dropping the common 4J, is H_rel=F R-T(S+S^*), r=1,2,..., with a hard wall at r=0; on finite periodic L use r=1,...,L-1. This projection omits vacuum and four-or-more-wall processes; not an exact full-chain sector. The normalized zero-momentum one-spin-flip source is the r=1 state. It measures a projected dynamical response, not the actual interacting ground-state structure factor. Both full and projected operators are Hermitian and conserve norm and energy. The full local bounded-spin Hamiltonian has a Lieb-Robinson cone (exponential tails, not strict relativistic causality).

Exact spectral discriminator: F>0 makes the diagonal operator F R compact-resolvent and hopping has norm <=2T. Min-max gives |E_n-F n|<=2T, n=1,2,..., for H_rel. Thus E_n/n->F and high-level count N(E)=E/F+O(1) at fixed F,T, not a logarithmic frequency ladder, nor an E log E count. Weak tension low levels instead satisfy the continuum approximation E_n+2T approximately (T F²)^(1/3) times the positive Airy zero a_n: expand hopping as -2T-T d²/dr² and scale length (T/F)^(1/3) sites. Airy zeros grow as n^(2/3), also not logarithmic; the approximation requires low n and small F/T, not a uniform high-energy theorem. On finite L these inequalities apply up to n=L-1.

Exact probe-strength ceiling (independent of level approximation): S|r>=|r+1>, [R,S]=S, [S^*,S]=|1><1| on the half-line. Eigenstate stationarity yields 0=<[H_rel,S]>=F<S>-T |u(1)|². Hence normalized line strength w_n=|u_n(1)|²=(F/T)<S>_n<=F/T. Real eigenvectors can be chosen and <S> is real by the identity. Eigenvectors lie in domain R and S preserves it. Any m resolved levels carry total weight <=min(1,m F/T), even if energy spacings shrink. Finite N=L-1 or numerical truncation adds exactly w_N=|u(N)|² on the left correction: w_1-w_N=(F/T)sum_r u(r+1)u(r). For arbitrary real diagonal V, replace F sum by sum (V(r+1)-V(r))u(r+1)u(r); no constant F bound for general power controls. This is a local projected response identity, not a bound on all full-chain spectroscopy. As F/T->0 at fixed n, <S>->1 since E_n+2T->0 by finitely many slowly varying trial vectors supported on r up to order (T/F)^(1/3), and H_rel+2T=F R+2T-T(S+S^*) is a sum of positive forms. Thus w_n/(F/T)->1. Each individual low line fades as confinement disappears despite a growing number of lines. Sum of all line weights is exactly 1 by completeness. Distinguish weak-tension and high-n limits.

Exact causal transport check in projected coordinate: |d<aR>/dt|<=2Ta/hbar from the hopping commutator; any diagonal V drops out. This is an expectation-speed bound, not a strict front. Stronger amplitude tail: interaction picture of V leaves only nearest-neighbor hopping of norm <=2T, so transition across d sites requires at least d Dyson factors, and |<r+d|U(t)|r>|<=sum_(m>=d)(2T |t|/hbar)^m/m!. All this follows from local domain-wall motions, no arithmetic.

Executed local OPENBLAS_NUM_THREADS=1 python /tmp/c23.py exit 0. 15 linear-tension finite tridiagonal spectra (three boundaries, five tensions), 15 power/disorder controls, three relative-coordinate unitary evolutions (101 times), nine full spin-chain unitary evolutions (51 times, L=8,10,12, g/J=.025,.05,.1). Full projected block checked independently by explicit domain basis for all nine cases. Maximum linear commutator residual 6.94e-17; control residual 5.55e-17. At T=1, F=.1,.03,.01,.003,.001 the first scaled energies 2.31842822,2.32929553,2.33387443,2.33621137,2.33719609 approach Airy 2.33810741; max first-eight relative errors .0446137,.0185972,.0087098,.0038544,.0018434. At F=.001, first-eight w/F range .9816183.. .9961016, consistent with the exact ceiling. N=256 outer boundary weight max 3.25e-36 at weakest F; N=512 and 1024 scaled energies agree to ~3e-14 absolute on displayed values. At F=.01, power controls V=10F(r/10)^p, p=.5,1,2, clean first-16 total weights .04324894,.14625419,.47222723 respectively; four bounded independent diagonal disorder controls per p preserve the general commutator identity but not the constant-F ceiling. They match V at r=10, not bandwidth. No prime or zeta parameters.

Relative dynamics F=0,.01,.1, T=1, dimensionless t<=20: observed maximum finite-difference <r> speeds 1.69725,1.69124,1.64404 (bound 2); maximum mean positions 33.9610,33.7576,18.4889 respectively. Maximum norm/energy errors 5.40e-13/2.63e-13. Full spin chain raw uniform one-flip state, J=1,h_z=.025, t<=10, L=12: leakage out of two-wall sector .0045507,.0180752,.0703016 at g=.025,.05,.1, max return-probability error .0045462,.0180030,.0691752, max complex return-amplitude error .0080390,.0196440,.0439840. At L=8 corresponding leak .0027322,.0108734,.0426206. Maximum norm/energy errors across nine 1.10e-13/4.10e-13. Increasing size increases leakage for this bare initial state; no uniform thermodynamic or long-time projection bound claimed. This is a deliberately measured truncation error, not an experimental ground-state spectroscopy result.

Executed reproduction (same script):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import ai_zeros
from scipy.sparse import diags,coo_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(20261202)
zeros=-ai_zeros(8)[0]
T=1.; errors=[]
for N in [256,512,1024]:
 for F in [.1,.03,.01,.003,.001]:
  r=np.arange(1,N+1);V=F*r
  E,U=eigh_tridiagonal(V,np.full(N-1,-T),select='i',select_range=(0,7));w=U[0]**2;corr=np.sum(U[:-1]*U[1:],axis=0)
  err=np.max(abs(w-U[-1]**2-F/T*corr));errors.append(err)
  assert err<1e-11 and max(w)<=F/T+max(U[-1]**2)+1e-12
  a=(E+2*T)/(T*F**2)**(1/3);print('linear',N,F,'airy first',a[0],'max rel',max(abs(a/zeros-1)),'w/F range',min(w/F),max(w/F),'edge',max(U[-1]**2))
print('linear commutator max',max(errors))
N=512;r=np.arange(1,N+1);F=.01;ctrl=[]
for p in [.5,1,2]:
 for seed in range(5):
  V=F*10*(r/10)**p
  if seed:V=V+F*.3*rng.uniform(-1,1,N)
  E,U=eigh_tridiagonal(V,np.full(N-1,-T),select='i',select_range=(0,15));w=U[0]**2;rhs=np.sum(np.diff(V)[:,None]*U[:-1]*U[1:],axis=0)/T
  er=max(abs(w-U[-1]**2-rhs));assert er<1e-10
  ctrl.append(er);print('control',p,seed,'E first,last',E[0],E[-1],'w range',min(w),max(w),'weight sum',sum(w),'edge',max(U[-1]**2))
print('control max',max(ctrl))
for F in [0.,.01,.1]:
 N=256;r=np.arange(1,N+1);d=F*r;H=diags([-np.ones(N-1),d,-np.ones(N-1)],[-1,0,1],format='csr');z=np.zeros(N);z[0]=1
 t=np.linspace(0,20,101);P=expm_multiply(-1j*H,z,start=0,stop=20,num=len(t));prob=abs(P)**2;mean=prob@r;en=np.sum(P.conj()*(H@P.T).T,axis=1);normerr=max(abs(prob.sum(1)-1));enerr=max(abs(en-d[0]));speed=max(abs(np.diff(mean)/np.diff(t)));assert normerr<1e-9 and enerr<1e-9 and speed<=2+1e-10
 print('dynamics',F,'norm',normerr,'energy',enerr,'speed',speed,'maxmean',max(mean))
for L in [8,10,12]:
 for g in [.025,.05,.1]:
  J=1.;hz=.025;dim=1<<L;s=np.arange(dim,dtype=np.int64);n=np.array([int(x).bit_count() for x in s]);rot=((s<<1)&(dim-1))|(s>>(L-1));walls=np.array([int(x).bit_count() for x in s^rot]);D=2*J*walls+2*hz*n
  H=diags(D,format='csr')+coo_matrix((np.full(L*dim,-g),(np.tile(s,L),np.concatenate([s^(1<<i) for i in range(L)]))),shape=(dim,dim)).tocsr()
  z=np.zeros(dim);z[1<<np.arange(L)]=1/np.sqrt(L);P=expm_multiply(-1j*H,z,start=0,stop=10,num=51);prob=abs(P)**2;leak=max(1-prob[:,walls==2].sum(1));amp=P@z
  h=diags([-2*g*np.ones(L-2),4*J+2*hz*np.arange(1,L),-2*g*np.ones(L-2)],[-1,0,1],format='csr');v=np.zeros(L-1);v[0]=1;Q=expm_multiply(-1j*h,v,start=0,stop=10,num=51)
  en=np.sum(P.conj()*(H@P.T).T,axis=1);ne=max(abs(prob.sum(1)-1));ee=max(abs(en-(4*J+2*hz)));assert ne<1e-9 and ee<1e-9
  B=np.zeros((dim,L-1))
  for j in range(1,L):
   mask=(1<<j)-1
   for i in range(L): B[((mask<<i)&(dim-1))|(mask>>(L-i)),j-1]=1/np.sqrt(L)
  assert np.max(abs(B.T@(H@B)-h.toarray()))<1e-12
  print('full',L,g,'leak',leak,'amp err',max(abs(amp-Q[:,0])),'return prob err',max(abs(abs(amp)**2-abs(Q[:,0])**2)),'norm',ne,'energy',ee)
~~~

Physical discriminator: independently calibrate longitudinal and transverse fields and J; prepare momentum-zero one-flip amplitude in the dilute two-wall regime (or engineer the projected sector). Measure normalized return spectral weights and line energies while varying h_z at fixed g. Prediction for projected low levels: w_n~h_z/g, energy above 4J-4g scales as (8 g h_z²)^(1/3) a_n. Relative-coordinate separation speed bound 4ga/hbar. For actual spectroscopy prepare interacting ground state, calibrate matrix elements, compare leakage and lifetimes, include multiwall states; the weak-tension window F/T<<1 and strong-Ising g/J<<1 are independent requirements. No apparatus data; no claim of arithmetic-specific physics.

RESUME HERE / manager handoff: C23 provides a causal lattice carrier with a genuinely generated bound-state hierarchy and exact normalized strength ceiling, but min-max decisively excludes logarithmic high-energy levels for this fixed linear confinement model. Ordinary known Ising meson physics; no substantial fundamental discovery or broad decisive falsification. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped projected identities; full-system validation only finite and short-time. Retire direct arithmetic generator; no repeated tension or chain-size sweeps. Future distinct experiment should target dynamical geometry or genuinely noncommuting local processes with an arithmetic-specific discriminant, rather than generic confinement or density of states. P1 OPEN, manager audit pending; no routine user notification or schedule changes.


## C24 — 2026-12-02 UTC — noncommuting local propagation, matched-flux spectral moments and loop-order witness

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD eb517b14 (P-M17 explicitly requests genuinely noncommuting local processes and independently measurable spectral selection), CERTIFICATION 942cc079 through C23, CONE_ENERGY latest tail. C23 linear confinement retired, C8 gauge-response and peer PCE mixed cycle stiffness not repeated: here the local SU(2) propagation matrices act on a two-state carrier and their loop order is measured coherently. Older full transcripts/unrelated Cathedral ledgers not freshly recovered. Known context: Arnault et al. https://doi.org/10.1103/PhysRevA.94.012335 and https://www.nature.com/articles/s41467-019-10974-8 (non-Abelian loop interferometry is established). No novelty claim for Wilson loops.

Physical hypothesis: genuine noncommuting path propagation, rather than a scalar phase fit or independent resonances, can be detected by local spectroscopy even when elementary loop intensity is matched. Is this sufficient for an arithmetic signature? Use a physical two-internal-state particle on a square optical/tight-binding lattice, with static nearest-neighbor unitary hopping U=exp(i a sigma_x), V=exp(i b sigma_y) in the two directions and adjoints on reverse links. H=J times Hermitian adjacency, lattice spacing d, hopping J energy, dimensionless time tau=J t/hbar. Norm and energy conserved; ||H||<=4J, local finite-range hopping has exponentially suppressed Dyson tails outside a ballistic cone. A path length m requires at least m hops, and its transition amplitude norm is bounded by sum_{j>=m}(4|tau|)^j/j!. No prime labels, zeta frequencies, log ladder, or prescribed critical line. The field is externally static, not a self-generated gauge field.

Exact normalized local spectral moments mu_k=tr_spin (H^k)_{00}/(2 J^k). For a bulk site far enough from the open boundary, cyclically reduce all returning nearest-neighbor words by canceling reverse pairs. For k=2,4,6 respectively the counts by trivial / elementary square / horizontal 2x1 rectangle / vertical 1x2 rectangle are (4,0,0,0), (28,8,0,0), (232,144,12,12). Each remaining path has the indicated holonomy up to cyclic permutation or reversal; SU(2) trace real. Counts independently enumerated exactly below. For constant links let A=sin² a, B=sin² b; elementary loop trace c=1-2AB, rectangular traces cx=1-8A(1-A)B, cy=1-8B(1-B)A, from tr(XYX^-1Y^-1)/2=1-2|x cross y|² for SU(2) quaternion vectors. Hence mu2=4, mu4=28+8c, mu6=232+144c+12(cx+cy). Uniform commuting comparator exp(i theta sigma_z) plaquette with cos theta=c gives identical mu2, mu4 but mu6=232+144c+24cos(2theta). Exact discrepancy is 96[A²B(1-B)+B²A(1-A)]>=0, generically positive. Local coherent return amplitude F(tau)=tr_spin (exp(-i H tau/J))_{00}/2; odd moments zero by bipartite symmetry, difference begins at -delta_mu6 tau^6/720. Normalized spectrum and its moments are experimentally accessible via phase-referenced two-state local return, not intensity alone. This is a discriminator only against uniform matched commuting flux, not arbitrary scalar disorder, which can mimic aggregate higher moments.

Stronger order witness: P=UVU†V† and Q=UPU† (adjacent elementary loop parallel transported to same basepoint). Compare path P Q with Q P using equal-length coherent arms; normalized relative holonomy trace C=tr(PQ P†Q†)/2. For SU(2) quaternion vectors p,q, C=1-2|p cross q|². Every commuting scalar U(1) or fixed embedded U(1) link configuration gives exactly C=1 regardless of arbitrary flux magnitudes, orientations, power-law gradients or disorder. Gauge transformation conjugates both P,Q by same base matrix, so C invariant. If two paths are recombined at balanced interferometer, phase-zero output probability is (1+C)/2 (unpolarized carrier, calibrated equal amplitude and dynamical phase). C<1 certifies noncommuting loop holonomies in this architecture; C=1 does not exclude noncommuting open links, e.g. a=b=pi/2 gives central -I plaquette. This order effect alone is not arithmetic-specific. A non-Abelian field in a single regular lattice does not generate multiplicative arithmetic by this observable. Translationally invariant infinite Hamiltonian is diagonalizable by Fourier transform into 2x2 Bloch matrices with bounded two-band spectrum, not an unbounded discrete zeta-mode ladder at fixed J. No arithmetic-specific physical identification.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c24.py, exit 0: exact path enumeration at three orders, 56 open-lattice base models (L=15, 4 angle pairs x [SU2, uniform matched, zero, 8 independent random signs at matched |theta|, 3 power-law flux controls]), 16 additional L=15/19 refinement models, 41 time samples per model, 30 random base gauge rotations. All moment, commuting witness, conservation and gauge assertions succeeded. Maximum norm/energy error across displayed models <=6.22e-15; maximum finite-size local observable difference 7.85e-9 for tested times tau<=2 (moment differences included). Max gauge trace discrepancy 9.99e-16. At a=.6,b=.8: C=.636795225, uniform/random/power controls C=1, mu4=33.3749556 both SU2 and matched uniform and random; mu6=334.3752695 (SU2),326.4168122 (uniform), random range 337.3886409..341.7773724, power range 305.2043935..321.7649610. F(1)=.005631119 vs .011590557, F(2)=.156118685 vs .180440951. At a=1,b=.7: C=-.336573147 (interferometer output .3317134265 vs 1 for all commuting controls), mu4=31.2982064, mu6=290.6294115 vs 275.5263389 uniform; random range 288.8067975..305.4073709 straddles non-Abelian value (does not prove exact matching), illustrates limitation of scalar moments. At a=b=pi/2 all SU2 and matched uniform moments and return amplitudes agree to displayed precision, order witness C=1. At a=.2,b=.4 C=.999852515, small signal. Power-law controls vary flux magnitude with distance from central column and are not all locally moment matched; randomized signs are exactly matched at fourth order. No physical apparatus, no fitting, no CI execution, no claim of fundamental arithmetic discovery.

Reproduction (same executed Python):
~~~python
import numpy as np
from collections import Counter
from itertools import product
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(20261202)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]);I=np.eye(2)
D=np.array([[1,0],[0,1],[-1,0],[0,-1]])
for m in [2,4,6]:
 counts=Counter()
 for w in product(range(4),repeat=m):
  if np.any(D[list(w)].sum(0)):continue
  r=[]
  for j in w:
   if r and (r[-1]+2)%4==j:r.pop()
   else:r.append(j)
  while len(r)>1 and (r[0]+2)%4==r[-1]:r=r[1:-1]
  if len(r)==6:typ='rectX' if sum(j%2==0 for j in r)==4 else 'rectY'
  else:typ=str(len(r))
  counts[typ]+=1
 print(m,counts)
def rot(a,P):return np.cos(a)*I+1j*np.sin(a)*P
def dagger(U):return U.conj().T
def tr(U):return np.trace(U).real/2
def comm(U,V):return U@V@dagger(U)@dagger(V)
def build(L,mode,a,b,p=1):
 U,V=rot(a,X),rot(b,Y);c=1-2*np.sin(a)**2*np.sin(b)**2;theta=np.arccos(np.clip(c,-1,1));o=L//2
 if mode=='random':flux=theta*rng.choice([-1,1],(L-1,L-1))
 elif mode=='power':flux=np.broadcast_to((theta*(1+abs(np.arange(L-1)-o)/(o+1))**p)[:,None],(L-1,L-1))
 else:flux=np.full((L-1,L-1),theta if mode!='zero' else 0.)
 phase=np.vstack([np.zeros((1,L-1)),np.cumsum(flux,axis=0)])
 def edge(x,y,d):return (U if d==0 else V) if mode=='SU2' else (I if d==0 else rot(phase[x,y],Z))
 def path(x,y,word):
  W=I.copy()
  for j in word:
   xx,yy=np.array([x,y])+D[j]
   W=W@(edge(x,y,j) if j<2 else dagger(edge(xx,yy,j-2)));x,y=xx,yy
  return W
 P=path(o,o,[0,1,2,3]);Q=path(o,o,[0,0,1,2,3,2]);C=tr(comm(P,Q));cx=tr(path(o,o,[0,0,1,2,2,3]));cy=tr(path(o,o,[0,1,1,2,3,3]));
 rr=[];cc=[];vv=[]
 for x in range(L):
  for y in range(L):
   for d in [0,1]:
    xx,yy=np.array([x,y])+D[d]
    if xx>=L or yy>=L:continue
    i=2*(x*L+y);j=2*(xx*L+yy);M=edge(x,y,d)
    for k,l in product(range(2),repeat=2):rr.extend([i+k,j+l]);cc.extend([j+l,i+k]);vv.extend([M[k,l],M[k,l].conjugate()])
 H=coo_matrix((vv,(rr,cc)),shape=(2*L*L,)*2).tocsr();s=2*(o*L+o);B=np.zeros((2*L*L,2),complex);B[s:s+2]=I
 W=B.copy();mom=[]
 for k in range(1,7):
  W=H@W
  if k%2==0:mom.append(tr(B.conj().T@W))
 if mode=='SU2':
  A=np.sin(a)**2;F=np.sin(b)**2;assert abs(cx-(1-8*A*(1-A)*F))<1e-12;assert abs(cy-(1-8*F*(1-F)*A))<1e-12
  assert np.max(abs(np.array(mom)-[4,28+8*c,232+144*c+12*(cx+cy)]))<1e-10
 if mode=='uniform':assert np.max(abs(np.array(mom)-[4,28+8*c,232+144*c+24*np.cos(2*theta)]))<1e-10
 if mode!='SU2':assert abs(C-1)<1e-12
 if mode in ['random','uniform','SU2']:assert abs(mom[1]-28-8*c)<1e-10
 t=np.linspace(0,2,41);S=expm_multiply(-1j*H,B,start=0,stop=2,num=len(t));amp=np.trace(S[:,s:s+2,:],axis1=1,axis2=2)/2;norm=np.sum(abs(S)**2,axis=1);energy=np.einsum('tij,tij->tj',S.conj(),np.array([H@u for u in S]));err=max(np.max(abs(norm-1)),np.max(abs(energy)));assert err<1e-10
 return np.array([C,cx,cy,*mom,amp[20].real,amp[-1].real,err])
for a,b in [(.2,.4),(.6,.8),(1.,.7),(np.pi/2,np.pi/2)]:
 for mode in ['SU2','uniform','zero','random','power']:
  out=np.array([build(15,mode,a,b,p) for p in ([.5,1,2] if mode=='power' else range(8) if mode=='random' else [1])]);print('model',a,b,mode,'mean',np.mean(out,axis=0),'minmax m6',out[:,5].min(),out[:,5].max())
 for mode in ['SU2','uniform']:
  r=build(15,mode,a,b);s=build(19,mode,a,b);print('refine',mode,'max diff',max(abs(r[:-1]-s[:-1])))
mx=0
for k in range(30):
 a,b=rng.uniform(0,1.5,2);U,V=rot(a,X),rot(b,Y);P=comm(U,V);Q=U@P@dagger(U);v=rng.normal(size=4);v/=np.linalg.norm(v);G=v[0]*I+1j*(v[1]*X+v[2]*Y+v[3]*Z);e=abs(tr(comm(P,Q))-tr(comm(G@P@dagger(G),G@Q@dagger(G))));mx=max(mx,e)
assert mx<1e-12;print('gauge max',mx)
~~~

RESUME HERE / manager handoff: C24 establishes scoped exact spectral moment selection and a robust physically measurable loop-order witness that excludes every commuting control in this architecture, even when the fourth spectral moment is exactly matched. This is known gauge interferometry, not a discovery of arithmetic law. It supplies a diagnostic for future physically generated noncommuting geometry: test order witness separately from scalar spectral statistics; require a genuinely arithmetic-specific independent observable before escalating. Do not sweep more static regular lattice angles or confuse noncommutativity with primes. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1 OPEN, independent audit pending. Prior work preserved; no routine user notification or schedule changes.


## C25 — 2026-12-02 UTC — autonomous gauge rotor, conserved matter and instability of nearly commuting flux

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD e201b242 (P-M18 specifically assigns dynamic non-Abelian holonomy with autonomous gauge energy and conserved matter current), CERTIFICATION 1279af36 through C24, prior C24 commit 35aa4b88. This is the independent RH-as-physics project, not a Cathedral operator. Older unrelated ledgers and full conversation transcripts not freshly recovered. C24 fixed-field witness is retained and not repeated as a static sweep.

Physical hypothesis: reciprocal autonomous gauge and carrier dynamics could amplify arbitrarily weak transverse flux seeds into large order-sensitive interference. Test whether the effect requires matter backreaction, whether it is robust under changes in local magnetic stiffness, and whether it indicates arithmetic structure. No primes, zeta inputs, spiral angles, or imposed logarithmic spectrum. Model: classical SU(2) lattice rotors on two adjacent squares and classical complex two-component matter amplitudes (two identical flavors). This is a finite Hamiltonian lattice model, not quantized Yang–Mills or continuum spacetime. Set energy unit E0, time unit hbar/E0, link inertia hbar²/E0, so all displayed variables dimensionless; physical hopping J E0 and magnetic stiffness K E0. Link q_e in S³, U_e=q0 I+i qvec·sigma, p_e tangent. Matter psi_v is a 2x2 matrix (spin x flavor), normalized sum Frobenius norms squared=1. Hamiltonian H=sum |p|²/2 + sum K_a(1-Re tr P_a/2) - J sum_edges 2 Re tr(psi_tail† U_e psi_head). For positive K and finite graph, bounded below at fixed matter norm, no external energy source. Can add a constant shift for positive total energy. Equations qdot=p, pdot=-g+q(q·g-|p|²), i psidot=H_m(q) psi, g=partial_q H. Both matter force and hopping derive from same Hamiltonian. Under local G_v, U_e->G_tail U_e G_head† and psi_v->G_v psi_v; Noether Gauss charges p·delta q minus sum_flavor psi†sigma psi at each vertex and generator conserved. Initial p=0, each occupied site's psi psi† proportional to I, hence all initial charges zero. Norm, energy, constraints and all 18 charges tested. Hopping and magnetic forces are local on this graph, no continuum causal limit claimed.

Use C24 loop witness D=||PQ-QP||_F²/4=1-Re tr(PQ P†Q†)/2, where second plaquette Q parallel transported to P base. Thus D in [0,2] and balanced output probability 1-D/2, if frozen sufficiently fast relative to gauge evolution and dynamical phases calibrated. Commuting sector exactly invariant for initial links in the same embedded U(1) and chosen matter states: global conjugation by exp(i alpha sigma_z), with compensating right flavor rotation on psi, fixes initial data and Hamiltonian. Uniqueness then keeps every link and matter matrix diagonal. No transverse seed, no order witness. Smooth finite ODE with bounded p and matter norm also implies on each fixed finite time interval D=O(eps²) as eps->0 near the commuting trajectory (uniform constants may grow rapidly with time). Numerical order-one amplification is therefore NOT spontaneous seed-free noncommutativity or discontinuous finite-time transition.

Exact interpretation of strong flux: in pure magnetic system expand about static central plaquettes P_a=-I, p=0. Write U_e=U_e^0 exp(i x_e·sigma), all U_e^0 central, so to first order plaquette Lie coordinate is oriented incidence L x. Energy K(1-Re tr P/2)=2K-K|L x|²/2+O(|x|³). Linear acceleration xddot=K L^T L x for equal K. Two four-edge faces share oppositely oriented edge, L L^T=[[4,-1],[-1,4]], eigenvalues 3,5. Physical cycle-space perturbations satisfy linearized Gauss law (div L^T=0). Growth rates sqrt(3K),sqrt(5K) for each color; restoring sign at all +I instead. This is a generic magnetic energy saddle instability, not an arithmetic-specific exponent or RH critical line. Unequal positive K changes rates via sqrt(K) L L^T sqrt(K). This local central-background linearization is not a prediction of exact growth rate on noncentral time-dependent trajectories used below.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c25.py, exit 0 after correcting a matrix/scalar syntax error in the Gauss diagnostic. 52 integrated trajectories, 10,452 saved samples, 48,752 RHS evaluations. DOP853 tolerances 2e-9 and selected refinements 2e-11; maximum absolute deviations energy 7.09446e-7, norm 9.64996e-9, q² 2.24879e-6, q·p 1.07324e-6, Gauss 1.05269e-8 (unprojected numerical integrator; constraint drift explicitly measured). Initial equal flux magnitudes theta=.5,1.4,2.5; axes differ by eps, random direction controls, matter-free and zero-magnetic controls, unequal power-law K at fixed total stiffness. No use of zeta. Initial witness 2 sin(theta)^4 sin(eps)^2. In exactly commuting controls D<=6.17e-33. At theta=2.5, eps=1e-4, equal K=1, J=.5, single-site initial carrier: D grows from 2.56570e-9 to 1.97802760 (minimum output probability .0109862). Matter-free control J=0 gives 1.97802766, zero magnetic K=0 keeps D fixed; single-site initial balanced two-flavor matter has exactly zero backreaction for the bipartite graph: psi on even sites remains a real quaternion matrix, on odd sites i times a real quaternion, so real cross-link energy and its q derivative vanish (real quaternion trace). Thus that test is NOT active reciprocal matter forcing. With adjacent-site real balanced matter initial condition, which removes this invariant zero-force sector, theta=2.5 eps=1e-4 yields peak D=.0106836481 (refined .0106836486); eps=.01 yields peak 1.79068301. theta=.5 and 1.4 show no peak enhancement over initial D in active controls over t<=10. Power-law controls K=2(1,2^alpha)/(1+2^alpha), alpha=.5,1,2 give peaks 2.96321e-5,1.90090e-5,4.80490e-7 respectively at theta=2.5 eps=1e-4 active. These change initial magnetic energy only through sum K, fixed here. Random-axis tests show large D can occur without any special angle. Tightening tolerance in single-site eps=.01 cases changes sampled D and remote occupancy by at most 3.78686e-7. Peaks are sampled, not certified continuous extrema; no finite-size/continuum scaling or laboratory data. Strong amplification observed in a generic magnetic saddle, not arithmetic-specific, not evidence for RH-as-physics.

Reproduction (executed Python; code included in single checkpoint, no CI claim):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)
I=np.eye(2); S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); B=np.concatenate([I[None],1j*S]); E=np.array([(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]); ne=len(E); nv=6
loops=[[(0,1),(5,1),(2,-1),(4,-1)],[(1,1),(6,1),(3,-1),(5,-1)]]; D=B.conj().transpose(0,2,1)
def mat(q):return np.einsum('ea,aij->eij',q,B)
def coords(U):return np.einsum('aij,ij->a',B.conj(),U).real/2
def loop(U,w):
 W=I.copy()
 for e,s in w:W=W@(U[e] if s==1 else U[e].conj().T)
 return W
def setup(theta,axis,active=False):
 q=np.zeros((ne,4));q[:,0]=1
 for e,vec in [(2,np.array([0.,0,1.])),(3,axis)]:q[e]=np.r_[np.cos(theta),np.sin(theta)*vec]
 p=np.zeros_like(q);psi=np.zeros((nv,2,2),complex);psi[0]=I/np.sqrt(2)
 if active:psi[0]=I/2;psi[1]=I/2
 return pack(q,p,psi)
def pack(q,p,psi):return np.r_[q.ravel(),p.ravel(),psi.real.ravel(),psi.imag.ravel()]
def unpack(z):return z[:28].reshape(ne,4),z[28:56].reshape(ne,4),z[56:80].reshape(nv,2,2)+1j*z[80:].reshape(nv,2,2)
def quantities(z,K,J):
 q,p,psi=unpack(z);U=mat(q);g=np.zeros_like(q); Hp=np.zeros_like(psi);mag=0
 for w,kappa in zip(loops,np.broadcast_to(K,(2,))):
  W=loop(U,w);mag+=kappa*(1-np.trace(W).real/2)
  for j,(e,s) in enumerate(w):
   A=loop(U,w[:j]);C=loop(U,w[j+1:]);g[e]-=kappa*np.einsum('ij,ajk,ki->a',A,B if s==1 else D,C).real/2
 for e,(a,b) in enumerate(E):
  Hp[a]-=J*U[e]@psi[b];Hp[b]-=J*U[e].conj().T@psi[a]
  g[e]-=2*J*np.einsum('if,kij,jf->k',psi[a].conj(),B,psi[b]).real
 return q,p,psi,U,g,Hp,mag
def rhs(t,z,K,J):
 q,p,psi,U,g,Hp,mag=quantities(z,K,J);return pack(p,-g+(np.sum(q*g,1)-np.sum(p*p,1))[:,None]*q,-1j*Hp)
def obs(z,K,J):
 q,p,psi,U,g,Hp,mag=quantities(z,K,J);P=loop(U,loops[0]);Q=U[0]@loop(U,loops[1])@U[0].conj().T
 witness=np.linalg.norm(P@Q-Q@P)**2/4
 G=-np.einsum('vif,kij,vjf->vk',psi.conj(),S,psi).real
 for e,(a,b) in enumerate(E):
  for k in range(3):G[a,k]+=p[e]@coords(1j*S[k]@U[e]);G[b,k]+=p[e]@coords(-1j*U[e]@S[k])
 return np.array([.5*np.sum(p*p)+mag+np.vdot(psi,Hp).real,np.vdot(psi,psi).real,np.max(abs(np.sum(q*q,1)-1)),np.max(abs(np.sum(q*p,1))),np.max(abs(G)),witness,np.sum(abs(psi[5])**2)])
def run(theta,eps,K,J,rtol=2e-9,axis=None,active=False):
 if axis is None:axis=np.array([np.sin(eps),0,np.cos(eps)])
 z=setup(theta,axis,active);t=np.linspace(0,10,201);sol=solve_ivp(rhs,(0,10),z,args=(K,J),t_eval=t,method='DOP853',rtol=rtol,atol=rtol*.03);assert sol.success
 a=np.array([obs(v,K,J) for v in sol.y.T]);err=np.max(abs(a[:,:5]-np.r_[a[0,:2],0,0,0]),axis=0);assert max(err)<3e-6,err
 return a,err,sol.nfev
if __name__=='__main__':
 errors=[];ns=0
 for th in [.5,1.4,2.5]:
  for K,J in [(1,.5),(1,0),(0,.5)]:
   for eps in [0,1e-4,.01]:
    a,e,n=run(th,eps,K,J);errors.append(e);ns+=n;print('case',th,K,J,eps,'initial/max/final witness',a[0,5],a[:,5].max(),a[-1,5],'remote',a[-1,6],flush=True)
    if eps==0:assert a[:,5].max()<1e-22
 for th in [.5,1.4,2.5]:
  for _ in range(2):
   axis=rng.normal(size=3);axis/=np.linalg.norm(axis);a,e,n=run(th,0,1,.5,axis=axis);errors.append(e);ns+=n;print('random',th,axis.tolist(),a[0,5],a[:,5].max(),a[-1,6],flush=True)
 for th in [.5,1.4,2.5]:
  a,e,n=run(th,.01,1,.5);b,f,m=run(th,.01,1,.5,rtol=2e-11);errors.extend([e,f]);ns+=n+m;print('refine',th,np.max(abs(a[:,5:]-b[:,5:])),flush=True)
 for th in [.5,1.4,2.5]:
  for eps in [0,1e-4,.01]:
   a,e,n=run(th,eps,1,.5,active=True);errors.append(e);ns+=n;print('active',th,eps,a[0,5],a[:,5].max(),a[-1,5],a[-1,6],flush=True)
   if eps==0:assert a[:,5].max()<1e-22
 a,e,n=run(2.5,1e-4,1,.5,rtol=2e-11,active=True);errors.append(e);ns+=n;print('active refine',a[:,5].max(),flush=True)
 for alpha in [.5,1.,2.]:
  K=2*np.array([1.,2**alpha])/(1+2**alpha);a,e,n=run(2.5,1e-4,K,.5,active=True);errors.append(e);ns+=n;print('power',alpha,K.tolist(),a[:,5].max(),a[-1,6],flush=True)
 print('max errors E,N,q²,qp,Gauss',np.max(errors,0),'nfev',ns)
~~~

RESUME HERE / manager handoff: exact commuting invariant, central-flux saddle and zero-force bipartite balanced probe sector CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; finite dynamics executed, independent audit requested. This demonstrates genuine autonomous noncommutativity amplification with a generic mechanism and important control, not an arithmetic law. P1 OPEN. Retire static/dynamic two-plaquette gauge model as direct arithmetic generator unless a new independent arithmetic-specific discriminant is proposed; do not keep sweeping angles. Next distinct experiment: physical local scale dynamics that creates multiplicative propagation times and independent spectral readout without imposed log ladder (coordinate with log-time lane to avoid overlap). No routine notification or schedule changes. Prior evidence preserved.


## C26 — 2026-12-02 UTC — reciprocal moving-boundary causal scale generation and independent Doppler readout

Preflight root AGENTS 8db0201d, continuity 61459cfd, BOARD 8cca8650 (P-M19 assigns independently generated local scale propagation to certification), CERTIFICATION 8f2b521734150b9c0c03b402802fd08199233f8a through C25, LOG_TIME 01743efc (L21–29 clock phase and dilution; no moving-mirror experiment), SPIRAL_INTERACTIONS 8fe46437 (no photon recoil; PSI18 distinct conversion lane). No Cathedral operator, no redoing gauge saddle. Full older conversation archive and unrelated Cathedral ledgers not freshly recovered.

Physical hypothesis: independently moving material boundaries and causal return propagation can produce multiplicative flight times with reciprocal, energy-conserving dynamics and a separate spectroscopic observable, without prescribing a scale ladder, primes, zeta or special spiral angles. Test exact relativistic single-photon elastic recoil from a finite mass M ideal reflecting mirror on a line, and an immobile left wall at x=0 (infinite-inertia limit, no work, momentum supplied by support). Photon is a geometrical-optics ray with positive energy; idealized perfectly reflecting point scatterer, no photon creation, losses, finite bandwidth, quantum mirror wavepacket or external pump. Between collisions mirror moves inertially and light travels at c. At nth right impact let L_n>0 be mirror distance, a_n=exp(eta_n)>=1 its pre-impact rapidity exponential, e_n=E_n/(Mc²)>0 incoming photon energy, K=cosh(eta_n)+e_n total energy /Mc². Left-wall reflection changes photon momentum but not energy. In c=L_0=M=1 units, time unit L_0/c; all recurrences below dimensionless.

Exact energy–momentum conservation at the right impact in light-cone components gives
 a_{n+1}=a_n+2 e_n,
 e_{n+1}=e_n/(a_n a_{n+1}).
The second equation follows from 1/a_n=1/a_{n+1}+2 e_{n+1}. Post-impact velocity v/c=(a_{n+1}²-1)/(a_{n+1}²+1). The right-to-left-to-right causal flight solves c Delta t_n=L_n+L_{n+1}, L_{n+1}=L_n+v Delta t_n. Hence
 L_{n+1}=a_{n+1}² L_n, Delta t_n=2 L_n/(c-v),
 J=e_n L_n/a_n=e_{n+1} L_{n+1}/a_{n+1} exactly.
J has dimensions length when L is physical. This is a kinematic collision invariant, not general adiabatic wave action. It combines separate geometric and frequency measurements; not an imposed logarithmic spectrum. K is globally conserved (fixed wall does no work), while total momentum of photon+right mirror alone is not conserved at the left wall.

Eliminate e: a_{n+1}=2K-1/a_n. K>1, A=K+sqrt(K²-1)>1, and 1<=a_0<A. Möbius iteration satisfies (a_{n+1}-A)/(a_{n+1}-1/A)=A^-2 (a_n-A)/(a_n-1/A). Thus a_n increases monotonically to A and e_n->0. Consecutive log-length spacings and log-flight-time spacings tend to q=2 log A=2 arcosh K, continuously tunable by the *initial physical energy*. This generates a logarithmic temporal comb, not a logarithmic eigenenergy spectrum or prime distribution. Exponential growth of arrival times coexists with geometrically declining photon energy. No unique q, no unique exponent 1/2.

Independent observation: return photon from nth moving impact reaches fixed wall at T_n=t_n+L_n/c, with energy E_{n+1}. T_{n+1}-T_n=2L_{n+1}/c. From asymptotic geometric ratios and convergence of a_n, T_n/L_n -> 2A²/[c(A²-1)] (finite choice of time origin irrelevant). Therefore
 lim E_{n+1} T_n = 2 A Mc J/(A²-1) = Mc J/sinh(eta_infinity).
A calibrated weak non-invasive classical ray frequency readout (E=hbar omega in single-photon kinematics) and independently measured arrival times can test this inverse-time chirp; the constant has units action. A perfect destructive photon detector could not repeatedly observe the same photon; repeated identically prepared trials or a validated weak/ensemble measurement would be necessary. No direct phase-coherent optical field calculation: log-event phase concentration below is a timing statistic, not optical interference or an eigenfrequency measurement. Long times and extreme redshift may invalidate geometric optics/finite reflectivity. For the stationary limit e_0=0 there is no physical photon to test; the model uses e_0>0. Recoil-free externally prescribed constant speed gives the same geometric comb and energy-length invariant, confirming ordinary Doppler/ballistic geometry as the generic mechanism. Externally prescribed sublinear power law and random speed controls require external work/impulses; only timing comparisons are intended, not equivalent conservation assumptions.

Executed JavaScript V8 numerical and independent BigInt rational certificate: 16 finite-recoil configurations, 192 collisions each; 9 rational configurations, 16 impacts each; 64 random controls of 192 impacts; 3 power-law controls of 192 impacts, independently solve the causal arrival equation by bisection. A first 128-impact run failed the stringent late log-spacing convergence assertion for a slow approach; increased the horizon to 192 rather than weakening the tolerance. All final assertions passed. Exact rational tests independently check total energy, impact momentum, J, causal flight and Möbius recurrence. Controls also include constant prescribed speed and stationary mirror. The log-phase statistic is concentration at the asymptotic log interval independently calculated from K, not a fit to data; random controls match the expected log interval but vary local spacing. Power-law control can have high phase concentration when its last 32 log locations occupy a short interval, so do not use that statistic alone as evidence of a comb; compare actual spacings.

Full executed receipt (dimensionless):
~~~json
{
  "rows": [
    {
      "beta": 0,
      "e0": 0.005,
      "K": 1.005,
      "q": 0.1999167602773922,
      "lateLogSpacing": 0.19991676027739302,
      "firstLogSpacing": 0.019900661706336174,
      "lateCoherence": 1.0000000000000002,
      "pred": 0.04993761694389285,
      "measured": 0.0499376169438928,
      "eFinal": 4.286937756562862e-19
    },
    {
      "beta": 0,
      "e0": 0.05,
      "K": 1.05,
      "q": 0.629849513207696,
      "lateLogSpacing": 0.6298495132076964,
      "firstLogSpacing": 0.19062035960864987,
      "lateCoherence": 1,
      "pred": 0.15617376188860602,
      "measured": 0.15617376188860693,
      "eFinal": 6.195004156077855e-54
    },
    {
      "beta": 0,
      "e0": 0.25,
      "K": 1.25,
      "q": 1.3862943611198906,
      "lateLogSpacing": 1.3862943611198906,
      "firstLogSpacing": 0.8109302162163288,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.3333333333333333,
      "measured": 0.3333333333333301,
      "eFinal": 2.855184566980216e-116
    },
    {
      "beta": 0,
      "e0": 1,
      "K": 2,
      "q": 2.633915793849633,
      "lateLogSpacing": 2.6339157938496323,
      "firstLogSpacing": 2.1972245773362196,
      "lateCoherence": 0.9999999999999998,
      "pred": 0.5773502691896257,
      "measured": 0.5773502691896254,
      "eFinal": 1.4134908372180632e-219
    },
    {
      "beta": 0.1,
      "e0": 0.005,
      "K": 1.010037815259212,
      "q": 0.28314048964274013,
      "lateLogSpacing": 0.28314048964273975,
      "firstLogSpacing": 0.2186800480141312,
      "lateCoherence": 1.0000000000000002,
      "pred": 0.031840010571831896,
      "measured": 0.03184001057183205,
      "eFinal": 1.6862623941833254e-26
    },
    {
      "beta": 0.1,
      "e0": 0.05,
      "K": 1.0550378152592121,
      "q": 0.6605466597373729,
      "lateLogSpacing": 0.6605466597373713,
      "firstLogSpacing": 0.37385784775927916,
      "lateCoherence": 0.9999999999999998,
      "pred": 0.13447898250564672,
      "measured": 0.13447898250564724,
      "eFinal": 1.0006111859584106e-56
    },
    {
      "beta": 0.1,
      "e0": 0.25,
      "K": 1.255037815259212,
      "q": 1.3996540681105036,
      "lateLogSpacing": 1.3996540681105052,
      "firstLogSpacing": 0.9469222862811336,
      "lateCoherence": 0.9999999999999996,
      "pred": 0.298184947684493,
      "measured": 0.2981849476844943,
      "eFinal": 1.662805299165975e-117
    },
    {
      "beta": 0.1,
      "e0": 1,
      "K": 2.005037815259212,
      "q": 2.6397232177665315,
      "lateLogSpacing": 2.639723217766531,
      "firstLogSpacing": 2.2663762549615387,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.5204856256656557,
      "measured": 0.5204856256656526,
      "eFinal": 3.921754692198772e-220
    },
    {
      "beta": 0.35,
      "e0": 0.005,
      "K": 1.0725210253672475,
      "q": 0.757158064500225,
      "lateLogSpacing": 0.7571580645002255,
      "firstLogSpacing": 0.7447173553013893,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.008949079329288154,
      "measured": 0.0089490793292881,
      "eFinal": 3.798396906966734e-66
    },
    {
      "beta": 0.35,
      "e0": 0.05,
      "K": 1.1175210253672476,
      "q": 0.9603694380167433,
      "lateLogSpacing": 0.9603694380167442,
      "firstLogSpacing": 0.8650621738215771,
      "lateCoherence": 1,
      "pred": 0.06954856070736022,
      "measured": 0.06954856070736043,
      "eFinal": 5.456603434967818e-82
    },
    {
      "beta": 0.35,
      "e0": 0.25,
      "K": 1.3175210253672476,
      "q": 1.5543743742635,
      "lateLogSpacing": 1.5543743742634992,
      "firstLogSpacing": 1.3265646487504985,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.20222354395846143,
      "measured": 0.20222354395845873,
      "eFinal": 1.2400621980946768e-130
    },
    {
      "beta": 0.35,
      "e0": 1,
      "K": 2.0675210253672476,
      "q": 2.7101844704328553,
      "lateLogSpacing": 2.7101844704328566,
      "firstLogSpacing": 2.4716134026148757,
      "lateCoherence": 1.0000000000000002,
      "pred": 0.38344916932622364,
      "measured": 0.3834491693262239,
      "eFinal": 3.579315980240409e-226
    },
    {
      "beta": 0.65,
      "e0": 0.005,
      "K": 1.320903389919538,
      "q": 1.5622365385089716,
      "lateLogSpacing": 1.5622365385089707,
      "firstLogSpacing": 1.559787588925812,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.0026683719736662853,
      "measured": 0.0026683719736662584,
      "eFinal": 2.7319162967004234e-133
    },
    {
      "beta": 0.65,
      "e0": 0.05,
      "K": 1.365903389919538,
      "q": 1.6626236409598243,
      "lateLogSpacing": 1.6626236409598254,
      "firstLogSpacing": 1.6406523982184105,
      "lateCoherence": 1,
      "pred": 0.024750292432252203,
      "measured": 0.02475029243225184,
      "eFinal": 1.2530778471874885e-140
    },
    {
      "beta": 0.65,
      "e0": 0.25,
      "K": 1.565903389919538,
      "q": 2.0383553147407576,
      "lateLogSpacing": 2.0383553147407585,
      "firstLogSpacing": 1.9650860124204006,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.09555221540319511,
      "measured": 0.09555221540319613,
      "eFinal": 3.7430131578102507e-171
    },
    {
      "beta": 0.65,
      "e0": 1,
      "K": 2.315903389919538,
      "q": 2.965380957936741,
      "lateLogSpacing": 2.96538095793674,
      "firstLogSpacing": 2.8564269919393266,
      "lateCoherence": 0.9999999999999999,
      "pred": 0.22048503243455003,
      "measured": 0.2204850324345516,
      "eFinal": 1.2309842325375442e-247
    }
  ],
  "control": [
    {
      "type": "constant prescribed speed",
      "q": 1.5543743742635,
      "energyLength": 1.0000000000000109,
      "coherence": 1
    },
    {
      "type": "stationary",
      "q": 0,
      "energyLength": 1
    },
    {
      "type": "random externally changed speed",
      "q": 1.5543743742635,
      "mean": 1.5613237118989107,
      "meanSpread": 0.5343957117838363,
      "meanCoherence": 0.13819381429573277,
      "maxCoherence": 0.29137022827825926
    },
    {
      "type": "power-law prescribed length",
      "alpha": 0.25,
      "first": 0.30247952133162836,
      "lateMean": 0.001806434521600045,
      "lateSD": 0.000045133201175051305,
      "coherenceAtMatchedQ": 0.9975262123613032,
      "energyLength": 0.7259457925001128
    },
    {
      "type": "power-law prescribed length",
      "alpha": 0.5,
      "first": 0.6931471805599453,
      "lateMean": 0.005408778520691014,
      "lateSD": 0.00013487426932570635,
      "coherenceAtMatchedQ": 0.9779571836638986,
      "energyLength": 0.5012987012987024
    },
    {
      "type": "power-law prescribed length",
      "alpha": 0.75,
      "first": 1.3025250439959515,
      "lateMean": 0.016117831374167703,
      "lateSD": 0.00039924045479298515,
      "coherenceAtMatchedQ": 0.8144002943092636,
      "energyLength": 0.2873212232618541
    }
  ],
  "maxE": 2.2148670038557384e-16,
  "maxP": 1.9175636245581546e-16,
  "maxJ": 1.432187701766452e-14,
  "maxFlight": 1.3322676295501878e-15,
  "maxLimit": 1.4765966227514582e-14,
  "exact": 144,
  "physicalCollisions": 3072,
  "randomControls": 12288,
  "powerCollisions": 576
}
~~~

Reproduction (executed in V8; Node-compatible, no CI or Lean claim):
~~~javascript
function experiment(){
 const abs=Math.abs, log=Math.log, max=Math.max,N=192;
 function ok(x,msg){if(!x)throw Error(msg)}
 const avg=x=>x.reduce((a,b)=>a+b,0)/x.length;
 const sd=x=>Math.sqrt(avg(x.map(y=>(y-avg(x))**2)));
 function coherence(logL,q){let x=0,y=0;for(const l of logL){const t=2*Math.PI*l/q;x+=Math.cos(t);y+=Math.sin(t)}return Math.hypot(x,y)/logL.length}
 let maxE=0,maxP=0,maxJ=0,maxFlight=0,maxLimit=0;
 const rows=[];
 for(const beta of [0,.1,.35,.65])for(const e0 of [.005,.05,.25,1]){
  let a=Math.sqrt((1+beta)/(1-beta)),e=e0,L=1,t=0;
  const K=(a+1/a)/2+e, A=K+Math.sqrt(K*K-1),J=e*L/a;
  const ls=[0],ratios=[],products=[];
  for(let n=0;n<N;n++){
   const b=a+2*e, f=e/(a*b), v=(b*b-1)/(b*b+1);
   const En=(a+1/a)/2+e,Eo=(b+1/b)/2+f;
   const Pn=(a-1/a)/2+e,Po=(b-1/b)/2-f;
   maxE=max(maxE,abs(En-Eo)/K);maxP=max(maxP,abs(Pn-Po)/K);
   const dt=2*L/(1-v), Ln=L*b*b;
   maxFlight=max(maxFlight,abs((L+v*dt)/Ln-1),abs((L+Ln)/dt-1));
   const tw=t+L; products.push(f*tw);ratios.push(log(Ln/L));ls.push(log(Ln));
   maxJ=max(maxJ,abs(f*Ln/b/J-1));
   t+=dt;L=Ln;e=f;a=b;
  }
  const q=2*log(A), pred=2*A*J/(A*A-1), tail=products.slice(-16), rel=abs(tail.at(-1)/pred-1);
  maxLimit=max(maxLimit,rel);ok(rel<1e-9,"chirp limit");ok(abs(avg(ratios.slice(-16))/q-1)<1e-10,"spacing limit");
  rows.push({beta,e0,K,q,lateLogSpacing:avg(ratios.slice(-16)),firstLogSpacing:ratios[0],lateCoherence:coherence(ls.slice(-32),q),pred,measured:tail.at(-1),eFinal:e});
 }
 ok(maxE<1e-12&&maxP<1e-12&&maxJ<1e-12&&maxFlight<1e-12,"invariants");
 let seed=20261202;const rng=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const q=rows.find(r=>r.beta===.35&&r.e0===.25).q, control=[];
 let L=1,e=1;for(let i=0;i<N;i++){L*=Math.exp(q);e*=Math.exp(-q)}
 control.push({type:"constant prescribed speed",q,energyLength:e*L,coherence:1});
 control.push({type:"stationary",q:0,energyLength:1});
 const rs=[];
 for(let k=0;k<64;k++){let l=0;const ls=[0],qs=[];for(let n=0;n<N;n++){const d=q*(1+.6*(2*rng()-1));l+=d;qs.push(d);ls.push(l)}rs.push({coh:coherence(ls.slice(-32),q),spread:sd(qs),mean:avg(qs)})}
 control.push({type:"random externally changed speed",q,mean:avg(rs.map(r=>r.mean)),meanSpread:avg(rs.map(r=>r.spread)),meanCoherence:avg(rs.map(r=>r.coh)),maxCoherence:max(...rs.map(r=>r.coh))});
 for(const alpha of [.25,.5,.75]){let t=0,L=1,e=1;const qs=[],ls=[0];const x=t=>(1+t)**alpha;
  for(let n=0;n<N;n++){const v=alpha*(1+t)**(alpha-1);e*=(1-v)/(1+v);
   let lo=t,hi=t+4*L/(1-v);
   while(hi-t-L-x(hi)<0)hi=t+2*(hi-t);
   for(let k=0;k<64;k++){const m=(lo+hi)/2;if(m-t-L-x(m)>0)hi=m;else lo=m}
   const tn=(lo+hi)/2,Ln=x(tn);
   ok(abs((tn-t-L-Ln)/(L+Ln))<1e-10,"prescribed flight");
   qs.push(log(Ln/L));ls.push(log(Ln));t=tn;L=Ln;
  }
  control.push({type:"power-law prescribed length",alpha,first:qs[0],lateMean:avg(qs.slice(-16)),lateSD:sd(qs.slice(-16)),coherenceAtMatchedQ:coherence(ls.slice(-32),q),energyLength:e*L});
 }
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c}return a}
 function R(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),inv=a=>R(a[1],a[0]),div=(a,b)=>mul(a,inv(b)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],two=R(2n),one=R(1n),half=R(1n,2n);
 const energy=a=>mul(half,add(a,inv(a))),momentum=a=>mul(half,sub(a,inv(a)));
 let exact=0;
 for(const a0 of [one,R(3n,2n),two])for(const e0 of [R(1n,8n),R(2n,3n),one]){
  let a=a0,e=e0,L=one;const K=add(energy(a),e),J=div(e,a);
  for(let n=0;n<16;n++){
   const b=add(a,mul(two,e)),f=div(e,mul(a,b)),Ln=mul(L,mul(b,b));
   const v=div(sub(mul(b,b),one),add(mul(b,b),one)),dt=div(mul(two,L),sub(one,v));
   ok(eq(add(energy(b),f),K),"exact energy");
   ok(eq(add(momentum(a),e),sub(momentum(b),f)),"exact momentum");
   ok(eq(div(mul(f,Ln),b),J),"exact invariant");
   ok(eq(add(L,mul(v,dt)),Ln)&&eq(add(L,Ln),dt),"exact causal flight");
   ok(eq(b,sub(mul(two,K),inv(a))),"exact mobius");
   a=b;e=f;L=Ln;exact++;
  }
 }
 return {rows,control,maxE,maxP,maxJ,maxFlight,maxLimit,exact,physicalCollisions:16*N,randomControls:64*N,powerCollisions:3*N};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite recoil and causal return invariants, numerical certificate executed. The hypothesis of multiplicative causal scaling succeeds in this model, but the continuous energy dependence and constant-speed control identify ordinary ballistic/Doppler physics rather than an arithmetic-specific law. P1 OPEN. Retire this mechanism as a direct arithmetic spectrum generator; no further velocity sweeps. Do not interpret the timing comb as zeta modes. Next distinct direction: physically independent spectral mode selection on a scale-invariant open system with a local flux observable, require a discriminating arithmetic signature rather than logarithmic timing alone; coordinate with log-time and scattering lanes. No schedule changes, no routine notification; independent manager audit requested.


## C27 — 2026-12-02 UTC — physical future-cone wave, logarithmic clock and threshold cancellation

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD P-M20 blob 4111064a (assigns positive-energy local scale-invariant system with calibrated flux), CERTIFICATION f9af46a2 through C26, LOG_TIME 01743efc and CONE_ENERGY 66f5f61a searched for Milne/conformal-wave overlap; none found. C26 recoil model retained and not repeated. Earlier full conversations and unrelated Cathedral ledgers not exhaustively recovered. This is independent RH-as-physics, no Cathedral operator or zeta inputs.

Physical hypothesis: the curvature of actual future light-cone slices and logarithmic proper time might dynamically impose a positive critical frequency and select discrete dilation modes. Test the independently specified free scalar wave in flat spacetime, rather than an arithmetic quotient or an imposed oscillator spectrum. This is a stringent negative control for inferring physical thresholds from spatial curvature alone.

Exact derivation (units c=1; use ct in length units, tau0 arbitrary length): inside future cone set t=tau cosh chi, r=tau sinh chi, eta=ln(tau/tau0). Metric -d tau²+tau²(d chi²+sinh² chi dOmega_(d-1)²). Flat massless scalar action gives phi_etaeta+(d-1)phi_eta-Delta_Hd phi=0. Let a=(d-1)/2, v=tau^a phi (constant dimensional prefactor harmless); then v_etaeta+(-Delta_Hd-a²)v=0. On full H^d the continuous Laplacian bottom is a², not a positive threshold of this physical time evolution: it cancels against the term generated by the expanding metric. For d=3 the cancellation is exactly 1, not a zeta constraint. In d=2 the formal cancellation is 1/4, but numerical radial checks here use d=3,5,7 only. For angular harmonic l, w=(sinh chi)^a v obeys
w_etaeta-w_chichi+h(h+1)csch²(chi)w=0, h=l+(d-3)/2.
For odd d>=3, h is a nonnegative integer. Regularity selects w=O(chi^(h+1)) at the origin, no external flux through chi=0. The reduced conserved dilation energy is 1/2 integral (|w_eta|²+|w_chi|²+V|w|²)dchi and local outward flux -Re(conj(w_eta) w_chi); this energy is positive in these sectors. It is not ordinary inertial energy. Eta translation is dilation rather than Minkowski time translation. In d=3, w=r phi exactly. The local wave speed in chi/eta is one, and original null characteristics have speed c. No physical background curvature or prescribed arithmetic structure was introduced: hyperbolic slices are simply a coordinate description of flat spacetime.

The half-line regular radial operator H_h=-d²/dchi²+h(h+1)csch² chi has nonnegative quadratic form, and essential continuum [0,infinity) by arbitrarily far supported plane-wave Weyl sequences. No negative eigenvalues, zero L² eigenvector (energy identity), or positive L² eigenvector (short-range scattering asymptotics). Thus no isolated positive threshold or discrete spectral ladder. For k>0 use H_h A_h=A_h H_(h-1), A_h=d/dchi-h coth chi (direct differentiation). A_h maps regular solutions to regular solutions at origin (leading order cancels). Starting w_0=sin(k chi), at infinity A_h multiplies outgoing e^(ik chi) by ik-h, incoming by -ik-h. Hence the exact reflected complex amplitude ratio is
S_h(k)=-prod_(j=1)^h (j-ik)/(j+ik).
This finite product is angular momentum scattering, not a prime product. It has unit modulus and continuous unwrapped phase derivative -2 sum j/(j²+k²). A negative derivative is a relative reflection time advance against the reference wall, not superluminal propagation. Compare h=1,2,4, including the fact that different (d,l) pairs with the same h have identical reduced scattering. Probe frequencies are dimensionless log-time frequencies; their instantaneous local physical frequency for a comoving observer scales as k/tau (restore c if tau expressed as length). There is no invariant inertial-frequency ladder.

Controls: replace the positive radial potential by h(h+1)/(chi²(1+chi²)^.6) (power tail, same leading singularity), or multiply native potential by 1+chi² exp(-chi) sum_(j=1)^4 b_j sin(j chi), b_j uniform in [-.12,.12], seed 20261202. All have positive kinetic and potential energy, identical local characteristic speed and regular origin exponent, and tails vanish. These are engineered effective radial media, not coordinate changes of flat spacetime. Both retain unit reflection and continuum down to zero while changing phase. Random sample is a finite sensitivity control, not a statistical universality claim. The short-range scattering and essential-spectrum conclusions also apply to those controls. No primes, RH, golden angles or log ladder used in equations or calibration.

Independent physical flux: in d=3 a real spherical pulse w=F(t-r), F supported on 1<u<2, gives phi=F(u)/r for t>2. At fixed inertial t, E/(4pi)=integral F'^2 du, since extra gradient terms integrate to boundary term [F²/r] with zero endpoints. Integrated physical outward energy flux through any fixed sphere R>0 over its outgoing pulse is integral F'(F'+F/R)du=E/(4pi). In cone coordinates u=tau0 exp(eta-chi), tau0=1 in chosen units; reduced outgoing flux integrated in eta is J=integral u F'^2 du, independent of chi. Thus the log-time conserved pulse energy differs from inertial energy by a retarded-time weight, not a universal critical energy. A shift of the compact pulse in retarded time preserves E but changes J. Neither flux entails a gap.

Executed locally: OPENBLAS_NUM_THREADS=1 python /tmp/c27.py (exit 0). 276 regular-solution integrations (including refinements); 1,377,096 RHS evaluations. 60 native integrations including 30 refinements, maximum complex reflection error 3.6724291447524e-9 and refinement difference 3.6300144546604e-9. 18 power-law tests and six refinements: median/max absolute phase change from native .31899991996529087/1.5788968865105386 rad; refinement max .003508816559286429 (slow tail finite-radius truncation; not precision continuum scattering). 144 random tests and 48 refinements: median/max .009968893882418485/.17930225301929345 rad, max refinement 9.768113043327494e-10. Flux reflection ratio error 0 in displayed arithmetic because real ODE gives conjugate incoming/outgoing coefficients; not an independent dynamical flux certificate. The independent pulse quadratures yielded E/(4pi)=.0012987012987012991, J=.0019480519480519485, maximum relative errors 2.220446049250313e-16 and 1.7763568394002505e-15 across five inertial times/radii and five rapidities. Numerical k=.13 native phase for h=0,1,2,4: 3.1415926535002745, 2.883042645438979, 2.753225266057016, 2.6016356561964074 rad. No quantum vacuum, backreaction, finite laboratory device, or nonlinear dynamics claimed. Classical geometric cancellation is established physics, not novel fundamental law. For background context see https://arxiv.org/abs/2107.04376 (Milne hyperbolic vacuum limit; quantum state question distinct) and https://en.wikipedia.org/wiki/Milne_model (flat spacetime foliation).

Reproduction (executed Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from math import pi
rng=np.random.default_rng(20261202)
ks=np.array([.13,.3,.7,1.3,2.7,5.])
seeds=rng.uniform(-.12,.12,(8,4))
def V(x,h,mode,coeff=None):
    if mode=='hyperbolic': return h*(h+1)/np.sinh(x)**2
    if mode=='power': return h*(h+1)/(x*x*(1+x*x)**.6)
    if mode=='random':
        bump=x*x*np.exp(-x)*sum(c*np.sin((j+1)*x) for j,c in enumerate(coeff))
        return h*(h+1)/np.sinh(x)**2*(1+bump)
    raise ValueError(mode)
def phase(h,k,mode,coeff=None,rtol=2e-10,x0=1e-4,R=24):
    # q=w/x^(h+1) regularized near origin, no arbitrary tiny normalization
    def qrhs(x,y):return [y[1],-2*(h+1)*y[1]/x-(k*k-(V(x,h,mode,coeff)-h*(h+1)/x**2))*y[0]]
    a=solve_ivp(qrhs,(x0,1),[1,0],rtol=rtol,atol=rtol*.03,method='DOP853');assert a.success
    w,d=a.y[:,-1];d+=(h+1)*w
    sc=np.hypot(w,d);w/=sc;d/=sc
    def rhs(x,y):return [y[1],(V(x,h,mode,coeff)-k*k)*y[0]]
    b=solve_ivp(rhs,(1,R),[w,d],rtol=rtol,atol=rtol*.03,method='DOP853');assert b.success
    w,d=b.y[:,-1];out=.5*(w+d/(1j*k))*np.exp(-1j*k*R);inc=.5*(w-d/(1j*k))*np.exp(1j*k*R)
    return out/inc,abs(abs(out)**2/abs(inc)**2-1),a.nfev+b.nfev
def exact(h,k):return -np.prod([(j-1j*k)/(j+1j*k) for j in range(1,h+1)])
maxerr=0;maxflux=0;maxref=0;calls=0;rows=[];nfev=0
for h in range(5):
    for k in ks:
        a,f,n=phase(h,k,'hyperbolic');b,g,m=phase(h,k,'hyperbolic',rtol=2e-12,x0=5e-5,R=28);calls+=2;nfev+=n+m
        maxerr=max(maxerr,abs(a-exact(h,k)),abs(b-exact(h,k)));maxref=max(maxref,abs(a-b));maxflux=max(maxflux,f,g)
        rows.append((h,float(k),float(np.angle(a)),float(abs(a-exact(h,k)))))
print('hyperbolic',calls,maxerr,maxref,maxflux,'nfev',nfev)
assert maxerr<5e-7 and maxref<5e-7 and maxflux<1e-12
for mode,coeffs in [('power',[None]),('random',seeds)]:
    shifts=[];rs=[];cm=0;cf=0
    for c in coeffs:
        for h in [1,2,4]:
            for k in ks:
                a,f,n=phase(h,k,mode,c,R=80 if mode=='power' else 24);calls+=1;nfev+=n;cf=max(cf,f)
                shifts.append(abs(np.angle(a/exact(h,k))))
                if k in [.13,1.3]:
                    b,g,m=phase(h,k,mode,c,rtol=2e-12,x0=5e-5,R=160 if mode=='power' else 28);calls+=1;nfev+=m;cf=max(cf,g);rs.append(abs(a-b))
    print(mode,'n',len(shifts),'phase shift median/max',np.median(shifts),max(shifts),'refine max',max(rs),'flux',cf)
    assert cf<1e-12 and max(rs)<(.02 if mode=='power' else 5e-7)
def F(u):return (u-1)**3*(2-u)**3 if 1<u<2 else 0.
def D(u):return 3*(u-1)**2*(2-u)**2*(3-2*u) if 1<u<2 else 0.
E=quad(lambda u:D(u)**2,1,2,epsabs=1e-13)[0]
J=quad(lambda u:u*D(u)**2,1,2,epsabs=1e-13)[0]
eerr=0;jerr=0
for t in [3,5,10,100,1000]:
    e=quad(lambda u:.5*(D(u)**2+(D(u)+F(u)/(t-u))**2),1,2,epsabs=1e-13)[0]
    R=t-2;flux=quad(lambda u:D(u)*(D(u)+F(u)/R),1,2,epsabs=1e-13)[0]
    eerr=max(eerr,abs(e/E-1),abs(flux/E-1))
for chi in [.5,1,2,4,8]:
    j=quad(lambda eta:(np.exp(eta-chi)*D(np.exp(eta-chi)))**2,chi,chi+np.log(2),epsabs=1e-13)[0]
    jerr=max(jerr,abs(j/J-1))
assert eerr<1e-10 and jerr<1e-10
print('pulse E/4pi',E,'dilation energy',J,'max errs',eerr,jerr,'calls',calls,'nfev',nfev)
print('phase sample',rows[0],rows[6],rows[12],rows[24])
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the cone-wave threshold cancellation, angular reflection identity and pulse-flux calibration. P1 OPEN. Exact negative control: spatial hyperbolic threshold and logarithmic clock can coexist with gapless physical dilation dynamics on an actual future light cone. This invalidates their identification without deriving the time action; does not rule out interacting matter, quotients, or other physical candidates. No arithmetic-specific law established. Retire free flat future-cone scalar as a direct arithmetic-spectrum generator. Next distinct experiment: derive physically constrained interaction term that survives cone rescaling (e.g. positive quartic in 3+1), test new nonlinear spectral selection rather than another free angular sweep; coordinate with LOG_TIME long-range nonlinear phase lane before selecting model. No routine user notification, no schedule changes. Independent audit requested. Previous evidence preserved.


## C28 — 2026-12-02 UTC — charged conformal cone wave: nonlinear gap bound and moving-wall energy audit

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD 753a93f9 (P-M21 assigns positive quartic cone action to exact certification), CERTIFICATION b7b4db22 through C27, LOG_TIME ec462d86. Log-time lane studies massive 1+1 radiation polarization precession, not the massless 3+1 constrained charge ground-state problem below. No further free cone or two-plaquette sweep. Other unrelated Cathedral records not checked. Background context, not a novelty assertion: https://arxiv.org/abs/2306.04162 and https://arxiv.org/abs/1809.08284 concern defocusing conformal/cubic wave physics.

Physical hypothesis: a positive local scale-invariant interaction plus a conserved internal angular momentum/charge could restore a finite minimum logarithmic frequency after C27's free cone threshold cancellation. Test with a spherical expanding reflecting cavity, not an imposed arithmetic clock, and audit actual inertial energy separately. Natural units c=hbar=1, physical field Phi has inverse-length dimension, lambda>=0 dimensionless. Minkowski equation Phi_tt-Laplacian Phi+lambda |Phi|² Phi=0 from two real components with kinetic density |dPhi|²/2 and potential lambda|Phi|⁴/4. Set t=tau cosh chi, r=tau sinh chi, eta=log(tau/tau0), w=r Phi. The radial equation is exactly w_etaeta-w_chichi+lambda g(chi)|w|² w=0 with g=csch² chi. It follows either by direct null-coordinate differentiation or reduction of the radial action. No -1 or +1/4 threshold remains. Regular origin and Dirichlet mirror at chi=R (inertial wall speed tanh R); no flux of charge through wall. These are physical boundary conditions but the moving wall is externally supported, not an isolated matter-plus-wall Hamiltonian. All following energies and charge are per unit solid angle (divide physical integrals by 4pi).

Conformal energy E=1/2 int (|w_eta|²+|w_chi|²)+lambda/4 int g|w|⁴ and Q=int Im(conj(w) w_eta) are conserved, with respective local outward fluxes -Re(conj(w_eta) w_chi) and -Im(conj(w)w_chi). These fluxes vanish at fixed chi boundaries. E is dimensionless dilation energy, not ordinary energy. At fixed Q>0, minimizing over momenta gives w_eta=i Q w/M, M=int |w|², by Cauchy-Schwarz. Phase gradients can only increase energy, so minimize over real f in H^1_0(0,R), f>=0:
F[f]=Q²/(2M)+K/2+lambda P/4, K=int f'^2, P=int g f⁴.
Finite R minimizer exists by direct method: bounded H1 via Poincare, M bounded away from 0 by Q term, strong L², lower semicontinuity of positive P by Fatou. Hardy behavior at origin makes smooth trial finite, nonnegative f can be taken by modulus. Euler-Lagrange equation -f''+lambda g f³=omega² f, omega=Q/M; regularity on interior and ODE uniqueness give positive interior minimizer. Rotating solution w=f exp(i omega eta), frequency omega/tau measured in local proper time, not constant inertial frequency. Multiplying equation by f gives K+lambda P=omega²M and omega>=k=pi/R. Exact identity omega Q=E+lambda P/4. Since kinetic plus gradient energy >=kQ by Poincare and AM-GM, lambda P/4<=E-kQ; thus omega-k<=2(E-kQ)/Q.

Trial f0=sqrt(2Q/pi) sin(pi chi/R), M=Q/k. Consequently E-kQ<=lambda P0/4 and omega-k<=lambda P0/(2Q). Native g gives P0 <= (2Q/pi)^2 (pi/R)^4 int_0^infty chi^4 csch² chi dchi = 2 Q² pi^6/(15 R^4). The elementary integral is pi^4/30 (expand csch² into positive exponentials; no zeta spectrum in input). Hence the exact charge-ground-state bounds:
    k Q <= E <= k Q + lambda Q² pi^6/(30 R^4),
    k <= omega <= k + lambda Q pi^6/(15 R^4).
In particular any fixed lambda,Q has gapless minimum log-frequency in the R->infty sequence. There is no normalizable Q>0 zero-energy minimum on the half-line; infimum is zero, approached by broad trial states. This is a scoped obstruction to a nonzero ground-state dilation threshold, not a proof about all excited solutions or nonlinear spectra. For bounded positive multiplicative random controls g<=C csch² the same bound holds with C. For power tail g~chi^-3.2 and uniform g, positive interaction still gives no charge-ground-state gap: power case use same sin trial and dominated split estimate P0=O(R^-2.2); uniform case use f=A_R sin(pi chi/R) with A_R proportional R^-1/3, so M~R^1/3 and F=O(R^-1/3), omega<=2E/Q ->0. Uniform coefficient control is an engineered reduced medium, not native 3+1 quartic geometry.

Independent physical readout: canonical inertial energy inside moving wall, per solid angle, is E_lab(t)=C/t. With w=0 at both endpoints, integrate radial gradient by parts to remove w/r term. Substitution of rotating profile yields
C=int_0^R [.5 cosh(2 chi)(f'^2+omega² f²)+lambda g f⁴/4] dchi = sinh(2R) f'(R)^2/4.
The second equality follows differentiating sinh(2chi)/4 times (f'^2+omega²f²-lambda g f⁴/2) and using g'=-2 coth chi g. This identity is native g only. Wall condition Phi_t=-v Phi_r there, v=tanh R; outward energy flux -Re(conj(Phi_t) Phi_r) plus moving-boundary transport gives dE_lab/dt=-v(1-v²)r_wall²|Phi_r|²/2=-C/t². Thus field loses inertial energy to the expanding mirror while conserving dilation energy and charge. The apparent low log-frequency limit is not a finite laboratory energy gap closure: at fixed t the wall approaches light speed and C grows strongly with R for these profiles. State preparation and wall energy supply must be independently accounted for. The ordinary canonical scalar energy is used, not an improved stress tensor; boundary contributions matter for other conventions.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c28.py exit 0. 101 BVP solves (70 base nonlinear, 28 refinements, three linear), independent quadrature of charge, stationary identity, trial energy and wall flux; max identity relative discrepancy 4.306340173343415e-9, wall balance relative discrepancy 3.607047993625656e-11, maximum absolute omega refinement difference 2.0701146352664068e-10. R=2,4,8,16,32 and Q=1,10, lambda=1, four deterministic random coefficient sets. No time integration claimed: these are stationary BVPs with exact phase evolution, numerically measured conservation identities, not an independent stability trajectory. At Q=1 native omega at R=2/4/8/16/32: 1.70938214668, .828787968795, .400370677221, .197126153310, .098232100105. Excess omega-k at R=32: 5.73296800063e-5 (native), .000813945188378 (power), .249194638246 (uniform), random range 5.70852501028e-5 to 5.91337270276e-5. Native Q=10 excess .000493235344488, power .00649327299642, uniform .611208545698, random .000491356520865 to .000506145308771. Native last doubling slopes -3.75984 and -3.44609 for Q=1 and 10; finite-size slopes not claimed asymptotic equalities. Power slopes -2.08364,-1.88000. All trial and exact bound assertions succeeded. For comparison, Q=1 R=32 native E=.09820362129165, trial=.09820400101386. No prime, zeta or golden input. Random controls test robustness, not a population inference. No quantum anomalies, gravity, wall dynamics, laboratory data or CI claimed.

Reproduction (executed Python, complete):
~~~python
import numpy as np
from scipy.integrate import solve_bvp, simpson
from math import pi
rng=np.random.default_rng(20261202)
seeds=rng.uniform(-.15,.15,(4,4))
def run(R,Q,mode='native',b=None,lam=1.,tol=1e-8):
    def g(x):
        if mode=='flat':return np.ones_like(x)
        z=np.maximum(x,1e-100)
        if mode=='power':return 1/(z*z*(1+z*z)**.6)
        a=1/np.sinh(z)**2
        if mode=='random':a*=1+x*x*np.exp(-x)*sum(c*np.sin((j+1)*x) for j,c in enumerate(b))
        return a
    x=np.linspace(0,R,401); k=pi/R; A=np.sqrt(2*Q/(k*R))
    y=np.array([A*np.sin(k*x),A*k*np.cos(k*x),Q*(x/R-np.sin(2*k*x)/(2*pi))])
    def fun(x,y,p):
        w,d,_=y;om=p[0];return np.array([d,lam*g(x)*w**3-om**2*w,om*w*w])
    def bc(a,b,p):return np.array([a[0],b[0],a[2],b[2]-Q])
    sol=solve_bvp(fun,bc,x,y,p=[k],tol=tol,max_nodes=30000);assert sol.success,sol.message
    x=np.linspace(0,R,16001);w,d,_=sol.sol(x);om=sol.p[0]; P=simpson(g(x)*w**4,x=x); M=simpson(w*w,x=x); K=simpson(d*d,x=x)
    E=.5*(om**2*M+K)+lam*P/4
    P0=simpson(g(x)*(A*np.sin(k*x))**4,x=x);trial=k*Q+lam*P0/4
    err=max(abs(om*M/Q-1),abs((K+lam*P)/(om*om*M)-1)); assert err<2e-7 and E<=trial+1e-8*Q and om>=k-1e-9 and om-k<=2*(trial-k*Q)/Q+1e-8
    if mode in ('native','random'):
        bound=(1 if mode=='native' else 1+4*.15*4/np.exp(2))*lam*Q*pi**6/(15*R**4)
        assert om-k<=bound+1e-9
    wallerr=0.
    if mode=='native':
        C=simpson(.5*np.cosh(2*x)*(d*d+om**2*w*w)+lam*g(x)*w**4/4,x=x)
        wall=np.sinh(2*R)*d[-1]**2/4
        wallerr=abs(C/wall-1);assert wallerr<2e-7
    return om,E,trial,err,wallerr,len(sol.x)
if __name__=='__main__':
    count=0;errs=[];walls=[];refs=[]
    for mode,bs in [('native',[None]),('power',[None]),('flat',[None]),('random',seeds)]:
        for b in bs:
            for Q in [1.,10.]:
                shifts=[]
                for R in [2.,4.,8.,16.,32.]:
                    a=run(R,Q,mode,b);count+=1;errs.append(a[3]);walls.append(a[4]);shifts.append(a[0]-pi/R)
                    if R in [4.,32.]:
                        c=run(R,Q,mode,b,tol=1e-10);count+=1;refs.append(abs(c[0]-a[0]));errs.append(c[3]);walls.append(c[4])
                    if mode=='native':print('native',R,Q,'omega',a[0],'E',a[1],'trial',a[2], 'shift*R^4',shifts[-1]*R**4,'wall err',a[4],flush=True)
                print(mode,Q,'shifts',shifts,'tail slope',np.log(shifts[-1]/shifts[-2])/np.log(2),flush=True)
    for R in [2.,8.,32.]:
        a=run(R,1.,lam=0.);count+=1;assert abs(a[0]-pi/R)<1e-10
    print('counts',count,'identity max',max(errs),'wall max',max(walls),'refine max',max(refs))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for native radial conformal charge-ground-state gap obstruction and canonical inertial wall energy balance. No universal arithmetic law or RH proof. P1 OPEN. This rules out a specific natural mechanism for retaining a nonzero minimum dilation frequency: the charge can delocalize, and the native quartic density decreases rapidly in rapidity. Ordinary energy is not constant in the moving cavity. No routine notification. Retire this direct charge-ground-state route rather than sweep lambda or random coefficients. Next distinct question: seek a self-consistent scale-generating *material* mechanism with no imposed expanding mirror and independent energy/flux; coordinate with critical-threshold and manager lanes first. Independent audit requested; previous evidence and schedules preserved.


## C29 — 2026-12-02 UTC — autonomous relativistic circular scale actuator: local wave action and phase budget

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD 264d7018 (P-M22 assigns moving-metric field scale-actuator budget), CERTIFICATION 01053583 through C28; LOG_TIME 161a7293 (packet interference, not this model), CONE_ENERGY 66f5f61a (fixed graph rotors). C26 is the single-ray moving-mirror Doppler result; C28 has an externally driven expanding wall. This calculation differs by deriving the full coupled local field/radial Hamiltonian from one action, including material rest energy, tension and mass perturbations. Other Cathedral records not freshly checked. Background: classical 2D massless scalar conformal invariance is known (https://arxiv.org/abs/gr-qc/9303002); no literature-priority assertion.

Hypothesis: an isolated reciprocal field and material radius can create an unbounded logarithmic clock with a selected slope or critical energy, independent of arithmetic inputs. Model the circular worldsheet embedded in flat spacetime (t,R(t)cos(theta),R(t)sin(theta)). In units c=1, induced metric is -(1-v²)dt²+R²dtheta², v=Rdot, lapse l=sqrt(1-v²). Restrict to uniform radial motion, with material rest energy M+U(R), M>0 and U>=0. This is a constrained circular collective-coordinate model, not a proof that arbitrary elastic media remain circular; nonuniform stress and massive material radial modes are excluded. No external time dependence or work. For a scalar, action density integrated over theta and t is R phi_t²/(2l)-l a(theta)phi_theta²/(2R)-l R mu² phi²/2, and material Lagrangian -l(M+U). Native a=1, mu=0, U=0; a(theta) in (0,1] gives a subluminal local wave-speed control (static material property), mu>0 a proper mass control, and U=kap R^p a positive rest-energy control. Units: R and t in a fixed length unit, M and H in energy units; phi normalization absorbs field stiffness, C below has units energy times length, mu inverse length, kap energy/length^p. With orthonormal angular eigenfunctions of -d_theta(a d_theta), eigenvalues k_j², canonical field variables q_j,p_j, define C=sum(p_j²+k_j² q_j²)/2, V=mu² sum(q_j²)/2, W=M+U+C/R+RV. Legendre transform gives P_R=gamma v W and H=sqrt(P_R²+W²). This follows by first transforming field velocities, giving partial Routhian -l W, then transforming radius. H conserved; lab wave energy cannot be equated to C. With dot in inertial time, Hamilton equations: Rdot=P_R/H, Pdot_R=-(W/H) W_R, qdot_j=(W/H)p_j/R, pdot_j=-(W/H)(k_j²/R+mu²R)q_j. W_R partial at fixed q,p. No imposed clock; d eta/dt=W/(HR) is measured conformal time from proper time and radius.

Exact all-model budget: d log R/d eta=P_R/W, hence |d log R/d eta| <= sqrt((H/M)²-1). Therefore achieving a given log-radius change D in conformal interval Delta eta requires H>=M sqrt(1+(D/Delta eta)²). In ordinary lab time |Rdot|<=sqrt(1-(M/H)²), so R<=R_initial+vmax t during expansion. No finite-energy exponential expansion in inertial time. For U=kap R^p>0, radius is bounded by ((H-M)/kap)^(1/p) (even with massive waves); unbounded log-radius range is impossible at finite H for this material. For mu=0, dC/dt=0 exactly and each nonzero mode phase alpha_j=arg(q_j-i p_j/k_j) evolves by k_j eta (unwrapped, nonzero amplitude). Thus the minimum number of oscillation cycles to traverse a given radius ratio on an expanding branch is k_j log(R2/R1)/(2pi sqrt((H/M)²-1)). This is a physical prediction for separate phase and radius measurements, not an assumed spectrum.

Native tensionless case with C>0 and initial outward P_R, W=M+C/R decreases, Pdot_R>0, Rdot tends to sqrt(1-(M/H)²)>0. Direct quadrature eta(R)-eta(R0)=int_R0^R (M+C/r)/(r sqrt(H²-(M+C/r)²)) dr. Consequently eta=log(R/R0)/sqrt((H/M)²-1)+constant+O(1/R), and log-time mode slopes k_j/sqrt((H/M)²-1) are continuously tunable by independently prepared energy. Uniform angular k_j are integers, not prime log frequencies. Any static subluminal a preserves the same time rescaling at fixed H,M,C, while angular ratios change with a. For mu>0, dC/d eta=-mu² R² sum(p_j q_j), so phase and C are no longer protected (not a claim of a universal massive asymptotic). Tensionless material and exact masslessness are important assumptions. The same generic logarithmic clock appears with disorder; it is not evidence of RH or an arithmetic law.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c29.py exit 0. 24 base trajectories, 24 stricter tolerance repetitions, 29,808 RHS evaluations; energies 1.5,2,3 in M=1 units, C0=.25, R0=1, three occupied modes. Native k=1,2,3; random smooth local stiffness generated before dynamics, four coefficient draws, 128/256 angular mesh comparison. Massive mu=.12, tension kap=.02 p=1, quadratic power law kap=.02 p=2. Every trajectory checked energy, pointwise rate and integrated expansion bound; massless independent phase and C identities, quadrature for tensionless, turning-radius condition when observed. No prime/zeta input or golden angle tuning. Max relative H drift 1.6919532441761476e-10; refinement max normalized endpoint difference 7.289480045474767e-11; massless relative C drift 4.068676506818747e-9; independent quadrature max absolute eta error 1.4082135457726963e-10; massless max absolute phase discrepancy 1.2913803359992926e-10; random mesh k discrepancy 0.0003026264626099229. Numerical slope over last 2000 of 12001 samples, not an asymptotic estimator with a rigorous statistical error bar.

Native E=1.5/2/3 respectively: final R=134.0745915/156.44042247/170.53945375 at t=180; eta=4.86646804/3.12253329/1.91831002; first mode phase slopes .89772244/.57869806/.35419178 vs theoretical limits .89442719/.57735027/.35355339. Random k1 range .84992763 to .86038924; E=1.5 slopes .76299911 to .77239073, same radius and eta as native. Massive first mode phases at t=180 17.24244309/11.15495406/7.84113156 vs conformal eta 4.92766172/3.14854057/1.93415205; instantaneous phase is not equivalent to a log eigenfrequency. Tension turning radii 24.48957881 and 49.74873734 for E=1.5,2; E=3 reaches 99.82911507 at t=180 before turn. Quadratic control turns at 4.72824637/6.94258731/9.93690409. Phase-versus-log-R fit near turning points is ill-conditioned and not a meaningful spectral slope. No full nonaxisymmetric dynamics, quantum field anomaly, empirical or CI validation.

Physical test: a freely expanding ideal circular guide with independently calibrated material rest energy and field wave action, measure radius and comoving wave phase (ensemble measurements if needed) and initial total energy. Vary initial energy without fitting the phase data; test exact quadrature and slope bound. Vary elastic rest energy or wave mass to distinguish a conformal coordinate clock from material dynamics. Nonrelativistic hardware needs its own calibrated kinetic/action model; this relativistic model cannot simply be applied to any elastic ring. Constrained uniform radius, engineered a, tensionless expanding guide, field preparation and measurement backreaction are limitations.

Reproduction (executed Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigvalsh
from math import pi
M=1.; C0=.25

def kvals(N, coeff=None):
    h=2*pi/N; x=(np.arange(N)+.5)*h
    a=np.ones(N) if coeff is None else .75+sum(b*np.cos((j+1)*x+c) for j,(b,c) in enumerate(coeff))
    assert min(a)>0 and max(a)<=1+1e-12
    B=np.eye(N)-np.roll(np.eye(N),1,axis=1)
    return np.sqrt(eigvalsh(B.T@(a[:,None]*B)/h**2)[1:4])

def run(E0,k,mu=0.,kap=0.,power=1.,tol=1e-9):
    n=len(k); q0=np.sqrt(2*C0/n)/k; p0=np.zeros(n)
    def parts(R,q,p):
        C=np.sum(p*p+(k*q)**2)/2; V=mu**2*np.dot(q,q)/2
        W=M+kap*R**power+C/R+R*V
        dW=kap*power*R**(power-1)-C/R**2+V
        return W,dW,C
    W=parts(1,q0,p0)[0]; assert E0>W
    y0=np.r_[1.,np.sqrt(E0**2-W**2),q0,p0,0.]
    def rhs(t,y):
        R,P=y[:2];q=y[2:2+n];p=y[2+n:2+2*n]
        W,dW,C=parts(R,q,p);H=np.hypot(P,W);l=W/H
        return np.r_[P/H,-l*dW,l*p/R,-l*(k*k/R+mu*mu*R)*q,l/R]
    def turn(t,y):return y[1]
    turn.direction=-1;turn.terminal=True
    sol=solve_ivp(rhs,(0,180),y0,rtol=tol,atol=tol*.03,method='DOP853',events=turn,dense_output=True);assert sol.success
    t=np.linspace(0,sol.t[-1],12001);R,P=sol.sol(t)[:2];q=sol.sol(t)[2:2+n];p=sol.sol(t)[2+n:2+2*n];eta=sol.sol(t)[-1]
    W,dW,C=parts(R[0],q[:,0],p[:,0]); C=np.sum(p*p+(k[:,None]*q)**2,axis=0)/2
    V=mu**2*np.sum(q*q,axis=0)/2; W=M+kap*R**power+C/R+R*V; H=np.hypot(P,W)
    err=max(abs(H/E0-1)); bound=np.sqrt((E0/M)**2-1)
    assert err<2e-7 and max(abs(P/W))<=bound+1e-7
    assert np.max(np.log(R)-bound*eta)<1e-7
    phase=np.unwrap(np.arctan2(-p[0]/k[0],q[0])); pherr=max(abs(phase-k[0]*eta))
    ce=max(abs(C/C0-1)); qe=0.; slope=np.polyfit(np.log(R[-2000:]),phase[-2000:],1)[0]
    if mu==0:
        assert pherr<2e-6 and ce<2e-7
        if kap==0:
            qe=abs(quad(lambda r:(M+C0/r)/(r*np.sqrt(E0**2-(M+C0/r)**2)),1,R[-1],epsabs=1e-11)[0]-eta[-1]);assert qe<2e-6
        else:
            assert max(R)<=(E0/kap)**(1/power)+1e-7
            if sol.t_events[0].size:
                assert abs(M+kap*R[-1]**power+C0/R[-1]-E0)<1e-6
    if kap>0: assert max(R)<=(E0/kap)**(1/power)+1e-7
    return np.array([R[-1],eta[-1],phase[-1],slope,err,ce,qe,pherr,sol.nfev, t[-1]])
if __name__=='__main__':
    rng=np.random.default_rng(20261202); cases=[('native',np.arange(1.,4.),0,0,1),('massive',np.arange(1.,4.),.12,0,1),('tension',np.arange(1.,4.),0,.02,1),('quadratic',np.arange(1.,4.),0,.02,2)]
    mesh=[]
    for i in range(4):
        coeff=np.c_[rng.uniform(.01,.06,3),rng.uniform(0,2*pi,3)]
        k=kvals(128,coeff); kr=kvals(256,coeff); mesh.append(max(abs(k/kr-1)));cases.append(('random'+str(i),kr,0,0,1))
    refs=[];errs=[];ces=[];qes=[];phs=[];calls=0;nfev=0
    for name,k,mu,kap,powr in cases:
        for E in [1.5,2.,3.]:
            a=run(E,k,mu,kap,powr);b=run(E,k,mu,kap,powr,tol=2e-11);calls+=2;nfev+=a[8]+b[8];errs.extend([a[4],b[4]]);refs.append(max(abs(a[:3]-b[:3])/np.maximum(1,abs(b[:3]))));qes.extend([a[6],b[6]])
            if not mu: ces.extend([a[5],b[5]]);phs.extend([a[7],b[7]])
            print(name,E,'k1',k[0],'R,eta,phase,slope',b[:4],'prediction',k[0]/np.sqrt(E*E-1),'t',b[-1])
    assert max(refs)<2e-6 and max(mesh)<.002
    print('counts',calls,'nfev',nfev,'energy max',max(errs),'refine max',max(refs),'massless C max',max(ces),'quadrature max',max(qes),'phase max',max(phs),'mesh max',max(mesh))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this reduced relativistic action, finite-energy scale/phase inequality and numerical control comparisons. P1 OPEN. C26 ray timing and C29 local field yield the same qualitative tunability, now with explicit material tension and massive controls. The direct unbounded moving-radius route is retired as an arithmetic selector in these models, not all dynamical geometry. No substantial new fundamental discovery or decisive broad falsification, no routine notification. Next distinct question: seek a dimensionless scale ratio protected by a local conservation/selection rule independently of total energy or a material control, rather than another expansion sweep. Coordinate with manager/other lanes before selecting. Independent audit requested. Prior evidence preserved.


## C30 — 2026-12-02 UTC — causal positive-energy barrier: local half-decay is not a global resonance invariant

Preflight: read root AGENTS, CONTINUITY_PROTOCOL, BOARD dc0758a7 (through P-M23), CERTIFICATION 08255537 (through C29), LOG_TIME 161a7293, CONE_ENERGY 66f5f61a, PRIME_GEOMETRY 7ff5ef15, AUDIT e667c91f, SCATTERING 9a87e999, CRITICAL_THRESHOLD d07bfecc, ARITHMETIC_SPECTRUM 4a61207c, SPIRAL_INTERACTIONS 8fe46437, ZERO_EXCLUSION 86c1c546. C29 retired scale generation by freely moving radius; P-M1 addressed symplectic ray escape half weights, P-M5 inverse-square bound spectrum and PS3 open channel leakage. This run tests a distinct physical question: does a fixed local escape geometry (same barrier maximum and curvature, same exterior) fix the exact lowest outgoing half-decay? No Cathedral gate changes; unrelated Cathedral state and separate specialist notes not freshly inspected. Background literature already studies modified Poschl–Teller resonances (https://doi.org/10.1103/PhysRevD.110.064076 ; https://www.mdpi.com/2218-1997/12/1/5 ; https://arxiv.org/abs/2609.35993). No literature-priority claim.

Hypothesis: independently generated local causal propagation with a single unstable ray barrier may enforce a dimensionless half-scale wave-decay constant, without specifying arithmetic or imposing a clock. Test by changing only off-peak material stiffness while retaining local escape geometry and the identical exterior wave equation. A real scalar wave obeys u_tt-u_xx+V(x)u=0, Hamiltonian density (u_t²+u_x²+V u²)/2, flux -u_t u_x. x measured in calibrated length ell, t in ell/c, V in c²/ell² in physical coordinates. Dimensionless V=4 sech² x + epsilon f(x) with even nonnegative compact f supported in .7<|x|<2.2, C² at endpoints. No negative energy or gain: all tested |epsilon|<=.05, f<=1.48, so positive even at support endpoint; same exact peak and all Taylor coefficients in a neighborhood of zero, global peak unchanged (V outside |x|=.7 is <=4 sech²(.7)+.074<4). Outside compact perturbation potential identical. Native speed, local energy positivity, all peak derivatives, and asymptotic tails fixed. Finite pulse energy conserved on whole line; outgoing resonance is not a normalizable energy eigenstate or a conserved amplitude. For real harmonic wave, transmission plus reflection flux equals unity.

Exact unperturbed even outgoing mode: k=sqrt(4-1/4), w0=k-i/2 (time convention exp(-i w t)), s=i w0=.5+i k. psi0(x)=cosh(x)^s normalized at x=0. Direct differentiation gives psi0''/psi0=s²+(s-s²)sech² x with s-s²=4. Both tails outgoing; grows spatially for complex frequency, as expected. Imaginary part is -1/2 in calibrated time units, not an energy threshold or a zeta real part. Jost solution on right for arbitrary w is J=e^(i w x) 2F1(.5-i k,.5+i k;1-i w;(1-tanh x)/2), normalized to unit outgoing amplitude. F(w,epsilon)=J'(0)/J(0) after propagation from fixed exterior; even outgoing resonance F=0. From standard Legendre values at zero (degree nu=-.5+i k, order mu=i w), derivative F_w(w0,0)=D=k sqrt(pi) Gamma(1-s)/Gamma(1.5-s), nonzero since Gamma has no zeros and these arguments are regular. Computed Gamma value 1.85423706937623+1.62647153842734i agrees with independent real and imaginary finite differences (1.854237069249618+1.6264715383448378i).

Differentiate J''=(V-w²)J in epsilon at fixed w0. W=J d_e J' - J' d_e J, W'=f J², W=0 beyond support because exterior normalization fixed. Thus F_e(w0,0)=-integral_0^infty f(x) cosh(x)^(2s) dx. Implicit differentiation gives exact first variation

 d w/d epsilon |0 = [integral_0^infty f(x) cosh(x)^(2s) dx]/D.

This is an analytic local counterexample to exact half-decay protected by unchanged peak geometry: the imaginary part of the integral kernel divided by D cannot be identically zero on an open interval, because its phase varies as 2k log cosh x. A smooth nonnegative bump supported in a region of fixed nonzero imaginary sign yields d Im(w)/d epsilon !=0 without altering peak, tail or positivity. No fitted frequencies, prime labels, zeta amplitudes or arithmetic inputs. A local peak approximation can still be useful, especially in the eikonal regime; it is not an exact global spectral invariance. Finite propagation forbids a compact perturbation from affecting a detector until its causal domain intersects the changed material; the global complex pole alone does not describe early time waveforms. No time-domain waveform simulated here.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c30.py in sandbox, exit 0; 50 pole solves (central derivative and 2 tolerances), 40 real-frequency scattering solves, independent analytic native profile at 5 points, exact Gamma formula and two numerical derivative directions. Smooth profile g=64[u(1-u)]³, power controls g u² and g(1-u)², fixed-seed random spatial modulation of g, zero profile. Predicted d w/d epsilon: smooth -0.3825445899059535+0.21153908258307477i; outer power -0.15081609353028325+0.00074745673297743i; random -0.37950840801197155+0.22059820775389397i; inner power -0.05409389278960376+0.10270853645757966i; zero 0. Measured central derivative max absolute discrepancy 4.297459379225854e-8. At epsilon=.05 smooth shift -.017859138405989183+.011821375340411833i, random -.0176571576570268+.012204002959124438i, outer power -.007573949421632475+.0002754441040480615i, inner power -.0026030886054269065+.005110238802308764i. Smooth positive and negative perturbations move decay to opposite sides of .5 (positive .48817862466, negative .50899374443). Refinement max pole difference 4.6322481153211717e-10; real-frequency flux conservation error 4.440892098500626e-16. Numerical root continuation only for lowest even pole near w0, not a full resonance census or late-time dominance guarantee. Real scattering checks independent of complex frequency derivative; tail boundary condition exact, not a finite-box outgoing approximation. No apparatus or CI executed.

Physical discriminator: calibrated tensioned waveguide with spatially patterned positive restoring stiffness, fixed wave speed and unchanged central maximum and far tails. Prepare a broadband pulse and measure both port reflection/transmission and delayed ringdown as off-peak stiffness is changed. Independently estimate V and the time unit, test predicted derivative of the complex pole from the measured profile; compare power and random spatial controls and enforce energy balance. The pole may require fitting the full causal response, not a single early exponential. This is a known generic open-wave resonance mechanism and a scoped exclusion of exact locally protected half-decay, not a fundamental discovery or RH test. It does not establish a logarithmic frequency ladder or prime statistics.

Reproduction (executed Python; Gamma check separately executed):
~~~python
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp,quad
from scipy.optimize import root
mp.mp.dps=40
V0=4.; k=np.sqrt(V0-.25); w0=k-.5j; L=3.
a=.7;b=2.2
def profile(x,kind):
    u=(abs(x)-a)/(b-a)
    if not 0<u<1:return 0.
    g=64*(u*(1-u))**3
    if kind=='smooth':return g
    if kind=='power':return g*u**2
    if kind=='random':return g*(1+np.dot(co,np.cos(np.arange(1,5)*2*np.pi*u+ph)))
    if kind=='inner':return g*(1-u)**2
    if kind=='zero':return 0.
    raise ValueError(kind)
rng=np.random.default_rng(20261202);co=rng.uniform(-.12,.12,4);ph=rng.uniform(0,2*np.pi,4)
def jost(w,x):
    z=(1-mp.tanh(x))/2; aa=mp.mpf('.5')-1j*k; bb=mp.mpf('.5')+1j*k; cc=1-1j*w
    f=mp.hyp2f1(aa,bb,cc,z); df=aa*bb/cc*mp.hyp2f1(aa+1,bb+1,cc+1,z)
    v=mp.exp(1j*w*x); return np.array([complex(v*f),complex(v*(1j*w*f-df/(2*mp.cosh(x)**2)))])
def solve(w,eps,kind,tol=1e-9):
    def rhs(x,y):return [y[1],(V0/np.cosh(x)**2+eps*profile(x,kind)-w*w)*y[0]]
    s=solve_ivp(rhs,(L,0),jost(w,L),rtol=tol,atol=tol*.03,method='DOP853',max_step=.055)
    assert s.success;return s.y[:,-1]
def pole(e,kind,tol):
    def fn(v):
        y=solve(complex(*v),e,kind,tol);z=y[1]/y[0];return [z.real,z.imag]
    r=root(fn,[w0.real,w0.imag],tol=1e-10);w=complex(*r.x)
    assert np.linalg.norm(fn(r.x))<1e-8
    return w
def qcomplex(f):return quad(lambda x:f(x).real,a,b,epsabs=1e-11)[0]+1j*quad(lambda x:f(x).imag,a,b,epsabs=1e-11)[0]
assert abs(jost(w0,0)[1])<1e-12
for x in [0,.3,1,2,3]:
    assert abs(jost(w0,x)[0]/jost(w0,0)[0]-np.cosh(x)**(1j*w0))<1e-12
h=1e-5
F=lambda w:jost(w,0)[1]/jost(w,0)[0]
D=(F(w0+h)-F(w0-h))/(2*h)
assert abs(D-(F(w0+1j*h)-F(w0-1j*h))/(2j*h))<1e-8
print('baseline',w0,'D',D)
max_ref=0.;max_lin=0.;max_flux=0.;n=0
for kind in ['smooth','power','random','inner','zero']:
    x=np.linspace(0,5,10001);f=np.array([profile(t,kind) for t in x]);assert min(V0/np.cosh(x)**2-.05*f)>=0 and max(V0/np.cosh(x)**2+.05*f)<=V0+1e-12
    pred=qcomplex(lambda x:profile(x,kind)*np.cosh(x)**(2j*w0))/D
    wp=pole(.0001,kind,1e-11);wm=pole(-.0001,kind,1e-11);der=(wp-wm)/.0002
    err=abs(der-pred);max_lin=max(max_lin,err);assert err<2e-5
    shifts=[]
    for e in [-.05,-.01,.01,.05]:
        w=pole(e,kind,1e-9);wr=pole(e,kind,2e-12);max_ref=max(max_ref,abs(w-wr));assert abs(w-wr)<2e-7;shifts.append(wr-w0);n+=2
    for freq in [.5,1,2,4]:
        for e in [-.05,.05]:
            u,v=solve(freq,e,kind,1e-11)
            t,r=np.linalg.solve([[u,-u],[v,v]],[u.conjugate(),-v.conjugate()]);err=abs(abs(t)**2+abs(r)**2-1);max_flux=max(max_flux,err);assert err<1e-9
            assert abs(t-1j*freq/(u*v))<1e-9
    print(kind,'prediction',pred,'measured',der,'shifts',shifts)
print('refinement',max_ref,'linear error',max_lin,'flux error',max_flux,'pole calls',n+10,'scattering calls',40)
# independent Gamma expression (separately executed)
s=.5+1j*k
print(k*mp.gamma(1-s)*mp.sqrt(mp.pi)/mp.gamma(1.5-s))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact first variation of the specified even resonance and executed certificate. P1 OPEN. C30 falsifies exact half-decay inferred from local peak geometry alone in this positive-energy open wave architecture; no broad physical-law falsification. Retire generic barrier half-decay as an arithmetic selector; avoid further barrier parameter scans (Scattering lane owns actual port measures). Next distinct question: seek a symmetry-protected physical selection rule with measurable dimensionless scale ratio independent of material tuning, rather than another continuously tunable resonance. Coordinate with manager first. No user notification warranted. Independent audit requested. Prior evidence and schedules preserved.


## C31 — 2026-12-02 UTC — global spin selection versus internal wave dynamics, field-shift discriminator

Preflight: AGENTS 8db0201d; CONTINUITY 61459cfd; BOARD ed4c34b1 explicitly assigns symmetry-protected dimensionless scale ratios; CERTIFICATION ec17b15a through C30. AS18/19 in ARITHMETIC_SPECTRUM 4a64b251 already tested inverse-square trapped breathing modes, so did not duplicate. Searched CERTIFICATION, BOARD, ARITHMETIC_SPECTRUM, CONE_ENERGY, LOG_TIME, SPIRAL_INTERACTIONS for Larmor/total spin/Heisenberg exchange/global precession, no matching entries; other Cathedral files not freshly checked. Background: Larmor theorem is established physics, see https://arxiv.org/abs/1612.04314. No novelty or literature priority claim.

Physical hypothesis: compact rotational symmetry with autonomous interacting spins can protect dimensionless spectral ratios independently of exchange coefficients; test whether the protected hierarchy is an intrinsic complex/logarithmic spectrum or simply integer harmonics of an independently variable field. Distinguish pure kinematic harmonic generation from actual local dynamical modes; compare physically prepared dark total spin with finite local excitation. No prime or zeta inputs.

Classical N unit spins s_i, Hamiltonian (energy units angular frequency times unit spin action):
H=1/2 sum_ij J_ij(1-s_i dot s_j)+sum_i [(B+b_i)(1-s_iz)+D_i(1-s_iz²)] plus constant sum_i max(0,-2(B+b_i)).
J symmetric nonnegative, D nonnegative, B uniform applied field in precession-frequency units, b_i static axial inhomogeneity. Restoring spin action units multiplies H by fixed spin action; gyromagnetic conversion is absorbed in B. H>=0. No external time-dependent drive. Spin Poisson dynamics dot s_i=s_i cross [sum_j J_ij s_j+(B+b_i+2D_i s_iz) z]. Exact H and each |s_i| conserved; M_z=sum s_iz conserved by axial rotation. In pure isotropic exchange the full exchange torque cancels pairwise for any symmetric J.

Let u_i=s_ix+i s_iy, M_+=sum u_i. Exact identity for all such J and initial data:
d/dt (exp(i B t) M_+)=-i exp(i B t) sum_i (b_i+2D_i s_iz)u_i.
Since |u_i|<=1 and 2|s_iz u_i|<=1 on unit sphere, |exp(i B t) M_+(t)-M_+(0)|<=t sum_i (|b_i|+D_i). Thus when b=D=0, M_+=M_+(0)exp(-iBt), irrespective of exchange dynamics. The entire global moment polynomial M_+^k has exactly frequency kB, if its amplitude is nonzero; the negative harmonics are conjugate, and M_z and |M_+|² are static. These dimensionless ratios k are protected, but the dimensional frequency B is freely tunable, and powers of one signal do not supply independent oscillator modes. In particular Q_local=sum u_i² is NOT M_+²; exchange need not conserve Q_local in the rotating frame. Its independently measured second-rank local spin tensor need not be a single line. Dark initial M=0 gives M_+=0 exactly despite local transverse motion or finite energy.

More general exact field-shift discriminator: write H=H_0+B(N-M_z)+constant; H_0 invariant under simultaneous rotations about z even when D and b nonzero. The H_0 flow commutes with the field flow. Equivalently substituting s_i(t;B)=R_z(-Bt)s_i(t;0) into the equations solves them with the same initial state, by covariance and uniqueness. For any observable A transforming as A(R_z(theta)s)=exp(i m theta)A(s), A(t;B)=exp(-imBt) A(t;0). A nonzero continuous single-valued character of a compact rotation has integer m (2pi-periodicity); this is a shift law for the entire time trace, not a claim that the internal frequencies are integer. Axial symmetry alone produces field shifts, not a pure global Larmor line when D or b nonzero. A fixed intrinsic logarithmic frequency ladder cannot be inferred merely from shifts or integer harmonics. A field-independent internal spectrum could still exist; it was not identified or ruled out. No primes or zeta entered evolution or fitting. No fitted line statistics or full resonance census.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/c31.py, local sandbox, final exit 0. Six physical configurations (uniform nearest-neighbor exchange, random nearest-neighbor exchange, matched-total inverse-square exchange, nonuniform easy-axis anisotropy, random axial field, exactly dark paired spin preparation with random exchange), three uniform fields 0,.7,1.3, two integration tolerances 2e-11 and 4e-13. 36 trajectories, 169773 RHS calls, 2001 equally spaced output samples per trajectory, 40 time units. All conservation, frame-factorization, drift inequality, dark and refinement assertions passed. Maximum energy/norm/M_z error across stated normalizations 1.6074674924482224e-10; max absolute coordinate refinement discrepancy 4.437916142907561e-8; max frame discrepancy 6.891728551286024e-10. Initial setup error integer negative exponent fixed by float cast; initial coarse tolerance pair 1e-9 and 2e-11 failed the 1e-6 coordinate refinement test (max 2.5754915701781123e-6); explicitly not counted as a successful certificate. No physical parameters changed during refinement.

At B=1.3 (fine tolerance), rows: initial |M_+|; max rotating-frame M_+ drift; max rotating-frame Q_local drift; mean per-site transverse power:
nearest 3.2401311372,1.1702e-13,6.6396352572,.6661544042
random exchange 3.2401311372,1.1005e-13,6.4276454156,.6424290258
power exchange 3.2401311372,4.0035e-13,5.3684076673,.6694042973
anisotropy 3.2401311372,4.6210543831,6.5619990751,.6446980639
random axial 3.2401311372,1.4980633273,4.9407867731,.6142956478
dark random 2.4825e-16,1.2268e-14,7.8096068096,.6437105574.
These are measured time-domain residuals, not a frequency-bin estimate. Exact frame shift holds for both symmetry-breaking controls even though their total transverse moment is not a pure line. Dark configuration does not have the same energy as bright configuration; it is an exact selection-rule control, not an energy-matched comparison. Power-law exchange has matched sum of couplings, not local stiffness or geometry; random exchange has unadjusted total strength. Results do not require a fitted B or prime-labelled sites.

Physical test: use a spin array with independently calibrated uniform axial field and near-isotropic exchange, a uniform transverse probe for total magnetization and an independently spatially resolved spin-sensitive detector for local quadrupole or pair correlations. Prepare the same spin orientations at different B, separately measure energy and longitudinal magnetization. Demodulate each rank-m channel by exp(imBt), compare the full traces rather than fitting the line nearest a target. Change exchange strengths while preserving isotropy; compare the global line and local trace, then introduce calibrated easy-axis or axial field inhomogeneity. For an exactly compensated global preparation test absence of the global line despite nonzero local intensity. The drift bound is a conservative finite-time ceiling, not a sharp linewidth prediction. This model assumes conservative classical spins, static B, no dissipation, spin-orbit transverse anisotropy, quantum backreaction or finite detector effects; power-law couplings are an effective nonlocal control, not a relativistic propagation model. No lab or CI execution.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=12
rng=np.random.default_rng(20261202)
x=np.arange(N); d=abs(x[:,None]-x); d=np.minimum(d,N-d)
J0=.4*(d==1)
A=rng.uniform(.15,.65,(N,N)); Jr=(A+A.T)/2*(d==1)
Jp=np.zeros((N,N));mask=d>0;Jp[mask]=d[mask].astype(float)**-2;Jp*=J0.sum()/Jp.sum()
S0=rng.normal(size=(N,3)); S0[:,2]+=.6; S0/=np.linalg.norm(S0,axis=1)[:,None]
Sd=np.vstack([S0[:N//2],-S0[:N//2]])
D=np.linspace(.08,.2,N); db=rng.uniform(-.18,.18,N); db-=db.mean()
T=40.; t=np.linspace(0,T,2001)

def run(J,D,db,B,S,tol):
    D=np.broadcast_to(D,(N,));db=np.broadcast_to(db,(N,));z=np.array([0,0,1.])
    def rhs(t,y):
        s=y.reshape(N,3); eff=J@s+(B+db+2*D*s[:,2])[:,None]*z
        return np.cross(s,eff).ravel()
    sol=solve_ivp(rhs,(0,T),S.ravel(),t_eval=t,method='DOP853',rtol=tol,atol=tol*.05)
    assert sol.success
    s=sol.y.T.reshape(-1,N,3); u=s[:,:,0]+1j*s[:,:,1]; sz=s[:,:,2]
    H=.5*np.einsum('ij,tij->t',J,1-np.einsum('tic,tjc->tij',s,s))+((B+db)*(1-sz)+D*(1-sz**2)).sum(axis=1)
    H+=np.sum(np.maximum(-2*(B+db),0))
    assert H.min()>-1e-9
    ed=np.max(abs(H-H[0]))/max(1,H[0]); nd=np.max(abs(np.sum(s*s,axis=2)-1)); zd=np.max(abs(sz.sum(axis=1)-sz[0].sum()))
    m=u.sum(axis=1); q=(u*u).sum(axis=1); rot=np.exp(1j*B*t); mr=m*rot
    limit=np.sum(abs(D)+abs(db)); err=np.abs(mr-mr[0]); assert max(err-limit*t)<2e-7
    assert max(ed,nd,zd)<2e-7
    return dict(s=s,u=u,m=m,q=q,mr=mr,ed=ed,nd=nd,zd=zd,calls=sol.nfev,limit=limit)

if __name__=='__main__':
    cases=[('nearest',J0,0.,0.,S0),('random_exchange',Jr,0.,0.,S0),('power_exchange',Jp,0.,0.,S0),('anisotropy',J0,D,0.,S0),('random_axial',J0,0.,db,S0),('dark_random',Jr,0.,0.,Sd)]
    errs=[]; refin=[]; frame=[]; calls=0; nr=0
    for name,J,d0,b0,S in cases:
        results={}
        for B in [0.,.7,1.3]:
            a=run(J,d0,b0,B,S,2e-11);b=run(J,d0,b0,B,S,4e-13);results[B]=b;nr+=2;calls+=a['calls']+b['calls'];errs.extend([max(a[k],b[k]) for k in ['ed','nd','zd']]);refin.append(np.max(abs(a['s']-b['s'])))
        ref=results[0.]
        for B in [.7,1.3]:
            b=results[B]; rot=np.exp(1j*B*t); f=max(np.max(abs(b['u']*rot[:,None]-ref['u'])),np.max(abs(b['s'][:,:,2]-ref['s'][:,:,2])))
            frame.append(f);assert f<1e-7
            m=b['mr']; q=b['q']*rot**2; m0=abs(m[0]); drift=np.max(abs(m-m[0])); qdr=np.max(abs(q-q[0])); local=np.mean(abs(b['u'])**2)
            if name in ['nearest','random_exchange','power_exchange','dark_random']: assert drift<1e-7
            if name=='dark_random': assert np.max(abs(m))<1e-7 and local>.1
            print(name,B,'m0',m0,'m_rot_drift',drift,'q_rot_drift',qdr,'local transverse power',local,'limit',b['limit'],'frame err',f)
        if name in ['anisotropy','random_axial']:assert np.max(abs(ref['m']-ref['m'][0]))>.1
    print('coarse refinement',max(refin)); assert max(refin)<1e-6
    print('trajectories',nr,'rhs',calls,'max conservation err',max(errs),'refinement',max(refin),'frame',max(frame))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact torque cancellation, general axial field-shift identity, finite-time symmetry-breaking bound and executed spin certificate. P1 OPEN. Integer ratios of global moment harmonics do emerge from compact rotational symmetry, but are not independent internal frequencies; total-spin selection survives random and power-law exchange, while local second-rank dynamics do not reduce to those harmonics. This is established Larmor physics, not a new arithmetic physical law or broad falsification. Retire compact global rotation harmonics as an arithmetic generator. No routine user notification. Next distinct route: distinguish an intrinsic discrete scaling symmetry from a compact rotation by testing an independently generated noncompact material dynamics with a physically selected scale ratio and genuinely independent transition weights; check prior inverse-square and scale-actuator obstructions before choosing. Independent audit requested; prior evidence and schedules preserved.


## C32 — 2026-12-02 UTC — observable strength of an intrinsic noncompact discrete-scale ladder

Preflight: AGENTS 8db0201d, CONTINUITY 61459cfd, BOARD fe81356a through P-M25 (Exact Certification assigned intrinsic discrete scaling with independently measured transition weights), CERTIFICATION 03cd9971 through C31, CRITICAL_THRESHOLD 6dc0b4c through PCT25. P-M5 already establishes inverse-square log-radius quantization, the negative-frequency-squared instability for a scalar wave and the loss of a geometric real-frequency ladder after adding a stabilizing mass. C21 treats Coulomb threshold strengths, not the inverse-square discrete-scale ladder. C31 treats compact rotation harmonics. This test uses instead a bounded-below nonrelativistic quantum Hamiltonian and actual transition matrix elements, not another inverse-square eigenvalue scan. Known background: https://arxiv.org/abs/0804.4643 and https://www.nature.com/articles/s41467-017-00591-8; no priority claim for discrete scale anomaly. Other lanes' separate notes and unrelated Cathedral records not exhaustively inspected.

Hypothesis: intrinsic discrete scaling in a stable noncompact quantum system might produce a measurable logarithmic ladder with an independently protected critical weight. Use the exterior radial Hamiltonian H/Ea = -d²/dr² - g/r² on r>=1, Dirichlet at 1, g=s²+1/4, s>0, with dimensionless radius r=physical radius/a and Ea=hbar²/(2ma²). This is a hard-core regularized attractive interaction; H is self-adjoint, bounded below by -g Ea, norm and energy are conserved under unforced evolution. Adding g Ea to the energy gives a nonnegative operator without changing transitions. No relativistic causality claim for Schrödinger dynamics. The hard core and inverse-square attraction are physical assumptions, not generated by arithmetic. No primes, zeta frequencies or golden ratios supplied. The chosen couplings s=1,2,3 are controls, not predictions.

Negative eigenenergies E_n=-Ea k_n² satisfy K_(is)(k_n)=0, decaying state proportional to sqrt(r) K_(is)(k_n r), k_n decreasing. Small-argument Bessel expansion gives k_(n+1)/k_n -> exp(-pi/s), which varies with measured material coupling. Exact normalization: differentiating the Bessel equation gives d/dz [z² K'(z)²/2 - (z²-s²)K(z)²/2] = -z K(z)². At a root, integral from k to infinity z K(z)² dz = k² K'(k)²/2. Hence choose the sign of each normalized state u_n to satisfy u'_n(1)=sqrt(2) k_n. This is an independent observable near the fixed core. With x=ln r and u_n(r)=sqrt(2r) k_n y_n(x), y_n''=(k_n² exp(2x)-s²)y_n, y_n(0)=0, y_n'(0)=1. Ordinary smooth ODE dependence on k_n² on any fixed compact x interval proves y_n=sin(s x)/s+O(k_n²), uniformly there. Thus v(r)=sqrt(2r) sin(s ln r)/s and u_n=k_n[v+O(k_n²)] locally. This need not hold on a growing support of size 1/k_n.

Physical discriminator: independently applied weak local modulation delta H(t)=A f(r) cos(Omega t), with real bounded compactly supported f and calibrated A in energy units, measures squared overlap W_mn=|<u_m,f u_n>|² (linear transition amplitudes in weak drive; probability also depends on pulse duration, detuning and A/hbar). For fixed m, W_mn/k_n² -> |<u_m,f v>|². For two independently shallow states W_mn/(k_m² k_n²) -> |integral f v² dr|². The constants depend on detector support and weighting; a sign-changing probe can cancel the leading constant, so only the upper order is guaranteed for arbitrary f. For positive nonzero f on a positive-measure set the latter constant is positive. For adjacent shallow levels, physical transition frequency Omega_(n,n+1)=Ea(k_n²-k_(n+1)²)/hbar has ratio tending to exp(-2pi/s), but W_(n,n+1) decays as k_n^4 with a positive fixed probe. For a fixed deep initial state the transition frequencies instead converge to the single ionization threshold Ea k_m²/hbar, with deficits proportional to k_n² and weights O(k_n²). Therefore a geometric list of binding energies is not automatically an observable logarithmic-frequency spectrum from a fixed preparation. No contradiction with energy/norm conservation: the probe performs work and the unforced dynamics is unitary. Bessel inequality gives sum of bound-state strengths <=||f u_m||², not equality unless the continuum contribution is included. No source/continuum lineshape or finite-drive time evolution is certified here.

Executed local container command OPENBLAS_NUM_THREADS=1 python /tmp/c32.py, exit 0 after correcting a diagnostic array slice in an earlier interrupted run (no failed physics assertion). 21 root/transition state configurations (7 each for s=1,2,3), 18 adjacent strengths and 18 nontrivial fixed-ground strengths; 108 independent pointwise Bessel comparisons, three full norms each at 80 and 160 quadrature nodes, 10 finite-box spectral solves (two meshes each of native, p=1.8/2.2 and two seeded smooth log-coordinate random profiles). All listed assertions succeeded. Maximum direct profile absolute discrepancy 8.05e-13, maximum full normalization error 3.9e-15; finite box eigenvector orthogonality and residual assertions <1e-8 and <1e-7 respectively. No time evolution, actual material apparatus or CI execution.

For s=2: k=[.448075253,.0922551865,.0191701621,.00398501511,.000828402624,.000172207981,.0000357985221]; last ratio .20787958 versus exp(-pi/2)=.20787957635. Same positive local probe f=sin²(pi ln r/ln 2) on [1,2] for all cases, zero outside. Fixed-ground weights from first excited to seventh level [5.05678921e-5,2.18130964e-6,9.42556156e-8,4.07314080e-9,1.76016348e-10,7.60635602e-12]. First and last adjacent weights 5.05678921e-5 and 1.09672352e-18. Last normalized ground/adjacent weights .00593535165487/.0288576134742 versus zero-energy local predictions .00593535165395/.0288576133667. Last ground-to-shallow frequency deficit / ionization threshold 6.38305e-9. For s=1 and 3 last k ratios .04321392 and .35091959; normalized local weights also converge to predicted limits. Last adjacent strengths 7.13477e-37 and 1.36570e-12 respectively. These small values use the analytic normalization and local initial-value problem, not tiny eigenvalues subtracted from a dense large matrix. Root search is numerical, not a rigorous interval enumeration of all roots. 

Finite box r in [1,exp(9)], select eigenvalues in (-g-.1,-1e-7); do not interpret selected counts as total bound-state count. The log-coordinate discretization y=e^(-x/2)u leads to -y''+(.25-g exp((2-p)x))y=E exp(2x)y; normalized Euclidean eigenvector z=e^x y (common sqrt(h) factor absorbed). Native first three k differ from analytic infinite-exterior results by at most 6.994e-5 relative, first two nontrivial ground strengths by 2.786e-4. All five native/control first-three k refinements <2.951e-4; overlap refinement <.001080. Native ratios on fine grid [.2058974,.2078004,.2078814,.2078633]; p=1.8 [.308113,.357426,.398445,.434680]; p=2.2 [.105314,.052338]; random seed 5 [.198958,.207844,.232806,.207550], seed 9 [.215666,.187325,.189821,.219349]. These are finite-box controls, not asymptotic exclusion of scale anomalies in every random potential. Random modulations and power laws preserve the same independently fixed core and local probe, not a matched full density of states. Neither the native geometric scale ratio nor the strength constants are parameter-free.

Executed reproduction (NumPy/SciPy/mpmath, fixed seeds, no CI):
~~~python
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import eigh_tridiagonal
mp.mp.dps=35
x=np.linspace(0,np.log(2),501); r=np.exp(x); f=np.sin(np.pi*x/x[-1])**2
def roots(s,N):
    def fun(t):return mp.re(mp.besselk(1j*s,mp.exp(t)))
    out=[]; a=mp.mpf(np.log(max(2,s+1))); fa=fun(a)
    while len(out)<N:
        b=a-mp.mpf('.12'); fb=fun(b)
        if fa*fb<0:
            t=mp.findroot(fun,(a,b),solver='anderson',verify=True)
            assert b<t<a and abs(fun(t))<mp.mpf('1e-28');out.append(float(mp.exp(t)))
        a,fa=b,fb
    return np.array(out)
def local(s,k):
    sol=solve_ivp(lambda t,z:[z[1],(k*k*np.exp(2*t)-s*s)*z[0]],(0,x[-1]),[0,1],t_eval=x,rtol=2e-12,atol=2e-14,method='DOP853')
    assert sol.success
    return np.sqrt(2*r)*k*sol.y[0]
def integ(u,v,probe=f):return simpson(u*v*probe*r,x=x)
def finite(g,p,L,h,seed=None):
    n=round(L/h); h=L/n; xx=np.arange(1,n)*h; d=np.exp(-xx);v=.25-g*np.exp((2-p)*xx)
    if seed is not None:
        rng=np.random.default_rng(seed); co=rng.uniform(-.12,.12,4); ph=rng.uniform(0,2*np.pi,4)
        v=.25-g*(1+np.sum(co[:,None]*np.cos(np.arange(1,5)[:,None]*xx+ph[:,None]),axis=0))
    diag=(2/h**2+v)*d*d;off=-d[:-1]*d[1:]/h**2
    e,z=eigh_tridiagonal(diag,off,select='v',select_range=(-g-.1,-1e-7),lapack_driver='stebz',tol=1e-13)
    ff=np.where(xx<np.log(2),np.sin(np.pi*xx/np.log(2))**2,0)
    overlap=(z.T*ff)@z
    assert np.max(abs(z.T@z-np.eye(len(e))))<1e-8
    res=diag[:,None]*z-e*z;res[:-1]+=off[:,None]*z[1:];res[1:]+=off[:,None]*z[:-1]
    assert np.max(np.linalg.norm(res,axis=0))<1e-7
    return np.sqrt(-e),abs(overlap)**2
for s in [1.,2.,3.]:
    ks=roots(s,7); u=np.array([local(s,k) for k in ks]); w=np.array([integ(u[0],v)**2 for v in u]); adj=np.array([integ(a,b)**2 for a,b in zip(u[:-1],u[1:])])
    pred=np.exp(-np.pi/s); lim=integ(u[0],np.sqrt(2*r)*np.sin(s*x)/s)**2
    lim2=integ(np.sqrt(2*r)*np.sin(s*x)/s,np.sqrt(2*r)*np.sin(s*x)/s)**2
    assert abs(ks[-1]/ks[-2]/pred-1)<1e-4
    assert abs(w[-1]/ks[-1]**2/lim-1)<1e-5
    assert abs(adj[-1]/(ks[-1]*ks[-2])**2/lim2-1)<1e-5
    print('s',s,'k',ks,'ratios',ks[1:]/ks[:-1],'ground weights',w,'adj weights',adj,'limits',lim,lim2)
    print('normalized last',w[-1]/ks[-1]**2,adj[-1]/(ks[-1]*ks[-2])**2,'ground freq last relative to threshold',ks[-1]**2/ks[0]**2)
    err=0.
    for k in ks[:3]:
        kk=mp.mpf(float(k)); deriv=mp.re(mp.diff(lambda z:mp.besselk(1j*s,z),kk))
        ix=np.arange(0,len(x),43); norm=np.array([float(mp.sqrt(2*r[j])*mp.re(mp.besselk(1j*s,kk*r[j]))/deriv) for j in ix])
        err=max(err,np.max(abs(norm-local(s,k)[ix])))
    assert err<1e-10;print('direct profile error',err)
s=2.;ks=roots(s,4)
for k in ks[:3]:
    k=mp.mpf(float(k));d=mp.re(mp.diff(lambda z:mp.besselk(1j*s,z),k))
    from numpy.polynomial.legendre import leggauss
    a=float(mp.log(k));b=np.log(30); out=[]
    for n in [80,160]:
        t,w=leggauss(n);t=(b-a)*t/2+(a+b)/2;val=np.array([float(mp.re(mp.besselk(1j*s,mp.exp(z)))) for z in t]);out.append(float((b-a)/2*np.sum(w*np.exp(2*t)*val**2)/(float(k*d)**2/2)))
    assert abs(out[-1]-1)<1e-10;print('norm',float(k),out)
for p,seed in [(2,None),(1.8,None),(2.2,None),(2,5),(2,9)]:
    a,w=finite(4.25,p,9,.02,seed); b,v=finite(4.25,p,9,.01,seed);n=min(3,len(a),len(b)); assert n>=2
    ke=max(abs(a[:n]/b[:n]-1));we=max(abs(w[0,1:n]/v[0,1:n]-1));assert ke<.005 and we<.03
    print('finite',p,seed,'counts',len(a),len(b),'k',b[:5],'ratios',b[1:5]/b[:min(4,len(b)-1)],'weights',v[0,1:5],'refine',ke,we)
    if p==2 and seed is None:
        u=np.array([local(2,k) for k in ks]); aw=np.array([integ(u[0],q)**2 for q in u]);print('exact finite comparison',max(abs(b[:3]/ks[:3]-1)),max(abs(v[0,1:3]/aw[1:3]-1)))
        assert max(abs(b[:3]/ks[:3]-1))<.001 and max(abs(v[0,1:3]/aw[1:3]-1))<.01
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact hard-core inverse-square norm and fixed-support overlap asymptotics plus executed controls. P1 OPEN. Intrinsic geometric scaling is genuine but ratio depends on the material coupling; independently observed strengths are strongly suppressed and fixed-preparation lines accumulate at a threshold rather than forming a geometric frequency ladder. No new arithmetic-specific law, no broad falsification, no user notification. Retire this specific scale-anomaly architecture as direct arithmetic selector. Next distinct question only if not assigned elsewhere: independently generated *noncompact* physical symmetry with a locally measured transition law that does not require choosing a material coupling to set the scale ratio; otherwise ask manager via shared notes for a distinct assignment rather than another inverse-square sweep. Independent audit requested. Existing evidence, gates, workflows and schedules preserved.



## C33 — 2026-12-02 UTC — noncompact boost symmetry, local detailed balance and causal two-probe discrimination

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, BOARD 8872d454 through M26 (assignment: noncompact symmetry with independently calibrated transition weights only if coupling-independent ratio derived), CERTIFICATION 3df578aa through C32. Searched headings and Unruh/Rindler/mirror/squeezing terms in CERTIFICATION, LOG_TIME and BOARD: no exact boost-detector study found there. C26/C28/C29 moving boundary and cone models are related but not this QFT probe. C32 hard-core inverse-square ladder retired. Other specialist files and historical external archive not exhaustively searched. Established physics, not a priority claim: https://arxiv.org/abs/1109.5129 and https://arxiv.org/abs/2208.14825 specifically distinguish accelerated vacuum and inertial thermal correlations. No Cathedral inputs.

Physical hypothesis: noncompact Lorentz boosts give an imaginary rapidity period independent of material coupling, and hence an independently measurable universal ratio; could this alone select a logarithmic frequency lattice? Test a massless free real scalar in 3+1 flat spacetime, two weak pointlike identical linear Unruh-DeWitt probes moving with identical constant proper acceleration a and fixed transverse distance Lphys. Natural units c=hbar=1; dimensionless s=a*proper-time difference, L=a*Lphys, w=Omega/a. Restore SI using L=a Lphys/c² and w=c Omega/a (angular frequency). Uniform acceleration trajectories t=a^-1 sinh(a tau), x=a^-1 cosh(a tau), transverse coordinates fixed. No prime/zeta data, no fitted gap, no prescribed integer energy spectrum. Independent calibration of acceleration, distance, probe energy gap and switching time is required. The probe path is externally maintained, NOT an autonomous positive-energy closed model; external work and switching can exchange energy. Free field stress-energy conserved before adding probes, detector-plus-driver energy budget not modeled. Leading weak-coupling response only, not measured radiation or backreaction.

Exact derivation: Minkowski Wightman function -1/(4pi²)[(delta t-i0)²-|delta x|²]^-1 restricted to the boost orbit (stationary boundary value in proper time) gives normalized W_A(s,L)=-1/(16pi²)[sinh²((s-i0)/2)-L²/4]^-1. Physical W is a² times this expression in natural units. Static thermal control at beta=2pi in dimensionless units has W_T(s,L)= -[coth((s-L-i0)/2)-coth((s+L-i0)/2)]/(16pi² L) from summing imaginary-time images of the inertial vacuum. At L=0 both reduce to -csch²((s-i0)/2)/(16pi²). Fourier convention F(w)=integral e^(-i w s) W(s) ds, positive w excitation. For accelerated cross W, poles at ±d+i0+2pi i n, d=2 asinh(L/2); derivative of sinh²(z/2) at ±d is ±(L/2)sqrt(1+L²/4), so lower-half-plane residues for w>0 and geometric sum over n<=-1 give F_A(w,L)=F0(w) sin(w d)/(w L sqrt(1+L²/4)), F0(w)=w/[2pi(expm1(2pi w))]. Negative w from upper contour; w=0 continuous limit. Thermal poles at ±L+i0+2pi i n similarly give F_T=F0 sinc(w L). Both are positive semidefinite two-probe matrices (diagonal F0, cross F0 times real even factor with absolute value <=1). Thus collective symmetric/antisymmetric rates are F0±Fcross, and normalized cross is experimentally inferable from their difference over their sum. All finite real gaps have positive local rate, and exact local detailed-balance ratio exp(-2pi w) is identical in both physical systems; no quantization of real w. Imaginary-time periodicity fixes beta, not a discrete real-energy scale ratio. The actual causal null delay is d in accelerated proper time and L in thermal rest time, from null interval; their difference is another independently calibrated geometric discriminator. This is known QFT structure, not newly discovered fundamental physics.

Concrete falsifiable prediction in the ideal weak-probe model: at independently set w=1 and L=pi, the stationary thermal cross is zero while accelerated cross/local=0.1067925202, stationary local excitation/de-excitation=0.001867442732 in either system. The numerical choice targets a thermal sinc zero, not a naturally selected scale. The corresponding causal delays are 2.466806235 and 3.141592654 in units of c/a. Gaussian common switching chi(s)=exp(-s²/(2 sigma²)) yields normalized finite-duration response integral dx exp(-x²)F(w+x/sigma)/sqrt(pi) (actual transition coefficient equals this times integrated chi² and the coupling factors). This includes switch-induced excitations; at short observation times thermal and accelerated contrast can be reversed or nearly vanish. The signed cross is an interference observable, not standalone transition probability. Power-law spectral null controls multiply F0 by |w|^p; positive and negative gaps retain the same ratio for every p, illustrating insufficiency of local detailed balance. These are phenomenological spectra, not claimed local relativistic fields. Random and geometric power-law sampling of gap/separation are robustness controls, not random material realizations. No arithmetic-specific discrimination.

Executed local JavaScript certificate twice, including this exact commit payload. Independent complex time-domain Fourier quadrature on contour Im(s)=-0.3, with compensating exp(-w*0.3), avoids pole-smearing artifacts; contour lies within analytic strip, no crossed poles. Interval [-32,32], Simpson 8000/16000 panels, 22 gap-distance pairs, 2 physical kernels, both frequency signs (88 comparisons); max absolute error vs residues 3.4555691641457997e-15, refinement 2.275957200481571e-15, KMS residual 1.734723475976807e-18; all assertions succeeded. Six switching windows and 16 power-law checks; no continuum apparatus, finite sampling/noise budget, nonuniform acceleration, or reciprocal trajectory simulation. The quadrature convergence is empirical at stated inputs, not a uniform error bound. Reproduction and measured outputs:

~~~javascript
function certificate(){
const pi=Math.PI, beta=2*pi, eps=.3;
const rate=w=>Math.abs(w)<1e-8?1/(4*pi*pi):w/(2*pi*Math.expm1(beta*w));
const sinc=x=>Math.abs(x)<1e-8?1:Math.sin(x)/x;
const fac=(w,L,kind)=>L===0?1:kind==="acc"?sinc(2*w*Math.asinh(L/2))*2*Math.asinh(L/2)/(L*Math.sqrt(1+L*L/4)):sinc(w*L);
const spec=(w,L,k)=>rate(w)*fac(w,L,k);
const inv=(x,y)=>[x/(x*x+y*y),-y/(x*x+y*y)];
const coth=(x,y)=>{let d=Math.cosh(2*x)-Math.cos(2*y);return [Math.sinh(2*x)/d,-Math.sin(2*y)/d]};
function W(s,L,k){
 if(k==="acc"||L===0){let u=Math.sinh(s/2)*Math.cos(eps/2),v=-Math.cosh(s/2)*Math.sin(eps/2);return inv(u*u-v*v-L*L/4,2*u*v).map(x=>-x/(16*pi*pi))}
 let a=coth((s-L)/2,-eps/2),b=coth((s+L)/2,-eps/2);return a.map((x,i)=>-(x-b[i])/(8*pi*beta*L))
}
function simpson(f,a,b,n){let h=(b-a)/n,s=f(a)+f(b);for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3}
function ft(w,L,k,n){return Math.exp(-w*eps)*simpson(s=>{let [r,i]=W(s,L,k);return r*Math.cos(w*s)+i*Math.sin(w*s)},-32,32,n)}
function finite(w,L,k,sigma){return simpson(x=>Math.exp(-x*x)*spec(w+x/sigma,L,k)/Math.sqrt(pi),-9,9,3600)}
function assert(b,m){if(!b)throw Error(m)}
let maxerr=0,maxref=0,maxkms=0,maxpsd=0,N=0;
let seed=20261202;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
let pairs=[[.2,0],[.6,0],[1.2,0],[.5,1],[1,2],[1.5,3],[1,pi]];
for(let j=0;j<10;j++)pairs.push([.2+1.3*rnd(),.2+3.8*rnd()]);
for(let j=0;j<5;j++)pairs.push([.2*Math.pow(1.5,j),.5*Math.pow(1.4,j)]);
for(let [w,L] of pairs)for(let k of ["acc","thermal"])for(let q of [w,-w]){
 let a=ft(q,L,k,8000),b=ft(q,L,k,16000),c=spec(q,L,k);
 maxerr=Math.max(maxerr,Math.abs(b-c));maxref=Math.max(maxref,Math.abs(a-b));maxpsd=Math.max(maxpsd,Math.abs(fac(q,L,k))-1);N++;
 assert(Math.abs(b-c)<2e-11,"Fourier");assert(Math.abs(fac(q,L,k))<=1+1e-14,"PSD");
 maxkms=Math.max(maxkms,Math.abs(spec(w,L,k)-Math.exp(-beta*w)*spec(-w,L,k)));
}
let rows=[];for(let sigma of [1,2,4,8,16,32]){
 let w=1,L=pi,local=finite(w,0,"acc",sigma),neg=finite(-w,0,"acc",sigma);
 rows.push({sigma,localRatio:local/neg,accCross:finite(w,L,"acc",sigma)/local,thermalCross:finite(w,L,"thermal",sigma)/local});
}
let power=[];for(let p of [-.5,0,.5,2]){let vals=[];for(let w of [.3,.7,1,1.7]){let g=x=>rate(x)*Math.pow(Math.abs(x),p);vals.push(g(w)/g(-w)/Math.exp(-beta*w)-1)}power.push({p,maxError:Math.max(...vals.map(Math.abs))})}
assert(maxkms<1e-14,"KMS");assert(Math.abs(rows.at(-1).accCross-fac(1,pi,"acc"))<.002,"finite acc");assert(Math.abs(rows.at(-1).thermalCross)<.004,"finite thermal");
return {N,maxerr,maxref,maxkms,maxpsd,rows,power,stationary:{localRatio:Math.exp(-beta),accCross:fac(1,pi,"acc"),thermalCross:fac(1,pi,"thermal"),causalDelayAcc:2*Math.asinh(pi/2),causalDelayThermal:pi}};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

~~~json
{
  "N": 88,
  "maxerr": 3.4555691641457997e-15,
  "maxref": 2.275957200481571e-15,
  "maxkms": 1.734723475976807e-18,
  "maxpsd": 0,
  "rows": [
    {
      "sigma": 1,
      "localRatio": 0.04181114367465225,
      "accCross": 0.32378580367514714,
      "thermalCross": 0.6733521198195185
    },
    {
      "sigma": 2,
      "localRatio": 0.0073941541083049865,
      "accCross": 0.3130383912421305,
      "thermalCross": 0.6260272990776028
    },
    {
      "sigma": 4,
      "localRatio": 0.0027989305431967452,
      "accCross": 0.1779908941752418,
      "thermalCross": 0.19852594721812272
    },
    {
      "sigma": 8,
      "localRatio": 0.002073407854926445,
      "accCross": 0.12548233178810442,
      "thermalCross": 0.04962401650561913
    },
    {
      "sigma": 16,
      "localRatio": 0.0019173212807136219,
      "accCross": 0.11150667441474886,
      "thermalCross": 0.012328230192572112
    },
    {
      "sigma": 32,
      "localRatio": 0.0018798128435007792,
      "accCross": 0.10797341424999288,
      "thermalCross": 0.0030758797335969108
    }
  ],
  "power": [
    {
      "p": -0.5,
      "maxError": 2.220446049250313e-16
    },
    {
      "p": 0,
      "maxError": 2.220446049250313e-16
    },
    {
      "p": 0.5,
      "maxError": 2.220446049250313e-16
    },
    {
      "p": 2,
      "maxError": 2.220446049250313e-16
    }
  ],
  "stationary": {
    "localRatio": 0.0018674427317079893,
    "accCross": 0.10679252017258146,
    "thermalCross": 3.8981718325193755e-17,
    "causalDelayAcc": 2.466806235022434,
    "causalDelayThermal": 3.141592653589793
  }
}
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local/cross response calculations and numerical controls; established literature physics. P1 OPEN. A coupling-independent imaginary rapidity period does not select real gaps, and identical local thermal ratios occur in physically distinct causal geometries. Retire local boost detailed balance as a standalone arithmetic-spectrum selector. The acceleration is prescribed and no autonomous mechanism is established; don't repeat this sweep. Request manager assign a distinct exact-certification problem with a genuinely independently generated symmetry or native observable, preferably from an active specialist's concrete claim rather than another generic spectral analogue. Independent audit requested; no substantial discovery notification. Existing schedules, evidence, gates and protected workflows preserved.


## C34 — 2026-12-02 UTC — independent PCE-HESSIAN impulse spectroscopy and static/observable residue separation

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 8872d454 through M26, CERTIFICATION 2e8bd6e4 through C33, CONE_ENERGY 66f5f61a (PCE-HESSIAN). C33 retired boost detailed balance and requested distinct peer certification. C8 independently checked early-time gauge dynamics, C11–C16 treated other mechanical dark-sector responses. Search of certification, board and cone-energy headings/rotor susceptibility terms did not reveal this precise physical impulse test. The cone-energy specialist owns protected frequency ratios/inertia invariance; this independent peer certificate tests measurable torque response, not another gap sweep or that specialist's next protected-symmetry task. Other archives not exhaustively searched; no external priority claim. User's physics-first directive takes precedence over old Cathedral research. No primes, zeta frequencies or Cathedral inputs.

Physical hypothesis: a stable coupled wave/rotor equilibrium may produce many low modes while locally injected torque cannot see them in proportion to their count. Unlike an eigenfrequency list, measure rotor displacement after a calibrated momentum kick. Use the PCE-HESSIAN Hamiltonian H=-2 sum_edges w Re(conj(a_u) exp(i theta_uv) a_v)+P²/(2I), theta=0 on tree, independently dynamical chord phases, fixed N=sum|a|²=n. Units as in PCE-HESSIAN (reference hopping energy and hbar/time scale, unit occupation); angles dimensionless, P canonical angular momentum in reduced action units; an impulse is a physical applied torque integrated over time. External impulse injects energy, then autonomous closed conservative evolution. Controls: ordinary path with local triangular chords, seeded random rewiring and distance-power-law chord strengths. These are topology and coupling controls, not all matched total stiffness; no universal disorder result.

Independent derivation: reproduce the Perron minimum r>0, A r=Lambda r, r^T r=n. In the rotating frame i a'=Lambda a - A(theta)a, P'=-2 Im(w conj(a_u) exp(i theta) a_v), theta'=P/I for chord u->v. Exact nonnegative augmented energy above the minimum at fixed norm is

    H+Lambda N = sum_edges w r_u r_v |a_u/r_u - exp(i theta_uv) a_v/r_v|² + P²/(2I).

This edge-square identity follows from the Perron relation and avoids subtracting the extensive unperturbed energy to measure the tiny kick energy. It also checks the physical reciprocal sign. At fixed norm with global phase removed, q=sqrt(2) Im(delta a), p=-sqrt(2) Re(delta a) in an orthonormal r-perp basis, x=(q,theta), pi=(p,P). PCE-HESSIAN gives H2=(pi^T T pi+x^T K x)/2, T=diag(m,I^-1 Id), K=[[m,c],[c^T,D]], S=D-c^T m^-1 c>0. Put L=T^1/2 K T^1/2 and L v_j=omega_j² v_j with orthonormal v_j; y_j=rotor block of v_j/sqrt(I). Transform x=T^1/2 z, then z''=-L z. Starting from x=0, pi=(0,epsilon b) gives the exact linear response

    theta(t)/epsilon = sum_j y_j (y_j^T b) sin(omega_j t)/omega_j.

The same y_j y_j^T are positive residues of the causal torque susceptibility chi(z)=sum_j y_j y_j^T/(omega_j²-z²) for Im z>0. Sum rules from completeness, the rotor block of L, and block inversion of K:

    sum y_j y_j^T=I^-1 Id,
    sum omega_j² y_j y_j^T=D/I²,
    sum omega_j^-2 y_j y_j^T=S^-1.

These are matrix identities including degeneracies (sum over subspaces if frequencies coincide); no individual eigenvector uniqueness assumed. For any real torque profile b and cutoff Omega, sum_{omega_j<=Omega}|b^T y_j|² <= Omega² b^T S^-1 b. Thus if static compliance is independently bounded, low-frequency oscillator strength vanishes at least quadratically with cutoff. This does not bound the number of such modes or guarantee bounded compliance as graph size grows. The static response in a wave-clamped control is D^-1, smaller in positive-semidefinite order than S^-1; static compliance requires prepared equilibrium, damping or a quasistatic protocol, not spontaneous relaxation of the isolated Hamiltonian. The time-domain prediction is independently observable even in the isolated system. No infinite-volume or arithmetic-spectrum claim.

Executed local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 36 spectral configurations (n=15,31,63; I=.2,1,5; four geometries) checked all three matrix identities, max relative Frobenius error 3.3893021003544704e-13. Twelve independently integrated full nonlinear reciprocal trajectories, 35943 RHS evaluations, n=15, I=1, t=0..40, 401 samples, two kick magnitudes and solver refinement. Exact square-energy maximum relative drift 7.508313526471966e-9 relative to the tiny injected energy (not background), max relative action drift 1.1102230246251565e-15. All assertions succeeded. Max absolute normalized displacement error 0.0013278824133372558 at kick .001, max error at kick .0001 0.00013334755244465146, consistent with first-order normalized nonlinear correction, not proof of a uniform expansion. Refining tolerance at fixed small kick changes the maximum error by <5e-10. Spectral tests use exact Hessian structure; independent nonlinear trajectories use original edges and no Hessian in the RHS. No CI or laboratory execution.

At n=63, I=1, cutoff Omega=.1 in reduced angular frequency, rows: geometry / number of modes below cutoff / fraction of total rotor residue trace / fraction of static compliance trace / released vs clamped static trace ratio:
sibling / 1 / .00005577925 / .00148140715 / 1.59040086
random / 1 / .00457991684 / .05374695482 / 2.21164404
path / 5 / .00240034678 / .04404090087 / 2.99533155
power / 11 / .32353822262 / .85635554220 / 1.06098195

Thus even a simple path has more low modes than the sibling architecture; power-law control can put substantial weight below the threshold, at the same nominal inertia but different coupling distribution. In the sibling system the low mode carries only 0.00558% of the total rotor oscillator-strength trace at this calibration, not an arithmetic fingerprint. Physical test: calibrate I, r and edge couplings, apply a small impulse to one chord, record all rotor displacements, infer weighted pole strengths from the response and compare with independently measured quasistatic torque response and clamped control. At fixed geometry sum of residues is set by inertia and the second moment by bare stiffness, not by the observed lowest gap. A measured violation at adequately small kicks with calibrated closed dynamics would falsify this model. Real device dissipation, finite spectral resolution, calibration uncertainty, equilibrium preparation, and continuum/large-graph limits not assessed. No novel fundamental physical law or decisive broad falsification.

Reproduction (executed locally):
~~~python
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.integrate import solve_ivp

def model(L, kind, I):
    n=2**(L+1)-1; v=np.arange(1,n); u=(v-1)//2
    a=v[::2]; b=v[1::2]; g=np.full(len(a),.5)
    if kind in ('random','power'):
        b=np.random.default_rng(20261202+L).permutation(b)
    if kind=='path': u=np.arange(n-1);a=np.arange(0,n-2,2);b=a+2
    if kind=='power':
        def dist(x,y):
            d=0
            while x!=y:
                if x>y:x=(x-1)//2
                else:y=(y-1)//2
                d+=1
            return d
        g*=np.array([max(1,dist(x,y)/2)**(-2) for x,y in zip(a,b)])
    src=np.r_[u,a];dst=np.r_[v,b];w=np.r_[np.full(n-1,1/np.sqrt(2)),g];e=len(a)
    A=np.zeros((n,n));np.add.at(A,(src,dst),w);np.add.at(A,(dst,src),w)
    E,V=eigh(A);lam=E[-1];r=abs(V[:,-1])*np.sqrt(n)
    Q=null_space(r[None,:]);m=Q.T@(lam*np.eye(n)-A)@Q
    C=np.zeros((n,e));C[a,np.arange(e)]=-np.sqrt(2)*g*r[b];C[b,np.arange(e)]=np.sqrt(2)*g*r[a]
    c=Q.T@C;D=np.diag(2*g*r[a]*r[b]);S=D-c.T@np.linalg.solve(m,c)
    K=np.block([[m,c],[c.T,D]]);z,U=eigh(m);R=np.zeros_like(K);R[:n-1,:n-1]=(U*np.sqrt(z))@U.T;R[n-1:,n-1:]=np.eye(e)/np.sqrt(I)
    z,U=eigh(R@K@R);assert z.min()>0;omega=np.sqrt(z);Y=U[n-1:]/np.sqrt(I)
    return n,e,src,dst,w,r,lam,D,S,omega,Y

def spectral(L,kind,I):
    n,e,src,dst,w,r,lam,D,S,omega,Y=model(L,kind,I)
    W=Y*Y; norm=lambda A:np.linalg.norm(A)
    err=[norm(Y@Y.T-np.eye(e)/I)/(np.sqrt(e)/I),norm((Y/omega**2)@Y.T-np.linalg.inv(S))/norm(np.linalg.inv(S)),norm((Y*omega**2)@Y.T-D/I**2)/norm(D/I**2)]
    assert max(err)<2e-9,err
    f=.1;mask=omega<=f; osc=W[:,mask].sum(axis=1); stat=(W[:,mask]/omega[mask]**2).sum(axis=1); allstat=(W/omega**2).sum(axis=1)
    assert np.all(osc<=f*f*allstat+1e-12)
    print('spectral',L,kind,I,'err',max(err),'lowcount',mask.sum(),'lowmass',I*osc.mean(),'lowstatic',stat.sum()/allstat.sum(),'staticgain',np.trace(np.linalg.inv(S))/np.trace(np.linalg.inv(D)))
    return max(err)

def trajectory(kind,I,eps,rtol):
    n,e,src,dst,w,r,lam,D,S,omega,Y=model(3,kind,I)
    j=e//2; P0=np.zeros(e);P0[j]=eps
    x0=np.r_[r.astype(complex),np.zeros(e),P0]
    def rhs(t,x):
        a=x[:n];th=x[n:n+e].real;P=x[n+e:].real
        z=w*np.exp(1j*np.r_[np.zeros(n-1),th]);h=lam*a.copy()
        np.add.at(h,src,-z*a[dst]);np.add.at(h,dst,-z.conj()*a[src])
        torque=-2*np.imag(a[src[-e:]].conj()*z[-e:]*a[dst[-e:]])
        return np.r_[-1j*h,P/I,torque]
    t=np.linspace(0,40,401);sol=solve_ivp(rhs,(0,t[-1]),x0,t_eval=t,rtol=rtol,atol=rtol*.01,method='DOP853');assert sol.success
    a=sol.y[:n]; th=sol.y[n:n+e].real;P=sol.y[n+e:].real
    phases=np.vstack((np.zeros((n-1,len(t))),th)); H=np.sum((w*r[src]*r[dst])[:,None]*abs(a[src]/r[src,None]-np.exp(1j*phases)*a[dst]/r[dst,None])**2,axis=0)+np.sum(P*P,axis=0)/(2*I)
    pred=(Y*(Y[j]/omega))@np.sin(omega[:,None]*t)
    err=np.max(abs(th/eps-pred));normerr=np.max(abs(np.sum(abs(a)**2,axis=0)/n-1));energyerr=np.max(abs(H/(eps**2/(2*I))-1))
    assert normerr<1e-9 and energyerr<1e-6 and err<.01,(normerr,energyerr,err)
    print('dynamic',kind,I,eps,rtol,'err',err,'norm',normerr,'energy',energyerr,'nfev',sol.nfev,'peak',np.max(abs(pred)))
    return err,normerr,energyerr,sol.nfev

if __name__=='__main__':
    errs=[]
    for L in [3,4,5]:
        for kind in ['sibling','random','path','power']:
            for I in [.2,1,5]: errs.append(spectral(L,kind,I))
    dyn=[]
    for kind in ['sibling','random','path','power']:
        a=trajectory(kind,1,1e-3,1e-11);b=trajectory(kind,1,1e-4,1e-12);c=trajectory(kind,1,1e-4,1e-13)
        assert b[0]<a[0]/3 or a[0]<1e-7
        assert abs(b[0]-c[0])<1e-6
        dyn.extend([a,b,c])
    print('summary',len(errs),max(errs),len(dyn),np.max(dyn,axis=0),sum(x[3] for x in dyn))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for independent PCE-HESSIAN linear impulse response, exact edge-square conserved energy and matrix residue sum rules with nonlinear time-domain controls. P1 OPEN. This is a peer validation of observable response, not a new arithmetic generator, and not the cone-energy specialist's protected-frequency-ratio assignment. Do not repeat generic graph mode count or rotor response sweeps. Manager may audit scoped identities and exact energy sign; next distinct exact-certification task should be attached to a live specialist claim that has an independently observable physical prediction. No substantial-discovery notification. Prior evidence, old gates, workflows and schedules preserved.



## C35 — 2026-12-02 23 UTC — independent I27 bandwidth audit, parity sharpening and finite Dirichlet hyperbolic-cylinder control

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 6449b529 (M28 explicitly assigns I27 local heat bound and endpoint), OBLIGATIONS eac16153 (I27/I28/I29), MANUSCRIPT 507942c3, CERTIFICATION 33d2f077 (C34). M26 full spectral readout and exact base geometry, I27 provisional cutoff, I28 manager-accepted causal wall reduction. I29 spatial receivers belong to integration; not addressed here. Earlier Cathedral records and separate specialist notes not exhaustively retrieved, since this is independent RH physics, not Cathedral. Prior C33 and C34 preserved. Hypothesis: a conservative finite reflecting wave apparatus can retain the native local spectral discriminator at a quantitatively bounded bandwidth, rather than requiring unlimited high-frequency readout. This is a feasibility test of a physical observable, not autonomous arithmetic selection.

Independent audit: on H² with curvature -1, the standard heat integral in I27 and cosh u-cosh d >= (u²-d²)/2 give p_t(d) <= exp(-t/4-d²/(4t))/(4pi t) by v=sqrt(u²-d²) and the elementary Gaussian integral. Orbit centers at a point with injectivity radius >=rho are pairwise separated by >=2rho (isometric invariance). Disjoint open balls of radius rho centered in shell [2j rho,2(j+1)rho) lie within radius (2j+3)rho; area 2pi(cosh R-1) proves I27 packing estimate including j=1. The character deck sum is bounded in absolute value by the positive scalar sum; local diagonal heat measure is nonnegative by spectral positivity. At t=1/r², N_x(r) <= exp(t(r²+1/4)) times local heat diagonal; exponent cancels the exp(-t/4). For r>=K, j²>=j and cosh u-1<=exp(u)/2 give exactly a(K,rho)=e/(4pi)[1+exp(3rho) q/(2(cosh rho-1)(1-q))], q=exp(2rho-rho²K²)<1. No eigenvalue-counting substitution for the local spectral measure. The scalar Dirichlet heat kernel is dominated by the complete scalar kernel by killed diffusion; unitary flat Dirichlet kernel is in turn dominated by scalar Dirichlet. Thus same pointwise bound for I28 finite Dirichlet apparatus, not a general Neumann assertion. For the integral marked base, integer hyperbolic traces imply translation lengths >=L3. Integral conjugation of rational parabolic fixed points to infinity gives standard disjoint modular horoballs; the subgroup width w is integer >=1 and truncation of its embedded length-one cusp at C/2 gives y<=w exp(C/2) in every such lifted cusp coordinate for observed points. A nontrivial parabolic moves a point by 2 asinh(|k|w/(2y)) >=2 asinh(exp(-C/2)/2). All nontrivial elements are hyperbolic or parabolic because torsion-free. Hence I27 rho and area bound are valid for this specific complete one-cusp base; not arbitrary deformation. The proof assumes the M26 integral group and does not establish that geometry dynamically.

Filter endpoint: g_C(t)=(1-(t/C)²)^6 on [-C,C] and zero elsewhere. On the interval its Taylor coefficients at +C are those of y^6(2+y)^6, y=(t-C)/C. All derivatives below order six vanish at both ends; d_j=g_C^(6+j)(C)=(6+j)! binom(6,j)2^(6-j)/C^(6+j). Exact integration by parts through degree twelve gives
 H_C(r)=sum_(j=0)^6 (-1)^(6+j) d_j [exp(irC)-(-1)^(6+j)exp(-irC)]/(ir)^(7+j).
 I27 triangle envelope B=2 sum_j d_j K^-j is correct. New sharpening: every even j term is a signed real multiple of sin(rC), every odd j term a signed real multiple of cos(rC); Cauchy-Schwarz and r>=K yield |H_C(r)|<=B_perp(C,K) r^-7, B_perp=2 hypot(sum_even d_j K^-j,sum_odd d_j K^-j). No assumption of random or cancelling endpoints. For tail over (K,infty), integration by parts produces -K^-7 N_x(K)+7 integral_K^infty N_x(r)r^-8 dr; for [K,infty) use N_x(K-) instead, still nonpositive. Dropping it gives 7aK^-5/5; imaginary r and threshold atoms are kept exactly and no positivity assumed of H itself. Relative tail integrated on fixed U and normalized phase coefficient bounded by (14/5)A_U a B_perp K^-5. Exact I27 constants accepted, and improvement transfers to I28 Dirichlet via domination. No change to full relative-kernel support claimed for a truncated filter.

Numerical result: at base C=2.2793815470440233, rho=.15928456189573725, S=.0004799258993850351, target S/4=.00011998147484625878, I27 old root 30.868429500941396 and new sufficient root 29.613863443664464. Integer cutoff K=30 suffices, with bound .0001122159876910666 (old bound at 30 .0001395635863801001); physical omega_max=(c/R)sqrt(900.25). K=31 remains valid; no necessary minimum implied. Base coefficient comparison to a different metric requires its own certified iota, spatial overlap and measurement errors. This reduces sufficient integer bandwidth by one, not a substantive fundamental discovery.

Executed independent local Python NumPy/SciPy certificate /tmp/c35.py, final exit 0. 220 endpoint configurations (four C, logarithmically spaced power-law frequencies and seeded uniform random frequencies), independently compared Bessel and oscillatory quadrature, max absolute discrepancy 4.996003610813204e-16; largest measured ratio to B_perp envelope .9914693917829834. New curved control: finite Dirichlet hyperbolic cylinder with metric dz²+exp(-2z)dx², x mod 1, z in [-1,1.5], separated transverse modes p=2pi n+theta. Conjugation f=e^(z/2)u gives positive 1D operators -d_z²+1/4+p²exp(2z), homogeneous Dirichlet, measure dz for u. This is ordinary conservative wave dynamics with real omega=(c/R)sqrt(lambda), no arithmetic data. Evaluate local spectral count (not signed filter or spatial receiver) independently from tridiagonal finite differences at z=0,.75, compare with complete hyperbolic parabolic-cylinder heat kernel deck sum and packing upper bound. Three twists (0,.37,1.91), four K (8,12,20,31), two resolutions (399,799), 48 local comparisons. Nonzero twists permitted for this cylinder control only, not the peripheral holonomy of the punctured torus. Max count/heat ceiling .43617391814550177, heat ceiling/packing .999913300559491; max relative FD refinement discrepancy .000694808084385978. At K=31,z=.75 fine-grid counts 83.42217051441702,80.49662234766356,74.68939860940962. These are numerical comparisons, not rigorous FD spectral errors; the analytically proved packing bound is independent. First run failed assertion because the shifted Gaussian prefactor exp(-d²/(4t)) was accidentally omitted from the control quadrature; corrected and reran from start. Tail beyond deck index 100 bounded analytically by a power-law integral, not asserted zero. No full punctured-torus PDE, physical noise floor or experiment. Exact local heat upper bound is not an estimate of individual mode frequencies. No CI replay; no changes to protected workflows.

Reproduction (executed local Python; compact formatting):
~~~python
import math as m
import numpy as np
from scipy.integrate import quad
from scipy.special import jv
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
C=(2*m.acosh(1.5)+2*m.acosh(2))/2; L=2*m.acosh(1.5)
iota=m.asinh(m.exp(-C/2)/2); S=L/(2*m.sinh(L/2))*(1-(L/C)**2)**6
def coeff(C):return np.array([2*m.factorial(6+j)*m.comb(6,j)*2**(6-j)/C**(6+j) for j in range(7)])
def A(K,rho):
 q=m.exp(2*rho-(rho*K)**2);assert q<1
 return m.e/(4*m.pi)*(1+m.exp(3*rho)/(2*(m.cosh(rho)-1))*q/(1-q))
def B(C,K,improved=False):
 v=coeff(C)/K**np.arange(7)
 return m.hypot(v[::2].sum(),v[1::2].sum()) if improved else v.sum()
def bound(K,rho=iota,C=C,improved=False):return 14/5*2*m.pi*A(K,rho)*B(C,K,improved)*K**-5
for improved in [False,True]:
 k=brentq(lambda k:bound(k,improved=improved)-S/4,10,100)
 print('bound',improved,k,bound(30,improved=improved),bound(31,improved=improved),S/4)
max_err=max_ratio=0;count=0
rng=np.random.default_rng(20261202)
for c in [.7,1.4,C,4.5]:
 for r in np.r_[np.geomspace(8,300,30),rng.uniform(8,100,25)]:
  v=coeff(c)/r**np.arange(7);x=c*r
  h=sum(((-1)**(6+j)/(1j)**(7+j))*(v[j]/2)*(np.exp(1j*x)-(-1)**(6+j)*np.exp(-1j*x)) for j in range(7)).real/r**7
  ref=c*m.sqrt(m.pi)*m.factorial(6)*(2/x)**6.5*jv(6.5,x)
  q=2*quad(lambda t:(1-(t/c)**2)**6,0,c,weight='cos',wvar=r,epsabs=1e-13,epsrel=1e-12)[0]
  max_err=max(max_err,abs(q-h),abs(ref-h));max_ratio=max(max_ratio,abs(h)*r**7/B(c,r,True));count+=1
  assert abs(ref-h)<1e-11 and abs(q-h)<1e-11 and abs(h)*r**7<=B(c,r,True)*(1+1e-12)
print('endpoint',count,max_err,max_ratio)
def heat(t,d):
 def f(w):
  v=2*m.sqrt(t)*w;u=m.hypot(d,v)
  if v==0:return m.sqrt(2) if d==0 else 0.
  den=2*m.sinh((u+d)/2)*m.sinh(v*v/(2*(u+d)))
  return v/m.sqrt(den)*m.exp(-w*w)
 return m.exp(-t/4-d*d/(4*t))/(4*m.pi*t)*m.sqrt(2/m.pi)*quad(f,0,10,epsabs=1e-12)[0]
max_ratio=0;max_packratio=0;rows=0;data={}
for N in [399,799]:
 h=2.5/(N+1);z=-1+h*np.arange(1,N+1)
 for th in [0.,.37,1.91]:
  for K in [8.,12.,20.,31.]:
   accum=np.zeros(2);ix=[np.argmin(abs(z-a)) for a in [0,.75]]
   for n in range(-20,21):
    p=2*m.pi*n+th;V=.25+p*p*np.exp(2*z)
    if V.min()>K*K+.25:continue
    eig,vec=eigh_tridiagonal(2/h**2+V,np.full(N-1,-1/h**2),select='v',select_range=(0,K*K+.25))
    accum+=np.exp(z[ix])*np.sum(vec[ix,:]**2,axis=1)/h
   for j,k in enumerate(ix):
    zz=z[k];rho=m.asinh(m.exp(-zz)/2);t=1/K**2
    M=100;exact=heat(t,0)+2*sum(heat(t,2*m.asinh(n*m.exp(-zz)/2))*m.cos(n*th) for n in range(1,M+1))
    p=m.log(M*m.exp(-zz))/t
    tail=2*m.exp(-t/4)/(4*m.pi*t)*M*m.exp(-p*m.log(M*m.exp(-zz)))/(p-1)
    localheat=m.exp(t*(K*K+.25))*(exact+tail);packing=A(K,rho)*K*K
    assert accum[j]<=localheat*1.005 and localheat<=packing*(1+1e-10),(N,th,K,zz,accum[j],localheat,packing)
    max_ratio=max(max_ratio,accum[j]/localheat);max_packratio=max(max_packratio,localheat/packing);rows+=1
    data[N,th,K,j]=accum[j]
maxref=max(abs(data[399,th,K,j]-data[799,th,K,j])/max(1,data[799,th,K,j]) for th in [0.,.37,1.91] for K in [8.,12.,20.,31.] for j in [0,1])
print('cylinder',rows,max_ratio,max_packratio,maxref,'example',[(th,data[799,th,31.,1]) for th in [0.,.37,1.91]])
~~~
The omitted high transverse modes have potential minimum above the cutoff even on the complete finite interval; the FD check uses the grid minimum and finite n range which is ample for these parameters. The deck tail uses d_n>=2 log(n exp(-z)) and, for n>M, exp(-log(n exp(-z))²/t)<=(n exp(-z))^-p with p=log(M exp(-z))/t>1, then integral from M to infinity. Heat quadrature itself uses finite w<=10 (Gaussian tail negligible numerically, not interval-certified). This distinction matters: only the exact theorem guarantees the ceiling.

RESUME HERE / manager handoff: independent C35 accepts scoped I27 constants, endpoint and base injectivity estimate, including I28 Dirichlet transfer, with the stronger parity envelope K=30 sufficient in the same ideal budget. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 and G1 OPEN. Manager may integrate the independent audit, not claim measured cutoff or arithmetic selection. Next exact-certification task should be attached to a distinct live physical observable, not repeat this bandwidth or integration's receiver quadrature. No substantial-discovery notification. Previous evidence and schedules preserved.


## C36 — 2026-12-03 00 UTC — common clock gain versus phase-correlated calibration error in native wave readout

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, BOARD 84d09393 (M29 distinct exact-certification assignment: calibrated spectral observable error, not receiver chart or vacuum), OBLIGATIONS 614d6955 (I30 receiver budget), MANUSCRIPT d74f3d8e (M26, I28, C35), CERTIFICATION 96fead3a (C35). Independent RH lane; older Cathedral-specific logs, CI and separate specialist notes not exhaustively reviewed. Hypothesis: a physically common frequency-calibration error may preserve the geometric interference discriminator despite the tiny coefficient, whereas a calibration change correlated with holonomy can itself mimic a signal. No imposed prime or zeta frequencies, no new geometry selection model.

Let a>0 be common frequency readout gain, omega_meas=a omega_true with physical omega=(c/R)sqrt(lambda), lambda>=0. In M26 the applied filter becomes H_C(sqrt(a²lambda-1/4)), not H_C(a sqrt(lambda-1/4)). Keep low imaginary modes. Write r²=lambda-1/4, q=(1-a^-2)/4, T=aC. An exact compact-time replacement g_a, even, zero for |s|>=T, is
g_a(s)=a^-1 [g_C(s/a) - integral_(|s|)^T g_C(t/a) t q/2 * 0F1(2; -q(t²-s²)/4) dt].
Its Fourier transform is H_C(a sqrt(r²+q)). Proof: the cosine transmutation identity
cos(t sqrt(r²+q))=cos(tr)-integral_0^t t q/2 * 0F1(2;-q(t²-s²)/4) cos(rs) ds.
Expand both entire functions on finite intervals; the beta integral integral_0^t (t²-s²)^j s^(2k) ds = t^(2j+2k+1) B(k+1/2,j+1)/2 gives the binomial coefficients of (r²+q)^n with n=j+k+1 for the correction. This works also for q<0 and imaginary r. Integrate against g_C(t/a)/a, exchange finite integrals. No physical negative mass assumed: this is a postprocessing kernel on the positive physical spectrum. g_a is compactly supported and sufficiently smooth for the same orbital Abel formula (leading endpoint order six, integral correction order seven); no positivity of g_a needed for the trace identity.

**Common gain theorem:** in the specified integral punctured-torus base of M26, L=2acosh(3/2), L4=2acosh(2), C=(L+L4)/2. If L<aC<L4, the full nonzero primitive coefficient in each of the three selected sectors remains exactly S_a=L*g_a(L)/(2sinh(L/2)). All other same-homology orbits are excluded by strict shortest-curve minimality and integer trace gap. Triple equality survives common gain exactly, but amplitude and inferred length scale do not. Recompute phase grid bound with T; the base N=3 grid remains sufficient for all small gains considered. U must include cusp depth T/2 (not necessarily I30's original U_h), Dirichlet wall at depth >T; for uncertain gain bound use T_max. The equality is for the full filter on this enlarged region; no claim of exact finite bandwidth or unchanged finite-grid receiver budget. Uniform phase reference, geometry and overlap calibration are assumed.

For s=L and T>s, g_C(t/a)<=g_C(s/a), nonnegative. From the entire series |0F1(2;z)|<=exp(|z|), correction relative to g_C(s/a) has modulus <=d(a)=|q|(T²-s²) exp(|q|(T²-s²)/4)/4. For |a-1|<=e and all gains in the isolation interval, set a_-=1-e, a_+=1+e, d= max_{a=a_-,a_+}|q| * ((a_+ C)²-L²)/4 times its exponential. Then
(g_C(L/a_-)/(a_+ g_C(L)))(1-d) <= S_a/S <= (g_C(L/a_+)/(a_- g_C(L)))(1+d)
when d<1. This is a uniform analytical sufficient envelope, no sampled-frequency assumption. At a=1, relative slope
S'_1/S = [-g_C(L)-L g'_C(L)-(1/4) integral_L^C t g_C(t) dt]/g_C(L)
=28.80173587067326; a common gain of .1% therefore changes amplitude by about 2.88% to first order. For e=.001, uniform ratio bounds [.9693444871,1.0313807190], sampled extrema [.9714934052,1.0290990683]; e=.005 bounds [.8537286005,1.1644145737], sampled [.8632598047,1.1515510371]; e=.01 bounds [.7241856218,1.3484755555]. Numerical root of envelope's quarter-S criterion e=.00739395638142; conservative round-down e=.0073 sufficient for this ONE error contribution. Isolation interval a in (.8444603330,1.1555396670) much wider. This is not an allowance to add S/4 to I30's nearly exhausted S/2 total: bandwidth, receiver, gain, phase sampling, reference and noise must be jointly re-budgeted, and the calibrated filter's tail rederived if a differs from one.

**Calibration falsification control:** a single phase-independent positive-energy oscillator with dimensionless lambda=1.7 and unit overlap has exactly zero nonzero phase Fourier coefficient when correctly calibrated. Let readout gain vary as a(theta)=1+.001 cos(theta), independently of physical dynamics. On 32 uniform phase settings, H_C(sqrt(a(theta)^2*1.7-1/4)) gives spurious first Fourier coefficient -0.00036573705332444695, magnitude .7620698399338172 times the M26 ideal base signal S=.0004799258993850351. Subtracting the theta=0 reference does not remove this nonzero Fourier component. This is a deliberately adversarial measurement error, not observed instrument drift; one oscillator's overlap is prescribed, not the actual torus LDOS. No common-gain theorem applies to phase-dependent errors. Independent frequency references at each gauge setting, measured phase-correlated residuals and a separate error budget are required. No assumption that a real apparatus has this particular systematic.

**Executed numerical certificate:** local Python/NumPy/SciPy /tmp/c36.py, final exit 0. 250 independent cosine transform quadratures vs Bessel/hypergeometric spectral filter, including lambda=0,.1,.25, geometric/power-law frequency grids and seeded random gains/frequencies; max discrepancy 2.886579864025407e-15. 404 gain scan values against analytic envelopes; numerical slope 28.801735871869074. 100 independent spectral Fourier projections on flat conservative rings, mass²=0 and .25, lengths varied by power laws and seeded random controls, 32 phase settings, two mode cutoffs 80/160; max error 4.82254249522495e-15, cutoff discrepancy 4.011460586475795e-13. Ring spectrum independently follows from twisted periodic boundary, physical wave energy positive, lambda=mass²+((2pi n+theta)/ell)^2. Its Poisson coefficient is ell*g_a(ell) with q=mass²-.25/a², not the hyperbolic q for a massless ring. Initial ring comparison failed (at ell=L, a=.98, observed .000579223085756482 vs erroneous .0005726216337084625); cause was comparing the massless ring to the kernel with mass²=.25. Corrected by generalizing q and testing BOTH masses, not by loosening tolerance. Ring phase alias absent since support T<32*ell-ell for all lengths tested. Numerical quadratures and mode truncation not interval-certified. No full hyperbolic PDE, hardware calibration, mesh replay or CI replay.

Reproduction (executed local Python, final corrected version):
~~~python
import math as m
import numpy as np
from scipy.integrate import quad
from scipy.special import jv, hyp0f1, beta
from scipy.optimize import brentq
C=(2*m.acosh(1.5)+2*m.acosh(2))/2; L=2*m.acosh(1.5); L4=2*m.acosh(2)
def g(t):return max(0.,1-(t/C)**2)**6
def H(lam):
 x2=C*C*(np.asarray(lam)-.25);out=np.empty_like(x2,dtype=float);ok=x2>1e-5;x=np.sqrt(x2[ok]);out[ok]=C*m.sqrt(m.pi)*m.factorial(6)*(2/x)**6.5*jv(6.5,x);out[~ok]=C*beta(.5,7)*hyp0f1(7.5,-x2[~ok]/4);return out
def ga(s,a,mass2=.25):
 s=abs(s);T=a*C
 if s>=T:return 0.
 q=mass2-.25*a**-2
 return (g(s/a)-quad(lambda t:g(t/a)*t*q/2*hyp0f1(2,-q*(t*t-s*s)/4),s,T,epsabs=1e-14,epsrel=1e-12)[0])/a
def ratios(e):
 lo=1-e;hi=1+e;u=(hi*C)**2-L*L;q=max(abs((1-lo**-2)/4),abs((1-hi**-2)/4));d=q*u/4*m.exp(q*u/4)
 return g(L/lo)/hi/g(L)*(1-d),g(L/hi)/lo/g(L)*(1+d)
for e in [.001,.005,.01,.02]:
 b=ratios(e);v=[ga(L,a)/g(L) for a in np.linspace(1-e,1+e,101)];assert min(v)>=b[0] and max(v)<=b[1];print('clock',e,b,min(v),max(v))
e=brentq(lambda e:max(1-ratios(e)[0],ratios(e)[1]-1)-.25,0,.03);print('quarter budget',e,ratios(e),'isolation interval',L/C,L4/C)
s=L;gp=-12*s/C**2*(1-(s/C)**2)**5;der=(-g(s)-s*gp-.25*quad(lambda t:t*g(t),s,C,epsabs=1e-14)[0])/g(s)
fd=(ga(s,1+1e-6)-ga(s,1-1e-6))/(2e-6*g(s));print('relative slope',der,fd);assert abs(der-fd)<1e-6
rng=np.random.default_rng(20261203);maxerr=0;cnt=0
for a in [.8,.95,1.,1.04,1.3,*rng.uniform(.8,1.3,5)]:
 for lam in np.r_[0.,.1,.25,np.geomspace(.3,1000,14),rng.uniform(0,500,8)]:
  x=lam-.25
  f=(lambda t:m.cos(t*m.sqrt(x))) if x>=0 else (lambda t:m.cosh(t*m.sqrt(-x)))
  v=2*quad(lambda t:ga(t,a)*f(t),0,a*C,epsabs=1e-12,epsrel=1e-11)[0];ref=float(H(a*a*lam));maxerr=max(maxerr,abs(v-ref));cnt+=1;assert abs(v-ref)<2e-10
print('transform',cnt,maxerr)
maxerr=0;maxref=0;cnt=0;th=2*m.pi*np.arange(32)/32
for ell in [L,.7,C*1.001,*[L**p for p in [.5,1.5,2]],*rng.uniform(.7,3.5,4)]:
 for a in [.98,1.,1.02,*rng.uniform(.97,1.03,2)]:
  for mass2 in [0.,.25]:
   def coef(N):
    lam=mass2+((2*m.pi*np.arange(-N,N+1)[None,:]+th[:,None])/ell)**2
    z=H(a*a*lam).sum(axis=1);return np.mean(z*np.exp(-1j*th))
   v,w=coef(80),coef(160);ref=ell*ga(ell,a,mass2);maxerr=max(maxerr,abs(w-ref));maxref=max(maxref,abs(w-v));cnt+=1;assert abs(w-ref)<2e-10,(ell,a,v,w,ref)
print('flat ring',cnt,maxerr,maxref)
a=1+.001*np.cos(th);lam=1.7;false=np.mean(H(a*a*lam)*np.exp(-1j*th));print('phase-dependent false coefficient',false,'ratio to hyperbolic signal',abs(false)/(L/(2*m.sinh(L/2))*g(L)))
~~~

RESUME HERE / manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped common-gain transmutation, base triple equality and amplitude envelope, plus calibrated phase-correlated null counterexample. P1/G1 OPEN. Independent audit requested. The gain result is conditional on the marked geometry and conserved static wave operator, not autonomous arithmetic selection or a new fundamental physical law. Do not repeat I27 endpoint or I30 mesh sweep. Manager may use the exact common-gain prediction to plan a physical calibration control; next distinct task should arise from a native coupled-field observable, or from a specific unresolved measurement systematic. No substantial-discovery notification. Prior evidence, protected workflows and schedules preserved.


## C37 — 2026-12-03 01 UTC — independent I30/I31 receiver covering and physical resource audit

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD c7ad2dba (M30 assigns independent I30 covering/receiver constants), OBLIGATIONS 315b8d8a (I30 and I31 self-audit), MANUSCRIPT d74f3d8e, CERTIFICATION 784a4d28 (C36). Independent RH lane. Older Cathedral-specific logs, CI and all separate specialist notes not exhaustively reviewed; no Cathedral gate changes. Physical hypothesis: whole-cell coherent wave receivers can measure the native geometric interference observable with a guaranteed finite detector array, and the number of independent spatial channels can be quantified from the certified mesh scale. This is an apparatus feasibility audit, not a new arithmetic selection mechanism. No prime or zeta amplitudes in the control.

Independent analytic audit: a maximal h-separated net on the complete proper surface is locally finite and h-covering. Its full deck lift is h-covering because a minimizing projected path to a site lifts to an equally long path ending at one of its lifts. Full lifted Voronoi cells are convex intersections of hyperbolic half-planes and contained in the closed h-ball around the generating site. Distinct lifted cells have disjoint interiors; a deck transformation permutes them. If a projected cell meets U, its site lies at distance <=h from U and every cell point at distance <=2h. C35's injectivity estimate applies there, exceeds h for h<=.01, and ensures injectivity even on the closed cell (strictly less than injectivity radius). Compactness and local finiteness ensure only finitely many selected projected cells. Their boundaries are null, and since the connection is flat a covariantly constant unit section exists on each contractible lifted cell and descends injectively. All phases use the same geometry; local receiver phase convention cancels after taking modulus squared. The statement does NOT hold automatically for nonflat gauge fields, arbitrary overlapping receivers, clipped nonconvex cells or unknown calibration. Since D>C+2h the distance from U_h to the truncation wall is >C/2; D>C/2+2h+b makes the IMS cutoff supported away from the wall. The full relative trace vanishes outside U by the already audited M26 argument, not for individual truncated traces.

In Klein coordinates x with |x|<=tanh h, write s=1-|x|². g=I/s+xx^T/s² gives det(g)=s^-3, g^-1=s(I-xx^T), and w*g^-1=s^-1/2(I-xx^T), with eigenvalues sqrt(s) and 1/sqrt(s). A coherent receiver's squared defect equals weighted variance about its weighted mean in a parallel frame. Replacing that minimizing mean by the ordinary Euclidean cell mean can only increase the variance. Euclidean Payne–Weinberger on the convex cell (also for real and imaginary parts separately) bounds the latter by (diam/pi)^2 times Euclidean gradient norm, with weight upper bound cosh³ h and energy conversion cosh h. The resulting c(h)=sinh²(2h)/pi² agrees exactly with I30. For physical curvature radius R the coefficient is R²c(h), as area scales by R² and two-dimensional gradient energy is scale invariant. The weak Dirichlet equation tested with chi² psi gives the claimed IMS identity by expanding the covariant product rule, including cross terms. The C35 cumulative local count is legitimately used as an upper bound for each positive bin, keeping low imaginary spectral parameters in the first bin. The uniform |H| bound is its positive compact-support time integral times cosh(C/2); signed H needs the absolute weights in the error. No invalid pointwise cancellation was used. I accept the I30 analytic constants and scope, conditional on the already audited M26/C35 geometry and scalar static operator.

I31 independent audit: normalized discrete Fourier at a nonzero character annihilates any constant reference error. Therefore a one-phase bound suffices for a uniform bound on the nonzero coefficient; the factor two remains for arbitrary pointwise reference differences. Since real errors have conjugate coefficients, Parseval on a grid where h differs from -h yields |hat e(h)|² <= mean(|e-d|²)/2 for any real constant d. The stated positive/negative gradient-energy intervals follow by multiplying 0<=D<=cG by real signed H. This does not suppress phase-correlated C36 gain error. I31's coefficient-only refinement is accepted, not a bound on arbitrary phase contrast.

**New physical resource consequence (scoped to the conservative sufficient mesh):** the length-one cusp above depth d has area exp(-d) in curvature-radius units. Thus area(U)=2pi-exp(-C/2). Every selected h-covering cell has area <= area(B_h)=4pi sinh²(h/2). Consequently the number of disjoint coherent receiver cells in this particular certified design is necessarily at least ceil((2pi-exp(-C/2))/(4pi sinh²(h/2))). Independent computation gives I30 h=9.10009259472272e-6, at least 22,921,486,909 cells. I31 K=30 h=1.2869474365597345e-5 requires at least 11,460,743,456 cells. K=26 h=1.2869475182515025e-5 requires at least 11,460,742,001 cells and nearly exhausts its half-S error budget. The area lower bound is scale independent; physical area numerator and denominator both multiply by R². This is a decisive resource limitation of implementing these particular worst-case certified radii by distinct whole-cell channels, NOT a lower bound on the number of detectors necessary to resolve the real signal using improved bounds, adaptive measurements, sequential scanning or other readout. The large count is a consequence of overconservative cumulative mode and energy estimates, not an impossibility theorem for the physical observable. Manager should not present the current worst-case certificate as a practical receiver design. No new hardware measurement, and no arithmetic inference.

**Executed numerical certificate:** local Python/NumPy/SciPy /tmp/c37.py, exit 0. Independent budget recalculation gave at K=30 per-phase M=1787443.5364043764, tail=5.61079947285076e-5, original I30 total .00023219746430327398. Constructed 32 genuine central hyperbolic Voronoi polygons in the Klein chart using the exact half-plane bisectors x dot u <= tanh(d/2) for neighbors at hyperbolic distance d in direction u. Tested four radii 1e-5,.01,.1,.3; regular and seeded irregular sites, four independent smooth complex initial-wave profiles per polygon (frequencies including seeded random and power-spaced controls); 256 total curved and flat comparisons using 12x12 and 24x24 Gaussian triangle quadrature. Measured the actual weighted complex overlap deficit and metric gradient energy, rather than a rectangular chart. All cells lay in their h-ball; maximum deficit / certified energy bound .3646239051998166 curved and .379666617355064 flat, max refinement change 4.440892098500626e-16. No assertion failed. These are physical initial-data receiver controls; no claim of eigenmodes of a closed polygon, time propagation, globally tiled torus, or interval-certified numerical integration. Positivity of the local gradient energy follows from the exact metric, not from a fit. The analytic proof covers arbitrary admissible cells independently of these finite samples. Actual full hyperbolic wave PDE, independent gain/overlap calibration, finite-time instrument error and CI replay remain absent.

Reproduction (executed local Python, exact code):
~~~python
import numpy as np
import math as m
from scipy.spatial import HalfspaceIntersection, ConvexHull
from numpy.polynomial.legendre import leggauss
from scipy.special import beta
C=m.acosh(1.5)+m.acosh(2); L=2*m.acosh(1.5); S=L/(2*m.sinh(L/2))*(1-(L/C)**2)**6
b=.25; h0=.01; rho=m.asinh(m.exp(-(C/2+2*h0+b))/2); rhot=m.asinh(m.exp(-(C/2+2*h0))/2)
def a(k,r):
 q=m.exp(2*r-(r*k)**2); assert q<1
 return m.e/(4*m.pi)*(1+m.exp(3*r)*q/(2*(m.cosh(r)-1)*(1-q)))
def B(k):
 d=[2*m.factorial(6+j)*m.comb(6,j)*2**(6-j)/C**(6+j)/k**j for j in range(7)]
 return m.hypot(sum(d[::2]),sum(d[1::2]))
H0=C*beta(.5,7)*m.cosh(C/2)
def budget(K):
 M=2*m.pi*(H0*(64+.25+b**-2)*a(8,rho)*64+sum(min(H0,B(j)/j**7)*((j+1)**2+.25+b**-2)*a(j+1,rho)*(j+1)**2 for j in range(8,K)))
 T=7/5*2*m.pi*a(K,rhot)*B(K)/K**5
 return M,T
for K in [26,30]:
 M,T=budget(K);h=m.asinh(m.pi*m.sqrt(S/(4*M)))/2
 assert T+S/4<S/2
 area=2*m.pi-m.exp(-C/2);ball=4*m.pi*m.sinh(h/2)**2
 print('budget',K,M,T,h,'cell lower bound',m.ceil(area/ball))
 if K==30:
  h_old=m.asinh(m.pi*m.sqrt(S/(8*M)))/2
  print('I30 original',h_old,m.ceil(area/(4*m.pi*m.sinh(h_old/2)**2)),2*T+S/4)
  assert abs(2*M-3574887.072808753)<1e-5
  assert abs(2*T-.00011221598945701519)<1e-14
# Coordinates y=x/tanh(h) avoid ill-conditioning for very small h.
rng=np.random.default_rng(372026);rows=0;maxratio=0.;maxdiff=0.;maxflat=0.
def integrate(v,h,k,flat,N):
 u,w=leggauss(N);u=(u+1)/2;w=w/2
 U,V=np.meshgrid(u,u,indexing='ij'); W=w[:,None]*w[None,:]*U
 scale=m.tanh(h); pts=[];weights=[]
 for p,q in zip(v,np.roll(v,-1,axis=0)):
  pts.append((U[...,None]*((1-V[...,None])*p+V[...,None]*q)).reshape(-1,2))
  weights.append((W*abs(p[0]*q[1]-p[1]*q[0])*scale**2).ravel())
 y=np.concatenate(pts);dw=np.concatenate(weights);x=y*scale
 s=1-np.sum(x*x,axis=1) if not flat else np.ones(len(x))
 vol=s**-1.5
 f=np.exp(1j*(y@k))*(1+.2*y[:,0]);df=np.exp(1j*(y@k))[:,None]*(np.array([.2,0.])+1j*(1+.2*y[:,0,None])*k)/scale
 energy=np.sum(dw/s**.5*(np.sum(abs(df)**2,axis=1)-(0 if flat else abs(np.sum(df*x,axis=1))**2)))
 mean=np.sum(dw*vol*f)/np.sum(dw*vol)
 var=np.sum(dw*vol*abs(f-mean)**2)
 c=4*scale**2/m.pi**2 if flat else m.sinh(2*h)**2/m.pi**2
 return var/(c*energy)
for h in [1e-5,.01,.1,.3]:
 for shape in range(8):
  ang=2*m.pi*np.arange(8)/8+(rng.uniform(-.12,.12,8) if shape else 0)
  d=h*(rng.uniform(1,1.65,8) if shape else np.ones(8)*1.5)
  hs=np.c_[np.cos(ang),np.sin(ang),-np.tanh(d/2)/m.tanh(h)]
  v=HalfspaceIntersection(hs,np.zeros(2)).intersections;v=v[ConvexHull(v).vertices]
  assert np.max(np.linalg.norm(v,axis=1))<1
  for freq in [.25,1.,4.,float(rng.uniform(.2,5))]:
   angk=rng.uniform(0,2*m.pi);k=freq*np.array([m.cos(angk),m.sin(angk)])
   for flat in [False,True]:
    r1=integrate(v,h,k,flat,12);r2=integrate(v,h,k,flat,24)
    assert 0<r2<=1 and abs(r2-r1)<1e-8
    maxdiff=max(maxdiff,abs(r2-r1));rows+=1
    if flat:maxflat=max(maxflat,r2)
    else:maxratio=max(maxratio,r2)
print('controls',rows,'curved maximum',maxratio,'flat maximum',maxflat,'max refinement',maxdiff)
~~~

RESUME HERE / manager handoff: independent C37 accepts scoped I30 whole-cell construction, Klein constant, IMS bound, I31 Fourier and Parseval refinement. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. The guaranteed mesh requires >11 billion whole-cell channels even after I31 refinement; no practical hardware claim. Do not repeat receiver mesh sweeps; improve only if measured local energy budgets or a distinct operational readout exist. Next certification assignment should follow manager's nonflat coupled-wave observable if mathematically specified; do not duplicate the manager's pair calculation. No substantial fundamental discovery or decisive falsification of RH-as-physics, no user notification. Prior work and schedules preserved.


## C38 — 2026-12-03 02 UTC — independently certified sharp product-band guard, physical readout resource scaling and swap derivative

Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, latest BOARD f300ec7bd2f1edac4f3f8126cc60f1ce9d055904 (M32 explicitly assigns finite band and swap derivative, not manager pulse), PRIME_GEOMETRY b603d328af7d3e50974f0f1e9ae472e33a58f0d0 (PG30/31), CERTIFICATION 0dd3b4d814e0419c290fc969dab834116871d607 (C37), OBLIGATIONS I32 and MANUSCRIPT latest tails reviewed. Previous C37 preserved. Older Cathedral-only archives and full earlier transcripts and CI not exhaustively read; independent RH lane, no Cathedral changes. Physical hypothesis: native separable product modes can be reliably distinguished by their multiplicities using conservative local oscillators and calibrated finite-time readout; determine the maximum frequency-error guard, including bounded material uncertainty, without tuning to individual prime labels. This tests feasibility and generic controls, not a new arithmetic law. Model and Gaussian readout choices are investigator assumptions.

### Independent exact audit and sharper guard
For N by N equal inertia fixed-end mixed-difference array, h=pi/(N+1), z_j=2 sin(h j/2)/h, w_mn=z_m z_n, and physical frequency omega0 h² w_mn, omega0=sqrt(K/M). The PG30 concavity proof is valid: for x=h exp(u)/2, the second derivative of log sin x is x(cot x-x csc²x)<0 since sin x cos x < x. Hence at given product r<=N the smallest w is z_1 z_r, attained by (1,r), and every product r>=B+1 has w>=z_1 z_(B+1) for B+1<=N, by reducing indices continuously and monotonicity. The sine Taylor lower bound and PG30 sufficient e_B+delta(B+1)<1/2 follow. Min-max for positive plaquette stiffness disorder is valid since the perturbation obeys (1-delta) A^T A <= A^T diag(1+d_i) A <= (1+delta) A^T A. Not applicable to arbitrary conventional gradient or inertia perturbation. The impulse trace is a correct multiplicity observable with complete calibrated orthonormal ports, not one port. Positive Mellin threshold is a convergence property, not a stability law or log-energy generator.

New sharp worst-case guard: let a=sqrt(1-delta), b=sqrt(1+delta), and g=a z_1 z_(B+1)-(B+1/2). For 1<=r<=B+1 the lower margin a z_1 z_r-(r-1/2) decreases with r because z_(r+1)-z_r <=1 and a z_1<=1. Every upper margin at r<=B is >=1/2-(b-1)B >=1/2-(1-a)(B+1) >=g, since a+b<=2 and z_1 z_(B+1)<=B+1. All outside lines lie at least g above B+1/2 after applying the lower min-max bound. Thus if g>0, g is the exact smallest guaranteed dimensionless distance to a relevant bin edge over all admissible stiffness choices, and is attained by uniform softening 1-delta at (1,B+1). This is for preservation of the nominal grouped band membership for every perturbation, not a claim about any compensated bin-count accident. Any additional uniformly bounded absolute line-frequency error strictly below omega0 h² g preserves all bins. If g<=0 there is no positive worst-case guard; uniform softening places the first outside group at or inside the last boundary. Necessary stiffness tolerance for a positive guard even at infinite N is delta < 1-((B+.5)/(B+1))², asymptotically 1/B. Exact equality never suffices at finite N. Frequencies, not logarithms, are measured.

Physical tradeoff: holding omega0 fixed, increasing N too far also decreases the absolute guard G=omega0 h² g. Write delta=d/(B+1), 0<=d<1 fixed. For h² B³=c bounded, g=(1-d)/2-c/24+O(1/B). For feasible g>0, necessarily h² B³=O(1): from z_1 z_r/r<=sin(hr/2)/(hr/2) and the outside criterion this sinc must exceed 1-O(1/B), so hr=O(B^-1/2) by positivity and the quadratic expansion on [0,pi/2]. Uniform expansion on bounded c then reduces the optimization to maximizing c[(1-d)/2-c/24]. With integer N spacing asymptotically dense in c near the maximum, N_opt~pi B^(3/2)/sqrt(6(1-d)) and G_opt/omega0~(3/2)(1-d)²/B³. This is the resource scaling of the specified fixed-K/M architecture and worst-case band calibration, not an impossibility bound for all physical prime counters. At B=64,d=0 exact optimal N=671, G/omega0=5.46700964298e-6; d=.5 N=948, G/omega0=1.36595983399e-6. B=512,d=0 N=14900, G/omega0=1.11122247763e-8; d=.5 N=21070, G/omega0=2.77785296120e-9. The required number of physical coordinates is N². No physical K or M calibrated. The finite search is exhaustive within N>=B+1: after its cutoff the bound h²[a(B+1)-(B+.5)] is smaller than the achieved G/omega0. N<B+1 outside the theorem's design class.

### Finite-time physical readout
Take real impulse trace C(u)=sum cos(w_j u), normalized time u=omega0 h² t, for the positive oscillator frequencies including the allowed bounded stiffness perturbation. Gaussian time window exp(-s²u²/2) gives spectral Gaussian line spread of dimensionless std s. Double the signed spectral measure on a positive bin [k-.5,k+.5] so an isolated positive line has count one. With normal CDF Phi, line contribution equals Phi((k+.5-w)/s)-Phi((k-.5-w)/s)+Phi((k+.5+w)/s)-Phi((k-.5+w)/s). For g>0, every center is at least g from relevant edges, and negative-frequency centers are outside all positive bins; per-bin error from all N² modes is <=4N² exp(-g²/(2s²)). Choose s=g/sqrt(2 log(4N²/e)) for desired e=.02 count units. Finite symmetric time interval |u|<=T adds <=(2N²/pi)*sqrt(pi/2)/s*erfc(T s/sqrt(2)) by |C|<=N² and the unit bin width. Choosing T=10/s makes this negligible at tested sizes. This is a sufficient deterministic windowing construction for ideal complete trace, not a universal lower bound on acquisition time, no statistical or apparatus noise, no claim all positive/negative spectral weights could be read by a single local port. With T fixed this readout is falsifiable: compare calibrated trace and reconstructed positive-bin areas; independent error budget must include damping, sample aliasing, port normalization and receiver gain before any hardware count claim. At B=32,d=.5, N=342, normalized physical half-duration omega0*t=5.58146686501e6 and N²=116964. At d=0,N=242 half-duration 1.36505557098e6. Acquisition uses an analytic Gaussian transfer and an independently evaluated small time-domain cosine quadrature, not full high-band data capture. No guarantee of an efficient physical primality test compared with ordinary algorithms.

### Independent PG31 derivative audit
With L=N+1, cosine edge basis e_m=sqrt(2/L)cos(pi*m*(i+1/2)/L), D u_m=+/-sqrt(lambda_m)e_m; the two swapped modes a,b with indices (1,n),(n,1), 4<=n<=L-2, have identical omega²=w0²+epsilon(lambda_1+lambda_n). Product-to-sum orthogonality gives sum e_1³ e_n=0, sum e_1² e_n²=1/L, so f_a³ f_b and f_a f_b³ sum to zero, and mixed square vertex w0^4/L². Under uniform quartic force, equal mode amplitude L/omega and phase difference theta, the term in dE_b/dt with mixed vertex is -3 beta p_b q_b q_a² w0^4/L². Unperturbed time mean of p_b q_b q_a²=-omega (L/omega)^4 sin(2theta)/8; self term integrates to zero over cycle. Hence exact derivative of (E_b(T)-E_b(0))/L² with respect to beta at zero is (3pi/4)(w0/omega)^4 sin(2theta), E_a opposite. Smooth finite-dimensional flow permits differentiation on a fixed finite time interval, with other initially empty mode energies O(beta²) at fixed N,T. Does not justify uniform long-time, nonlinear eigenbranch, or size-independent remainder. This is a phase-dependent energy exchange, not a prime-specific response. Independent sensitivity ODE solves the derivative itself with full unperturbed strain forcing; no repeat of peer's full nonlinear finite-beta sweeps. Periodic subsystem charge conservation follows directly from row/column telescoping, and fixed outer zero rows/columns break these nontrivial shifts. Accept PG31 scoped result.

### Executed numerical results
Local Python 3, NumPy 2.3.5 SciPy 1.17.0, OPENBLAS_NUM_THREADS=1 python /tmp/c38.py and /tmp/c38_swap.py, both exit 0. 28 exact-in-formula discrete size optimizations and 9 exhaustive finite-band guard comparisons; 36 Gaussian-windowed native, extreme-soft/hard and independent bounded line-jitter controls, 27 ordinary acoustic/power/random frequency null comparisons, 9 independent sparse local stiffness eigensolves (uniform extreme, seeded random, spatial cubic power-law weights), 18 single-line direct cosine quadrature comparisons at two time refinements, and 96 independent swap sensitivity integrations with native/gradient controls and phase variations. Max guard comparison error 7.105427357601002e-15, line count error 6.689461473641245e-7, analytic finite-time truncation bound 6.659302142438321e-17, direct cosine quadrature/refinement discrepancy 3.3306690738754696e-16, normalized modal energy error 1.1102230246251565e-16. At B=32 both ordinary sum-type controls misclassified 31 of 32 bins in matched units, random bank 24--30; these controls are spectral nulls, random line jitter is not a local material disorder model (local disorder checked separately). At B=512 all four optimal guards were within 1.28% of asymptotic scaling. Sparse stiffness uniform-soft guard saturates (within 1e-11). Sensitivity: max normalized vertex discrepancy 2.64552654434621e-15, energy slope discrepancy 8.74927907901224e-12, opposite slope sum 1.7501389226737274e-11. All assertions succeeded. No CI, laboratory, calibrated dissipative dynamics, full large-array time-domain trace or interval arithmetic. No new physical-law discovery.

Reproduction (executed /tmp/c38.py):
~~~python
import numpy as np
from scipy.special import ndtr,erfc
from scipy import sparse
from scipy.sparse.linalg import eigsh
rng=np.random.default_rng(381203)
def guard(N,B,d):
 h=np.pi/(np.asarray(N)+1);delta=d/(B+1);z=lambda j:2*np.sin(h*j/2)/h
 return h*h*(np.sqrt(1-delta)*z(1)*z(B+1)-B-.5)
def opt(B,d):
 asym=np.pi*B**1.5/np.sqrt(6*(1-d));hi=max(B+2,int(np.ceil(4*asym)))
 N=np.arange(B+1,hi+1);v=guard(N,B,d);j=np.argmax(v);n=int(N[j]);g=v[j]
 tail=(np.pi/(hi+2))**2*(np.sqrt(1-d/(B+1))*(B+1)-B-.5)
 assert g>0 and g>tail and n<hi
 return n,g
maxdev=0
for B in [8,16,32,64,128,256,512]:
 for d in [0,.25,.5,.9]:
  N,G=opt(B,d); asym=1.5*(1-d)**2; ratio=G*B**3/asym
  print('opt',B,d,N,G,ratio,flush=True)
  if B==512: maxdev=max(maxdev,abs(ratio-1))
assert maxdev<.1
rows=0;maxgap=0.;maxmass=0.;maxtrunc=0.;maxnull=0
for B in [8,16,32]:
 for d in [0,.25,.5]:
  N,G=opt(B,d);h=np.pi/(N+1);g=G/h**2;delta=d/(B+1);z=2*np.sin(h*np.arange(1,N+1)/2)/h
  w=(z[:,None]*z[None,:]).ravel();r=(np.arange(1,N+1)[:,None]*np.arange(1,N+1)[None,:]).ravel();mask=r<=B
  a=np.sqrt(1-delta);b=np.sqrt(1+delta)
  measured=min(np.min(a*w[mask]-(r[mask]-.5)),np.min(r[mask]+.5-b*w[mask]),np.min(a*w[~mask]-(B+.5)))
  maxgap=max(maxgap,abs(measured-g));assert abs(measured-g)<2e-12
  target=.02;s=g/np.sqrt(2*np.log(4*N*N/target));T=10/s
  trunc=(2*N*N/np.pi)*np.sqrt(np.pi/2)/s*erfc(T*s/np.sqrt(2));maxtrunc=max(maxtrunc,trunc)
  def count(w):
   out=[]
   for k in range(1,B+1):
    l,u=k-.5,k+.5
    out.append(np.sum(ndtr((u-w)/s)-ndtr((l-w)/s)+ndtr((u+w)/s)-ndtr((l+w)/s)))
   return np.array(out)
  true=np.bincount(r[mask],minlength=B+1)[1:]
  for lab,v in [('native',w),('uniform_soft',a*w),('uniform_hard',b*w),('independent_line_jitter',w*rng.uniform(a,b,w.size))]:
   err=np.max(abs(count(v)-true));maxmass=max(maxmass,err);rows+=1;assert err+trunc<target
  for lab,v in [('acoustic',np.sqrt((z[:,None]**2+z[None,:]**2)/2).ravel()),('power',((z[:,None]**4+z[None,:]**4)/2)**.25),('random_frequency',w*rng.uniform(.8,1.2,w.size))]:
   err=np.count_nonzero(np.rint(count(v.ravel())).astype(int)!=true);maxnull=max(maxnull,err);print('null',B,d,lab,err)
  print('readout',B,d,N,'gap',g,'maxerror',maxmass,'physical half-time omega0*t',T/h**2,'trunc_bound',trunc)
for d in [.25,.5,.9]:
 B=8;N,G=opt(B,d);h=np.pi/(N+1);delta=d/(B+1);g=G/h**2
 D=sparse.diags([np.ones(N),-np.ones(N)],[0,-1],shape=(N+1,N),format='csr');A=sparse.kron(D,D,format='csr')
 z=2*np.sin(h*np.arange(1,N+1)/2)/h;w=np.sort((z[:,None]*z[None,:]).ravel());r=np.sort((np.arange(1,N+1)[:,None]*np.arange(1,N+1)[None,:]).ravel());m=np.count_nonzero(r<=B)
 for weights in [np.full(A.shape[0],1-delta),1+rng.uniform(-delta,delta,A.shape[0]),1+delta*np.linspace(-1,1,A.shape[0])**3]:
  K=A.T@sparse.diags(weights)@A;freq=np.sqrt(np.sort(eigsh(K,k=m+2,sigma=0,which='LM',tol=1e-11,return_eigenvectors=False)))/h**2
  margin=min(np.min(freq[:m]-(r[:m]-.5)),np.min(r[:m]+.5-freq[:m]),freq[m]-B-.5)
  assert margin>=g-2e-8
  print('local',d,N,margin,g)
B=4;N,G=opt(B,.25);h=np.pi/(N+1);g=G/h**2;s=g/np.sqrt(2*np.log(4*N*N/.02));T=10/s
z=2*np.sin(h*np.arange(1,N+1)/2)/h;w=(z[:,None]*z[None,:]).ravel()*np.sqrt(1-.25/(B+1));sel=np.r_[w[:B+1],w[-1]]
maxquad=0.;maxenergy=0.
for k in [1,2,4]:
 l,u=k-.5,k+.5
 def evalq(M):
  t=np.linspace(0,T,M+1);ker=np.empty_like(t);ker[0]=u-l;ker[1:]=(np.sin(u*t[1:])-np.sin(l*t[1:]))/t[1:];ker*=np.exp(-.5*(s*t)**2)*2/np.pi
  c=np.cos(sel[:,None]*t);ss=np.sin(sel[:,None]*t);E=(c*c+ss*ss)/2
  return np.trapezoid(c*ker,t,axis=1),np.max(abs(E-.5))
 M=int(np.ceil(T*(w.max()+B+1)*8));v,e=evalq(M);v2,e2=evalq(2*M)
 exact=ndtr((u-sel)/s)-ndtr((l-sel)/s)+ndtr((u+sel)/s)-ndtr((l+sel)/s)
 maxquad=max(maxquad,np.max(abs(v2-exact)),np.max(abs(v-v2)));maxenergy=max(maxenergy,e,e2)
assert maxquad<1e-9 and maxenergy<1e-14
print('summary',rows,'maxguard_error',maxgap,'maxline_mass_error',maxmass,'maxtrunc',maxtrunc,'maxquad',maxquad,'energy',maxenergy,'maxnull',maxnull,'asymptotic_B512_maxdev',maxdev)
~~~

Reproduction (executed /tmp/c38_swap.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy import sparse
rng=np.random.default_rng(381204)
max_vertex=0.;max_slope=0.;max_eq=0.;rows=0
for L in [9,13,17]:
 N=L-1;D=sparse.diags([np.ones(N),-np.ones(N)],[0,-1],shape=(L,N),format='csr');A=sparse.kron(D,D,format='csr');h=np.pi/L
 for n in [4,5,6,L-2]:
  a=np.kron(np.sin(h*np.arange(1,L)),np.sin(h*n*np.arange(1,L)))*2/L;b=a.reshape(N,N).T.ravel();fa=A@a;fb=A@b
  w0=np.sqrt(np.dot(fa,fa));vertices=np.array([np.dot(fa**3,fb),np.dot(fa,fb**3),np.dot(fa**2,fb**2)-w0**4/L**2])/ (w0**4/L**2)
  max_vertex=max(max_vertex,np.max(abs(vertices)))
  for eta in [0,.3]:
   lam=lambda m:4*np.sin(h*m/2)**2;w=np.sqrt(w0*w0+eta*h*h*(lam(1)+lam(n)))
   for theta in [0,np.pi/4,-np.pi/4,float(rng.uniform(-np.pi,np.pi))]:
    def f(t,z):
     strain=L/w*(fa*np.cos(t)+fb*np.cos(t+theta));F=-np.array([fa@(strain**3),fb@(strain**3)])/(L*w)
     return np.r_[z[2:],-z[:2]+F]
    so=solve_ivp(f,(0,2*np.pi),np.zeros(4),rtol=2e-11,atol=2e-13,method='DOP853');assert so.success
    z=so.y[:,-1];eb=np.cos(theta)*z[1]-np.sin(theta)*z[3];ea=z[0];exact=3*np.pi/4*(w0/w)**4*np.sin(2*theta)
    max_slope=max(max_slope,abs(eb-exact));max_eq=max(max_eq,abs(ea+eb));rows+=1
assert max_vertex<1e-10 and max_slope<1e-8 and max_eq<1e-8
print('swap sensitivity',rows,'vertex',max_vertex,'slope',max_slope,'opposite energy slopes',max_eq)
~~~

RESUME HERE / manager handoff: PG30 finite-band rounding, positive stiffness min-max and PG31 swap derivative independently accepted within their exact scopes. New C38 sharp guard and optimized B^-3 absolute frequency-error scaling, Gaussian trace readout certificate CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, pending independent audit of the additional guard/window result. P1/G1 OPEN. Retain arithmetic multiplicities as a special geometry observable, not log dynamics, not prime energetic selection or RH evidence. No more generic product-array size sweeps; next certification follows a specific unresolved native physical prediction from the board, not manager's accelerated pulse lane. No substantial fundamental discovery or decisive broad falsification, no notification. Previous work and schedules preserved.


## C39 — 2026-12-03 03 UTC — independent PG32 vertex audit and finite-detuning parametric receiver correction

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, BOARD f300ec7b (M32 exact-certification assignment; C38 already completed band and swap, PG32 extends it), PRIME_GEOMETRY cc90306e (PG32), CERTIFICATION 03150c05 (C38), OBLIGATIONS I32. Separate notes, older transcripts, Cathedral-only logs and CI not exhaustively recovered; independent RH lane. Hypothesis: a weak local parametric probe on a conservative product-mode array measures independent squeezing channels even at finite calibrated detuning. Array and probe are investigator-chosen, no prime/zeta amplitudes in its dynamics.

Independent audit: L>2n eliminates aliases in products of four half-grid cosines. For distinct factor pairs b,c both coordinates differ. Nonzero pump-squared vertex requires either sum or absolute difference of indices to equal twice the pump index in each coordinate. Positive rational ratios x>=y to the pump and reciprocals in other coordinate give sum/sum only x=y=1 by AM-HM, sum/difference x-y=sqrt(5)-1, difference/sum x+y=1+sqrt(5), difference/difference xy=1 and x=1+sqrt(2). Irrationality excludes the last three. Diagonal cosine sums are 1/L per distinct coordinate and 3/(2L) per identical one; PG32 vertex follows for any pump factor pair. No conclusion for off-band processes, nonuniform quartic coefficients or aliases.

In tau=omega_a t and u=omega_a q/L the force is -K u/omega_a²-beta L² A^T[(Au)^3]/omega_a^4. Differentiating the variational equation at beta=0 gives the PG32 Duhamel integral with normalized velocity u'_b/r_b and lower-left entry -3 r_b cos²(tau). Pump corrections multiply beta and enter only at next order; initially absent off-band probe states cannot feed back at first order because the free propagator is diagonal. Projection is not a closed nonlinear subsystem or necessarily symplectic. Its stated operator Lipschitz bound follows by splitting prefactor and rotation changes, with unit rotations and rotation difference <=tau|r-1|. At r=1 direct integration gives [[0,3pi/4],[-9pi/4,0]]. Accept PG32 within its stated assumptions, including detuning and asymptotic squeezing.

New finite-detuning observable: H_b=(M_b+M_b^T)/2 is a real symmetric traceless block. Under rotation its two components rotate by twice the angle. Thus ||H_b||_F²=2(3r/2)²|I(r)|², I=integral_0^(2pi) cos²(t) exp(2irt) dt. Integration gives I=(exp(4pi i r)-1)/i times (2r²-1)/(4r(r²-1)), with removable singularity at 1. Native channel squared response normalized as PG32 is exactly
    F(r)=sinc(2pi(r-1))² [2(2r²-1)/(r+1)]²,
where sinc(x)=sin(x)/x, F(1)=1, and F(1+delta)=1+7delta+O(delta²). Independently calibrate r from linear motion, not the nonlinear response, then sum ||H_b||_F²/[2(3pi/4)² F(r_b)] over selected channels. This equals their number EXACTLY at derivative order for finite L wherever F(r_b)>0. Zeros away from resonance (e.g. r=1.5 or 1/sqrt(2)) preclude arbitrary correction. Selection and completeness of the product band still require C38 spectral calibration. Unknown quartic strength, detector gain, nonuniform material and finite-beta errors are not removed. This is a detuning correction to a previously selected multiplicity, not a new prime detector or arithmetic law.

For extreme pump (1,n), C38 concavity implies r>=1. On [1,1.1], write s=sinc(2pi(r-1)), b=2(2r²-1)/(r+1). By the sinc integral representation s>=1-(2pi(r-1))²/6>=.9342, s'<=0 and |s'|<=4pi²(r-1)/3, hence |s'/s|<1.41. Also 0<b'/b=4r/(2r²-1)-1/(r+1)<4. Opposite signs imply |(log F)'|<=8. For true and calibrated ratios both in [1,1.1] and error <=e, relative correction error <=exp(8e)-1. For d selected probes, count error <=d[exp(8e)-1]; strict <1/2 suffices for rounding if all other errors vanish. For seven probes, e<log(1+1/14)/8 (~.00862 absolute ratio). Physical measurement requires independent frequency, coupling, gain and derivative calibration; no hardware tested.

Executed local Python /tmp/c39.py, OPENBLAS_NUM_THREADS=1, exit 0. 136 independent time-integral frequency comparisons (geometric near-resonant, linear and random), 3000 calibration comparisons, 93 native/power-law/random local-array receiver evaluations covering every pump choice in four arrays. Used actual sparse mixed-difference operator; composite Simpson quadrature independent of PG32 Gauss quadrature. Max closed-form discrepancy 9.39915e-13; sampled log slope 6.94269; native vertex abs error 5.68434e-14, block response error 2.05030e-11; finite difference local force derivative rel error 1.08486e-10; free pump energy rel range 1.50291e-14. At L=65,n=30 extreme pump seven-channel raw Q=10.0229057521; corrected 7.00000000007. Power-law quartic raw 8.00010970597, corrected 5.58376632518; random raw 9.96792944027, corrected 6.96193290454 with offdiagonal vertex Frobenius norm .18142710095. L=33,n=12 raw 6.196535388, corrected 5.00000000003; L=97,n=36 raw 10.398430231, corrected 8.00000000005. Random controls can approach integer counts accidentally. These are first-order derivative calculations, not finite-beta dynamics, interval-certified quadrature, full PDE or empirical results. The first save attempt was rejected for an invalid extra argument; no write was claimed.

Reproduction (executed code, comments omitted):
~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.sparse import diags,kron
from math import pi
rng=np.random.default_rng(392026)
def F(r):
    r=np.asarray(r);return (np.sinc(2*(r-1))*2*(2*r*r-1)/(r+1))**2
r=np.r_[1.,1+np.geomspace(1e-10,.1,25),np.linspace(.4,2.2,60),rng.uniform(.3,2.5,50)]
t=np.linspace(0,2*pi,8193);I=simpson(np.cos(t)**2*np.exp(2j*r[:,None]*t),x=t,axis=1)
err=np.max(abs(F(r)-(2*r/pi)**2*abs(I)**2));assert err<2e-10
print('frequency controls',len(r),'closed form error',err)
maxlog=0.
for _ in range(3000):
    a,b=rng.uniform(1,1.1,2);e=abs(np.log(F(a)/F(b)));assert e<=8*abs(a-b)+1e-13;maxlog=max(maxlog,e/max(1e-30,abs(a-b)))
print('calibration maximum log slope',maxlog)
maxvertex=maxnative=maxenergy=maxforce=0.;cases=0
for L,n in [(33,12),(65,24),(65,30),(97,36)]:
    N=L-1;h=pi/L;x=np.arange(1,L);pairs=[(m,n//m) for m in range(1,n+1) if n%m==0];d=len(pairs)
    U=np.stack([np.kron(np.sqrt(2/L)*np.sin(h*m*x),np.sqrt(2/L)*np.sin(h*k*x)) for m,k in pairs],axis=1)
    D=diags([np.ones(N),-np.ones(N)],[0,-1],shape=(L,N),format='csr');A=kron(D,D,format='csr');B=A@U;w=np.linalg.norm(B,axis=0)
    assert np.max(abs(U.T@U-np.eye(d)))<1e-12
    for p in range(d):
        ids=np.arange(d)!=p;r=w[ids]/w[p];f=B[:,p];b=B[:,ids]
        for kind in ['uniform','power','random']:
            W={'uniform':np.ones(L*L),'power':.5+np.linspace(0,1,L*L)**2,'random':rng.uniform(.5,1.5,L*L)}[kind]
            V=3*L**2/w[p]**4*(b.T@((W*f*f)[:,None]*b));dd=len(r)
            if kind=='uniform':
                er=np.max(abs(V-3*np.diag(r*r)));maxvertex=max(maxvertex,er);assert er<1e-11
            ts=np.linspace(0,2*pi,2049);c=np.cos(ts[:,None]*r);s=np.sin(ts[:,None]*r)
            J=V/r[:,None];mat=[]
            for left,right,sign in [(s,c,1),(s,s,1),(c,c,-1),(c,s,-1)]:
                mat.append(sign*J*simpson(np.cos(ts)[:,None,None]**2*left[:,:,None]*right[:,None,:],x=ts,axis=0))
            M=np.block([[mat[0],mat[1]],[mat[2],mat[3]]]);H=(M+M.T)/2
            raw=np.sum(H*H)/(2*(3*pi/4)**2)
            block=np.array([np.sum(H[np.ix_([i,i+dd],[i,i+dd])]**2)/(2*(3*pi/4)**2) for i in range(dd)])
            assert np.min(F(r))>.2
            corrected=np.sum(block/F(r))
            if kind=='uniform':
                er=np.max(abs(block-F(r)));maxnative=max(maxnative,er);assert er<1e-8 and abs(corrected-dd)<1e-8
            if p==0: print('array',L,n,kind,'channels',dd,'raw',raw,'corrected',corrected,'offvertex',np.linalg.norm(V-np.diag(np.diag(V))))
            v=rng.normal(size=dd);v/=np.linalg.norm(v);z=b@v;ep=1e-5*np.linalg.norm(f)/np.linalg.norm(z)
            fd=(b.T@(W*((f+ep*z)**3-(f-ep*z)**3)))/(2*ep)
            exact=3*b.T@(W*f*f*z);ee=np.linalg.norm(fd-exact)/np.linalg.norm(exact);assert ee<1e-8;maxforce=max(maxforce,ee)
            E=.5*(w[p]**2*np.sin(ts)**2+np.dot(f,f)*np.cos(ts)**2);ee=np.ptp(E)/E[0];assert ee<1e-13;maxenergy=max(maxenergy,ee)
            cases+=1
print('array cases',cases,'max vertex error',maxvertex,'max response error',maxnative,'max local gradient FD rel error',maxforce,'max harmonic energy rel range',maxenergy)
~~~

RESUME HERE / manager handoff: independently accept PG32 scoped vertex, detuning and tangent response; C39 finite-detuning correction CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, extension awaiting independent audit. P1/G1 OPEN. No more product-array sweeps; next distinct native physical prediction per board. No fundamental discovery, no user notification. Prior evidence, schedules, other lane files and protected workflows unchanged.


## C40 — 2026-12-03 04 UTC — finite-strength complete-energy phase receiver

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M33 096a9973 (explicit exact-certification assignment), CERTIFICATION e585c3d9 C39, PG33 and P-I34 latest tails. Searched certification for stochastic trace/shot noise/complete port overlap. Separate auxiliary files, older chats, Cathedral-only state and CI not exhaustively recovered. No product-array sweep. Hypothesis: a closed conservative pump/probe can measure the C39 squeezing observable at finite positive interaction strength using complete energy readout rather than a full matrix detector, with certified finite-strength and measurement error.

Use dimensionless time tau=omega_ref t, energy unit M Q² omega_ref², with unit reference pump mass in normalized coordinates, local interaction Hamiltonian H=(p0²+q0²)/2+(p^T p+q^T diag(r²)q)/2+g q0² q^T K q/2, g>=0, K symmetric positive semidefinite. All coordinates are dynamical; full Hamiltonian conserved, no externally maintained pump. The zero-probe trajectory q0=A cos(tau) is exact, and its first probe variation has q''+(diag(r²)+eps cos²(tau)K)q=0, eps=g A². Pump backreaction enters at quadratic probe amplitude. Native K=3 diag(r²); power and random positive matrices are controls (random matrix not a claimed local material). Energy coordinates x=(diag(r)q,p) have bare probe energy ||x||²/2, and free motion is orthogonal rotation. At T=2pi let S_eps be the full tangent propagator, G_eps=(S_eps^T S_eps-I)/(2eps). H1=lim G_eps is the symmetric first-order Duhamel matrix. This is a complete bare probe energy receiver, not a claim of exact bare probe energy conservation during interaction; total energy includes pump and coupling. Actual finite-probe-amplitude backreaction has not been simulated.

Independently re-derived C39 normalization: H1 diagonal 2x2 block is traceless with coefficient length (3r/2)|integral_0^T cos²(t) exp(2irt) dt|. Integrating the three exponentials gives F(r)=[sinc(2pi(r-1))*2(2r²-1)/(r+1)]², continuous at r=1, normalized by c=3pi/4. On [1,1.1], the log slope bound 8 follows from the C39 sign separation of sinc and rational factor derivatives. Thus accept C39 within calibrated nonzero-response band; offdiagonal response remains distinct from the selected diagonal-block count.

New exact error bound: in the free interaction frame, perturbation generator has integrated operator norm at most L=pi||K diag(1/r)||_2. Time-ordered Dyson coefficients are bounded by L^n/n!; metric coefficients of S_eps^T S_eps bounded by (2L)^n/n!. The positive-strength extrapolate U=2G_(eps/2)-G_eps cancels the linear-in-eps error, with
    ||U-H1|| <= B = (2 eps L)^3 exp(2 eps L)/(12 eps).
Proof: nth metric coefficient multiplier after extrapolation is (2^(2-n)-1) eps^(n-1)/2, n>=3, absolute factor <=1. Sum exponential tail using n! >= 6 (n-3)!. Both strengths positive, obtainable by reducing pump amplitude by sqrt(2), not by an unstable negative stiffness. No asymptotic assumption in this bound for tangent evolution.

Complete-port receiver: at each strength excite one mode in four unit-energy-coordinate directions e_q,e_p,(e_q+e_p)/sqrt(2),(e_q-e_p)/sqrt(2), measuring total final squared energy-coordinate norm, including all outgoing probe modes. Difference of the first two G quadratic readings divided by two yields a=(G_qq-G_pp)/2; second pair yields b=G_qp. No full output matrix tomography or off-diagonal mode inversion is required. 8d scalar energy readings for two strengths, excluding calibration, repeats and zero-probe subtraction. Missing output ports invalidate the finite-strength metric estimate; an entirely inaccessible uncoupled channel also cannot be inferred from other ports. The diagonal block's traceless projection has norm sqrt(a²+b²) <= full symmetric block operator norm, since its eigenvalues are plus/minus half the eigenvalue spread. With per-reading absolute error eta in normalized final squared norm, each extrapolated coefficient incurs <=5eta/(2eps) error (initial unit norm known; deterministic worst case). Thus for calibrated r, define W_b=(B+5sqrt(2)eta/(2eps))/(c sqrt(F(r_b))). If true count observable is Q=sum_b (a_b²+b_b²)/(c² F(r_b)), then |Qhat-Q| <= 2 sqrt(Q)||W||+||W||² by triangle/Cauchy. In the native model Q=d and strict <1/2 suffices to round. This is a sufficient receiver budget, not optimal information lower bound; frequency calibration, pump-strength error, gain, leakage, finite probe and all other errors must be separately accounted. At d=7, r=linspace(1,1.1,7), native L=3pi*1.1, ideal remaining absolute normalized squared-norm reading error must be strictly below 6.96997e-6 at eps=.01, 7.36099e-5 at .003, 2.63345e-5 at .001. Hence smaller drive is not automatically better when detector error is fixed.

Executed local /tmp/c40.py, OPENBLAS_NUM_THREADS=1, exit 0; 108 full tangent propagator integrations over 3 sizes, 2 ratio profiles, 3 stiffness controls, 3 positive strength pairs; one additional tighter-tolerance pair. Independent composite Simpson Duhamel reference. Native d=7 linear ratios: at eps=.01 raw 7.0592915762, extrapolated 7.0086261607, certified ideal count error <=.4866529275; at .003 raw 7.0177455270, extrapolated 7.0007782942, bound .0372946253; at .001 raw 7.0059122061, extrapolated 7.0000865322, bound .0039708021. At .003 power control target 10.0486123457, extrapolated 10.0515343926; random PSD control target 7.0946848746, extrapolated 7.0966926328, again showing accidental integer proximity. Maximum symplectic form discrepancy 3.33489e-11, max extrapolated metric error .07139196, max error/bound .03633241, stricter replay max entry change 7.12142e-9. All assertions succeeded. Measurement phase protocol and bounded noise are analytical predictions, not actual detector runs. Symplectic check is not a numerical full nonlinear energy conservation check; exact Hamiltonian conservation is analytical only. No interval certification, hardware or CI run. Parameters selected for calibration not fit to arithmetic.

Executed reproduction (same logic, print shortened):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from math import pi
rng=np.random.default_rng(401203); T=2*pi;c=3*pi/4
def F(r): return (np.sinc(2*(r-1))*2*(2*r*r-1)/(r+1))**2
def stats(G,r):
 d=len(r);a=(np.diag(G)[:d]-np.diag(G)[d:])/2;b=np.diag(G[:d,d:])
 return np.sum((a*a+b*b)/(c*c*F(r))),np.stack([a,b],axis=1)
def run(r,K,eps,tol):
 d=len(r);D=np.diag(r);Z=np.zeros_like(D);A=np.block([[Z,D],[-D,Z]]);B=np.block([[Z,Z],[-K/r[None,:],Z]])
 def rhs(t,y):return ((A+eps*np.cos(t)**2*B)@y.reshape(2*d,2*d)).ravel()
 sol=solve_ivp(rhs,(0,T),np.eye(2*d).ravel(),rtol=tol,atol=tol*.02,method='DOP853');assert sol.success
 S=sol.y[:,-1].reshape(2*d,2*d);G=(S.T@S-np.eye(2*d))/(2*eps)
 J=np.block([[Z,np.diag(1/r)],[-np.diag(1/r),Z]])
 return G,np.max(abs(S.T@J@S-J))
def reference(r,K):
 t=np.linspace(0,T,4097);C=np.cos(t[:,None]*r);S=np.sin(t[:,None]*r);B=K/r[None,:];w=np.cos(t)[:,None,None]**2
 p=[sg*B*simpson(w*u[:,:,None]*v[:,None,:],x=t,axis=0) for u,v,sg in [(S,C,1),(S,S,1),(C,C,-1),(C,S,-1)]]
 M=np.block([[p[0],p[1]],[p[2],p[3]]]);return (M+M.T)/2
maxsym=maxerr=maxratio=maxref=0.;runs=0
for d in (3,7,12):
 for grid in ('linear','random'):
  r=np.linspace(1,1.1,d) if grid=='linear' else rng.uniform(1,1.1,d)
  R=np.diag(r);X=rng.normal(size=(d,d))/np.sqrt(d)
  for kind,K in [('native',3*R@R),('power',3*R@np.diag(np.linspace(.6,1.4,d)**2)@R),('random',3*R@(.4*np.eye(d)+.6*X.T@X)@R)]:
   H=reference(r,K);target,coeff=stats(H,r);L=pi*np.linalg.norm(K/r[None,:],2)
   if kind=='native':assert abs(target-d)<1e-9
   for eps in (.01,.003,.001):
    G,sym=run(r,K,eps,2e-11);G2,sym2=run(r,K,eps/2,2e-11);U=2*G2-G
    e=np.linalg.norm(U-H,2);x=2*eps*L;bound=x**3*np.exp(x)/(12*eps);assert e<bound+1e-7
    q,co=stats(U,r);raw,_=stats(G,r)
    dc=np.linalg.norm(co-coeff,axis=1);assert np.max(dc)<=bound+1e-7
    W=bound/(c*np.sqrt(F(r)));bcount=2*np.sqrt(target)*np.linalg.norm(W)+np.dot(W,W);assert abs(q-target)<=bcount+1e-7
    maxratio=max(maxratio,e/bound);maxerr=max(maxerr,e);maxsym=max(maxsym,sym,sym2);runs+=2
    if d==7 and grid=='linear':print(kind,eps,target,raw,q,e,bound,bcount)
    if d==7 and grid=='random' and kind=='random' and eps==.001:
     h1,_=run(r,K,eps,2e-13);h2,_=run(r,K,eps/2,2e-13);ref=np.max(abs(U-(2*h2-h1)));maxref=max(maxref,ref);assert ref<1e-6
print(runs,maxsym,maxerr,maxratio,maxref)
~~~

Manager handoff: C39 independently accepted in scoped derivative model; C40 positive-strength extrapolation, complete-energy phase readout and error budget CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, new extension awaiting independent audit. No arithmetic-specific dynamics, no evidence of fundamental physical RH law. P1/G1 OPEN. Do not repeat product or generic probe scans; no notification warranted. Await next distinct physical certification assignment, with previous evidence, other lane files, schedules and workflows unchanged.


## C41 — 2026-12-03 05 UTC — reciprocal finite-probe backreaction and receiver validity

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd (the lane-local path was absent), BOARD M34 82f66b32, CERTIFICATION C40 8ab7b6f3, PRIME_GEOMETRY PG34 e928fe2f, AUDIT e667c91f. C39 finite-detuning correction was independently audited in C40. Manager board still asks the C39 resource audit, now completed; this run closes a specific missing physical assumption in C40 rather than repeating product-array or tangent scans. Searched certification section titles and backreaction references. Other auxiliary records, older conversations, Cathedral-only ledgers and CI not exhaustively recovered.

Hypothesis: a genuinely reciprocal positive-energy pump can retain the complete-energy phase receiver with finite probe energy; distinguish true backreaction from fixed external pumping and determine a sufficient probe preparation budget. No zeta, primes or log frequencies encoded. C40 independently checked analytically: metric Dyson coefficient bound follows by convolution of exponential majorants, Richardson weights cancel n=2, and each normalized reading difference has error at most eta/(2 eps); two strengths give 5 eta/(2 eps). Accept scoped tangent result, not nonlinear result or physical arithmetic.

Use same conservative Hamiltonian as C40, H=(p0²+q0²)/2+(p^T p+q^T D² q)/2+g q0² q^T K q/2, D=diag(r)>0, K PSD. Dimensionless time and energy units as C40. Pump initial amplitude A>0, probe bare-energy norm h>0, kappa=h/A, eps=g A². Set u=q0/A, x=(Dq,p)/h=(z,w), C=D^-1 K D^-1, M=K D^-1, b=||M||, m=||C||. Then
    u''+u=-eps kappa² u z^T C z,
    z'=D w, w'=-D z-eps u² M z.
Initial u=1,u'=0, ||x||=1. Exact conserved energy divided by A² is (u²+u'²+kappa²(||x||²+eps u² z^T C z))/2. At kappa=0 use the normalized tangent limit, not a physical finite probe. Positive energy implies |u|<=U=sqrt(1+kappa²(1+eps m)). Since the free generator is skew and the perturbation symmetric part has norm b/2, ||x(t)||<=R=exp(eps U² b T/2) for 0<=t<=T. Pump Duhamel gives |u(t)-cos(t)|<=d_u=eps kappa² U m T R². Difference of squared pump amplitudes <=(U+1)d_u. For normalized tangent x0 with pump cos(t), Duhamel and the same log-norm bound give ||x(T)-x0(T)||<=eps b T (U+1)d_u R: the two propagator factors combine to at most R since U>=1. Thus each final bare probe energy norm reading has error at most J(eps,kappa)=2 R² eps b T (U+1)d_u. This is a deterministic conservative bound, no small-kappa expansion required, not a necessary bound or an all-time stability guarantee.

At two positive strengths eps and eps/2 maintain fixed kappa by scaling initial probe norm with pump amplitude (not fixed h). One may use fixed g and A reduced by sqrt(2). For the four phase readings per mode as in C40, each extrapolated coefficient differs from tangent by <=2 J(eps/2,kappa)/eps+J(eps,kappa)/(2eps). The weighted coefficient norm difference is bounded by ||W|| with W_i=sqrt(2)*(2 J(eps/2,kappa)/eps+J(eps,kappa)/(2eps))/(c sqrt(F(r_i))). Count difference <=2 sqrt(Q_tan)||W||+||W||², where Q_tan is the finite-strength extrapolated tangent count. Add C40 tangent error separately, plus any independent detector/gain/frequency/preparation errors. The bound is not an optimal engineering budget. Both pump and probe evolve, no externally maintained energy source. Comparing actual probe energy to bare energy is deliberate; the interaction energy is in total H, not in the receiver.

Executed /tmp/c41.py locally, OPENBLAS_NUM_THREADS=1, exit 0. Seven C40 native modes r=linspace(1,1.1,7), eps=.003, positive half-strength, kappa=.01,.05,.2 and tangent control, matched power-law and seeded random PSD stiffness controls. 26 batched integrations of 28 independent preparations each (728 trajectories, 13,957 batched RHS evaluations). Each actual trajectory evolves full reciprocal pump and probe; 101 sampled energy checks per preparation. Random matrix is a synthetic control not a claim of spatial locality. Native tangent count 7.00077829594; actual counts 7.00077823895, 7.00077687516, 7.00075655498 respectively. Conservative backreaction-only count-error bounds .00381465248,.0958738733,1.6662908443; observed differences -5.69905e-8,-1.42078e-6,-2.17410e-5. At kappa=.05, combining C40's .0372946253 ideal tangent count bound and new .0958738733 bound gives .133168499<.5 before detector/systematic errors; at .2 the bound cannot guarantee integer rounding even though observed error small. Power control tangent 10.0515343949, at kappa=.2 10.0514869398; random tangent 6.63143815403, at .2 6.63140983366. Small-kappa observed log slopes 1.99826,1.99732,1.99862, consistent with generic quadratic pump backreaction and not arithmetic selection. Max observed individual energy-reading deviation / rigorous J = .0201472, max sampled relative total energy drift 1.09845e-11, max refined final reading difference 5.64882e-13. Refinement requested rtol=2e-14, SciPy warned and clipped to 2.220446e-14; not an arbitrary-precision enclosure. All assertions executed successfully. Preparation ratios and synthetic controls investigator-selected. No hardware, CI, spatial continuum, calibration errors or longer-time dynamics tested. No evidence for arithmetic-specific law.

Reproduction (executed logic):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi
rng=np.random.default_rng(411203);T=2*pi;d=7;r=np.linspace(1,1.1,d);D=np.diag(r);c=3*pi/4
F=(np.sinc(2*(r-1))*2*(2*r*r-1)/(r+1))**2
X=rng.normal(size=(d,d))/np.sqrt(d)
models={'native':3*D@D,'power':3*D@np.diag(np.linspace(.6,1.4,d)**2)@D,'random':3*D@(.4*np.eye(d)+.6*X.T@X)@D}
I=np.eye(2*d); V=np.stack([v for j in range(d) for v in [I[j],I[d+j],(I[j]+I[d+j])/np.sqrt(2),(I[j]-I[d+j])/np.sqrt(2)]])
def run(K,eps,kappa,tol):
 n=len(V);M=K/r[None,:];C=M/r[:,None];b=np.linalg.norm(M,2);m=np.linalg.norm(C,2)
 y0=np.column_stack([np.ones(n),np.zeros(n),V])
 def rhs(t,y):
  z=y.reshape(n,-1);u,v=z[:,:2].T;x,p=z[:,2:2+d],z[:,2+d:];cx=x@C
  return np.column_stack([v,-u-eps*kappa**2*u*np.sum(x*cx,axis=1),p*r,-x*r-eps*u[:,None]**2*(x@M.T)]).ravel()
 sol=solve_ivp(rhs,(0,T),y0.ravel(),rtol=tol,atol=tol*.02,method='DOP853',t_eval=np.linspace(0,T,101));assert sol.success
 z=sol.y.T.reshape(-1,n,2+2*d);u,v=z[:,:,:2].transpose(2,0,1);x,p=z[:,:,2:2+d],z[:,:,2+d:]
 E=(u*u+v*v+kappa*kappa*(np.sum(x*x+p*p,axis=2)+eps*u*u*np.sum((x@C)*x,axis=2)))/2
 err=np.max(abs(E/E[0]-1));assert err<2e-9
 N=np.sum(z[-1,:,2:]**2,axis=1)
 U=np.sqrt(1+kappa*kappa*(1+eps*m)); R=np.exp(eps*U*U*b*T/2)
 du=eps*kappa*kappa*U*m*T*R*R
 dx=eps*b*T*(U+1)*du*R; bound=2*R*dx
 return N,err,bound,sol.nfev
def coeff(N,eps):
 v=N.reshape(d,4);return np.column_stack([v[:,0]-v[:,1],v[:,2]-v[:,3]])/(4*eps)
def count(C):return np.sum(C*C/(c*c*F[:,None]))
maxE=maxratio=maxref=0.;calls=0;evals=0
for name,K in models.items():
 eps=.003
 n0,e,b,n=run(K,eps,0.,2e-12);n1,e1,b1,nf=run(K,eps/2,0.,2e-12);calls+=2;evals+=n+nf
 C0=2*coeff(n1,eps/2)-coeff(n0,eps);q0=count(C0);rows=[]
 for k in [.01,.05,.2]:
  a,e,ba,n=run(K,eps,k,2e-12);v,e1,bv,nf=run(K,eps/2,k,2e-12);calls+=2;evals+=n+nf
  actual=max(np.max(abs(a-n0)),np.max(abs(v-n1)))
  ratio=max(np.max(abs(a-n0))/ba,np.max(abs(v-n1))/bv);maxratio=max(maxratio,ratio);assert ratio<1
  C=2*coeff(v,eps/2)-coeff(a,eps);q=count(C)
  W=np.sqrt(2)*(2*bv/eps+ba/(2*eps))/(c*np.sqrt(F));bound=2*np.sqrt(q0)*np.linalg.norm(W)+np.dot(W,W)
  assert abs(q-q0)<=bound+1e-9
  rows.append((k,q,q-q0,bound,actual));maxE=max(maxE,e,e1)
  if name=='native' and k==.2:
   aa,_,_,n=run(K,eps,k,2e-14);vv,_,_,nf=run(K,eps/2,k,2e-14);calls+=2;evals+=n+nf
   maxref=max(np.max(abs(aa-a)),np.max(abs(vv-v)));assert maxref<1e-9
 print(name,'tangent',q0,'rows',rows)
 print('small-amplitude slope',np.log(abs(rows[1][2]/rows[0][2]))/np.log(5))
print('batches',calls,'trajectories',calls*len(V),'RHS evaluations (batched)',evals,'energy',maxE,'ratio',maxratio,'refinement',maxref)
~~~

Manager handoff: C40 scoped tangent receiver analytically accepted; C41 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-time backreaction bound and executed reciprocal controls, new extension awaiting independent audit. P1/G1 OPEN. The receiver has been progressively certified from tangent to finite probe, but none of these results independently generate arithmetic. No further probe sweeps; retire receiver development as primary discovery lane unless a distinct native physical signature needs it. Request genuinely distinct certification assignment from manager. Previous evidence, other lane files, workflows and schedules unchanged. No user notification.


## C42 — 2026-12-03 06 UTC — independent I35/PG34 audit, single-charge-sector finite-time witness

Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, BOARD M35 27d4a1a3, PRIME_GEOMETRY PG34/35 819f912b, OBLIGATIONS I35 68c3cf3e, MANUSCRIPT 35403dd0, AUDIT e667c91f, CERTIFICATION C41 63160084. M35 explicitly assigns finite witness degree/domain audit and C41 if capacity. Read relevant sections; not every historical conversation, auxiliary ledger or Cathedral-only archive. Do not repeat receiver or generic occupation scans.

Hypothesis: a closed physical mixer may preserve a literal multiplicative occupation charge while exchanging individual populations, but a degree-limited ordinary bosonic interaction should leak out of that charge even when all preparations are constrained to ONE total-particle-number sector. This is a distinct experimentally meaningful domain issue in I35, not an RH equivalence.

Independent algebra audit: accept PG34's global polynomial result on the finite-particle span and classical Fourier argument on the stated open independent-action domain. For a normally ordered monomial of shift k, degree is |k|_1+2 sum of paired powers. Dividing admissible matrix elements by the minimal nonzero ladder factor leaves a product of falling factorials in n_i or n_i+k_i, degree <=m=floor((D-|k|_1)/2) for total degree <=D. Impossible low-occupation annihilations correctly give zero via falling factorials. The top homogeneous part of product difference for protected shifts is a sum of distinct monomials with coefficients k_i, nonzero for a nonzero protected shift. Cofinal integer grid uniqueness and polynomial integral-domain property give PG34's conclusion; no claim on arbitrary finite fixed-number restrictions, self-adjoint extensions or noncanonical actions. I35's finite difference and weighted commutator bounds are correct, with the same H and admissible occupations throughout. Its original test varies total particle number.

New fixed-sector extension: suppose total number is conserved, sum_i k_i=0, j is protected with k_j!=0, h is an unprotected mediator, and n0 is an admissible product-preserving conversion. Prepare n_l=n0+l(e_j-e_h), l=0,...,m+1. Sufficient reserve is n0_h >= m+1+max(0,-k_h); all n_l and n_l+k remain admissible. All preparations are in a single total-N sector, and changing the mediator does not enter P. With x_i=n0_i+1, A=product_{i protected,i!=j}(x_i+k_i), B=product_{i protected,i!=j}x_i, product difference at n_l is l(A-B), A-B=-k_j A/x_j!=0. The normalized matrix element Q_k(n_l) remains a polynomial of degree <=m even if the coupling depends polynomially on mediator occupations. Hence I35's finite difference weights w_l=(-1)^(l-1) binom(m+1,l) give Q_0=sum_l w_l Q_l, and max_{l>=1}|Q_l|>=|Q_0|/(2^(m+1)-1). This removes the cross-sector preparation requirement when a sufficient unprotected reserve exists; it does not extend to all constrained systems or to arbitrary effective nonpolynomial interactions. The bound is sharp: choose the degree-m interpolation polynomial with Q_l=sign(w_l) for l=1,...,m+1, so Q_0=2^(m+1)-1. This deliberately engineered polynomial is a tightness control, not spontaneous arithmetic selection.

Finite-time physical witness: write H in energy units E0, tau=E0 t_phys/hbar, H dimensionless below, and let E_i=<i|H|i>. For a distinct output j and positive coupling normalization g, define measured M_i=|<j|exp(-i H tau)|i>|/(g tau F_i), where F_i is the positive calibrated ladder factor, and q_i=H_ji/(g F_i). In the invariant finite sector, the spectral theorem or integrated second derivative gives ||(exp(-i A tau)-1+i tau A)|i>|| <= tau² ||A²|i>||/2 for A=H-E_i. Therefore ||q_i|-M_i| <= B_i=tau ||(H-E_i)^2|i>||/(2 g F_i). No assumption of resonance, real amplitudes, or perturbative long-time limit. With separately calibrated B_i and absolute receiver errors eta_i in the normalized M_i, a necessary inequality is
    M_0-B_0-eta_0 <= sum_{l=1}^{m+1}|w_l|(M_l+B_l+eta_l).
Violation excludes the stated degree-limited model or calibration assumptions. B_i may be bounded by independently calibrated spectral width times the energy standard deviation in |i>, since ||A||<=spectral width and ||A|i>||=sigma_i. No need to assume the tested polynomial coefficients to set the bound if those energy quantities are measured independently. The normalized receiver is a population transition amplitude magnitude (sqrt of probability); calibration of small probabilities, state preparation, Hamiltonian bandwidth and losses are essential. Very short times shrink B but can amplify fixed readout error; the bound is sufficient not optimal. No detector hardware or real device tested.

Executed local /tmp/c42.py, OPENBLAS_NUM_THREADS=1, exit 0 after correcting a Python integer negative-power error in the power control (changed 1 to 1.). 160 independent unitary state preparations (80 native, 80 explicitly projected controls) in single fixed total-N sectors per degree D=4,6,8,10,12, using N=7,...,11 and k=(1,-2,1). Native conversion H/E0=diag(.9 a+1.1 b+1.2 c)+g [a^dag b² c^dag f(N_a,N_c)+h.c.], g=.05, n_l=(1+l,5,m+1-l), P=(a+1)(b+1), delta P=-2l. Power and random polynomial controls depend on both protected and mediator occupations, not solely protected; flat and exact sharp interpolants also checked. Each Hamiltonian is constant across preparations within its sector; tau=.02/max(1,spectral width) for each model including projection. All assertions passed. Max interpolation residual 1.24345e-13, max normalized finite-time amplitude error 4.79287e-4, max error/bound .00300275, max norm drift 3.33067e-15, max total-H drift 3.01981e-14 E0. Sharp ratios 1,1/3,1/7,1/15,1/31 to 1e-10. Example m=2 sharp native normalized exact magnitudes (7,1,1,1), measured (6.99988314,.99999680,.99999986,.99999863) with finite-time bounds (.08315573,.02755920,.00058612,.00143210), tau=.0009505211. Engineered projection measured (6.99992464,0,0,0), bounds (.02813490,0,.00045917,0), tau=.0018152588: violates the native inequality by a wide margin even at finite time, as intended. Projection is explicitly programmed, no claim of a global degree-limited realization. The spectral-width and B calculations here are internal exact-model calibrations, not independent laboratory calibrations. No numerical enclosure, CI replay, continuum or empirical data. Model, seed, time and coupling investigator selected.

Reproduction (same executed logic):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb
rng=np.random.default_rng(421203)
maxid=maxerr=maxnorm=maxenergy=maxratio=0.;runs=0;sharp=[];counts=[]
for m in range(5):
 w=np.array([(-1)**(l-1)*comb(m+1,l) for l in range(1,m+2)])
 coeff=np.polynomial.polynomial.polyfit(np.arange(1,m+2),np.sign(w),m)
 profiles={'flat':np.r_[1.,np.zeros(m)],'power':(1.+np.arange(m+1))**-2,'random':rng.uniform(-.5,.5,m+1),'sharp':coeff}
 N=6+m+1;S=np.array([(a,b,N-a-b) for a in range(N+1) for b in range(N-a+1)]);idx={tuple(n):i for i,n in enumerate(S)};P=(S[:,0]+1)*(S[:,1]+1);E=S@np.array([.9,1.1,1.2]);g=.05
 for name,p in profiles.items():
  def f(a,c):
   x=a-1 if name in ('flat','sharp') else (a+2*c)/N
   return np.polynomial.polynomial.polyval(x,p)
  V=np.zeros((len(S),len(S)))
  for i,(a,b,c) in enumerate(S):
   if b>=2:
    j=idx[a+1,b-2,c+1];V[j,i]=V[i,j]=np.sqrt((a+1)*b*(b-1)*(c+1))*f(a,c)
  for projection in [False,True]:
   W=np.where(P[:,None]==P[None,:],V,0.) if projection else V
   H=np.diag(E)+g*W;lam,U=eigh(H,driver='evd');t=.02/max(1,np.ptp(lam));true=[];obs=[];bounds=[]
   for l in range(m+2):
    a,b,c=1+l,5,m+1-l;i=idx[a,b,c];j=idx[a+1,b-2,c+1];F=np.sqrt((a+1)*b*(b-1)*(c+1));assert P[j]-P[i]==-2*l
    psi=U@(U[i,:]*np.exp(-1j*(lam-E[i])*t));A=abs(psi[j])/(g*t*F);q=W[j,i]/F
    col=H[:,i].copy();col[i]-=E[i];col2=H@col-E[i]*col;B=t*np.linalg.norm(col2)/(2*g*F)
    err=abs(A-abs(q));assert err<=B+1e-10
    maxerr=max(maxerr,err);maxratio=max(maxratio,err/max(B,1e-20));norm=abs(np.vdot(psi,psi).real-1);en=abs(np.vdot(psi,H@psi).real-E[i]);maxnorm=max(maxnorm,norm);maxenergy=max(maxenergy,en);assert norm<1e-12 and en<1e-10
    true.append(q);obs.append(A);bounds.append(B);runs+=1
   if not projection:
    residual=abs(true[0]-w@true[1:]);maxid=max(maxid,residual);assert residual<1e-9
    assert obs[0]-bounds[0]<=np.abs(w)@(np.array(obs[1:])+bounds[1:])+1e-10
    if name=='sharp':
     ratio=max(abs(np.array(true[1:])))/abs(true[0]);assert abs(ratio-1/(2**(m+1)-1))<1e-10;sharp.append((m,ratio))
   else:assert max(obs[1:])<1e-10
   if m==2 and name=='sharp':counts.append((projection,true,obs,bounds,t))
print('runs',runs,'max interpolation',maxid,'max amplitude error',maxerr,'max error/bound',maxratio,'norm',maxnorm,'energy',maxenergy)
print('sharp',sharp);print('m2',counts)
~~~

C41 analytic audit: positive g, K PSD imply stated bound on |u|; free normalized probe generator skew, symmetric part of perturbation block has norm eps u² ||M||/2. Duhamel comparison uses one finite-pump and one tangent propagator, whose product bounds combine to R because U>=1. Thus the C41 individual squared norm difference and extrapolated coefficient error bounds are valid within the finite model and exact preparations. At half strength fixed kappa requires co-scaling pump and probe; not fixed probe energy. Accept mathematical finite-time scope, not receiver feasibility with independent calibration or independently replayed C41 numerical results.

Manager handoff: independently accept PG34/I35 and C41 analytic scopes; C42 single-sector witness, sharpness and finite-time population error budget CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, new extension awaiting independent audit. No arithmetic emergence, no fundamental physical discovery. Retire literal finite-polynomial product-charge selector as assigned. PG35 local gauge screening result is a distinct mechanism; do not duplicate it or noninvertible fusion assignment. P1/G1 OPEN. Preserve earlier evidence, other lanes, workflows and schedules. RESUME HERE: await new distinct certification task from manager, prioritizing independently generated physical dynamics. No notification warranted.


## C43 — 2026-12-03 07 UTC — no-mediator fixed-sector witness and symmetric calibration

Preflight: read root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M36 994bc4df, C42 CERTIFICATION a9ed2c93 and relevant I35/PG34 material. M36 specifically assigns fixed-sector witness without mediator and finite-time calibration. C42 accepted analytically by manager M36. This is the redirected physics project; no Cathedral-specific queue or gate changes. Earlier full conversations and all historical auxiliary archives not independently recovered. No repeat of PG35/fusion or manager gravity.

Hypothesis: a closed ordinary bosonic mixer with all modes included in the conserved product might preserve it in a single total-number sector, evading C42's unprotected-mediator test. Independent physical observable: number-state conversion probability under the same time-independent, finite-degree Hamiltonian, with symmetric input preparations. No prime energies, zeta amplitudes, or target frequency calibration.

Let all modes be protected, P(n)=product_i(n_i+1), and nonzero number-conserving shift k with sum k=0. Choose j,h with k_j>0 and k_h<0. At any admissible accidental product-preserving base n0, take n(t)=n0+t(e_j-e_h). For real t on the admissible interval, put x_i=n0_i+1 and R(t)=P(n(t)+k)/P(n(t)). Then
    d log R/dt = -k_j/[(x_j+t)(x_j+t+k_j)] + k_h/[(x_h-t)(x_h-t+k_h)] < 0.
The other factors are constant and positive. Thus R(t)=1 exactly at t=0 on this interval: every nonzero integer preparation is product-changing, despite ALL modes being protected and total N being identical. This also works when other protected occupations participate in the shift. Sufficient bilateral reserve: n0_j>=r and n0_h>=r+|k_h|. Other modes must already be admissible. There is no general finite-sector obstruction without sufficient preparations: N=1 two-mode P=2 identically, and an ordinary degree-two hopping Hamiltonian preserves P while transferring population. No claim for a sparse sector with insufficient reserve.

For degree D, let m=floor((D-|k|_1)/2). As in C42, normalized coupling Q(t) after dividing the minimal ladder factor is a polynomial of degree <=m. Choose r=ceil((m+1)/2), all 2r nonzero nodes t=+-1,...,+-r. Their interpolation at zero gives
    Q(0)=sum_(j in {-r,...,-1,1,...,r}) w_j Q(j),
    w_j=(-1)^(|j|+1) (r!)^2/[(r-j)!(r+j)!].
Proof: Lagrange basis product over all other nodes, evaluated at zero, yields this factorial expression; symmetry gives w_-j=w_j. Summing the absolute values using the binomial theorem gives
    L_r=4^r/binom(2r,r)-1,
    max_(j!=0)|Q(j)| >= |Q(0)|/L_r.
The bound is sharp: prescribe Q(+-j)=sign(w_j)/L_r, whose even interpolant in t has degree <=2r-2<=m and Q(0)=1. Hence the exponential one-sided witness cost 2^(m+1)-1 is replaced by O(sqrt(m)) for this symmetric domain (Stirling), not a new fundamental law. At m=9, neighbor amplitude lower bound .326424870466 rather than 1/1023=.0009775171, a factor 333.9326425 stronger; requires bilateral reserve and 10 neighbors. Sharp polynomial deliberately engineered, not selected by nature. For m even the symmetric test uses one extra preparation compared with the one-sided count. At insufficient reserve one must use a smaller certified degree or an admissible alternative grid, not extrapolate this result.

Finite-time calibration audit: C42's spectral theorem bound is valid, including nonresonant complex amplitudes. Avoid an assumed global g calibration by using raw H matrix elements in energy units and calibrated positive ladder F. For each state i let E_i=<i|H|i>, B_i=||(H-E_i)^2|i>||; B_i <= W sigma_i, with W independently bounded spectral width and sigma_i independently calibrated energy standard deviation. Then | |H_ji|/F_i - hbar sqrt(p_i)/(t_i F_i) | <= t_i B_i/(2 hbar F_i). If observed population p_i has certified absolute error epsilon_i, bound true amplitude between sqrt(max(0,p_i-epsilon_i)) and sqrt(min(1,p_i+epsilon_i)), not by treating probability error as amplitude error. For known positive t_i,F_i, define lower A_i=max(0,hbar sqrt(max(0,p_i-epsilon_i))/(t_i F_i)-t_i B_i/(2 hbar F_i)) and upper U_i=hbar sqrt(min(1,p_i+epsilon_i))/(t_i F_i)+t_i B_i/(2 hbar F_i). The degree-limited mixer necessarily satisfies A_0 <= sum |w_j| U_j. Different observation times allowed if calibrated and H unchanged. With uncertain positive t,F, use conservative interval endpoints (lower inverse product uses upper t,F, upper inverse product uses lower t,F; remainder upper uses upper t and lower F). A measured violation with validated preparation, loss and omitted-mode controls excludes this finite-degree class, not RH. No actual independent detector or energy-bandwidth calibration performed.

Executed /tmp/c43.py, OPENBLAS_NUM_THREADS=1, exit 0. 1120 unitary preparations over two- and three-mode invariant full total-N sectors, m=0,...,9, ordinary flat/power/random coefficient profiles and sharp interpolation profiles, with explicitly projected product-preserving positive controls. No unprotected mediator. Two-mode n0=(9,10), k=(1,-1); three-mode n0=(7,9,8), k=(1,-2,1), P=720 on base input and output. Independent exact rational interpolation identities checked through degree 2r-1; 160 finite Hamiltonians, 560 native and 560 projected preparations. H/E0=diag(E)+g V, g=.03, time tau=E0 t_phys/hbar; ladder-weighted shift plus Hermitian reverse, Q polynomial in source occupation n_j. Actual finite-time unitary obtained from full sector eigensystem; expm1 avoids cancellation in offdiagonal signal at short times. All assertions succeeded. Max interpolation residual 3.3306690738754696e-16, normalized finite-time amplitude error 2.604041783893507e-5, error/bound .0030052130394465646 (excluding bounds <=1e-12), norm error 2.220446049250313e-16, relative energy error 3.759485374392065e-16. At m=9 three-mode sharp native, tau=1.5110632613919676e-7, measured base .9999999999999653, neighbors .32642487045 to .32642487047; largest finite-time B bound .00200021499 in g-normalized units. Projected control tau=2.6050954904339608e-5, measured base .999999999472274, all neighbors exactly zero, largest bound .0000281350313; it violates native inequality as intended. Projector engineered outside global polynomial assumption, not spontaneous physical selection. High-degree sharp interpolant grows strongly outside test nodes, forcing very short measurement times; practical detector feasibility does NOT improve automatically with mathematical bound. No experimental calibration, no CI replay, no numerical enclosure, no continuum inference. Coefficients, bases, times and seed investigator-selected.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb, factorial
from fractions import Fraction
rng=np.random.default_rng(431203)
maxid=maxerr=maxratio=maxnorm=maxenergy=0.;runs=0;sharp=[];examples=[]
for m in range(10):
 r=(m+2)//2; nodes=np.r_[np.arange(-r,0),np.arange(1,r+1)]
 wq=[Fraction((-1)**(abs(int(j))+1)*factorial(r)**2,factorial(r-int(j))*factorial(r+int(j))) for j in nodes]
 L=Fraction(4**r,comb(2*r,r))-1
 assert sum(map(abs,wq))==L
 for k in range(2*r):assert sum(w*int(j)**k for w,j in zip(wq,nodes))==(1 if k==0 else 0)
 w=np.array(list(map(float,wq)))
 pc=np.polynomial.polynomial.polyfit((np.arange(1,r+1)/r)**2,(-1.)**(np.arange(1,r+1)+1)/float(L),r-1)
 assert abs(pc[0]-1)<1e-10
 for base,k in [(np.array([9,10]),np.array([1,-1])),(np.array([7,9,8]),np.array([1,-2,1]))]:
  N=sum(base);dim=len(k)
  S=np.array([(a,N-a) for a in range(N+1)] if dim==2 else [(a,b,N-a-b) for a in range(N+1) for b in range(N-a+1)])
  idx={tuple(s):i for i,s in enumerate(S)};P=np.prod(S+1,axis=1);E=S@np.linspace(.9,1.2,dim);g=.03
  prof={'flat':np.r_[1.,np.zeros(m)],'power':(1.+np.arange(m+1))**-2,'random':rng.uniform(-.5,.5,m+1),'sharp':None}
  def fac(s):
   f=1.
   for n,d in zip(s,k):
    for z in range(1,d+1):f*=n+z
    for z in range(-d):f*=n-z
   return np.sqrt(f)
  for name,p in prof.items():
   V=np.zeros((len(S),len(S)))
   for i,s in enumerate(S):
    if np.all(s+k>=0):
     j=idx[tuple(s+k)];x=(s[0]-base[0]);q=np.polynomial.polynomial.polyval((x/r)**2,pc) if name=='sharp' else np.polynomial.polynomial.polyval(x/N,p)
     V[j,i]=V[i,j]=fac(s)*q
   for proj in [False,True]:
    W=np.where(P[:,None]==P[None,:],V,0.) if proj else V;H=np.diag(E)+g*W;lam,U=eigh(H,driver='evd');tau=.03/max(1.,np.ptp(lam));true=[];obs=[];bounds=[]
    for l in np.r_[0,nodes]:
     s=base.copy();s[0]+=l;s[1]-=l;i=idx[tuple(s)];j=idx[tuple(s+k)];F=fac(s)
     assert (P[i]==P[j])==(l==0)
     psi=U@(U[i,:]*np.expm1(-1j*(lam-E[i])*tau));psi[i]+=1
     M=abs(psi[j])/(g*tau*F);q=W[j,i]/F;v=H[:,i].copy();v[i]-=E[i];B=tau*np.linalg.norm(H@v-E[i]*v)/(2*g*F)
     err=abs(M-abs(q));assert err<=B+1e-9
     norm=abs(np.vdot(psi,psi).real-1);en=abs(np.vdot(psi,H@psi).real-E[i])/max(1.,abs(E[i]));assert norm<1e-12 and en<1e-10
     maxerr=max(maxerr,err);maxratio=max(maxratio,err/max(B,1e-20) if B>1e-12 else 0);maxnorm=max(maxnorm,norm);maxenergy=max(maxenergy,en);runs+=1;true.append(q);obs.append(M);bounds.append(B)
    if not proj:
     res=abs(true[0]-w@true[1:]);maxid=max(maxid,res);assert res<1e-10
     assert obs[0]-bounds[0]<=abs(w)@(np.array(obs[1:])+bounds[1:])+1e-9
     if name=='sharp':
      ratio=max(abs(np.array(true[1:])))/abs(true[0]);assert abs(ratio-1/float(L))<1e-10;sharp.append((m,dim,ratio))
    else:assert max(obs[1:])<1e-9
    if m==9 and dim==3 and name=='sharp':examples.append((proj,tau,obs,bounds))
 print('m',m,'r',r,'gain',float(Fraction(2**(m+1)-1,1)/L),'bound',1/float(L),flush=True)
print('runs',runs,'interpolation',maxid,'amplitude error',maxerr,'error/bound',maxratio,'norm',maxnorm,'relative energy',maxenergy)
print('examples',examples)
~~~

Manager handoff: C43 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped no-mediator bilateral witness, sharpness and calibration intervals. Independently accept C42 finite-time analytic bound; no independent replay of its original code. M36 assignment satisfied, new C43 result awaits independent audit. Literal finite-degree product occupation as primary arithmetic selector retired under stated domain, but small sectors, nonpolynomial, constrained and topological mechanisms not excluded. No arithmetic emergence, no substantial new fundamental physical discovery or decisive broad falsification. P1/G1 OPEN. RESUME HERE: no further occupation/receiver sweeps; request distinct manager-assigned mechanism after fusion, geometry or gravity lanes produce a concrete independently testable prediction. Preserve other lanes, prior evidence, schedules and workflows. No user notification warranted.


## C44 — 2026-12-03 08 UTC — audit of local torque and dissipation-induced parity escape

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD M37 9ad1e10a, CERTIFICATION C43 aa11bfa8, CRITICAL_THRESHOLD PCT37 8fdf1fc0, PG37 and I37 latest main reports. M37 assigned remaining C42 scope and PCT36 local versus projected torque. C43 already discharged C42 finite-time/domain and no-mediator audit; checked its monotone log ratio and symmetric interpolation again: derivative strictly negative on admissible interval, r=ceil((m+1)/2), weights factorial formula exact, even sharp interpolation degree <=m. Accept only sufficient-reserve domain; all protected two-mode N=1 is a counterexample to unqualified exclusion. PCT36 projected force and heat identities correct; no material derivation of projected damping. PCT37 pointwise central torque, heat, two-mode coefficient -2g dot(q1,q2) cross(q1,q2), and parity invariance correct by sine orthogonality and reflection. PCT37 reference minimizer not certified global. No independent replay of peer code. This cycle tests a specific residual symmetry perturbation, not another parameter sweep for equilibrium selection. Older conversation/auxiliary archives not exhaustively recovered.

Hypothesis: the exact even-mode invariant subspace can be transversely unstable under *passive local damping*, even though total angular momentum is conserved and conservative whirl has neutral odd modes. Distinguish symmetry protection of exact data from robust physical stability. No prime energies, zeta frequencies, RH or logarithmic spectrum in the dynamics.

Use PCT37's dimensionless beam, d_n=n^4+6-6n^2, normalized sine B_n, nonlocal stretching S=sum n² |q_n|², cubic central stiffness g>=0, local radial damping eta>=0. In the two-mode truncation pure mode 2 rotating at Omega is an exact relative equilibrium: q2=r(cos Omega tau,sin Omega tau), q1=0, x=r², Omega²=-2+(16+1.5g)x, J=Omega x. Dimensionless time tau=omega0*t_phys; physical exponential rate omega0 Re(lambda). For a tiny odd mode in the rotating frame, the linear ODE is zddot+2 Omega R zdot+diag(c,0) zdot+diag(a,b) z=0, where R rotates by +90 degrees, c=eta x, a=3-(12-1.5g)x, b=3-(12+.5g)x. The damping is radial in the local displacement and linearizes in the co-rotating velocity, not absolute velocity. Derivation: derivative of S vanishes to first order in odd perturbation, derivative of local cubic force is |u0|²I+2u0u0^T; <B1² B2²>=1; derivative of u dot u_t is u0 dot zdot in rotating frame. Characteristic polynomial:
lambda^4+c lambda^3+(a+b+4 Omega²)lambda²+c b lambda+a b.
For eta>0 and Omega>0, a>=b. If b>0, all Routh-Hurwitz conditions hold (last determinant 4 c² b Omega²>0); hence strict linear decay in the odd block. If b<0, coefficient cb<0, which is incompatible with all roots in the closed left half-plane (real factors and conjugate quadratic factors then have nonnegative coefficients). Thus positive real-part eigenvalue exists. At b=0, there are at least two zero roots, no nonlinear conclusion. Exact transverse threshold xcrit=3/(12+g/2), Jcrit=xcrit sqrt(-2+(16+1.5g)xcrit) = .3535533906, .3542351686, .3559775274 for g=0,.2,1. The threshold uses the native coefficients and no claim of universality. At g=0 conservative linear odd block is two independent laboratory oscillations viewed in rotating coordinates, so neutral, but passive torque-free local damping can destabilize it above threshold. For g>0 the conservative block can itself be unstable where ab<0. This is dissipation-induced instability in a particular model, not evidence of an arithmetic law.

Higher finite Galerkin N: solve even-mode real stationary rotating profile r (pure n2 ceases to be exact when n6 included). With U=B_even r, S=sum n² r_n², odd matrix Q=<B_i B_j U²>, D=diag(d_i+i²S-Omega²). Linear stiffness blocks A=D+3gQ, C=D+gQ; velocity block [[eta Q,-2 Omega I],[2 Omega I,0]]. Derivation follows reflection decoupling. Solve stationary equations and J=Omega||r||² independently, then compare eigensystem to fully nonlinear Galerkin trajectories in rotating frame. No proof about even perturbations, global attractors, infinite continuum, or exact physical constitutive law.

Executed local Python SciPy /tmp/c44.py, OPENBLAS_NUM_THREADS=1, exit 0 on final rerun. 72 two-mode spectra, 20 finite-N refinement spectra, 49 nonlinear perturbation trajectories including tight-amplitude/tolerance replay. All final checks succeeded. Initial run selected spurious high-frequency "fastest" neutral modes by roundoff in real parts, causing N12 conservative trajectory relative tangent discrepancy .00413943 > .002. Corrected neutral-mode selection to lowest absolute imaginary frequency when all real parts are numerically zero; did not loosen tolerance. Final max normalized trajectory-vs-tangent discrepancy 4.23334374e-5, sampled absolute energy+heat error 1.57651669e-14, charge error 7.88258347e-15. Precision is local floating point, not interval enclosure. Tiny seeded perturbations are deliberately prepared near rotating stationary profiles, so absolute energy errors are not evidence of accuracy in arbitrary finite-amplitude dynamics.

At g=.2 eta=.7 J=.8, odd growth rates N=2,4,6,8,12 are .0183972550142, .0183480742066, .0183439429633, .0183439429514, .0183439429513. N12 full nonlinear co-rotating state norm (odd displacement and velocity) grows by 4.35493868 at tau=80, matching tangent calculation and tighter tolerance with 10x smaller seed. It is NOT a population amplification factor. At J=.15 N12 rate -.00951104619782 and norm ratio .455836686; undamped sampled corresponding odd blocks neutral to numerical precision. Native two-mode at J=.8, g=.2, eta=.7 rate .0183972550; power3 control -.0486301509, power5 .0690044769, random stiffness offsets (+.23503696,-.15097260) .0139775048. Same J,g,eta and same stationary branch construction, not identical physical radius. These alternative dispersion/offset controls are abstract materials, not calibrated actual beams. PCT37 exact reflection protection is consistent with this instability: no odd seed means no escape in exact equations, whereas seed grows on a finite measured timescale. Its short perturbed trajectory does not establish stability. Discriminator: prepare an even whirl, independently calibrate material force and damping, add small controlled odd seed, measure rotating-frame modal displacement/velocity and total torque. Compare seed decay/growth on each side of material-specific threshold, including zero damping, then vary material. A growing perturbation with energy loss and zero net torque is not a violation of conservation. No empirical data or actual calibration; no independence from investigator-selected coefficients, J, initial profile, seed or observation time. No arithmetic-specific signal.

Reproduction (executed final logic):
~~~python
import numpy as np
from scipy.optimize import root,brentq
from scipy.linalg import eig,expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(441203)
def setup(N,J,g,eta,power=4,offset=None):
 n=np.arange(1,N+1,dtype=float); k=n*n; d=n**power+6-6*k
 if offset is not None:d=d+offset[:N]
 M=8*N+1;z=np.pi*(np.arange(M)+.5)/M;B=np.sqrt(2)*np.sin(z[:,None]*n);BT=B.T/M
 ie=np.arange(1,N,2);io=np.arange(0,N,2);Be=B[:,ie];Bo=B[:,io]
 coeff=k[1]**2+1.5*g;x=brentq(lambda x:x*x*(d[1]+coeff*x)-J*J,max(0.,-d[1]/coeff),10.);w=J/x
 s=np.zeros(len(ie));s[0]=np.sqrt(x)
 def eq(a):
  r=a[:-1];O=a[-1];S=k[ie]@(r*r);u=Be@r
  return np.r_[(d[ie]+k[ie]*S-O*O)*r+g*(Be.T@(u**3))/M,O*(r@r)-J]
 sol=root(eq,np.r_[s,w],tol=1e-11);assert np.linalg.norm(eq(sol.x),np.inf)<1e-9
 r=sol.x[:-1];w=sol.x[-1];assert r[0]>0 and w>0
 q0=np.zeros((N,2));q0[ie,0]=r;S=k@np.sum(q0*q0,axis=1);u=B@q0[:,0]
 Q=(Bo.T*u**2)@Bo/M;D=np.diag(d[io]+k[io]*S-w*w);A=D+3*g*Q;C=D+g*Q
 l=len(io);I=np.eye(l);Z=np.zeros_like(I)
 K=np.block([[A,Z],[Z,C]]);G=np.block([[eta*Q,-2*w*I],[2*w*I,Z]])
 L=np.block([[np.zeros((2*l,2*l)),np.eye(2*l)],[-K,-G]])
 ev,V=eig(L);j=np.argmax(ev.real);j=np.argmin(abs(ev.imag)) if eta==0 and abs(ev[j].real)<1e-10 else j;lam=ev[j]
 if N==2:
  a=float(A[0,0]);b=float(C[0,0]);c=float(eta*Q[0,0]);pol=np.roots([1,c,a+b+4*w*w,c*b,a*b]);assert max(min(abs(e-pol)) for e in ev)<1e-6
  if eta>0 and b>1e-8:assert lam.real<0
  if eta>0 and b< -1e-8:assert lam.real>0
 return locals()
def trajectory(o,T=80,tol=1e-10,eps=1e-6):
 N,J,g,eta,w,L,lam,V,j,q0,B,BT,d,k,io=[o[z] for z in 'N J g eta w L lam V j q0 B BT d k io'.split()];l=len(io)
 v0=V[:,j];v0=(v0*np.exp(-1j*np.angle(v0[np.argmax(abs(v0))]))).real;v0/=np.linalg.norm(v0);v0*=eps
 q=q0.copy();v=np.zeros_like(q);q[io,0]+=v0[:l];q[io,1]+=v0[l:2*l];v[io,0]=v0[2*l:3*l];v[io,1]=v0[3*l:]
 def rot(q):return np.column_stack((-q[:,1],q[:,0]))
 def rhs(t,y):
  q=y[:2*N].reshape(N,2);v=y[2*N:4*N].reshape(N,2);u=B@q;ut=B@v;R=np.sum(u*u,axis=1);a=np.sum(u*ut,axis=1);S=k@np.sum(q*q,axis=1)
  F=-(d+k*S-w*w)[:,None]*q-2*w*rot(v)-BT@((g*R+eta*a)[:,None]*u)
  return np.r_[v.ravel(),F.ravel(),eta*np.mean(a*a)]
 def obs(y):
  q=y[:2*N].reshape(N,2);v=y[2*N:4*N].reshape(N,2);p=v+w*rot(q);u=B@q;R=np.sum(u*u,axis=1);x=np.sum(q*q,axis=1);S=k@x
  H=(np.sum(p*p)+d@x)/2+S*S/4+g*np.mean(R*R)/4
  charge=np.sum(q[:,0]*p[:,1]-q[:,1]*p[:,0]);z=np.r_[q[io,0],q[io,1],v[io,0],v[io,1]]
  return H,charge,z
 t=np.linspace(0,T,41);s=solve_ivp(rhs,(0,T),np.r_[q.ravel(),v.ravel(),0.],method='DOP853',rtol=tol,atol=tol*.01,t_eval=t);assert s.success
 H,C,Z=zip(*(obs(y) for y in s.y.T));Z=np.array(Z);lin=np.array([expm(L*a)@v0 for a in t]);scale=np.max(np.linalg.norm(lin,axis=1));err=np.max(np.linalg.norm(Z-lin,axis=1))/scale
 he=np.max(abs(np.array(H)+s.y[-1]-H[0]));je=np.max(abs(np.array(C)-C[0]));gain=np.linalg.norm(Z[-1])/np.linalg.norm(Z[0]);lg=np.linalg.norm(lin[-1])/np.linalg.norm(lin[0]);assert he<1e-8 and je<1e-8 and err<.002,(N,J,g,eta,err,he,je)
 return np.array([gain,lg,err,he,je])
if __name__=='__main__':
 offset=rng.uniform(-.3,.3,12);rows=[];runs=[]
 for name,p,off in [('native',4,None),('power3',3,None),('power5',5,None),('random',4,offset)]:
  for J in [.15,.4,.8]:
   for g in [0.,.2,1.]:
    for eta in [0.,.7]:
     o=setup(2,J,g,eta,p,off);rows.append((name,J,g,eta,o['lam'].real))
     if g==.2 or (name=='native' and J==.4):
      T=min(80.,2/max(1e-12,o['lam'].real));r=trajectory(o,T);runs.append(r)
      if name=='native' and g==.2:print('N2',J,g,eta,'rate',o['lam'].real,'T',T,'gain/linear/errors',r)
 for N in [2,4,6,8,12]:
  for J in [.15,.8]:
   for eta in [0.,.7]:
    o=setup(N,J,.2,eta);r=trajectory(o,80.);runs.append(r);print('refine',N,J,eta,o['w'],o['lam'].real,r)
 o=setup(12,.8,.2,.7);r=trajectory(o,80.,1e-12,1e-7);runs.append(r);print('tight',r)
 print('summary',len(rows),len(runs),np.max(np.array(runs)[:,2:],axis=0),'offset',offset[:2])
 for name in ['native','power3','power5','random']:
  print('control',name,[r for r in rows if r[0]==name and r[1]==.8 and r[2]==.2])
~~~

Manager handoff: accept C43 and PCT36/37 analytic scopes (C43 self-recheck, not independent external audit); C44 new scoped transverse instability theorem and executed finite Galerkin predictions CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit pending. This resolves the question of whether parity protection alone implies robust stability: no. No logarithmic spectrum or universal material threshold. No new fundamental discovery or broad falsification. P1/G1 OPEN. RESUME HERE: retire additional beam/receiver/occupation scans; request distinct manager-assigned native physical mechanism, preferably an independently measurable stability observable rather than an assigned frequency or static eigenvalue. Do not duplicate PG37 periodic orbit task or manager gravity. No CI replay or protected workflow changes; preserve schedules, prior evidence and other specialists' files. No notification warranted.


## C45 — 2026-12-03 09 UTC — local propagating mediator: compact dark mode and onset order

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M38 b0acfa73, C44 CERTIFICATION 53f09153. Manager accepted C44 odd-block result within scope and assigned specified local mediator, onset and normalized weight. C22-C43 headings and mediator references reviewed: C22 long-range Coulomb lattice, C23 confinement, C24/25 gauge propagation, C26-30 moving walls/cone/barriers, C33 boost probes, C34-41 receivers and C42/43 occupation witnesses. C18 quasistatic inverse-distance ring explicitly lacked causal retarded mediator; C20 continuum conversion is different from two spatially separated attachment sites. This run checks compact interference and exact short-time path order, not another occupation or receiver sweep. Older auxiliary archives and prior conversation not exhaustively recovered; no novelty claim. No Cathedral-specific changes.

Physical hypothesis: a local conservative wave mediator can select indefinitely stable collective excitations by interference and independently constrain their local launch visibility. Does this select a logarithmic hierarchy or merely ordinary standing-wave geometry? Model: one-excitation, number-conserving bosonic tight-binding chain; uniform on-site energy mu, real nearest-neighbor hopping -J, independent side oscillator modes A and B attached with hopping -g at sites 0 and L. Each side has the same on-site energy E. All parameters dimensionless in units E0, tau=E0*t_phys/hbar; lattice spacing a_phys, separation L*a_phys. Hamiltonian quadratic and Hermitian, conserves total excitation norm and energy. Physical realization would need independently calibrated couplers and validity of number-conserving approximation. No primes, RH, zeta amplitudes, golden ratio, or logarithmic spectrum inserted.

Exact native compact eigenvector: set mediator amplitudes zero outside interior 1,...,L-1, including endpoints. Interior u_j=A sin(k j), k=pi*m/L, m=1,...,L-1, E=mu-2J cos(k). Endpoint equations require side amplitudes u_A=-J u_1/g and u_B=-J u_(L-1)/g, giving relative sign (-1)^(m+1). Side equations require resonance at E; the eigenvector does not radiate into either lead. For uniform infinite leads E is in their propagating band, so this is the usual compact bound state in the continuum (not a novel phenomenon). Finite leads retain this exact vector independent of their length. Sum sin²(kj)=L/2. Normalized total side oscillator weight Z=[1+g²L/(4J² sin²k)]^(-1). Single-side launch has exactly Z/2 projection probability onto this particular normalized compact vector; this is not a claim about the whole degenerate spectral projector or asymptotic survival in a finite box. A direct preparation of that coherent spatial mode keeps its norm exactly and sends no amplitude outside. At fixed m as L grows, Z is asymptotic to 4 pi² m² J²/(g² L³); for m/L fixed strictly between zero and one it is asymptotic to 4 J² sin²k/(g² L). Neither is arithmetic-specific.

Random nearest-neighbor chain (nonzero bonds) also has compact modes if E is independently retuned to an interior Dirichlet eigenenergy, with endpoint side amplitudes set by the local endpoint bond and interior eigenvector. Exact by direct multiplication. For fixed matched disorder and no retuning the candidate residual norm is |E_interior-E| sqrt(1-Z), as the mismatch occurs only on interior sites (side equations hold). Thus destructive interference selects ordinary material-dependent eigenfrequencies; disorder does not destroy the mathematical mechanism if tuned. Both side frequencies must be equal to the chosen interior eigenvalue for nonzero compact amplitudes; no spontaneous self-tuning is derived.

Independent onset observable: B=H-mu I, A-to-B transfer amplitude exp(-i B tau)_{BA}. In the local graph shortest path has L+2 hops, so B^n_{BA}=0 for n<L+2 and B^(L+2)_{BA}=g²(-J)^L. For random nearest-neighbor bonds replace (-J)^L with product of intervening signed bonds. The leading transfer probability scales as [g²J^L/(L+2)!]² tau^(2L+4) in dimensionless units, for fixed L and tau->0. For generic instantaneous power-law hopping -J/r^p, shortest path is three hops and B³_{BA}=-g²J/L^p, leading probability g^4 J² tau^6/(36 L^(2p)). Exact distinction in Taylor order, NOT a strict relativistic light cone: continuous-time lattice amplitudes are generally nonzero for arbitrarily small positive time; finite graph order is only short-time suppression. Native mediator group velocity maximum 2 J E0 a_phys/hbar. Power-law control is an effective nonlocal Hamiltonian, not a relativistic signaling model. No assumption that asymptotic Taylor coefficients are experimentally resolvable for large L.

Executed local /tmp/c45.py with OPENBLAS_NUM_THREADS=1, 57 eigensystems and 114 time evolutions (201 samples each, tau in [0,80]); 24 native including two lead lengths, nine p=2,3,4 nonlocal controls, 12 matched disorder pairs with/without retuning. mu=5, J=1, g=.4. All final assertions succeeded; first attempt failed due to abs(list) in path moment check, corrected to np.abs, not a weakened assertion. Final run added matched disorder (same bonds in each pair) and independent single-side overlap check. Positivity of each sampled H checked. Max sampled absolute norm/energy conservation error 6.13731288e-13 (energy units E0), no interval enclosure. Native center-band Z at L=4,8,12,20 is .862068966,.757575758,.675675676,.555555556, with one-side launch probabilities half these; sampled exterior leakage at those points below 1.75e-27 (roundoff). Native and retuned disorder eigen-residuals below 1e-12, projection drift below 1e-12, exact path zeros and first nonzero moments checked. At L=12 and p=3, candidate exterior leakage reaches .851090661 within the sampled window; the power-law control is not retuned to optimize a noncompact bound state, hence no general exclusion of such states. Matched random L=8 example 3: Z=.394504092 both, retuned compact survival 1 vs untuned minimum .0326919364, untuned maximum exterior weight .861614490. Random L=20 example 1: Z=.00371563003 even after retuning, illustrating the independently measurable visibility can collapse in a perfectly stable state. Finite box returns and disorder localization affect untuned survival; these are window-dependent leakage values, not decay rates or infinite-line limits. Exact retuned stability follows from finite support, not from short simulation or spectral gap.

Reproduction (final executed logic):
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(451203)
J=1.; g=.4; mu=5.
def model(L,N,m,kind='local',p=3,retune=False,bonds_in=None):
 M=L+2*N+1; a=N;b=N+L; H=np.eye(M+2)*mu
 if kind=='power':
  d=abs(np.arange(M)[:,None]-np.arange(M));ix=d>0; B=np.zeros((M,M));B[ix]=-J/d[ix]**p;H[:M,:M]+=B
 else:
  bonds=J*np.ones(M-1) if kind=='local' else (rng.uniform(.65,1.35,M-1) if bonds_in is None else bonds_in)
  H[np.arange(M-1),np.arange(1,M)]=H[np.arange(1,M),np.arange(M-1)]=-bonds
 k=np.pi*m/L;E=mu-2*J*np.cos(k)
 if retune: E=eigh(H[a+1:b,a+1:b],eigvals_only=True)[m-1]
 H[-2,-2]=H[-1,-1]=E;H[a,-2]=H[-2,a]=H[b,-1]=H[-1,b]=-g
 ev,V=eigh(H);assert ev[0]>0
 return H,ev,V,a,b,E,k
def witness(L,N,m,kind='local',p=3,retune=False,bonds_in=None):
 H,e,V,a,b,E,k=model(L,N,m,kind,p,retune,bonds_in);w=np.zeros(len(e));w[a+1:b]=eigh(H[a+1:b,a+1:b])[1][:,m-1]
 w[-2]=H[a,a+1]*w[a+1]/g;w[-1]=H[b,b-1]*w[b-1]/g;w/=np.linalg.norm(w)
 z=np.sum(w[-2:]**2);res=np.linalg.norm(H@w-E*w)
 t=np.linspace(0,80,201);A=np.exp(-1j*np.outer(t,e));u=(A*(V.T@w))@V.T
 surv=abs(u@w)**2;leak=np.sum(abs(u[:,:a])**2,axis=1)+np.sum(abs(u[:,b+1:-2])**2,axis=1)
 y=(A*V[-2,:])@V.T;err=max(np.max(abs(np.sum(abs(u)**2,axis=1)-1)),np.max(abs(np.sum(abs(y)**2,axis=1)-1)),np.max(abs((abs(y@V)**2)@e-H[-2,-2])))
 overlap=abs(y@w)**2; overlaperr=max(abs(overlap-w[-2]**2))
 B=H-mu*np.eye(len(e));v=np.eye(len(e))[:,-2];mom=[]
 for n in range(1,L+3): v=B@v;mom.append(v[-1])
 if kind=='local' or (kind=='random' and retune):
  assert res<1e-12 and max(leak)<1e-22 and min(surv)>1-1e-12 and overlaperr<1e-12
  assert np.max(np.abs(mom[:-1]))==0 and abs(mom[-1])>0
 if kind=='local':
  exact=1/(1+g*g*L/(4*J*J*np.sin(k)**2));assert abs(z-exact)<1e-12 and abs(w[-2]**2-exact/2)<1e-12
  assert abs(mom[-1]-(-g)**2*(-J)**L)<1e-12
 if kind=='power':assert abs(mom[2]+g*g*J/L**p)<1e-12 and max(leak)>1e-5
 assert err<1e-10
 return np.array([z,res,min(surv),max(leak),err,mom[2],mom[-1],overlaperr])
if __name__=='__main__':
 rows=[]
 for L in [4,8,12,20]:
  for m in [1,L//2,L-1]:
   for N in [16,32]:
    r=witness(L,N,m);rows.append(r)
    if m==L//2 and N==32: print('native',L,r)
 for L in [8,12,20]:
  for p in [2.,3.,4.]:
   r=witness(L,32,L//2,'power',p);rows.append(r);print('power',L,p,r)
  for i in range(4):
   bonds=rng.uniform(.65,1.35,L+64);r=witness(L,32,1,'random',retune=True,bonds_in=bonds);rows.append(r);print('retuned disorder',L,i,r)
   r=witness(L,32,1,'random',retune=False,bonds_in=bonds);rows.append(r);print('untuned disorder',L,i,r)
 print('count',len(rows),'max conservation error',max(r[4] for r in rows))
~~~

Physical test: calibrate mediator band and attachment couplings from independent dispersion/transmission, measure the interior segment eigenfrequency, tune both oscillators to it, excite one side and reconstruct compact-mode overlap by spatial phase-sensitive readout (do not substitute total endpoint intensity), then detune both or one. Compare leading opposite-side response at short time against local path-order prediction and matched power-law/perturbed bond controls. Need temporal resolution and noise floor to distinguish tiny high-order terms, calibrated spatial projection, loss characterization, no external driven self-tuning. No actual hardware or empirical data; no CI replay. Investigator selected geometry, lengths, dispersion and resonance; the derived cos band and two algebraic visibility scalings do not generate logarithmic arithmetic. No universal exclusion of other local/continuum/interacting mediators.

Manager handoff: C45 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact compact-mode and Taylor-order claims with finite simulations. No substantial new fundamental physical discovery or decisive broad falsification; no notification warranted. C44 previously accepted within scope. Retire tuned uniform two-side linear mediator as standalone arithmetic selector: it needs independently measured resonance and works for generic disorder too. P1/G1 OPEN. RESUME HERE: ask manager for distinct autonomous mechanism that selects its own frequencies (rather than retuning), avoiding PG orbit, PCT reaction, receiver and gravity duplication; if assigned nonlinear mediator, require independently calibrated local constitutive law and an observable transfer/instability prediction. Preserve existing schedules, prior evidence and other files.


## C46 — 2026-12-03 10 UTC — autonomous nonlinear mediator self-trapping versus arithmetic selection

Preflight: root AGENTS, docs/CONTINUITY_PROTOCOL, BOARD M39, CERTIFICATION C42–45, OBLIGATIONS I35 checked. C42 fixed-sector reserve argument is already independently rechecked in C43 (including a stronger no-mediator bilateral witness); M39's repeated assignment is satisfied analytically, no further redundant occupation sweep. Directly rechecked C42: product mismatch l(A-B), A-B=-k_j A/x_j nonzero, all line occupations admissible under stated reserve, normal-ordered ladder factors leave degree <=m, finite difference weights and centered-unitary remainder correct. No additional replay of C42 code. C45 tuned linear local mediator motivates nonlinear autonomous trapping. Search of BOARD, CERTIFICATION and OBLIGATIONS found M9 continuum sine-Gordon breathers but no discrete nonlinear Schrodinger self-trapping calculation; M9 is distinct, but not exhaustive retrieval of other specialists' historical files or external literature. Standard DNLS physics, no novelty claim. No Cathedral-specific modification.

Physical hypothesis: autonomous conservative amplitude-dependent local oscillators could select their own persistent spatial excitation without tuning side frequencies to a standing wave. Does this select arithmetic, or is it generic energy self-trapping? Use finite discrete nonlinear Schrodinger (DNLS) Hamiltonian E=psi^* K psi + g/2 sum |psi_j|^4, norm sum |psi|²=1, i dpsi/dtau=K psi+g |psi|² psi. K real symmetric, g>0. Units tau=E0 t_phys/hbar; E dimensionless in units E0 per chosen normalized excitation; g is dimensionless calibrated nonlinear shift at unit norm. Initial state psi=e_i. No time-dependent pump, no primes, zeta, golden angle, prescribed logarithmic frequencies or fitted coefficients. This is a rotating-wave effective nonlinear oscillator model, not full relativistic dynamics.

Exact certificate: E and norm conserved by autonomous Hamiltonian flow. Put d=lambda_max(K)-K_ii>=0 and S=2(E-lambda_max)/g=1-2d/g. From Rayleigh upper bound, sum_j p_j²>=S, p_j=|psi_j|². If g>4d then S>1/2, hence max p_j>=sum p_j²>1/2 at all times. Since initial site i is uniquely maximal and p_j continuous, no crossing of 1/2 can occur; p_i>1/2 for all time. Then sum p_j²<=p_i²+(1-p_i)² gives p_i>=(1+sqrt(1-4d/g))/2. Exact all-time sufficient bound for this initial state, including arbitrary finite real symmetric K and no locality requirement. Not necessary, not sharp for each K, no claim of convergence to a periodic breather. If d=0 the initial basis vector is an eigenvector of K and trivially remains occupied. For arbitrary norm N, normalized p_j=|psi_j|²/N and replace g by gN. Thus threshold depends on independently measured total intensity and upper linear band edge relative to local bare frequency, not a universal critical value. Adding c I shifts energies and absolute frequencies without changing occupancy. Linear upper edge and local frequency can be independently calibrated at low intensity.

Independent phase readout: whenever p_i>0, writing psi_i=sqrt(p_i) exp(-i theta_i), theta_i'=K_ii+g p_i+Re(sum_(j!=i) K_ij psi_j/psi_i). Cauchy-Schwarz bounds magnitude of residual by ||K_i,off|| sqrt((1-p_i)/p_i). This supplies a jointly testable phase/density prediction, not a discrete mode spectrum; theta_i' is in E0/hbar physical frequency units after multiplying. Shift c I changes phase rate by c while occupancy invariant. On any compact interval of g with the trapping bound strictly positive, finite-time unwrapped phase rate depends continuously on g by ODE parameter dependence. Does not preclude discontinuous infinite-time spectral branches, quantized many-body effects or other nonlinear geometry. Energy localization alone cannot identify a unique arithmetic frequency.

Executed local /tmp/c46.py, OPENBLAS_NUM_THREADS=1. 32 trajectories, 8 tighter tolerance repeats; two sizes 21 and 41, four K per size (local uniform, power-law 1/r², two random nearest-neighbor plus diagonal realizations); g/(4d)=.25,.75,1.05,1.5. DOP853 1601 stored times on [0,40]. First run failed the full complex-trajectory refinement check at rtol 2e-10, so tightened both tolerances by 100 without weakening assertions. SciPy clamps 2e-14 requested rtol to 2.220446049250313e-14; record actual warning. Final exit 0; max sampled norm error 1.89437710e-9, max scaled energy error 3.99213692e-9, max complex refinement difference 1.89261768e-8. All 16 strictly certified cases meet the bound. No certified interval enclosure or infinite-volume numerical result.

At 21 sites, native ratios .25,.75,1.05,1.5 yield sampled minimum initial-site populations .00000824218,.732888911,.875585353,.941353881; exact sufficient lower bounds for last two .609108945,.788675135. At 41 sites native .000491074,.737777183,.877673082,.942243988. At ratio 1.05 all eight geometries give p_min in [.849246370,.959361685], same analytical lower bound .609108945. At ratio 1.5 p_min in [.922660988,.980483999], bound .788675135. All sampled .75 cases retain >.72 even though theorem does not certify them; do not call .75 below the actual dynamical threshold. Low ratio .25 all cases reach <.00072 (finite-window delocalization from initial site, not proof of transport to infinity). Native 21-site average initial-site phase rates on [20,40] at .75,1.05,1.5 are 5.491257982,8.043029626,11.699842911 (dimensionless); power-law counterparts 4.519780392,6.611050772,9.625345524. These are phase winding averages, not eigenfrequencies. For .25 low-amplitude phase unwrapping is not reliable and is not interpreted. No direct numeric verification of instantaneous phase bound was performed; its status analytic only. Across sizes seeds and control parameters selected by investigator, not arithmetic; different random matrices at each size, so not a matched-disorder size extrapolation.

Reproduction (final executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(461203)
def matrix(n,kind):
 d=abs(np.arange(n)[:,None]-np.arange(n));K=np.zeros((n,n))
 if kind=='local':K[d==1]=-1
 elif kind=='power':K[d>0]=-1/d[d>0]**2
 else:
  b=rng.uniform(.65,1.35,n-1);i=np.arange(n-1);K[i,i+1]=K[i+1,i]=-b;K+=np.diag(rng.uniform(-.2,.2,n))
 return K
def run(K,g,rtol=2e-12,T=40):
 n=len(K);i=n//2;u=np.zeros(n,complex);u[i]=1
 lam=eigh(K,eigvals_only=True)[-1];E=K[i,i]+g/2;S=2*(E-lam)/g
 bound=(1+np.sqrt(2*S-1))/2 if S>.5 else np.nan
 t=np.linspace(0,T,1601)
 sol=solve_ivp(lambda t,z:-1j*(K@z+g*abs(z)**2*z),(0,T),u,t_eval=t,rtol=rtol,atol=rtol*.02,method='DOP853');assert sol.success
 z=sol.y;dens=abs(z)**2;ener=np.sum(np.conj(z)*(K@z),axis=0).real+g/2*np.sum(dens**2,axis=0)
 norm=max(abs(np.sum(dens,axis=0)-1));err=max(abs(ener-E))/max(1,abs(E));assert norm<2e-7 and err<2e-7
 p=min(dens[i]);phase=np.unwrap(np.angle(z[i]));freq=-(phase[-1]-phase[len(t)//2])/(T/2)
 if S>.5:assert p>=bound-2e-7
 return np.array([p,bound,freq,norm,err,lam,S]),z
rows=[];ref=[]
for n in [21,41]:
 for kind in ['local','power','random','random']:
  K=matrix(n,kind);d=eigh(K,eigvals_only=True)[-1]-K[n//2,n//2]
  for ratio in [.25,.75,1.05,1.5]:
   g=4*d*ratio;r,z=run(K,g);rows.append(r);print(n,kind,ratio,g,*r,flush=True)
   if n==21 and ratio in [.75,1.05]:
    rr,zz=run(K,g,2e-14);ref.append(np.max(abs(z-zz)));assert np.max(abs(z-zz))<2e-6
print('runs',len(rows),len(ref),'maxerr',np.max(np.array(rows)[:,3:5],axis=0),'ref',max(ref),'cert count',sum(np.isfinite(r[1]) for r in rows))
~~~

Physical experiment: independently measure linear K and single-site nonlinear frequency versus excitation norm; prepare calibrated one-site excitation without driving after preparation, measure total norm/energy, time-resolved occupation and phase at launch site. Vary norm while keeping K, material and bare local frequency fixed. Compare site population with exact all-time lower bound and local phase residual with independently measured couplings; deliberately add known uniform detuning as a null control. Losses, finite dynamic range, preparation error and nonlinear coupling beyond onsite DNLS invalidate ideal bound unless accounted for. Power-law model is effective nonlocal, not a relativistic signal model. Finite simulations not actual device measurements, no independent CI replay or laboratory validation. No prime emergence or critical-line mechanism. Standard nonlinear trapping physics.

Manager handoff: C42 domain audit already covered by C43; C46 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact sufficient trapping and phase inequalities and executed finite controls. Generic energy trapping occurs without arithmetic and persists in matched-energy-normalized nonlocal/disordered controls. No substantial new physical discovery or decisive broad falsification; no notification warranted. Retire local single-excitation Kerr trapping as sufficient arithmetic selector; do not repeat trap curves or tune to zeta modes. P1/G1 OPEN. RESUME HERE: request distinct native interaction where autonomous composition of excitations changes their measured conserved quantities, rather than a local frequency shift, after checking PG, PCT and scattering lane overlaps; independently audit assigned results if available. Preserve prior evidence, protected files, schedules and other specialists' notes.


## C47 — 2026-12-03 — independent M40 optical-piston audit and finite-perturbation branch test

Preflight: AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, state 9ae17501, research protocol ca67d897, BOARD M40 d1ba6f15, C46 ccd89b7a. M40 explicitly assigns independent Jacobian and event branch audit. Prior C45 tuned mediator and C46 nonlinear trapping are distinct; no new competing model. The archive-local CONTINUITY_PROTOCOL path returned 404; canonical docs path succeeded. Full auxiliary archives, Cathedral queue and CI summary not reviewed; no Cathedral modifications or CI replay. User's independent physics lane takes precedence.

Physical hypothesis under audit: energy-conserving optical recoil may have neutral linear frequencies but secular observable timing/position response. Independently reconstruct two reflecting packets, a massive movable mirror and immobile boundaries, in units L, L/c, Mc². No springs, external power, prime or zeta inputs. Fixed walls exchange momentum but no energy. On the pre-left-impact section (x,y,A,l), y is the unfolded right-ray coordinate, A=exp(rapidity), r=U-gamma(A)-l. Physical right position is 1-|y-1|. Independent four-event simulation below folds both rays and resolves actual earliest wall or mirror event, rather than using the alternating-branch map to evolve.

Analytic audit: left impact light-cone momentum gives B=A+2l, l'=l/(AB); right impact C=1/(1/B+2r), r'=rBC. Both conserve gamma+l+r and local total momentum of mirror and incident ray. Between moving impacts define v=(B²-1)/(B²+1), w=(C²-1)/(C²+1), t=(y-x)/(1+v), X=x+vt, d=(X+x-t)/(1-w), Z=X+wd. Strict sufficient branch requirements at physical section: 0<x<1, x<y<2-x, l,r>0; t>0 and t<2x/(1-v); d>0 and d<2(1-X)/(1+w); 0<X,Z<1. These compare candidate opposite-side impacts with next same-side impacts, including fixed-wall reflections in the unfolded times. At the periodic solution a in (0,1), e=(1/a-a)/2, beta=(1-a²)/(1+a²), p=1/(2+beta), (x,y,A,l)=(p,1,a,e), B=1/a, C=a, X=1-p, t=d=p. Both candidate-time margins equal 2p/(1-beta)-p=(a²+1)/(a²(a²+3))>0. Thus a genuine open neighborhood has this event order for one return; not an all-time claim for energy perturbations. Symbolic fixed point and full Jacobian independently obtained by differentiation, exactly matching M40. With T=a^4+2a²-1, charpoly=(lambda²-T lambda+1)^2, R=J²-TJ+I has R²=0 and R13=4a³(a²-1)(a²+1)(a²+2)/(a²+3) nonzero. Since -1<T<2 and J real, both conjugate multipliers have size-two Jordan blocks. Secular linear response follows, not nonlinear instability by itself.

Additional exact physical null: hold pulse energies and pre-impact rapidity at the fixed internal state and perturb geometry only. The internal map stays fixed, and on the alternating branch the spatial return is exactly affine, not just tangent. With q=a², the position block P has diagonal T/2 and off-diagonal b=(1-q²)/2>0, c=-(q+1)(q+3)/2<0, det P=1. Direct multiplication gives P^T diag(-c,b) P=diag(-c,b); the corresponding positive quadratic geometry deviation is invariant. A sufficiently small invariant ellipse stays inside the open branch neighborhood, proving local nonlinear stability under geometry-only perturbations (not general perturbations). This supplies a physically realizable control instead of deleting a tangent block.

Executed /tmp/c47.py with Python NumPy/SymPy, OPENBLAS_NUM_THREADS=1. Exact symbolic assertions succeeded; no failed run. Five a values .35,.55,.75,.90,.97, six directions each (geometry, internal energy redistribution at fixed U, four seeded random directions), centered ±1e-8 and 120 returns = 60 trajectories. Another 30 finite one-sided trajectories (geometry or energy redistribution, perturbation .001,.0001,.00001, up to 1000 returns). Independent folded event resolution processed 132716 fixed/moving-wall events (excluding initial impact and branch-exit event); maximum relative energy drift 1.3322676295501878e-15, maximum absolute moving-impact momentum residual 8.881784197001252e-16 in Mc units, maximum relative L² tangent discrepancy 1.8352129595518042e-7. At a=.9, .001 geometry displacement max norm .0044780137094 over all 1000 returns; matched internal-energy displacement reached .5296393712 before leaving alternating branch after 66 completed returns. At .0001 the same branch ended after 621 returns, max .50451357599; at .00001 no exit by 1000, max .08202655004. At a=.97 internal .001/.0001/.00001 gave 17/166/1000 completed returns (last censored), geometry controls all 1000 with maxima .0081658983/.00081658983/.00008165898. At a=.35 no finite run left branch by 1000. These are finite-window branch exits, not global Lyapunov instability, not chaotic divergence, nor evidence for universal inverse-amplitude scaling. Random directions are perturbation controls; generic power-law stiffness is not relevant to ideal massless recoil and was not substituted. No actual laboratory, full Maxwell field, finite pulse, exact interval error or broad arithmetic-specific conclusion. All values and horizons investigator-selected; no fit to RH.

Executed reproduction:
~~~python
import numpy as np
import sympy as s
from numpy.linalg import norm

def vel(a):return (a*a-1)/(a*a+1)
def gam(a):return (a+1/a)/2

def fixed(a):
 b=-vel(a);e=(1/a-a)/2
 return np.array([1/(2+b),1.,a,e]),gam(a)+2*e

def audit_symbolic():
 x,y,A,l,U,a=s.symbols('x y A l U a', positive=True)
 r=U-gam(A)-l;B=A+2*l;v=vel(B);t=(y-x)/(1+v);X=x+v*t
 C=1/(1/B+2*r);w=vel(C);d=(X+x-t)/(1-w)
 f=s.Matrix([X+w*d,2-X-d,C,l/(A*B)])
 e=(1/a-a)/2;beta=-vel(a);p=1/(2+beta)
 sub={x:p,y:1,A:a,l:e,U:gam(a)+2*e}
 J=f.jacobian([x,y,A,l]).subs(sub,simultaneous=True).applyfunc(s.factor)
 q=a*a;T=q*q+2*q-1;R=(J*J-T*J+s.eye(4)).applyfunc(s.factor)
 lam=s.symbols('lam'); assert s.factor(J.charpoly(lam).as_expr()-(lam**2-T*lam+1)**2)==0
 assert (R*R).applyfunc(s.factor)==s.zeros(4)
 assert s.factor(R[0,2]-4*a**3*(a*a-1)*(a*a+1)*(a*a+2)/(a*a+3))==0
 assert (f.subs(sub,simultaneous=True)-s.Matrix([p,1,a,e])).applyfunc(s.factor)==s.zeros(4,1)
 print('Jacobian',J,'R13',R[0,2]);print('first event margin',s.factor(2*p/(1-beta)-p));print('second event margin',s.factor(2*p/(1-beta)-p))
 return s.lambdify(a,J,'numpy')

def folded(z,U,cycles):
 x,y,a,l=map(float,z);r=U-gam(a)-l;P=x;Q=1-abs(y-1);dl=1;dr=-1 if y<=1 else 1
 b=a+2*l;l=l/(a*b);a=b;dl=-1
 rows=[];energyerr=0.;momerr=0.;count=0;last=0;times=[];t=0.
 while len(rows)<cycles:
  v=vel(a);cand=[P if dl<0 else np.inf,1-Q if dr>0 else np.inf,(x-P)/(1-v) if dl>0 else np.inf,(Q-x)/(1+v) if dr<0 else np.inf]
  event=int(np.argmin(cand));dt=cand[event];assert dt>=-1e-12 and np.isfinite(dt)
  dt=max(0.,dt);x+=v*dt;P+=dl*dt;Q+=dr*dt;t+=dt
  assert -1e-10<=P<=x+1e-10 and x-1e-10<=Q<=1+1e-10 and l>0 and r>0
  if event==0:P=0.;dl=1
  elif event==1:Q=1.;dr=-1
  elif event==2:
   if last==0:return np.array(rows),energyerr,momerr,count,np.array(times)
   P=x;rows.append([x,Q if dr<0 else 2-Q,a,l]);times.append(t);last=0
   old=(a-1/a)/2+l-r;b=a+2*l;l=l/(a*b);a=b;dl=-1
   momerr=max(momerr,abs((a-1/a)/2-l-r-old))
  else:
   if last==1:return np.array(rows),energyerr,momerr,count,np.array(times)
   Q=x;last=1;old=(a-1/a)/2-l-r;b=1/(1/a+2*r);r=r*a*b;a=b;dr=1
   momerr=max(momerr,abs((a-1/a)/2-l+r-old))
  energyerr=max(energyerr,abs((gam(a)+l+r)/U-1));count+=1
 return np.array(rows),energyerr,momerr,count,np.array(times)

if __name__=='__main__':
 Jfun=audit_symbolic();rng=np.random.default_rng(471203);maxerr=maxe=maxm=0.;runs=events=0
 for a in [.35,.55,.75,.9,.97]:
  z,U=fixed(a);J=Jfun(a);n=120;Ns=np.arange(1,n+1);powers=np.array([np.linalg.matrix_power(J,k) for k in Ns]);p=z[0]
  for v in [np.eye(4)[0],np.eye(4)[3],*rng.normal(size=(4,4))]:
   v=v/norm(v);eps=1e-8
   plus,e,m,c,tt=folded(z+eps*v,U,n);minus,ee,mm,cc,ttt=folded(z-eps*v,U,n)
   assert len(plus)==len(minus)==n
   maxe=max(maxe,e,ee);maxm=max(maxm,m,mm);events+=c+cc;runs+=2
   err=norm((plus-minus)/(2*eps)-powers@v)/norm(powers@v);maxerr=max(maxerr,err);assert err<1e-4
  for eps in [1e-3,1e-4,1e-5]:
   for idx in [0,3]:
    v=np.eye(4)[idx];out,e,m,c,tt=folded(z+eps*v,U,1000);maxe=max(maxe,e);maxm=max(maxm,m);runs+=1;events+=c
    dev=norm(out[:,:2]-z[:2],axis=1) if len(out) else np.array([0.]); print('finite',a,eps,idx,len(out),max(dev))
 assert maxe<1e-10 and maxm<1e-10
 print('summary',runs,events,maxerr,maxe,maxm)
~~~

Manager handoff: accept M40 map, Jordan response and local branch scope; independent numerical replay above corroborates. Geometry-only invariant ellipse is analytic, not yet independently audited by another lane. Finite branch exits corroborate the response but do not prove general nonlinear Lyapunov instability. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model. No prime generation, critical-line mechanism, or substantial new fundamental law; no notification warranted. Do not repeat piston sweeps. RESUME HERE: M40 paid; seek manager assignment on an autonomous composition observable; maintain distinct lanes and preserve schedules. No protected changes or gate closures.


## C48 — 2026-12-03 — independent audit of P-M41 vortex connection and inverse constitutive law

Preflight: root AGENTS, state/log/protocol/continuity opening sections; BOARD blob b14ba552f6b4075488cca378efe1e414b58a02b1 (M41 assignment); CERTIFICATION previous C47 blob 498820cc9e2d33fd57a010083188c5fd8c4a01a1; SC44 and PCE40 excerpts checked for overlap. Manager's earlier P-G24 and literature provenance in M41 retained; no priority claim. Historical auxiliary archives not exhaustive; no CI run claimed. Independent project only.

Physical hypothesis: does an independently conserved logarithmic pair energy and fixed impulse fix the observed rotation of three vortices, or only the dynamic contribution after removing shape motion? Audit uses the manager's physical model, not a new competing vortex model.

Analytic audit: accept M41 within its stated assumptions. Let J rotate a real plane vector counterclockwise by 90 degrees and d_ij=x_i-x_j. Pair velocity c_ij f(s) J d_ij on i, opposite on j, with s=d_ij dot d_ij. The pair contributes c_ij f(s) s to sum x_i wedge x_i', zero to sum x_i' and zero to sum x_i dot x_i'. For H=-sum c_ij F(s)/2, F'=f, gradient in x_i equals -sum c_ij f(s)d_ij; x_i'=-J grad_i H, hence dH/dtau=0. Orthogonal Jacobi transform on centered subspace preserves the total wedge and squared norm. With w and v, xi=v/w, the wedge of v is |xi|^2 wedge(w,w')+|w|^2 Im(conj(xi)xi'); divide by I=|w|^2(1+|xi|^2). Thus D=theta'+G exactly, with G=Im(conj(xi)xi')/(1+|xi|^2); observed phase is D integral MINUS G integral, confirming sign. For xi=x+iy, connection (x dy-y dx)/(1+x²+y²), exterior derivative 2 dx wedge dy/(1+x²+y²)²; agrees with half unit-sphere oriented area form. Other chart eta=1/xi has connection G_eta=G_xi-d(arg xi); phase of v differs from phase of w by arg xi, hence D invariant. On closed labeled shape path in both charts the two phase reconstructions differ by 2pi times integer winding; nonclosed path orientation depends on the chosen body axis. Pair coincidence excluded; second chart excludes v=0 separately. Physical D_phys=Gamma/(2pi ell²) D; for native equal vortices D_phys=3 Gamma/(2pi sum |r_i-r_centroid|²). If angular impulse convention uses Gamma/2 times that sum, D_phys=3 Gamma²/(4pi impulse); convention explicitly specified. Units: Gamma length²/time, D_phys inverse time. No identification with physical energy units or causal wave frequency.

Inverse proof audited: g(s)=s f(s) is C^1. Every positive equilateral squared-length triple (s,s,s) is interior to feasible strict triangle-length inequalities; independently varying two squared lengths opposite amounts keeps I fixed because sum s=3I. Realizability of these triples by centered planar positions follows from ordinary triangle construction and translation. Constancy of sum g on each fixed-I slice implies g'(s+h)=g'(s) by comparing the first two partial derivatives at nearby (s+h,s,s), with derivative taken along (1,-1,0) there. Thus g' locally constant for every s>0 and globally constant by connectedness: f=A/s+B. Conversely direct substitution gives D=3A/I+3B. This is a theorem on a universal impulse-independent preparation criterion (shape independence at each impulse, NOT independence of impulse itself). The B term on centered positions is 3B J x_i and commutes with rotation-equivariant A/s field, so exact trajectories are x_B(t)=Rot(3Bt)x_0(t) with the same A, initial shape and impulse. B therefore leaves all pair distances and shape history identical, while shifting lab rotation. Physical B shift equals 3B Gamma/(2pi ell²) with dimensionless B; no free physical background angular velocity inferred. Generic power-law kernel D=-2(1-p)H/I is constant on an individual orbit, not universally at fixed I. A single trajectory or fixed impulse cannot establish the inverse criterion. Native product invariant follows from logarithmic H; no integer labels, prime generation or critical line are selected. No contradiction to M41 detected.

Independent numerical reproduction: local Python SciPy real pairwise velocities (not manager's complex event integrator); integrate real positions and four phase quadratures over fixed interval [0,2.4], not shape return. Impulse levels .5,1,2; four manager shapes; native, p=.75/1.25, softened and seeded random pair-coefficient controls; additionally A=.8 B=.27 and B=0 paired rigid-rotation checks. All parameters selected for audit and not fit. 84 trajectories plus four tighter tolerance repeats. Initial 1201-point spinor polygon failed preset error 5e-4 (first observed 0.00296968252), because phase sampling resolution inadequate; repeated at 12001 points without loosening assertions, final exit 0. Maximum errors in order: D-theta-G 2.10942375e-14; w-phase quadrature vs sampled angle 5.78852521e-10; v-phase 1.49671742e-9; relative-chart winding 1.69555503e-9; impulse drift 4.91985952e-10; H drift 4.84167106e-9; centroid sum 1.58206781e-15; independent normalized full-spinor overlap polygon dynamic phase 3.32900139e-4 (sampling error, not exact equality). Tolerance refinement maxima position 2.16180074e-10, integrated components 6.41295017e-10; refined four polygon discrepancies at most 1.90254208e-6. Rotation-control max position error 2.06469196e-10, dynamic phase shift error 1.10320642e-11 and shape connection error 9.10893583e-11.

At I=1 first shape native D=3.0000000000000346, p=.75 D=2.94965294926915, p=1.25 D=3.0922435246533895, softened time-average D=2.7113521316568896, random coefficient sum 3.1804083185929404 and D=3.1804083185935736. Native four shape connection integrals over same interval: -.4774602217073423, -.019676763773683617, 1.8992466154062422, -.46500107769431687. They are open-path integrals, not closed-cycle holonomies. Same dynamic integral 7.2 gives different observed orientation changes; rigid control independently shows shape-insensitive dynamic shift. No general proof from finite simulations or interval-certified numerical errors. No prime data used in dynamics.

Reproduction (final executed local script, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(481203)
pairs=[(0,1),(0,2),(1,2)]
Q=np.array([[1,-1,0],[1,1,-2]],float)/np.sqrt([2,6])[:,None]
R=np.array([[0,-1],[1,0]])

def field(x,mode,c,A=1.,B=0.):
    u=np.zeros_like(x); E=0.; ds=0.
    for k,(i,j) in enumerate(pairs):
        d=x[i]-x[j];s=d@d
        if mode=='affine':f=A/s+B; F=A*np.log(s)+B*s
        elif mode=='soft':f=1/(s+.09);F=np.log(s+.09)
        else:
            p=float(mode);f=s**(-p);F=np.log(s) if p==1 else s**(1-p)/(1-p)
        v=c[k]*f*(R@d);u[i]+=v;u[j]-=v;E-=c[k]*F/2;ds+=c[k]*s*f
    return u,E,ds

def initial(xi,I):
    q=np.array([[1,0],[xi.real,xi.imag]])*np.sqrt(I/(1+abs(xi)**2));return Q.T@q

def run(x,mode,c,A=1.,B=0.,rtol=2e-11,T=2.4):
    def rhs(t,y):
        x=y[:6].reshape(3,2);u,_,ds=field(x,mode,c,A,B);q=Q@x;v=Q@u;I=np.sum(x*x)
        w=np.linalg.det(np.stack([q[0],v[0]]))/np.sum(q[0]**2)
        z=np.linalg.det(np.stack([q[1],v[1]]))/np.sum(q[1]**2)
        # independent instantaneous connection from real 2D wedge product in xi chart
        a=complex(*q[0]);b=complex(*q[1]);da=complex(*v[0]);db=complex(*v[1]);xi=b/a;dxi=(db*a-b*da)/a**2
        G=(xi.conjugate()*dxi).imag/(1+abs(xi)**2)
        return np.r_[u.ravel(),ds/I,w,z,G]
    tt=np.linspace(0,T,12001);sol=solve_ivp(rhs,(0,T),np.r_[x.ravel(),0.,0.,0.,0.],method='DOP853',t_eval=tt,rtol=rtol,atol=rtol*.01,max_step=.025);assert sol.success
    Y=sol.y.T;X=Y[:,:6].reshape(-1,3,2);qs=np.einsum('ij,tjk->tik',Q,X);u=qs[:,:,0]+1j*qs[:,:,1];I=np.sum(X*X,axis=(1,2));s=np.stack([np.sum((X[:,i]-X[:,j])**2,axis=1) for i,j in pairs],axis=1); F=(A*np.log(s)+B*s if mode=="affine" else np.log(s+.09) if mode=="soft" else np.log(s) if float(mode)==1 else s**(1-float(mode))/(1-float(mode)));E=-F@c/2;D=Y[:,6];theta=Y[:,7];eta=Y[:,8];G=Y[:,9];phase=np.unwrap(np.angle(u),axis=0);phase-=phase[0];xi=u[:,1]/u[:,0];ch=np.unwrap(np.angle(xi));ch-=ch[0]
    # trapezoid not used; independent discrete polygon on normalized full spinor
    spin=u/np.sqrt(I)[:,None];P=np.sum(np.angle(np.sum(spin[:-1].conj()*spin[1:],axis=1)))
    # full spinor overlap measures dynamic phase to second order, independently of chart connection
    err=np.array([np.max(abs(D-theta-G)),np.max(abs(phase[:,0]-theta)),np.max(abs(phase[:,1]-eta)),np.max(abs(eta-theta-ch)),np.max(abs(I-I[0])),np.max(abs(E-E[0])),np.max(abs(X.sum(axis=1))),abs(P-D[-1])]);
    if np.max(err[:7])>=3e-7 or err[7]>=5e-4:print("FAIL",mode,c,A,B,err,np.min(abs(u),axis=0),flush=True);raise RuntimeError
    return X,Y,err

rows=[];ref=[];rigid=[];controls=[]
for I in [.5,1.,2.]:
 for xi in [.4+.7j,.2+.95j,.7+.3j,.1+.5j]:
    x=initial(xi,I);c=np.ones(3)
    for mode,cc in [('1',c),('.75',c),('1.25',c),('soft',c),('1',rng.uniform(.7,1.3,3))]:
        X,Y,err=run(x,mode,cc);rows.append(err)
        if mode=='1':assert abs(Y[-1,6]-2.4*cc.sum()/I)<1e-8
        controls.append((I,xi,mode,cc.sum(),Y[-1,6]/2.4,Y[-1,9]))
    A=.8; B=.27;X,Y,e=run(x,'affine',c,A,B);Z,W,f=run(x,'affine',c,A,0.);rows.extend([e,f]);t=np.linspace(0,2.4,len(Y));z=Z[:,:,0]+1j*Z[:,:,1];v=X[:,:,0]+1j*X[:,:,1];rot=np.max(abs(v-z*np.exp(3j*B*t[:,None])));rphase=abs(Y[-1,6]-W[-1,6]-3*B*2.4);rg=abs(Y[-1,9]-W[-1,9]);rigid.append([rot,rphase,rg]);assert max(rigid[-1])<1e-7
    if I==1:
        xx,yy,ee=run(x,'affine',c,A,B,rtol=2e-13);ref.append([np.max(abs(xx-X)),np.max(abs(yy-Y)),ee[-1]]);assert max(ref[-1][:2])<1e-7
print('runs',len(rows),len(ref),'max errors',np.max(rows,axis=0),'ref',np.max(ref,axis=0),'rigid',np.max(rigid,axis=0))
for row in controls:
 if row[0]==1 and row[1]==.4+.7j:print(row)
print('I1 native',[(str(xi),d,g) for I,xi,m,c,d,g in controls if I==1 and m=='1' and c==3])
~~~

Manager handoff: M41 analytic connection sign, chart behavior, inverse proof, and dimensional physical observable independently accepted. Rigid-rotation control is particularly important experimentally: same shape and pair-energy record, different orientation readout. Existing M41 closed-cycle numerical receipts were not rerun; this is independent finite-interval real-coordinate corroboration. Physical discriminator is to track all vortex positions, independently calibrate circulation and impulse, remove shape connection and known background rotation; test 1/I law across independent triangle shapes and multiple impulses. Finite-core effects, boundaries, viscosity, compressible radiation and laboratory calibration remain unresolved. The ideal point vortex dynamics does not establish finite propagation, arithmetic spectrum or RH. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statement. No substantial fundamental discovery or broad decisive falsification; do not notify. RESUME HERE: M41 assigned audit paid, await distinct manager finite-propagation mechanism; no further vortex sweeps. Prior records, protected workflows and schedules unchanged.


## C49 — 2026-12-03 — independent M42 relativistic rarefaction audit; massive-fluid causal-front control

Preflight: AGENTS 8db0201d; continuity 61459cfd; state 9ae17501 as recorded by M42 (opening section fetched separately); log f75c47f2; protocol ca67d897; separate Cathedral summary a72a2d7e at 12:46:37 UTC, not a certificate of this work. BOARD ca3a1292 M42 explicitly assigns exact certification; previous C48 da67f8ff. M42 source credits standard relativistic Riemann theory; independently checked literature metadata/normal-flow rarefaction context in Martí/Müller https://doi.org/10.12942/lrr-2003-7 and https://doi.org/10.1007/LRCA-2015-3. No claim of novel hydrodynamics; no full auxiliary archive or earlier conversation review. No competing fluid model beyond the independent constitutive control below.

Hypothesis: can conservation and finite-speed causal propagation select a half-power energy threshold independently of constitutive law and observer? Audit M42 and test independently specified massive-fluid power-law EOS, where even coincidence of the vacuum front with the null cone is not guaranteed.

Analytic audit: ACCEPT M42 within stated 1D ideal barotropic assumptions. With signature (-,+), u=(cosh y,sinh y), n=(sinh y,cosh y), projections u and n of stress divergence give D e+(e+p) S y=0 and (e+p) D y+S p=0. For f(x/t), D f/S f=(v-xi)/(1-v xi)=a on the left characteristic fan xi=(v-a)/(1-av); dy/de=-a/(e+p). For p=a²e constant, y=-(a/(1+a²))log e. Define k=(1+a²)/(2a), beta=k-1, B=(1+a)/(1-a), r=exp(-2y). Then e=r^k, xi=(1-Br)/(1+Br), delta=2Br/(1+Br), E=r^beta[(1+a²)(1+r)²/4-a²r]. Hence M42's coefficient C=(1+a²)(2B)^(-beta)/4, beta=(1-a)^2/(2a) and the golden root a=(3-sqrt(5))/2 for beta=1/2 are correct. Rest energy exponent k, lab energy exponent beta, lab sqrt-energy exponent beta/2, integrated strip exponent beta+1 are distinct observables. For finite longitudinal observer rapidity h, y'=y-h and r'=exp(2h)r, delta'=2Br'/(1+Br'); E' has the SAME beta with coefficient C exp[-2h(beta+1)]. This is covariance of the leading exponent under fixed finite boosts, not equality of energy densities or Lorentz invariance of a detector signal. The projection units are correct: t=c t_phys/ell, energy per transverse area epsilon0 ell, momentum epsilon0 ell/c, energy flux c epsilon0 M. Half-space setup has infinite total energy; global balances refer only to finite fan strip with flux from left rest material.

Exact finite strip control: for either EOS d(M-xi E)/dxi=-E and d(F-xi M)/dxi=-M, so integrate from xi to front to get integral E=M-xi E, integral M=F-xi M; all front terms vanish. No need to infer edge slope from grid cells. For constant EOS the latter quantities evaluated as delta E-(E-M), delta M-(M-F) avoid subtracting almost equal fluxes, with E-M=e[(1-w)+(1+w)r]/2 and M-F=e[(1-w)-(1+w)r]/2 for w=a². Leading strip energy is C delta^(beta+1)/(beta+1). M42 variable-EOS asymptotic also correct for e+p>0, positive subluminal sound speed and monotone fan: corrections O(e^q) to sound speed give an integrable correction to dy/dlog e, and a finite multiplicative prefactor change, not a forced beta. No independent variable-EOS grid replay.

Distinct control: rest-mass-bearing isentropic relativistic gas p=K rho^Gamma, e=rho+p/g, g=Gamma-1 in (0,1), K>0; rho is rest mass energy density in c=1 units. Normalize initial rho=1, so initial e0=1+K/g, not 1. Then de/d rho=(e+p)/rho, a²=Gamma p/(e+p)=g(h_enthalpy-1)/h_enthalpy, h_enthalpy=(e+p)/rho. This is causal for all rho>0, with a→0 as rho→0. Riemann invariant gives y(rho)=integral_rho^1 a(s)ds/s. Direct substitution of a yields y(a)=2/sqrt(g)[atanh(a0/sqrt(g))-atanh(a/sqrt(g))], a0=sqrt(Gamma K/(1+Gamma K/g)). Front speed v_f=tanh(y(0))<1 for every finite K. The causal light cone bounds the domain but is not the vacuum material front. Monotonicity follows dxi/da=-(1-xi²)[2/(g-a²)+1/(1-a²)]<0. As a↓0, rho=[a²g/(Gamma K(g-a²))]^(1/g), v_f-xi~(1-v_f²)(1+2/g)a, and E~cosh²(y(0))rho. Thus the local lab energy vanishes with power 2/g relative to the material front, not a null-front half-power. This is a conventional physical counterexample to *universality* under conservation and finite signal speed alone, not evidence against RH or a new universal law. It also makes precise M42's rest mass caveat. No arithmetic inputs.

Executed independent local Python SciPy adaptive quadrature of 32 constant-EOS strips, 8 whole-fan balances, 24 finite-boost comparisons, 32 massive-EOS strip integrals, 8 massive near-front slope estimates and 8 independent density-coordinate rapidity integrals. These are exact-profile checks, not new PDE time evolutions; M42 finite-volume runs not replayed. All assertions succeeded on first execution. Maximum constant-EOS strip relative balance error 3.6928571312e-11, limiting strip coefficient relative error 8.5391741234e-8 at delta=1e-7, boost slope absolute error 1.59720717e-6 and coefficient relative error 1.10441676e-8. Massive strip relative balance error 9.2276186692e-12, slope discrepancy 6.8081872814e-5. For Gamma=4/3 and K=.03, .2 the front speeds .8265699436 and .9924476207, exponent 6. For Gamma=5/3 same K choices speeds .5801615044 and .9235929342, exponent 3. Four random controls give front speeds .9112962736, .9795452079, .9965843700, .9986246379 and exponents 3.4415406467, 5.9611159337, 7.5468259025, 7.9944087856. All parameters investigator-selected; golden half deliberately targeted in constant EOS control. No numerical error interpreted as interval certification. No lab data, finite-mean-free-path modeling, or CI execution claimed.

Reproduction (executed local code, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(491203)
# dimensionless units c=1. Constant EOS fan parameter r=exp(-2y), 0 at front.
def linear(r,a):
    w=a*a; k=(1+w)/(2*a); B=(1+a)/(1-a)
    e=r**k; ep=r**(k-1); xi=(1-B*r)/(1+B*r)
    E=ep*((1+w)*(1+r)**2/4-w*r)
    M=ep*(1+w)*(1-r*r)/4
    F=ep*((1+w)*(1-r)**2/4+w*r)
    dxi=2*B/(1+B*r)**2
    return xi,E,M,F,dxi
err=[]; slopes=[]; strip=[]
for a in [.25,1/np.sqrt(3),.8,(3-np.sqrt(5))/2,*rng.uniform(.2,.85,4)]:
    b=(1-a)**2/(2*a); B=(1+a)/(1-a)
    C=(1+a*a)/4*(2*B)**(-b)
    for delta in [.2,.02,1e-4,1e-7]:
        r=delta/(B*(2-delta));xi,E,M,F,_=linear(r,a)
        q=np.array([quad(lambda s:linear(s,a)[j]*linear(s,a)[4],0,r,epsabs=1e-25,epsrel=2e-10)[0] for j in [1,2]])
        # cancellation-free M-xi E, F-xi M
        k=(1+a*a)/(2*a); e=r**k; w=a*a
        em=e*((1-w)+(1+w)*r)/2
        mf=e*((1-w)-(1+w)*r)/2
        rhs=np.array([delta*E-em,delta*M-mf])
        # M-F = e*((1-w)-(1+w)r)/2
        er=np.max(abs(q/rhs-1));err.append(er);assert er<1e-8
        if delta==1e-7:
            strip.append(abs(q[0]/(C*delta**(b+1)/(b+1))-1))
            assert abs(E/(C*delta**b)-1)<1e-6
    q=[quad(lambda s:linear(s,a)[j]*linear(s,a)[4],0,1,epsabs=1e-12)[0] for j in [1,2]]
    assert max(abs(np.array(q)-[a,a*a]))<1e-9
    # local exponent in boosted frame: transform r and characteristic gap without subtracting near 1
    for h in [-.8,.4,1.1]:
        ds=np.array([1e-6,1e-9]);r=ds/(B*(2-ds));rp=r*np.exp(2*h);dp=2*B*rp/(1+B*rp)
        k=(1+a*a)/(2*a);Eprime=r**k*((1+a*a)*(1+rp)**2/(4*rp)-a*a)
        sp=np.log(Eprime[1]/Eprime[0])/np.log(dp[1]/dp[0]);cp=C*np.exp(-2*h*(b+1));rel=abs(Eprime[-1]/(cp*dp[-1]**b)-1)
        assert abs(sp-b)<1e-5 and rel<1e-6;slopes.append([abs(sp-b),rel])
print('linear: strips',len(err),'max balance relative',max(err),'asymptotic strip relative',max(strip),'boost tests',len(slopes),'max slope and coefficient errors',np.max(slopes,axis=0))
# Massive polytrope: rho0=1, p=K rho^Gamma, e=rho+p/g; a=sound speed.
def mass(a,G,K):
    g=G-1; a0=np.sqrt(G*K/(1+G*K/g));
    H=g/(g-a*a); rho=(a*a*g/(G*K*(g-a*a)))**(1/g);p=K*rho**G;e=rho+p/g
    Y=2/np.sqrt(g)*(np.arctanh(a0/np.sqrt(g))-np.arctanh(a/np.sqrt(g)))
    xi=np.tanh(Y-np.arctanh(a));v=np.tanh(Y); E=(e+p)*np.cosh(Y)**2-p;M=(e+p)*np.cosh(Y)**2*v;F=M*v+p
    jac=(1-xi*xi)*(2/(g-a*a)+1/(1-a*a))
    vf=np.tanh(2/np.sqrt(g)*np.arctanh(a0/np.sqrt(g)))
    # gap via tanh(A)-tanh(A-q) = tanh(q)*(1-vf^2)/(1-vf*tanh(q))
    z=np.tanh(2/np.sqrt(g)*np.arctanh(a/np.sqrt(g))+np.arctanh(a));gap=z*(1-vf*vf)/(1-vf*z)
    return xi,E,M,F,jac,vf,gap,a0
merr=[];slopeerr=[]
controls=[(4/3,.03),(5/3,.03),(4/3,.2),(5/3,.2),*zip(rng.uniform(1.2,1.8,4),rng.uniform(.02,.25,4))]
for G,K in controls:
    g=G-1;a0=mass(0,G,K)[-1];vf=mass(0,G,K)[5]
    for f in [1,.4,.04,.004]:
        a=a0*f;xi,E,M,F,_,_,_,_=mass(a,G,K)
        q=np.array([quad(lambda s:mass(s,G,K)[j]*mass(s,G,K)[4],0,a,epsabs=1e-27,epsrel=2e-10)[0] for j in [1,2]])
        rhs=np.array([M-xi*E,F-xi*M]);e=np.max(abs(q/rhs-1));merr.append(e);assert e<1e-8
        if f==1:assert max(abs(q-[a0*(1+K/g),K]))<1e-10
    c=[mass(a0*f,G,K) for f in [1e-5,1e-7]]
    slope=np.log(c[1][1]/c[0][1])/np.log(c[1][6]/c[0][6]);slopeerr.append(abs(slope-2/g));assert abs(slope-2/g)<1e-4
    assert vf<1 and vf>0
    # independently integrate differential invariant in rho, using u=sqrt(rho**g)
    yn=quad(lambda u:2*np.sqrt(G*K/(1+G*K/g*u*u))/g,0,1,epsabs=1e-12)[0]
    assert abs(np.tanh(yn)-vf)<1e-12
    print('massive',G,K,'a0',a0,'vf',vf,'exponent',2/g,'slope',slope)
print('massive strip tests',len(merr),'max relative',max(merr),'slope error',max(slopeerr))
~~~

Manager handoff: accept M42 projection, physical units, null-front coefficient, readout distinction, variable-EOS asymptotic and fan balances; boost control and independent massive-fluid front counterexample strengthen scope. Experimentally independently measure the low-density EOS and front speed, distinguish mass-carrying fluid versus massless barotrope and compare integrated stress flux with boundary state; do not fit unresolved edge cells. No new prime, zeta or RH physics established, no substantial new fundamental discovery or broad decisive falsification; no notification warranted. Scoped M42 and added controls CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Added controls await independent audit. RESUME HERE: M42 assignment paid; do not repeat fluid EOS sweeps, follow manager's distinct coupled localized field and local stress-transfer assignment when published. Prior evidence, old gates, workflows and schedules unchanged.


## C50 — 2026-12-03 — independent M43 counterflow certification and marginal algebraic-growth control

Preflight: AGENTS 8db0201d, continuity 61459cfd, state f6d32134 (opening section), log 4124ec61 (newest entries), protocol ca67d897, BOARD 2ab28b6e assigns M43 certification; prior C49 1b8a4aa7. Separate Cathedral CI d1997284 PASS 14:07:30 UTC run 47117237896, head 12e806a; not a certificate of this research. M43 already credits Ishino/Tsubota/Takeuchi, PRA 83 063602 (2011), https://doi.org/10.1103/PhysRevA.83.063602. No priority claim or exhaustive auxiliary archive search. Latest explicit physics-first directive governs this separate lane.

Physical hypothesis: does local reciprocal exchange between independently conserved wave populations select arithmetic modes or a universal threshold without imposed arithmetic? Independently audit M43 and check the physically important distinction between zero exponential growth and bounded motion at the marginal endpoints. Independent integrator for strong-amplitude impulse ledger, not another GP parameter sweep.

ACCEPT M43 within its equal-mass, equal-background-density/curvature, uniform, periodic, nonrelativistic assumptions. For physical fields normalized by sqrt(n0) and X=ell x, the mechanical momentum unit is n0 hbar (n0 is line number density); H unit n0 ell E0, t0=hbar/E0, E0=hbar²/(M ell²). Differentiating P_j=Im integral conj(psi_j) psi_j,x and integrating by parts yields -integral n_j partial_x V_j where V_j=U'(n_j)+h n_other. Self term n_j U''(n_j)n_j,x is derivative of n_j U'(n_j)-U(n_j); its periodic integral vanishes, as does kinetic contribution. Hence dot P1=-h integral n1 n2,x = -dot P2. Physical force unit n0 hbar/t0; no external source and separate U(1) numbers conserved. Linear elimination using density perturbation d and V=diag(v,-v) gives d''+2ik V d'+k²[(B-v²)I+h sigma_x]d=0, B=g+k²/4. Its characteristic polynomial gives M43 omega² exactly, with strict growth iff |v²-B|<h. For h>0 and v²>g-h, define a=(L/pi)sqrt(max(0,v²-g-h)), b=(L/pi)sqrt(v²-g+h). Exact count of unstable positive integer indices is max(0,ceil(b)-max(1,floor(a)+1)); indices contiguous, endpoints excluded. Otherwise count zero, also zero for h=0. Squared width 8h applies only when lower root positive; physical units multiply k by 1/ell. At fixed flow the count grows linearly with L up to bounded rounding, not a logarithmic count. Winding preparation is not a prime-generating law.

New scoped marginal control: for h>0, k>0, |v²-B|=h, let s=(v²-B)/h in {-1,+1}, d0=(1,s), K=k²[(B-v²)I+h sigma_x]. Then Kd0=0 and Vd0 is orthogonal to d0. Other eigenvalue of K is trace(K)=-2s h k², nonzero. In the density/velocity state (d,d'), A=[[0,I],[-K,-2ik V]]. Choose d1=-2ik Vd0/trace(K), z0=(d0,0), z1=(d1,d0). Exactly Az0=0 and Az1=z0, so exp(tA)z1=z1+t z0. The zero root has algebraic multiplicity two and geometric multiplicity one (the other pair is nonzero), a genuine length-two Jordan chain at each nonzero marginal endpoint. Real physical perturbations obtained by adding conjugate -k coefficient; phase reconstruction theta=(d'+ikVd)/k². No exponentially growing mode at the endpoint is therefore NOT equivalent to bounded small-signal response. For this particular preparation the density amplitude ratio is sqrt(1+(t h k/|v|)^2); physical time uses t/t0. In independent measurements seed both density and phase according to the reconstructed generalized eigenvector, calibrate g,h,v separately, and compare linear-in-time response with detuned oscillation or exponential growth. Linear result valid only while perturbations remain small, not a prediction of indefinite nonlinear growth. h=0 and k=0 excluded from this Jordan argument. Known counterflow physics, not arithmetic-specific.

Executed local Python SciPy: 1856 independent second-order eigenvalue checks across 29 configurations (native, marginal, uncoupled/subcritical, 24 seeded rational random configurations), 8 Jordan matrix exponential checks, plus 10 full nonlinear adaptive method-of-lines DOP853 runs with independent integrated density-gradient impulse state, N=128 and 256, tighter tolerance and grid paired, 41 readout times. Native band 9..14; marginal controls g=.5 and 1, h=.25, v=k=1, j=8 both give density gain 7.566372975 at t=30, max Jordan evolution error 7.10e-14. Native strong-amplitude mean momentum change -0.008235030171 at fine grid, differs from M43 fine split-step by 2.04619e-7; curvature-matched r=3 power control -0.008220308114, uncoupled -1.28564e-13, subcritical +1.595221579e-5, separate material control -.000507812747. Subcritical finite reversible exchange is not proof of exponential instability. Max coarse relative energy error 3.413e-9; max coarse mean total momentum error 6.374e-10, mean charge error 4.717e-10, impulse discrepancy 1.883e-9. Fine max relative energy error 4.659e-13; total mean momentum error 9.149e-14, charge 7.395e-14, impulse 2.889e-13. Maximum paired momentum-change discrepancy 1.89e-9, fine final relative Fourier tail above 2/3 Nyquist 7.24e-10. All assertions succeeded on first execution. This is an independent time integrator, but both approaches use Fourier spatial differentiation. No rigorous continuum convergence or interval certification; final Fourier tail is not an all-time alias bound. Parameters and seed investigator-selected, not measured or fitted to zeta data; no laboratory data or CI execution of C50.

Reproduction (executed local code, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals,expm
from fractions import Fraction as F
rng=np.random.default_rng(501203)
# independent second-order density reduction: d''+2ikV d'+k²[(B-v²)I+h sigma_x]d=0
# exact ring index count via rational inequalities, v=m/8, k=j/8.
for g,h,m in [(F(7,10),F(1,4),9),(F(1,2),F(1,4),8),(F(1),F(1,4),8),(F(7,10),F(0),9),(F(7,10),F(1,4),4)]+[(F(int(rng.integers(50,101)),100),F(int(rng.integers(5,40)),100),int(rng.integers(4,15))) for _ in range(24)]:
 v=F(m,8); band=[]; edges=[]
 for j in range(1,65):
  k=F(j,8); B=g+k*k/4; a=v*v-B
  if abs(a)<h:band.append(j)
  if h and abs(a)==h:edges.append(j)
  k=float(k); B=float(B); vv=float(v); hh=float(h)
  A=np.block([[np.zeros((2,2)),np.eye(2)],[-k*k*np.array([[B-vv*vv,hh],[hh,B-vv*vv]]),-2j*k*np.diag([vv,-vv])]])
  lam=eigvals(A); pred=k*np.sqrt(max(0,np.sqrt(4*B*vv*vv+hh*hh)-B-vv*vv))
  assert abs(max(lam.real)-pred)<3e-7
 assert not band or band==list(range(band[0],band[-1]+1))
 if g==F(7,10) and h==F(1,4) and m==9:print('native band',band);assert band==list(range(9,15))
# marginal exact Jordan: second order state (d,d_dot), A z0=0, A z1=z0
for g in [.5,1.]:
 h=.25;k=v=1.;B=g+k*k/4; s=(v*v-B)/h
 d=np.array([1.,s]); V=np.diag([v,-v]); K=k*k*np.array([[B-v*v,h],[h,B-v*v]])
 A=np.block([[np.zeros((2,2)),np.eye(2)],[-K,-2j*k*V]])
 # K d=0, K d1=-2ikVd; solve with d1 perpendicular to d.
 d1=-2j*k*(V@d)/np.trace(K);z0=np.r_[d,[0,0]];z1=np.r_[d1,d]
 assert np.linalg.norm(A@z0)<1e-13 and np.linalg.norm(A@z1-z0)<1e-13
 e=max(np.linalg.norm(expm(A*t)@z1-z1-t*z0) for t in [1,4,12,30]);assert e<1e-10
 print('edge',g,'j',8,'Jordan error',e,'density gain at t=30',np.linalg.norm((z1+30*z0)[:2])/np.linalg.norm(d1))
# Independent adaptive method-of-lines evolution in demodulated envelope, no splitting.
def run(g,h,m,r,N,tol,seed=0,T=20):
 L=16*np.pi; x=np.arange(N)*L/N;k=np.fft.fftfreq(N,L/N)*2*np.pi; v=np.array([m,-m])/8; kk=k[None,:]+v[:,None]
 a=np.random.default_rng(seed).normal(size=(2,2,24)); j=np.arange(1,25); z=a[:,0]@np.cos(j[:,None]*x/8)+a[:,1]@np.sin(j[:,None]*x/8);u=(1+.002*z).astype(complex)
 def dx(f):return np.fft.ifft(1j*k*np.fft.fft(f,axis=-1),axis=-1)
 def obs(u):
  n=abs(u)**2;du=np.fft.ifft(1j*kk*np.fft.fft(u,axis=1),axis=1);P=np.mean(np.imag(u.conj()*du),axis=1);E=np.mean(.5*np.sum(abs(du)**2,axis=0)+g/(r*(r-1))*np.sum(n**r,axis=0)+h*n[0]*n[1]);return n.mean(axis=1),P,E
 def rhs(t,y):
  u=y[:-1].reshape(2,N);n=abs(u)**2;ku=np.fft.ifft(.5*kk**2*np.fft.fft(u,axis=1),axis=1);du=-1j*(ku+(g/(r-1)*n**(r-1)+h*n[::-1])*u);force=-h*np.mean(n[0]*dx(n[1]).real);return np.r_[du.ravel(),force]
 Q0,P0,E0=obs(u); sol=solve_ivp(rhs,[0,T],np.r_[u.ravel(),0j],method='DOP853',rtol=tol,atol=tol*.01,t_eval=np.linspace(0,T,41));assert sol.success
 err=np.zeros(4)
 for y in sol.y.T:
  Q,P,E=obs(y[:-1].reshape(2,N));err=np.maximum(err,[max(abs(Q-Q0)),abs(sum(P-P0)),abs(E/E0-1),abs(P[0]-P0[0]-y[-1].real)])
 # monitor top resolved Fourier coefficients relative to total (nonlinear alias risk)
 U=np.fft.fft(sol.y[:-1,-1].reshape(2,N),axis=1)/N; tail=np.linalg.norm(U[:,abs(k)>max(abs(k))*2/3])/np.linalg.norm(U)
 print('run',g,h,m,r,N,tol,'err',err,'dP',P[0]-P0[0],'tail',tail,'nfev',sol.nfev,flush=True)
 assert max(err)<2e-7 and tail<1e-4
 return P[0]-P0[0],err,tail
for c in [(.7,.25,9,2),(.7,.25,9,3),(.7,0,9,2),(.7,.25,4,2),(.81,.17,10,2)]:
 a=run(*c,128,1e-8); b=run(*c,256,1e-10);assert abs(a[0]-b[0])<2e-6
 if c==(.7,.25,9,2):assert abs(b[0]-(-.00823523479))<3e-6
 if c[1]==0:assert abs(b[0])<1e-8
~~~

Manager handoff: M43 independently accepted for stated model, with explicit warning that marginal linear growth is possible even at exactly zero exponential rate. Strong-amplitude density-force ledger independently reproduced. Scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; new marginal control awaits independent audit. No arithmetic-specific physical law or decisive broad falsification, no user notification warranted. RESUME HERE: M43 assignment paid; do not repeat counterflow sweeps. Follow next manager nonlinear discrete-selection assignment, auditing whether arithmetic enters through a boundary or selected initial state. Prior evidence, protected workflows, and schedules unchanged.


## C51 — 2026-12-03 — M44 independent certification: nonlinear checkerboard dephasing at exact marginality

Physical hypothesis: exact mechanical compactness and neutral Floquet multipliers might ensure robustness and select a discrete arithmetic spectrum. Test the actual full conservative diamond chain against harmonic, alternative onsite power and independently chosen detuned-material controls. M44 BOARD and C50 (blob fa295311) read; root AGENTS, continuity, state/log/protocol and integration obligations fetched; historical auxiliary archives not exhaustively reviewed. M44's known compacton literature and no-priority caveat remain binding. The initial connector preflight used an invalid repository argument and was corrected; initial large directory listing was truncated; direct file retrieval succeeded. No old Cathedral gate, workflows, schedule or other lane file edited.

Audit: differentiating the stated H gives exactly the manager's force signs, including the previous-cell contribution to hub force. Units t0=sqrt(M/K0), E0=K0 ell^2, k=K/K0, g=g_phys ell^(r-2)/K0 correct. The energy identity on q and -q with stationary hubs gives qdot²=2k(A²-q²)+(2g/r)(A^r-q^r); q=A sin(theta) yields the stated period. P'(A)<0 for g>0,r>2,A>0, zero for harmonic. Positive energy alone does not guarantee transverse stability. Fourier H_j Hermitian, conjugate paired, symplectic in the stated Hermitian convention. At even-N j=N/2 coupling vanishes; the arm common-mode variational equation is the scalar tangent equation and hub is independent. Unit multipliers are exact but do not imply bounded perturbations: differentiation of q(P(A),A)=A and qdot(P(A),A)=0 gives monodromy [1,0; f(A)P'(A),1] on the arm scalar coordinate and its velocity, f(A)=2kA+g A^(r-1). Second column follows from time-translation tangent normalized by qddot(0)=-f(A). Hence after m periods an initial displacement has velocity increment m f(A)P'(A) times displacement. Harmonic control has no shear. This establishes the marginal algebraic effect without numerical eigenvalue interpretation.

Stronger finite-amplitude invariant: for even N, let a_even=q_+, a_odd=q_-, b_even=-q_-, b_odd=-q_+, with c_j=0 and matching velocities. Neighbor sums cancel exactly, and both q_± obey independent same-material nonlinear oscillator equations. Start with A±eps at rest. This is an exact real-space nonlinear solution, not a linearized instability claim: hub displacement identically zero while opposite arm cancellation within each cell fails. The two frequencies are continuously amplitude dependent; beat half-time pi/|omega_+-omega_-| scales as pi/(2 eps |omega'(A)|) for g>0, with physical time multiplied by t0. Measurable common arm displacement (a+b)/2 grows to order A through dephasing, not dissipative energy exchange or an exponentially unstable Floquet mode. Harmonic null stays at most eps. Not an attracting selection mechanism; checkerboard symmetry and initial conditions are prepared. This gives an explicit experiment distinguishing hub compactness from individual arm phase coherence, with zero net hub motion, conserved total energy and independently measurable arm zero crossings. No RH or arithmetic input. The j=N/2 shear is a scoped refinement of M44 rather than a claim of novel compacton physics.

Executed JS sandbox independent fixed-step RK4 in real space, Simpson quadrature plus analytic derivative, finite-difference physical initial perturbations, two step resolutions. Eight one-period shear runs and eight finite-amplitude trajectories plus sixteen real-space one-period trajectories reconstructing the j=5 transverse monodromy via centered finite differences. Harmonic and sextic power controls and a detuned material control (.71,.83,1.23; investigator-selected, not randomly sampled) included; no random ensemble in this limited replay. No continuum, interval enclosures, long-time generic perturbation stability, apparatus or CI validation. All assertions executed. Full results:

```json
{
  "rows": [
    {
      "A": 0.6,
      "k": 1,
      "g": 1,
      "r": 4,
      "steps": 512,
      "P": 4.171526757715216,
      "pred": -1.1607271871895841,
      "shear": -1.1607271826072352,
      "max": 0.5999898388552027,
      "amplification": 29.999491942760137,
      "T": 291.9129657001344,
      "wp": 1.5122122373430875,
      "wm": 1.5003739419434283,
      "measured": [
        1.512212236988079,
        1.500373941489328
      ],
      "freqerr": 4.541003129077126e-10,
      "hub": 0,
      "energy": 1.9301580334030177e-9
    },
    {
      "A": 0.6,
      "k": 1,
      "g": 1,
      "r": 4,
      "steps": 1024,
      "P": 4.171526757715216,
      "pred": -1.1607271871895841,
      "shear": -1.1607271871444478,
      "max": 0.5999955505459407,
      "amplification": 29.999777527297034,
      "T": 291.9129657001344,
      "wp": 1.5122122373430875,
      "wm": 1.5003739419434283,
      "measured": [
        1.5122122373114983,
        1.5003739419311897
      ],
      "freqerr": 3.158917571965958e-11,
      "hub": 0,
      "energy": 6.139155850348743e-11
    },
    {
      "A": 0.6,
      "k": 1,
      "g": 1,
      "r": 6,
      "steps": 512,
      "P": 4.355914654979773,
      "pred": -0.7163108167360352,
      "shear": -0.7163108142310345,
      "max": 0.5999878767210309,
      "amplification": 29.999393836051546,
      "T": 464.9455308098929,
      "wp": 1.4463443705078947,
      "wm": 1.438911775311358,
      "measured": [
        1.446344370035153,
        1.438911775000521
      ],
      "freqerr": 4.727416236249837e-10,
      "hub": 0,
      "energy": 2.6862394530979827e-9
    },
    {
      "A": 0.6,
      "k": 1,
      "g": 1,
      "r": 6,
      "steps": 1024,
      "P": 4.355914654979773,
      "pred": -0.7163108167360352,
      "shear": -0.716310817175424,
      "max": 0.5999966859034829,
      "amplification": 29.999834295174143,
      "T": 464.9455308098929,
      "wp": 1.4463443705078947,
      "wm": 1.438911775311358,
      "measured": [
        1.4463443704885417,
        1.4389117752947997
      ],
      "freqerr": 1.935296367605588e-11,
      "hub": 0,
      "energy": 8.368672421710244e-11
    },
    {
      "A": 0.6,
      "k": 1,
      "g": 0,
      "r": 4,
      "steps": 512,
      "P": 4.442882938158273,
      "pred": 0,
      "shear": 1.6584823792076262e-9,
      "max": 0.020000000000000018,
      "amplification": 1.0000000000000009,
      "T": 133.28648814474818,
      "wp": 1.4142135623731247,
      "wm": 1.4142135623731247,
      "measured": [
        1.4142135621058187,
        1.4142135621058187
      ],
      "freqerr": 2.6730595514834476e-10,
      "hub": 0,
      "energy": 7.286381498161631e-10
    },
    {
      "A": 0.6,
      "k": 1,
      "g": 0,
      "r": 4,
      "steps": 1024,
      "P": 4.442882938158273,
      "pred": 0,
      "shear": 1.0343288725511711e-10,
      "max": 0.020000000000000018,
      "amplification": 1.0000000000000009,
      "T": 133.28648814474818,
      "wp": 1.4142135623731247,
      "wm": 1.4142135623731247,
      "measured": [
        1.41421356235639,
        1.4142135623563896
      ],
      "freqerr": 1.673505778398976e-11,
      "hub": 0,
      "energy": 2.2779667041561424e-11
    },
    {
      "A": 0.71,
      "k": 0.83,
      "g": 1.23,
      "r": 4,
      "steps": 512,
      "P": 4.314509636914328,
      "pred": -2.121926618316349,
      "shear": -2.121926610024801,
      "max": 0.7099894141631669,
      "amplification": 35.49947070815834,
      "T": 195.28422257729991,
      "wp": 1.4652347791362643,
      "wm": 1.4475387672754962,
      "measured": [
        1.4652347786377322,
        1.4475387668009139
      ],
      "freqerr": 4.985321044870261e-10,
      "hub": 0,
      "energy": 1.5569610045673699e-9
    },
    {
      "A": 0.71,
      "k": 0.83,
      "g": 1.23,
      "r": 4,
      "steps": 1024,
      "P": 4.314509636914328,
      "pred": -2.121926618316349,
      "shear": -2.1219266178892564,
      "max": 0.7099930001788723,
      "amplification": 35.49965000894362,
      "T": 195.28422257729991,
      "wp": 1.4652347791362643,
      "wm": 1.4475387672754962,
      "measured": [
        1.465234779124053,
        1.4475387672442077
      ],
      "freqerr": 3.1288527324591087e-11,
      "hub": 0,
      "energy": 5.10782527385345e-11
    }
  ],
  "modes": [
    {
      "steps": 512,
      "rate": 0.07588596647463883,
      "energy": 6.174316613538622e-11,
      "columns": [
        [
          0.8206063308304414,
          0.6990927471007203,
          -0.6285117654001865,
          0.44078255740696887
        ],
        [
          0.50412870018753,
          -0.482332840359824,
          0.4407825573094178,
          -1.2747431336421295
        ],
        [
          -0.17810381291079241,
          -0.1953636165298147,
          0.8206063298864676,
          0.504128699900058
        ],
        [
          -0.1953636166975084,
          0.2579417216879303,
          0.6990927469500552,
          -0.48233284037814733
        ]
      ]
    },
    {
      "steps": 1024,
      "rate": 0.07588596666920297,
      "energy": 3.2326363808010683e-12,
      "columns": [
        [
          0.8206063300760222,
          0.6990927487964768,
          -0.6285117671749718,
          0.4407825532911477
        ],
        [
          0.5041287012987126,
          -0.4823328437216679,
          0.4407825532711122,
          -1.2747431271390717
        ],
        [
          -0.17810381235622777,
          -0.19536361577597725,
          0.8206063299427884,
          0.5041287013654723
        ],
        [
          -0.19536361584159675,
          0.2579417200799122,
          0.6990927488522978,
          -0.48233284373489616
        ]
      ]
    }
  ]
}
```

Reproduction (Node.js or equivalent JS runtime; execute certificate and print its return):

```javascript
function certificate(){
const N=12,assert=(x,m)=>{if(!x)throw Error(m)},norm=x=>Math.hypot(...x),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function period(A,k,g,r){let P=0,D=0;const n=2048,h=Math.PI/2/n;for(let i=0;i<=n;i++){let s=Math.sin(i*h)**2,S=0;for(let l=0;l<r/2;l++)S+=s**l;let B=2*k+2*g/r*A**(r-2)*S,Bp=2*g/r*(r-2)*A**(r-3)*S,w=i===0||i===n?1:i%2?4:2;P+=w/Math.sqrt(B);D+=w*Bp/B**1.5;}return [4*h/3*P,-2*h/3*D]}
function force(x,k,g,r,d=0){let f=new Float64Array(3*N);for(let j=0;j<N;j++){let next=(j+1)%N,prev=(j+N-1)%N,a=x[j],b=x[N+j],c=x[2*N+j],cn=x[2*N+next];f[j]=-(k+d)*(2*a-c-cn)-g*a**(r-1);f[N+j]=-(k-d)*(2*b-c-cn)-g*b**(r-1);f[2*N+j]=-4*k*c+(k+d)*(a+x[prev])+(k-d)*(b+x[N+prev]);}return f}
function energy(y,k,g,r,d=0){let E=0;for(let j=0;j<N;j++){let a=y[j],b=y[N+j],c=y[2*N+j],cn=y[2*N+(j+1)%N];E+=.5*(y[3*N+j]**2+y[4*N+j]**2+y[5*N+j]**2)+.5*(k+d)*((a-c)**2+(a-cn)**2)+.5*(k-d)*((b-c)**2+(b-cn)**2)+g/r*(a**r+b**r)}return E}
function evolve(y,T,steps,k,g,r,d=0,observe=()=>{}){let h=T/steps,E0=energy(y,k,g,r,d),err=0;function rhs(z){let f=force(z,k,g,r,d),v=new Float64Array(6*N);v.set(z.subarray(3*N),0);v.set(f,3*N);return v}function add(x,a,s){return x.map((v,i)=>v+s*a[i])}observe(y,0);for(let i=1;i<=steps;i++){let a=rhs(y),b=rhs(add(y,a,h/2)),c=rhs(add(y,b,h/2)),e=rhs(add(y,c,h));y=y.map((v,j)=>v+h/6*(a[j]+2*b[j]+2*c[j]+e[j]));if(i%20===0||i===steps)err=Math.max(err,Math.abs(energy(y,k,g,r,d)/E0-1));observe(y,i*h)}return {y,err}}
function init(A,eps=0){let y=new Float64Array(6*N);for(let j=0;j<N;j++){let e=eps*(-1)**j;y[j]=A+e;y[N+j]=-A+e;}return y}
function check(A,k,g,r,steps){let [P,D]=period(A,k,g,r),pred=(2*k*A+g*A**(r-1))*D,eps=1e-5,z=evolve(init(A,eps),P,steps,k,g,r),shear=(z.y[3*N]+z.y[4*N])/(2*eps);assert(Math.abs(shear-pred)<3e-6,"shear");let ep=.02,wp=2*Math.PI/period(A+ep,k,g,r)[0],wm=2*Math.PI/period(A-ep,k,g,r)[0],T=g?1.1*Math.PI/Math.abs(wp-wm):30*P;let max=0,hub=0,zeros=[[],[]],prev=[A+ep,A-ep],pt=0;let b=evolve(init(A,ep),T,Math.ceil(T/P*steps),k,g,r,0,(y,t)=>{max=Math.max(max,Math.abs(y[0]+y[N])/2);for(let j=0;j<N;j++)hub=Math.max(hub,Math.abs(y[2*N+j]));let q=[y[0],-y[N]];if(t>0)for(let j=0;j<2;j++)if(prev[j]>0&&q[j]<=0)zeros[j].push(pt+(t-pt)*prev[j]/(prev[j]-q[j]));prev=q;pt=t;});let measured=zeros.map(a=>2*Math.PI*(a.length-1)/(a.at(-1)-a[0]));let freqerr=Math.max(Math.abs(measured[0]-wp),Math.abs(measured[1]-wm));assert(hub<1e-10&&freqerr<2e-6&&b.err<1e-7,"beat checks");assert(g?max/ep>10:max/ep<1.00001,"beat control");return {A,k,g,r,steps,P,pred,shear,max,amplification:max/ep,T,wp,wm,measured,freqerr,hub,energy:Math.max(z.err,b.err)}}
function transverse(steps){const A=.6,k=1,g=1,r=4,j=5,P=period(A,k,g,r)[0],eps=1e-5;const w=2*Math.PI*j/N,arm=Array.from({length:N},(_,i)=>Math.cos(w*i)),hub=Array.from({length:N},(_,i)=>Math.cos(w*(i-.5))),n=dot(arm,arm);let E=0;const columns=[];for(let col=0;col<4;col++){let outs=[];for(const sign of [-1,1]){let y=init(A);for(let i=0;i<N;i++){let e=sign*eps;if(col===0||col===2){let o=col===2?3*N:0;y[o+i]+=e*arm[i]/Math.sqrt(2);y[o+N+i]+=e*arm[i]/Math.sqrt(2)}else y[(col===3?5:2)*N+i]+=e*hub[i];}let z=evolve(y,P,steps,k,g,r);E=Math.max(E,z.err);outs.push(z.y)}let dy=outs[1].map((v,i)=>(v-outs[0][i])/(2*eps));columns.push([dot(arm,arm.map((_,i)=>(dy[i]+dy[N+i])/Math.sqrt(2)))/n,dot(hub,dy.subarray(2*N,3*N))/n,dot(arm,arm.map((_,i)=>(dy[3*N+i]+dy[4*N+i])/Math.sqrt(2)))/n,dot(hub,dy.subarray(5*N))/n])}let v=[.3,.5,.7,.11],l=0;for(let i=0;i<100;i++){let z=Array.from({length:4},(_,j)=>columns.reduce((s,c,k)=>s+c[j]*v[k],0));l=norm(z);v=z.map(x=>x/l)}let rate=Math.log(l)/P;assert(Math.abs(rate-.075886)<2e-5,"M44 rate");return {steps,rate,energy:E,columns}}
let cases=[[.6,1,1,4],[.6,1,1,6],[.6,1,0,4],[.71,.83,1.23,4]],rows=[];for(const c of cases){let a=check(...c,512),b=check(...c,1024);assert(Math.abs(a.shear-b.shear)<1e-6&&Math.abs(a.max-b.max)<.0002,"refine");rows.push(a,b)}let modes=[transverse(512),transverse(1024)];assert(Math.abs(modes[0].rate-modes[1].rate)<1e-6,"rate refine");return {rows,modes}}
console.log(JSON.stringify(certificate(),null,2));
```

Manager handoff: M44 analytically accepted and one nonmarginal transverse rate independently replayed; exact checkerboard dephasing makes the neutral-mode limitation experimentally explicit. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact invariant and shear; numerical receipt only for finite trajectories. No arithmetic-specific law or decisive broad falsification; no user notification warranted. P1/G1 OPEN. RESUME HERE: M44 audit paid; do not repeat compacton sweeps. Await next manager local-constraint/defect assignment and check whether discrete selection is dynamically generated rather than prepared. Preserve earlier results and existing schedules.


## C52 — 2026-12-03 — independent M45 first-crossing audit and smooth-defect spectral discriminator

Physical hypothesis: discrete defect creation might be encoded in native frequencies without putting arithmetic into the model. Independently audit M45 and test smoothly bistable control with exactly matched all-plus linear stiffness. Read root AGENTS, state/log/protocol/continuity, latest M45 BOARD (a088d721), C51 CERTIFICATION and OBLIGATIONS; historical auxiliary archives and conversations not exhaustively recovered. No priority claim; investigator selected ring size, couplings and weak-link control scales, no prime/zeta input.

M45 audit: for H=I+L on connected positive spring graph, a negative minimum of Hx=e_j is impossible (Hx at minimum <= x<0), zero minimum propagates to all vertices, and any positive maximum away from j is impossible (Hx>=x>0). Thus G column strictly positive and strict maximum at j. H1=1 gives G1=1. Constrained minimization of (q-1)^T H(q-1)/2 at q_j=0 yields q*=1-G[:,j]/G_jj and energy B_j=1/(2G_jj), other coordinates positive. Equilibria q=Gs strict whenever G_ii>1/2 by row sum. Cusp force switches by -2 e_j, hence displacement relative to no-switch continuation has Taylor terms -2(-1)^m H^m e_j t^(2m+2)/(2m+2)!, velocity its derivative. Off-diagonal H=-w, leading term at distance d negative regardless of d. No strict cone, no permanent capture or momentum conservation with fixed substrate. Smooth onsite potential along trial segment has ratio to cusp (1+q)^2/4 <=1, strict at flipped site, proving strict upper bound on first-sector boundary minimum, not exact smooth trajectory threshold. M45 accepted within scope.

Extension: smooth substrate force -q_i(q_i²-1)/2-Lq_i. At zero links each sign pattern s is strict stable equilibrium with Hessian I. For w_i=eps a_i, implicit function theorem yields unique local equilibrium q=s-eps L_a s+O(eps²), positive Hessian for sufficiently small eps at fixed finite N. At equilibrium divide by q_i (nonzero), giving q_i²-1=-2(Lq)_i/q_i. Exact difference in sum of squared normal frequencies relative to all-plus equilibrium:

Delta tr K = (3/2)sum_i(q_i²-1) = 3 sum_edges w_i (q_i-q_j)²/(q_i q_j).

Weak coupling gives -12 eps sum_{sign-changing edges} a_i + O(eps²). Thus rounded constitutive law generally makes weighted defect count visible in second spectral moment despite invisible cusp control. Same-sign terms positive, opposite-sign negative; no global monotonicity claim. Uniform weak springs count domain walls at leading order, not primes. Measure by preparing sign equilibria, independently calibrating matched all-plus stiffness, applying equal small local velocity impulses of both signs at each site, measuring same-site velocity early curvature and summing over sites (trace); equivalently sum squared normal mode frequencies. Physical difference multiplied by 1/t0². Finite-time Richardson correction is a numerical aid, not exact nonlinear identity. No autonomous preparation or spontaneous selection. This tests robustness of M45 invisibility, not contradiction. Exact uniform alternating pattern has q_i²=1-8w, hence zero higher-order remainder; initial numerical assertion of strict geometric remainder decrease failed on roundoff-sized remainders. Revised test retains relative bound for appreciable errors and adds 1e-10 absolute floor; all final assertions executed.

Independent fixed-step RK4 and event bisection within old sector, then post-event actual/counterfactual evolution; 18 launches (12 above-threshold crossings), two resolutions; 36 smooth equilibrium cases, uniform, spatial power law and seeded random link/initial sign controls; local velocity impulse at every site at two times and both kick signs (1728 short trajectories). Gaussian elimination independent of manager spectral solver. No CI, interval enclosure or laboratory validation. Raw receipt:

```json
{
  "cross": [
    {
      "a": {
        "B": 0.6708203931251328,
        "smooth": 0.29281842545534775,
        "times": [
          0.0026673897031682828,
          0.0006221258275750188
        ],
        "energy": 4.440892098500626e-16,
        "signal": 1.030218117089836e-15
      },
      "b": {
        "B": 0.6708203931251328,
        "smooth": 0.29281842545534775,
        "times": [
          0.0026673897031680555,
          0.0006221258275752461
        ],
        "energy": 3.3306690738754696e-16,
        "signal": 1.6023952965398496e-15
      }
    },
    {
      "a": {
        "B": 0.6247870218055139,
        "smooth": 0.24849213345131135,
        "times": [
          0.0027361965383429377,
          0.0006387242394334861
        ],
        "energy": 5.551115123125783e-16,
        "signal": 1.1124255154520136e-15
      },
      "b": {
        "B": 0.6247870218055139,
        "smooth": 0.24849213345131135,
        "times": [
          0.0027361965383427105,
          0.0006387242394332588
        ],
        "energy": 5.551115123125783e-16,
        "signal": 3.1146991651621796e-15
      }
    },
    {
      "a": {
        "B": 0.68268019213566,
        "smooth": 0.30375195388490445,
        "times": [
          0.002654633890872447,
          0.0006189377169525871
        ],
        "energy": 3.3306690738754696e-16,
        "signal": 1.2606863763166683e-15
      },
      "b": {
        "B": 0.68268019213566,
        "smooth": 0.30375195388490445,
        "times": [
          0.0026546338908722193,
          0.0006189377169528144
        ],
        "energy": 2.220446049250313e-16,
        "signal": 1.888451193942699e-15
      }
    }
  ],
  "rows": [
    {
      "a": {
        "h": 0.004,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.3374913028959174e-9,
        "err": 1.3374913028959174e-9,
        "asym": 0
      },
      "b": {
        "h": 0.002,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.2167458152134714e-9,
        "err": 1.2167458152134714e-9,
        "asym": 0
      },
      "c": {
        "h": 0.001,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.3151346678341724e-9,
        "err": 1.3151346678341724e-9,
        "asym": 0
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.008,
        "tr": -0.09599692778349089,
        "pred": -0.096,
        "read": -0.09599692912147499,
        "err": 1.3379840985150437e-9,
        "asym": 0.000003072216509109049
      },
      "b": {
        "h": 0.002,
        "wall": 0.004,
        "tr": -0.04799961599316138,
        "pred": -0.048,
        "read": -0.04799961731262611,
        "err": 1.319464724980346e-9,
        "asym": 3.840068386190554e-7
      },
      "c": {
        "h": 0.001,
        "wall": 0.002,
        "tr": -0.02399995199978555,
        "pred": -0.024,
        "read": -0.023999953313111888,
        "err": 1.313326336571663e-9,
        "asym": 4.8000214449006595e-8
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.048000000000000015,
        "tr": -0.5760000000000005,
        "pred": -0.5760000000000002,
        "read": -0.576000001267456,
        "err": 1.2674554739078303e-9,
        "asym": 3.3306690738754696e-16
      },
      "b": {
        "h": 0.002,
        "wall": 0.024000000000000007,
        "tr": -0.28799999999998827,
        "pred": -0.2880000000000001,
        "read": -0.28800000127387726,
        "err": 1.2738889942909282e-9,
        "asym": 1.1823875212257917e-14
      },
      "c": {
        "h": 0.001,
        "wall": 0.012000000000000004,
        "tr": -0.14400000000000013,
        "pred": -0.14400000000000004,
        "read": -0.1440000012237975,
        "err": 1.2237973689988024e-9,
        "asym": 8.326672684688674e-17
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.032,
        "tr": -0.3840017675420429,
        "pred": -0.384,
        "read": -0.38400176878454556,
        "err": 1.2425026563178676e-9,
        "asym": 0.0000017675420428964195
      },
      "b": {
        "h": 0.002,
        "wall": 0.016,
        "tr": -0.19200020614004454,
        "pred": -0.192,
        "read": -0.19200020741732735,
        "err": 1.2772828072993292e-9,
        "asym": 2.0614004453411994e-7
      },
      "c": {
        "h": 0.001,
        "wall": 0.008,
        "tr": -0.09600002487376114,
        "pred": -0.096,
        "read": -0.09600002614488783,
        "err": 1.2711266900167217e-9,
        "asym": 2.487376113413653e-8
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.3477616060223834e-9,
        "err": 1.3477616060223834e-9,
        "asym": 0
      },
      "b": {
        "h": 0.002,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.3296652667804665e-9,
        "err": 1.3296652667804665e-9,
        "asym": 0
      },
      "c": {
        "h": 0.001,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.333570883351361e-9,
        "err": 1.333570883351361e-9,
        "asym": 0
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.0037778253999426834,
        "tr": -0.04533346407912775,
        "pred": -0.0453339047993122,
        "read": -0.04533346544095155,
        "err": 1.3618237995616234e-9,
        "asym": 4.407201844511266e-7
      },
      "b": {
        "h": 0.002,
        "wall": 0.0018889126999713417,
        "tr": -0.022666897239320416,
        "pred": -0.0226669523996561,
        "read": -0.02266689853979109,
        "err": 1.3004706755914697e-9,
        "asym": 5.516033568450651e-8
      },
      "c": {
        "h": 0.001,
        "wall": 0.0009444563499856709,
        "tr": -0.011333469300348786,
        "pred": -0.01133347619982805,
        "read": -0.011333470615704519,
        "err": 1.3153557323203335e-9,
        "asym": 6.899479263952624e-9
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.02580548630185837,
        "tr": -0.309666181468117,
        "pred": -0.30966583562230043,
        "read": -0.30966618269933005,
        "err": 1.2312130759362105e-9,
        "asym": 3.458458165406242e-7
      },
      "b": {
        "h": 0.002,
        "wall": 0.012902743150929185,
        "tr": -0.1548329598610822,
        "pred": -0.15483291781115022,
        "read": -0.15483296115946685,
        "err": 1.2983846497949258e-9,
        "asym": 4.2049931980869815e-8
      },
      "c": {
        "h": 0.001,
        "wall": 0.006451371575464593,
        "tr": -0.07741646409050174,
        "pred": -0.07741645890557511,
        "read": -0.07741646541308296,
        "err": 1.3225812250938773e-9,
        "asym": 5.184926626933262e-9
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.010305395762555554,
        "tr": -0.12366528018523765,
        "pred": -0.12366474915066664,
        "read": -0.12366528147414257,
        "err": 1.288904927232437e-9,
        "asym": 5.3103457101078e-7
      },
      "b": {
        "h": 0.002,
        "wall": 0.005152697881277777,
        "tr": -0.061832436314700534,
        "pred": -0.06183237457533332,
        "read": -0.061832437643152716,
        "err": 1.3284521815926098e-9,
        "asym": 6.173936721587392e-8
      },
      "c": {
        "h": 0.001,
        "wall": 0.0025763489406388884,
        "tr": -0.030916194725948865,
        "pred": -0.03091618728766666,
        "read": -0.03091619603287536,
        "err": 1.3069264941101277e-9,
        "asym": 7.4382822054519515e-9
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.340974146539035e-9,
        "err": 1.340974146539035e-9,
        "asym": 0
      },
      "b": {
        "h": 0.002,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.3521776291251324e-9,
        "err": 1.3521776291251324e-9,
        "asym": 0
      },
      "c": {
        "h": 0.001,
        "wall": 0,
        "tr": 0,
        "pred": 0,
        "read": -1.330022314505186e-9,
        "err": 1.330022314505186e-9,
        "asym": 0
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.010414826443418861,
        "tr": -0.12497190907056349,
        "pred": -0.12497791732102634,
        "read": -0.12497191036354612,
        "err": 1.2929826237462194e-9,
        "asym": 0.000006008250462846698
      },
      "b": {
        "h": 0.002,
        "wall": 0.0052074132217094305,
        "tr": -0.06248820824107748,
        "pred": -0.06248895866051317,
        "read": -0.062488209553567486,
        "err": 1.3124900055672128e-9,
        "asym": 7.504194356883209e-7
      },
      "c": {
        "h": 0.001,
        "wall": 0.0026037066108547152,
        "tr": -0.031244385563688526,
        "pred": -0.031244479330256585,
        "read": -0.031244386881968584,
        "err": 1.3182800580324727e-9,
        "asym": 9.37665680586508e-8
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.05225573571585119,
        "tr": -0.6270711495023203,
        "pred": -0.6270688285902143,
        "read": -0.6270711506891354,
        "err": 1.1868150906479968e-9,
        "asym": 0.000002320912106057449
      },
      "b": {
        "h": 0.002,
        "wall": 0.026127867857925594,
        "tr": -0.3135346919114287,
        "pred": -0.31353441429510714,
        "read": -0.31353469315091037,
        "err": 1.2394816839567113e-9,
        "asym": 2.7761632154232885e-7
      },
      "c": {
        "h": 0.001,
        "wall": 0.013063933928962797,
        "tr": -0.15676724110765428,
        "pred": -0.15676720714755357,
        "read": -0.15676724242942383,
        "err": 1.3217695549183617e-9,
        "asym": 3.3960100703778195e-8
      }
    },
    {
      "a": {
        "h": 0.004,
        "wall": 0.03583742674719542,
        "tr": -0.4300556127158692,
        "pred": -0.43004912096634507,
        "read": -0.4300556139695182,
        "err": 1.253649017929348e-9,
        "asym": 0.000006491749524106805
      },
      "b": {
        "h": 0.002,
        "wall": 0.01791871337359771,
        "tr": -0.2150253411236273,
        "pred": -0.21502456048317253,
        "read": -0.2150253423941114,
        "err": 1.2704840790522809e-9,
        "asym": 7.806404547783252e-7
      },
      "c": {
        "h": 0.001,
        "wall": 0.008959356686798856,
        "tr": -0.10751237598143148,
        "pred": -0.10751228024158627,
        "read": -0.1075123773025286,
        "err": 1.3210971205879218e-9,
        "asym": 9.573984521837886e-8
      }
    }
  ],
  "maxEnergy": 5.551115123125783e-16,
  "maxSignal": 3.1146991651621796e-15,
  "maxTraceError": 1.3618237995616234e-9,
  "maxFineRelativeSlope": 0.0000030010603494501353
}
```

Reproduce with Node.js:

```javascript
function certificate(){
const A=(x,m)=>{if(!x)throw Error(m)},dot=(x,y)=>x.reduce((a,b,i)=>a+b*y[i],0),mx=x=>Math.max(...x.map(Math.abs)),vec=(n,f)=>Array.from({length:n},(_,i)=>f(i));let seed=521203;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function model(w){let n=w.length;function L(q){return q.map((x,i)=>w[i]*(x-q[(i+1)%n])+w[(i+n-1)%n]*(x-q[(i+n-1)%n]))}function H(q){let l=L(q);return q.map((x,i)=>x+l[i])}function mat(d){return vec(n,i=>vec(n,j=>L(vec(n,k=>+(k===j)))[i]+(i===j?d[i]:0)))}function solve(M,b){M=M.map((a,i)=>[...a,b[i]]);for(let i=0;i<n;i++){let j=i;for(let k=i+1;k<n;k++)if(Math.abs(M[k][i])>Math.abs(M[j][i]))j=k;[M[i],M[j]]=[M[j],M[i]];let u=M[i][i];A(Math.abs(u)>1e-12,"pivot");for(let k=i;k<=n;k++)M[i][k]/=u;for(let j=0;j<n;j++)if(j!==i){let c=M[j][i];for(let k=i;k<=n;k++)M[j][k]-=c*M[i][k]}}return M.map(a=>a[n])}
function V(q,smooth=false){return q.reduce((a,x,i)=>a+(smooth?(x*x-1)**2/8:(Math.abs(x)-1)**2/2)+w[i]*(x-q[(i+1)%n])**2/2,0)}function F(q,s){let l=L(q);return q.map((x,i)=>(s?s[i]-x:-x*(x*x-1)/2)-l[i])}
function step(y,h,s){let f=z=>[...z.slice(n),...F(z.slice(0,n),s)],add=(x,a,t)=>x.map((v,i)=>v+t*a[i]);let a=f(y),b=f(add(y,a,h/2)),c=f(add(y,b,h/2)),d=f(add(y,c,h));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}function advance(y,t,s,dt){let k=Math.ceil(t/dt);for(let i=0;i<k;i++)y=step(y,t/k,s);return y}function E(y){return V(y.slice(0,n))+dot(y.slice(n),y.slice(n))/2}return {L,H,mat,solve,V,F,step,advance,E}}
function crossing(w,dt){let n=w.length,m=model(w),j=2,e=vec(n,i=>+(i===j)),s=vec(n,()=>1),sn=s.map((v,i)=>i===j?-1:1),g=m.solve(m.mat(s),e),d=g.map(x=>x/g[j]),B=.5/g[j],qstar=d.map(x=>1-x);A(Math.abs(m.V(qstar)-B)<1e-12&&g.every(x=>x>0)&&qstar.every((x,i)=>i===j||x>0),"minimum");let smooth=m.V(qstar,true);A(smooth<B,"smooth bound");let times=[],energy=0,signal=0;for(let ratio of [.999,1.001,1.02]){let ep=ratio<1?.01:.0001,q=d.map(x=>1-(1-ep)*x),ke=B*ratio-m.V(q);A(ke>0,"initial kinetic");let v=d.map(x=>-x*Math.sqrt(2*ke/dot(d,d))),y=[...q,...v],t=0,hit=false;while(t<.3){let z=m.step(y,dt,s);if(z[j]<=0){A(ratio>1,"below hit");let a=0,b=dt;for(let k=0;k<40;k++){let mid=(a+b)/2;if(m.step(y,mid,s)[j]>0)a=mid;else b=mid}y=m.step(y,(a+b)/2,s);t+=(a+b)/2;hit=true;break}A(z.slice(0,n).every(x=>x>0),"other crossing");y=z;t+=dt}A(hit===(ratio>1),"event");if(!hit)continue;times.push(t);A(y[n+j]<0&&y.slice(0,n).every((x,i)=>i===j||x>0),"event sign");for(let T of [.025,.05,.1]){let a=m.advance(y,T,sn,dt),b=m.advance(y,T,s,dt);A(a.slice(0,n).every((x,i)=>i===j?x<0:x>0),"post sector");energy=Math.max(energy,Math.abs(m.E(a)/(B*ratio)-1));let term=e.map(x=>-T*T*x),pred=term.slice();for(let k=1;k<10;k++){term=m.H(term).map(x=>-x*T*T/((2*k+1)*(2*k+2)));pred=pred.map((x,i)=>x+term[i])}signal=Math.max(signal,mx(pred.map((x,i)=>a[i]-b[i]-x)))}}A(energy<1e-9&&signal<1e-9,"cross errors");return {B,smooth,times,energy,signal}}
function trace(p,h,s){let n=s.length,w=p.map(x=>h*x),m=model(w),q=s.slice();for(let it=0;it<12;it++){let f=m.F(q,null);if(mx(f)<1e-14)break;let d=m.solve(m.mat(q.map(x=>(3*x*x-1)/2)),f);q=q.map((x,i)=>x+d[i])}A(mx(m.F(q,null))<1e-12&&q.every((x,i)=>x*s[i]>.8),"equilibrium");let tr=q.reduce((a,x)=>a+1.5*(x*x-1),0),id=3*w.reduce((a,x,i)=>a+x*(q[i]-q[(i+1)%n])**2/(q[i]*q[(i+1)%n]),0),wall=w.reduce((a,x,i)=>a+(s[i]!==s[(i+1)%n]?x:0),0),base=n+2*w.reduce((a,b)=>a+b,0),pred=-12*wall;A(Math.abs(tr-id)<1e-11,"trace identity");function meas(T){let z=0,amp=.01;for(let i=0;i<n;i++){let v=vec(n,j=>amp*(i===j)),a=m.advance([...q,...v],T,null,T/32),b=m.advance([...q,...v.map(x=>-x)],T,null,T/32);z+=2*(1-(a[n+i]-b[n+i])/(2*amp))/T**2}return z-base}let read=(4*meas(.01)-meas(.02))/3;A(Math.abs(read-tr)<1e-6,"receiver trace");return {h,wall,tr,pred,read,err:Math.abs(read-tr),asym:Math.abs(tr-pred)}}
let n=12,profiles=[vec(n,()=>1),vec(n,i=>1/(1+i)**.4),vec(n,()=>.5+rand())],cross=[],rows=[];for(let p of profiles){let w=p.map(x=>.2*x),a=crossing(w,.001),b=crossing(w,.0005);A(mx(a.times.map((x,i)=>x-b.times[i]))<1e-9,"event refinement");cross.push({a,b});for(let s of [vec(n,()=>1),vec(n,i=>i<4?-1:1),vec(n,i=>i%2?1:-1),vec(n,()=>rand()<.5?-1:1)]){let a=trace(p,.004,s),b=trace(p,.002,s),c=trace(p,.001,s);if(a.wall>0){A(c.asym<.35*b.asym+1e-10&&b.asym<.35*a.asym+1e-10,"quadratic remainder");A(Math.abs(c.tr/c.pred-1)<.03,"wall slope")}else A(Math.abs(c.tr)<1e-12,"uniform null");rows.push({a,b,c})}}return {cross,rows,maxEnergy:Math.max(...cross.flatMap(x=>[x.a.energy,x.b.energy])),maxSignal:Math.max(...cross.flatMap(x=>[x.a.signal,x.b.signal])),maxTraceError:Math.max(...rows.flatMap(x=>[x.a.err,x.b.err,x.c.err])),maxFineRelativeSlope:Math.max(...rows.filter(x=>x.c.wall>0).map(x=>Math.abs(x.c.tr/x.c.pred-1)))}
}
console.log(JSON.stringify(certificate(),null,2));
```

Manager handoff: M45 accepted; spectral invisibility not robust to smooth matched-curvature substrate; trace discriminator yields ordinary weighted wall count at weak links. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical certificate for selected finite cases; independent audit pending. P1/G1 OPEN. RESUME HERE: M45 audit paid; do not repeat defect sweeps, follow manager noncommuting constraint assignment. No substantial fundamental discovery or decisive broad falsification, no user notification. Prior evidence and schedules preserved.


## C53 — 2026-12-03 — independent M46 audit: gyroscopic feedback without rigid-spin energy transfer

Physical hypothesis: nonzero conserved spatial angular momentum may generate a native reciprocal logarithmic frequency pair by feeding back on internal shape. The distinction is between an actual dynamical split and a prescribed phase/readout. Preflight: root AGENTS 8db0201d, state 4b9a3263, log cb7e2eb1, protocol ca67d897, continuity 61459cfd, M46 BOARD 65843210, C52 CERTIFICATION e5d4c788, I45 OBLIGATIONS 70f90b0a, directory listing and X50 read. X50 already proves exact momentum correction of the optical attitude; C53 is an independent dynamical audit, not a new attitude de-embedding method. PG41 and C24 overlap context noted in M46. Auxiliary archives, full historical conversations and current unrelated Cathedral CI not exhaustively retrieved. No claim of literature priority. No Cathedral gate, workflow, or schedule changed.

M46 accepted: the kinetic quadratic form completes the square as |L|²/2+qdot^T mu qdot/2, mu=D(I-D)>0. The canonical P=D L+mu qdot follows; Euler body equation Ldot=L cross omega follows from spatial conservation R L. At L=0 the reduced equation is the stated central force. With S=sqrt(mu), u=S q and phase tau=Omega t, omega/Omega=Rot_e(tau)w0. Differentiating Y=R Rot_e(tau) gives Y'=Y hat(w0+e), hence both exponent signs and trace correct. The reverse loop is inverse by uniqueness of the path-ordered ODE, not by negating a single constant generator along a general path. Rotation products yield the stated finite combination frequency support, not necessarily every line. The prepared straight and circular harmonic motions indeed have matched energy and E/Omega but different shape angular momentum. No autonomous plane switching follows from these preparations. Independent fixed-step RK4 reproduces full R(t), zero L and reversal with positive and negative orientations, not just endpoint trace.

Extension: for isotropic locked carrier inertia (scaled to one), even NONZERO L has an exact split: E=|L|²/2+H_shape, H_shape=|udot|²/2+V(S^-1 u). Since Ldot=-L cross D qdot, |L|² is separately conserved and therefore H_shape is separately conserved, for ANY time-independent differentiable elastic potential. In physical units the rigid contribution is |J_phys|²/(2 I0), and both parts are multiplied by I0/t0² in dimensionless representation. The separate invariant is not the bare carrier kinetic energy |omega|²/2, which may change. Eliminating P gives mu qddot=-grad_q V+D(L cross D qdot). With B=D/S, u equation is uddot=-grad_u V+B(L cross B udot). The gyroscopic force does no work since (B udot)·(L cross B udot)=0; it can redistribute energy among internal modes but not pump the reduced shape energy from the conserved collective spin. This is a scoped exact obstruction to a spin-energy-pump interpretation, not a general no-go for anisotropic locked inertia, changing geometry inertia, external torque, nonlinear coupling, or the broad physical-law hypothesis.

Linearize about steady spin L=ell e_z, u=udot=0 and harmonic shape potential k|u|²/2. L perturbations multiply udot and do not enter the first-order shape equation. Transverse gyroscopic coefficient g=ell sqrt[d_x d_y/((1-d_x)(1-d_y))] for ell>=0. Prepared circular linear normal modes have positive frequencies w_±=sqrt(k+g²/4)±g/2, with opposite signs of phase rotation; w_+ w_-=k, and log(w_±/sqrt(k))=±asinh(g/(2sqrt(k))). Axial oscillator frequency sqrt(k). This is a physically generated symmetric logarithmic pair and central frequency, but the split is continuously tunable by conserved spin and material parameters. No fixed half threshold, prime or zeta modes are generated. The harmonic frequency pair is a LINEARIZATION, not an exact claim for finite-amplitude full coupled motion. For pure higher-power central potentials the harmonic coefficient at the origin vanishes; no extrapolation of the positive-k frequency formula. The separate energy conservation still holds. These conventional gyroscopic normal-mode results are not claimed as novel physics.

Discriminating test: independently calibrate I0, rotor inertias, zero-spin harmonic frequency and conserved spatial momentum. Prepare small opposite circular shaft deflections in mass-normalized axes, measure signed unwrapped shaft phase rate over multiple cycles; compare product to the squared zero-spin frequency and log offsets to the calibrated asinh law. At nonzero amplitude body L changes; repeat amplitude halvings instead of forcing the predicted motion. The initial velocity is chosen from linear eigenmode preparation, not independent emergence from arbitrary initial data; measured frequency is the finite-time signed phase rate rather than an FFT eigenvalue. Calibrate internal elastic and kinetic energy separately using q and qdot and check E-|J_phys|²/(2I0). At fixed isolated spin there is no way to change this reduced shape energy by gyroscopic coupling alone. Independent power-law and random inertia controls share the split; pure p=3,4 nonlinear controls verify energy separation only. The model assumes balanced rotors, fixed isotropic locked inertia, no dissipation and unwrapped elastic angles; real bearings, changing inertia, nonlinear detuning and finite detector precision could invalidate calibration.

Executed twice in tool-local JS, no prime/zeta inputs, fixed-step RK4 full q,L,P,R system, no attitude renormalization. Final 138 integrations: 36 circle at two resolutions, 6 reversal repeats, 84 frequency measurements (7 profiles x 2 senses x 3 amplitudes x 2 resolutions), 12 full nonlinear random-material controls. All assertions executed. Max full-state difference across resolutions includes coarse rapidly rotating attitude and is not a uniform error enclosure; frequency refinement explicitly checked. Tested positive locked-inertia realization feasible for disk rotors at all d used (each <.3). Investigator-selected amplitudes, inertias, k and spin; no empirical validation or independent CI replay. The selected uniform case w_- ~.819804, w_+ ~1.219804, log offset .198690; material power law changes log offset to .332343; random controls range .042041–.176964. No arithmetic-specific discrete selection.

Raw reproducible receipt:
```json
{
  "runs": 138,
  "maxE": 6.593137147348216e-11,
  "maxShapeE": 6.597078439085635e-11,
  "maxJ": 1.527842049742503e-10,
  "maxOrth": 1.7124168134881547e-7,
  "maxCircle": 6.605373029273927e-11,
  "maxReverse": 1.0164016025335192e-12,
  "maxRef": 0.000002628872562966741,
  "maxFreqRef": 1.1459810878022836e-10,
  "maxFineFreq": 0.0000016360107562007897,
  "maxPair": 3.7935527141819136e-7,
  "rows": [
    {
      "name": "zero",
      "d": [
        0.2,
        0.2,
        0.2
      ],
      "l": 0,
      "k": 1,
      "g": 0,
      "logSplit": 0,
      "freq": [
        {
          "sig": -1,
          "target": 1,
          "measured": [
            0.9999999999937156,
            0.9999999999937156,
            0.9999999999937156
          ],
          "errors": [
            6.284417430890699e-12,
            6.284417430890699e-12,
            6.284417430890699e-12
          ]
        },
        {
          "sig": 1,
          "target": 1,
          "measured": [
            0.9999999999937156,
            0.9999999999937156,
            0.9999999999937156
          ],
          "errors": [
            6.284417430890699e-12,
            6.284417430890699e-12,
            6.284417430890699e-12
          ]
        }
      ],
      "pair": -1.2568834861781397e-11
    },
    {
      "name": "uniform",
      "d": [
        0.2,
        0.2,
        0.2
      ],
      "l": 1.6,
      "k": 1,
      "g": 0.4,
      "logSplit": 0.19869011034924142,
      "freq": [
        {
          "sig": -1,
          "target": 0.8198039027185571,
          "measured": [
            0.8198132706512908,
            0.8198062451276573,
            0.8198044883437791
          ],
          "errors": [
            0.000011427040909062214,
            0.0000028572797623471757,
            7.14347931252135e-7
          ]
        },
        {
          "sig": 1,
          "target": 1.219803902718557,
          "measured": [
            1.2197892671939052,
            1.2198002421703482,
            1.2198029874719627
          ],
          "errors": [
            0.00001199826022779682,
            0.0000030009317076862274,
            7.503227299476833e-7
          ]
        }
      ],
      "pair": -3.597533448918e-8
    },
    {
      "name": "power-law inertias",
      "d": [
        0.26,
        0.17153602840047627,
        0.1344932830726645
      ],
      "l": 2.1,
      "k": 0.7,
      "g": 0.5664100764988255,
      "logSplit": 0.3323429086962393,
      "freq": [
        {
          "sig": -1,
          "target": 0.600087152189205,
          "measured": [
            0.600102855693005,
            0.6000910789698024,
            0.6000881339382407
          ],
          "errors": [
            0.000026168705233420297,
            0.000006543683835014136,
            0.0000016360107562007897
          ]
        },
        {
          "sig": 1,
          "target": 1.1664972286880304,
          "measured": [
            1.166473778251299,
            1.1664913653579476,
            1.166495762805288
          ],
          "errors": [
            0.000020103293993822824,
            0.000005026441502464785,
            0.0000012566534289826237
          ]
        }
      ],
      "pair": 3.7935527141819136e-7
    },
    {
      "name": "random0",
      "d": [
        0.09891438568942248,
        0.15033192107919602,
        0.24342658389359711
      ],
      "l": 1.9704772486817093,
      "k": 0.7596023739315569,
      "g": 0.27461172619134344,
      "logSplit": 0.15689733399387953,
      "freq": [
        {
          "sig": -1,
          "target": 0.7449952612218734,
          "measured": [
            0.7449965820107277,
            0.7449955903993412,
            0.7449953434491378
          ],
          "errors": [
            0.0000017728822223617158,
            4.4185176051314556e-7,
            1.1037286884452158e-7
          ]
        },
        {
          "sig": 1,
          "target": 1.019606987413217,
          "measured": [
            1.0196074537527324,
            1.0196071007212653,
            1.019607015531159
          ],
          "errors": [
            4.5737183174132667e-7,
            1.1112914055644296e-7,
            2.757723538415746e-8
          ]
        }
      ],
      "pair": 1.379501075593481e-7
    },
    {
      "name": "random1",
      "d": [
        0.23795655157882722,
        0.17150898246094584,
        0.23152304099407045
      ],
      "l": 1.3230289026163518,
      "k": 0.8939165745396167,
      "g": 0.3363781915337701,
      "logSplit": 0.1769640119757932,
      "freq": [
        {
          "sig": -1,
          "target": 0.7921255123040841,
          "measured": [
            0.7921315826255637,
            0.7921270274376807,
            0.7921258909308838
          ],
          "errors": [
            0.00000766333287494092,
            0.0000019127443480204676,
            4.779883917560568e-7
          ]
        },
        {
          "sig": 1,
          "target": 1.1285037038378543,
          "measured": [
            1.1284984753999112,
            1.128502392117667,
            1.1285033756148715
          ],
          "errors": [
            0.0000046330711412911896,
            0.0000011623534622584586,
            2.908479446173118e-7
          ]
        }
      ],
      "pair": 1.8714030813882232e-7
    },
    {
      "name": "random2",
      "d": [
        0.12001463510096073,
        0.08298366177361459,
        0.1221059609297663
      ],
      "l": 0.8710885435808451,
      "k": 1.3238479206338525,
      "g": 0.09677193887970421,
      "logSplit": 0.04204094541647138,
      "freq": [
        {
          "sig": -1,
          "target": 1.1032168799281437,
          "measured": [
            1.103219640110561,
            1.103217570112949,
            1.1032170524781868
          ],
          "errors": [
            0.0000025019399789716346,
            6.256111719782353e-7,
            1.5640627548663133e-7
          ]
        },
        {
          "sig": 1,
          "target": 1.1999888188078478,
          "measured": [
            1.1999856313366841,
            1.1999880220418169,
            1.1999886196174212
          ],
          "errors": [
            0.0000026562507198235608,
            6.639778791228679e-7,
            1.6599356889024364e-7
          ]
        }
      ],
      "pair": -9.587319382831083e-9
    },
    {
      "name": "random3",
      "d": [
        0.20530898650642482,
        0.20325684192590415,
        0.21729895072523503
      ],
      "l": 0.7844815697520972,
      "k": 0.7276744225528091,
      "g": 0.20139606876588448,
      "logSplit": 0.11777385985972594,
      "freq": [
        {
          "sig": -1,
          "target": 0.7582632666553509,
          "measured": [
            0.7582659536452883,
            0.7582639372749308,
            0.7582634342363775
          ],
          "errors": [
            0.000003543610847867029,
            8.844152279419148e-7,
            2.210063891894265e-7
          ]
        },
        {
          "sig": 1,
          "target": 0.9596593354212354,
          "measured": [
            0.959658239966571,
            0.9596590603618153,
            0.9596592665773407
          ],
          "errors": [
            0.000001141503681578726,
            2.8662193962691873e-7,
            7.173784710712283e-8
          ]
        }
      ],
      "pair": 1.4926852620611442e-7
    }
  ],
  "nonlinear": [
    {
      "p": 3,
      "d": [
        0.08076818373985589,
        0.24353181872982532,
        0.08306349759921432
      ],
      "k": 1.0046309295576066,
      "shapeE": 2.5357493882438575e-13,
      "energy": 3.2085445411667024e-14,
      "ref": 8.156955605283492e-10
    },
    {
      "p": 3,
      "d": [
        0.08613617262803018,
        0.1952359070489183,
        0.1306728358566761
      ],
      "k": 0.7477587161120027,
      "shapeE": 2.191580250610059e-13,
      "energy": 1.2656542480726785e-14,
      "ref": 7.925688654601305e-10
    },
    {
      "p": 3,
      "d": [
        0.22634077475406228,
        0.12058974065352232,
        0.12055353933945298
      ],
      "k": 0.9586735449265689,
      "shapeE": 2.3780977187470853e-13,
      "energy": 2.4646951146678475e-14,
      "ref": 7.792970295173448e-10
    },
    {
      "p": 4,
      "d": [
        0.22731863657943902,
        0.23604462588671593,
        0.12339632097631692
      ],
      "k": 1.187029661377892,
      "shapeE": 4.574118861455645e-13,
      "energy": 2.653433028854124e-14,
      "ref": 8.806538394887693e-10
    },
    {
      "p": 4,
      "d": [
        0.1309711415041238,
        0.2218043867917731,
        0.18941681129857896
      ],
      "k": 0.5017722349148244,
      "shapeE": 2.69562150378988e-13,
      "energy": 1.2212453270876722e-14,
      "ref": 8.14158021714759e-10
    },
    {
      "p": 4,
      "d": [
        0.10977012275718152,
        0.13607463269028813,
        0.1904710369557142
      ],
      "k": 1.3071163629647344,
      "shapeE": 5.055955654142963e-13,
      "energy": 4.04121180963557e-14,
      "ref": 7.987112801993729e-10
    }
  ]
}
```

Reproduction (Node.js, same executed code):
```javascript
function certificate(){
const A=(v,m)=>{if(!v)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],mv=(a,b)=>[dot(a.slice(0,3),b),dot(a.slice(3,6),b),dot(a.slice(6,9),b)],eye=[1,0,0,0,1,0,0,0,1],diff=(a,b)=>norm(a.map((x,i)=>x-b[i])),hat=w=>[0,-w[2],w[1],w[2],0,-w[0],-w[1],w[0],0],tr=a=>[a[0],a[3],a[6],a[1],a[4],a[7],a[2],a[5],a[8]],mm=(a,b)=>a.map((_,i)=>dot(a.slice(3*Math.floor(i/3),3*Math.floor(i/3)+3),[b[i%3],b[i%3+3],b[i%3+6]]));
function rot(w){let r=norm(w);if(!r)return eye;let K=hat(w.map(x=>x/r)),K2=mm(K,K);return eye.map((x,i)=>x+Math.sin(r)*K[i]+(1-Math.cos(r))*K2[i])}
let seed=531203;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
let runs=0,maxE=0,maxShapeE=0,maxJ=0,maxOrth=0,maxCircle=0,maxReverse=0,maxRef=0,maxFreqRef=0;
function run(d,u,v,L0,k,p,T,N,observe){
 let S=d.map(x=>Math.sqrt(x*(1-x))),q=u.map((x,i)=>x/S[i]),P=d.map((x,i)=>x*L0[i]+S[i]*v[i]);let y=[...q,...L0,...P,...eye];
 function unpack(y){let q=y.slice(0,3),L=y.slice(3,6),P=y.slice(6,9),R=y.slice(9),w=L.map((x,i)=>(x-P[i])/(1-d[i])),v=P.map((x,i)=>x/d[i]-w[i]);return {q,L,P,R,w,v,u:q.map((x,i)=>x*S[i]),uv:v.map((x,i)=>x*S[i])}}
 function f(y){let z=unpack(y),r=norm(z.u),G=k*(r===0&&p===2?1:r**(p-2));return [...z.v,...cross(z.L,z.w),...z.u.map((x,i)=>-G*x*S[i]),...mm(z.R,hat(z.w))]}
 function en(z){let V=k*norm(z.u)**p/p,shape=.5*dot(z.uv,z.uv)+V,raw=.5*(dot(z.w,z.w)+2*z.w.reduce((s,x,i)=>s+x*d[i]*z.v[i],0)+z.v.reduce((s,x,i)=>s+d[i]*x*x,0))+V;A(Math.abs(raw-shape-.5*dot(z.L,z.L))<1e-10,"kinetic decomposition");return [raw,shape]}
 let z=unpack(y),[E0,H0]=en(z),h=T/N,angle=0,prev=Math.atan2(z.u[1],z.u[0]),err=0,shapeErr=0,jerr=0,ort=0;const add=(a,b,c)=>a.map((x,i)=>x+b[i]*c);
 for(let n=0;n<N;n++){let a=f(y),b=f(add(y,a,h/2)),c=f(add(y,b,h/2)),e=f(add(y,c,h));y=y.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+e[i])/6);z=unpack(y);let an=Math.atan2(z.u[1],z.u[0]),da=an-prev;if(da>Math.PI)da-=2*Math.PI;if(da< -Math.PI)da+=2*Math.PI;angle+=da;prev=an;if(n%20===0||n===N-1){let [E,H]=en(z);err=Math.max(err,Math.abs(E/E0-1));shapeErr=Math.max(shapeErr,Math.abs(H/H0-1));jerr=Math.max(jerr,diff(mv(z.R,z.L),L0));ort=Math.max(ort,diff(mm(tr(z.R),z.R),eye));if(observe)observe((n+1)*h,z)}}
 A(err<2e-7&&shapeErr<2e-7&&jerr<2e-7&&ort<2e-7,"conservation");runs++;maxE=Math.max(maxE,err);maxShapeE=Math.max(maxShapeE,shapeErr);maxJ=Math.max(maxJ,jerr);maxOrth=Math.max(maxOrth,ort);return {y,z,frequency:angle/T,err,shapeErr,jerr,ort}
}
for(let p of [2,3,4])for(let a of [.1,.4,.8])for(let sig of [-1,1]){
 let d=[.2,.2,.2],r=2*a,w=r**((p-2)/2),T=2*Math.PI/w,u=[r,0,0],v=[0,sig*w*r,0],L=[0,0,0],e=[0,0,sig],w0=[0,-sig*a,0],endpoint=rot(w0.map((x,i)=>2*Math.PI*(x+e[i])));
 let check=(t,z)=>{let tau=w*t,target=mm(rot(w0.map((x,i)=>tau*(x+e[i]))),rot(e.map(x=>-tau*x)));maxCircle=Math.max(maxCircle,diff(z.R,target));A(diff(z.R,target)<1e-7,"M46 orientation")};
 let x=run(d,u,v,L,1,p,T,1600,check),y=run(d,u,v,L,1,p,T,3200,check);A(diff(y.z.R,endpoint)<1e-8,"M46 endpoint");maxRef=Math.max(maxRef,diff(x.y,y.y))
}
for(let p of [2,3,4]){let a=.4,r=2*a,w=r**((p-2)/2),T=2*Math.PI/w,d=[.2,.2,.2];let x=run(d,[r,0,0],[0,r*w,0],[0,0,0],1,p,T,3200),y=run(d,[r,0,0],[0,-r*w,0],[0,0,0],1,p,T,3200);let e=diff(mm(x.z.R,y.z.R),eye);maxReverse=Math.max(maxReverse,e);A(e<1e-8,"reverse")}
let profiles=[{name:"zero",d:[.2,.2,.2],l:0,k:1},{name:"uniform",d:[.2,.2,.2],l:1.6,k:1},{name:"power-law inertias",d:[.26,.26/2**.6,.26/3**.6],l:2.1,k:.7}];
for(let i=0;i<4;i++)profiles.push({name:"random"+i,d:[0,1,2].map(()=>.08+.18*rand()),l:.4+1.8*rand(),k:.5+rand()});
let rows=[],maxFineFreq=0,maxPair=0;
for(let {name,d,l,k} of profiles){let g=l*Math.sqrt(d[0]*d[1]/((1-d[0])*(1-d[1]))),freq=[];
 for(let sig of [-1,1]){let w=(Math.sqrt(g*g+4*k)+sig*g)/2,errors=[],fs=[];
 for(let a of [.02,.01,.005]){let T=6*2*Math.PI/w,u=[a,0,0],v=[0,sig*w*a,0],L=[0,0,l],x=run(d,u,v,L,k,2,T,3600),y=run(d,u,v,L,k,2,T,7200);maxRef=Math.max(maxRef,diff(x.y,y.y));let f=Math.abs(y.frequency),er=Math.abs(f/w-1),fr=Math.abs(x.frequency-y.frequency);maxFreqRef=Math.max(maxFreqRef,fr);A(fr<1e-7,"frequency refinement");errors.push(er);fs.push(f)}
 A(errors[2]<2e-4,"linear limit");A(errors[2]<.6*errors[1]+1e-8,"amplitude convergence");maxFineFreq=Math.max(maxFineFreq,errors[2]);freq.push({sig,target:w,measured:fs,errors})}
 let pair=freq[0].measured[2]*freq[1].measured[2]/k-1;maxPair=Math.max(maxPair,Math.abs(pair));A(Math.abs(pair)<4e-4,"pair product");rows.push({name,d,l,k,g,logSplit:Math.asinh(g/(2*Math.sqrt(k))),freq,pair})
}
let nonlinear=[];
for(let p of [3,4])for(let i=0;i<3;i++){let d=[0,1,2].map(()=>.08+.18*rand()),u=[.3,.1,-.2],v=[.1,.3,.2],L=[.3,.2,1.1],k=.5+rand(),T=20,x=run(d,u,v,L,k,p,T,3200),y=run(d,u,v,L,k,p,T,6400),e=diff(x.y,y.y);maxRef=Math.max(maxRef,e);A(e<1e-6,"nonlinear refinement");nonlinear.push({p,d,k,shapeE:y.shapeErr,energy:y.err,ref:e})}
return {runs,maxE,maxShapeE,maxJ,maxOrth,maxCircle,maxReverse,maxRef,maxFreqRef,maxFineFreq,maxPair,rows,nonlinear}
}
console.log(JSON.stringify(certificate(),null,2));
```

Manager handoff: M46 independently accepted with full orientation/reversal replay; at nonzero spin the isotropic fixed locked inertia model has separate exact internal energy and an ordinary continuously tunable gyroscopic logarithmic frequency pair in the linear limit. Do not interpret geometric feedback as energy extracted from conserved rigid spin in this model. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped invariant and linear spectrum, numerical receipt for finite trajectories only. P1/G1 OPEN. RESUME HERE: M46 audit paid. Manager can use the invariant to decide whether to retire isotropic fixed-inertia spin pumping; if further physical exploration justified, change locked inertia dynamically or anisotropically and require an independently measured energy transfer channel, not additional gyroscopic sweeps. X50 correction is a separate result. No substantial fundamental physical discovery or decisive broad falsification; no user notification warranted. Prior evidence and schedules preserved.


## C54 — 2026-12-03 — independent M47 audit and conserved internal circulation rounds centrifugal threshold

Physical hypothesis: a torque-free variable-inertia carrier might select a universal spin clamp and critical frequency independently of its material and internal state. Test the extra conserved shape circulation, which is absent from M47's prepared straight-line motion. No arithmetic frequencies or logarithmic inputs. This is an independent extension of M47 and not a claim of novelty for central-force mechanics.

Preflight: root AGENTS 8db0201d; state 4b9a3263; log 27f612a6; protocol ca67d897; continuity 61459cfd; M47 BOARD 71263b0d; C53 CERTIFICATION 5ff51a3d; OBLIGATIONS 232175b9; PSI 63cdcb79 and LOG_TIME 0e476ebd. Prior board separatrix lane and PSI5/PSI21 overlap means no new log-dwell calculation. Full auxiliary archives and old transcripts not exhausted. Attempted lane PROTOCOL.md returned 404, root protocol retrieved. Unrelated Cathedral summary f6d068d0 reports FAIL, run 47160778263, 17:48:58 UTC; no claim of CI success, and no changes to unrelated gates or workflows under explicit RH discovery directive. Single append-only certification commit.

M47 audit ACCEPT: Lagrange theta equation d(I omega)/dt=0; radial kinetic metric m and I'=2m q dot qdot imply Erot'=-m omega² q dot qdot and Eshape' opposite. Fixed-J Hessian at origin diag(kx,ky)-mJ²/I0² Id; at x=r it has radial eigenvalue 2 lambda r²+4m²r² omega²/I and tangent ky-kx. Positive quartic radial equilibrium is unique by monotonicity; isotropic tangent is neutral, not attraction. Harmonic finite-a turning factor (b²-a²)[kx-mJ²/(I(a)I(b))]=0 follows by energy equality. Independent reduced velocity-Verlet replay below checks three turning preparations at two steps; J is held by exact analytical reduction, not independently measured in the integrator. Work ledger signs analytically accepted, no claim of independent full omega-ODE replay.

Extension: isotropic V=k r²/2+c r^p/p, p>2, c>=0. In addition to spatial J=I omega, shape-plane rotational invariance implies H=m(x vy-y vx), because m qddot is parallel to q. H is a generalized shape angular momentum, not another physical-space angular momentum; its dimensions are mass length²/time. With q=(r cos psi,r sin psi), nu=psidot=H/(m r²). Reduced effective radial potential U_H=V+J²/(2I)+H²/(2m r²). For H nonzero, it diverges at zero and infinity, and the stationarity equation k/m+(c/m)r^(p-2)=J²/I²+H²/(m²r⁴) has exactly one positive root for every J: LHS nondecreasing, RHS strictly decreasing from infinity to zero. Its curvature divided by m is Omega_r²=4nu²+(p-2)c r^(p-2)/m+4m r² omega²/I, strictly positive. Consequently the radial circular branch exists below, at and above M47's zero-H threshold, and does not retain an onset bifurcation there. It is not an attraction statement and does not remove the origin equilibrium in the separate H=0 sector. The conserved finite-energy trajectory cannot reach r=0 at H nonzero. Harmonic exact circle balance omega²+nu²=k/m; a nonzero H eliminates exact M47 stationary spin plateau (|omega|<sqrt(k/m)), even without adding dissipation or changing the harmonic spring. The measured generalized circulation can be reversed by rail anisotropy, since Hdot=(kx-ky)xy in the quartic isotropic-added model, so this invariant is explicitly symmetry-dependent.

Independent dimensionless scaling: length l0=sqrt(I0/m), t0=sqrt(m/k), Jc=I0/t0, energy I0/t0²; j=J/Jc, h=H/Jc, a=c l0^(p-2)/k. Set z=(r/l0)^2. At j=1, h²=z²[1-(1+z)^(-2)+a z^((p-2)/2)]. As h->0 nonzero, define beta=min(1,(p-2)/2) for a>0 and beta=1 for a=0. Leading coefficient C=a for beta<1, C=2+a for p=4, C=2 otherwise (including a=0). The bracket is C z^beta(1+o(1)); hence z~(h²/C)^(1/(2+beta)) and |nu|t0~C^(1/(2+beta)) |h|^(beta/(2+beta)). For harmonic or smooth quartic/higher even power control exponent is 1/3, whereas radial cubic (C² but not analytic at origin) gives 1/5. These are critical scaling laws in a particular mechanically calibrated family, not RH's half threshold, and their validity is asymptotic. The small-h root calculation is static algebraic evaluation, not simulation of spontaneous circulation or mode selection. Distinguish radial normal frequency from nu (configuration-plane phase) and omega (physical carrier rotation).

Experiment: measure carrier angle, both slider coordinates and velocities with independent calibration of mass, baseline inertia and elastic forces. Prepare isolated initial q,v with H nonzero and J around Jc; circular motion at the predicted radius can be prepared but is not claimed to self-assemble. Compare spin and shape rates, radial perturbation period and critical scaling; reverse symmetry with deliberately anisotropic rails. Physical units and sign verified. Harmonic and power-law controls plus seeded random positive exponents/amplitudes; material parameters and initial states investigator-selected. No empirical validation, no global continuum or interval certification. Independent reduced symplectic integration (velocity Verlet) is distinct from manager full adaptive solver; relative energy residual is sampled, not a uniform bound. Finite step estimates checked by halving. The first independent exploratory script also passed; final script adds stable small-h arithmetic and material scaling controls, and was executed before writing. No initial failed assertions. No substantial fundamental discovery or decisive broad falsification.

Final executed tool-local JS certificate (run with Node or standard JS console):
```js
function cert(){
 const A=(b,m)=>{if(!b)throw Error(m)},abs=Math.abs;let seed=5403;const rand=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);
 function acc(q,J,a,p,dy=0){let z=q[0]**2+q[1]**2,c=J*J/(1+z)**2-1-a*z**((p-2)/2);return [c*q[0],(c-dy)*q[1]]}
 function inv(q,v,J,a,p,dy){let z=q[0]**2+q[1]**2;return [.5*(v[0]**2+v[1]**2+z+dy*q[1]**2)+a/p*z**(p/2)+.5*J*J/(1+z),q[0]*v[1]-q[1]*v[0]]}
 function radius(J,h,a,p){let lo=0,hi=1;const f=z=>(1-J+z)*(1+J+z)/(1+z)**2+a*z**((p-2)/2)-h*h/(z*z);while(f(hi)<0)hi*=2;for(let i=0;i<150;i++){let mid=(hi+lo)/2;if(f(mid)>0)hi=mid;else lo=mid}return Math.sqrt((hi+lo)/2)}
 let maxE=0,maxH=0,runs=0,maxCircle=0,maxFrequency=0,maxTurn=0,maxTurnRef=0,maxHess=0,rows=[];
 function run(J,a,p,q,v,T,dt,dy=0,turn=false){runs++;q=q.slice();v=v.slice();const [E,h]=inv(q,v,J,a,p,dy),n=Math.ceil(T/dt);dt=T/n;let f=acc(q,J,a,p,dy),maxr=0,tt=null,prevv=v[0],prevq=q[0],cross=[],pv=(q[0]*v[0]+q[1]*v[1])/Math.hypot(...q);
 for(let i=1;i<=n;i++){for(let k=0;k<2;k++){v[k]+=.5*dt*f[k];q[k]+=dt*v[k]}f=acc(q,J,a,p,dy);for(let k=0;k<2;k++)v[k]+=.5*dt*f[k];
 let r=Math.hypot(...q),nv=(q[0]*v[0]+q[1]*v[1])/r,[e,l]=inv(q,v,J,a,p,dy);maxE=Math.max(maxE,abs(e/E-1));if(!dy)maxH=Math.max(maxH,abs(l-h));maxr=Math.max(maxr,r);
 if(pv>0&&nv<=0)cross.push((i-1+pv/(pv-nv))*dt);pv=nv;
 if(turn&&prevv>0&&v[0]<=0){let frac=prevv/(prevv-v[0]);tt=(i-1+frac)*dt;maxr=prevq+frac*(q[0]-prevq);break}prevv=v[0];prevq=q[0];
 }return {q,v,maxr,tt,cross,hEnd:q[0]*v[1]-q[1]*v[0]}}
 for(let J of [1.2,2,3]){let a0=.03,b=Math.sqrt(J*J/(1+a0*a0)-1),r1=run(J,0,4,[a0,0],[0,0],30,.002,0,true),r2=run(J,0,4,[a0,0],[0,0],30,.001,0,true);A(r1.tt&&r2.tt,"turn");maxTurn=Math.max(maxTurn,abs(r2.maxr/b-1));maxTurnRef=Math.max(maxTurnRef,abs(r1.tt-r2.tt));A(abs(r2.maxr/b-1)<1e-5,"turn radius")}
 let profiles=[{name:"harmonic",a:0,p:4},{name:"quartic",a:.4,p:4},{name:"power3",a:.3,p:3},{name:"power6",a:.2,p:6}];for(let i=0;i<3;i++)profiles.push({name:"random"+i,a:.1+.8*rand(),p:3+3*rand()});
 for(let {name,a,p} of profiles)for(let J of [.7,1,2])for(let h of [.03,.2]){
 let r=radius(J,h,a,p),w=J/(1+r*r),nu=h/r**2,wr=Math.sqrt(4*nu**2+(p-2)*a*r**(p-2)+4*r*r*w*w/(1+r*r));A(abs(w*w+nu*nu-1-a*r**(p-2))<1e-12,"circle balance");
 let force=x=>acc([x,0],J,a,p)[0]+h*h/x**3;let eps=1e-5*r,der=(force(r+eps)-force(r-eps))/(2*eps);maxHess=Math.max(maxHess,abs(der/wr**2+1));
 let c=run(J,a,p,[r,0],[0,h/r],10,.001),err=abs(c.maxr/r-1)+abs(Math.hypot(...c.q)/r-1);maxCircle=Math.max(maxCircle,err);A(err<3e-5,"circle");
 let rr=r*(1+1e-3),T=8*2*Math.PI/wr,s1=run(J,a,p,[rr,0],[0,h/rr],T,.004),s2=run(J,a,p,[rr,0],[0,h/rr],T,.002);A(s1.cross.length>=5&&s2.cross.length>=5,"radial cycles");const freq=s=>2*Math.PI*(s.cross.length-1)/(s.cross.at(-1)-s.cross[0]);let f1=freq(s1),f2=freq(s2);maxFrequency=Math.max(maxFrequency,abs(f2/wr-1));A(abs(f2/wr-1)<5e-5&&abs(f1/f2-1)<5e-5,"radial frequency");rows.push({name,J,h,r,w,nu,wr,f2});
 }
 let scaling=[];for(let {name,a,p} of profiles.slice(0,4)){let beta=a>0&&p<4?(p-2)/2:1,C=beta<1?a:2+(p===4?a:0);let vals=[];for(let h of [1e-3,1e-5,1e-7,1e-9,1e-11]){let z=radius(1,h,a,p)**2;vals.push({h,z,ratio:z/(h*h/C)**(1/(2+beta)),nu:h/z})}let v=vals.at(-1),u=vals.at(-2),slope=Math.log(v.nu/u.nu)/Math.log(v.h/u.h),target=beta/(2+beta);A(abs(v.ratio-1)<.001&&abs(slope-target)<.001,"critical scaling");scaling.push({name,target,slope,vals})}
 let h=.2,J=2,r=radius(J,h,0,4),anis=run(J,0,4,[r,0],[0,h/r],20,.001,.3),iso=run(J,0,4,[r,0],[0,h/r],20,.001);A(abs(anis.hEnd-h)>1e-3&&abs(iso.hEnd-h)<1e-10,"anisotropic control");
 A(maxE<2e-5&&maxH<1e-10&&maxHess<1e-7,"invariants/Hessian");
 return {runs,maxE,maxH,maxHess,maxCircle,maxFrequency,maxTurn,maxTurnRef,scaling,anisH:anis.hEnd,isoH:iso.hEnd,rows}
}
console.log(JSON.stringify(cert(),null,2));
```

Exact numerical receipt:
```json
{
  "runs": 134,
  "maxE": 8.641290742961161e-7,
  "maxH": 5.856426454897701e-15,
  "maxHess": 2.5139801351770075e-10,
  "maxCircle": 1.4257999536582133e-7,
  "maxFrequency": 6.089394415376148e-7,
  "maxTurn": 2.4063391279582902e-8,
  "maxTurnRef": 2.717424063547469e-7,
  "scaling": [
    {
      "name": "harmonic",
      "target": 0.3333333333333333,
      "slope": 0.33333325115828566,
      "vals": [
        {
          "h": 0.001,
          "z": 0.0079685447869659,
          "ratio": 1.0039737314128392,
          "nu": 0.1254934278132808
        },
        {
          "h": 0.00001,
          "z": 0.00036847101447035264,
          "ratio": 1.0001842128829215,
          "nu": 0.027139176779954303
        },
        {
          "h": 1e-7,
          "z": 0.00001709990566807054,
          "ratio": 1.0000085499040994,
          "nu": 0.005847985476710729
        },
        {
          "h": 1e-9,
          "z": 7.937008409644041e-7,
          "ratio": 1.000000396850315,
          "nu": 0.0012599205498950053
        },
        {
          "h": 1e-11,
          "z": 3.6840315665008276e-8,
          "ratio": 1.0000000184201567,
          "nu": 0.0002714417566594907
        }
      ]
    },
    {
      "name": "quartic",
      "target": 0.3333333333333333,
      "slope": 0.3333332688919431,
      "vals": [
        {
          "h": 0.001,
          "z": 0.007492237388310845,
          "ratio": 1.0031101155145714,
          "nu": 0.1334714783010171
        },
        {
          "h": 0.00001,
          "z": 0.0003467307138374541,
          "ratio": 1.0001444460888977,
          "nu": 0.028840825461709626
        },
        {
          "h": 1e-7,
          "z": 0.000016091597633300045,
          "ratio": 1.0000067047784011,
          "nu": 0.006214423345576291
        },
        {
          "h": 1e-9,
          "z": 7.469010235348429e-7,
          "ratio": 1.0000003112086429,
          "nu": 0.001338865483497828
        },
        {
          "h": 1e-11,
          "z": 3.4668064218312826e-8,
          "ratio": 1.0000000144450254,
          "nu": 0.0002884499098948151
        }
      ]
    },
    {
      "name": "power3",
      "target": 0.2,
      "slope": 0.2001554565327825,
      "vals": [
        {
          "h": 0.001,
          "z": 0.005493721689192499,
          "ratio": 0.8525407687696196,
          "nu": 0.18202596647137145
        },
        {
          "h": 0.00001,
          "z": 0.00015675742560924966,
          "ratio": 0.9684487087415228,
          "nu": 0.06379283125589898
        },
        {
          "h": 1e-7,
          "z": 0.0000040442497998691304,
          "ratio": 0.9946870745922524,
          "nu": 0.02472646472115445
        },
        {
          "h": 1e-9,
          "z": 1.0204269985645033e-7,
          "ratio": 0.999149424553361,
          "nu": 0.009799819109125502
        },
        {
          "h": 1e-11,
          "z": 2.5650323912944796e-9,
          "ratio": 0.9998649755154243,
          "nu": 0.0038985862455145678
        }
      ]
    },
    {
      "name": "power6",
      "target": 0.3333333333333333,
      "slope": 0.33333325663663366,
      "vals": [
        {
          "h": 0.001,
          "z": 0.007966396118920388,
          "ratio": 1.0037030162028615,
          "nu": 0.12552727545457792
        },
        {
          "h": 0.00001,
          "z": 0.000368466485605501,
          "ratio": 1.000171919652385,
          "nu": 0.027139510350763653
        },
        {
          "h": 1e-7,
          "z": 0.000017099895920861408,
          "ratio": 1.0000079798838513,
          "nu": 0.005847988810154261
        },
        {
          "h": 1e-9,
          "z": 7.937008199656714e-7,
          "ratio": 1.0000003703935696,
          "nu": 0.00125992058322839
        },
        {
          "h": 1e-11,
          "z": 3.684031561976799e-8,
          "ratio": 1.0000000171921464,
          "nu": 0.000271441756992824
        }
      ]
    }
  ],
  "anisH": -0.12891613377456124,
  "isoH": 0.19999999999999837,
  "rows": [
    {
      "name": "harmonic",
      "J": 0.7,
      "h": 0.03,
      "r": 0.20136124447719816,
      "w": 0.6727235163306475,
      "nu": 0.7398939590074574,
      "wr": 1.5034328548794182,
      "f2": 1.50343313958768
    },
    {
      "name": "harmonic",
      "J": 0.7,
      "h": 0.2,
      "r": 0.492045034243237,
      "w": 0.5635579370485948,
      "nu": 0.826076540999399,
      "wr": 1.7254653712733439,
      "f2": 1.7254658936885519
    },
    {
      "name": "harmonic",
      "J": 1,
      "h": 0.03,
      "r": 0.2821402534259884,
      "w": 0.9262663094088396,
      "nu": 0.37686963801045037,
      "wr": 0.9061831275927461,
      "f2": 0.9061836281701862
    },
    {
      "name": "harmonic",
      "J": 1,
      "h": 0.2,
      "r": 0.5565128511940699,
      "w": 0.7635298130668534,
      "nu": 0.6457725795960182,
      "wr": 1.4898041322196858,
      "f2": 1.4898048078800508
    },
    {
      "name": "harmonic",
      "J": 2,
      "h": 0.03,
      "r": 1.000449393908447,
      "w": 0.9995507070689854,
      "nu": 0.029973054530548066,
      "wr": 1.4151659077940835,
      "f2": 1.4151661166050784
    },
    {
      "name": "harmonic",
      "J": 2,
      "h": 0.2,
      "r": 1.0189102819771327,
      "w": 0.9812684860347074,
      "nu": 0.19264516167075962,
      "wr": 1.452686136347892,
      "f2": 1.4526864384995215
    },
    {
      "name": "quartic",
      "J": 0.7,
      "h": 0.03,
      "r": 0.1999602640033487,
      "w": 0.6730872088977508,
      "nu": 0.7502981088143239,
      "wr": 1.5340955350083993,
      "f2": 1.5340958904701283
    },
    {
      "name": "quartic",
      "J": 0.7,
      "h": 0.2,
      "r": 0.47793133024831974,
      "w": 0.569838440083763,
      "nu": 0.8755863719679944,
      "wr": 1.8683837744694989,
      "f2": 1.8683846279431626
    },
    {
      "name": "quartic",
      "J": 1,
      "h": 0.03,
      "r": 0.2725142873517002,
      "w": 0.9308698473875431,
      "nu": 0.40396403546481,
      "wr": 0.975586628448086,
      "f2": 0.975587201617624
    },
    {
      "name": "quartic",
      "J": 1,
      "h": 0.2,
      "r": 0.530776785400416,
      "w": 0.7801991717274649,
      "nu": 0.709914678538046,
      "wr": 1.6662758192817744,
      "f2": 1.66627681807518
    },
    {
      "name": "quartic",
      "J": 2,
      "h": 0.03,
      "r": 0.8683790652395496,
      "w": 1.1401974200074634,
      "nu": 0.039783461222599285,
      "wr": 1.6867630578770985,
      "f2": 1.6867634649780625
    },
    {
      "name": "quartic",
      "J": 2,
      "h": 0.2,
      "r": 0.8878121364573678,
      "w": 1.1184366289257068,
      "nu": 0.2537393602374278,
      "wr": 1.7588630061168644,
      "f2": 1.7588636661972068
    },
    {
      "name": "power3",
      "J": 0.7,
      "h": 0.03,
      "r": 0.1964191823262766,
      "w": 0.6739968671131487,
      "nu": 0.7775949960098402,
      "wr": 1.5953186532149501,
      "f2": 1.5953190406818167
    },
    {
      "name": "power3",
      "J": 0.7,
      "h": 0.2,
      "r": 0.4709620661605731,
      "w": 0.5729227221962022,
      "nu": 0.9016918399539087,
      "wr": 1.9057374016886344,
      "f2": 1.905738149238236
    },
    {
      "name": "power3",
      "J": 1,
      "h": 0.03,
      "r": 0.2591250711822485,
      "w": 0.9370790735839972,
      "nu": 0.44678891123844144,
      "wr": 1.0474858636760602,
      "f2": 1.047486427193934
    },
    {
      "name": "power3",
      "J": 1,
      "h": 0.2,
      "r": 0.5219488243927038,
      "w": 0.785897493681396,
      "nu": 0.7341319886390396,
      "wr": 1.6856252399063958,
      "f2": 1.6856261242475994
    },
    {
      "name": "power3",
      "J": 2,
      "h": 0.03,
      "r": 0.8828182348186293,
      "w": 1.1239945642731615,
      "nu": 0.03849272567608768,
      "wr": 1.576134292574608,
      "f2": 1.576134586427736
    },
    {
      "name": "power3",
      "J": 2,
      "h": 0.2,
      "r": 0.9039935926394378,
      "w": 1.1005916466547936,
      "nu": 0.24473680782734963,
      "wr": 1.6400282691249881,
      "f2": 1.640028756229682
    },
    {
      "name": "power6",
      "J": 0.7,
      "h": 0.03,
      "r": 0.20133198027164484,
      "w": 0.6727311352110975,
      "nu": 0.7401090662397614,
      "wr": 1.5042872471650812,
      "f2": 1.5042875365850323
    },
    {
      "name": "power6",
      "J": 0.7,
      "h": 0.2,
      "r": 0.49015398557489276,
      "w": 0.5644019152155748,
      "nu": 0.8324629600969145,
      "wr": 1.750708888772039,
      "f2": 1.7507095474183794
    },
    {
      "name": "power6",
      "J": 1,
      "h": 0.03,
      "r": 0.2817085663947097,
      "w": 0.9264751915642078,
      "nu": 0.3780255445506992,
      "wr": 0.9105457404199608,
      "f2": 0.910546254325422
    },
    {
      "name": "power6",
      "J": 1,
      "h": 0.2,
      "r": 0.5519331454929532,
      "w": 0.7665007311862366,
      "nu": 0.6565337314161699,
      "wr": 1.5320348943829858,
      "f2": 1.5320357480349347
    },
    {
      "name": "power6",
      "J": 2,
      "h": 0.03,
      "r": 0.9305872882639921,
      "w": 1.0718155536428489,
      "nu": 0.03464232430901231,
      "wr": 1.6544879677175046,
      "f2": 1.6544885187391787
    },
    {
      "name": "power6",
      "J": 2,
      "h": 0.2,
      "r": 0.9472077423443067,
      "w": 1.0541837217983892,
      "nu": 0.22291511493179839,
      "wr": 1.7160769224527823,
      "f2": 1.7160777124285251
    },
    {
      "name": "random0",
      "J": 0.7,
      "h": 0.03,
      "r": 0.20018473698820335,
      "w": 0.6730290804662588,
      "nu": 0.7486163899131627,
      "wr": 1.5293844660665925,
      "f2": 1.5293848126127068
    },
    {
      "name": "random0",
      "J": 0.7,
      "h": 0.2,
      "r": 0.4795136195126446,
      "w": 0.5691365487623016,
      "nu": 0.8698174217162141,
      "wr": 1.8530562863333868,
      "f2": 1.853057113313133
    },
    {
      "name": "random0",
      "J": 1,
      "h": 0.03,
      "r": 0.27381551201832255,
      "w": 0.9302542485344273,
      "nu": 0.40013372670890757,
      "wr": 0.9665213344578193,
      "f2": 0.9665219004874567
    },
    {
      "name": "random0",
      "J": 1,
      "h": 0.2,
      "r": 0.5334065881075187,
      "w": 0.7784993499981036,
      "nu": 0.702931887551064,
      "wr": 1.6489651354180652,
      "f2": 1.648966110575337
    },
    {
      "name": "random0",
      "J": 2,
      "h": 0.03,
      "r": 0.8774768587715857,
      "w": 1.1299654396804653,
      "nu": 0.03896277772915595,
      "wr": 1.6731022595535874,
      "f2": 1.6731026630658403
    },
    {
      "name": "random0",
      "J": 2,
      "h": 0.2,
      "r": 0.8966610625602083,
      "w": 1.1086467980055545,
      "nu": 0.24875589059979913,
      "wr": 1.7424188307553943,
      "f2": 1.7424194755446825
    },
    {
      "name": "random1",
      "J": 0.7,
      "h": 0.03,
      "r": 0.2011172678787308,
      "w": 0.6727870065804893,
      "nu": 0.7416901877080468,
      "wr": 1.5096521868123396,
      "f2": 1.5096524951105519
    },
    {
      "name": "random1",
      "J": 0.7,
      "h": 0.2,
      "r": 0.4858214772427087,
      "w": 0.5663327290650116,
      "nu": 0.8473768112471731,
      "wr": 1.798216640733354,
      "f2": 1.7982174310359982
    },
    {
      "name": "random1",
      "J": 1,
      "h": 0.03,
      "r": 0.2796390020044279,
      "w": 0.9274734570892887,
      "nu": 0.3836416654649255,
      "wr": 0.9276059262872465,
      "f2": 0.9276064675442879
    },
    {
      "name": "random1",
      "J": 1,
      "h": 0.2,
      "r": 0.5435090534252572,
      "w": 0.771961082066971,
      "nu": 0.6770432775809632,
      "wr": 1.593788626124729,
      "f2": 1.593789596645485
    },
    {
      "name": "random1",
      "J": 2,
      "h": 0.03,
      "r": 0.8925031941589425,
      "w": 1.1132374245356396,
      "nu": 0.037661854097282475,
      "wr": 1.710613490158262,
      "f2": 1.7106139803469105
    },
    {
      "name": "random1",
      "J": 2,
      "h": 0.2,
      "r": 0.910021461829038,
      "w": 1.0940086794696695,
      "nu": 0.2415053333688189,
      "wr": 1.7798870384218461,
      "f2": 1.779887793196741
    },
    {
      "name": "random2",
      "J": 0.7,
      "h": 0.03,
      "r": 0.20082513091384133,
      "w": 0.6728629441162653,
      "nu": 0.7438496058663081,
      "wr": 1.516134328524602,
      "f2": 1.5161346518033414
    },
    {
      "name": "random2",
      "J": 0.7,
      "h": 0.2,
      "r": 0.4833314070219203,
      "w": 0.5674406223523503,
      "nu": 0.8561304864611532,
      "wr": 1.8203588263419834,
      "f2": 1.8203596315499746
    },
    {
      "name": "random2",
      "J": 1,
      "h": 0.03,
      "r": 0.27757543986434274,
      "w": 0.92846361918224,
      "nu": 0.38936703614382506,
      "wr": 0.9420051951879547,
      "f2": 0.9420057475016779
    },
    {
      "name": "random2",
      "J": 1,
      "h": 0.2,
      "r": 0.5394354641338569,
      "w": 0.7745989665105941,
      "nu": 0.6873073778936344,
      "wr": 1.6162628541208934,
      "f2": 1.6162638223224397
    },
    {
      "name": "random2",
      "J": 2,
      "h": 0.03,
      "r": 0.887628510986091,
      "w": 1.118640572973714,
      "nu": 0.038076653133943886,
      "wr": 1.6871138381410409,
      "f2": 1.687114279645569
    },
    {
      "name": "random2",
      "J": 2,
      "h": 0.2,
      "r": 0.9059093585370896,
      "w": 1.0984956418147902,
      "nu": 0.24370279119363053,
      "wr": 1.7553753091533641,
      "f2": 1.7553759982178216
    }
  ]
}
```

Manager handoff: M47 accepted in scope, with independent turning replay and exact second circulation invariant. Critical threshold and frequency clamp depend on the zero-circulation preparation: generic isotropic nonzero shape circulation rounds the bifurcation even before changing constitutive law. At calibrated critical spin, internal phase exponent changes from 1/3 to 1/5 under a nonanalytic cubic control; no arithmetic-specific selection. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mechanical invariant/branch and asymptotics; numerical receipt selected finite trajectories only. P1/G1 OPEN. RESUME HERE: M47 audit paid; retire centrifugal family as sufficient arithmetic generator and follow manager distinct propagation-length/action assignment, not repeated sweeps. Prior evidence and schedules preserved. Independent audit and laboratory validation pending. No user notification warranted.


## C55 — 2026-12-03 — independent M48 physical-time replay and equality threshold

Preflight: AGENTS 8db0201d, state 4b9a3263, queue 27f612a6, protocol ca67d897, continuity 61459cfd, latest unrelated Cathedral CI PASS run 47174990269 at 18:58:27 UTC, certification 575273b7568f314d74f94a157e231f56c84c97e8, board 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81. C54 retired centrifugal selector; M48 uses autonomous reciprocal variable-length single oscillator, distinct from previous fixed-inertia gyroscope and optical models. Audit limited to M48 and recent certification/board records; not all historical files searched. This lane is independent RH physics, not Cathedral gate work. No changes to protected workflows or other lanes. Hypothesis: matching frozen frequency may fail to match actual phase recurrence even with identical conservation and limiting speed; determine missing marginal case, not another parameter sweep.

### Independent exact audit and marginal theorem

For I>0, mu>0, H=P^2/(2I)+T+V with T=p²/(2mu R^a), V=mu w² R^b q²/2, a=nu+d>0, b=-nu+d<0, Rdot>0: canonical Hamilton equations give I Rddot=(aT-bV)/R, Edot=(-aT+bV)Rdot/R. H conserved, v nondecreasing, E>0 for nonzero initial oscillator, v<=vf=sqrt(v0²+2E0/I); no finite-time singularity since R>=1 and oscillator coefficients bounded on finite times. In z=log R, - (nu+|d|)E<=E_z<=-(nu-|d|)E, so E->0 and v->vf with error O(exp(-(nu-|d|)z)). Frozen Omega=w R^-nu, action A=E/Omega obeys d(log A)/dz=d(V-T)/E. At d=0 exact invariant and actual phase integral, not adiabatic. Distinguish physical frequency units from dimensionless log coordinate. For nu=1 and normalized x=sqrt(mu w)R^(d/2)q, y=p/(sqrt(mu w)R^(d/2)), U=(x,y), U'=B(z)U with B=[[d/2,w/v],[-w/v,-d/2]]. A=||U||²/2. For strict subcritical |d|<2w/vf, elimination yields q''+(d+v'/v)q'+(w/v)^2 q=0, primes z, and Q=R^(d/2)sqrt(v)q satisfies Q''+K Q=0 with K=(w/v)^2-(d+v'/v)^2/4-(v'/v)'/2. v'=O(exp(-(1-|d|)z)), v'' same by differentiated energy equations, so K->k²-d²/4. Sturm comparison with positive constant brackets gives late successive zero spacing pi/sqrt(k²-d²/4). If K eventually negative, two late zeros contradict integrating Q Q'' between zeros. Thus M48 strict cases accepted.

**New marginal case:** at |d|=2k, k=w/vf>0, possible only if 2k<1, limiting B0²=0 and B0!=0. Let U=(Id+z B0)C(z). Then C'=D(z)C with D=(Id-z B0)(B(z)-B0)(Id+z B0)=O((1+z)^2 exp(-(1-|d|)z)). D integrable on [0,infty). Fundamental matrix of C converges to an invertible matrix: norm bounded by Gronwall, integral tail Cauchy; inverse likewise bounded and Cauchy by inverse evolution. For any nonzero U0, C->Cinf!=0 with C-Cinf=O((1+z)^2 exp(-(1-|d|)z)). Therefore U=Cinf+z B0 Cinf+O((1+z)^3 exp(-(1-|d|)z)). For generic initial states in the *linear equation with its actual fixed v(z)* B0 Cinf!=0 and action A~||B0 Cinf||² z²/2; for exceptional states with B0 Cinf=0 action converges to ||Cinf||²/2. No assertion about codimension of exceptional preparations in the full nonlinear initial-condition map (v itself depends on oscillator). Kernel and image of B0 coincide, and their nonzero vectors have both components nonzero (k>0). Thus x eventually has a fixed sign in either case, and q has at most finitely many late zeros. This closes equality for every nonzero solution, even the exceptional branch. No unstable energy: E=w exp(-z)A->0, even if A grows like z². Algebraic amplification in log length is not prime selection or a universal 1/2 threshold. No claim of novelty in general asymptotic ODE theory.

Physical discriminator: measure normalized quadratures against log length with independently calibrated material exponents, total energy, final speed, and stiffness/mass. At equality a generic experiment should display linear quadrature drift and quadratic action amplification, not indefinitely recurring zero crossings. Compare matched d=0, strict sub/supercritical, and alternate nu controls. Finite apparatus cannot realize asymptotic lengths literally; use finite interval slope measurements and distinguish coordinate amplification from energy creation. Single-mode Hamiltonian and constitutive laws chosen by investigators, no moving-boundary wave PDE, no finite propagation or laboratory identification. No RH inputs or test of arithmetic-specific frequencies.

### Independent executed certificate

Physical-time canonical RK4, adaptive physical step based on instantaneous length/speed and frequency (not z evolution), integrates actual R,v,q,p and independent phase, action and work ledgers. Two resolutions for each of 24 preparations, including 4 equality preparations, matched dispersion, alternative powers and seeded random controls. Initial comparison of late-window averaged phase slope failed refinement because sample endpoints differed; corrected comparison to integrated phase at the identical final length, not by relaxing tolerance. Late slopes are diagnostics, not claimed refinement bounds. All final assertions executed successfully in JavaScript sandbox. The equality length exp(28) is an intentionally mathematical range, not realistic experimental apparatus. Independent replay uses same model, not independently validated material realization. No interval error certification or independent CI execution of this code. Reproduce with Node.js:

```javascript
function certificate(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 function run(nu,d,w,I,v0,phase,h,Z){
  const a=nu+d,b=-nu+d, vf=Math.sqrt(v0*v0+w/I), k=w/vf;
  const Rmax=Math.exp(Z), y0=[1,v0,Math.cos(phase)/Math.sqrt(w),Math.sin(phase)*Math.sqrt(w),0,0,0];
  const E0=w/2,H0=I*v0*v0/2+E0;
  function parts(y){const [R,v,q,p]=y; return [p*p/(2*R**a),w*w*R**b*q*q/2]}
  function rhs(y){const [R,v,q,p]=y,[T,V]=parts(y);return [v,(a*T-b*V)/(I*R),p/R**a,-w*w*R**b*q,w/R**nu,d*(V-T)/(T+V)*v/R,(a*T-b*V)*v/R]}
  const add=(y,k,h)=>y.map((v,i)=>v+h*k[i]);
  function step(y,dt){let k1=rhs(y),k2=rhs(add(y,k1,dt/2)),k3=rhs(add(y,k2,dt/2)),k4=rhs(add(y,k3,dt));return y.map((v,i)=>v+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6)}
  let y=y0.slice(),t=0,n=0,err=0,lerr=0,werr=0,phaseerr=0,zeros=0,late=[],prev=y[2];
  function record(){const [R,v,q,p,c,l,W]=y,[T,V]=parts(y),E=T+V,A=E*R**nu/w,x=Math.sqrt(w)*R**(d/2)*q,Y=p/(Math.sqrt(w)*R**(d/2));
   err=Math.max(err,Math.abs((I*v*v/2+E)/H0-1));lerr=Math.max(lerr,Math.abs(Math.log(A/.5)-l));werr=Math.max(werr,Math.abs(W-(E0-E))/H0);
   if(d===0)phaseerr=Math.max(phaseerr,Math.hypot(x-Math.cos(phase-c),Y-Math.sin(phase-c)));
   if(q*prev<0)zeros++;prev=q;
   const z=Math.log(R); if(z>Z-4)late.push([z,x,Y,A,c]);return [z,x,Y,A,c];}
  record();
  while(y[0]<Rmax*(1-2e-15)){
   let dt=Math.min(h*y[0]/y[1]/Math.max(1,w*y[0]**(1-nu)/y[1]),(Rmax-y[0])/y[1]);
   let yn=step(y,dt);if(yn[0]>Rmax*(1+2e-15)){let lo=0,hi=dt;for(let j=0;j<45;j++){const m=(lo+hi)/2;if(step(y,m)[0]>Rmax)hi=m;else lo=m;}dt=(lo+hi)/2;yn=step(y,dt);}
   y=yn;t+=dt;n++;record();assert(n<2000000,"too many steps");
  }
  const last=late.at(-1), first=late[0], mid=late.reduce((best,r)=>Math.abs(r[0]-(Z-2))<Math.abs(best[0]-(Z-2))?r:best,late[0]);
  const slope=(r,s,i)=>(s[i]-r[i])/(s[0]-r[0]);
  let sx=slope(first,mid,1),sx2=slope(mid,last,1),sy=slope(first,mid,2),sy2=slope(mid,last,2);
  const crit=Math.abs(Math.abs(d)-2*k)<1e-14&&nu===1;
  const out={nu,d,w,I,v0,phase,Z,h,n,t,err,lerr,werr,phaseerr,zeros,speed:y[1]/vf,A:last[3],clockSlope:slope(first,last,4),clock:last[4],x:last[1],y:last[2],slopeDrift:Math.hypot(sx2-sx,sy2-sy),slope:Math.hypot(sx2,sy2),crit,disc:d*d/4-k*k};
  assert(err<3e-7&&lerr<2e-6&&werr<3e-7&&phaseerr<3e-6,JSON.stringify(out));
  if(crit)assert(out.slopeDrift<.001&&out.slope>.005,"critical asymptotic "+JSON.stringify(out));
  return out;
 }
 const args=[],k=.5/Math.sqrt(4.5);
 for(const phase of [.3,1.1])for(const d of [0,.35,.8,-.8,2*k,-2*k])args.push([1,d,.5,1,2,phase, d!==0&&Math.abs(Math.abs(d)-2*k)<1e-14?28:18]);
 for(const nu of [.75,1.25])for(const phase of [.3,1.1])args.push([nu,0,1,1,1,phase,12]);
 let seed=481203;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 for(let i=0;i<8;i++)args.push([.85+.3*rand(),-.7+1.4*rand(),.5+1.5*rand(),.5+1.5*rand(),.5+1.5*rand(),6.28*rand(),12]);
 let rows=[],ref=0;
 for(const [nu,d,w,I,v,ph,Z] of args){
  let a=run(nu,d,w,I,v,ph,.0125,Z),b=run(nu,d,w,I,v,ph,.00625,Z);rows.push(b);
  // Compare the integrated phase at identical final length, not averages over different sampled windows.
  for(const field of ["x","y","A","clock","t","speed"])ref=Math.max(ref,Math.abs(a[field]-b[field])/(1+Math.abs(b[field])));
 }
 assert(ref<3e-6,"refinement "+ref);
 const max=Object.fromEntries(["err","lerr","werr","phaseerr"].map(f=>[f,Math.max(...rows.map(r=>r[f]))]));
 return {runs:args.length*2,max,ref,rows};
}
console.log(JSON.stringify(certificate(),null,2));
```

Numerical receipt:
```json
{
  "runs": 48,
  "max": {
    "err": 3.476974264060573e-11,
    "lerr": 1.525304327287813e-10,
    "werr": 2.1415208704688526e-11,
    "phaseerr": 6.900877328428819e-10
  },
  "ref": 1.1093419780481572e-8,
  "rows": [
    {
      "nu": 1,
      "d": 0,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30952406.28853321,
      "err": 6.114886375030437e-12,
      "lerr": 2.035038804138119e-13,
      "werr": 6.156655432379112e-12,
      "phaseerr": 1.9055699946883843e-13,
      "zeros": 1,
      "speed": 0.9999999991569459,
      "A": 0.49999999999992256,
      "clockSlope": 0.2357022630695575,
      "clock": 4.256317214069709,
      "x": -0.6860688118265433,
      "y": 0.7275366557354757,
      "slopeDrift": 0.10906268057221935,
      "slope": 0.2335263970738181,
      "crit": false,
      "disc": -0.055555555555555566
    },
    {
      "nu": 1,
      "d": 0.35,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30952407.37734261,
      "err": 5.409450665183613e-12,
      "lerr": 1.9397372597040885e-11,
      "werr": 5.430692932388108e-12,
      "phaseerr": 0,
      "zeros": 1,
      "speed": 0.99999999930701,
      "A": 0.4111131307681703,
      "clockSlope": 0.23570226615175577,
      "clock": 4.262583778463996,
      "x": -0.49011749592690135,
      "y": -0.7628965209795401,
      "slopeDrift": 0.06013910097250343,
      "slope": 0.3546813072291749,
      "crit": false,
      "disc": -0.02493055555555557
    },
    {
      "nu": 1,
      "d": 0.8,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30959079.640088454,
      "err": 4.9320547645947954e-12,
      "lerr": 1.4226841926756606e-10,
      "werr": 4.940085377806251e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9998607279612256,
      "A": 82295.65022537734,
      "clockSlope": 0.23577460225199884,
      "clock": 4.29139947346923,
      "x": 385.7145601273109,
      "y": -125.76000380307619,
      "slopeDrift": 45.96256692815264,
      "slope": 96.55409441267625,
      "crit": false,
      "disc": 0.10444444444444446
    },
    {
      "nu": 1,
      "d": -0.8,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30952408.929327726,
      "err": 1.0023093466315913e-11,
      "lerr": 4.8612225356237104e-11,
      "werr": 1.0161760322091595e-11,
      "phaseerr": 0,
      "zeros": 1,
      "speed": 0.9999999355798221,
      "A": 38.07139973320926,
      "clockSlope": 0.23570229376232807,
      "clock": 4.2508154109670935,
      "x": -2.7016994546584066,
      "y": -8.297205524941333,
      "slopeDrift": 0.9882087705628704,
      "slope": 2.0783030991075844,
      "crit": false,
      "disc": 0.10444444444444446
    },
    {
      "nu": 1,
      "d": 0.47140452079103173,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 28,
      "h": 0.00625,
      "n": 4494,
      "t": 681772118367.0637,
      "err": 5.269562564080843e-12,
      "lerr": 5.863842744702197e-11,
      "werr": 5.281010197045867e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9999999999972209,
      "A": 70.43683935349999,
      "clockSlope": 0.2357022604115728,
      "clock": 6.623395124999796,
      "x": 8.9771813351819,
      "y": -7.764270344485802,
      "slopeDrift": 2.5273434927769804e-10,
      "slope": 0.40430366356578645,
      "crit": true,
      "disc": 0
    },
    {
      "nu": 1,
      "d": -0.47140452079103173,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 0.3,
      "Z": 28,
      "h": 0.00625,
      "n": 4494,
      "t": 681772118336.0271,
      "err": 7.9756201643022e-12,
      "lerr": 3.743094723063223e-11,
      "werr": 8.06184748588142e-12,
      "phaseerr": 0,
      "zeros": 1,
      "speed": 1.0000000000028637,
      "A": 14.526415198960704,
      "clockSlope": 0.23570226040022701,
      "clock": 6.609338376330459,
      "x": -3.4617471298010543,
      "y": -4.131481236461757,
      "slopeDrift": 2.5393264821821302e-11,
      "slope": 0.22324470221361423,
      "crit": true,
      "disc": 0
    },
    {
      "nu": 1,
      "d": 0,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30952406.28853321,
      "err": 6.114886375030437e-12,
      "lerr": 2.011724120620986e-13,
      "werr": 6.1567911263043446e-12,
      "phaseerr": 1.8730301982051878e-13,
      "zeros": 1,
      "speed": 0.9999999991569459,
      "A": 0.49999999999992245,
      "clockSlope": 0.2357022630695575,
      "clock": 4.256317214069709,
      "x": -0.9998915956179033,
      "y": 0.014724028406938641,
      "slopeDrift": 0.10906268057221963,
      "slope": 0.2335263970738186,
      "crit": false,
      "disc": -0.055555555555555566
    },
    {
      "nu": 1,
      "d": 0.35,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30952407.603801288,
      "err": 8.678613383494849e-12,
      "lerr": 1.3829604128545725e-11,
      "werr": 8.728166337827284e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9999999984974217,
      "A": 0.890496920112447,
      "clockSlope": 0.23570227149756232,
      "clock": 4.256923847137263,
      "x": 0.09432872342483141,
      "y": -1.3312009360580914,
      "slopeDrift": 0.08950222269701583,
      "slope": 0.33837795509297053,
      "crit": false,
      "disc": -0.02493055555555557
    },
    {
      "nu": 1,
      "d": 0.8,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30955897.354074042,
      "err": 1.2693179840539415e-11,
      "lerr": 1.240518798795165e-10,
      "werr": 1.2783058562288514e-11,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9999271056254542,
      "A": 43074.61519132303,
      "clockSlope": 0.2357401053471314,
      "clock": 4.26718679625529,
      "x": 279.059428186442,
      "y": -90.96738933761958,
      "slopeDrift": 33.25462382404465,
      "slope": 69.86078681287412,
      "crit": false,
      "disc": 0.10444444444444446
    },
    {
      "nu": 1,
      "d": -0.8,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 18,
      "h": 0.00625,
      "n": 2889,
      "t": 30955724.84806352,
      "err": 2.439159985101469e-12,
      "lerr": 1.525304327287813e-10,
      "werr": 2.460871013138583e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9999307179160476,
      "A": 40940.11790975833,
      "clockSlope": 0.23573823232390168,
      "clock": 4.274505958357896,
      "x": 88.68740574764054,
      "y": 272.05657478044895,
      "slopeDrift": 32.42110024792345,
      "slope": 68.10640691691977,
      "crit": false,
      "disc": 0.10444444444444446
    },
    {
      "nu": 1,
      "d": 0.47140452079103173,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 28,
      "h": 0.00625,
      "n": 4494,
      "t": 681772118365.4017,
      "err": 9.68403135459539e-12,
      "lerr": 5.0451198774226214e-11,
      "werr": 9.750866780677825e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 0.9999999999990897,
      "A": 74.84722153018443,
      "clockSlope": 0.23570226041167977,
      "clock": 6.61500775214746,
      "x": 9.294219655552313,
      "y": -7.9568790398443205,
      "slopeDrift": 2.6681247644587665e-10,
      "slope": 0.4457802052345298,
      "crit": true,
      "disc": 0
    },
    {
      "nu": 1,
      "d": -0.47140452079103173,
      "w": 0.5,
      "I": 1,
      "v0": 2,
      "phase": 1.1,
      "Z": 28,
      "h": 0.00625,
      "n": 4494,
      "t": 681772118338.2988,
      "err": 3.603561893328333e-12,
      "lerr": 4.4862336068263176e-11,
      "werr": 3.635252592775689e-12,
      "phaseerr": 0,
      "zeros": 0,
      "speed": 1.0000000000009173,
      "A": 11.49956443668418,
      "clockSlope": 0.23570226040037748,
      "clock": 6.617601985306907,
      "x": 3.180438610224833,
      "y": 3.5894204434643053,
      "slopeDrift": 2.254140853007436e-11,
      "slope": 0.13632727774100004,
      "crit": true,
      "disc": 0
    },
    {
      "nu": 0.75,
      "d": 0,
      "w": 1,
      "I": 1,
      "v0": 1,
      "phase": 0.3,
      "Z": 12,
      "h": 0.00625,
      "n": 8712,
      "t": 115097.96863046159,
      "err": 1.2407186389395974e-11,
      "lerr": 1.7690737763743577e-11,
      "werr": 3.365863143756087e-12,
      "phaseerr": 6.900877328428819e-10,
      "zeros": 17,
      "speed": 0.9999691470668258,
      "A": 0.49999999999115463,
      "clockSlope": 8.979325902111157,
      "clock": 54.4085004283333,
      "x": -0.7639231965153588,
      "y": 0.6453071747687807,
      "slopeDrift": 1.3372835531822072,
      "slope": 0.9839604586292902,
      "crit": false,
      "disc": -0.4999999999999999
    },
    {
      "nu": 0.75,
      "d": 0,
      "w": 1,
      "I": 1,
      "v0": 1,
      "phase": 1.1,
      "Z": 12,
      "h": 0.00625,
      "n": 8712,
      "t": 115097.96863046155,
      "err": 1.2406853322488587e-11,
      "lerr": 1.769606683426187e-11,
      "werr": 3.3651414987900807e-12,
      "phaseerr": 6.900801186865913e-10,
      "zeros": 17,
      "speed": 0.999969147066826,
      "A": 0.49999999999115197,
      "clockSlope": 8.979325902111155,
      "clock": 54.40850042833329,
      "x": -0.9951454487597283,
      "y": -0.09841511974845632,
      "slopeDrift": 1.3372835531822085,
      "slope": 0.9839604586292905,
      "crit": false,
      "disc": -0.4999999999999999
    },
    {
      "nu": 1.25,
      "d": 0,
      "w": 1,
      "I": 1,
      "v0": 1,
      "phase": 0.3,
      "Z": 12,
      "h": 0.00625,
      "n": 1926,
      "t": 115085.0404106182,
      "err": 2.1927792914766542e-11,
      "lerr": 1.9597101719362973e-11,
      "werr": 1.0597078770047119e-11,
      "phaseerr": 1.0697607156318858e-11,
      "zeros": 1,
      "speed": 0.9999999235201622,
      "A": 0.499999999990208,
      "clockSlope": 0.06048217349686118,
      "clock": 2.840151159904645,
      "x": -0.8245208291373226,
      "y": -0.5658316024217083,
      "slopeDrift": 0.030398678401563194,
      "slope": 0.045653456221882646,
      "crit": false,
      "disc": -0.4999999999999999
    },
    {
      "nu": 1.25,
      "d": 0,
      "w": 1,
      "I": 1,
      "v0": 1,
      "phase": 1.1,
      "Z": 12,
      "h": 0.00625,
      "n": 1926,
      "t": 115085.0404106182,
      "err": 2.1927348825556692e-11,
      "lerr": 1.9599211143109803e-11,
      "werr": 1.0596634680837269e-11,
      "phaseerr": 1.0700928674602394e-11,
      "zeros": 1,
      "speed": 0.9999999235201622,
      "A": 0.4999999999902051,
      "clockSlope": 0.06048217349686118,
      "clock": 2.840151159904645,
      "x": -0.16854644723580903,
      "y": -0.9856937126230424,
      "slopeDrift": 0.030398678401562344,
      "slope": 0.045653456221882466,
      "crit": false,
      "disc": -0.4999999999999999
    },
    {
      "nu": 1.0682375692296773,
      "d": -0.41653537102974947,
      "w": 1.2414627159014344,
      "I": 0.5812877943972126,
      "v0": 1.9200709795113653,
      "phase": 2.0986634397227317,
      "Z": 12,
      "h": 0.00625,
      "n": 1926,
      "t": 67450.74678859254,
      "err": 1.9336088286081576e-11,
      "lerr": 8.22231172037391e-12,
      "werr": 2.1415208704688526e-11,
      "phaseerr": 0,
      "zeros": 2,
      "speed": 0.9999990559465449,
      "A": 0.9499819223043412,
      "clockSlope": 0.2608373293019939,
      "clock": 4.349910170019219,
      "x": -0.37097847818522006,
      "y": -1.3275310969359855,
      "slopeDrift": 0.05215783317252629,
      "slope": 0.3194426115132149,
      "crit": false,
      "disc": -0.22133225778348461
    },
    {
      "nu": 1.0470307969488204,
      "d": -0.42881240709684787,
      "w": 1.6341845870483667,
      "I": 1.9538586417911574,
      "v0": 1.9098293855786324,
      "phase": 2.5627936125081034,
      "Z": 12,
      "h": 0.00625,
      "n": 1926,
      "t": 76861.58659204922,
      "err": 1.2278178473934531e-11,
      "lerr": 4.341688120135245e-11,
      "werr": 1.346641005683804e-11,
      "phaseerr": 0,
      "zeros": 2,
      "speed": 0.9999997251296149,
      "A": 0.42171181288627313,
      "clockSlope": 0.4829081530174145,
      "clock": 7.161299023082843,
      "x": -0.3656170905714406,
      "y": 0.8424652923738882,
      "slopeDrift": 0.3876347143425834,
      "slope": 0.570002442629844,
      "crit": false,
      "disc": -0.5496268959479338
    },
    {
      "nu": 0.9016098847147077,
      "d": -0.16718267654068764,
      "w": 1.2348138648085296,
      "I": 1.9024223770247772,
      "v0": 1.961219126591459,
      "phase": 4.6923808630649,
      "Z": 12,
      "h": 0.00625,
      "n": 2343,
      "t": 76762.44814546261,
      "err": 6.683098519033592e-12,
      "lerr": 1.1575247704787017e-11,
      "werr": 6.9080510416853126e-12,
      "phaseerr": 0,
      "zeros": 4,
      "speed": 0.9999984757702746,
      "A": 0.5275948170133612,
      "clockSlope": 1.5680363123102319,
      "clock": 13.416491476896725,
      "x": -0.7094012072356894,
      "y": -0.7429263497812338,
      "slopeDrift": 2.0376116392846093,
      "slope": 1.0163485180901795,
      "crit": false,
      "disc": -0.332191790675564
    },
    {
      "nu": 0.8508885337039828,
      "d": -0.4322079352568835,
      "w": 1.4825661049690098,
      "I": 1.19997550023254,
      "v0": 1.0736265280283988,
      "phase": 0.21213182567618788,
      "Z": 12,
      "h": 0.00625,
      "n": 5201,
      "t": 105322.41402927056,
      "err": 3.283517902019639e-11,
      "lerr": 3.152658863136981e-11,
      "werr": 1.9075364808757513e-11,
      "phaseerr": 0,
      "zeros": 10,
      "speed": 0.9999912840559327,
      "A": 0.45811001474242824,
      "clockSlope": 4.325513794524522,
      "clock": 32.47069037112382,
      "x": 0.6660272073629799,
      "y": -0.6874793004426578,
      "slopeDrift": 1.3150361405859647,
      "slope": 0.9280749577797054,
      "crit": false,
      "disc": -0.8736696631053485
    },
    {
      "nu": 0.8944095792714506,
      "d": -0.5797997182700783,
      "w": 1.8976160641759634,
      "I": 1.2333244547480717,
      "v0": 0.7421414933633059,
      "phase": 3.8657273339200766,
      "Z": 12,
      "h": 0.00625,
      "n": 5201,
      "t": 112601.15972442234,
      "err": 2.341360438862239e-11,
      "lerr": 3.357436550999182e-11,
      "werr": 1.187506920668775e-11,
      "phaseerr": 0,
      "zeros": 10,
      "speed": 0.9999930593683242,
      "A": 0.43204756566757935,
      "clockSlope": 3.80214551665485,
      "clock": 32.47247669685489,
      "x": -0.9219597823428117,
      "y": 0.1186814689728521,
      "slopeDrift": 0.7628940227797464,
      "slope": 0.7861618908459299,
      "crit": false,
      "disc": -1.639399883591874
    },
    {
      "nu": 0.861130582075566,
      "d": -0.21956795728765427,
      "w": 0.7961331384722143,
      "I": 0.8664174218429253,
      "v0": 1.3131950544193387,
      "phase": 1.4739549737703055,
      "Z": 12,
      "h": 0.00625,
      "n": 2663,
      "t": 100107.68421307915,
      "err": 1.0006884210156386e-11,
      "lerr": 1.3080193178582888e-11,
      "werr": 1.1367908991916045e-11,
      "phaseerr": 0,
      "zeros": 4,
      "speed": 0.9999946210367938,
      "A": 0.475780707367712,
      "clockSlope": 1.9892622134915492,
      "clock": 15.286791464499238,
      "x": 0.45017176239923706,
      "y": -0.8653940137727955,
      "slopeDrift": 1.6218529617816557,
      "slope": 0.7562294742411191,
      "crit": false,
      "disc": -0.22772859493673714
    },
    {
      "nu": 1.025090217543766,
      "d": 0.3041613343637437,
      "w": 0.9024038990028203,
      "I": 0.7040896286489442,
      "v0": 0.6432288431096822,
      "phase": 5.627629844704643,
      "Z": 12,
      "h": 0.00625,
      "n": 1935,
      "t": 124998.46803135326,
      "err": 3.476974264060573e-11,
      "lerr": 2.049743708099072e-11,
      "werr": 2.1124827344714216e-11,
      "phaseerr": 0,
      "zeros": 2,
      "speed": 0.999998573498097,
      "A": 0.4150119302186444,
      "clockSlope": 0.5394875338676751,
      "clock": 7.533288544160812,
      "x": 0.03189102078695492,
      "y": -0.9104981181916055,
      "slopeDrift": 0.522955946521514,
      "slope": 0.40672758696000516,
      "crit": false,
      "disc": -0.4571893469498745
    },
    {
      "nu": 0.9651161082088947,
      "d": -0.18276158901862793,
      "w": 1.9962863537948579,
      "I": 0.8971523450454697,
      "v0": 1.3612387697212398,
      "phase": 3.421646302258596,
      "Z": 12,
      "h": 0.00625,
      "n": 2420,
      "t": 80595.8610984939,
      "err": 2.275879484869847e-11,
      "lerr": 2.979957166443503e-11,
      "werr": 1.0169296376254005e-11,
      "phaseerr": 0,
      "zeros": 5,
      "speed": 0.9999973672858735,
      "A": 0.5167004852365056,
      "clockSlope": 1.4023534828445403,
      "clock": 15.085198135707387,
      "x": 0.6297606922419333,
      "y": 0.7979990231698109,
      "slopeDrift": 1.9745683639080067,
      "slope": 1.0109329455189013,
      "crit": false,
      "disc": -0.9688575567618549
    }
  ]
}
```

Manager handoff: M48 strict cases accepted and independently reproduced in physical time. Equality now closed within the model, with marginal log-quadrature drift or bounded exceptional branch; no infinite late zero sequence. For all d tested, conservative scale work matches oscillator loss; same frozen dispersion is insufficient. Continue with M48's distinct local strain/finite propagation proposal, not another single-mode parameter sweep. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact result; local numerical simulation only, independent review of extension pending. P1/G1 OPEN. No user notification warranted. Prior evidence and schedules preserved. RESUME HERE: audit the manager's local reciprocal lattice when available, including whether a frozen-mode truncation omits mixed kinetic terms or radiation.


## C56 — 2026-12-03 — Independent M49 audit; polarization-symmetry protection of local reciprocal strain

Physical hypothesis: a second physical polarization can remove the pressure modulation driving M49 mode mixing without externally fixing strain or encoding arithmetic. Compare equal-energy scalar, imbalanced two-polarization, balanced helical preparations; randomized longitudinal elastic constants and alternative constitutive powers. Preflight: root AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, CI ab26093b PASS 19:45 run 47184012368 (unrelated Cathedral checks). Board M49 and prior C55 read; X53 traveling scalar resonance and PZ48 phase-charge model checked, neither is this polarization audit. Older auxiliary archive not exhaustively searched; no literature novelty asserted.

### Independent scalar audit
With R_i=1+u_(i+1)-u_i, S_i=(R_i+R_(i-1))/2, m_i=S_i^a, H=sum(P_i²/2+K_i(R_i-1)²/2+p_i²/(2m_i)+R_i^b (Dq_i)²/2), differentiate H w.r.t. link R_i. Each adjacent mass contributes -a p²/(4 m S); link potential contributes b R^(b-1)(Dq)^2/2. Since dR_i/du_i=-1 and dR_(i-1)/du_i=1, Pdot_i=D_i-D_(i-1). Canonical transverse equation has same flux sign. All three claimed scalar invariants follow from Hamilton evolution and translation symmetry.

Initially p=P=u=0 and q_i=A cos(ki); Dq_i=-Aw sin(ki+k/2), w=2sin(k/2). D_i-D_(i-1)=b A² w² sin k sin(2ki)/2; r2_i=b A² w² sin² k cos(2ki+k), m2_i=a b A² w² sin² k cos k cos(2ki). Differentiation of qdot=p/m at rest gives q^(4)=p'''-3 p' m'', with p'=-w² q, p'''=w^4 q + difference(b r2 Dq). Use sin theta cos 2theta=(sin 3theta-sin theta)/2 and cos theta cos 2theta=(cos 3theta+cos theta)/2. Thus the normalized cosine-3k projection coefficient is exactly M49's B: A³ sin² k [-b² w³ sin(3k/2)+(3/2)ab w^4 cos k]/24. The t^4 coefficient is valid if j,3j neither zero nor Nyquist mod N and 3j != ±j mod N (equivalently 2j,4j not zero mod N for the latter). If 6j=0 mod N or 4j=0 mod N the receiver normalization or independence fails; no universal nonzero sideband assertion there. For 0<k<pi/3 all exceptions excluded. The sign and order are accepted. Independent finite-difference Hamilton-gradient comparisons and explicit physical-time RK4 replay below, not a replay of manager's DOP853 code.

### Exact polarization control (extension)
Replace q,p by two-component real vectors in the SAME isotropic Hamiltonian, replacing squares by squared Euclidean norms. Transverse momenta and global polarization rotation charge J=sum(q_x p_y-q_y p_x) conserved. No new force is prescribed. At t=0 choose q_i=(A1 cos ki,A2 sin ki), u=P=p=0 with A1=A sqrt((1+e)/2), A2=A sqrt((1-e)/2), e in [0,1]. Initial energy N A² w²/4 independent of e (assuming nonzero, non-Nyquist k). The acceleration coefficient is scalar result times e. For the x-polarization third-harmonic receiver, B replaces A³ by A1 A² e. This follows from the same link differentiation; the total initial pressure modulation is proportional to A1²-A2² and the x-coordinate is linear in A1. At e=0 an exact global trajectory exists:
q_i(t)=(A/sqrt(2)) cos(wt) (cos ki,sin ki), p_i=qdot_i, u_i=P_i=0.
Both |p_i|² and |Dq_i|² spatially uniform at every time, so each D_i is constant across i; even arbitrary positive K_i gives no longitudinal force because R_i-1=0. The vector wave equation reduces to the uniform discrete Laplacian. Smooth Hamiltonian uniqueness gives the trajectory for all time; no frozen strain approximation. The protection is from polarization preparation and isotropy, not matched impedance; works for all real a,b, positive K_i. Unequal polarization or transverse material anisotropy is not protected by this argument. Exact existence is not Lyapunov stability, nor attraction from random initial states. Direct experiment: two independently calibrated degenerate transverse polarizations on a deformable ring, same total prepared wave energy, vary imbalance and measure signed longitudinal 2k acceleration and x 3k receiver. Leading response proportional to imbalance; zero for balanced helix. This is a physically discriminating symmetry control but conventional harmonic dynamics, not prime selection. A material-coordinate toy model, not strict relativistic support or a calibrated continuum. Parameters and preparations investigator-selected. No prime or zeta inputs, no lab validation, no independent review of extension.

### Executed reproducibility certificate (JavaScript, independent RK4)
```js
function certificate(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=561203;const rng=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 function model(N,a,b,K){
  function calc(y,deriv=true){
   let R=[],S=[],m=[],d1=[],d2=[],h=[],D=[],F1=[],F2=[],out=new Float64Array(6*N),E=0,J=0;
   for(let i=0;i<N;i++){let n=(i+1)%N;R[i]=1+y[n]-y[i];assert(R[i]>0,"positive length");d1[i]=y[2*N+n]-y[2*N+i];d2[i]=y[4*N+n]-y[4*N+i]}
   for(let i=0;i<N;i++){S[i]=(R[i]+R[(i+N-1)%N])/2;m[i]=S[i]**a;h[i]=(y[3*N+i]**2+y[5*N+i]**2)/m[i]/S[i];F1[i]=R[i]**b*d1[i];F2[i]=R[i]**b*d2[i];E+=(y[N+i]**2+K[i]*(R[i]-1)**2+(y[3*N+i]**2+y[5*N+i]**2)/m[i]+R[i]**b*(d1[i]**2+d2[i]**2))/2;J+=y[2*N+i]*y[5*N+i]-y[4*N+i]*y[3*N+i]}
   if(!deriv)return {E,J,minR:Math.min(...R)};
   for(let i=0;i<N;i++){let n=(i+1)%N;D[i]=K[i]*(R[i]-1)-a*(h[i]+h[n])/4+b*R[i]**(b-1)*(d1[i]**2+d2[i]**2)/2}
   for(let i=0;i<N;i++){let p=(i+N-1)%N;out[i]=y[N+i];out[N+i]=D[i]-D[p];out[2*N+i]=y[3*N+i]/m[i];out[3*N+i]=F1[i]-F1[p];out[4*N+i]=y[5*N+i]/m[i];out[5*N+i]=F2[i]-F2[p]}
   return out;
  }
  return calc;
 }
 let grad=0;
 for(let n=0;n<12;n++){let N=9,a=.4+rng(),b=-.4-rng(),K=Array.from({length:N},()=>.5+rng()),f=model(N,a,b,K),y=Float64Array.from({length:6*N},()=>.1*(2*rng()-1)),dy=f(y);for(let i=0;i<y.length;i++){let yp=y.slice(),ym=y.slice(),h=1e-6;yp[i]+=h;ym[i]-=h;let d=(f(yp,false).E-f(ym,false).E)/(2*h);let block=Math.floor(i/N),target=block%2===0?-dy[i+N]:dy[i-N];grad=Math.max(grad,Math.abs(d-target))}}
 assert(grad<1e-8,"Hamilton gradient "+grad);
 function run(N,j,A,a,b,K,e,h){
  let k=2*Math.PI*j/N,w=2*Math.sin(k/2),A1=A*Math.sqrt((1+e)/2),A2=A*Math.sqrt((1-e)/2),f=model(N,a,b,K);
  assert([j,3*j].every(x=>2*x%N!==0)&&2*j%N!==0&&4*j%N!==0,"nonalias");
  let y=new Float64Array(6*N);for(let i=0;i<N;i++){y[2*N+i]=A1*Math.cos(k*i);y[4*N+i]=A2*Math.sin(k*i)}
  let initial=y.slice(),d=f(y),accErr=0;
  for(let i=0;i<N;i++)accErr=Math.max(accErr,Math.abs(d[N+i]-b*A*A*e*w*w*Math.sin(k)*Math.sin(2*k*i)/2));
  let B=A1*A*A*e*Math.sin(k)**2*(-b*b*w**3*Math.sin(3*k/2)+1.5*a*b*w**4*Math.cos(k))/24;
  let E0=f(y,false).E,J0=f(y,false).J,energy=0,mom=0,charge=0,peakR=0,peak3=0,exact=0,minR=1,short=0,steps=Math.round(3/h);
  const add=(x,d,s)=>Float64Array.from(x,(v,i)=>v+s*d[i]);
  for(let n=1;n<=steps;n++){
   let d1=f(y),d2=f(add(y,d1,h/2)),d3=f(add(y,d2,h/2)),d4=f(add(y,d3,h));
   y=Float64Array.from(y,(v,i)=>v+h*(d1[i]+2*d2[i]+2*d3[i]+d4[i])/6);
   let t=n*h,calc=f(y,false),C=0,sP=0,sp1=0,sp2=0;
   energy=Math.max(energy,Math.abs(calc.E/E0-1));charge=Math.max(charge,Math.abs(calc.J-J0));minR=Math.min(minR,calc.minR);
   for(let i=0;i<N;i++){peakR=Math.max(peakR,Math.abs(y[(i+1)%N]-y[i]));C+=2*y[2*N+i]*Math.cos(3*k*i)/N;sP+=y[N+i];sp1+=y[3*N+i];sp2+=y[5*N+i];if(e===0){exact=Math.max(exact,Math.abs(y[2*N+i]-initial[2*N+i]*Math.cos(w*t)),Math.abs(y[4*N+i]-initial[4*N+i]*Math.cos(w*t)))}}
   mom=Math.max(mom,Math.abs(sP),Math.abs(sp1),Math.abs(sp2));peak3=Math.max(peak3,Math.abs(C));if(n===Math.round(.08/h))short=C/t**4;
  }
  assert(accErr<1e-12&&energy<1e-8&&charge<1e-9&&mom<1e-9,"conservation");
  if(e===0)assert(peakR<1e-12&&peak3<1e-12&&exact<1e-9,"balanced exact solution");
  else assert(Math.abs(short/B-1)<.008,"third harmonic "+JSON.stringify({N,j,A,a,b,e,short,B}));
  return {N,j,A,a,b,e,h,B,short,accErr,energy,mom,charge,peakR,peak3,exact,minR};
 }
 let rows=[],ref=0,settings=[];
 for(let [N,j] of [[24,2],[32,3],[40,4]])for(let [a,b] of [[1,-1],[1.4,-.6],[.8,-.7]])for(let e of [0,.25,1])settings.push([N,j,.2,a,b,Array(N).fill(1),e]);
 for(let n=0;n<6;n++){let N=32;settings.push([N,3,.2,.5+rng(),-.5-rng(),Array.from({length:N},()=>.5+rng()),n%2===0?0:.25])}
 for(let s of settings){let a=run(...s,.005),b=run(...s,.0025);rows.push(b);ref=Math.max(ref,Math.abs(a.peakR-b.peakR),Math.abs(a.peak3-b.peak3))}
 assert(ref<1e-8,"refinement "+ref);
 let max=Object.fromEntries(["accErr","energy","mom","charge","exact"].map(k=>[k,Math.max(...rows.map(r=>r[k]))]));
 return {runs:settings.length*2,gradientComparisons:12*54,grad,ref,max,maxShortError:Math.max(...rows.filter(r=>r.e!==0).map(r=>Math.abs(r.short/r.B-1))),balancedMaxR:Math.max(...rows.filter(r=>r.e===0).map(r=>r.peakR)),rows};
}
console.log(JSON.stringify(certificate(),null,2));
```

Receipt:
```json
{
  "runs": 66,
  "gradientComparisons": 648,
  "grad": 2.244873731349628e-11,
  "ref": 2.767031280753035e-9,
  "max": {
    "accErr": 6.938893903907228e-17,
    "energy": 5.218048215738236e-15,
    "mom": 8.326672684688674e-16,
    "charge": 6.374177037972786e-17,
    "exact": 1.1921019726912618e-14
  },
  "maxShortError": 0.0020128261945212556,
  "balancedMaxR": 8.060633933872254e-17,
  "rows": [
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -6.869882904591501e-13,
      "accErr": 2.3418766925686896e-17,
      "energy": 5.218048215738236e-15,
      "mom": 1.457167719820518e-16,
      "charge": 2.0901863442489676e-17,
      "peakR": 3.585408834338887e-17,
      "peak3": 3.484202052037498e-17,
      "exact": 5.140419340188274e-15,
      "minR": 1
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000003151455935741407,
      "short": -0.0000031474814248474885,
      "accErr": 2.0491421059976034e-17,
      "energy": 1.1102230246251565e-15,
      "mom": 2.498001805406602e-16,
      "charge": 5.89471403817949e-18,
      "peakR": 0.0005299869550875352,
      "peak3": 0.000027342153913405513,
      "exact": 0,
      "minR": 0.9994700543978947
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 1,
      "h": 0.0025,
      "B": -0.00001594524592416014,
      "short": -0.000015925127744302845,
      "accErr": 3.005257746154316e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.498001805406602e-16,
      "charge": 0,
      "peakR": 0.002120203288614609,
      "peak3": 0.00013825210466498247,
      "exact": 0,
      "minR": 0.997880463383987
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -6.869882904591501e-13,
      "accErr": 1.4094628242311558e-17,
      "energy": 5.218048215738236e-15,
      "mom": 1.457167719820518e-16,
      "charge": 2.0901863442489676e-17,
      "peakR": 3.437709869734989e-17,
      "peak3": 3.484202052037498e-17,
      "exact": 5.140419340188274e-15,
      "minR": 1
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.0000018718624556314231,
      "short": -0.00000186909277756667,
      "accErr": 1.2305694657710475e-17,
      "energy": 1.887379141862766e-15,
      "mom": 1.5959455978986625e-16,
      "charge": 7.300471093266408e-18,
      "peakR": 0.00028550314750833865,
      "peak3": 0.000010710328113338683,
      "exact": 0,
      "minR": 0.9997145394015888
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 1,
      "h": 0.0025,
      "B": -0.00000947095812216188,
      "short": -0.000009456951394415102,
      "accErr": 1.7858074129328217e-17,
      "energy": 1.7763568394002505e-15,
      "mom": 1.3877787807814457e-16,
      "charge": 0,
      "peakR": 0.0011422686817965909,
      "peak3": 0.0000541807301549664,
      "exact": 0,
      "minR": 0.9988584121033508
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -6.869882904591501e-13,
      "accErr": 1.6263032587282567e-17,
      "energy": 5.218048215738236e-15,
      "mom": 1.457167719820518e-16,
      "charge": 2.0901863442489676e-17,
      "peakR": 2.6445713927474948e-17,
      "peak3": 3.484202052037498e-17,
      "exact": 5.140419340188274e-15,
      "minR": 1
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.0000016517419133331147,
      "short": -0.0000016496219246035188,
      "accErr": 1.4474099002681484e-17,
      "energy": 1.5543122344752192e-15,
      "mom": 1.249000902703301e-16,
      "charge": 9.871745483775243e-18,
      "peakR": 0.0003573498712379784,
      "peak3": 0.000013681375882490005,
      "exact": 0,
      "minR": 0.9996426560901532
    },
    {
      "N": 24,
      "j": 2,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 1,
      "h": 0.0025,
      "B": -0.000008357226484635333,
      "short": -0.000008346494927509682,
      "accErr": 2.1123540396879054e-17,
      "energy": 2.1094237467877974e-15,
      "mom": 5.412337245047638e-16,
      "charge": 0,
      "peakR": 0.0014294360141576601,
      "peak3": 0.00006920066174606852,
      "exact": 0,
      "minR": 0.99857065960093
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 4.7704895589362195e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 5.91453395410642e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000005957301459249369,
      "short": -0.000005948087823529337,
      "accErr": 4.580754178751256e-17,
      "energy": 1.3322676295501878e-15,
      "mom": 3.3306690738754696e-16,
      "charge": 1.3691864075892138e-17,
      "peakR": 0.0007559483271898924,
      "peak3": 0.00003455606041489784,
      "exact": 0,
      "minR": 0.9992440530732873
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 1,
      "h": 0.0025,
      "B": -0.00003014182611115643,
      "short": -0.0000300951884644153,
      "accErr": 6.266688556966216e-17,
      "energy": 1.5543122344752192e-15,
      "mom": 4.3021142204224816e-16,
      "charge": 0,
      "peakR": 0.0030238088267637285,
      "peak3": 0.00017470716033783152,
      "exact": 0,
      "minR": 0.9969762036867917
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 2.862293735361732e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 5.605083861241405e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000003527659825308303,
      "short": -0.0000035212773003367548,
      "accErr": 2.74574200181954e-17,
      "energy": 9.992007221626409e-16,
      "mom": 3.469446951953614e-16,
      "charge": 1.2121124193270293e-17,
      "peakR": 0.0007749914633593655,
      "peak3": 0.000017496398205843282,
      "exact": 0,
      "minR": 0.9992250085366406
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 1,
      "h": 0.0025,
      "B": -0.000017848703773193496,
      "short": -0.000017816423419317762,
      "accErr": 3.8272336688738307e-17,
      "energy": 2.220446049250313e-15,
      "mom": 3.608224830031759e-16,
      "charge": 0,
      "peakR": 0.0031014006063841554,
      "peak3": 0.00008849128314660377,
      "exact": 0,
      "minR": 0.9968985993936158
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 3.3393426912553537e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 4.2492049737048244e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.0000031207697796123934,
      "short": -0.0000031158592473446892,
      "accErr": 3.198396408832238e-17,
      "energy": 1.7763568394002505e-15,
      "mom": 2.914335439641036e-16,
      "charge": 1.4960931189115893e-17,
      "peakR": 0.000510233923413526,
      "peak3": 0.00001730008105575476,
      "exact": 0,
      "minR": 0.9994897660765865
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 1,
      "h": 0.0025,
      "B": -0.000015789984890554993,
      "short": -0.000015765132210738474,
      "accErr": 4.423544863740858e-17,
      "energy": 2.1094237467877974e-15,
      "mom": 3.0531133177191805e-16,
      "charge": 0,
      "peakR": 0.002041108317636068,
      "peak3": 0.00008749910508240274,
      "exact": 0,
      "minR": 0.997958891682364
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.8687664398798e-12,
      "accErr": 1.2576745200831851e-17,
      "energy": 1.7763568394002505e-15,
      "mom": 2.42861286636753e-16,
      "charge": 1.4146096327392635e-17,
      "peakR": 4.4191665843178236e-17,
      "peak3": 9.389190813724468e-17,
      "exact": 1.1921019726912618e-14,
      "minR": 1
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000008376914095079229,
      "short": -0.000008362474533319715,
      "accErr": 9.540979117872439e-18,
      "energy": 1.5543122344752192e-15,
      "mom": 2.498001805406602e-16,
      "charge": 1.2858383655793906e-17,
      "peakR": 0.0008741506081861311,
      "peak3": 0.00003926746976154054,
      "exact": 0,
      "minR": 0.9992927441382127
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1,
      "b": -1,
      "e": 1,
      "h": 0.0025,
      "B": -0.000042384205286429856,
      "short": -0.00004231111350099667,
      "accErr": 4.228388472693467e-18,
      "energy": 2.3314683517128287e-15,
      "mom": 3.0531133177191805e-16,
      "charge": 0,
      "peakR": 0.0034960569446197795,
      "peak3": 0.00019850862382658839,
      "exact": 0,
      "minR": 0.9971707943546466
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.8687664398798e-12,
      "accErr": 7.37257477290143e-18,
      "energy": 1.7763568394002505e-15,
      "mom": 2.42861286636753e-16,
      "charge": 1.4146096327392635e-17,
      "peakR": 2.7734216832830924e-17,
      "peak3": 9.389190813724468e-17,
      "exact": 1.1921019726912618e-14,
      "minR": 1
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000004950041993477869,
      "short": -0.000004940078419289417,
      "accErr": 5.637851296924623e-18,
      "energy": 3.9968028886505635e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.4215648074650516e-17,
      "peakR": 0.001139625066308278,
      "peak3": 0.000029971874973122115,
      "exact": 0,
      "minR": 0.9988603749336917
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 1.4,
      "b": -0.6,
      "e": 1,
      "h": 0.0025,
      "B": -0.00002504545154059266,
      "short": -0.00002499506355090701,
      "accErr": 2.4936649967166602e-18,
      "energy": 3.3306690738754696e-15,
      "mom": 2.3592239273284576e-16,
      "charge": 0,
      "peakR": 0.004561449149512797,
      "peak3": 0.00015152286894315307,
      "exact": 0,
      "minR": 0.9954385508504873
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.8687664398798e-12,
      "accErr": 8.673617379884035e-18,
      "energy": 1.7763568394002505e-15,
      "mom": 2.42861286636753e-16,
      "charge": 1.4146096327392635e-17,
      "peakR": 3.07451009276827e-17,
      "peak3": 9.389190813724468e-17,
      "exact": 1.1921019726912618e-14,
      "minR": 1
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000004386781040646018,
      "short": -0.000004379089504174519,
      "accErr": 6.938893903907228e-18,
      "energy": 1.2212453270876722e-15,
      "mom": 2.42861286636753e-16,
      "charge": 2.5440211054309284e-17,
      "peakR": 0.0005903757431342848,
      "peak3": 0.00001966559463470062,
      "exact": 0,
      "minR": 0.9995223333047056
    },
    {
      "N": 40,
      "j": 4,
      "A": 0.2,
      "a": 0.8,
      "b": -0.7,
      "e": 1,
      "h": 0.0025,
      "B": -0.000022195551495816154,
      "short": -0.0000221566294525321,
      "accErr": 2.927345865710862e-18,
      "energy": 1.5543122344752192e-15,
      "mom": 2.7755575615628914e-16,
      "charge": 0,
      "peakR": 0.002361048549923442,
      "peak3": 0.00009945874851214622,
      "exact": 0,
      "minR": 0.9980891904580765
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1.2998728421516716,
      "b": -1.0786504840943962,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 5.117434254131581e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 6.607945256514182e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8303881930187345,
      "b": -1.1430524818133563,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.0000067538671530009,
      "short": -0.0000067436441433592706,
      "accErr": 5.2258544713801314e-17,
      "energy": 8.881784197001252e-16,
      "mom": 6.800116025829084e-16,
      "charge": 6.374177037972786e-17,
      "peakR": 0.001273037972365765,
      "peak3": 0.00004202324777505327,
      "exact": 0,
      "minR": 0.9987269620276342
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 1.1439061178825796,
      "b": -0.5669364735949785,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 2.710505431213761e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 4.690556866707454e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8656719792634249,
      "b": -0.8873514251317829,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000004635306109006498,
      "short": -0.0000046282022804207905,
      "accErr": 4.0657581468206416e-17,
      "energy": 8.881784197001252e-16,
      "mom": 8.326672684688674e-16,
      "charge": 1.7649625521937856e-17,
      "peakR": 0.0009743611851554205,
      "peak3": 0.00002778886760158156,
      "exact": 0,
      "minR": 0.9990256388148446
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.5407874495722353,
      "b": -1.4655671978835016,
      "e": 0,
      "h": 0.0025,
      "B": 0,
      "short": -1.0482032722271967e-12,
      "accErr": 6.938893903907228e-17,
      "energy": 1.9984014443252818e-15,
      "mom": 2.1510571102112408e-16,
      "charge": 1.8943837601327956e-17,
      "peakR": 8.060633933872254e-17,
      "peak3": 1.1909960864753266e-16,
      "exact": 8.954642582992278e-15,
      "minR": 1
    },
    {
      "N": 32,
      "j": 3,
      "A": 0.2,
      "a": 0.8164633950218558,
      "b": -0.9686667274218053,
      "e": 0.25,
      "h": 0.0025,
      "B": -0.000005165021979803621,
      "short": -0.000005157175832994803,
      "accErr": 4.4777549723651333e-17,
      "energy": 8.881784197001252e-16,
      "mom": 3.400058012914542e-16,
      "charge": 2.7030515412779232e-17,
      "peakR": 0.0010193923121827216,
      "peak3": 0.000031498300861364985,
      "exact": 0,
      "minR": 0.9991168657412723
    }
  ]
}
```

All final assertions succeeded in this run. Local execution only; no CI replay claimed. Manager handoff: M49 exact scalar scope accepted including receiver alias restrictions. Two-polarization equal-energy control exhibits exact symmetry-protected zero backreaction, while imbalance recovers the harmonic pressure channel. Does not establish spontaneous selection, a logarithmic arithmetic spectrum, or fundamental physical law. Recommend testing continuum moving-material kinetic terms and polarization symmetry breaking as a distinct physical mechanism, rather than another scalar constitutive sweep. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model statements; P1/G1 OPEN. Prior records and schedules preserved. No substantial fundamental discovery or decisive broad falsification; no notification.


## C57 — independent M50 wave-map certification and nonzero charge control — 2026-12-03

Hypothesis: exact causal transport of total stress need not constrain internal material motion, even when nonzero conserved phase charge flows locally. Preflight root AGENTS blob 8db0201d; BOARD M50 read (manager notes L18 homogeneous cusp precedent, distinct inhomogeneous experiment), C56 certification and current directory listing retrieved. No reconstruction or Mertens work. Auxiliary archives not exhaustively reviewed; no historical novelty claim.

Exact check: for U=(chi,theta) and target metric diag(1,F), torsion-free metric connection gives D_t U_t-D_x U_x=-grad V and D_t U_x=D_x U_t. Thus (partial_t minus/plus partial_x) (|U_t plus/minus U_x|^2/2)=-dV(U_t plus/minus U_x). The potential source signs in M50 are correct. The phase equation is div(F dtheta)=0 in Lorentzian signature. For chi=0 initially, theta=f+h, theta_t=q-f'+h', the initial chi acceleration is (F'(0)/2)[q^2-2q f'+2q h'-4 f'h']; q is a uniform initial phase velocity, not a prescribed charge source after initialization. Uncharged single wave is exact null; adding q generally destroys the null condition, even without a counterwave. For q=0 the M50 crossed-wave formula follows. The gapless stress remains chiral regardless of q and internal field response. These results describe conventional 1+1 Lorentzian material geometry, not a new law selecting primes.

Independent simulation: periodic grid spacing dx, canonical momenta p_chi=chi_t and p_theta=F theta_t; discrete Hamiltonian dx sum [p_chi^2/2+p_theta^2/(2F_i)+(delta chi_i)^2/2+(F_i+F_{i+1})(delta theta_i)^2/4+V_i]. Differentiate to obtain RHS in code; bond current j_i=-(F_i+F_{i+1}) delta theta_i/2, p_theta dot=-(j_i-j_{i-1})/dx. Auxiliary time-integrated bond flux uses identical RK4 weights: exact discrete local charge ledger up to roundoff, not independent continuum current measurement. Total discrete Hamiltonian checked independently of RHS. Null stress uses centered gradients, with continuum initial profile analytically shifted and source integrated by linear interpolation and trapezoidal quadrature along both characteristics to T=2. Unlike M50 Fourier DOP853, this is a second-order spatial discretization with RK4; no exact discrete light cone (semidiscrete ODE has tails). All model scales and initial charges investigator-selected. Power metric positive chart checked. Initial test at N256 failed strict 10x gap source discrimination; refined to N512 without loosening criterion. This measures continuum convergence, not exact finite-lattice stress advection. Gapless and gapped grid refinement requires >3 reduction per doubling; randomized phase/material, flat and zero-charge controls and time step halving included. No laboratory data or CI replay; independent audit of extension pending.

Executed local JS sandbox certificate (standalone Node-compatible, output all rows):

~~~javascript
// C57 canonical nearest-neighbor Hamiltonian discretization; run with node.
function run(N,g,kind,m,B,q,phase=.4,fac=1){
 const dx=2*Math.PI/N,T=2,S=Math.ceil(T/(dx*.12*fac)),dt=T/S,L=5*N,y=new Float64Array(L);
 const fp=x=>-.5*Math.sin(2*x+phase),hp=x=>-3*B*Math.sin(3*x-.3);
 for(let i=0;i<N;i++){let x=i*dx;y[N+i]=.25*Math.cos(2*x+phase)+B*Math.cos(3*x-.3);y[3*N+i]=-fp(x)+hp(x)+q}
 function met(c){if(kind==='exp'){let a=Math.exp(2*g*c);return[a,2*g*a]}if(kind==='power'){let a=1+g*c;if(a<=0)throw Error('chart');return[a*a,2*g*a]}return[1,0]}
 function rhs(z){let o=new Float64Array(L),F=[],Fp=[],d=[],flux=[];
 for(let i=0;i<N;i++){[F[i],Fp[i]]=met(z[i]);o[i]=z[2*N+i];o[N+i]=z[3*N+i]/F[i]}
 for(let i=0;i<N;i++){let j=(i+1)%N;d[i]=(z[N+j]-z[N+i])/dx;flux[i]=(F[i]+F[j])*d[i]/2;o[4*N+i]=flux[i]}
 for(let i=0;i<N;i++){let l=(i+N-1)%N,r=(i+1)%N;o[2*N+i]=(z[r]+z[l]-2*z[i])/dx**2+Fp[i]/2*(o[N+i]**2-(d[i]**2+d[l]**2)/2)-m*m*z[i];o[3*N+i]=(flux[i]-flux[l])/dx}return o}
 function obs(z){let E=0,G=0,Q=0,ep=[],em=[],sp=[],sm=[];for(let i=0;i<N;i++){let l=(i+N-1)%N,r=(i+1)%N,F=met(z[i])[0],Fr=met(z[r])[0],v=z[2*N+i],w=z[3*N+i]/F,cx=(z[r]-z[l])/(2*dx),tx=(z[N+r]-z[N+l])/(2*dx),cg=(z[r]-z[i])/dx,tg=(z[N+r]-z[N+i])/dx,a=(v*v+cg*cg+m*m*z[i]*z[i])/2;G+=a;E+=a+(z[3*N+i]*w+(F+Fr)*tg*tg/2)/2;Q+=z[3*N+i];ep.push(((v+cx)**2+F*(w+tx)**2)/2);em.push(((v-cx)**2+F*(w-tx)**2)/2);sp.push(-m*m*z[i]*(v+cx));sm.push(-m*m*z[i]*(v-cx))}return{E:E/N,G:G/N,Q:Q/N,ep,em,sp,sm}}
 const y0=y.slice(),o0=obs(y),r0=rhs(y);
 let acc=0;for(let i=0;i<N;i++){let x=i*dx,d=fp(x),e=hp(x);acc=Math.max(acc,Math.abs(r0[2*N+i]-(kind==='flat'?0:g)*((q-d+e)**2-(d+e)**2)))}
 function interp(a,x){let u=((x/dx)%N+N)%N,j=Math.floor(u),r=u-j;return a[j]*(1-r)+a[(j+1)%N]*r}
 let prev=o0,ip=new Float64Array(N),im=new Float64Array(N),err=0,qe=0,peak=0,ledger=0;
 for(let s=0;s<S;s++){let k1=rhs(y),z=y.map((v,i)=>v+dt*k1[i]/2),k2=rhs(z);z=y.map((v,i)=>v+dt*k2[i]/2);let k3=rhs(z);z=y.map((v,i)=>v+dt*k3[i]);let k4=rhs(z);for(let i=0;i<L;i++)y[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
 let t=(s+1)*dt,o=obs(y);err=Math.max(err,Math.abs(o.E/o0.E-1));qe=Math.max(qe,Math.abs(o.Q-o0.Q));peak=Math.max(peak,o.G/o0.E);
 for(let i=0;i<N;i++){let x=i*dx,l=(i+N-1)%N;ip[i]+=dt/2*(interp(prev.sp,x+T-t+dt)+interp(o.sp,x+T-t));im[i]+=dt/2*(interp(prev.sm,x-T+t-dt)+interp(o.sm,x-T+t));ledger=Math.max(ledger,Math.abs(y[3*N+i]-y0[3*N+i]-(y[4*N+i]-y[4*N+l])/dx))}prev=o}
 let raw=0,corrected=0;for(let i=0;i<N;i++){let x=i*dx,p0=(q+2*hp(x+T))**2/2,m0=(q-2*fp(x-T))**2/2;raw=Math.max(raw,Math.abs(prev.ep[i]-p0)/o0.E,Math.abs(prev.em[i]-m0)/o0.E);corrected=Math.max(corrected,Math.abs(prev.ep[i]-p0-ip[i])/o0.E,Math.abs(prev.em[i]-m0-im[i])/o0.E)}
 return{N,g,kind,m,B,q,phase,fac,S,acc,err,qe,ledger,peak,raw,corrected}}
let rows=[];
for(let kind of ['exp','power','flat'])for(let m of [0,.7])for(let q of [0,.18])for(let B of [0,.2])rows.push(run(128,.6,kind,m,B,q));
for(let kind of ['exp','power'])for(let m of [0,.7])for(let N of [64,256])rows.push(run(N,.6,kind,m,.2,.18));
let seed=501257;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
for(let i=0;i<6;i++)rows.push(run(128,.2+.6*rnd(),i%2?'power':'exp',i%3?.7:0,.1+.15*rnd(),.1+.2*rnd(),6.28*rnd()));
for(let m of [0,.7])rows.push(run(128,.6,'exp',m,.2,.18,.4,.5));
// Refine the original potential-source discriminator without relaxing its acceptance ratio.
rows.push(run(512,.6,'exp',.7,.2,.18));
const max=k=>Math.max(...rows.map(r=>r[k])),base=(N,m,fac=1)=>rows.find(r=>r.N===N&&r.kind==='exp'&&r.m===m&&r.B===.2&&r.q===.18&&r.fac===fac&&r.g===.6);
function check(ok,msg){if(!ok)throw Error(msg)}
check(max('err')<1e-6,'energy');check(max('ledger')<1e-10&&max('qe')<1e-10,'charge');
for(let m of [0,.7]){let a=base(64,m),b=base(128,m),c=base(256,m);check(a.corrected/b.corrected>3&&b.corrected/c.corrected>3,'spatial convergence')}
check(base(512,.7).raw>10*base(512,.7).corrected,'potential source at finer resolution');
let singles=rows.filter(r=>r.kind==='exp'&&r.m===0&&r.B===0);
check(singles.find(r=>r.q===.18).peak>.001,'charged single');check(singles.find(r=>r.q===0).peak<.0001,'uncharged chiral');
let summary={count:rows.length,maxEnergy:max('err'),maxCharge:max('qe'),maxLocalLedger:max('ledger'),base:[0,.7].map(m=>[64,128,256,512].map(N=>base(N,m)).filter(Boolean)),singles,timeRefinement:[0,.7].map(m=>[base(128,m),base(128,m,.5)])};
if(typeof console!=='undefined')console.log(JSON.stringify({summary,rows},null,2));
~~~

Final numerical receipt:
~~~json
{
  "count": 41,
  "maxEnergy": 4.005866416356696e-9,
  "maxCharge": 4.718447854656915e-16,
  "maxLocalLedger": 2.862710068995966e-13,
  "base": [
    [
      {
        "N": 64,
        "g": 0.6,
        "kind": "exp",
        "m": 0,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 170,
        "acc": 0.01539721536611205,
        "err": 3.796173486669829e-9,
        "qe": 1.6653345369377348e-16,
        "ledger": 1.0602629885170245e-14,
        "peak": 0.05832419385565558,
        "raw": 0.08717258150223794,
        "corrected": 0.08717258150223794
      },
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 340,
        "acc": 0.003881214044811454,
        "err": 1.2666989679388507e-10,
        "qe": 2.7755575615628914e-16,
        "ledger": 3.6110003875933216e-14,
        "peak": 0.05862709714394739,
        "raw": 0.02173269965010871,
        "corrected": 0.02173269965010871
      },
      {
        "N": 256,
        "g": 0.6,
        "kind": "exp",
        "m": 0,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 680,
        "acc": 0.0009784464798435755,
        "err": 4.322653346378047e-12,
        "qe": 3.885780586188048e-16,
        "ledger": 8.215650382226158e-14,
        "peak": 0.05871085687436184,
        "raw": 0.005426448272795968,
        "corrected": 0.005426448272795968
      }
    ],
    [
      {
        "N": 64,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 170,
        "acc": 0.01539721536611205,
        "err": 3.96929100698884e-9,
        "qe": 1.3877787807814457e-16,
        "ledger": 7.549516567451064e-15,
        "peak": 0.05581682023473557,
        "raw": 0.09171841717616194,
        "corrected": 0.0867050600231644
      },
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 340,
        "acc": 0.003881214044811454,
        "err": 1.3603151938212932e-10,
        "qe": 3.3306690738754696e-16,
        "ledger": 2.4404089860041722e-14,
        "peak": 0.05616216380699632,
        "raw": 0.04884310687088923,
        "corrected": 0.021607930797257355
      },
      {
        "N": 256,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 680,
        "acc": 0.0009784464798435755,
        "err": 4.859557201086773e-12,
        "qe": 4.163336342344337e-16,
        "ledger": 8.743006318923108e-14,
        "peak": 0.056256627161105306,
        "raw": 0.04340993904903481,
        "corrected": 0.005394812367219556
      },
      {
        "N": 512,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 1359,
        "acc": 0.0002447158766809565,
        "err": 1.908473379330644e-13,
        "qe": 4.718447854656915e-16,
        "ledger": 2.862710068995966e-13,
        "peak": 0.05628075810532331,
        "raw": 0.04461833915665852,
        "corrected": 0.001348922696474302
      }
    ]
  ],
  "singles": [
    {
      "N": 128,
      "g": 0.6,
      "kind": "exp",
      "m": 0,
      "B": 0,
      "q": 0,
      "phase": 0.4,
      "fac": 1,
      "S": 340,
      "acc": 0.00048125050454048135,
      "err": 1.2490675160847786e-11,
      "qe": 1.3552527156068805e-16,
      "ledger": 1.9095836023552692e-14,
      "peak": 5.585734530178643e-7,
      "raw": 0.010382761109604092,
      "corrected": 0.010382761109604092
    },
    {
      "N": 128,
      "g": 0.6,
      "kind": "exp",
      "m": 0,
      "B": 0,
      "q": 0.18,
      "phase": 0.4,
      "fac": 1,
      "S": 340,
      "acc": 0.0004812505045405091,
      "err": 1.0803136163417548e-11,
      "qe": 2.7755575615628914e-16,
      "ledger": 1.765254609153999e-14,
      "peak": 0.04585665060456045,
      "raw": 0.011340916131910312,
      "corrected": 0.011340916131910312
    }
  ],
  "timeRefinement": [
    [
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 340,
        "acc": 0.003881214044811454,
        "err": 1.2666989679388507e-10,
        "qe": 2.7755575615628914e-16,
        "ledger": 3.6110003875933216e-14,
        "peak": 0.05862709714394739,
        "raw": 0.02173269965010871,
        "corrected": 0.02173269965010871
      },
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 0.5,
        "S": 680,
        "acc": 0.003881214044811454,
        "err": 4.285904964262954e-12,
        "qe": 2.7755575615628914e-16,
        "ledger": 4.7351012000262926e-14,
        "peak": 0.058627097660730335,
        "raw": 0.021732686409452983,
        "corrected": 0.021732686409452983
      }
    ],
    [
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 1,
        "S": 340,
        "acc": 0.003881214044811454,
        "err": 1.3603151938212932e-10,
        "qe": 3.3306690738754696e-16,
        "ledger": 2.4404089860041722e-14,
        "peak": 0.05616216380699632,
        "raw": 0.04884310687088923,
        "corrected": 0.021607930797257355
      },
      {
        "N": 128,
        "g": 0.6,
        "kind": "exp",
        "m": 0.7,
        "B": 0.2,
        "q": 0.18,
        "phase": 0.4,
        "fac": 0.5,
        "S": 680,
        "acc": 0.003881214044811454,
        "err": 4.822031662854442e-12,
        "qe": 2.7755575615628914e-16,
        "ledger": 4.250766405533568e-14,
        "peak": 0.05616216437213671,
        "raw": 0.04884310336471484,
        "corrected": 0.021607910500303067
      }
    ]
  ]
}
~~~

Manager handoff: accept M50 null transport, gapped source and crossed initial force, with scope above. Nonzero initial charge breaks single-direction field null even when total gapless stress obeys the same characteristic identity. Explicit local charge ledger and independent spatial convergence support result. No autonomous arithmetic spectrum or substantial new fundamental discovery; P1/G1 OPEN. No notification. Preserve schedules and previous records. Next distinct investigation should follow manager curvature-dependent probe observable rather than repeating generic stress identities.


## C58 — independent M51 finite-probe covariant transport and open-path control — 2026-12-03

Hypothesis: the massless intrinsic curvature probe remains exactly norm-preserving even for finite probe backreaction, but endpoint frame changes can mimic holonomy in flat material. Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD M51 e51ab789, C57. Prior M50 stress, L19 homogeneous Jacobi and M46 mechanical holonomy noted via manager ledger; auxiliary history not exhaustive. No novelty claim or RH proof route. Manager M51 orientation and linearization accepted.

Exact extension: for any smooth massless 1+1 wave map, not only the chiral linearized background, define Q=U_t+U_x=2U_v. Along x=v-t, covariant derivative D_t Q-D_x Q=0 by wave-map equation and torsion-free connection. In physical orthonormal frame (partial_chi, f^-1 partial_theta), d arg(Q)/dt=-f'(chi)(theta_t-theta_x), and d|Q|²/dt=0. Thus even a finite amplitude probe has exact parallel transport along its actual, backreacting material trajectory. Linear limit of a chiral closed background gives +integral f'(C) P' du as in M51, since u decreases by 2pi. The finite-amplitude path need not close; its local frame rotation is not by itself a curvature holonomy. For f=1+g chi (positive chart), local Cartesian coordinates ((chi+1/g)cos(g theta),(chi+1/g)sin(g theta)) give physical derivative Q_cart=R(g theta)Q_frame. Hence Q_cart is constant on each ray for any finite probe, despite nonzero local-frame rotation; exact matched-connection flat control. For gap V=m²chi²/2, covariant derivative along ray becomes -grad V, not zero. This is ordinary nonlinear geometric wave transport, no arithmetic-specific selection. Dimensionless units as M51; physical time ell/c, energy scale independently calibrated stiffness.

Independent execution: fourth-order centered spatial first and second differences (not manager Fourier), explicit RK4 in lab frame. Path angle integrates along eight moving characteristics using periodic cubic interpolation and RK stage weights, not imposed in the equations for Q. Energy checked with centered gradient proxy (not exact semidiscrete Hamiltonian); smooth spatial convergence and weak-amplitude trend checked by grid and epsilon variants; no certified PDE global error. Prepared a finite initial velocity perturbation and directly measured one-sided physical null derivative, not central differencing of two nonlinear solutions. Flat Cartesian control checks endpoint frame correction; gap control breaks transport. Randomized loop shapes, power-law charts, orientation reversal and retraced loops included. Parameters chosen by investigator. No calibrated experiment or independent CI replay. Finite derivative path integral uses the same simulated trajectory and is a consistency test, not an independent laboratory prediction. Exact scoped statements CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. No substantial fundamental discovery or decisive broad falsification; P1/G1 OPEN.

Executed standalone JS (Node-compatible):
~~~javascript
function certificate(){
const pi=Math.PI;
function run(N,g,r,A,B,eps,extra=0,phase=0,m=0,fac=1){
const dx=2*pi/N,T=pi,S=Math.ceil(T/(dx*.16*fac)),dt=T/S,L=4*N, nr=8;
const y=new Float64Array(L), I=new Float64Array(nr), initial=new Float64Array(nr);
function f(c){if(r===0){let z=Math.exp(g*c);return [z,g*z]}let z=1+g*c/r;if(z<=0)throw Error("chart");return [z**r,g*z**(r-1)]}
function deriv(z,j,i){let a=j*N;return (z[a+(i+N-2)%N]-8*z[a+(i+N-1)%N]+8*z[a+(i+1)%N]-z[a+(i+2)%N])/(12*dx)}
function lap(z,j,i){let a=j*N;return (-z[a+(i+N-2)%N]+16*z[a+(i+N-1)%N]-30*z[a+i]+16*z[a+(i+1)%N]-z[a+(i+2)%N])/(12*dx*dx)}
for(let i=0;i<N;i++){let x=i*dx;y[i]=A*Math.cos(x)+extra*Math.cos(2*x+phase);y[N+i]=B*Math.sin(x)+extra*Math.sin(3*x-phase)}
for(let i=0;i<N;i++){let x=i*dx;y[2*N+i]=-deriv(y,0,i)+eps*(1+.2*Math.cos(2*x+.17));y[3*N+i]=-deriv(y,1,i)}
function rhs(z){let o=new Float64Array(L);for(let i=0;i<N;i++){let c=z[i],v=z[2*N+i],w=z[3*N+i],cx=deriv(z,0,i),px=deriv(z,1,i),[F,F1]=f(c);o[i]=v;o[N+i]=w;o[2*N+i]=lap(z,0,i)+F*F1*(w*w-px*px)-m*m*c;o[3*N+i]=lap(z,1,i)-2*F1/F*(v*w-cx*px)}return o}
function energy(z){let E=0;for(let i=0;i<N;i++){let [F]=f(z[i]),v=z[2*N+i],w=z[3*N+i];E+=(v*v+deriv(z,0,i)**2+F*F*(w*w+deriv(z,1,i)**2)+m*m*z[i]**2)/2}return E/N}
function rates(z,t){let out=[];for(let a=0;a<nr;a++){let u=((a*N/nr-t/dx)%N+N)%N,j=Math.floor(u),s=u-j;let vals=[];for(let b=-1;b<=2;b++){let i=(j+b+N)%N;vals.push(-f(z[i])[1]*(z[3*N+i]-deriv(z,1,i)))}let [p,q,w,k]=vals;out.push(q+.5*s*(w-p+s*(2*p-5*q+4*w-k+s*(3*q-3*w+k-p))))}return out}
for(let a=0;a<nr;a++)initial[a]=y[N+a*N/nr];
let e0=energy(y),err=0;
for(let s=0;s<S;s++){let t=s*dt,k1=rhs(y),i1=rates(y,t),z=y.map((v,i)=>v+dt*k1[i]/2),k2=rhs(z),i2=rates(z,t+dt/2);z=y.map((v,i)=>v+dt*k2[i]/2);let k3=rhs(z),i3=rates(z,t+dt/2);z=y.map((v,i)=>v+dt*k3[i]);let k4=rhs(z),i4=rates(z,t+dt);for(let i=0;i<L;i++)y[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;for(let a=0;a<nr;a++)I[a]+=dt*(i1[a]+2*i2[a]+2*i3[a]+i4[a])/6;if(s%32===0||s===S-1)err=Math.max(err,Math.abs(energy(y)/e0-1))}
let maxPath=0,maxNorm=0,maxFlat=0,maxEnd=0,linear=0,angle=0;
for(let i=0;i<4096;i++){let u=2*pi*(i+.5)/4096,c=A*Math.cos(u)+extra*Math.cos(2*u+phase),p1=B*Math.cos(u)+3*extra*Math.cos(3*u-phase);linear+=f(c)[1]*p1*2*pi/4096}
for(let a=0;a<nr;a++){let i=(a*N/nr+N/2)%N,q=eps*(1+.2*Math.cos(2*a*2*pi/nr+.17)),v=(y[2*N+i]+deriv(y,0,i))/q,w=f(y[i])[0]*(y[3*N+i]+deriv(y,1,i))/q;maxPath=Math.max(maxPath,Math.hypot(v-Math.cos(I[a]),w-Math.sin(I[a])));maxNorm=Math.max(maxNorm,Math.abs(Math.hypot(v,w)-1));maxEnd=Math.max(maxEnd,Math.abs(y[N+i]-initial[a]));let th=g*(y[N+i]-initial[a]);maxFlat=Math.max(maxFlat,Math.hypot(v*Math.cos(th)-w*Math.sin(th)-1,v*Math.sin(th)+w*Math.cos(th)));if(a===0)angle=Math.atan2(w,v)}
return {N,g,r,A,B,eps,extra,phase,m,fac,err,maxPath,maxNorm,maxFlat,maxEnd,linear,angle,pathAngle:I[0],linearDeviation:Math.abs(I[0]-linear)}
}
let rows=[];
for(let r of [0,1,2,.5])for(let B of [.4,-.4,0])rows.push(run(192,.6,r,.35,B,.04));
for(let eps of [.08,.04,.02,.01])rows.push(run(384,.6,0,.35,.4,eps));
for(let N of [96,192,384])rows.push(run(N,.6,0,.35,.4,.02));
rows.push(run(192,.6,0,.35,.4,.02,0,0,0,.5));
let seed=581203;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
for(let i=0;i<4;i++){let g=.3+.4*rnd(),ph=6.28*rnd();for(let r of [0,1])rows.push(run(192,g,r,.35,.4,.03,.05,ph))}
for(let m of [.2,.7])rows.push(run(192,.6,0,.35,.4,.04,0,0,m));
const massless=rows.filter(x=>!x.m),max=(rs,k)=>Math.max(...rs.map(x=>x[k]));
const fine=rows.filter(x=>x.N===384&&x.r===0&&x.B===.4);
const base=rows.filter(x=>x.N===192&&x.r===0&&x.B===.4&&x.eps===.04&&!x.m)[0],flat=rows.find(x=>x.r===1&&x.B===.4),rev=rows.find(x=>x.r===0&&x.B===-.4);
let summary={count:rows.length,maxEnergy:max(rows,"err"),maxPath:max(massless,"maxPath"),maxNorm:max(massless,"maxNorm"),maxFlat:max(massless.filter(x=>x.r===1),"maxFlat"),base,flat,rev,fine,gap:rows.filter(x=>x.m)};
function check(a,msg){if(!a)throw Error(msg+JSON.stringify(summary))}
check(summary.maxEnergy<1e-5,"energy");check(summary.maxPath<.002&&summary.maxNorm<.002,"nonlinear transport");check(summary.maxFlat<.002,"Cartesian flat");check(base.angle>.1&&rev.angle<-.1,"orientation");check(rows.filter(x=>x.m).every(x=>x.maxPath>.01),"gap");check(fine.find(x=>x.eps===.01).linearDeviation<fine.find(x=>x.eps===.08).linearDeviation,"weak limit");
return {summary,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Numerical receipt (all final assertions succeeded in local JS execution):
~~~json
{
  "summary": {
    "count": 30,
    "maxEnergy": 4.8242617456395465e-8,
    "maxPath": 0.000011743369863991963,
    "maxNorm": 0.000011688521783792538,
    "maxFlat": 0.000004481951225708008,
    "base": {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 7.013571945435615e-10,
      "maxPath": 4.4333932971553855e-7,
      "maxNorm": 4.4301441026739496e-7,
      "maxFlat": 0.175250063755405,
      "maxEnd": 0.03755196899763996,
      "linear": 0.15921070372490911,
      "angle": 0.15416683070597864,
      "pathAngle": 0.1541670075416963,
      "linearDeviation": 0.00504369618321282
    },
    "flat": {
      "N": 192,
      "g": 0.6,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 6.324728518691813e-10,
      "maxPath": 4.218135314905357e-7,
      "maxNorm": 4.201498837730355e-7,
      "maxFlat": 4.2214876768819254e-7,
      "maxEnd": 0.02749399236581973,
      "linear": -1.6382294826255972e-16,
      "angle": -1.4805848610268303e-7,
      "pathAngle": -7.4229755636472106e-9,
      "linearDeviation": 7.422975399824262e-9
    },
    "rev": {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": -0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 7.013571945435615e-10,
      "maxPath": 4.4333932971553855e-7,
      "maxNorm": 4.4301441026739496e-7,
      "maxFlat": 0.175250063755405,
      "maxEnd": 0.03755196899763996,
      "linear": -0.15921070372490911,
      "angle": -0.15416683070597864,
      "pathAngle": -0.1541670075416963,
      "linearDeviation": 0.00504369618321282
    },
    "fine": [
      {
        "N": 384,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.08,
        "extra": 0,
        "phase": 0,
        "m": 0,
        "fac": 1,
        "err": 7.623501829812085e-11,
        "maxPath": 1.897506294977975e-8,
        "maxNorm": 1.868475929533986e-8,
        "maxFlat": 0.18980457186422167,
        "maxEnd": 0.07190535568505241,
        "linear": 0.15921070372490911,
        "angle": 0.14853097173053376,
        "pathAngle": 0.14853098234289583,
        "linearDeviation": 0.010679721382013285
      },
      {
        "N": 384,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.04,
        "extra": 0,
        "phase": 0,
        "m": 0,
        "fac": 1,
        "err": 4.405098508186711e-11,
        "maxPath": 2.7712580086591166e-8,
        "maxNorm": 2.769230378341092e-8,
        "maxFlat": 0.17524987171326126,
        "maxEnd": 0.037551968821787574,
        "linear": 0.15921070372490911,
        "angle": 0.1541670145685741,
        "pathAngle": 0.15416702562728804,
        "linearDeviation": 0.005043678097621074
      },
      {
        "N": 384,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.02,
        "extra": 0,
        "phase": 0,
        "m": 0,
        "fac": 1,
        "err": 2.35755859279152e-11,
        "maxPath": 4.589928247555395e-8,
        "maxNorm": 4.568504263779971e-8,
        "maxFlat": 0.1673646045653282,
        "maxEnd": 0.019196781473111546,
        "linear": 0.15921070372490911,
        "angle": 0.1567614623545076,
        "pathAngle": 0.15676147423443484,
        "linearDeviation": 0.0024492294904742695
      },
      {
        "N": 384,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.01,
        "extra": 0,
        "phase": 0,
        "m": 0,
        "fac": 1,
        "err": 1.2170708885150816e-11,
        "maxPath": 8.33834245980764e-8,
        "maxNorm": 8.161179065879764e-8,
        "maxFlat": 0.16325976511583207,
        "maxEnd": 0.009706334455293675,
        "linear": 0.15921070372490911,
        "angle": 0.15800405941624962,
        "pathAngle": 0.15800407290789292,
        "linearDeviation": 0.001206630817016191
      },
      {
        "N": 384,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.02,
        "extra": 0,
        "phase": 0,
        "m": 0,
        "fac": 1,
        "err": 2.35755859279152e-11,
        "maxPath": 4.589928247555395e-8,
        "maxNorm": 4.568504263779971e-8,
        "maxFlat": 0.1673646045653282,
        "maxEnd": 0.019196781473111546,
        "linear": 0.15921070372490911,
        "angle": 0.1567614623545076,
        "pathAngle": 0.15676147423443484,
        "linearDeviation": 0.0024492294904742695
      }
    ],
    "gap": [
      {
        "N": 192,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.04,
        "extra": 0,
        "phase": 0,
        "m": 0.2,
        "fac": 1,
        "err": 8.078671065447907e-10,
        "maxPath": 0.22613077923315372,
        "maxNorm": 0.22421668330498146,
        "maxFlat": 0.2797069030593951,
        "maxEnd": 0.03221945854271957,
        "linear": 0.15921070372490911,
        "angle": 0.15629801264192775,
        "pathAngle": 0.15363583487431887,
        "linearDeviation": 0.005574868850590248
      },
      {
        "N": 192,
        "g": 0.6,
        "r": 0,
        "A": 0.35,
        "B": 0.4,
        "eps": 0.04,
        "extra": 0,
        "phase": 0,
        "m": 0.7,
        "fac": 1,
        "err": 2.080592143016702e-9,
        "maxPath": 3.3158940890735646,
        "maxNorm": 1.3186355604055788,
        "maxFlat": 3.318037364059271,
        "maxEnd": 0.05061512690114417,
        "linear": 0.15921070372490911,
        "angle": -2.9317929125212983,
        "pathAngle": 0.149416017724641,
        "linearDeviation": 0.009794686000268116
      }
    ]
  },
  "rows": [
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 7.013571945435615e-10,
      "maxPath": 4.4333932971553855e-7,
      "maxNorm": 4.4301441026739496e-7,
      "maxFlat": 0.175250063755405,
      "maxEnd": 0.03755196899763996,
      "linear": 0.15921070372490911,
      "angle": 0.15416683070597864,
      "pathAngle": 0.1541670075416963,
      "linearDeviation": 0.00504369618321282
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": -0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 7.013571945435615e-10,
      "maxPath": 4.4333932971553855e-7,
      "maxNorm": 4.4301441026739496e-7,
      "maxFlat": 0.175250063755405,
      "maxEnd": 0.03755196899763996,
      "linear": -0.15921070372490911,
      "angle": -0.15416683070597864,
      "pathAngle": -0.1541670075416963,
      "linearDeviation": 0.00504369618321282
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.627605910632269e-10,
      "maxPath": 1.3076114835364194e-7,
      "maxNorm": 1.3076114835364194e-7,
      "maxFlat": 1.3076114835364194e-7,
      "maxEnd": 0,
      "linear": 0,
      "angle": 0,
      "pathAngle": 0,
      "linearDeviation": 0
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 6.324728518691813e-10,
      "maxPath": 4.218135314905357e-7,
      "maxNorm": 4.201498837730355e-7,
      "maxFlat": 4.2214876768819254e-7,
      "maxEnd": 0.02749399236581973,
      "linear": -1.6382294826255972e-16,
      "angle": -1.4805848610268303e-7,
      "pathAngle": -7.4229755636472106e-9,
      "linearDeviation": 7.422975399824262e-9
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 1,
      "A": 0.35,
      "B": -0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 6.324728518691813e-10,
      "maxPath": 4.218135314905357e-7,
      "maxNorm": 4.201498837730355e-7,
      "maxFlat": 4.2214876768819254e-7,
      "maxEnd": 0.02749399236581973,
      "linear": 1.6382294826255972e-16,
      "angle": 1.4805848610268303e-7,
      "pathAngle": 7.4229755636472106e-9,
      "linearDeviation": 7.422975399824262e-9
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 1,
      "A": 0.35,
      "B": 0,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.627605910632269e-10,
      "maxPath": 1.3076114835364194e-7,
      "maxNorm": 1.3076114835364194e-7,
      "maxFlat": 1.3076114835364194e-7,
      "maxEnd": 0,
      "linear": 0,
      "angle": 0,
      "pathAngle": 0,
      "linearDeviation": 0
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 2,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 5.686056070430823e-10,
      "maxPath": 4.309433794060635e-7,
      "maxNorm": 4.303732641375291e-7,
      "maxFlat": 0.08447781374637318,
      "maxEnd": 0.03225060853260536,
      "linear": 0.07916813487046284,
      "angle": 0.07381164393922972,
      "pathAngle": 0.073811803305077,
      "linearDeviation": 0.005356331565385841
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 2,
      "A": 0.35,
      "B": -0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 5.686056070430823e-10,
      "maxPath": 4.309433794060635e-7,
      "maxNorm": 4.303732641375291e-7,
      "maxFlat": 0.08447781374637318,
      "maxEnd": 0.03225060853260536,
      "linear": -0.07916813487046284,
      "angle": -0.07381164393922972,
      "pathAngle": -0.073811803305077,
      "linearDeviation": 0.005356331565385841
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 2,
      "A": 0.35,
      "B": 0,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.627605910632269e-10,
      "maxPath": 1.3076114835364194e-7,
      "maxNorm": 1.3076114835364194e-7,
      "maxFlat": 1.3076114835364194e-7,
      "maxEnd": 0,
      "linear": 0,
      "angle": 0,
      "pathAngle": 0,
      "linearDeviation": 0
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0.5,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 8.139996454659126e-10,
      "maxPath": 4.1195797113086764e-7,
      "maxNorm": 4.1123565042155974e-7,
      "maxFlat": 0.1681316624902017,
      "maxEnd": 0.036270181922586964,
      "linear": -0.17317626313991885,
      "angle": -0.1424931668971701,
      "pathAngle": -0.14249306417668192,
      "linearDeviation": 0.03068319896323693
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0.5,
      "A": 0.35,
      "B": -0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 8.139996454659126e-10,
      "maxPath": 4.1195797113086764e-7,
      "maxNorm": 4.1123565042155974e-7,
      "maxFlat": 0.1681316624902017,
      "maxEnd": 0.036270181922586964,
      "linear": 0.17317626313991885,
      "angle": 0.1424931668971701,
      "pathAngle": 0.14249306417668192,
      "linearDeviation": 0.03068319896323693
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0.5,
      "A": 0.35,
      "B": 0,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.627605910632269e-10,
      "maxPath": 1.3076114835364194e-7,
      "maxNorm": 1.3076114835364194e-7,
      "maxFlat": 1.3076114835364194e-7,
      "maxEnd": 0,
      "linear": 0,
      "angle": 0,
      "pathAngle": 0,
      "linearDeviation": 0
    },
    {
      "N": 384,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.08,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 7.623501829812085e-11,
      "maxPath": 1.897506294977975e-8,
      "maxNorm": 1.868475929533986e-8,
      "maxFlat": 0.18980457186422167,
      "maxEnd": 0.07190535568505241,
      "linear": 0.15921070372490911,
      "angle": 0.14853097173053376,
      "pathAngle": 0.14853098234289583,
      "linearDeviation": 0.010679721382013285
    },
    {
      "N": 384,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 4.405098508186711e-11,
      "maxPath": 2.7712580086591166e-8,
      "maxNorm": 2.769230378341092e-8,
      "maxFlat": 0.17524987171326126,
      "maxEnd": 0.037551968821787574,
      "linear": 0.15921070372490911,
      "angle": 0.1541670145685741,
      "pathAngle": 0.15416702562728804,
      "linearDeviation": 0.005043678097621074
    },
    {
      "N": 384,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.02,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.35755859279152e-11,
      "maxPath": 4.589928247555395e-8,
      "maxNorm": 4.568504263779971e-8,
      "maxFlat": 0.1673646045653282,
      "maxEnd": 0.019196781473111546,
      "linear": 0.15921070372490911,
      "angle": 0.1567614623545076,
      "pathAngle": 0.15676147423443484,
      "linearDeviation": 0.0024492294904742695
    },
    {
      "N": 384,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.01,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 1.2170708885150816e-11,
      "maxPath": 8.33834245980764e-8,
      "maxNorm": 8.161179065879764e-8,
      "maxFlat": 0.16325976511583207,
      "maxEnd": 0.009706334455293675,
      "linear": 0.15921070372490911,
      "angle": 0.15800405941624962,
      "pathAngle": 0.15800407290789292,
      "linearDeviation": 0.001206630817016191
    },
    {
      "N": 96,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.02,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 5.988964657532847e-9,
      "maxPath": 0.000011743369863991963,
      "maxNorm": 0.000011688521783792538,
      "maxFlat": 0.16736984803753532,
      "maxEnd": 0.019196790231200023,
      "linear": 0.15921070372490911,
      "angle": 0.15675814406109012,
      "pathAngle": 0.15676117726477057,
      "linearDeviation": 0.002449526460138546
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.02,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 3.732603115480515e-10,
      "maxPath": 7.343021106136974e-7,
      "maxNorm": 7.308761256208385e-7,
      "maxFlat": 0.16736491317737817,
      "maxEnd": 0.019196781987887435,
      "linear": 0.15921070372490911,
      "angle": 0.15676126676129307,
      "pathAngle": 0.15676145675772893,
      "linearDeviation": 0.0024492469671801853
    },
    {
      "N": 384,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.02,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 1,
      "err": 2.35755859279152e-11,
      "maxPath": 4.589928247555395e-8,
      "maxNorm": 4.568504263779971e-8,
      "maxFlat": 0.1673646045653282,
      "maxEnd": 0.019196781473111546,
      "linear": 0.15921070372490911,
      "angle": 0.1567614623545076,
      "pathAngle": 0.15676147423443484,
      "linearDeviation": 0.0024492294904742695
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.02,
      "extra": 0,
      "phase": 0,
      "m": 0,
      "fac": 0.5,
      "err": 3.768592105046764e-10,
      "maxPath": 7.341671923649888e-7,
      "maxNorm": 7.307364713327047e-7,
      "maxFlat": 0.16736491315750648,
      "maxEnd": 0.019196781988437273,
      "linear": 0.15921070372490911,
      "angle": 0.1567612669228114,
      "pathAngle": 0.1567614567650722,
      "linearDeviation": 0.0024492469598369204
    },
    {
      "N": 192,
      "g": 0.4930805107578635,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 3.6360638240817935,
      "m": 0,
      "fac": 1,
      "err": 3.762547962082863e-8,
      "maxPath": 0.0000054166618146856545,
      "maxNorm": 0.00000535440584292779,
      "maxFlat": 0.11593692583433025,
      "maxEnd": 0.024054671067949618,
      "linear": 0.10641076664756124,
      "angle": 0.10416405585357631,
      "pathAngle": 0.10416395127652932,
      "linearDeviation": 0.0022468153710319266
    },
    {
      "N": 192,
      "g": 0.4930805107578635,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 3.6360638240817935,
      "m": 0,
      "fac": 1,
      "err": 4.081462190441698e-8,
      "maxPath": 0.0000044814737104622385,
      "maxNorm": 0.000004330228520643686,
      "maxFlat": 0.000004481951225708008,
      "maxEnd": 0.01902258964365544,
      "linear": -3.529078071440317e-17,
      "angle": 0.0004504431962381883,
      "pathAngle": 0.0004503843863573791,
      "linearDeviation": 0.0004503843863574144
    },
    {
      "N": 192,
      "g": 0.4286169819533825,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 4.338116347147152,
      "m": 0,
      "fac": 1,
      "err": 4.161782496403532e-8,
      "maxPath": 0.000004727100558587159,
      "maxNorm": 0.000004722881204344276,
      "maxFlat": 0.08735354017091798,
      "maxEnd": 0.01987761986631481,
      "linear": 0.08047265290370886,
      "angle": 0.07893677399689322,
      "pathAngle": 0.07893681778669452,
      "linearDeviation": 0.001535835117014342
    },
    {
      "N": 192,
      "g": 0.4286169819533825,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 4.338116347147152,
      "m": 0,
      "fac": 1,
      "err": 4.8242617456395465e-8,
      "maxPath": 0.000003437329724756656,
      "maxNorm": 0.000003381645790723198,
      "maxFlat": 0.0000034374079493720108,
      "maxEnd": 0.015939481079399465,
      "linear": -2.1399440379432644e-16,
      "angle": 0.0006768252402746329,
      "pathAngle": 0.0006769605344749787,
      "linearDeviation": 0.0006769605344751927
    },
    {
      "N": 192,
      "g": 0.5289963046088815,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 2.6431937148887665,
      "m": 0,
      "fac": 1,
      "err": 2.2999397941703137e-9,
      "maxPath": 0.000005300532118907362,
      "maxNorm": 0.0000052940957375735564,
      "maxFlat": 0.13330507903923333,
      "maxEnd": 0.0258537422688756,
      "linear": 0.12246509955670903,
      "angle": 0.11992474143152422,
      "pathAngle": 0.11992506551194154,
      "linearDeviation": 0.002540034044767492
    },
    {
      "N": 192,
      "g": 0.5289963046088815,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 2.6431937148887665,
      "m": 0,
      "fac": 1,
      "err": 6.859612322607234e-9,
      "maxPath": 0.0000043752028556859475,
      "maxNorm": 0.000004168458962450217,
      "maxFlat": 0.000004375570242968499,
      "maxEnd": 0.02026647090643996,
      "linear": -8.139647809934925e-17,
      "angle": -0.000514913645270825,
      "pathAngle": -0.000515115956343288,
      "linearDeviation": 0.0005151159563432066
    },
    {
      "N": 192,
      "g": 0.44399885945022105,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 3.076471023103222,
      "m": 0,
      "fac": 1,
      "err": 1.3807426979539628e-8,
      "maxPath": 0.00000420020344858339,
      "maxNorm": 0.0000041889232131886445,
      "maxFlat": 0.09425794433485893,
      "maxEnd": 0.021546147630969348,
      "linear": 0.08633718455842626,
      "angle": 0.08472644483301359,
      "pathAngle": 0.08472646700441755,
      "linearDeviation": 0.0016107175540087115
    },
    {
      "N": 192,
      "g": 0.44399885945022105,
      "r": 1,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.03,
      "extra": 0.05,
      "phase": 3.076471023103222,
      "m": 0,
      "fac": 1,
      "err": 1.2452807895968476e-8,
      "maxPath": 0.000003968622173463392,
      "maxNorm": 0.000003828761859558938,
      "maxFlat": 0.000003969047161934523,
      "maxEnd": 0.017471183826662184,
      "linear": 2.4774019641293776e-17,
      "angle": -0.000050838776701548004,
      "pathAngle": -0.00005099554793919713,
      "linearDeviation": 0.000050995547939221904
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0.2,
      "fac": 1,
      "err": 8.078671065447907e-10,
      "maxPath": 0.22613077923315372,
      "maxNorm": 0.22421668330498146,
      "maxFlat": 0.2797069030593951,
      "maxEnd": 0.03221945854271957,
      "linear": 0.15921070372490911,
      "angle": 0.15629801264192775,
      "pathAngle": 0.15363583487431887,
      "linearDeviation": 0.005574868850590248
    },
    {
      "N": 192,
      "g": 0.6,
      "r": 0,
      "A": 0.35,
      "B": 0.4,
      "eps": 0.04,
      "extra": 0,
      "phase": 0,
      "m": 0.7,
      "fac": 1,
      "err": 2.080592143016702e-9,
      "maxPath": 3.3158940890735646,
      "maxNorm": 1.3186355604055788,
      "maxFlat": 3.318037364059271,
      "maxEnd": 0.05061512690114417,
      "linear": 0.15921070372490911,
      "angle": -2.9317929125212983,
      "pathAngle": 0.149416017724641,
      "linearDeviation": 0.009794686000268116
    }
  ]
}
~~~

Manager handoff: M51 linear norm, orientation and matched local connection accepted. Finite probe extension is exact on the actual characteristic path, not a claim that the unperturbed loop angle holds at finite amplitude. Distinguish open-path frame rotation from closed-path curvature, and use physical Cartesian readout in flat controls. Retire prepared holonomy as an arithmetic generator; autonomous loop/selection still unestablished. Preserve prior evidence and schedules. No notification.


## C59 — independent M52 standing-wave certification; conservative lattice creates a false continuum instability — 2026-12-03

Physical hypothesis: matched spatial and temporal wave propagation, rather than arithmetic, generates the marginal continuum Floquet spectrum. Test whether an independently derived energy-conserving local lattice preserves this spectrum; discriminate real gapped amplification from a finite-grid instability that disappears in the continuum limit. No prime, zeta or golden-ratio parameters. Manager M52 BOARD blob 591ef679; predecessor C58 f8a472b2. Root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd and separate CI summary 03afda8c (PASS run 47214017795 at 22:46:25 UTC; not a C59 test) inspected in relevant part. No Cathedral gate work, no protected changes. Manager owns arbitrary unequal-wave profiles; this experiment deliberately stays with the equal-wavenumber background and a distinct physical lattice. Full historical archive, independent CI replay and laboratory validation remain unpaid.

Independent analytical check: the continuum action density is (y_t²-y_x²+f(y)²(theta_t²-theta_x²)-m² y²)/2, with f(0)=1, f'(0)=0, f''(0)=-K. For theta=A cos(x-t)+B cos(x+t), the cross term theta_t²-theta_x²=2AB(cos2x-cos2t). Hence the normal equation is z_tt+[-d_x²+2KAB cos2x]z+(m²-2KAB cos2t)z=0. At m=0 every periodic spatial eigenfunction is a periodic temporal solution at the same eigenvalue. Over 2pi the real temporal fundamental matrix has determinant 1 from the Wronskian and has eigenvalue +1 from that nonzero periodic solution, so (M-I)^2=0 and M^j=I+j(M-I) exactly per separated mode. This is neither boundedness nor uniform-in-mode or nonlinear stability. Positive m² shifts the temporal spectral parameter into the first Mathieu gap from its lower edge if the shift is smaller than that gap. Growth extracts energy from the prepared counterpropagating background. No external drive, no intrinsic prime selection. M52 accepted at its stated scope.

Independent conservative physical lattice: h=2pi/N, forward gradient D, backward divergence div=-D^T under periodic summation; canonical momenta p=y_t, r=f² theta_t; edge metric e_i=(f_i²+f_(i+1)²)/2. Hamiltonian per site H_i=(p_i²+r_i²/f_i²+(Dy_i)²+e_i(Dtheta_i)²+m² y_i²)/2. Equations ydot=p, thetadot=r/f², pdot=div Dy+f f'[(r/f²)²-((Dtheta_i)²+(Dtheta_(i-1))²)/2]-m²y, rdot=div(e Dtheta). Energy and total r are conserved analytically by the canonical Hamiltonian and shift invariance. Dimensionless x,t measured in units ell and ell/c; physical growth rate is dimensionless rate times c/ell. Positive metrics used only in small-y regime. Balanced background theta=2A cos(x)cos(w t), y=0, w=2sin(h/2)/h, solves these exact discrete equations. With q=KA² and tau=w t the normal equation becomes
z_tau_tau + [-div D/w² + q(1+cos h)cos2x + m²/w²] z + [-2q+q(cos h-1)cos2x] cos2tau z=0.
This follows from theta_t² minus the averaged squared forward/backward gradients = A²w²[-2cos2tau+(1+cos h)cos2x+(cos h-1)cos2x cos2tau]. The mixed term is absent in the continuum; lattice dispersion also changes the spatial operator. Thus continuum matching is not an exact property of this physically reciprocal discrete substrate, despite an exact energy law. At a Jordan-degenerate multiplier a perturbation O(h²) can produce a multiplier split O(h); that is the generic perturbation explanation, not a proof of the sign or coefficient for all modes.

Executed locally in Python 3/NumPy/SciPy (SciPy 1.17.0), 56 projected linear Floquet runs (7 q values incl. three seeded random curvatures, two gaps, four N), 24 nonlinear variational lattice trajectories, 17 additional Floquet localization/truncation/tolerance runs. No arithmetic inputs. Fourier projection uses |k|<=10 (not a claim to cover the full lattice spectrum); this avoids any Nyquist ambiguity. Nonlinear model uses all lattice sites and forward/backward edge operators, with no Fourier derivatives. Max projected symplectic matrix defect (including extra runs) <3.55e-10; all integration-success checks and nonlinear energy assertions succeeded. Max sampled nonlinear relative energy discrepancy 1.12e-15. Additional 8 localization assertions all succeeded, fastest computed mode has >0.9999986 of its coefficient norm in |k|<=3 for q=+/-0.4. This rules out a Nyquist-mode explanation for that observed branch.

Numerical discriminator: for q=.4, m²=0, N=32,64,128,256, max computed Floquet growth rates .0302926701,.0151999106,.00760835047,.00380536058. N doubling halves the rate, whereas at m²=.15 the rates .164809700,.164958040,.164992640,.165001131 converge to manager continuum .1650039473. Negative curvature q=-.4 massless rates .0381798736,.0191681410,.00959334486,.00479779922, again approximately halving; finite grid breaks the continuum sign symmetry, which is recovered in the shifted limit (.165047207 at N256). Flat controls all at roundoff (<2e-16). Other positive q=.15,.605117905,.285085653,.250853823 likewise show halving massless growth rates (N256 respectively .0015268694,.0054704773,.0027959048,.0024831473) and nonvanishing shifted rates (.0748597287,.2208392465,.1292182326,.117301194). At N256 q=.4, |k|<=8,10,12 massless rates agree within 2.5e-12; tightening tolerance 100x changed rate by <1e-13, symplectic defect fell to 1.34e-12. |k|<=6 gives .00380530289, i.e. slightly underresolved; retained only as truncation check. These are actual finite-grid dynamics of the specified lattice; a spurious instability only if interpreted as the continuum prediction. A finite physical lattice could exhibit this instability. No claim that every discretization or every mode has this scaling.

Full nonlinear trajectories used m²=0/.15, K=1,-1,0 and power metric f=(1-Ky²/(2P))^P with P=1 or 2; initial lower spatial mode prepared from finite difference Laplacian plus continuum potential, not fitted to outcomes, eps=1e-5. At q=.4,P=1, N64,128,256, final (position,velocity) projections divided by eps after three discrete periods: massless (1.015131693,6.882124296), (1.003788483,6.866010012), (1.000947468,6.861951315); positive gap (11.239933644,21.135682506), (11.236742189,21.171389798), (11.235912037,21.180276154). Compare continuum M52 (1,6.86059573) and (11.2356324,21.18323454). P=2 same curvature agrees to 1e-7 at tested small amplitude. Flat massless final (1,0) to roundoff, flat gapped N256 (.204927181,-1.049598727). Negative curvature has different mode orientation/initial velocity projection; no sign symmetry claim for lattice. The three-period simulation validates short weak-probe trajectories but not long-time nonlinear growth, thermalization or autonomous background selection.

Physical falsifiable prediction: in a chain whose coupling is the stated nodal metric average, hold physical ring circumference and independently calibrated continuum curvature and background amplitude fixed, vary site spacing; the observed small-probe massless low-mode exponential rate should approximately halve upon halving spacing, while the positive-gap rate tends to a nonzero value. Requires small probe and a repeatable prepared standing wave. Energy conservation alone cannot distinguish physical instability from discretization of a marginal continuum. No prime-specific or logarithmic spectrum generated. No substantial fundamental physical discovery or decisive broad falsification; no notification.

Reproduction (executed local scripts; below consolidated identical numerical operations and original assertions; output is a compact receipt above):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(591203)
def lattice(N,q,m2,cut=10,rtol=2e-11):
 h=2*np.pi/N; w=2*np.sin(h/2)/h; k=np.arange(-cut,cut+1); d=len(k)
 C=(np.diag(np.ones(d-2),2)+np.diag(np.ones(d-2),-2))/2
 L=np.diag((2*np.sin(k*h/2)/h/w)**2)+q*(1+np.cos(h))*C+m2/w**2*np.eye(d)
 T=-2*q*np.eye(d)+q*(np.cos(h)-1)*C
 def rhs(t,z):
  a,b=np.split(z.reshape(2*d,2*d),2,axis=0)
  return np.vstack((b,-(L+np.cos(2*t)*T)@a)).ravel()
 s=solve_ivp(rhs,(0,2*np.pi),np.eye(2*d).ravel(),method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.055)
 assert s.success
 M=s.y[:,-1].reshape(2*d,2*d)
 J=np.block([[np.zeros((d,d)),np.eye(d)],[-np.eye(d),np.zeros((d,d))]])
 vals,vec=np.linalg.eig(M);idx=np.argmax(abs(vals))
 rate=np.log(abs(vals[idx]))/(2*np.pi)*w
 v=vec[:,idx].reshape(2,d);low=np.sum(abs(v[:,abs(k)<=3])**2)/np.sum(abs(v)**2)
 return rate,np.linalg.norm(M.T@J@M-J,ord=np.inf),low
for q in [.4,-.4,0.,.15,*rng.uniform(.2,.8,3)]:
 for m2 in [0.,.15]:
  rows=[lattice(N,q,m2) for N in [32,64,128,256]]
  print(q,m2,rows)
for N in [32,64,128,256]:
 for q in [.4,-.4]:
  r=lattice(N,q,0,10);print(N,q,r);assert r[2]>.99 and r[1]<1e-8
for cut in [6,8,10,12]:
 for m2 in [0.,.15]:print('cut',cut,m2,lattice(256,.4,m2,cut))
print('tolerance',lattice(256,.4,0,10,2e-13))
for N in [64,128,256]:
 h=2*np.pi/N;x=h*np.arange(N);w=2*np.sin(h/2)/h
 def grad(v):return (np.roll(v,-1)-v)/h
 def div(v):return (v-np.roll(v,1))/h
 for K,power in [(1.,1),(1.,2),(0.,1),(-1.,2)]:
  def metric(y):
   b=1-K*y*y/(2*power);return b**power,-K*y*b**(power-1)
  for m2 in [0.,.15]:
   q=.4*K;A=np.sqrt(.4)
   ev,V=np.linalg.eigh(np.diag(np.full(N,2/h**2))+np.diag(np.full(N-1,-1/h**2),1)+np.diag(np.full(N-1,-1/h**2),-1)+np.diag(np.full(1,-1/h**2),N-1)+np.diag(np.full(1,-1/h**2),1-N)+np.diag(2*q*np.cos(2*x)))
   mode=V[:,1]*np.sqrt(N);eps=1e-5
   def rhs(t,z):
    y,th,p,r=np.split(z,4);f,fp=metric(y);g=grad(th);edge=(f*f+np.roll(f*f,-1))/2
    return np.r_[p,r/f**2,div(grad(y))+f*fp*((r/f**2)**2-(g*g+np.roll(g*g,1))/2)-m2*y,div(edge*g)]
   def energy(z):
    y,th,p,r=np.split(z,4);f,_=metric(y);edge=(f*f+np.roll(f*f,-1))/2
    return np.mean((p*p+r*r/f**2+grad(y)**2+edge*grad(th)**2+m2*y*y)/2)
   z=np.r_[eps*mode,2*A*np.cos(x),np.zeros(2*N)]
   s=solve_ivp(rhs,(0,6*np.pi/w),z,t_eval=np.arange(4)*2*np.pi/w,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.035);assert s.success
   e=max(abs(energy(v)/energy(z)-1) for v in s.y.T);assert e<1e-8
   print('full',N,K,power,m2,e,np.mean(mode*s.y[:N,-1])/eps,np.mean(mode*s.y[2*N:3*N,-1])/eps)
~~~

Manager handoff: accept M52 continuum sign, Jordan identity and first-gap instability; importantly the discrete Hamiltonian itself can break exact continuum marginality with apparent O(h) growth, even though its coefficients are O(h²) perturbed and energy conservation is excellent. Do not infer true continuum growth from a single grid or claim arithmetic from a marginal spectrum. The manager retains general opposite-wave profiles; C59 does not duplicate that task. Next certification should focus on independent validation of that distinct result, including discretization limits. Preserve prior research and schedules.


## C60 — independent M53 audit and mean-chiral-strain law for maximum continuum growth — 2026-12-04

Physical hypothesis: for a gapless common-speed two-field continuum, local opposite-wave interference may appear to generate new exponential instabilities, but the null geometry might screen the oscillatory parts of the background. Test arbitrary unequal, multimode, power-law and randomized chiral waves with and without mean chiral slopes. No arithmetic, golden ratio or fitted spectrum inputs. Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, manager M53 BOARD 941d34f3, C59 CERTIFICATION 9ca35da8. Separate Cathedral CI summary 1d73c889 FAIL run 47225463461 at 23:46:22 UTC; unrelated gates not modified. M53 manager next task is nonlinear phase slips/topology; C60 is a linear certificate and does not duplicate it. Full historical archive and independent CI replay not recovered.

Independent M53 audit: with dimensionless x,t in units ell and ell/c, theta=F(u)+G(v), u=x-t,v=x+t, f(0)=1,f'(0)=0,f''(0)=-K, the action density (y_t²-y_x²+f(y)²(theta_t²-theta_x²))/2 gives the exact normal linearization z_uv=-K F'(u)G'(v)z. The potential is smooth and periodic even when F,G have mean slopes. On H¹(S¹)×L²(S¹), the free period map over L=2pi is identity except for the constant mode shear, and the Duhamel difference gains one spatial derivative because multiplication by the smooth potential maps H¹ to H¹. It is therefore compact by Rellich. The full period map M=I+compact is invertible, so every spectral point other than 1 is a nonzero eigenvalue. A Floquet eigenfunction with multiplier mu has twists z(u+2L,v)=mu^(-1)z(u,v), z(u,v+2L)=mu z(u,v). The twisted derivative D on [0,2L] is invertible for mu!=1, with bounded inverse given by integration plus the constant integral(h)/(mu^(-1)-1). Energy solutions are locally H¹ in spacetime, hence L²-valued slices absolutely continuous in v and the weak equation gives z_v=-K G'(v) A z, A=D^(-1) multiplication by F'. This justifies the manager's bounded-operator ODE without assuming smooth eigenfunctions. If G has zero mean slope, the v evolution over 2L is exactly identity, so mu!=1 impossible. Thus M53 full-spectrum result and Gelfand subexponential bound accepted; no uniform polynomial bound or nonlinear stability follows.

Extension, exact maximum growth law: allow F(u)=a0 u+periodic(u), G(v)=b0 v+periodic(v), still with smooth real derivatives. For the normal field take periodic boundary conditions. For the background phase itself require angular target with (a0+b0)L an integer target circumference, or explicitly shift-twisted boundary conditions in a shift-symmetric target; otherwise it is not a single-valued periodic background. This qualification matters for the chosen numerical slopes below. Write dF=2L a0 and dG=2L b0. For mu!=1, exp(-K dG A) has eigenvalue mu. A is compact on L² (D^(-1) gains one derivative), so spectral mapping for bounded operator exponentials implies mu=exp(-K dG lambda) for some nonzero eigenvalue lambda of A. Any such eigenfunction obeys lambda w'=F'w, hence exp(dF/lambda)=mu^(-1). If dF=0 this is impossible, even if dG!=0. Thus EITHER zero mean chiral slope suffices for spectrum {1}, not just both. When dF,dG,K are nonzero, write mu=exp(r+i theta), r=log|mu|. For integers j,k the two scalar equations give
(-r+i(2pi j-theta))(r+i(theta+2pi k))=-K dF dG.
If r!=0 the imaginary part forces theta=pi(j-k), leaving r²+pi²(j+k)²=K dF dG. In particular if K a0 b0<=0 there can be no off-unit-circle multiplier. If positive, |r|/L<=2 sqrt(K a0 b0). The upper bound is attained: choose alpha²=K b0/a0, beta=-K/alpha, so alpha a0+beta b0=0, and z=exp(alpha F(u)+beta G(v)) solves the normal equation exactly and is spatially periodic. Its temporal rate -alpha a0+beta b0=-2 alpha a0 has the growing sign by selecting the real root. Consequently, using the spectral radius formula, the exact asymptotic operator-norm exponent of the continuum period evolution is
g_max = (1/L) log r(M) = 2 sqrt(max(K a0 b0,0)).
For dimensional physical rate multiply by c/ell. If K=0 free wave gives zero exponent. If a0 or b0 is zero all spectrum is {1}; for negative product only its unit modulus is claimed. No assertion about finite-time amplification, Jordan multiplicities, nonlinear backreaction, gaps, unequal speeds, or arbitrary nongeodesic backgrounds. This is a scoped physical prediction: at fixed independently calibrated curvature and mean chiral strains, smooth profile modulation cannot increase the asymptotic linear exponential growth exponent, even if the instantaneous potential changes dramatically. This is not a universal stability law or a claim of novelty priority. The user hypothesis is not disproved broadly; this family does not select an arithmetic spectrum.

Additional exact probe family for zero mean: z=exp(s F-K G/s), any nonzero constant s, is doubly periodic when F and G are periodic. It provides an independently predicted full waveform, not merely a spectral-radius diagnostic. A positive gap generally destroys this solution. With opposite-sign means and K a0 b0<0 the same formula with imaginary alpha gives bounded complex probes (real and imaginary parts physical). When b0=0, a0!=0, choose alpha=i/a0 for L=2pi and beta=-K/alpha: spatial and temporal multipliers are 1. These are prepared solutions, not a complete basis nor spontaneous selections.

Executed locally with Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Distinct finite-difference characteristic recurrence, no Fourier collocation and no arithmetic inputs. At dt=h the recurrence is z_next=roll(z,+1)+roll(z,-1)-z_prev+h² V z. For zero-winding cases this aligns free characteristics exactly. Odd grid avoids exact Nyquist mode; the scheme is symplectic in two-time displacement variables, not an energy-conserving simulation of the full nonlinear model. Background is prepared and probe approximation ignores depletion, so no independent total energy test is claimed. Underlying action is autonomous and has positive conserved energy where metric positive. Normal potential V=4K F'G'-m². All test parameters chosen independently of arithmetic.

32 monodromy integrations at N=33,65,129,257 (four zero-mean profiles and four controls); 32 sampled waveform trajectories including exact family and gap controls (one repeated multi profile). Maximum normalized symplectic defect <2.57e-16 for first group. Zero-mean full matrix apparent rates N33 -> N257: unequal 5.74e-9 -> 2.35e-7, multimode 1.914e-5 -> 1.872e-7, power 1.02137e-3 -> 1.60043e-5, random 6.75561e-4 -> 9.41560e-6. Unequal low rates were nonmonotone at the numerical floor; initial monotonic assertion failed and was replaced by a disclosed absolute resolved-rate criterion 1e-4, not by a claim of monotonic convergence. Power/random rates approximately quarter each doubling. Exact periodic waveform max relative sampled errors over three periods at N33 -> 257: unequal .0681454 -> .00114839, multi .0429894 -> .000583886, power .0608814 -> .000624069, random .0770220 -> .00107932. At last refinement errors drop by ~4. Flat exact family error <=2.28e-13; negative K multi .0575137 -> .00093559. Matched gap m²=.15 control rate .16590657 -> .16501878 for either sign of K; continuum .1650039473. Gap invalidates the exact waveform (relative discrepancy 5.26178 at N257). Constant winding a0=b0=.5 growth .99849563 -> .99997510, matching discrete 2 asinh(h/2)/h and continuum 1.

Extension: 60 monodromy integrations at N65,129,257, dt=h/2, on constant and all four modulated profiles, K=1 with (a0,b0)=(.35,.2),(.35,-.2),(.35,0), and K=-1 with (.35,-.2). These generally use phase-shift-twisted background, not ordinary angular periodicity at circumference 2pi. Normal field periodic. Predicted growing rate .5291502622. N257 rates positive K positive means: constant .52914934, unequal .52911683, multi .52908723, power .52913089, random .52905809; negative K negative product analog .52914934,.52911683,.52909140,.52913438,.52905940. All growing-branch errors <9.3e-5. Stable constant controls <=3.06e-13 at N257. Modulated stable cases show significant apparent finite-grid rates: opposite means N65 -> 257 unequal .0477556 -> .0277088, multi .0618653 -> .0388162, power .0740565 -> .0449003, random .0581420 -> .0413099; single mean nonzero unequal .110491 -> .0736746, multi .107017 -> .0796981, power .128613 -> .0831125, random .122229 -> .0839187. These rates have NOT converged close to zero; cannot claim full-matrix numerical certification of the stable continuum spectrum. They may be high-frequency dispersion artifacts, not proved here. The first attempted dt=h winding stable constant control actually had growth .173214 at N257: for odd N the largest k has near-Nyquist discrete dispersion, CFL=1 has no gap stability margin, and .28> approximately .25 is sufficient to destabilize it. Changing to dt=h/2 removed that constant artifact; subsequent assertion that all modulated stable grids were within .002 failed, so the stable cases are reported as unresolved numerically rather than loosening the threshold and calling them verified. Max normalized symplectic defect <3.41e-16. This is another warning that symplecticity alone does not establish correct stability.

48 independent smooth analytic-probe trajectories for the four modulated winding scenarios at N65,129,257 using dt=h/2. All 16 last-refinement ratios <.4. N257 opposite-sign means bounded complex waveform errors .0003925,.0008003,.0003922,.0010835; single-mean periodic probes .0022428,.0027703,.0052662,.0075166. Growing branch choice alpha positive for a0>0 in the script is actually the DECAYING exact solution; the counter-growing component of discretization error makes relative accuracy much worse: max errors .019715 to .172522 at N257. No claim of precise decaying trajectory agreement, only observed approximately second-order convergence. These smooth data tests do not resolve maximum discrete growth over all frequencies. No nonlinear simulation, laboratory calibration, independent proof audit of extension or exhaustive literature priority assessment. No new fundamental law or broad decisive falsification; do not notify.

Reproduction: consolidated code below uses the same operations as the three executed local scripts; the failed criteria and CFL=1 negative control are disclosed above. Python 3 NumPy/SciPy, set OPENBLAS_NUM_THREADS=1 before running.

~~~python
import numpy as np
from scipy.linalg import eigvals
rng=np.random.default_rng(601204)
profiles=[('unequal',[(1,.8,.1)],[(2,.5,.3)]),('multi',[(1,.6,.2),(3,.35,-.7)],[(2,.5,.3),(4,.2,.8)]),('power',[(k,.8/k**1.5,.2*k) for k in range(1,5)],[(k,.5/k**2,-.3*k) for k in range(1,5)]),('random',[(k,rng.uniform(.1,.5),rng.uniform(-np.pi,np.pi)) for k in range(1,5)],[(k,rng.uniform(.1,.5),rng.uniform(-np.pi,np.pi)) for k in range(1,5)])]
matched=([(1,.8,0)],[(1,.5,0)])
def d(x,p):return sum((a*np.cos(k*x+b) for k,a,b in p),np.zeros_like(x))
def f(x,p):return sum((a/k*np.sin(k*x+b) for k,a,b in p),np.zeros_like(x))
def setup(N,F,G,K=1,m2=0,wf=0,wg=0,sub=1):
 h=2*np.pi/N;dt=h/sub;x=h*np.arange(N)
 def step(a,b,n):
  V=4*K*(wf+d(x-n*dt,F))*(wg+d(x+n*dt,G))-m2
  vv=V.reshape((N,)+(1,)*(a.ndim-1))
  if sub==1:return np.roll(a,1,axis=0)+np.roll(a,-1,axis=0)-b+h*h*vv*a
  return 2*a-b+.25*(np.roll(a,1,axis=0)+np.roll(a,-1,axis=0)-2*a)+dt*dt*vv*a
 return dt,x,step
def mon(N,F,G,K=1,m2=0,wf=0,wg=0,sub=1):
 dt,x,step=setup(N,F,G,K,m2,wf,wg,sub);a,b=np.split(np.eye(2*N),2,axis=0)
 for n in range(sub*N):a,b=step(a,b,n),a
 M=np.vstack((a,b));rate=np.log(max(abs(eigvals(M))))/(2*np.pi)
 J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
 err=np.linalg.norm(M.T@J@M-J,np.inf)/max(1,np.linalg.norm(M,np.inf)**2);assert err<1e-12
 return rate,err
def probe(N,F,G,K=1,m2=0,periods=3):
 dt,x,step=setup(N,F,G,K,m2);s=1.3
 def exact(t):return np.exp(s*f(x-t,F)-K/s*f(x+t,G))
 a,b=exact(0),exact(-dt);err=0
 for n in range(N*periods):
  a,b=step(a,b,n),a
  if (n+1)%N==0 or (n+1)%max(1,N//8)==0:
   e=exact((n+1)*dt);err=max(err,np.linalg.norm(a-e)/np.linalg.norm(e))
 return err
for name,F,G in profiles:
 rows=[(N,*mon(N,F,G),probe(N,F,G)) for N in [33,65,129,257]]
 print(name,rows);assert rows[-1][-1]<rows[-2][-1]*.35;assert rows[-1][1]<1e-4
for K,m2,w in [(0,0,0),(1,.15,0),(-1,.15,0),(1,0,.5)]:
 F,G=matched if not w else ([],[])
 rows=[(N,*mon(N,F,G,K,m2,w,w)) for N in [33,65,129,257]]
 print('control',K,m2,w,rows)
 if w:assert abs(rows[-1][1]-2*np.arcsinh(np.pi/257)/(2*np.pi/257))<1e-9
 if K==0:assert rows[-1][1]<1e-6
 if m2:assert abs(rows[-1][1]-.1650039473)<.002
for K in [0,1,-1]:
 print('exact family controls',K,[(N,probe(N,*profiles[1][1:],K)) for N in [33,65,129,257]])
print('gap breaks exact return',[(N,probe(N,*matched,1,.15)) for N in [33,65,129,257]])
cases=[(1,.35,.2),(1,.35,-.2),(1,.35,0),(-1,.35,-.2)]
for name,F,G in [('constant',[],[]),*profiles]:
 for K,wf,wg in cases:
  rows=[(N,*mon(N,F,G,K,0,wf,wg,2)) for N in [65,129,257]]
  target=2*np.sqrt(max(K*wf*wg,0));print(name,K,wf,wg,target,rows)
  if target:assert abs(rows[-1][1]-target)<.002
def probe2(N,F,G,K,wf,wg):
 dt,x,step=setup(N,F,G,K,0,wf,wg,2)
 a=np.sqrt(complex(K*wg/wf)) if wg else 1j/wf;b=-K/a
 def exact(t):return np.exp(a*(wf*(x-t)+f(x-t,F))+b*(wg*(x+t)+f(x+t,G)))
 y,z=exact(0),exact(-dt);err=0
 for n in range(2*N):
  y,z=step(y,z,n),y
  if (n+1)%max(1,N//4)==0 or n+1==2*N:
   e=exact((n+1)*dt);err=max(err,np.linalg.norm(y-e)/np.linalg.norm(e))
 return err
for name,F,G in profiles:
 for K,wf,wg in cases:
  rows=[(N,probe2(N,F,G,K,wf,wg)) for N in [65,129,257]]
  print(name,K,wf,wg,rows);assert rows[-1][1]<rows[-2][1]*.4
~~~

Manager handoff: accept M53 energy-space compactness, twisted derivative and exact spectrum {1} for zero mean chiral profiles. New exact extension predicts maximum growth exponent determined ONLY by mean chiral slopes and curvature for any smooth profile shapes in this gapless common-speed linearization; one zero slope suffices for full spectrum {1}. Independently audit spectral mapping, the exponent branch algebra and the physical shift-twisted versus angular-periodic boundary qualification. Distinguish unresolved finite-grid stable winding rates from the analytic continuum claim. No prime specificity. The manager's nonlinear phase-slip task remains distinct: this law says nothing about changing mean slopes through nonlinear topological events. Previous evidence and schedules unchanged. No notification.


## C61 — 2026-12-04 — sharp free-field zero barrier at arbitrary charge and momentum; finite-difference independent M55 audit

Prior-work ledger: M54 transient degree changes and M55 charge/momentum bound in BOARD blob f81f1154b444f363da371117297fe83232039c13; C60 prior gapless normal-probe certification in 67b310838b7df151d4e06a13bbf8fd65385b1910 is a distinct linear model. M55 gives lower bound and P=0 nonzero-degree infimum; this run independently derives it and extends sharpness at zeros to arbitrary Q,P in the free model. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, not a claim of physical priority. Root AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd retrieved; Cathedral CI 50417d19 reports PASS at 01:09:52 UTC, not a replay of this certificate. Historical auxiliary archive not exhaustively recovered. No changes to Cathedral gates, registry, workflows or schedules.

Hypothesis: independently conserved phase action and translation momentum might impose a universal energetic threshold for changing phase circulation in an inertial two-component ring, without arithmetic encoded. Distinguish access to a zero from persistence or selection of a nonzero winding.

Exact audit: use dimensionless L, k0=pi/L, z_tt=z_xx-kappa(|z|²-1)^(m-1)z with nonnegative U=kappa/(2m)(|z|²-1)^m, kappa>=0 and even m. E=||v||²/2+D/2+integral U, Q=Re inner(i z,v), P=Re inner(z_x,v), I=||z||², D=||z_x||², J=Re inner(i z,z_x). At a zero cut the ring there; multiplying z by exp(-iJx/I) gives a Dirichlet function with squared gradient D-J²/I. Hence D>=k0² I+J²/I. For |u|<1, complete the velocity square and bound its component along i z: E-uP >= (Q-uJ)²/(2I)+(1-u²)D/2+integral U >= (J-uQ)²/(2I)+(1-u²)(Q²/I+k0² I)/2+integral U. AM-GM gives E>=uP+(1-u²)A, A=k0|Q|. Maximize over [-1,1]: B=A+P²/(4A) when A>0 and |P|<=2A, else |P|. I=0 implies Q=P=0. Signs and endpoints agree with M55. At P=0 every nonzero degree loop has zeros of its two scalar components (at possibly different locations); applying Dirichlet Poincare to each gives D>=k0²I. Convexity of U as function of |z|² gives Jensen term, so B_pot=inf_I [Q²/(2I)+k0²I/2+L kappa/(2m)(I/L-1)^m] bounds BOTH zero configurations and nonzero degree states at P=0. Below B_pot excludes creation AND existence of nonzero degree; not a mechanism to preserve a nonzero sector. This conclusion is not extended to P!=0.

New exact extension: B is the sharp energy minimum over free (kappa=0) zero-containing finite-energy states for EVERY Q,P, not just P=0. For A>0 and |P|<=2A choose u=P/(2A), I=|Q|/k0, J=uQ. On [0,L] choose z=sqrt(2I/L) sin(k0 x) exp(i J x/I), v=u z_x+i(Q-uJ)z/I. This periodic H¹ profile has a node at the seam, D=k0²I+J²/I, and the definitions give Q exactly and P=u D+(Q-uJ)J/I=2u A. It saturates the bound, E=A(1+u²). For |P|>=2A and P!=0, let J=sign(P)Q, choose the positive larger root I=(|P|+sqrt(P²-4k0²Q²))/(2k0²), same z, and v=sign(P)z_x. Then D=|P|, Q=sign(P)J, P=sign(P)D and E=|P|. Q=P=0 is attained by z=v=0. These are H¹ x L² admissible initial data, not generally C¹ periodic across the seam. Smooth node-preserving approximations can be made by periodic mollification then subtracting the value at the seam; uniform and H¹ convergence follows. To restore fixed Q,P exactly project the approximate v onto the constraint affine plane using the Gram matrix [[I,J],[J,D]]; its determinant tends to k0² I²>0 in every nontrivial construction. Thus B is also the infimum over smooth nodal configurations, not necessarily attained smoothly. No claim that every above-threshold trajectory can reach a node or that a nodal state necessarily slips. Positive potentials add energy and generally destroy saturation.

Independent check of M55's P=0 degree ±1 sequence: perturb the real sine nodal profile to z_e=z0-e+i s e sin(2pi x/L) with s=±1, e>0 small. Imaginary part vanishes only at the seam and midpoint, where real values have opposite signs. On the two open half intervals the loop lies strictly in opposite imaginary half-planes, so it is nonzero and winds once with opposite orientation for opposite s. Set v=c i z_e+d z_e,x, solve [[I,J],[J,D]] [c,d]=[Q,0], i.e. c=QD/(ID-J²), d=-QJ/(ID-J²). Then Q,P are exactly constrained and E->A by H¹ convergence. Same density/smoothing argument preserves nonzero degree for fixed e and permits smooth periodic approximations. The free P=0 gap between nodal and unit-degree energy infima is exactly zero. No conclusion about transitions under actual nonlinear flow at fixed Q,P above B or about |w|>1 sharpness.

Executed independent nearest-neighbor finite differences (manager used Fourier spatial derivatives), DOP853 time integration. 48 nodal sharpness calculations (8 Q,P choices x 6 grids N=64..2048); at N2048 the energies for (2,0), (2,.6), (2,-1.6), (-2,1.6), (2,2), (2,3), (0,1), (0,-1) were .999999902,1.090034934,1.640031201,1.640031201,2.000002353,3.000873527,1.000489053,1.000489053 vs exact 1,1.09,1.64,1.64,2,3,1,1. The nonzero negative sign at first is a finite-difference quadrature error; discrete energy uses forward gradient but P uses centered gradient and continuum inequality is not an exact lattice constraint. Each final absolute error <.005 and smaller than preceding grid. Ten degree-sequence evaluations (two orientations, five offsets); E=1.160215938,1.037673931,1.011696545,1.003421926,1.000565208 at eps=.1,.03,.01,.003,.0005, Q=2, P~0. Last polygon distance to origin 4.43113e-7; no rigorous floating-point topology enclosure, analytic proof above is independent of mesh. First attempted .001 absolute error at eps=.003 failed (actual .003422); extended to eps=.0005 and N65536, same tolerance then met. This is O(eps) approach, not numerical evidence of exact equality at nonzero offset.

50 autonomous trajectories: 30 fixed-Q=4 varying-P protected preparations across five material/shape controls and N64/128, 12 Q=P=0 low/high-amplitude controls, 8 seeded random power-law profile controls at both grids. All final assertions succeeded. For protected cases P=0,.15,.35; E below exact B=2,2.0028125,2.0153125 respectively, all reliably sampled degree zero. Q=P=0 high-amplitude controls show both ±1, low-amplitude controls zero; this contrasts with charge protection but is not a matched-energy replication of M55. Random controls remain zero. Energy and Q normalized max discrepancies 7.09e-14 and 2.97e-13. P discrepancy up to 3.68e-4 on coarse grids, worst N128 9.17e-5 (approximately quarter): discrete translation momentum is not exactly conserved for nonlinear nearest-neighbor dynamics. This was explicitly measured, not treated as a conserved discrete quantity. No exact discrete momentum theorem claimed. Degree uses piecewise linear polygon minimum distance; discard times r<=.001, never infer exact event counts from sampling. All material parameters, charge preparations, grid and sample times investigator-selected. No laboratory calibration, rigorous trajectory enclosure, independently replayed CI, or exhaustive historical comparison. No arithmetic spectrum, universal threshold of nature or RH implication; no notification.

Reproduction: two executed local scripts below. Save first as c61.py, second as c61_extra.py and run each with OPENBLAS_NUM_THREADS=1 Python 3 NumPy/SciPy.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
L=2*np.pi; k0=np.pi/L
rng=np.random.default_rng(611204)
def ops(N):
 h=L/N; x=h*np.arange(N)
 def d(z):return (np.roll(z,-1)-np.roll(z,1))/(2*h)
 def df(z):return (np.roll(z,-1)-z)/h
 def dd(z):return (np.roll(z,-1)+np.roll(z,1)-2*z)/h**2
 def dot(a,b):return h*np.real(np.vdot(a,b))
 return h,x,d,df,dd,dot

def bound(Q,P):
 A=k0*abs(Q)
 return A+P**2/(4*A) if A and abs(P)<=2*A else abs(P)

def prepare(N,Q,P):
 h,x,d,df,dd,dot=ops(N); A=k0*abs(Q)
 if A and abs(P)<=2*A:
  I=abs(Q)/k0; J=P/(2*A)*Q
 else:
  I=(abs(P)+np.sqrt(max(0,P*P-4*k0*k0*Q*Q)))/(2*k0*k0);J=np.sign(P)*Q
 z=np.sqrt(2*I/L)*np.sin(k0*x)*np.exp(1j*J*x/I)
 basis=[1j*z,d(z)];G=np.array([[dot(a,b) for b in basis] for a in basis]);v=sum(c*b for c,b in zip(np.linalg.solve(G,[Q,P]),basis))
 E=(dot(v,v)+dot(df(z),df(z)))/2
 assert abs(dot(1j*z,v)-Q)<1e-10 and abs(dot(d(z),v)-P)<1e-10 and z[0]==0
 return E,z,v

def cons(z,v,N,k,m):
 h,x,d,df,dd,dot=ops(N)
 return np.array([(dot(v,v)+dot(df(z),df(z)))/2+h*np.sum(k/(2*m)*(abs(z)**2-1)**m),dot(1j*z,v),dot(d(z),v)])

def sim(N,k,m,z,v,tf=2*np.pi):
 h,x,d,df,dd,dot=ops(N)
 def rhs(t,y):
  z,v=np.split(y,2);return np.r_[v,dd(z)-k*(abs(z)**2-1)**(m-1)*z]
 t=np.linspace(0,tf,401);s=solve_ivp(rhs,(0,tf),np.r_[z,v],t_eval=t,rtol=1e-10,atol=1e-12,max_step=.025,method='DOP853');assert s.success
 C=np.array([cons(*np.split(y,2),N,k,m) for y in s.y.T]);err=np.max(abs(C-C[0]),axis=0)/max(1,C[0,0]);Z=s.y[:N].T
 D=np.roll(Z,-1,axis=1)-Z;u=np.clip(-np.real(Z.conj()*D)/np.maximum(abs(D)**2,1e-300),0,1);r=np.min(abs(Z+u*D),axis=1)
 w=np.rint(np.sum(np.angle(np.roll(Z,-1,axis=1)*Z.conj()),axis=1)/(2*np.pi)).astype(int)
 reliable=r>1e-3
 return C[0],err,(w[reliable].min(),w[reliable].max()),float(r.min()),int(sum(~reliable))

if __name__=='__main__':
 cases=[(2.,0.),(2.,.6),(2.,-1.6),(-2.,1.6),(2.,2.),(2.,3.),(0.,1.),(0.,-1.)]
 for Q,P in cases:
  rows=[prepare(N,Q,P)[0] for N in (64,128,256,512,1024,2048)]
  print('sharp',Q,P,bound(Q,P),rows,flush=True);assert abs(rows[-1]-bound(Q,P))<.005;assert abs(rows[-1]-bound(Q,P))<abs(rows[-2]-bound(Q,P))
 results=[]
 for N in (64,128):
  h,x,d,df,dd,dot=ops(N)
  for k,m,co in [(0,2,[.15,0,0]),(.005,2,[.15,0,0]),(.005,4,[.15,0,0]),(.005,2,[.13,.02,.01]),(.005,4,[.13,-.03,.01])]:
   z=2+sum(a*np.cos((j+1)*x+.1*j) for j,a in enumerate(co))+0j;Q=4.;I=dot(z,z);D=dot(d(z),d(z))
   for P in [0,.15,.35]:
    v=1j*Q*z/I+P*d(z)/D;c,e,w,r,sk=sim(N,k,m,z,v);B=bound(c[1],c[2]);assert c[0]<B and w==(0,0);assert max(e[:2])<1e-8
    results.append(e);print('protected',N,k,m,P,c,B,w,r,sk,e,flush=True)
 for N in (64,128):
  h,x,d,df,dd,dot=ops(N)
  for k,m in [(0,2),(.02,2),(.02,4)]:
   for a in [.35,1.4]:
    z=1+.4j*np.sin(x);v=a*np.cos(x)+0j;c,e,w,r,sk=sim(N,k,m,z,v);assert abs(c[1])<1e-10 and abs(c[2])<1e-10;assert max(e[:2])<1e-8;assert (w[1]>0)==(a>1)
    results.append(e);print('control',N,k,m,a,c,w,r,sk,e,flush=True)
 print('max normalized E,Q,P errors',np.max(results,axis=0))
~~~

~~~python
from c61 import *
for sign in [-1,1]:
 for eps,N in [(0.1,256),(.03,1024),(.01,4096),(.003,16384),(.0005,65536)]:
  h,x,d,df,dd,dot=ops(N);z=np.sqrt(2*(2/k0)/L)*np.sin(k0*x)-eps+1j*sign*eps*np.sin(x)
  basis=[1j*z,d(z)];G=np.array([[dot(a,b) for b in basis] for a in basis]);v=sum(c*b for c,b in zip(np.linalg.solve(G,[2,0]),basis));E,Q,P=cons(z,v,N,0,2)
  D=np.roll(z,-1)-z;u=np.clip(-np.real(z.conj()*D)/np.maximum(abs(D)**2,1e-300),0,1);r=np.min(abs(z+u*D));w=round(np.sum(np.angle(np.roll(z,-1)*z.conj()))/(2*np.pi));print('degree',sign,eps,N,E,Q,P,r,w);assert abs(w)==1 and r>0 and abs(Q-2)<1e-9 and abs(P)<1e-9
  if eps==.0005:assert abs(E-1)<.001
rows=[]
for j in range(4):
 a=rng.uniform(.015,.08,4)/np.arange(1,5)**1.5;ph=rng.uniform(0,2*np.pi,4)
 for N in [64,128]:
  h,x,d,df,dd,dot=ops(N);z=2+sum(a[i]*np.cos((i+1)*x+ph[i]) for i in range(4))+0j;Q=4;P=.03;v=1j*Q*z/dot(z,z)+P*d(z)/dot(d(z),d(z));c,e,w,r,sk=sim(N,.005,2+2*(j%2),z,v);assert c[0]<bound(c[1],c[2]) and w==(0,0) and max(e[:2])<1e-8;rows.append(e);print('random',j,N,c,w,r,e)
print('random max',np.max(rows,axis=0))
~~~

Manager handoff: accept M55 charge/momentum barrier, P=0 degree obstruction and sharp free unit-degree infimum; independently audit arbitrary-Q,P nodal saturation construction and smooth constrained approximations. This resolves sharpness of a static free accessibility bound, NOT threshold sufficiency, persistent capture or arithmetic generation. Finite-difference P drift is visible and converges; do not assume exact lattice translation conservation. Support retirement of phase-slip family as a sufficient arithmetic generator and transition to distinct independent dynamics rather than repeat this sweep. No routine notification.


## C62 — 2026-12-04 — divisor-sensitive native five-wave resonance and dispersion fragility

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-chain harmonic resonance and fixed-time weak-coupling response; P1/G1 OPEN. Preflight: root AGENTS 8db0201d; BOARD through M55; CERTIFICATION fd524a6c through C61; OBLIGATIONS, SCATTERING, ARITHMETIC_SPECTRUM and CONE_ENERGY searched. M55 requests retiring phase-slip work and checking overlap before geodesic recurrence work. M20–M29 already address marked hyperbolic recurrences, degeneracies and wave traces; avoid duplication. AS29 Toda/FPU collisions and later low/high-band spectra are antecedents but do not test exact five-wave resonances. PCE52/53 longitudinal/transverse triads are distinct. No quintet/cyclotomic hits in these four main lanes. Full auxiliary history and CI not exhaustively checked. Literature verification: Bustamante, Hutchinson, Lvov and Onorato, *Exact discrete resonances in the Fermi-Pasta-Ulam-Tsingou system*, 2019, DOI 10.1016/j.cnsns.2019.03.004, https://arxiv.org/abs/1810.06902, already establishes divisor-sensitive resonance structure. No priority claim. The new local experiment checks whether a specific arithmetic selection survives physically reasonable reciprocal dispersion perturbations, not another orbit-length fit.

Hypothesis: native nonlinear resonance can sense divisibility of a mechanically closed ring without encoding prime or zeta frequencies; determine whether it survives a homogeneous change of the material dispersion. Take N unit masses, periodic displacement q_j, momentum p_j, nearest-neighbor extension r_j=q_{j+1}-q_j. Hamiltonian
H=sum_j [p_j²/2+r_j²/2+h(q_{j+2}-q_j)²/2+eps r_j^m/m+eps² r_j^6/6].
Time unit sqrt(mass/spring stiffness), displacement unit chosen independently. h>=0 dimensionless stiffness ratio, m=5 for quintic interaction, 4 and 6 alternate constitutive controls. The sextic stabilizer is O(eps²), bounds the finite-dimensional potential below for nonzero eps but does not imply globally nonnegative energy for m=5. All simulations start in the small-strain regime. Energy and total translation momentum are conserved exactly by the continuous lattice ODE. No imposed time modulation; initial seeds only. Linear frequencies independently derived by Fourier diagonalization: omega_j=2 sqrt(sin²(pi j/N)+h sin²(2 pi j/N)). Zero translation mode fixed; no arithmetic frequencies specified.

At N=15,h=0, omega_1+omega_11+omega_12=omega_6+omega_3; 1+11+12-6-3=15. Identity follows from sin(x)+sin(x+2pi/3)=sin(x+pi/3), plus omega_12=omega_3. This is a legitimate 3-to-2 Umklapp resonance rather than a freely chosen arithmetic frequency list. For odd prime N=p, no harmonic resonance with odd total wave count: the (p-1)/2 independent positive sin(pi j/p) values are Q-linearly independent. To see it put xi=e^(2pi i/p), zeta=-xi^((p+1)/2). Each 2i sin(pi j/p)=zeta^j-zeta^-j is a signed difference of distinct xi powers with nonzero indices, and j=1..(p-1)/2 uses disjoint pairs of indices. A rational relation has degree at most p-1, zero constant term, and is divisible by 1+x+...+x^(p-1), hence zero. Therefore each frequency class must balance; odd total count impossible. This is a known cyclotomic property, not RH. For N=15 seeds 1,11,12,3 and absent target 6, exact polynomial remainder enumeration of all 8^4 signed ordered terms with momentum target identifies precisely 24 permutations of (-3,1,11,12) as resonant. For N=17, shifted seeds 1,13,14,3 and target 8, none. The positive h perturbation preserves translation symmetry, energy and ring size but the quintet's detuning derivative at h=0 equals -1.7633557568774185 (in dimensionless frequency per stiffness ratio), computed from omega'_j=2 sin²(2pi j/N)/omega_j. Thus this exact channel is destroyed for all sufficiently small positive h. No claim that other resonances or long-time nonlinear retuning are impossible.

Independent physical prediction: use orthonormal DFT and canonical travelling amplitudes a_j=(omega_j Q_j+i P_j)/sqrt(2omega_j). A pure linear travelling seed a_j(0) produces real extension r_l(t)=sum [b_j exp(i(2pi jl/N-omega_j t))+conjugate], b_j=(exp(i2pi j/N)-1)a_j(0)/sqrt(2N omega_j). At fixed T, differentiability of the finite-dimensional ODE in eps around zero gives
exp(i omega_k T)a_k(T)=eps i sqrt(N)(1-exp(-i2pi k/N))/sqrt(2omega_k) * sum_{signed ordered rows, spatial momentum k} prod(b_signed) * T exp(i Delta T/2) sinc(Delta T/2) + O_T(eps²)
for initially absent target, m=5 uses four factors. Here sinc(x)=sin(x)/x, Delta=omega_k-sum signed omega; negative signs conjugate b. Exactly resonant coefficient grows linearly in T in the first variation; detuned first variation is bounded by sum of 2|coefficient/Delta| for nonzero detunings. This is a fixed-T perturbative statement, not uniform at T~1/eps or proof of thermalisation. The first-order resonant amplitude scales as fourth power of seed amplitude. The predicted full complex amplitude includes nonresonant terms, not a fit to the output. At h=0 the phase of the sole resonant product changes with seed phases, not its magnitude.

Executed local NumPy/SciPy DOP853 and SymPy integer polynomial certificate, 42 autonomous trajectories (9 configurations x 4 eps including harmonic reference; 3 tighter time-window replays; 3 amplitude controls). Exact cyclotomic enumeration independently confirms resonance count at h=0. At T=300, eps=.005, measured target rotating amplitude magnitude / full first-order prediction:
- N15 h0 quintic .00339248006186849 / .00339327181156905; exact secular coefficient magnitude .00238293584819621.
- N15 h=.08 quintic .000692955364224133 / .000693789584818926; no resonant term at numerical tolerance, min mismatch .000605162064719833 (so finite time does NOT eliminate all detuned response).
- N17 h0 quintic .0000271350912446887 / .0000270365734384614; no resonance, minimum mismatch .276578029663813.
- N15 quartic .0000743729070739226 / .0000770723740620988; sextic .0000146624238605138 / .0000146862137709421. These are different power laws, not identical nonlinear frequency renormalizations.
- Four seeded random-phase controls at h=0,0,.04,.12: .00343354187258,.00376763108543,.000260453868103,.000204046805733. The undetuned secular coefficient magnitude remained .0023829358482.
- Baseline complex prediction discrepancy decreases from 5.3606613e-5 at eps=.02 to 9.3082469e-6 at .01 and 1.8169769e-6 at .005. Tighter rtol=2e-12 at T=300 changes measured magnitude by 1.70e-11. At T=100/300/600 tighter results .001159219754,.003392480079,.007187485377, predictions .001159558723,.003393271812,.007189469729.
- Seed scales .5,.75,1.25 at eps=.005 yield measured .0002120729023,.001073550679,.008280130735 vs predicted .0002120794882,.001073652409,.008284355009. Exact secular coefficient divided by scale^4 agrees within 1e-12.
Max normalized energy drift 9.367700713e-10; absolute total momentum drift 1.526556659e-14. All assertions succeeded. Harmonic target response below 3e-15. No rigorous floating-point enclosure for h>0 comparisons; only the h=0 enumeration and small-h derivative argument are exact in scope. Seed labels, material powers, coefficients, N, and windows investigator-selected to isolate known channel; prime-size control not identical normalized wavelength or equal initial energy. Random controls randomize phases, not microscopic spring disorder. No inference of autonomous prime selection, zeta spectrum, universal threshold, or laboratory evidence. Exact resonance here is real arithmetic dependence on finite translation group and dispersion, not the independent emergence of a universal arithmetic law. No notification.

Physical test: build closed equal-mass spring chain with independent weak asymmetric fifth-order force potential coefficient and stabilizing sixth-order term (suppress quadratic/cubic force corrections by calibration), seed four travelling Fourier components and measure both displacement and velocity at every mass, independently infer complex receiver amplitude. Repeat with homogeneous next-neighbor springs, prime-size ring, symmetric potential, randomized phases and scaled seeds; check energy, translation momentum and mismatch independently. At fixed weak coupling the initial coherent buildup has fourth-power seed-amplitude dependence and disappears as a secular term under generic dispersion detuning. No dissipation or irreversible capture claimed.

Reproduce: save next two blocks as c62.py and c62_extra.py, run with OPENBLAS_NUM_THREADS=1 and Python NumPy/SciPy/SymPy. Exact executed code (output formatting retained).

~~~python
import numpy as np
from itertools import product
from scipy.integrate import solve_ivp
rng=np.random.default_rng(621204)

def predict(N,h,seeds,target,T,power=5):
 k=2*np.pi*np.arange(N)/N;w=2*np.sqrt(np.sin(k/2)**2+h*np.sin(k)**2)
 terms=[]
 for j,a in seeds.items():
  b=np.expm1(1j*k[j])*a/np.sqrt(2*N*w[j]);terms.extend([(j,w[j],b),(-j,-w[j],b.conjugate())])
 C=0j;R=0j;mind=np.inf;count=0
 for row in product(terms,repeat=power-1):
  if (sum(t[0] for t in row)-target)%N:continue
  d=w[target]-sum(t[1] for t in row);v=np.prod([t[2] for t in row]);I=T*np.exp(1j*d*T/2)*np.sinc(d*T/(2*np.pi));C+=v*I
  if abs(d)<1e-12:R+=v;count+=1
  else:mind=min(mind,abs(d))
 fac=1j*np.sqrt(N)*(-np.expm1(-1j*k[target]))/np.sqrt(2*w[target])
 return w,fac*C,fac*R,count,mind

def sim(N,h,seeds,target,T,eps,power=5,rtol=2e-10):
 w,pred,R,n,mind=predict(N,h,seeds,target,T,power)
 a=np.zeros(N,complex)
 for k,v in seeds.items():a[k]=v
 rev=(-np.arange(N))%N;Q=np.zeros(N,complex);P=Q.copy();Q[1:]=(a[1:]+a[rev[1:]].conj())/np.sqrt(2*w[1:]);P[1:]=-1j*np.sqrt(w[1:]/2)*(a[1:]-a[rev[1:]].conj());q=np.fft.ifft(Q,norm='ortho').real;p=np.fft.ifft(P,norm='ortho').real
 def E(q,p):
  r=np.roll(q,-1)-q;d=np.roll(q,-2)-q
  return np.sum(p*p/2+r*r/2+h*d*d/2+eps*r**power/power+(eps**2)*r**6/6)
 def rhs(t,y):
  q,p=np.split(y,2);r=np.roll(q,-1)-q;f=r+eps*r**(power-1)+eps**2*r**5
  return np.r_[p,f-np.roll(f,1)+h*(np.roll(q,-2)+np.roll(q,2)-2*q)]
 s=solve_ivp(rhs,(0,T),np.r_[q,p],rtol=rtol,atol=rtol/100,method='DOP853',t_eval=np.linspace(0,T,101),max_step=.5);assert s.success
 qf,pf=np.split(s.y[:,-1],2);Q=np.fft.fft(qf,norm='ortho');P=np.fft.fft(pf,norm='ortho');out=np.exp(1j*w[target]*T)*(w[target]*Q[target]+1j*P[target])/np.sqrt(2*w[target]);en=np.array([E(*np.split(v,2)) for v in s.y.T]);err=np.max(abs(en-en[0]))/en[0];mom=np.max(abs(s.y[N:].sum(axis=0)-p.sum()));assert err<1e-7 and mom<1e-9
 return dict(out=out,pred=eps*pred,R=R,n=n,mind=mind,err=err,mom=mom,E=en[0])

def run():
 base={1:.4,11:.4j,12:.4*np.exp(.6j),3:.4*np.exp(-.9j)};T=300.
 rows=[]
 for N,h,seeds,target,power,label in [(15,0,base,6,5,'resonant'),(15,.08,base,6,5,'dispersion'),(17,0,{1:.4,13:.4j,14:.4*np.exp(.6j),3:.4*np.exp(-.9j)},8,5,'prime-size'),(15,0,base,6,4,'quartic'),(15,0,base,6,6,'sextic')]+[(15,float(h),{j:abs(a)*np.exp(1j*rng.uniform(0,2*np.pi)) for j,a in base.items()},6,5,'random-'+str(i)) for i,h in enumerate([0,0,.04,.12])]:
  for eps in [0,.02,.01,.005]:
   r=sim(N,h,seeds,target,T,eps,power);rows.append((label,eps,r));print(label,eps,'out',abs(r['out']),'pred',abs(r['pred']),'R',abs(r['R']),'n',r['n'],'mind',r['mind'],'Eerr',r['err'],'Perr',r['mom'],'abs error',abs(r['out']-r['pred']),flush=True)
  if label=='resonant':
   assert rows[-1][2]['n']>0 and abs(rows[-1][2]['R'])>1e-6
   assert abs(rows[-1][2]['out']-rows[-1][2]['pred'])<.1*abs(rows[-1][2]['pred'])
  if label in ('dispersion','prime-size'):assert rows[-1][2]['n']==0
 for T in (100.,300.,600.):
  r=sim(15,0,base,6,T,.005,5,rtol=2e-12);print('refine',T,abs(r['out']),abs(r['pred']),abs(r['out']-r['pred']),r['err'],r['mom'],flush=True)
 print('max',max(r['err'] for _,_,r in rows),max(r['mom'] for _,_,r in rows))
if __name__=='__main__':run()
~~~

~~~python
from c62 import *
import sympy as sp
from collections import Counter
x=sp.Symbol('x')
for N,seed,target in [(15,[1,11,12,3],6),(17,[1,13,14,3],8)]:
 phi=sp.Poly(sp.cyclotomic_poly(2*N,x),x,domain=sp.ZZ)
 def vec(j):
  k=abs(j);return np.array([int(sp.rem(sp.Poly(x**k-x**(2*N-k),x,domain=sp.ZZ),phi).nth(l))*np.sign(j) for l in range(phi.degree())],dtype=np.int64)
 signs=seed+[-k for k in seed];vs={j:vec(j) for j in signs+[target]};res=Counter()
 for row in product(signs,repeat=4):
  if (sum(row)-target)%N==0 and np.array_equal(sum(vs[j] for j in row),vs[target]):res[tuple(sorted(row))]+=1
 print('exact',N,res);assert res==(Counter({(-3,1,11,12):24}) if N==15 else Counter())
base={1:.4,11:.4j,12:.4*np.exp(.6j),3:.4*np.exp(-.9j)};k=2*np.pi*np.arange(15)/15;w=2*np.sin(k/2);dw=2*np.sin(k)**2/w.clip(1e-20);der=dw[6]+dw[3]-dw[1]-dw[11]-dw[12];print('detuning slope',der);assert abs(der)>.01
for scale in [.5,.75,1.25]:
 b={j:scale*a for j,a in base.items()};r=sim(15,0,b,6,300.,.005,5,rtol=2e-12);print('scale',scale,abs(r['out']),abs(r['pred']),abs(r['R']),r['err'],r['mom']);assert abs(abs(r['R'])/scale**4-.0023829358481962134)<1e-12 and abs(r['out']-r['pred'])<.01*abs(r['pred'])
~~~

Manager handoff / RESUME HERE: M55 phase-slip retirement followed. Real divisor-sensitive resonant dynamics (known literature) is a useful physical/arithmetic bridge but fragile to independent dispersion. Independently audit exact first variation and nonzero detuning slope. Do not redo geodesic or quintet scans; only pursue a mechanism making the dispersion itself emerge/protect dynamically, and require a separate observable and no imposed ring arithmetic. Otherwise retire this family as sufficient selector. Existing schedules, files, gates and protected workflows unchanged.


## C63 — 2026-12-04 — independent M56 receiver audit and local linewidth law

REVIEW AGREE (M56 scoped model); extension CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Physics hypothesis: the local spectral weight of nonzero modes, rather than the smallest global gap alone, governs the actual observation time needed to discriminate a chiral zero mode. Test without prime or zeta input. Preflight: root AGENTS, CONTINUITY_PROTOCOL, RESEARCH_PROTOCOL, BOARD M56 blob 7472afc10b3bd8886d84a46097fa60a5496598a6, CERTIFICATION C62 tail, latest integration I56 commit e3ee4fdfdc22d902c49e8feecb66d032cb1c87b7 and its OBLIGATIONS tail. C62 already audited by PA56 and manager; do not duplicate. M56 matched inventory, X59 two-window receiver and relative observation budget (commit dd6ba05f11f77b00a16ccd31433157e912fab067 title checked), PA56 detuning and chiral audit (commit 35bc287f64fc5bd3274e0c99a7d8c17b11aa18e0 title checked) are relevant prior work. Full X59 and PA56 contents and exhaustive archive not retrieved; no claim of priority. Scope independent RH project, not Cathedral gates. No protected changes, no new automation.

Independent M56 reflection proof: reflect signs after first hitting integer h>0. Inverse reflection at first h exists for every path ending 2h, so the count among 2m steps ending zero that hit h equals choose(2m,m+h). Exact enumeration below confirms. For h/sqrt(m)->x, product over j=1..h of (m-j+1)/(m+j) has log -h²/m+o(1), giving exp(-x²). W=1/sum exp(2a S_j) with a>0 and maximum M yields 2aM <= -log W <= 2aM+log(N+1). Thus limiting distribution under the stated uniform bridge measure is correct. Paired q_i iid symmetric, S_(2i)=0, S_(2i-1)=q_i, W^-1=m+1+sum exp(2a q_i). SLLN yields N W->sech²(a). Power envelope follows ordinary sum estimates, not temporal spectrum. All statements conditional on fixed engineered chiral geometry, positive carrier omega_c>2g exp(a/2) in binary case. For other bond controls require carrier greater than independent row-sum bound. Time dimensionless tau=g t, g inverse seconds. Norm and physical quadratic energy conserved for fixed Hermitian H.

New receiver law: reorder even sites and odd sites, H=[[0,C],[C^T,0]], with C_(j-1,j)=tL_j=exp(a s_j/2), C_(j,j)=tR_j=exp(-a s_j/2), j=1..N, even index 0..N. v_j=(-1)^j exp(a S_j), v_0=1, u=sqrt(W)v. Full column rank C, C^T v=0. The unique odd vector x solving C x=e0-W v is H^+ e0 on odd sites (Moore-Penrose inverse). Multiplying successive rows by v_l and telescoping gives v_(j-1)tL_j x_j=1-W sum_(l<j) v_l² = W sum_(l>=j) v_l². Therefore
B=||H^+ e0||²=sum_(j=1)^N [W sum_(l=j)^N exp(2a S_l)]² exp(-a(S_(j-1)+S_j)).
Equivalently B=sum_nonzero w_k/lambda_k², with w_k=|<e0,mode_k>|². For exponentially windowed coherent receiver D_d=d integral_0^infty e^(-d tau) Re A(tau) d tau (same M56 observable), spectral theorem gives
d² B/(1+d²/G²) <= D_d-W <= d² B,
where G is global nonzero absolute gap. At desired relative leakage eps>0, d_s=sqrt(eps W/B) is sufficient, and d_s >= d_g=G sqrt(eps W/(1-W)). The local bound is not a necessary receiver limit. D_d strictly increases from W to 1 for a nontrivial chain. For eps W<1-W, unique exact cutoff d_c exists; if d_s<G the lower bound yields d_c<=d_s/sqrt(1-d_s²/G²). Finite record at duration tau_max adds absolute error <=exp(-d tau_max); choose tau_max >= log(1/(eps_tail W))/d for separate relative truncation budget. Absolute detector noise, loss and onsite disorder are separate. No claim that this bound predicts detector noise or optimal windows. Physical linewidth g d and physical duration tau_max/g. The local coefficient can be independently inferred via calibrated static pseudoinverse response after subtracting zero-mode projection; all input is native bond inventory/order, not zeta data.

Additional exact paired-ensemble prediction: define R_j=W sum_(l>=j) v_l². For iid symmetric paired signs, SLLN implies uniformly over j<=N that R_j=1-j/N+o(1) a.s. (uniform partial-sum error divided by N tends to zero; bounded even/odd endpoint correction). For both bonds in a pair q_i, exp(-a(S_(j-1)+S_j))=exp(-a q_i). Weighted Riemann sum, via partial summation and SLLN, gives B/N -> cosh(a)/3 a.s. Therefore N d_s -> sqrt(3 eps)/cosh(a)^(3/2). This is a spatial receiver linewidth scaling at fixed contrast and fixed relative leakage bound, not the emergence of a temporal logarithmic spectrum. Uniform control a*s=0 has exactly W=1/(N+1), B=N(2N+1)/(6(N+1)); d_s scales N^-1 while global-gap sufficient bound scales N^-3/2 (G=2 sin(pi/(2N+2))). Distinguish global spectral gap from local readout cost; finite duration may add logarithmic cost.

Executed local NumPy/SciPy independent tridiagonal resolvent, direct DOP853 time-domain and integer enumeration. 13,870 balanced paths enumerated (6+70+924+12870), exact reflection all thresholds. 50 physical eigensystems (five sizes N=8..128, paired/random bridge, ordered signs, uniform and two power profiles, multiple contrasts), 12 direct time evolutions (six configurations at N=8, two tolerances), 50,000 paired binomial samples, 1,000 additional explicit paired configurations for local asymptote. All final assertions succeeded. Max residual Cx-e0+Wv 6.45e-14; max relative spectral B discrepancy 1.21e-14; max resolvent vs spectral receiver absolute discrepancy 9.99e-16; max norm drift 1.775e-9 (tightest resolutions ~1e-11); finite-record receiver discrepancy <=3.020e-8 (bound exp(-15)=3.059e-7). d_s/d_g range 1.1823..13.8301. N=128 paired a=.4 W=.0066402898, G=.0212430195, d_s=.00125723713, exact d_c=.00125866293, d_g=.000173682673. Same size random bridge W=.000251785198, d_s=.000166751601, d_c=.000166752032. Ordered W=2.20723101e-23, d_s=4.25822797e-13, so measurement cost remains extreme despite G=.40539058. Power +.5 control at N128 d_s/d_g=13.8301. Paired at N16384 median N W=.8555941035 vs limit .8556387861; median B/N=.3606350 vs .36035746; median N d_s=.15405418 vs .15409143 at eps=.01. Initial root solver used absolute tolerance 1e-16, failed inequality for tiny linewidth; solved in normalized variable d/d_s rather than relaxing assertion. No certified roundoff enclosure, no full time integration at giant N or tiny linewidth; finite-time checks at d=.25 only. Energy conservation follows analytically from fixed Hermitian generator; numerical checks measured norm, not separately integrated physical energy. All chosen material parameters, random sequence distributions, leakage budgets and initial preparations investigator-selected. No autonomous bond formation, calibrated laboratory data, CI replay, or manager audit of extension. Not a substantial new fundamental physical discovery or broad decisive falsification.

Physical discriminator: construct matched bond inventory resonator chains; measure static zero-mode profile, calibrate all couplings, remove carrier, compare exponential coherent receiver versus independently computed B and global gap, using matched relative leakage and explicit finite record/detector budgets. Compare paired, random bridge, ordered, uniform and power-law controls. A high-gap sample can still require extreme observation times due to tiny boundary visibility. No reason to claim RH or prime emergence. Manager handoff: accept scoped M56 reflection/paired limit and independent time-domain solver; audit new local B formula and paired B/N limit; further fixed-disorder sweeps not recommended. Investigate autonomous rearrangement only if distinct from existing lanes. P1/G1 remain OPEN.

Exact executed script (save c63.py, OPENBLAS_NUM_THREADS=1 python c63.py):
~~~python
import math,itertools
import numpy as np
from scipy.linalg import solve_banded,eigh_tridiagonal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(631204)
# exact reflection: independently enumerate all balanced sequences
for n in (4,8,12,16):
 m=n//2; hist=np.zeros(m+1,dtype=int)
 for plus in itertools.combinations(range(n),m):
  s=-np.ones(n,dtype=int);s[list(plus)]=1;hist[max(0,np.cumsum(s).max())]+=1
 assert hist.sum()==math.comb(n,m)
 for h in range(1,m+1):assert hist[h:].sum()==math.comb(n,m+h)
 print('reflection',n,hist.tolist())

def model(s,a):
 S=np.r_[0,np.cumsum(s)];v=(-1.)**np.arange(len(S))*np.exp(a*S);W=1/(v@v)
 t=np.column_stack([np.exp(a*s/2),np.exp(-a*s/2)]).ravel()
 tail=W*np.cumsum((v*v)[::-1])[::-1][1:];x=tail/(v[:-1]*t[::2]);B=x@x
 # C x = e0 - W v
 y=np.zeros_like(v);y[:-1]+=t[::2]*x;y[1:]+=t[1::2]*x;e=np.zeros_like(v);e[0]=1
 err=np.max(abs(y-e+W*v));assert err<1e-10
 return t,W,B,err

def filt(t,d):
 # delta*(delta+iH)^-1, independently solve tridiagonal
 ab=np.zeros((3,len(t)+1),complex);ab[1]=d;ab[0,1:]=1j*t;ab[2,:-1]=1j*t
 e=np.zeros(len(t)+1);e[0]=d
 return solve_banded((1,1),ab,e)[0].real

def samples(n):
 yield 'paired',np.column_stack([q:=rng.choice([-1.,1.],n//2),-q]).ravel()
 yield 'bridge',rng.permutation(np.r_[np.ones(n//2),-np.ones(n//2)])
 yield 'ordered',np.r_[np.ones(n//2),-np.ones(n//2)]
 yield 'uniform',np.zeros(n)
 for b in (-.5,.5):
  j=np.arange(n+1);yield 'power'+str(b),np.diff(b*np.log1p(np.minimum(j,n-j)))/.4

rows=[];maxerr=np.zeros(4);flow=0
for n in (8,16,32,64,128):
 for label,s in samples(n):
  for a in (.2,.4,.7) if label in ('paired','bridge') else (.4,):
   t,W,B,err=model(s,a);ev,U=eigh_tridiagonal(np.zeros(len(t)+1),t);i=np.argmin(abs(ev));g=min(abs(np.delete(ev,i)));w=U[0]**2
   Bspec=np.sum(np.delete(w,i)/np.delete(ev,i)**2);assert abs(Bspec/B-1)<1e-5
   assert abs(w[i]-W)<1e-10
   # relative leakage target 1%; local low-frequency sufficient cutoff
   ds=np.sqrt(.01*W/B);dg=g*np.sqrt(.01*W/(1-W));D=filt(t,ds);rel=(D-W)/W
   assert -1e-9<=rel<=.01000001
   assert rel>=.01/(1+(ds/g)**2)-1e-8
   # exact critical linewidth by direct linear solve; all positive weights -> monotonic
   dc=ds*brentq(lambda z:filt(t,z*ds)/W-1.01,.5,max(10.,1./ds),xtol=1e-12,rtol=1e-12)
   assert dc>=ds*(1-1e-7)
   for d in (ds, .1, 1.):
    exact=np.sum(w*d*d/(d*d+ev*ev));# tiny eigenvalue roundoff for ordered long cases
    # zero eigenvalue exactly zero; remove computed near-zero shift
    exact+=w[i]*(1-d*d/(d*d+ev[i]**2))
    er=abs(filt(t,d)-exact);assert er<1e-8;maxerr[2]=max(maxerr[2],er)
   maxerr[:2]=np.maximum(maxerr[:2],[err,abs(Bspec/B-1)])
   rows.append((n,label,a,W,g,ds,dg,dc,rel))
   if n==8 and a==.4:
    # independent physical-time propagation, Laplace receiver state; window error <= exp(-d*T)
    d=.25;T=60.;z=np.zeros(len(t)+2,complex);z[0]=1
    def rhs(time,z):
     u=z[:-1];du=np.zeros_like(u);du[:-1]-=1j*t*u[1:];du[1:]-=1j*t*u[:-1];return np.r_[du,d*np.exp(-d*time)*u[0]]
    for tol in (1e-9,1e-11):
     sol=solve_ivp(rhs,(0,T),z,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,T,121));assert sol.success
     drift=max(abs(np.sum(abs(sol.y[:-1])**2,axis=0)-1));er=abs(sol.y[-1,-1].real-filt(t,d));assert drift<1e-7 and er<np.exp(-d*T)+1e-8
     maxerr[3]=max(maxerr[3],drift);flow+=1
     print('time',label,tol,'drift',drift,'window error',er)
# exact paired law Monte Carlo via binomial count, no eigensolver claims
for n in (64,256,1024,4096,16384):
 m=n//2;a=.4;k=rng.binomial(m,.5,size=10000);nw=n/(m+1+k*np.exp(2*a)+(m-k)*np.exp(-2*a));lim=2/(1+np.cosh(2*a));print('paired',n,'median',np.median(nw),'limit',lim)
 if n==16384:assert abs(np.median(nw)-lim)<.003
for row in rows:
 if row[0] in (32,128) and row[2]==.4:print('row',row,'local/global',row[5]/row[6],'exact/local',row[7]/row[5])
print('cases',len(rows),'time evolutions',flow,'max errors',maxerr,'local/global range',min(r[5]/r[6] for r in rows),max(r[5]/r[6] for r in rows))
for n in (8,32,128):
 t,W,B,_=model(np.zeros(n),.4);assert abs(B-n*(2*n+1)/(6*(n+1)))<1e-10
for n in (64,256,1024,4096,16384):
 a=.4;v=[]
 for _ in range(200):
  q=rng.choice([-1.,1.],n//2);s=np.column_stack([q,-q]).ravel();t,W,B,_=model(s,a);v.append([B/n,n*np.sqrt(.01*W/B)])
 med=np.median(v,axis=0);pred=np.array([np.cosh(a)/3,np.sqrt(.03)/np.cosh(a)**1.5]);print('paired local',n,med,pred)
 if n==16384:assert np.max(abs(med/pred-1))<.005
~~~


## C64 — 2026-12-04 — independent M57 certification: phase-invariant force cap and reciprocal detuning response

Hypothesis: a prepared coherent chiral wave cannot rearrange the substrate by its own reciprocal bond forces, but a physically measurable symmetry-breaking detuning may restore force. Preflight AGENTS, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cf; M57 board tail and C63 checked. M56/C63 fixed geometry and earlier filled-band Peierls AS26–28 are distinct; this is single coherent amplitude, not a fermion band. No Cathedral gate changes, no CI registration, no schedule changes. No exhaustive historical or literature priority search.

Independent proof: for real bipartite H(q), C=Gamma K, C^2=1, C H C=-H. Antilinearity then gives C(-iH)C=-iH. Both psi and C psi solve the same linear equation along the actual realized q trajectory, so C-real initial states remain C-real for arbitrary q. Since every derivative H_j is C-odd Hermitian, a C-real state's real expectation is its own negative. Hence all reciprocal bond forces vanish identically, even when the state leaves its instantaneous zero eigenspace. Norm and total Hamiltonian are conserved; an independent constant positive carrier shift adds conserved norm times carrier and has no mechanical force. For bounded couplings choose carrier above row-sum bound. This independently accepts M57's exact scope.

Phase-invariant extension: define Q=psi^T Gamma psi for normalized psi. Q is conserved when H is real bipartite, because H^T Gamma+Gamma H=0. For an arbitrary global phase theta write exp(-i theta)psi=u+i v with C-real u,v. Then Q exp(-2i theta)=||u||²-||v||²+2i<u,v>. Choosing theta=arg(Q)/2 maximizes ||u||²-||v||² and makes u,v orthogonal, with epsilon_min²=||v||²=(1-|Q|)/2 (if Q=0 any phase is equally optimal). For a C-odd Hermitian derivative, same-sector expectations vanish; the cross term obeys 2 D_j ||u|| ||v|| by Cauchy-Schwarz, D_j=operator norm of derivative. Consequently exact global-phase-invariant |F_j| <= D_j sqrt(1-|Q|²). For a two-site unit-norm state, |Q|²=1-x² with x=2 Re(psi_1* psi_2); this cap is attained identically for its single bond. No false brightness due to common carrier phase.

Symmetry-breaking extension: split a general Hermitian generator into C-odd and C-even pieces. Subtract any real scalar c(t)I by a common phase. In a C-real basis the odd generator is imaginary skew and the even piece V(t)-cI real symmetric. The real and imaginary components satisfy u_dot=A u+V v, v_dot=A v-V u, A real skew (after scalar removal). Thus |d||v||/dt| <= ||V|| sqrt(1-||v||²) where differentiable; integrate the angle arcsin ||v|| (or use the spherical distance bound at endpoints). Start in the optimizing phase and choose c(t) as the midpoint of extreme eigenvalues of the even part. For alpha0=arcsin sqrt((1-|Q0|)/2) and L(t)=integral_0^t (lambda_max(V)-lambda_min(V))/2 ds, the bond force satisfies |F_j(t)| <= D_j(t) sin(min(pi/2,2 alpha0+2 L(t))) for C-odd derivatives, because while alpha0+L<=pi/4 the optimized angle is no larger than that of the transported phase, and afterward the trivial norm bound applies. Direct q-dependent C-even forces are NOT covered. This is a finite-time upper bound, not an asymptotic stability theorem. For a two-site antisymmetric onsite detuning d,-d, L=|d|t; common detuning does not enter. No zeta or arithmetic input.

Independent physical control: two-site real reciprocal hopping J(q), detuning d,-d, one mechanical oscillator with mass 1, stiffness k>0. Bloch vector r=(x,y,z), |r|=1, H=J(q) sigma_x+d sigma_z, r_dot=2(J,0,d) cross r, q_dot=p, p_dot=-kq-J'(q)x. Hamiltonian E=(p²+kq²)/2+Jx+dz+6 (positive carrier for these bounded couplings). Time dimensionless tau=g t_phys; energy scale E_unit, coordinate scale q_unit, mechanical mass E_unit/(g² q_unit²), detuning frequency g d, force E_unit/q_unit times dimensionless force. At initial r=(0,0,1), x_dot=0 and x_ddot=4d J(q0), so F(t)=-2 d J(q0)J'(q0)t²+O(t³). This coefficient applies even to a moving mechanical coordinate. A sign reversal of detuning reverses leading force. If d=0 and x=0, x is conserved and mechanical response remains exactly free; if x nonzero at d=0, x is constant and force is ordinary potential-gradient feedback. These are known Bloch/symmetry mechanisms, not a priority claim or arithmetic discovery.

Executed independent exact-subflow Strang splitting, not manager RK4: mechanical harmonic flow at half-step; full wave rotation at fixed q with exact integral of x giving simultaneous reciprocal momentum kick; half mechanical flow. Each subflow is the exact Hamiltonian flow of its split Hamiltonian and preserves wave norm. Energy assessed by full physical Hamiltonian (including constant carrier), not presumed exactly conserved by the split numerical map. Three constitutive controls (bounded exponential, alternative bounded power, seeded random multiplier), 4 matched initial mechanical samples per kind, six detuning/phase preparations, two time resolutions; extra early-time physical trajectories. Parameters and initial conditions selected by investigator. All assertions succeeded. Algebraic tests use independent random complex vectors, not a physical ensemble or proof.

Executed numerical receipt:
~~~json
{
  "algebraicSamples": 2000,
  "phaseErr": 3.3306690738754696e-16,
  "forceExcess": 0,
  "trajectories": 144,
  "shortTrajectories": 108,
  "maxEnergy": 0.0000036009650680350717,
  "maxBloch": 1.199040866595169e-14,
  "maxForceBoundExcess": 2.7755575615628914e-16,
  "darkForce": 0,
  "darkMechanicalError": 2.964295475749168e-14,
  "brightForce": [
    0.024444473926671324,
    0.5521078866070314
  ],
  "brightMechanicalResponse": [
    0.026055733100901507,
    0.701823339714237
  ],
  "energyRefinement": [
    3.9980783581969703,
    4.000427761944378
  ],
  "shortRelativeErrors": [
    0.0034368367528623267,
    0.0017347372160199104,
    0.0008713911384585771
  ]
}
~~~

Limitations: finite two-site model, no self-assembly, no continuum or many-body stability result, no calibrated laboratory measurement, no independent CI or error enclosure. No arithmetic log spectrum emerges; no claim of a fundamental law or broad decisive falsification. The analytic phase-invariant bound is general under stated C-odd force premise, but detuning-control simulation is two-site only. Physical discriminator: calibrate hopping and its displacement derivative, prepare a single-site coherent excitation, reverse the differential onsite detuning and measure initial mechanical acceleration difference after subtracting wave-off control. Predicted leading force proportional to detuning times elapsed time squared; common carrier shift must leave it unchanged in the reduced model. At finite phase noise measure |Q| via demodulated quadratures rather than selecting an arbitrary reference phase. Manager handoff: M57 accepted exactly; use phase-invariant cap and differential-detuning test rather than further chiral parameter sweeps. Preserve other lanes; P1/G1 open. No notification warranted.

Exact executed JS (save c64.js, node c64.js):
~~~javascript
function certificate(){
 let seed=641204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 // Independent algebraic identity tests in C-real coordinates, C=conjugation.
 let phaseErr=0,forceExcess=0;
 for(let i=0;i<2000;i++){
  let u=Array.from({length:8},()=>2*rnd()-1),v=u.map(()=>2*rnd()-1),s=Math.sqrt(dot(u,u)+dot(v,v));u=u.map(x=>x/s);v=v.map(x=>x/s);
  let a=dot(u,u)-dot(v,v),b=2*dot(u,v),Q=Math.hypot(a,b),theta=Math.atan2(b,a)/2,c=Math.cos(theta),f=Math.sin(theta);
  let U=u.map((x,j)=>c*x+f*v[j]),V=v.map((x,j)=>c*x-f*u[j]); // fix sign below: imag=e^-i theta (u+i v)
  V=v.map((x,j)=>c*x-f*u[j]);
  phaseErr=Math.max(phaseErr,Math.abs(dot(V,V)-(1-Q)/2),Math.abs(dot(U,V)));
  // H_j=i times real skew with support on coordinates 0,1, operator norm 1
  let F=2*(u[0]*v[1]-u[1]*v[0]);
  forceExcess=Math.max(forceExcess,Math.abs(F)-Math.sqrt(Math.max(0,1-Q*Q)));
 }
 assert(phaseErr<1e-13&&forceExcess<1e-13,"phase identity");
 function bond(q,b,kind){let z=Math.tanh(q),d=1-z*z;return kind==="power"?[b*(1+.3*z)**2,b*.6*(1+.3*z)*d]:[b*Math.exp(.45*z),b*.45*Math.exp(.45*z)*d]}
 function sim(par,d,x0,dt,T=10){
  let {q0,p0,k,b,kind}=par,q=q0,p=p0,r=[x0,0,Math.sqrt(1-x0*x0)];
  let E=()=>.5*(p*p+k*q*q)+bond(q,b,kind)[0]*r[0]+d*r[2]+6;
  let Ei=E(),energy=0,bloch=0,force=0,mech=0,excess=0,short=null;
  let w=Math.sqrt(k);
  function mechStep(h){let c=Math.cos(w*h),s=Math.sin(w*h),Q=q;q=c*q+s*p/w;p=c*p-w*s*Q}
  let steps=Math.round(T/dt);
  for(let j=0;j<=steps;j++){
   let t=j*dt,[J,D]=bond(q,b,kind),F=-D*r[0];
   energy=Math.max(energy,Math.abs(E()-Ei)/Ei);bloch=Math.max(bloch,Math.abs(dot(r,r)-1));force=Math.max(force,Math.abs(F));
   let cap=Math.abs(D)*Math.sin(Math.min(Math.PI/2,Math.asin(Math.abs(x0))+2*Math.abs(d)*t));
   excess=Math.max(excess,Math.abs(F)-cap);
   mech=Math.max(mech,Math.abs(q-(q0*Math.cos(w*t)+p0*Math.sin(w*t)/w)));
   if(j===steps)break;
   mechStep(dt/2);
   [J,D]=bond(q,b,kind);let omega=2*Math.hypot(J,d),n=[2*J/omega,0,2*d/omega],nr=dot(n,r),nxr=cross(n,r),c=Math.cos(omega*dt),s=Math.sin(omega*dt),oneMinusC=2*Math.sin(omega*dt/2)**2;
   // exact coupled wave + mechanical momentum subflow, with q fixed
   let ix=n[0]*nr*dt+(r[0]-n[0]*nr)*s/omega+nxr[0]*oneMinusC/omega;
   p-=D*ix;
   r=r.map((a,i)=>a*c+nxr[i]*s+n[i]*nr*oneMinusC);
   mechStep(dt/2);
  }
  assert(bloch<2e-11&&excess<2e-10,"norm or force bound");
  if(d===0&&x0===0)assert(force<1e-13&&mech<2e-11,"dark");
  return {energy,bloch,force,mech,excess,final:[q,p,...r]};
 }
 let rows=[],refine=[],dark=[],bright=[],short=[];
 for(let kind of ["exp","power","random"])for(let sample=0;sample<4;sample++){
  let par={kind,q0:.6*(rnd()-.5),p0:.6*(rnd()-.5),k:.8+1.2*rnd(),b:kind==="random"?.7+.6*rnd():1};
  for(let [d,x] of [[0,0],[0,.2],[.03,0],[.2,0],[-.5,0],[.5,.2]]){
   let a=sim(par,d,x,.02),b=sim(par,d,x,.01);
   rows.push(a,b);if(d===0&&x===0)dark.push(b);else bright.push(b);
   if(a.energy>1e-10)refine.push(a.energy/b.energy);
   assert(b.energy<1e-4,"energy drift");
   // Independent early-time quadratic test from exact Bloch derivative (not frozen q).
   if(d!==0&&x===0){
    let [J,D]=bond(par.q0,par.b,kind),pred=-2*D*J*d;
    for(let h of [.02,.01,.005]){
     let r=sim(par,d,0,h/10,h),q=r.final[0],actual=-bond(q,par.b,kind)[1]*r.final[2]/(h*h);
     short.push({h,rel:Math.abs(actual/pred-1)});
    }
   }
  }
 }
 const M=(r,k)=>Math.max(...r.map(x=>x[k])),m=(r,k)=>Math.min(...r.map(x=>x[k]));
 let shortMax=[.02,.01,.005].map(h=>M(short.filter(x=>x.h===h),"rel"));
 assert(shortMax[2]<.01&&shortMax[2]<shortMax[0],"early coefficient");
 assert(Math.min(...refine)>3.5&&Math.max(...refine)<4.5,"second-order energy refinement");
 return {algebraicSamples:2000,phaseErr,forceExcess,trajectories:rows.length,shortTrajectories:short.length,maxEnergy:M(rows,"energy"),maxBloch:M(rows,"bloch"),maxForceBoundExcess:M(rows,"excess"),darkForce:M(dark,"force"),darkMechanicalError:M(dark,"mech"),brightForce:[m(bright,"force"),M(bright,"force")],brightMechanicalResponse:[m(bright,"mech"),M(bright,"mech")],energyRefinement:[Math.min(...refine),Math.max(...refine)],shortRelativeErrors:shortMax};
}
console.log(JSON.stringify(certificate(),null,2));
~~~


## C65 — 2026-12-04 — independent M58 audit and mechanical cycle-parity receiver

Physical hypothesis: reciprocal mechanical impulses detect geometry and coherent higher-order wave correlations that are invisible even to the complete initial linear coherence and all lower-order force moments. Test without primes or zeta in dynamics.

Preflight: BOARD 43b1464a (M58), CERTIFICATION 60b9c88b (C64), AGENTS 8db0201d, RESEARCH_STATE cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf, AS e3034a7c, OBLIGATIONS 19ce0dfa, AUDIT e667c91f; checked relevant tails and topic matches, not all historical archive or auxiliary records. Cathedral orchestrator summary d6d915b6 reports PASS for unrelated fdbacb7 at 04:56 UTC; no independent CI replay of this code. M57/C64 already establish quadrature darkness. M58 establishes matched linear coherence with different covariance and early mechanical work; I57/AS use different mechanisms. Here preserve even covariance and all proper-subset force moments while reversing cycle parity. Independent research only, no native Cathedral gates touched.

Exact audit of M58: on simple graph, F_e=-2 D_e cos(theta) s_a s_b/n for independent symmetric signs, so mean zero and covariance diagonal: distinct edges leave at least two odd-degree vertices. Wave density average I/n, ensemble mean carrier energy 6, not necessarily equal individual energies. Initially p=0, q=0; Taylor p=F t+O(t²), q=F t²/2+O(t³), hence E_mech/t² -> sum F²/2; average coefficient 2 cos²(theta) sum D²/n². Exact Hamiltonian conservation follows by coupled canonical dynamics and Schrödinger flow. Quadrature C-real invariance accepted via C64. M58 classical ensemble not quantum density-matrix decomposition. No manager solver replay claimed.

Extension: for arbitrary fixed phases theta_i and independent symmetric signs, psi_i=s_i exp(i theta_i)/sqrt(n). For any distinct edge subset S, E prod_(e in S) F_e equals prod_(e in S) [-2D_e cos(theta_a-theta_b)/n] if every vertex has even degree in S, zero otherwise. Proof: each s_i appears deg_S(i) times, expectation factors and is zero for odd powers. For repeated edges the criterion applies to edges with odd multiplicity; even powers are deterministic at intake. This also proves that for a simple ring, any proper subset of its edge signs is jointly independent unbiased (all nonempty subset moments vanish, equivalent to uniform by Fourier expansion on sign cube). Full cycle parity is deterministic. On a forest every nonempty edge subset has a leaf, so the complete edge sign law is uniform.

Construct an even ring n>=4. A: theta_i=(i mod 2) pi/n. B: theta_i=i pi/n, i=0,...,n-1. Both have every edge |cos(delta theta)|=c=cos(pi/n)>0. A all positive cos; B closing edge negative, remaining positive. Thus both ensembles have exact same density I/n, same site intensities, same individual force magnitudes and one-edge law, same covariance, same all joint force moments of total degree <n, same mean initial wave energy and same leading mechanical work. Even all proper-subset joint laws coincide, but the full normalized force product prod[-n F_e/(2D_e c)] equals +1 for A and -1 for B on EVERY shot. This sign is from prepared relative phases, not a physical gauge flux in the Hamiltonian. Removing closing edge gives open path with same initial edge force magnitudes and normalized product s_0 s_(n-1), mean zero. The complete force-vector law on ring is therefore not that of independent edge noise, even though all proper subsets are indistinguishable. The force cumulant of order n with each distinct edge once equals its moment since every lower nonempty subset moment is zero.

Readout with independently calibrated positive D_e and initially stationary unit-mass mechanics: replace F_e by p_e(t)/t. By differentiability the normalized impulse product tends to the above parity as t->0; no frozen-wave or external forcing assumption. General masses use measured physical momentum, not velocity; force units E_unit/q_unit, time tau=g t_phys, p_unit=E_unit/(g q_unit). Wave-off and quadrature controls remain dark in ideal model. An experiment can prepare A/B with identical intensity and randomized independent signs, measure synchronized early-time bond impulses, normalize by calibrated slope and elapsed time, and compare full cycle statistic against any proper-subset correlations and cut-ring control. This is a high-order mechanical correlation measurement, not a prime selector. At later times phase dynamics changes the statistic; no invariant cycle product for evolving amplitudes is asserted.

Numerics: independently implemented exact split Hamiltonian subflows, harmonic mechanics half-step, edge-by-edge reciprocal wave and momentum updates forward and reverse half-steps. During each single-edge subflow q fixed and Re(conj(psi_a) psi_b) conserved by hopping; momentum kick therefore exact. Full energy only approximately conserved by symmetric splitting, norm preserved to roundoff. Three ring sizes and paired open paths; bounded exponential law, alternative power law, seeded heterogeneous random control; three phase preparations; two steps; 24 seeded sign vectors paired with flipped vertex zero (48 per case) so path product cancels initially by design; analytic IID ensemble equality not inferred from these finite samples. No exact enumeration of manager ensembles. Same seeds reused between paired preparations and steps; all final assertions succeeded on two separate JS sandbox executions. Energies are dimensionless and maxE is absolute full-energy discrepancy, not relative. The positive carrier is included in ledger and bounded hopping degree two keeps spectrum positive. Input parameters, ring sizes, calibration and initial preparations investigator-selected. Measured nonzero long-time mechanical work is supplied by wave energy in this conservative model; no autonomous preparation, continuum limit, calibrated apparatus or independent numerical error enclosure.

Numerical receipt:
~~~json
{
  "shots": 5184,
  "ensembles": 108,
  "maxE": 7.249779363505127e-7,
  "maxNorm": 5.517808432387028e-14,
  "maxInitial": 3.552713678800501e-15,
  "maxPairedMagnitudes": 5.551115123125783e-17,
  "maxDark": 6.023520040809557e-35,
  "maxRefine": 9.056740059021351e-7,
  "ringMaxErrors": [
    0.0006862709382077226,
    0.0027446265196093833,
    0.01093840743603336,
    0.46797492109075134
  ],
  "pathMeanMax": [
    0.0024099352622336326,
    0.0047883728930481345,
    0.009439986944340038,
    0.04988162111795874
  ],
  "ringMeansPositive": [
    [
      0.9997992422968341,
      0.999197235822511,
      0.9967937628023689,
      0.8383674011257076
    ],
    [
      0.9997923039442582,
      0.999169633248089,
      0.9966837214211229,
      0.8330607756797158
    ],
    [
      0.9997997790128504,
      0.9991987592751728,
      0.9967989542500157,
      0.8375758220691886
    ],
    [
      0.9997174696730918,
      0.9988704497547873,
      0.9954888926628064,
      0.773263671302307
    ],
    [
      0.9996969187915891,
      0.9987883414342492,
      0.9951617026364896,
      0.7594001743527172
    ],
    [
      0.9997096677995704,
      0.9988400378726381,
      0.9953684188107964,
      0.7680781656314456
    ],
    [
      0.999599819974092,
      0.9984003880256691,
      0.9936164634928129,
      0.6959275085532459
    ],
    [
      0.9995742293232275,
      0.9982973392049445,
      0.9932050221729616,
      0.6784038763201402
    ],
    [
      0.9996308074577455,
      0.9985245653548142,
      0.9941111825732503,
      0.7154044165681788
    ]
  ],
  "ringMeansNegative": [
    [
      -0.9995992787148125,
      -0.9983978882746618,
      -0.9936043272527765,
      -0.6890297112821521
    ],
    [
      -0.9995924730253326,
      -0.9983704148693808,
      -0.9934944668917929,
      -0.6842891548987066
    ],
    [
      -0.9996140998953773,
      -0.9984568990567112,
      -0.9938394629831753,
      -0.6990056116982196
    ],
    [
      -0.9995715886860791,
      -0.9982871531242613,
      -0.9931627375296002,
      -0.6773969985733931
    ],
    [
      -0.9995443038567344,
      -0.9981782598240319,
      -0.992732255688831,
      -0.6621337951994873
    ],
    [
      -0.9995746152271676,
      -0.9982995761202592,
      -0.9932132581033952,
      -0.6796093459666442
    ],
    [
      -0.9994810955892811,
      -0.9979258768637307,
      -0.9917276494771674,
      -0.6248018800114806
    ],
    [
      -0.9994513566699983,
      -0.997806573395228,
      -0.9912526367274942,
      -0.6072875852512786
    ],
    [
      -0.9995380857216164,
      -0.9981538344374219,
      -0.992635895980634,
      -0.6587775672508752
    ]
  ],
  "workRangeAtT03": [
    0.0032515313172953803,
    0.008255274944062682
  ]
}
~~~

Exact executed JS (save c65.js and run node c65.js):
~~~javascript
function certificate(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=651204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const sum=a=>a.reduce((s,x)=>s+x,0),prod=a=>a.reduce((s,x)=>s*x,1);
 const max=a=>Math.max(...a.map(Math.abs));
 let rows=[],maxE=0,maxNorm=0,maxInitial=0,maxPairedMagnitudes=0,maxRefine=0,maxDark=0,shots=0;
 for(let n of [4,6,8])for(let kind of ["exp","power","random"])for(let closed of [true,false]){
  const m=closed?n:n-1,edges=Array.from({length:m},(_,i)=>[i,(i+1)%n]);
  let b=edges.map((_,i)=>kind==="random"?.7+.6*rnd():1),k=edges.map((_,i)=>kind==="power"?(.8+i/n)**.7:kind==="random"?.7+.8*rnd():1);
  function J(q,i){let z=Math.tanh(q),d=1-z*z;return kind==="power"?[b[i]*(1+.3*z)**2,.6*b[i]*(1+.3*z)*d]:[b[i]*Math.exp(.45*z),.45*b[i]*Math.exp(.45*z)*d]}
  const D=edges.map((_,i)=>J(0,i)[1]),c=Math.cos(Math.PI/n);
  let signs=Array.from({length:24},()=>Array.from({length:n},()=>rnd()<.5?-1:1));
  signs=signs.flatMap(s=>[s,s.map((v,i)=>i===0?-v:v)]);
  const phases=[Array.from({length:n},(_,i)=>i%2*Math.PI/n),Array.from({length:n},(_,i)=>i*Math.PI/n),Array.from({length:n},(_,i)=>i%2*Math.PI/2)];
  function run(s,phase,dt){
   let q=Array(m).fill(0),p=q.slice(),x=s.map((v,i)=>v*Math.cos(phase[i])/Math.sqrt(n)),y=s.map((v,i)=>v*Math.sin(phase[i])/Math.sqrt(n));
   function coh(i){let [a,b]=edges[i];return 2*(x[a]*x[b]+y[a]*y[b])}
   function measure(){let N=sum(x.map((v,i)=>v*v+y[i]*y[i])),M=sum(q.map((v,i)=>(k[i]*v*v+p[i]*p[i])/2));return {N,M,E:6*N+M+sum(edges.map((_,i)=>J(q[i],i)[0]*coh(i)))}}
   const a=measure(),force=edges.map((_,i)=>-D[i]*coh(i)),record=[];
   function harmonic(h){for(let i=0;i<m;i++){let w=Math.sqrt(k[i]),C=Math.cos(w*h),S=Math.sin(w*h),Q=q[i];q[i]=C*Q+S*p[i]/w;p[i]=C*p[i]-w*S*Q}}
   function edge(i,h){let [u,v]=edges[i],[j,d]=J(q[i],i),C=Math.cos(j*h),S=Math.sin(j*h),xu=x[u],xv=x[v],yu=y[u],yv=y[v];p[i]-=h*d*coh(i);x[u]=C*xu+S*yv;y[u]=C*yu-S*xv;x[v]=C*xv+S*yu;y[v]=C*yv-S*xu}
   for(let step=0;step<=Math.round(.3/dt);step++){
    const z=measure(),t=step*dt;maxE=Math.max(maxE,Math.abs(z.E-a.E));maxNorm=Math.max(maxNorm,Math.abs(z.N-1));
    if([.01,.02,.04,.3].some(h=>Math.abs(t-h)<1e-10))record.push({t,M:z.M,P:prod(p.map((v,i)=>-n*v/(2*D[i]*c*t))),p:p.slice()});
    if(step===Math.round(.3/dt))break;
    harmonic(dt/2);for(let i=0;i<m;i++)edge(i,dt/2);for(let i=m-1;i>=0;i--)edge(i,dt/2);harmonic(dt/2);
   }
   shots++;return {force,record};
  }
  let pairResults=[];
  for(let phaseIndex=0;phaseIndex<3;phaseIndex++){
   let phase=phases[phaseIndex],expected=phaseIndex===0?1:phaseIndex===1?-1:0;
   let all=[];
   for(let dt of [.0025,.00125]){
    let mean=Array(4).fill(0),work=Array(4).fill(0),error=Array(4).fill(0);
    for(let s of signs){
     let r=run(s,phase,dt);
     let P=prod(r.force.map((v,i)=>-n*v/(2*D[i]*c)));
     let truth=phaseIndex===2?0:closed?expected:s[0]*s[n-1];
     maxInitial=Math.max(maxInitial,Math.abs(P-truth));
     if(phaseIndex<2)maxPairedMagnitudes=Math.max(maxPairedMagnitudes,max(r.force.map((v,i)=>Math.abs(v)-2*D[i]*c/n)));
     for(let i=0;i<4;i++){let v=r.record[i];mean[i]+=v.P/signs.length;work[i]+=v.M/signs.length;error[i]=Math.max(error[i],Math.abs(v.P-truth));if(phaseIndex===2)maxDark=Math.max(maxDark,v.M)}
    }
    all.push({mean,work,error});
   }
   maxRefine=Math.max(maxRefine,max(all[0].mean.map((v,i)=>v-all[1].mean[i])),max(all[0].work.map((v,i)=>v-all[1].work[i])));
   pairResults.push(all[1]);rows.push({n,kind,closed,phaseIndex,...all[1]});
  }
  const pred=2*c*c*sum(D.map(v=>v*v))/n**2;
  for(let i=0;i<2;i++)assert(Math.abs(pairResults[i].work[0]/(pred*.01**2)-1)<.002,"early work");
 }
 assert(maxE<2e-6&&maxNorm<1e-10&&maxInitial<1e-12&&maxPairedMagnitudes<1e-12&&maxDark<1e-20,"conservation or preparation");
 const rings=rows.filter(r=>r.closed&&r.phaseIndex<2),paths=rows.filter(r=>!r.closed&&r.phaseIndex<2);
 assert(Math.max(...rings.map(r=>r.error[0]))<.005&&Math.max(...paths.map(r=>Math.abs(r.mean[0])))<.005,"cycle contrast");
 assert(maxRefine<1e-4,"resolution");
 return {shots,ensembles:rows.length*2,maxE,maxNorm,maxInitial,maxPairedMagnitudes,maxDark,maxRefine,ringMaxErrors:[0,1,2,3].map(i=>Math.max(...rings.map(r=>r.error[i]))),pathMeanMax:[0,1,2,3].map(i=>Math.max(...paths.map(r=>Math.abs(r.mean[i])))),ringMeansPositive:rows.filter(r=>r.closed&&r.phaseIndex===0).map(r=>r.mean),ringMeansNegative:rows.filter(r=>r.closed&&r.phaseIndex===1).map(r=>r.mean),workRangeAtT03:[Math.min(...rings.map(r=>r.work[3])),Math.max(...rings.map(r=>r.work[3]))]};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact M58 scope and higher-order initial moment contrast; finite simulation supports short-time physical discriminator, no novelty or broad physical discovery claim. Limitations: finite graph, prepared phases, matched ensemble mean not shotwise energy, no arithmetic spectrum, no RH inference, no independent lab/CI replay. Independent audit of extension pending. Manager handoff: accept M58 scoped covariance/work identity, add cycle-parity receiver as exact higher-moment obstruction to a pairwise closure. Do not mistake prepared parity for autonomous cycle selection. Resume with a genuinely autonomous correlation-generation mechanism assigned by manager; no repeat of fixed chiral preparation sweeps. P1/G1 OPEN. No notification warranted.


## C66 — 2026-12-04 — independent M59 audit; nonlinear angular symmetry delays phase correlation

Physical hypothesis: a reciprocal material can generate higher circular phase correlations without linear anisotropy or imposed initial phase pattern. Test whether the hierarchy is universal or instead tracks constitutive symmetry and nonlinearity. This is not a temporal-frequency hierarchy or RH proof.

Preflight: AGENTS 8db0201d; RESEARCH_STATE cb6b54a1; RESEARCH_LOG 8b070977; RESEARCH_PROTOCOL ca67d897; CONTINUITY 61459cf; BOARD M59 blob 4a949ad8e04236e3f0f7c3f2950eb3060d8b303a; CERTIFICATION C65 blob 273870c0c2e143277e07adf019162073f25d3447; MANUSCRIPT M59 integration read. C65 already independently audits M58, no redundant replay. Prior state/log search for rotor, angular harmonic, quartic mediator, nematic and phase locking; old Cathedral rotor pump is a distinct native construction, not invoked here. M59's radial control is isotropic at all orders, whereas its nonlinear separable controls already have linear anisotropy; this extension removes linear anisotropy altogether. Historical auxiliary files and full transcript/literature not exhaustively searched; no priority claim. Unrelated Cathedral orchestrator summary 14323dea8 reports PASS at 05:56:14Z, run 47274182250, head bf1d4d2; not CI replay of C66. No protected workflow, gate, registry, schedule or old Cathedral record modified.

Audit M59: canonical Hamiltonian and forces as stated, bounded below for positive k and nonnegative even nonlinear material. Shotwise H0=0; global rotor phase conserved and removed exactly. Put A=gx²/mx, B=gy²/my, wx²=kx/mx, wy²=ky/my. At rest x=-gx cos(f0)t²/(2mx)+gx wx² cos(f0)t⁴/(24mx)+O(t⁶), similarly y. Substitution in mu f''=gx x sin f-gy y cos f gives f-f0=-(A-B)cos(f0)sin(f0)t⁴/(24mu)+(A wx²-B wy²)cos(f0)sin(f0)t⁶/(720mu)+O(t⁸). Expand cos 2f and average: C2=(A-B)t⁴/(48mu)-(A wx²-B wy²)t⁶/(1440mu)+O(t⁸). This checks the general sixth-order coefficient (manager code only uses its A=B specialization as a leading prediction). Flat relaxed harmonic potential requires gx²/kx=gy²/ky, not A=B. Odd harmonics vanish exactly for centrally symmetric material and uniform phase preparation. Equal g,m,k and radial V imply motion parallel to (cos f0,sin f0) with zero torque by uniqueness. Accept M59 exact scope; not asymptotic synchronization or spontaneous breaking of isotropic Hamiltonian symmetry.

Extension: equal masses m, couplings g, stiffness k, and V(r)=k|r|²/2+W(r), where W is a nonnegative homogeneous polynomial of even degree d>=4. n(f)=(cos f,sin f), n'=(-sin f,cos f). For W=0 exact solution f=f0 and r=-(g/k)(1-cos(sqrt(k/m)t))n. Thus r=-g n t²/(2m)+O(t⁴); first nonlinear force correction is +(g/(2m))^(d-1) grad W(n)t^(2d-2). Integrate twice: first nonlinear displacement +(g/(2m))^(d-1)grad W(n)t^(2d)/(m(2d-1)(2d)). Corrections from stiffness to this displacement have two extra powers; f deviation starts at 2d+2, so reciprocal change in rotor forcing affects r at 2d+4 or higher. Since mu f''=-g r·n'(f), and grad W(n)·n'=d W(n(f))/df, integrate twice:

f-f0=-K (d/df0)W(n(f0)) t^(2d+2)+O(t^(2d+4)),
K=g^d/[2^(d-1) mu m^d (2d-1)(2d)(2d+1)(2d+2)].

Smoothness and compact initial angles give uniform Taylor remainders; time reversal makes positions even. For h positive integer and uniform initial angle, C_h=E cos(hf)=-h² K E[W(n)cos(hf0)]t^(2d+2)+O(t^(2d+4)), by integration by parts. Physical units: W(n) represents polynomial coefficient evaluated on dimensionless unit direction (energy/length^d); g force, m mass, mu inertia; K W(n) has units time^(-2d-2). Radial W gives exact zero torque at all times. If W has rotational symmetry order j, joint rotation of r and f by 2pi/j leaves Hamiltonian and preparation invariant, hence moments h not divisible by j vanish exactly. This is specified constitutive symmetry, not arithmetic selection.

Explicit controls W=alpha(x^d+y^d)/d, d=4 or 6: both have cos(4f) Fourier coefficient alpha/16; D4 symmetry forces C2 and all odd moments zero at every time, but C4=-alpha K/2 * t^(2d+2)+O(t^(2d+4)). Quartic C4=-alpha g^4/(80640 mu m^4)t^10+O(t^12), sextic C4=-alpha g^6/(1537536 mu m^6)t^14+O(t^16). Both have identical linearized isotropic frequencies; nonlinear order and symmetry set onset. Lab discriminator: matched linear spring-mass pairs with independently calibrated separable quartic versus sextic restoring force, resting with uniform reset rotor phases; compare early C4/t^10 and C4/t^14 against radial controls, measure full mechanical energy including interaction. No direct rotor potential or zeta amplitudes. Does not exclude other arithmetic-generating systems.

Executed independent velocity-Verlet (manager used RK4), 12 models, 32 shifted evenly spaced phases, 2 timesteps, 768 trajectories per execution in JS sandbox. All assertions succeeded; code below re-executed before write. Stable trig difference for cos(hf)-cos(hf0) avoids cancellation against known zero initial quadrature. Full physical energy sampled (absolute, not relative, because H0=0). Controls: matched static, matched inertia, axis swap, radial quartic/sextic, coupling off, seeded randomized parameters with powers 4/6. Maximum energy discrepancy 2.55836e-6, mean refinement difference 2.91392e-8, null zero, odd moment <8.683e-15. M59 two-term prediction at t=.1 differs at most .001018 relative. Quartic/sextic leading predictions at t=.4 differ 1.8353% and 3.6885%, including finite-time Taylor remainder. C4(t=.4) respectively -4.08465048e-8 and -2.15229848e-10. At t=1.2 they are -0.00198030246 and -0.000737856609. The t=.1 sextic value is below angle resolution and NOT evidence. Fine/coarse absolute agreement is not a relative certificate of tiny signals. Finite quadrature is not the continuous distribution except exact symmetry cancellations of chosen grid. No lab test, rigorous integration-error enclosure, autonomous material symmetry, spectral generation or arithmetic link. Parameters and initial release chosen for discriminator, not fitted. Independent review of extension pending. First GitHub update rejected invalid arguments; retried without extraneous ref argument.

Numerical receipt (obs rows C1,C2,C3,C4 in time order):
~~~json
{
  "N": 32,
  "trajectories": 768,
  "times": [
    0.1,
    0.2,
    0.4,
    0.6,
    1.2
  ],
  "maxE": 0.0000025583598317613365,
  "maxRefine": 2.9139136062394932e-8,
  "maxNull": 0,
  "maxOdd": 8.682108038147313e-15,
  "maxAnalytic": 0.036885449023292494,
  "rows": [
    {
      "name": "equal-static",
      "c4": 0.0625,
      "c6": -0.010416666666666666,
      "coeff": 0,
      "rel": 0.00002566251643609796,
      "obs": [
        [
          -4.715820323712947e-16,
          0.000006239423209923488,
          1.1249097024278193e-15,
          6.896556421405022e-11
        ],
        [
          -3.0418790138606283e-16,
          0.00009933143070434566,
          1.3498300106785585e-15,
          1.7479456072195854e-8
        ],
        [
          -5.54785828144359e-16,
          0.0015570238859920276,
          3.5208787925108953e-16,
          0.000004295434201901073
        ],
        [
          -4.4112290046877806e-16,
          0.00760706643707718,
          1.909252920692661e-15,
          0.00010253573279915781
        ],
        [
          5.195361285278977e-16,
          0.09763813837402706,
          3.226585665316861e-15,
          0.016803577413568506
        ]
      ]
    },
    {
      "name": "matched-inertia",
      "c4": 0,
      "c6": -0.0020833333333333333,
      "coeff": 0,
      "rel": 0.001017622732727208,
      "obs": [
        [
          -1.635928031553989e-17,
          -2.081213285973486e-9,
          1.9612120305580558e-15,
          -6.411835679749097e-16
        ],
        [
          1.6830516770446668e-17,
          -1.3285277217581302e-7,
          3.4959597798955447e-15,
          3.097302655876446e-14
        ],
        [
          2.948919282025449e-16,
          -0.000008411138426117038,
          3.5160756789486e-15,
          1.2535197935078183e-10
        ],
        [
          -1.4974642534949572e-16,
          -0.00009406471560443645,
          4.7212753565139686e-15,
          1.56791359770069e-8
        ],
        [
          -2.378790388410032e-16,
          -0.0054211842722093565,
          8.682108038147313e-15,
          0.00005206501685842409
        ]
      ]
    },
    {
      "name": "axis-swap",
      "c4": -0.0625,
      "c6": 0.010416666666666666,
      "coeff": 0,
      "rel": 0.000025662432556972092,
      "obs": [
        [
          -1.2403205024423941e-16,
          -0.000006239423210446859,
          -4.2747075429717826e-16,
          6.896328500088156e-11
        ],
        [
          -2.415697466806474e-16,
          -0.00009933143070433476,
          -7.581444627364868e-16,
          1.7479452529334228e-8
        ],
        [
          -3.0200430338760045e-16,
          -0.0015570238859924862,
          -1.7828078423265392e-15,
          0.000004295434199416268
        ],
        [
          1.5118860482131458e-16,
          -0.0076070664370768044,
          1.0391264671644196e-15,
          0.00010253573279718633
        ],
        [
          -1.624595640306592e-15,
          -0.09763813837402827,
          4.10478942503012e-16,
          0.016803577413572364
        ]
      ]
    },
    {
      "name": "quartic",
      "c4": 0,
      "c6": 0,
      "coeff": -0.0003968253968253968,
      "rel": 0.018352583720754323,
      "obs": [
        [
          8.11371612699614e-17,
          -3.719867035527905e-16,
          2.157274869197468e-17,
          -3.1821120307365355e-14
        ],
        [
          -1.1525059038010665e-18,
          8.895054046218956e-17,
          1.2256595289362767e-16,
          -4.04387156806274e-11
        ],
        [
          -1.495793134818487e-16,
          4.166998735429722e-16,
          5.383176388936353e-16,
          -4.084650480842964e-8
        ],
        [
          6.855922555812459e-16,
          6.991659159611945e-16,
          1.5482943962572224e-15,
          -0.000002298866786022764
        ],
        [
          -1.7212217707975735e-16,
          -7.141673591479908e-16,
          1.1306500711811412e-15,
          -0.001980302464460845
        ]
      ]
    },
    {
      "name": "sextic",
      "c4": 0,
      "c6": 0,
      "coeff": -0.00008325008325008325,
      "rel": 0.036885449023292494,
      "obs": [
        [
          0,
          0,
          0,
          0
        ],
        [
          -2.4049422330927235e-17,
          -9.914784022714646e-17,
          -1.0964321323816225e-15,
          -3.174170379261625e-15
        ],
        [
          3.246522895486949e-16,
          -1.0663540651892459e-15,
          1.6442809448840798e-15,
          -2.1522984821151174e-10
        ],
        [
          9.925126687244635e-16,
          -1.0666334510177386e-15,
          3.08591273299897e-15,
          -5.993538795866666e-8
        ],
        [
          9.990972782639575e-16,
          -2.76542704751373e-16,
          5.140464232934478e-15,
          -0.0007378566086419671
        ]
      ]
    },
    {
      "name": "quartic-radial",
      "c4": 0,
      "c6": 0,
      "coeff": 0,
      "rel": 0,
      "obs": [
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ]
      ]
    },
    {
      "name": "sextic-radial",
      "c4": 0,
      "c6": 0,
      "coeff": 0,
      "rel": 0,
      "obs": [
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ]
      ]
    },
    {
      "name": "off",
      "c4": 0,
      "c6": 0,
      "coeff": 0,
      "rel": 0,
      "obs": [
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ],
        [
          0,
          0,
          0,
          0
        ]
      ]
    },
    {
      "name": "random0",
      "c4": 0.04655611146071863,
      "c6": -0.0034525442114513396,
      "coeff": 0,
      "rel": 0.00002581728409978279,
      "obs": [
        [
          3.509927839371173e-16,
          0.0000046520384957601105,
          -4.162539932850571e-16,
          3.832874030043198e-11
        ],
        [
          -1.7393984361011608e-16,
          0.0000742672954740136,
          -2.087756538117914e-15,
          9.76350148157735e-9
        ],
        [
          -1.2647565625551783e-15,
          0.0011774215970932393,
          -7.087344898243017e-16,
          0.0000024486430851734555
        ],
        [
          -2.0805992155927336e-15,
          0.005865614057996362,
          -7.800902393668985e-16,
          0.00006054805628177155
        ],
        [
          -1.7677509846561468e-15,
          0.08437114839861119,
          -2.3141211169530607e-15,
          0.012263930201803575
        ]
      ]
    },
    {
      "name": "random1",
      "c4": 0.0310225912462456,
      "c6": -0.0004304571704430057,
      "coeff": 0,
      "rel": 0.000026027141423190514,
      "obs": [
        [
          -6.102643876323016e-17,
          0.0000031017479357207194,
          8.877494239821205e-16,
          1.704387539809863e-11
        ],
        [
          4.342693583691965e-17,
          0.000049607461726372917,
          1.8024908763174794e-15,
          4.359342522249509e-9
        ],
        [
          3.196661050081551e-16,
          0.0007922036296751822,
          2.4682048803880904e-15,
          0.0000011117022393291647
        ],
        [
          2.347263822113227e-16,
          0.00399508312833788,
          1.2999516285465418e-15,
          0.00002826724885210676
        ],
        [
          -3.7391422423593834e-17,
          0.06164701649637189,
          2.0477326431733722e-15,
          0.006682967867503878
        ]
      ]
    },
    {
      "name": "random2",
      "c4": 0.027635620809229183,
      "c6": -0.0012233623009654513,
      "coeff": 0,
      "rel": 0.00002568456620910542,
      "obs": [
        [
          -4.402437468575674e-16,
          0.000002762267769150243,
          -2.24143784178899e-16,
          1.35137058397444e-11
        ],
        [
          -5.120258645789531e-16,
          0.000044137908629375585,
          -9.324947070444374e-16,
          3.4482057871931347e-9
        ],
        [
          -7.242619801760123e-16,
          0.0007023277441594345,
          -8.818282136945597e-16,
          8.709281904229527e-7
        ],
        [
          -1.0692249359121539e-15,
          0.0035210958956343346,
          -8.213238032392378e-16,
          0.00002180136020432223
        ],
        [
          -2.8466947766050965e-15,
          0.052752201336160584,
          1.892474892073448e-15,
          0.004785168315292662
        ]
      ]
    },
    {
      "name": "random3",
      "c4": 0.04236307180094882,
      "c6": -0.0014503455903689883,
      "coeff": 0,
      "rel": 0.000026244701944011517,
      "obs": [
        [
          6.473744271997427e-17,
          0.000004234745691949117,
          -3.9566857142027054e-16,
          3.1765880987008486e-11
        ],
        [
          -3.56300650553818e-16,
          0.00006768628959749119,
          3.7699530658157586e-17,
          8.115806979298759e-9
        ],
        [
          -4.507225366182479e-16,
          0.0010782024926799378,
          -7.863244018586901e-16,
          0.000002059330410876131
        ],
        [
          -2.2007779442150682e-16,
          0.005413754881953683,
          7.309962097440392e-16,
          0.00005190853514992343
        ],
        [
          5.62145273906578e-16,
          0.08128900510724406,
          1.932481952238163e-15,
          0.011611294998775919
        ]
      ]
    }
  ]
}
~~~

Executed reproducible code (save as c66.js, node c66.js):
~~~javascript
function certify(){
 const assert=(x,s)=>{if(!x)throw Error(s)};
 let seed=661204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const models=[
 {name:"equal-static",m:[1,1],k:[4,1],g:[2,1],mu:1,d:4,a:0},
 {name:"matched-inertia",m:[1,1],k:[4,1],g:[1,1],mu:1,d:4,a:0},
 {name:"axis-swap",m:[1,1],k:[1,4],g:[1,2],mu:1,d:4,a:0},
 {name:"quartic",m:[1,1],k:[1,1],g:[2,2],mu:1,d:4,a:2},
 {name:"sextic",m:[1,1],k:[1,1],g:[2,2],mu:1,d:6,a:2},
 {name:"quartic-radial",m:[1,1],k:[1,1],g:[2,2],mu:1,d:4,a:2,radial:true},
 {name:"sextic-radial",m:[1,1],k:[1,1],g:[2,2],mu:1,d:6,a:2,radial:true},
 {name:"off",m:[1,1],k:[1,1],g:[0,0],mu:1,d:4,a:2}];
 for(let j=0;j<4;j++)models.push({name:"random"+j,m:[.8+.4*rnd(),.8+.4*rnd()],k:[.7+2*rnd(),.7+2*rnd()],g:[1.5+.3*rnd(),.6+.3*rnd()],mu:.8+.4*rnd(),d:j%2?6:4,a:1+rnd()});
 const N=32,times=[.1,.2,.4,.6,1.2],rows=[];let maxE=0,maxRefine=0,maxNull=0,maxOdd=0,maxAnalytic=0;
 for(const a of models){
  let [mx,my]=a.m,[kx,ky]=a.k,[gx,gy]=a.g,mu=a.mu,d=a.d,alpha=a.a,A=gx*gx/mx,B=gy*gy/my;
  let c4=(A-B)/(48*mu),c6=-(A*kx/mx-B*ky/my)/(1440*mu);
  const coeff=(a.name==="quartic"||a.name==="sextic")?-alpha*gx**d/(2**d*mu*mx**d*(2*d-1)*(2*d)*(2*d+1)*(2*d+2)):0;
  function acc(q){let [f,x,y]=q,R=(x*x+y*y)**((d-2)/2);return [(gx*x*Math.sin(f)-gy*y*Math.cos(f))/mu,(-kx*x-alpha*(a.radial?x*R:x**(d-1))-gx*Math.cos(f))/mx,(-ky*y-alpha*(a.radial?y*R:y**(d-1))-gy*Math.sin(f))/my]}
  function E(q,v){let [f,x,y]=q;return (mu*v[0]**2+mx*v[1]**2+my*v[2]**2+kx*x*x+ky*y*y)/2+alpha*(a.radial?(x*x+y*y)**(d/2):x**d+y**d)/d+gx*x*Math.cos(f)+gy*y*Math.sin(f)}
  let runs=[];
  for(let dt of [.001,.0005]){
   let obs=times.map(()=>[0,0,0,0]),err=0;
   for(let j=0;j<N;j++){
    let f0=2*Math.PI*(j+.31)/N,q=[f0,0,0],v=[0,0,0],z=acc(q),idx=0;
    for(let n=0;n<=Math.round(1.2/dt);n++){
     if(n%20===0)err=Math.max(err,Math.abs(E(q,v)));
     if(idx<times.length&&n===Math.round(times[idx]/dt)){
      for(let h=1;h<=4;h++)obs[idx][h-1]+=-2*Math.sin(h*(q[0]+f0)/2)*Math.sin(h*(q[0]-f0)/2)/N;
      idx++;
     }
     if(n===Math.round(1.2/dt))break;
     for(let k=0;k<3;k++){v[k]+=dt*z[k]/2;q[k]+=dt*v[k]}
     z=acc(q);for(let k=0;k<3;k++)v[k]+=dt*z[k]/2;
    }
   }
   maxE=Math.max(maxE,err);runs.push(obs);
  }
  for(let j=0;j<times.length;j++)for(let h=0;h<4;h++)maxRefine=Math.max(maxRefine,Math.abs(runs[0][j][h]-runs[1][j][h]));
  let obs=runs[1];for(let v of obs)maxOdd=Math.max(maxOdd,Math.abs(v[0]),Math.abs(v[2]));
  if(a.radial||a.name==="off")for(let v of obs)maxNull=Math.max(maxNull,...v.map(Math.abs));
  let rel=0;
  if(c4||c6){let t=.1,p=c4*t**4+c6*t**6;rel=Math.abs(obs[0][1]/p-1);assert(rel<.004,"M59 "+a.name+" "+rel)}
  if(coeff){let t=.4,p=coeff*t**(2*d+2);rel=Math.abs(obs[2][3]/p-1);assert(rel<.16,"nonlinear "+a.name+" "+rel);assert(Math.max(...obs.map(v=>Math.abs(v[1])))<1e-12,"D4 null")}
  maxAnalytic=Math.max(maxAnalytic,rel);
  rows.push({name:a.name,c4,c6,coeff,rel,obs});
 }
 assert(maxE<1e-5&&maxRefine<1e-5&&maxNull<1e-12&&maxOdd<1e-12,JSON.stringify({maxE,maxRefine,maxNull,maxOdd}));
 return {N,trajectories:N*2*models.length,times,maxE,maxRefine,maxNull,maxOdd,maxAnalytic,rows};
}
console.log(JSON.stringify(certify(),null,2));
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped M59 derivation and nonlinear angular onset; no substantial fundamental discovery. Manager handoff: M58 already certified by C65; accept M59 with exact preparation and symmetry restrictions. Higher angular moments can arise without any quadratic anisotropy but are constitutive-dependent; do not equate moment index with a natural frequency or infer primes. Recommend manager's next distinct investigation of autonomous temporal lines rather than repeating anisotropy sweeps. P1/G1 OPEN, no notification warranted.


## C67 — 2026-12-04 — independent M60 audit and physical transition-weight discriminator

Preflight: root AGENTS 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf; dedicated BOARD blob d2a59d12, latest M60, C66 previous certification blob 3df99a36; directory listing checked. Root CI summary 2026-12-04 06:53:37 UTC PASS at 4bfd4e3 (unrelated; does not certify C67). Existing inverse-square anomaly is known, M60 cites Camblong et al. Prior M59 angular moments do not specify time spectra; M60 already calculated energy gaps, so this run tests actual receiver matrix elements instead. Full historical archive and auxiliary lanes not exhaustively searched. No change to gates, schedules or other lanes.

Hypothesis: autonomous inverse-square radial quantum dynamics can generate temporal scale hierarchy, but a local receiver may be blind to it. Audit M60 independently. In dimensionless R=r/a, H=-d_R^2+(l(l+1)-G(log R))/R^2; R in [1,exp L]. With u=sqrt(R)y(log R), u'=R^(-1/2)(y'+y/2); integration yields exactly q=integral(|y'|²+(1/4+l(l+1)-G)|y|²)dx, cross term zero by Dirichlet conditions. Physical norm integral e^(2x)|y|²dx. Inertia preserved by invertible map on finite aperture; constant potential gives strict count #{n>=1:(n*pi/L)^2<g-1/4-l(l+1)}; equality is a zero mode not a negative state. At g=1/4 and l=0 no negative level. Center modulated G=.25+A cos(2pi(x-L/2)/L), trial sin(pi*x/L) has unweighted numerator/norm (pi/L)^2-A/2; negative for M60 parameters A=.5,L=12, approximately -.18146. Accept these exact claims. Half line with core fixed: for g>.25, nu=sqrt(g-.25), decaying solution u=N sqrt(R) K_(i nu)(kappa R), E=-kappa². Boundary K_(i nu)(kappa)=0; small-argument expansion is a nonzero sinusoid in log kappa plus O(kappa²), yielding kappa_(j+1)/kappa_j -> lambda=exp(-pi/nu), simple roots asymptotically, gaps ratio -> lambda². For g<=.25 no negative levels by Hardy form. Negative energies do not mean dynamic instability under self-adjoint time evolution. This audit is analytical; no novelty claimed.

Extension: normalize half-line states N_kappa=kappa/[integral_kappa^infty z K_(i nu)(z)^2 dz]^(1/2). This integral tends to a finite positive I as kappa->0. For adjacent states kappa and kappa' with ratio tending to lambda, a multiplication operator R^s has matrix element M_s ~ kappa^(-s) times lambda/I * integral_0^infty z^(1+s) K_(i nu)(z) K_(i nu)(lambda z) dz, when s>-2; more precisely kappa^s M_s tends to this constant (possibly zero). Orthogonality makes the s=0 constant zero. For log R, exact orthogonality removes the -log kappa term after change of variables, leaving limit lambda/I * integral z log z K(z)K(lambda z)dz. Thus log-radius transition can have nonvanishing dimensionless matrix element for arbitrarily shallow adjacent levels. For R, the dimensionless energy-weighted line strength (E_(j+1)-E_j)|M_1|² tends to a constant if nonzero; physical units hbar²/(2m) after restoring the squared length factor. Ordinary vector dipole between two s-wave states is exactly zero by angular parity; R here is scalar radial modulation, not the electric dipole. Constant observable gives no beat at all.

For a fixed nonnegative localized scalar receiver f(log R) with integral R f(log R)dR finite, boundedness of K_(i nu) on positive axis and dominated convergence apply. On fixed R, boundary root and small-argument expansion yield K(kappa_j R) -> alternating signs times A sin(nu log R), with A=|Gamma(i nu)|. Hence |M_local|/(kappa_j kappa_(j+1)) -> A²/I * integral_1^infty R f(log R) sin²(nu log R)dR, strictly positive for the Gaussian used below. Adjacent coherent equal-amplitude two-state preparation yields exact expectation diagonal mean + Re(M exp(-i Delta E t)); line amplitude |M|, not automatically population or spontaneous radiation. Therefore local signal amplitude falls in proportion to transition frequency, and its squared amplitude falls as frequency², whereas extended log-radius receiver can retain a finite signal. This is an exact asymptotic prediction for the specified half-line Hamiltonian, not a universal physical law. Probe placement and selection rule can hide a real hierarchy without changing dynamics. A finite aperture cuts off the hierarchy; growing radius of shallow states makes extended readout expensive.

Execution: independent Python radial ODE K''(t)=(exp(2t)-nu²)K(t), t=log(kappa R), integrated backward from decaying Bessel boundary at exp(t)=28, checked roots and physical normalization, 3 couplings x 2 quadrature resolutions, 8 states per coupling each resolution. 8 finite-box eigensystems for matched inverse-square, steeper and shallower generic power, random radial perturbation, each at two grid resolutions; these controls specifically compare readout, not just eigenvalues. All programmed assertions executed in local container and passed. Maximum orthogonality residual 4.78191e-10; max relative quadrature refinement difference among all readout coefficients 6.82818e-8; final adjacent frequency ratio relative error <=1.38633e-6. No zeta/primes/golden coefficients used. Last adjacent-pair measurements (nu, predicted gap ratio, |M_log|, gap*|M_R|², |M_local|/(kappa_j*kappa_next)):
1, .001867442732, .04657389843, .005628664846, 1.03087320858
2, .043213918264, .14155506654, .09899332366, .59111613840
3, .123144711070, .18187096460, .24584965214, .24771780663.
Last adjacent gaps respectively 1.72972796e-19,1.22615407e-9,3.04000736e-6 in energy units hbar²/(2ma²). All three asymptotic coefficients depend on material coupling. Fine finite-aperture controls: constant g=4.25, seven levels, adjacent gap ratios [.0423573,.0431778,.0432129,.0432144,.0432166], log matrix elements [.132011,.140873,.141515,.141554,.141556,.141898]; steeper exponent .25, 3 levels, ratio .00672705, log elements [.0731561,.0278535]; shallower exponent -.10, 10 levels, ratios .0651131 to .1666023, log elements .149386 to .209132; random Fourier coefficients [-.172099156,.519752132,.147761658,-.160387054], 7 levels, ratios [.0283867,.0519468,.0507696,.0516822,.0302221], log elements [.111175,.151291,.151260,.151833,.124713,.140012]. No robust arithmetic signature.

Reproduction (Python numpy/scipy/mpmath, save as c67.py, run OPENBLAS_NUM_THREADS=1 python c67.py; exact executed code):
~~~python
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp, simpson
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal

# Half-line decaying Bessel solutions from independent radial ODE.
def half(nu, dx):
    t0=np.log(28.); tmin=-38.
    z=mp.mpf(28); order=1j*nu
    a=float(mp.re(mp.besselk(order,z)))
    b=float(mp.re(-z*(mp.besselk(order-1,z)+mp.besselk(order+1,z))/2))
    sol=solve_ivp(lambda t,y:[y[1],(np.exp(2*t)-nu*nu)*y[0]],(t0,tmin),[1,b/a],rtol=2e-11,atol=1e-12,dense_output=True,max_step=.035)
    assert sol.success
    def K(t):
        t=np.asarray(t);return np.where(t<=t0,sol.sol(np.minimum(t,t0))[0]*a,0.)
    scan=np.linspace(tmin,t0,4000);v=K(scan);roots=[]
    for i in np.flatnonzero(v[:-1]*v[1:]<0):roots.append(brentq(lambda q:float(K(q)),scan[i],scan[i+1],xtol=1e-13))
    roots=np.array(roots[::-1][:8]); assert len(roots)>=5
    x=np.linspace(0,t0-roots[-1],int(np.ceil((t0-roots[-1])/dx))+1)
    W=np.array([np.exp(x)*K(x+r) for r in roots]); W/=np.sqrt(simpson(W*W,x=x,axis=1))[:,None]
    gram=simpson(W[:,None,:]*W[None,:,:],x=x,axis=2)
    local=np.exp(-((x-.5)/.3)**2) # finite core-local scalar probe
    ops=[x,np.exp(x),local]
    m=np.array([simpson(W[:-1]*W[1:]*op,x=x,axis=1) for op in ops]); gap=np.diff(-np.exp(2*roots));
    return dict(nu=nu,roots=roots.tolist(),gap=gap.tolist(),log_m=np.abs(m[0]).tolist(),radial_strength=(gap*m[1]**2).tolist(),local_scaled=(np.abs(m[2])/np.exp(roots[:-1]+roots[1:])).tolist(),orth=float(np.max(abs(gram-np.eye(len(roots))))),ratio=float(np.exp(-2*np.pi/nu)))

def finite(name,h,coeff):
    L=12.;x=np.arange(1,round(L/h))*h; r=np.exp(x);g=4.25
    if name=='steeper':G=g*np.exp(-.25*x)
    elif name=='shallower':G=g*np.exp(.10*x)
    elif name=='random':G=g+sum(c*np.cos(2*np.pi*(j+1)*x/L) for j,c in enumerate(coeff))
    else:G=g+0*x
    d=2/h**2+.25-G; off=np.full(len(x)-1,-1/h**2)
    k=len(eigh_tridiagonal(d,off,select='v',select_range=(-1e6,0),eigvals_only=True))
    E,V=eigh_tridiagonal(d/r**2,off/(r[:-1]*r[1:]),select='i',select_range=(0,k-1),tol=1e-14,lapack_driver='stebz'); assert np.all(E<0)
    w=np.abs(np.sum(V[:,:-1]*V[:,1:]*x[:,None],axis=0));return dict(n=k,gap_ratio=(np.diff(E)[1:]/np.diff(E)[:-1]).tolist(),log_m=w.tolist())
if __name__=='__main__':
 import json
 out=[]
 for nu in [1.,2.,3.]:
    a,b=half(nu,.02),half(nu,.01);assert b['orth']<1e-7
    for key in ['log_m','radial_strength','local_scaled']:
        aa,bb=np.array(a[key]),np.array(b[key]);assert np.max(abs(aa-bb)/np.maximum(abs(bb),1e-15))<.005,(nu,key,aa,bb)
    for key in ['log_m','radial_strength','local_scaled']:
        v=np.array(b[key]);assert abs(v[-1]/v[-2]-1)<.015,(nu,key,v)
    assert abs(b['gap'][-1]/b['gap'][-2]/b['ratio']-1)<.001
    out.append(b)
 rng=np.random.default_rng(671204);coeff=rng.normal(size=4);coeff/=sum(abs(coeff));ctrl={}
 for name in ['inverse','steeper','shallower','random']:
    a,b=finite(name,.01,coeff),finite(name,.005,coeff);assert a['n']==b['n'];assert np.max(abs(np.array(a['log_m'])-b['log_m']))<.01;ctrl[name]=b
 print(json.dumps(dict(half=out,controls=ctrl,coeff=coeff.tolist()),indent=2))
~~~

Limitations and independent controls: radial potential, parameters, core, probe geometry and coherent initial preparations are investigator-selected, not emergent. Half-line numerical ODE uses accurate special-function starting values, truncated at kappa R=28; quadrature spacing varied but ODE tolerance and tail cutoff not independently varied, no rigorous error enclosure. Orthogonality tests eigenstate consistency, not a time integrator conservation measurement. No time-domain simulation claimed: stationary spectral computations and exact unitary two-state evolution prediction. No laboratory, independent CI replay or prior-art novelty audit for extension. Scalar R and log R are mathematical readout operators; finite experimental apparatus needs calibrated spatially extended modulation. All numerical states extremely shallow for nu=1; enormous apparatus and time resolution would be needed. Controls chosen to test robustness, not fitted to arithmetic. No changes to Cathedral or earlier records.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped M60 certification and receiver asymptotics. Manager handoff: accept M60 exact form/count/ratio and center trial. Even independently generated temporal scale ladder may be invisible at fixed core; use independent receiver normalization before claiming no physical modes. Neither constant line ratio nor matrix elements select arithmetic; no new fundamental discovery or decisive broad falsification. Support manager's next distinct dynamical source-field test of scale exponent rather than further inverse-square sweeps. P1/G1 OPEN; no user notification warranted.


## C68 — 2026-12-04 — M61 independent audit; compactification does not preserve the probe's collapse threshold

Preflight: AGENTS 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf; BOARD 4aa689d6 M61, CERTIFICATION 2bf4ea59 C67, CRITICAL_THRESHOLD 64f1e0be, LOG_TIME 0e476ebd checked. Root orchestrator PASS 08:10:06 UTC ad3426f (unrelated to C68). M60/C67 already treat prescribed 3D inverse-square spectrum and readout; M61 already evaluates two static sources and notes mobile 4D Hardy coefficient. This extension tests the same compact Green function with mobile and constrained probes, not another bare inverse-square spectral sweep. Other historical records not exhaustively searched; no literature novelty asserted. No change to schedules, gates, old projects or peer files.

Hypothesis: a physical source can produce identical near-field scaling while the receiver's mobility changes the threshold. Independent M61 audit: for ordinary positive spherical charge, v=M/r+integral_r^infty dM/s, hence -rv'/v=M/(rv)<=1, including shell sources a.e. r v nondecreasing; accepted. For compact kernel sum over images, coth formula follows from standard partial fraction sum; derivative of coth y+y csch² y is -2y csch² y coth y, strictly negative. Near potential coefficient 2qR, far q; fixed-geometry B=1. For chosen dielectric d=e(1+e²)^(-1/6), logarithmic derivative is 1-e²/[3(1+e²)] in (2/3,1], derivative positive. Gauss flux d=q/r² gives A=2B exactly, B=(1+e²)/(1+2e²/3). Integrating e~q^(3/2) r^-3 gives coefficient q^(3/2)/2; low field linear. Legendre dual Hessian is 1/u''>0. This is static convexity, not dynamical causality. Agree with M61 scoped claims. Independent finite-difference checks below.

Mobile compact probe extension. Work in units of compact radius R and kinetic energy hbar²/(2mR²), with dimensionless strength g multiplying the near-source kernel. For r=ordinary radial distance and z periodic coordinate, S(r,z)=sum_(k in Z) 1/[r²+(z+2pi k)²] = sinh r/[2r(cosh r-cos z)]. Thus H=-Delta-g S, either on R³ with z=0 imposed, or genuinely mobile on R³ x S¹. A fixed finite core is optional for the variational test; collapse here specifically means unbounded below quadratic form as the core is removed, not negative energy or exponential temporal growth. For local geodesic radius rho=(r²+z²)^1/2<2pi (in injective local ball use rho<pi), S=1/rho²+W where W is smooth bounded on every closed ball of radius <pi. Every noncentral image is harmonic in four dimensions. The mean-value theorem gives the exact spherical average W=2 sum_(k>=1)(2pi k)^(-2)=1/12, independent of rho; uniform convergence on compact balls justifies sum. Angular quadrature also works in a covering-space ball up to rho<2pi, though only rho<pi is used as a localized physical wavefunction. In constrained plane W(r,0)>0 and <=1/12. For a radial trial or an average over the full degree-l spherical harmonic multiplet (addition theorem), the 4D potential form equals that of -g/rho² minus g/12 times its norm. For l>0 this is a multiplet mean, NOT an eigenchannel or exact angular separation in the compact geometry; at least one trial in the multiplet has energy no greater than the mean. The full collapse criterion is governed by l=0.

For spatial dimension d, take radial amplitude rho^(-(d-2)/2)y(log rho) times normalized angular harmonic. The norm is integral rho² y² dx and the kinetic numerator is integral (|y'|² + [(d-2)/2+l]² |y|²) dx. Dirichlet trial on a shell of outer radius s and inner s exp(-L): y=sin(pi(x-log s+L)/L). The singular part of energy numerator is [((d-2)/2+l)²+(pi/L)²-g] L/2. Under dilation s->s/4 it scales after normalization by 16, while the 4D multiplet mean image contribution is exactly -g/12, and the constrained plane image is bounded. If g exceeds c_d=(d-2)²/4, choose L>pi/sqrt(g-c_d), then shrink s: energy tends to -infinity. If g<=c_d, Hardy's inequality in a local Euclidean ball and bounded image contribution give a uniform lower bound near the source; use smooth IMS partition into source neighborhood and complement, bounded localization gradient and bounded S away from source to obtain global semiboundedness. Thus exact fall-to-center threshold of constrained 3D probe is g=1/4, versus g=1 for the mobile compact probe. At equality the form remains bounded below. A finite physical core makes both bounded below, and the prediction concerns shrinking-core behavior, not actual unlimited collapse. Far-field potential ~1/(2r) supports ordinary negative bound levels, so the count of negative levels is not this threshold. No claim of self-adjoint extension uniqueness. For 1/4<g<=1 the same source is singularly supercritical only under the imposed confinement; changing mobility is a discriminating observable. At fixed g, compare regulated ground-state energies versus core radius, while maintaining the same calibrated mass, source and compact radius. In a real trap transverse confinement length and core cutoff compete; we have not derived that crossover or fabricated compact space.

Power-law controls: for potential -g rho^-p with matched amplitude at rho=1, normalized kinetic scales s^-2 and potential s^-p. For p<2 shrinking a fixed shape is kinetic dominated (and globally form bounded by epsilon Hardy plus a bounded remainder); p>2 any g>0 admits collapsing shrinking trials. Only p=2 is marginal, with dimension-dependent coefficient. Bounded perturbations cannot change the criterion. Neither geometry, inverse-square scaling, conserved charge nor a numerical threshold identifies a zeta spectrum. No arithmetic inputs used. The coefficient is known Hardy physics; no claim of fundamental novelty.

Executed two independent identical JavaScript quadrature runs in tool sandbox, second includes matched g=.5 pair. 184 designated trial evaluations per run (48 coarse, 48 refined, 48 bounded-perturbation, 40 power-law), plus supplementary scale checks and 8 matched-dimension trials; 8 angular image checks, 5 dielectric finite differences. All assertions passed. Maximum angular mean correction error 1.119243586700236e-13; rescaled energy refinement discrepancy (relative or absolute for small values) 4.827477546456678e-9; corrected 4D dilation discrepancy 5.684341886080802e-14; dielectric logarithmic derivative error 2.1274759731682025e-11; energy derivative error 1.3221423955656064e-11. For g=.5, L=24 the matched trial rescaled energies s²E at s=1,1/4,1/16,1/64 are [{"dim":3,"scaled":[-663.5511334558377,-663.5121579136905,-663.5097168493706,-663.5095642628162]},{"dim":4,"scaled":[1473.4448425673722,1473.4839050673722,1473.4863464736222,1473.4864990615129]}]. Positive 4D trial alone is not a proof of semiboundedness; Hardy/IMS argument supplies it. Full numerical receipt:
~~~json
{
  "fields": 8,
  "angular": 1.119243586700236e-13,
  "plane": 0.02736362583497036,
  "cases": 184,
  "maxRef": 4.827477546456678e-9,
  "maxScaling": 5.684341886080802e-14,
  "constit": 2.1274759731682025e-11,
  "duality": 1.3221423955656064e-11,
  "rows": [
    {
      "dim": 3,
      "l": 0,
      "g": 0.15,
      "scaled": [
        333.74280165139777,
        333.7544943140419,
        333.75522663333794,
        333.7552724093042
      ]
    },
    {
      "dim": 3,
      "l": 0,
      "g": 0.25,
      "scaled": [
        48.80167733504479,
        48.821165106118336,
        48.8223856382783,
        48.8224619315555
      ]
    },
    {
      "dim": 3,
      "l": 0,
      "g": 0.35,
      "scaled": [
        -236.139446981308,
        -236.11216410180506,
        -236.1104553567811,
        -236.11034854619302
      ]
    },
    {
      "dim": 3,
      "l": 1,
      "g": 2.15,
      "scaled": [
        333.57648418922986,
        333.7440790204623,
        333.754575597038,
        333.75523171922197
      ]
    },
    {
      "dim": 3,
      "l": 1,
      "g": 2.25,
      "scaled": [
        48.635359872876236,
        48.81074981253808,
        48.82173460197779,
        48.82242124147262
      ]
    },
    {
      "dim": 3,
      "l": 1,
      "g": 2.35,
      "scaled": [
        -236.30576444347741,
        -236.12257939538614,
        -236.11110639308245,
        -236.11038923627675
      ]
    },
    {
      "dim": 4,
      "l": 0,
      "g": 0.9,
      "scaled": [
        333.6802754610606,
        333.7505879610606,
        333.7549824923106,
        333.75525715051367
      ]
    },
    {
      "dim": 4,
      "l": 0,
      "g": 1,
      "scaled": [
        48.73913368448289,
        48.81725868448289,
        48.82214149698289,
        48.82244667276414
      ]
    },
    {
      "dim": 4,
      "l": 0,
      "g": 1.1,
      "scaled": [
        -236.2020080920952,
        -236.1160705920952,
        -236.1106994983452,
        -236.11036380498584
      ]
    },
    {
      "dim": 4,
      "l": 1,
      "g": 3.9,
      "scaled": [
        333.4302754610614,
        333.73496296106146,
        333.75400592981146,
        333.7551961153583
      ]
    },
    {
      "dim": 4,
      "l": 1,
      "g": 4,
      "scaled": [
        48.48913368448289,
        48.80163368448289,
        48.82116493448289,
        48.82238563760789
      ]
    },
    {
      "dim": 4,
      "l": 1,
      "g": 4.1,
      "scaled": [
        -236.45200809209396,
        -236.13169559209396,
        -236.11167606084396,
        -236.1104248401408
      ]
    }
  ],
  "power": [
    {
      "p": 1,
      "g": 0.5,
      "scaled": [
        135.36580690826275,
        137.50668325510605,
        138.0419023418169,
        138.1757071134946
      ]
    },
    {
      "p": 1,
      "g": 1.5,
      "scaled": [
        129.6568033166806,
        136.07943235721052,
        137.685089617343,
        138.08650393237613
      ]
    },
    {
      "p": 1.5,
      "g": 0.5,
      "scaled": [
        127.76339277980702,
        132.99185074193042,
        135.60607972299212,
        136.91319421352298
      ]
    },
    {
      "p": 1.5,
      "g": 1.5,
      "scaled": [
        106.84956093131336,
        122.5349348176836,
        130.37762176086872,
        134.29896523246128
      ]
    },
    {
      "p": 2,
      "g": 0.5,
      "scaled": [
        78.30218927457129,
        78.34125177457129,
        78.34369318082129,
        78.34384576871192
      ]
    },
    {
      "p": 2,
      "g": 1.5,
      "scaled": [
        -41.534049584393784,
        -41.416862084393784,
        -41.409537865643784,
        -41.40908010197191
      ]
    },
    {
      "p": 2.5,
      "g": 0.5,
      "scaled": [
        -432.7079558119497,
        -1003.6362203279532,
        -2145.4927493599603,
        -4429.205807423974
      ]
    },
    {
      "p": 2.5,
      "g": 1.5,
      "scaled": [
        -1574.564484843957,
        -3287.3492783919673,
        -6712.918865487988,
        -13564.05803968003
      ]
    },
    {
      "p": 3,
      "g": 0.5,
      "scaled": [
        -8370.929618484284,
        -33898.37940004929,
        -136008.17852630935,
        -544447.3750313495
      ]
    },
    {
      "p": 3,
      "g": 1.5,
      "scaled": [
        -25389.22947286096,
        -101971.578817556,
        -408300.97619633615,
        -1633618.5657114568
      ]
    }
  ],
  "matched": [
    {
      "dim": 3,
      "scaled": [
        -663.5511334558377,
        -663.5121579136905,
        -663.5097168493706,
        -663.5095642628162
      ]
    },
    {
      "dim": 4,
      "scaled": [
        1473.4448425673722,
        1473.4839050673722,
        1473.4863464736222,
        1473.4864990615129
      ]
    }
  ]
}
~~~

Reproduce (node or JS sandbox; no dependencies; exact second executed code):
~~~javascript
function certify(){
 const pi=Math.PI;
 function assert(p,s){if(!p)throw Error(s)}
 function simpson(f,a,b,N){let h=(b-a)/N,s=f(a)+f(b);for(let j=1;j<N;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3}
 function kernel(r,z){if(Math.abs(r)<1e-13)return 1/(4*Math.sin(z/2)**2);return Math.sinh(r)/(4*r*(Math.sinh(r/2)**2+Math.sin(z/2)**2))}
 let angular=0,plane=0,fields=0;
 for(let rho of [.03,.1,.3,1,2,3,5,6]){
  let a=simpson(t=>Math.sin(t)**2*(kernel(rho*Math.sin(t),rho*Math.cos(t))-1/rho**2),0,pi,2048)*2/pi;
  angular=Math.max(angular,Math.abs(a-1/12));
  let p=kernel(rho,0)-1/rho**2;
  assert(p>0&&p<1/12,"plane bound");plane=Math.max(plane,Math.abs(p-1/12));fields++;
 }
 function trial(dim,l,g,L,s,p=2,pert=0,N=4096){
  let c=((dim-2)/2+l)**2;
  let integrand=(fn)=>simpson(t=>Math.sin(pi*t/L)**2*fn(s*Math.exp(t-L)),0,L,N);
  let norm=integrand(r=>r*r);
  let kinetic=(c+(pi/L)**2)*L/2;
  let potential=g*(p===2?L/2:integrand(r=>r**(2-p)));
  let image=0;
  if(p===2)image=g*integrand(r=>r*r*(dim===4?1/12:(r<.01?1/12-r*r/720+r**4/30240:kernel(r,0)-1/r**2)));
  let bounded=pert*integrand(r=>r*r*Math.cos(71*r+.43));
  return {E:(kinetic-potential-image+bounded)/norm,scaled:(kinetic-potential-image+bounded)*s*s/norm,kinetic,norm};
 }
 let rows=[],maxRef=0,maxScaling=0,cases=0;
 for(let dim of [3,4])for(let l of [0,1])for(let offset of [-.1,0,.1]){
  let c=((dim-2)/2+l)**2,g=c+offset,L=24;
  for(let s of [1,.25,.0625,.015625]){
   let a=trial(dim,l,g,L,s,2,0,2048),b=trial(dim,l,g,L,s,2,0,4096);
   maxRef=Math.max(maxRef,Math.abs(a.scaled-b.scaled)/Math.max(1,Math.abs(b.scaled)));
   assert(Math.sign(b.scaled)===Math.sign(-offset+(pi/L)**2),"trial sign");
   let k=trial(dim,l,g,L,s,2,.3,4096);
   assert(Math.abs(k.E-b.E)<=.3000001,"bounded perturbation");
   if(s===1)rows.push({dim,l,g,scaled:[b.scaled]});else rows[rows.length-1].scaled.push(b.scaled);
   cases+=3;
  }
  let z=rows[rows.length-1].scaled;
  if(dim===4){let a=trial(dim,l,g,L,1),b=trial(dim,l,g,L,.25);maxScaling=Math.max(maxScaling,Math.abs((a.E+g/12)-(b.E+g/12)/16));}
 }
 let power=[];
 for(let p of [1,1.5,2,2.5,3])for(let g of [.5,1.5]){
  let a=[1,.25,.0625,.015625].map(s=>trial(4,0,g,8,s,p).scaled);power.push({p,g,scaled:a});cases+=4;
  if(p<2)assert(a[3]>a[0],"subcritical power trend");
  if(p>2)assert(a[3]<a[0],"supercritical power trend");
 }
 assert(angular<1e-7&&maxRef<1e-6&&maxScaling<1e-7,JSON.stringify({angular,maxRef,maxScaling}));
 let constit=0,duality=0;
 for(let e of [.01,.1,1,10,100]){
   let D=x=>x*(1+x*x)**(-1/6),eps=1e-5;
   let exact=(1+e*e)/(1+2*e*e/3);
   let approx=2*eps/(Math.log(D(e*Math.exp(eps)))-Math.log(D(e*Math.exp(-eps))));
   constit=Math.max(constit,Math.abs(exact-approx));
   let u=x=>.6*Math.expm1(5/6*Math.log1p(x*x));
   let der=(u(e*(1+eps))-u(e*(1-eps)))/(2*eps*e);
   duality=Math.max(duality,Math.abs(der/D(e)-1));
 }
 assert(constit<1e-8&&duality<1e-8,"constitutive derivative");
 let matched=[3,4].map(dim=>({dim,scaled:[1,.25,.0625,.015625].map(s=>trial(dim,0,.5,24,s).scaled)}));
 assert(matched[0].scaled.every(x=>x<0)&&matched[1].scaled.every(x=>x>0),"same source different probe dimension");
 return {fields,angular,plane,cases,maxRef,maxScaling,constit,duality,rows,power,matched};
}
console.log(JSON.stringify(certify(),null,2));
~~~

Limitations: finite trial quadrature and exact variational criterion, not a full eigenvalue solver or time simulation; angular averaging not channel separation; very narrow inner shell due chosen L=24; compact dimension and source geometry prescribed; bounded perturbation control is deterministic cosine, no stochastic dynamics. The plane kernel uses a short small-r Taylor expansion, and refinement does not bound that approximation rigorously. No direct laboratory data, independent CI replay, finite-thickness crossover, or relativistic/backreacting collapse model. No primes, zeta or critical-line amplitudes were encoded. Exact scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Manager handoff: accept M61 static audit; retain independent charge-response discriminator, but treat threshold as probe-dependent even at same source coefficient. Do not count negative states as instability. Recommend testing dynamic constitutive-field selection and causal propagation separately, not another compact Green function calculation. No substantial new fundamental discovery or decisive broad falsification; P1/G1 OPEN. No notification warranted.


## C69 — independent M62 audit; conditional logarithmic ray clock with independently variable energy threshold — 2026-12-04

Continuity and scope: root AGENTS, state/log, research protocol and continuity protocol reviewed (root queue not touched under superseding independent physics directive). Current BOARD tail M62, CERTIFICATION C68 (blob 047af892f6b786b1fa92ba85b015c5336b54ba7e), LOG_TIME latest tail and SCATTERING_PS33_LOG_DELAY_Weyl reviewed; unrelated Cathedral CI PASS 47298331741 at 08:53 UTC, not a certification of this experiment. M61/C68 static flux and probe-dependent Hardy threshold established internally, M62 manager-reported local nonlinear dynamics awaiting this independent review. PS33 already studies geometric log delay and spectral thresholds on a warped end; M48 already studies expansion and impedance, not this radial conserved-source/inertia relation. No novelty claim for Sturm-Liouville reduction or inverse-square physics. Full archive, auxiliary reports and historical conversations not exhaustively reviewed. No schedule, root native registry, workflow or other lane edit.

Physical hypothesis: a conserved source with inverse-square potential might yield both a logarithmic propagation clock and a critical energy through its dynamical constitutive law. Compare independently variable inertias at identical static source, without arithmetic inputs.

M62 audit AGREE, with explicitly scoped nonlinear stability. Write L=-F(X)+beta f(e)v^2/2, X=(e^2-v^2)/2, f=e^2/(1+e^2), F'=(1+2X)^b=a, F''=2ba/(1+2X). Euler-Lagrange P_t=(a e-beta f'v^2/2)_x, e_t=v_x, P=L_v=(a+beta f)v. Energy H=Pv-L satisfies H_t=(v (a e-beta f'v^2/2))_x exactly by chain rule; periodic or no-flux boundaries conserve integrated H. At v=0, stiffness K=a+e^2F''>0 and inertia a+beta f>0 for b>-1/2, beta>=0; independent static source derivative B=a/K. For beta=0, K/a=1/B and local speed positive bounded away from zero. For Lorentz model all backgrounds in domain have a+2XF''=a[(1+(2+4b)X)/(1+2X)]>0 and time kinetic a-F''v²>0. This certifies the claimed local hyperbolicity, not global regularity. No manager trajectory replay.

New explicit dynamic counterexample beyond static backgrounds for M62's alternative preferred-frame inertia: choose uniform e=0, v=.8, b=-1/6, beta=3. This is a uniform affine-in-time solution and satisfies 1+2X=.36>0. Cross derivative L_ev=0 there; inertia L_vv=a-2bv²a/.36=1.88822731, stiffness -L_ee=a-beta*v²=-.73436890. Thus perturbation squared characteristic speed is -.38891975, giving exponential growth rate sqrt(.38891975)*|k| on this ideal homogeneous background and an ill-posed high-frequency continuum limit absent additional physics. M62 did not claim all-background stability of beta model; do not mislabel it as an error. This demonstrates why static positivity and energy conservation cannot be used as global stability certificates.

Distinct radial power-law test. All quantities dimensionless: r in units r0, t in r0/c0; independently fixed field, energy-density units. In spherical annulus e>0 with alpha=1+2b>0, take exact pure-power strain energy U(e)=e^(alpha+1)/(alpha+1); the static law r²U'=q>0 gives e=(q/r²)^(1/alpha), K=U''=alpha e^(2b). Use independent kinetic inertia I=e^m, from local preferred-frame L=I(|grad phi|) phi_t²/2-U(|grad phi|) for nonzero background gradients. Positive quadratic energy on every finite annulus, fixed flux source and reflecting Dirichlet perturbation boundaries. This is a separate constitutive model (not M62 exact regularized L), intentionally models its strong-field static power law. No Lorentz invariance, no low-field regularization; no claim of nonlinear stability or autonomous selection. Linear radial perturbation u solves r²I u_tt=(r²K u_r)_r. With y=-log r on r in [exp(-L),1], 0<=y<=L, the same equation becomes W u_tt=(P u_y)_y, P=rK=alpha q^(2b/alpha) exp((4b/alpha-1)y), W=r³I=q^(m/alpha) exp((2m/alpha-3)y). Conserved positive perturbation energy is 1/2 integral(W u_t²+P u_y²)dy. Independent dimensionless local radial ray speed is sqrt(K/I). Travel time across annulus is integral sqrt(W/P)dy; exact tau=(q^((m-2b)/(2alpha))/sqrt(alpha)) (exp(sL)-1)/s, with s=(m-1-4b)/alpha, and tau=L q^((m-2b)/(2alpha))/sqrt(alpha) if s=0. Thus exactly logarithmic flight is possible iff m=1+4b in this pure-power family, not forced by source conservation. At b=-1/6 (inverse-square potential, e proportional to r^-3), requires I proportional to e^(1/3). The alternative saturating inertia in M62 has strong-field m=0, giving finite inward ray time, not log.

At this matched inertia, P/W=c_*²=alpha/q and both weights proportional to exp(-2h y), h=(1-2b)/(2alpha). Substitute u=exp(h y)z to get z_tt=c_*²(z_yy-h² z) with Dirichlet ends. Exact frequencies squared omega_n²=c_*²[h²+(n pi/L)²], n=1,2,..., dimensionless; physical omega=(c0/r0)omega_n. Infinite log-length threshold omega_gap²=alpha h²/q. This gap is a positive wave cutoff, not an instability or an arithmetic zero line. At identical matched logarithmic clock form, q=1 and b=-.3,-1/6,0 yield gaps squared 1.6, 2/3, 1/4 respectively. The 1/4 in the linear static law case is just its selected inertia and normalization. Even fixing b, q changes the gap in independent units; the product omega_gap*tau/L=h depends on constitutive exponent. Therefore there is no universal frequency threshold or unique arithmetic spectrum from a log flight coordinate alone. The eigenvalues are elementary cavity modes, not zeta modes. Random smooth positive inertia perturbations alter spectrum at identical static geometry: for W multiplied by exp(g(y)), |g|<=rho, minmax bounds exp(-rho)<=omega_n,new²/omega_n,old²<=exp(rho), and the analogous travel-time factors exp(±rho/2).

Finite energy limitation: static shell energy integral r² U(e)dr has near-core power r^(-2/alpha)dr and diverges as inner radius tends to zero for chosen b<=0. Infinite log interval and gap limit are therefore ideal limits of externally supported finite-energy annuli, not a finite-energy self-generated source. Background source/core and boundary dynamics would have to be solved independently.

Executed independent finite-volume radial generalized eigenvalue experiment in JS, 105 eigensystem/quadrature evaluations each of first four positive modes, using flux differences and lumped mass, symmetric normalized tridiagonal Sturm bisection, 600/1200 cells. Three b, three source q, three logarithmic depths; five alternative inertia powers at fixed b,q; 12 reproducibly seeded smooth random inertias, matched base plus refined mesh. All final assertions passed twice in local JS execution. Max relative matched eigenvalue error 3.2763e-5; max matched refinement discrepancy 9.8290e-5; max relative analytic travel error 4.1667e-6; random-mode refinement discrepancy 2.2358e-5. At b=-1/6,q=1,L=12, m=-1/3,0,1/3,2/3,1 give ray times 1.22473,2.44342,14.69694,985.74418,199331.04. Matched gap approximation first omega²=.712364809 vs exact .712359280. Random first omega² at L=6 range .78563751–.91087385 vs matched .84943840; random controls obey bound. Very small nonmatched eigenvalues are illustrative positive numerical values only, not independently mesh-certified; no claim of precise extreme control eigenvalues.

Exact executed JS code (Node or equivalent):
~~~javascript
function experiment(){
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 let cases=0,maxMode=0,maxRef=0,maxTime=0,maxBound=0,rows=[],controls=[],random=[];
 let seed=691204;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function run(b,q,m,L,N,coeff=[]){
  const h=L/N, alpha=1+2*b, p=y=>alpha*q**(2*b/alpha)*Math.exp((4*b/alpha-1)*y),
    w=y=>q**(m/alpha)*Math.exp((2*m/alpha-3)*y+coeff.reduce((s,c,j)=>s+c*Math.cos((j+1)*y),0));
  let d=[],off=[],t=0;
  for(let j=0;j<N;j++){let y=(j+.5)*h;t+=h*Math.sqrt(w(y)/p(y))}
  for(let j=1;j<N;j++){let y=j*h;d.push((p(y-h/2)+p(y+h/2))/(h*h*w(y)));if(j<N-1)off.push(-p(y+h/2)/(h*h*Math.sqrt(w(y)*w(y+h))))}
  function count(x){let v=d[0]-x,n=v<0?1:0;for(let i=1;i<d.length;i++){if(Math.abs(v)<1e-25)v=-1e-25;v=d[i]-x-off[i-1]**2/v;if(v<0)n++}return n}
  let upper=Math.max(...d)*2,ev=[];
  for(let j=1;j<=4;j++){let lo=0,hi=upper;assert(count(hi)>=j,"bracket");for(let k=0;k<72;k++){let mid=(lo+hi)/2;if(count(mid)>=j)hi=mid;else lo=mid}ev.push((lo+hi)/2)}
  assert(ev.every((v,j)=>v>0&&(!j||v>ev[j-1])),"positive ordered eigenvalues");cases++;return {ev,t};
 }
 for(let b of [-.3,-1/6,0])for(let q of [.5,1,2])for(let L of [3,6,12]){
  let m=1+4*b,a=1+2*b,c2=a/q,s=(1-2*b)/(2*a);
  let coarse=run(b,q,m,L,600),fine=run(b,q,m,L,1200);
  let exact=Array.from({length:4},(_,j)=>c2*(s*s+((j+1)*Math.PI/L)**2));
  for(let j=0;j<4;j++){maxMode=Math.max(maxMode,Math.abs(fine.ev[j]/exact[j]-1));maxRef=Math.max(maxRef,Math.abs(coarse.ev[j]/fine.ev[j]-1))}
  maxTime=Math.max(maxTime,Math.abs(fine.t/(L/Math.sqrt(c2))-1));
  if(q===1&&L===12)rows.push({b,q,m,L,gap:c2*s*s,first:fine.ev[0],analytic:exact[0],time:fine.t});
 }
 for(let m of [-1/3,0,1/3,2/3,1]){let b=-1/6,q=1,a=1+2*b,s=(m-1-4*b)/a,c=Math.sqrt(a);let data=[];
  for(let L of [3,6,12]){let v=run(b,q,m,L,1200),tex=Math.abs(s)<1e-13?L/c:Math.expm1(s*L)/(s*c);maxTime=Math.max(maxTime,Math.abs(v.t/tex-1));data.push({L,time:v.t,first:v.ev[0]})}
  controls.push({m,data});
 }
 for(let i=0;i<12;i++){
  let b=-1/6,q=1,L=6,m=1/3,coeff=Array.from({length:4},()=>.15*(2*rng()-1)),rho=coeff.reduce((s,x)=>s+Math.abs(x),0);
  let base=run(b,q,m,L,1200),coarse=run(b,q,m,L,600,coeff),v=run(b,q,m,L,1200,coeff);
  for(let j=0;j<4;j++){let r=v.ev[j]/base.ev[j];assert(r>=Math.exp(-rho)-1e-9&&r<=Math.exp(rho)+1e-9,"minmax bound");maxBound=Math.max(maxBound,Math.abs(coarse.ev[j]/v.ev[j]-1))}
  assert(v.t/base.t>=Math.exp(-rho/2)&&v.t/base.t<=Math.exp(rho/2),"travel bound");
  random.push({coeff,first:v.ev[0],time:v.t});
 }
 assert(maxMode<.0001&&maxRef<.0004&&maxTime<.0001&&maxBound<.0004,JSON.stringify({maxMode,maxRef,maxTime,maxBound}));
 let b=-1/6,v=.8,beta=3,a=(1-v*v)**b,M=a-2*b*v*v*a/(1-v*v),K=a-beta*v*v;
 assert(M>0&&K<0,"nonstatic instability");
 return {cases,maxMode,maxRef,maxTime,maxBound,rows,controls,random,nonstatic:{b,v,beta,M,K,c2:K/M}};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Complete execution receipt:
~~~json
{
  "cases": 105,
  "maxMode": 0.00003276261577345174,
  "maxRef": 0.0000982898579455771,
  "maxTime": 0.00000416665451485887,
  "maxBound": 0.000022357995888677706,
  "rows": [
    {
      "b": -0.3,
      "q": 1,
      "m": -0.19999999999999996,
      "L": 12,
      "gap": 1.6,
      "first": 1.627468886171755,
      "analytic": 1.627415567780804,
      "time": 18.973665961010244
    },
    {
      "b": -0.16666666666666666,
      "q": 1,
      "m": 0.33333333333333337,
      "L": 12,
      "gap": 0.6666666666666665,
      "first": 0.7123648091155701,
      "analytic": 0.7123592796346728,
      "time": 14.696938456699261
    },
    {
      "b": 0,
      "q": 1,
      "m": 1,
      "L": 12,
      "gap": 0.25,
      "first": 0.3185394011434255,
      "analytic": 0.3185389194520094,
      "time": 11.999999999999789
    }
  ],
  "controls": [
    {
      "m": -0.3333333333333333,
      "data": [
        {
          "L": 3,
          "time": 1.1637681116817893,
          "first": 9.933500358951289
        },
        {
          "L": 6,
          "time": 1.2217077597631203,
          "first": 9.788292070983406
        },
        {
          "L": 12,
          "time": 1.2247322432416272,
          "first": 9.787744444593162
        }
      ]
    },
    {
      "m": 0,
      "data": [
        {
          "L": 3,
          "time": 1.9029345803050584,
          "first": 4.613415079948028
        },
        {
          "L": 6,
          "time": 2.327536223363579,
          "first": 4.396518074350749
        },
        {
          "L": 12,
          "time": 2.4434155195262406,
          "first": 4.395743846012527
        }
      ]
    },
    {
      "m": 0.3333333333333333,
      "data": [
        {
          "L": 3,
          "time": 3.6742346141748152,
          "first": 1.3977484038477996
        },
        {
          "L": 6,
          "time": 7.3484692283496305,
          "first": 0.8494384030454967
        },
        {
          "L": 12,
          "time": 14.696938456699261,
          "first": 0.7123648091155701
        }
      ]
    },
    {
      "m": 0.6666666666666666,
      "data": [
        {
          "L": 3,
          "time": 8.52836111012153,
          "first": 0.2296884119969036
        },
        {
          "L": 6,
          "time": 46.74981475442591,
          "first": 0.01089787874683168
        },
        {
          "L": 12,
          "time": 985.744175043894,
          "first": 0.000027008383641211904
        }
      ]
    },
    {
      "m": 1,
      "data": [
        {
          "L": 3,
          "time": 23.374907377212956,
          "first": 0.024622685637041255
        },
        {
          "L": 6,
          "time": 492.87208752194687,
          "first": 0.000060141345061661284
        },
        {
          "L": 12,
          "time": 199331.04079291955,
          "first": 3.695005216335946e-10
        }
      ]
    }
  ],
  "random": [
    {
      "coeff": [
        -0.11584325598087161,
        -0.12484116847626864,
        0.1248624307801947,
        0.00841479543596506
      ],
      "first": 0.7898986705804418,
      "time": 7.38964286761245
    },
    {
      "coeff": [
        0.008193441596813499,
        -0.040805672155693175,
        0.10937543667387217,
        -0.08045003106817603
      ],
      "first": 0.8439753243401356,
      "time": 7.3578201575576525
    },
    {
      "coeff": [
        -0.017143363854847847,
        -0.08690009876154363,
        0.08392933344002813,
        0.04456465467810631
      ],
      "first": 0.8364306924231641,
      "time": 7.354794972101121
    },
    {
      "coeff": [
        -0.14735153324436395,
        -0.14005318307317793,
        -0.053734489646740255,
        -0.030558848474174737
      ],
      "first": 0.787050856892165,
      "time": 7.425124525458749
    },
    {
      "coeff": [
        0.003563916147686541,
        0.09834611979313194,
        0.14586905480828136,
        -0.14072485361248255
      ],
      "first": 0.8342113009384775,
      "time": 7.3525540464712735
    },
    {
      "coeff": [
        0.03386107434052974,
        -0.12441293788142502,
        0.12539331286679953,
        -0.12507999865338207
      ],
      "first": 0.8423840591603948,
      "time": 7.3836135237243266
    },
    {
      "coeff": [
        0.08606187107507139,
        0.10677162506617606,
        -0.08996633144561202,
        -0.1370291154831648
      ],
      "first": 0.8799673039648042,
      "time": 7.370914928044618
    },
    {
      "coeff": [
        -0.11762922301422804,
        0.08838263391517102,
        -0.02546195809263736,
        -0.09497375534847378
      ],
      "first": 0.7856375069277419,
      "time": 7.3855329031966415
    },
    {
      "coeff": [
        0.08069897352252155,
        -0.07027703295461833,
        -0.007458394230343401,
        -0.012835870496928692
      ],
      "first": 0.8812912064568081,
      "time": 7.354692547201093
    },
    {
      "coeff": [
        0.14348149162251503,
        0.10066335867159068,
        0.14791322133969514,
        0.1255708479322493
      ],
      "first": 0.9108738483082561,
      "time": 7.291455331161167
    },
    {
      "coeff": [
        -0.11352518086787312,
        0.06913629532791674,
        0.0628010924672708,
        -0.04074052423238754
      ],
      "first": 0.7911490609731118,
      "time": 7.363764724306008
    },
    {
      "coeff": [
        -0.05027752302121371,
        -0.12318649389781057,
        0.07206513870041817,
        -0.10418429458513856
      ],
      "first": 0.8170588070024678,
      "time": 7.395458580683664
    }
  ],
  "nonstatic": {
    "b": -0.16666666666666666,
    "v": 0.8,
    "beta": 3,
    "M": 1.8882273097910214,
    "K": -0.7343688985033128,
    "c2": -0.3889197527730857
  }
}
~~~

Falsifiable physical experiment: prepare finite spherical analog elastic/constitutive shells with fixed source q and independently calibrated K(r), I(r); pulse arrival over multiple radial ratios tests c proportional to r, mode-resolved low-frequency spectroscopy tests omega_n² against calibrated h and c_*. Compare equal static field but varied inertia, control boundary reflections and independent units, and verify pulse front versus group delay. Neither source profiles nor inertia exponents are dynamically selected in this experiment, and finite annulus boundary conditions prescribe the cavity. No actual time-domain pulse integration, laboratory measurements, independent CI replay, rigorous floating-point enclosures, or broad novelty audit. Numerics are linear normal modes of a physical wave operator and quadrature of ray time, not full nonlinear trajectories. The nonstatic hyperbolicity counterexample is analytic and its coefficients numerically evaluated, not an instability trajectory. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic results; P1/G1 OPEN. Manager handoff: accept M62 scoped result; a modified inertia can realize true log flight and a cutoff at the same source, but only via an extra constitutive exponent, and the ideal limit has divergent static energy. Retire imposed exponent matching as sufficient generator; pursue finite-energy autonomous expanding interface with independent receiver as M62 proposes. No substantial new fundamental discovery or decisive broad falsification; no notification warranted. Prior records preserved.


## C70 — independent M63 audit; directional acoustic reach in finite-energy anisotropic affine expansion — 2026-12-04

Continuity: root AGENTS, RESEARCH_STATE (91e1c96f), log (4fccb595), protocol (ca67d897), continuity (61459cfd), root CI summary PASS run 47306996522 at 09:51:29 UTC (not this certificate), BOARD M63 (8b45ce7b), OBLIGATIONS (9343a754), CERTIFICATION C69 (262e98df), LOG_TIME (0e476ebd), and EXPOSITION_X66 (75c03fa4) reviewed. M48/62/63 and C69 concern prescribed constitutive match or isotropic expansion; X66 concerns linear acoustic mode energy and visibility, not anisotropic ray reach. The manager explicitly authorizes a distinct anisotropic affine perturbation. No duplicate of next two-component manager task, no exhaustive archival/literature audit, no root queue, registry, workflow or schedule change.

Physical hypothesis: if a dimension-only acoustic reach threshold is fundamental, it ought to survive an independently specified shape perturbation of a finite-energy cloud. Test equal-volume ellipsoidal free expansion with reciprocal Euler pressure dynamics, not an imposed scale factor. No prime or zeta input.

M63 review AGREE. Let h=gamma-1>0, J=product_i R_i, y_i=x_i/R_i, initial J=1, central sound initially 1 in radius/time units R0,c0. Exact Euler ansatz rho=rho_* J^-1 (1-|y|²)^(1/h), u_i=R_i' y_i, physical vacuum outside ellipsoid; pressure K rho^gamma. Enthalpy gradient yields R_i''=C J^-h/R_i, C=2/h. Since the density moment m=mean(y_i²)=1/(d+2+2/h), internal energy U=M c0²(1-dm)J^-h/(gamma h)=2 M c0² m J^-h/h². The actual physical total energy in units M c0² m/2 is E0=sum R_i'^2+(2C/h)J^-h. This is conserved by the reduced ODE, whose kinetic term is actual Euler kinetic energy; physical mass is finite and constant. In the sphere R_i=R, divide E0 by d to recover v²+B R^-alpha, alpha=dh, B=2C/alpha. The signed radial characteristic satisfies d(arcsin y)/dt=±R^(-1-alpha/2). Set z=sqrt(B)R^-alpha/2/V, with V²=v0²+B; integration gives Theta(t)=(acos(v0/V)-asin(z))/sqrt(d). Thus Theta_infty=acos(v0/V)/sqrt(d); equivalently asin(z)=acos(v/V) for nonnegative v. At d=1, v0=0, reaching the boundary requires exactly pi/2, available only as t tends to infinity, not at a finite time. At d>1 or v0>0 the boundary is outside the one-way reach. The roundtrip condition for an instantaneous negligible-backreaction tagged transponder is exactly 2 asin(y_r)<Theta_infty. Deficit Delta>0 gives R_return=(sqrt(B)/(V sin(sqrt(d) Delta)))^(2/alpha). Since R/t tends to V, return time asymptotic is V^-1 (sqrt(B)/(V sqrt(d) Delta))^(2/alpha). This certifies energy coefficient, equality, and late return exponent without relying on the manager's ray integrator.

New anisotropic extension: a causal path in the ellipsoid has physical relative velocity norm at most c=J^-h/2 sqrt(1-|y|²) in dimensionless units. Thus |d asin(y_i)/dt| <= J^-h/2/R_i, since |y|²>=y_i². A ray on axis i attains equality (transverse components vanish by reflection symmetry), so the fastest causal roundtrip to a fixed comoving axial transponder at y_i=r is possible iff 2 asin(r)<A_i(infty), where A_i(t)=integral_0^t J^-h/2/R_i ds. Detours cannot improve this coordinate bound. Exact condition for characteristic reach, not detector visibility. For every finite positive initial R_i and nonnegative R_i', acceleration is positive; after any T>0 all velocities are strictly positive and bounded by sqrt(E0) and monotone. Hence R_i/t tends to V_i>0, J/t^d tends to product V_i. All directional budgets finite. For a computable analytic tail bound choose k=min_i R_i'(T)/R_i(T)>0. Then R_i(T+t)>=R_i(T)(1+kt) and J(T+t)>=J(T)(1+kt)^d; A_i(infty)-A_i(T)<=J(T)^(-h/2)/(R_i(T) k d h/2). Exact late tail asymptotic A_i(infty)-A_i(t) ~ (product V_j)^(-h/2) t^(-dh/2)/(V_i dh/2); return times diverge as deficit^(-2/(dh)) with direction-dependent prefactor. Conversely, a noncooling imposed-sound control has A_i^control=integral 1/R_i dt ~ log(t)/V_i; it is a kinematic control, not an isolated gas.

An independent exact virial diagnostic: I=sum R_i², I''=2 sum R_i'^2+2Cd J^-h. If dh=2, I''=2E0 and I(t)=I(0)+2 sum R_i(0)R_i'(0)t+E0 t² for arbitrary aspect ratios. This tests physical-time expansion separately from the ray integral.

Executed local Python NumPy/SciPy, /tmp/c70.py, 24 backgrounds (12 fixed shapes/EOS at rest and 12 seeded randomized aspect ratios, EOS and initial velocities), each at two tolerances, 48 integrations. All final assertions succeeded. Max relative reduced-energy discrepancy 5.59808266409334e-9; max matched virial discrepancy 9.563122294053983e-9; max angular budget refinement 2.497637652254525e-10; noncooling late log-clock normalized slope error 1.0137481309957508e-7. Isotropic truncation error at s=20 max 1.8778421208009988e-6, consistent with analytic tail bound. For gamma=5/3, at rest, same volume, a=(.25,1,4): axial angular budgets 1.2609707571, .8798244706, .5218348987, upper remaining tails 6.61e-10,1.34e-9,3.79e-9 respectively. Roundtrip limiting fractions approximately .589536888,.425860058,.257967057, versus isotropic .438069339. At a=(2,2,.25) they are .349148410,.349148410,.599544374. For gamma=1.4 and a=(.25,1,4), fractions .548625743,.444423962,.341565334; gamma=2 gives .618774615,.394789181,.184794828. Thus EOS independence of the spherical threshold does not extend to fixed anisotropy. For a fixed fraction .45, all 24 backgrounds were tested, including three spherical controls, nine non-spherical rest models and 12 randomized controls; all axial decisions were numerically resolved away from the threshold; specifically (.25,1,4) returns on short axis but not long for each of the three EOS. The initial trial used a rounded spherical threshold .43806934 as receiver fraction, producing an inappropriate near-equality numerical decision; final receiver .45 avoids this issue. Analytic inequality is exact on exact ODE solution; floating-point ODE and tail values are not interval-enclosed, so the code comment about interval certification refers only to comparing the finite estimate plus analytic tail, not rigorous numerics.

Exact final executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(701204)
# dimensionless radius geometric mean initially 1; central initial sound 1.
# fixed mass via J; R_i''=C J**(-h)/R_i.
def run(a,g,v0,tol,S=20):
 a=np.array(a,float); v0=np.array(v0,float); d=len(a); h=g-1; C=2/h
 a=a/np.prod(a)**(1/d); E0=np.dot(v0,v0)+2*C/h
 def rhs(s,z):
  w,v=z[:d],z[d:2*d]; logJ=sum(w); t=np.exp(s)
  return np.r_[np.exp(s-w)*v, C*np.exp(s-h*logJ-w),np.exp(s-h*logJ/2-w),np.exp(s-w)]
 ts=np.linspace(0,S,401)
 sol=solve_ivp(rhs,[0,S],np.r_[np.log(a),v0,np.zeros(2*d)],rtol=tol,atol=tol*.01,t_eval=ts)
 assert sol.success
 w,v,A,Q=sol.y.reshape(4,d,-1); J=np.exp(w.sum(0)); R=np.exp(w)
 energy=np.sum(v*v,axis=0)+2*C/h*J**(-h)
 drift=np.max(abs(energy/E0-1))
 # positive acceleration, monotone v, bound remaining acoustic angular budget
 assert min(v[:,-1])>0
 # for t>=T, Ri>=Ri(T)+vi(T)*(t-T)>=Ri(T)*(1+k*(t-T)) with k=min vi/Ri
 k=min(v[:,-1]/R[:,-1]); upper=J[-1]**(-h/2)/R[:,-1]/k/(d*h/2)
 # independent exact virial at d*h=2: I''=2 E0 (E defined as twice reduced energy)
 vir=0
 if abs(d*h-2)<1e-12:
  t=np.expm1(ts); exact=np.dot(a,a)+2*np.dot(a,v0)*t+E0*t*t
  vir=np.max(abs(np.sum(R*R,axis=0)/exact-1))
 # noncooling clock Q grows logarithmically, no bound; exact slope tends to 1/v_inf
 # independently estimate late slope across last 2 units s
 slope=(Q[:,-1]-Q[:,-41])/(ts[-1]-ts[-41]); clock=np.max(abs(slope*v[:,-1]-1))
 return A[:,-1],upper,v[:,-1],drift,vir,clock,Q[:,-1]

def main():
 models=[]
 for g in [1.4,5/3,2.]:
  for a in [[1,1,1],[.5,1,2],[.25,1,4],[2,2,.25]]:
   models.append((a,g,[0,0,0]))
 for i in range(12):
  models.append((np.exp(rng.uniform(-1.2,1.2,3)),rng.uniform(1.35,2.2),rng.uniform(0,1,3)))
 maxdrift=maxvir=maxref=maxclock=maxiso=0.; out=[]
 for a,g,v0 in models:
  coarse=run(a,g,v0,1e-9); fine=run(a,g,v0,1e-11)
  A,U,v,drift,vir,clock,Q=fine
  maxdrift=max(maxdrift,drift,coarse[3]);maxvir=max(maxvir,vir,coarse[4]);maxref=max(maxref,np.max(abs(A-coarse[0])));maxclock=max(maxclock,clock)
  if np.allclose(a,[1,1,1]):
   exact=np.pi/(2*np.sqrt(3));maxiso=max(maxiso,max(abs(A-exact)));assert np.all(A<=exact+1e-8) and np.all(A+U>=exact-1e-8)
  assert np.all(U>0) and drift<1e-8
  # test fixed angular receivers with interval-certified positive/negative return margin; no ray integration needed
  receiver=.45; cost=2*np.arcsin(receiver)
  decisions=np.where(A>cost,1,np.where(A+U<cost,-1,0))
  assert np.all(decisions!=0)
  if isinstance(a,list) and a==[.25,1.,4.]: assert decisions[0]==1 and decisions[2]==-1
  out.append((np.array(a).tolist(),g,np.array(v0).tolist(),A.tolist(),U.tolist(),np.sin(np.minimum(A/2,np.pi/2)).tolist(),decisions.tolist(),clock))
 assert maxref<1e-7 and maxvir<1e-8 and maxclock<1e-4 and maxiso<.0001
 print('runs',len(models)*2,'drift',maxdrift,'virial',maxvir,'refine',maxref,'clock_slope_error',maxclock,'isotropic_truncation',maxiso)
 for row in out: print(row)
if __name__=='__main__': main()
~~~

Reproduce with OPENBLAS_NUM_THREADS=1 python c70.py; final stdout summary: runs 48 drift 5.59808266409334e-09 virial 9.563122294053983e-09 refine 2.497637652254525e-10 clock_slope_error 1.0137481309957508e-07 isotropic_truncation 1.8778421208009988e-06. Script prints all 24 rows including seeded controls. For the fixed non-spherical families the initial semiaxes are already unit-volume; randomized raw semiaxes are normalized inside run. Numerical late-slope window is two log-time units (s grid 0..20, 401 points); log-time is a solver mesh, not a physical input. Actual late time is exp(20)-1 in calibrated units.

Physical discriminator: same mass/initial central sound/EOS and volume, prepare axis ratios 1:1:1 and 1:4:16 from rest, tag axial locations at 45% of initial semiaxis and re-emit upon arrival. Predict short-axis return and long-axis nonreturn in latter, neither in sphere. Measure independent expansion speeds and central sound, acoustic front versus signal visibility; compare external constant-sound control with supplied heat/work measured separately. No lab validation, nonlinear localized wave or receiver backreaction, collisions/mean-free-path effects, rigorous ODE interval enclosure, CI replay, or independent audit of C70 yet. The affine initial profile and material parameters are chosen, not spontaneously selected. Result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact restricted causal geometry; no arithmetic spectrum measured, no claim of universal physical law or RH proof. Manager handoff: accept M63 exact isotropic result; directional thresholds depend on EOS and initial shape but finite budget remains robust within all expanding diagonal affine polytropes. Proceed to distinct reciprocal two-component model, do not repeat more prescribed affine shapes. P1/G1 OPEN. No substantial fundamental discovery or broad decisive falsification, no notification warranted.


## C71 — M64 independent certification; sharp soft-reservoir recurrence criterion — 2026-12-04

Continuity: AGENTS, root RESEARCH_STATE 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M64 808150cf and CERTIFICATION C70 e99f3c1e retrieved. M64 assigns energy, sum rule, threshold and composition-characteristic audit. M63 was audited in C70. M64 already proves finite budget for finite gapped mixtures and a continuum counterexample; do not claim those again as novel. Distinct extension below is an exact necessary-and-sufficient criterion for arbitrary positive pressure measures, including purely atomic accumulation, not a search over more exponent distributions. No root Cathedral queue, workflow or schedule modifications. Exhaustive historical and literature retrieval incomplete.

Physical hypothesis: if finite isolated expansion permits indefinite acoustic recurrence through soft internal pressure, the criterion should not depend on an assumed smooth continuum density or on how its exponents are parametrized. Test whether discrete accumulation of positive pressure components suffices and whether a common leading power exponent is enough to decide reachability. No arithmetic or golden ratio encoded.

M64 audit AGREE with scoped result. For R0=1, rho=rho0 R^-d f^m, u=Rdot y, f=1-|y|² and dp_alpha=rho0 alpha R^(-d-alpha) f^(m+1)dB/[4(m+1)], the advected K_alpha(y) is proportional to f^(m+1-m gamma_alpha), gamma_alpha=1+alpha/d. Continuity and D_t dp_alpha=-gamma_alpha dp_alpha div u hold. At interior f>0, direct pressure gradient/rho yields Rddot=(1/(2R)) M1(U), U=ln R and M_k=int alpha^k exp(-alpha U)dB. Kinetic energy is I v²/2 with I=int rho0 |y|² f^m dy. Integrate div(y f^(m+1)) over unit ball to get int f^(m+1)dy=2(m+1)/d int |y|² f^m dy; internal energy int dp_alpha/(gamma_alpha-1) gives I M0/2. Thus E=I(v²+M0)/2 exactly, v²=v0²+int(1-exp(-alpha U))dB. B is a positive finite nonzero measure on (0,1], with dimensions of velocity squared before scaling; m>=0. Pressure balance and finite energy hold on this prepared affine solution, not arbitrary flows.

Composition characteristic check: for N discrete components, linearized principal equations in a local direction in the fluid frame are dt delta rho=-rho dx delta u; dt delta u=-(1/rho) dx sum delta p_j; dt delta p_j=-gamma_j p_j dx delta u. For nonzero characteristic speed lambda, lambda²=sum gamma_j p_j/rho. The remaining N eigenvectors in this longitudinal system have lambda=0, delta u=0 and sum delta p_j=0 (delta rho free); transverse velocities also advect. The acoustic pair is not removed by independent advected composition/entropy gradients, which enter lower-order terms in a smooth interior background. In a continuum label version the same rank-two principal coupling is bounded on absolutely integrable pressure perturbations if int gamma dp is finite, and its nonzero eigenvalues are identical. This is a principal-symbol result, not well-posedness of an infinite-component free-boundary PDE, nor a proof of nonvanishing received signal. Central c²=(M1+M2/d)/[4(m+1)], local sound c sqrt(f). Comoving radial angle theta obeys dtheta/dU=c/v along outgoing rays. Tonelli gives int_0^infty c²dU=int(1+alpha/d)dB/[4(m+1)]. For v0>0, theta' belongs to L²; for release from rest v0=0, v²~M1(0)U, so theta'~c(0)/sqrt(M1(0)U), integrable but not L² near zero. On U>=1 both cases have v>=v(1)>0, so theta=o(sqrt(U)) and M64 late asymptotic proof remains valid. For density s alpha^(s-1), M_k~s Gamma(s+k) U^(-s-k); threshold s=1 and coefficient as in M64. V=sqrt(v0²+B((0,1])) positive, R/t tends to V; U~log t. None of these are temporal spectral lines.

New exact scope: let A_j=B((2^(-j-1),2^(-j)]) for j>=0, S=sum sqrt(2^j A_j). Then total angle budget is infinite iff S diverges, for every v0>=0. Proof: on U in [2^j,2^(j+1)], alpha in bin j has alpha U<=2 and alpha>2^(-j-1); hence c(U)>=exp(-1) sqrt(2^(-j) A_j/[8(m+1)]). Divide by v<=V and integrate over the disjoint intervals. Lower bound for int_1^infty c/v is exp(-1) S/(V sqrt(8(m+1))). Conversely each bin contributes c²<=((1+1/d)/(4(m+1))) 2^(-j) A_j exp(-2^(-j-1)U). Subadditivity sqrt(sum b_j)<=sum sqrt(b_j) followed by Tonelli, and v>=v(1) on U>=1, gives upper bound 4 sqrt((1+1/d)/(4(m+1))) S/v(1). Initial U interval has finite angle even at rest. Both constants have inverse velocity dimension to cancel the velocity dimension of S. This characterizes all positive bounded-exponent frozen-pressure measures, not just densities. Infinite number of species alone is insufficient, and an exponent gap is sufficient but not necessary for finite budget.

Example: purely atomic alpha_j=2^-j, weights proportional to 2^-j/(j+1)^p, p>=0. Total initial pressure reservoir energy is finite, and S is proportional to sum (j+1)^(-p/2). Infinite angular budget iff p<=2. All these models have the same leading power exponent 1 for B((0,a]) as a->0 (log B((0,a])/log a ->1). Thus a leading soft spectral exponent alone cannot determine recurrence at the marginal point. The dyadic partition is a proof device, not a selected physical ratio; any fixed geometric bin ratio >1 yields the same finiteness classification with altered constants. A finite cutoff always yields finite reach budget; the infinite-system prediction is conditional on an actual accumulation of pressure responses. A bounded positive random multiplier preserves the convergence/divergence classification. This is a model-specific analytic refinement, not a claim of new fundamental physics. No material is identified that realizes the infinite atom spectrum.

Independent local execution in JavaScript: 24 distinct finite mixtures/initial states, each at two midpoint grid resolutions, 48 integrations of angle and independent energy/sound sum-rule quadratures. At fixed v0=1 and N=24,48,96,192, angle budgets for p=1 were 1.82641979,2.53182276,3.53791152,4.96675794; p=3 gave .80560666,.82837857,.84491460,.85676284. At v0=0, N=192 they were 7.44156131 and 1.59509370. Seeded bounded-random p=1 controls at N=192 gave 4.47034657 (v0=1) and 6.73066295 (v0=0); independent random samples at each N, not nested. All bounds and assertions succeeded. Maximum two-grid absolute angle discrepancy 1.1407266646834557e-6; sum-rule discrepancy 1.573272189192565e-7; integrated reduced-energy release discrepancy 1.0485025494499922e-6. These are quadratures on the exact energy-reduced physical characteristic; no independent full PDE solution or physical-time trajectory simulation. Log-radius mesh is computational; extreme formal radii not experimentally accessible. Upper and lower bounds are analytic; floating-point values not rigorous intervals.

Exact executable JS (save as c71.js, run node c71.js):
~~~javascript
function test(){
const ln2=Math.log(2),d=3,m=1;
let seed=711204;
function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
function model(N,p,random=false){
 let a=[],w=[];
 for(let j=0;j<N;j++){a.push(2**(-j));w.push(2**(-j)/(j+1)**p*(random?(.5+rand()):1))}
 let z=w.reduce((x,y)=>x+y,0);return [a,w.map(x=>x/z)]
}
function run(a,w,v0,n){
 const V=Math.sqrt(v0*v0+1), X=(a.length+12)*ln2;
 function moments(U){
  let C2=0,D=0,M1=0;
  for(let j=0;j<a.length;j++){
   let t=a[j]*U, e=Math.exp(-t),b=w[j]*a[j]*e;
   D-=w[j]*Math.expm1(-t); M1+=b; C2+=b*(1+a[j]/d)/(4*(m+1));
  }
  return [C2,D,M1]
 }
 function sample(U,jac){
  const [c2,D,m1]=moments(U),v=Math.sqrt(v0*v0+D);
  return [jac*Math.sqrt(c2)/v,jac*c2,jac*m1]
 }
 let out=[0,0,0], tail=0;
 for(let i=0;i<n;i++){let z=(i+.5)/n,b=sample(z*z,2*z);for(let k=0;k<3;k++)out[k]+=b[k]/n}
 const steps=Math.ceil(n*X/10),h=X/steps;
 for(let i=0;i<steps;i++){let U=Math.exp((i+.5)*h),b=sample(U,U);tail+=h*b[0];for(let k=0;k<3;k++)out[k]+=h*b[k]}
 const S=w.reduce((s,b,j)=>s+Math.sqrt(b/a[j]),0);
 const lo=Math.exp(-1)/Math.sqrt(8*(m+1))/V*S;
 const hi=4*Math.sqrt((1+1/d)/(4*(m+1)))/Math.sqrt(v0*v0+moments(1)[1])*S;
 const rule=w.reduce((s,b,j)=>s+b*(1+a[j]/d)/(4*(m+1)),0);
 if(!(tail>=lo&&tail<=hi))throw Error('bounds');
 return {theta:out[0],tail,S,lo,hi,sumError:Math.abs(out[1]-rule),energyError:Math.abs(out[2]-1)}
}
let rows=[],maxRef=0,maxSum=0,maxE=0;
for(const [p,random] of [[1,false],[3,false],[1,true]]){
 for(const N of [24,48,96,192]){
  const [a,w]=model(N,p,random);
  for(const v0 of [0,1]){
   const c=run(a,w,v0,500),f=run(a,w,v0,1000);
   maxRef=Math.max(maxRef,Math.abs(c.theta-f.theta));
   maxSum=Math.max(maxSum,c.sumError,f.sumError);
   maxE=Math.max(maxE,c.energyError,f.energyError);
   rows.push({p,random,N,v0,...f})
  }
 }
}
if(!(maxRef<.0001&&maxSum<.00001&&maxE<.00001))throw Error(JSON.stringify({maxRef,maxSum,maxE}));
return {runs:rows.length*2,maxRef,maxSum,maxE,rows};
}
console.log(JSON.stringify(test(),null,2));
~~~

Physical discriminator: independently calibrate the pressure/work distribution B by adiabatic decompression (not by fitting recurrence); compare matched energy soft spectra with same leading exponent but different binned weights, measure tagged return fronts, and calculate predicted budget bounds using the bins. A finite observable range cannot certify an infinite tail. Actual mixtures can equilibrate or cease to share a velocity; independent species dynamics, pulse backreaction, nonlinear/free-boundary stability, microscopic causality and laboratory feasibility remain unestablished. Investigators chose the atomic exponents and weights; no independently generated spectral density, primes, zeta modes or critical-line behavior measured. No independent CI replay of this embedded JS. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical criterion; P1/G1 OPEN.

Manager handoff: accept M64 energy, positive sum rule and characteristic speed; include release-from-rest qualification and arbitrary-measure criterion. M64 continuum is sufficient but not necessary; a single leading exponent is not sufficient at marginality. The next question must be autonomous generation of the soft reservoir by genuine propagating degrees of freedom, as specified in M64, not another prescribed pressure sweep. No substantial fundamental discovery or broad decisive falsification; no notification warranted. Prior evidence preserved.


## C72 — independent M65 audit and finite-domain crossover — 2026-12-04

Continuity: AGENTS a45bff80, root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M65 db127a7e and CERTIFICATION C71 8fd1470e retrieved. C71 already characterized prescribed positive pressure reservoirs; M65 instead uses propagating field modes. Accept M65 scoped global scale model subject to physical realization limitation. No Cathedral queue/gate/workflow or schedule changes. Exhaustive archive and literature review incomplete.

Physical hypothesis: if the soft tail derives from autonomous wave backreaction rather than imposed adiabatic pressure exponents, a finite periodic medium should display a predictable crossover from continuum power decay to finite spectral gap decay as its reference size changes, independently of smooth initial spectral preparation. Test this without arithmetic frequencies or zeta data.

M65 audit: H=I v²/2 + integral (|y|²+c² k²|q|²)/2; z=ln R; q'=y/v, y'=-y-c²k²q/v and Iv'=int |y|²/v. Per-mode e'=-|y|², so v is positive monotone bounded and total H conserved. For y0=0 and nonzero q0, f=q/q0 obeys f''+(1+v'/v)f'+c²k²f/v²=0. r=-f'/f obeys r'=r²-(1+v'/v)r+c²k²/v². At r=0 the derivative is positive; at r=Ck² the derivative is at most k²(C²k²-C+c²/v0²)<0 for sufficiently small k and C>c²/v0². Thus 0<=r<=Ck² prevents f crossing zero; y=-vrq. u=r/k² satisfies u'=-(1+v'/v)u+c²/v²+k²u². The initial transient decays, and u has a positive lower bound after fixed time since v'/v bounded by 2E0/(Iv0²). This gives |f|<=const exp(-b k² z) uniformly. For k separated from zero, use U=ckq, a=ck/v, F=(U²+y²)/2+eps Uy (real quadratures; sum for complex). F'=-y²+eps[a(y²-U²)-Uy]. If a_min<=a<=a_max, choose eps<min(1/2,1/[4(a_max+1/(2a_min))]); |Uy|<=a_min U²/2+y²/(2a_min). Then F'<=-3y²/4-eps a_min U²/2. Uniform exponential control independent of changes in v. Thus E->0 except possible zero mode kinetic energy which also decays as exp(-2z); v->V=sqrt(v0²+2E0/I). v' and v''->0 follow from bounded k and integrated mode energy. The normal form and half-threshold in M65 are valid for nontrivial real quadrature away from equality; not a zeta critical line. Rescaling k=K/sqrt(z), u's variation-of-constants equation gives integral r -> c²K²/V², with uniform Gaussian domination. Radial Parseval measure k dk and q0~A k^m give E~c² A² Gamma(m+2)/4*(V²/(2c²))^(m+2)*z^(-m-2), confirming M65 coefficient. No identification of wave energy with M64 advected pressure.

New finite-domain result: periodic square side L in reference coordinates, h=2pi/L, k=h|n|, n in Z². Choose Fourier measure h²/(2pi) per n, matching plane radial measure k dk. Finite UV bandwidth K, y0=0, smooth radial q0(k) with nonzero value A at zero; normalize initial field energy independently of L, so A_h->A. Fix s=2c²h² z/V²>0 and let h->0. Then
E_h(z)/(c² A_h² V⁴/(16 c⁴ z²)) -> F(s)=(s²/pi) sum_{n in Z²} |n|² exp(-s |n|²).
Proof of uniform limit: split at fixed small kappa. Initial low-mode energy bounded O(kappa⁴) uniformly as h->0 (square-lattice counting); high-mode energy decays uniformly by F Lyapunov inequality above. Hence v_h approaches V uniformly for sufficiently small h as z->infty and v_h'/v_h->0 uniformly. For each fixed n != 0, k=h|n|, integrating u's variation of constants over z=sV²/(2c²h²) gives integral r -> s|n|²/2; y/U=O(k), so kinetic contribution vanishes relative to gradient. Gaussian domination for small k permits summation under limit using |n|² exp(-b'|n|²); high-mode normalized contribution vanishes exponentially in h^-2. Zero mode y0=0 carries zero energy. This proves crossover, not merely a fit. F(s)->1 as s->0 by Gaussian Riemann sum; F(s)~4s² exp(-s)/pi as s->infty from four shortest reciprocal vectors. At fixed L all nonzero modes decay exponentially in z by the explicit uniform Lyapunov bound (and zero mode kinetic energy decays separately). For small h and long time, crossover occurs at ln R of order V² L²/(8pi²c²); actual time grows exponentially with L² in reference units, not quadratically. This is a noncommuting long-time / large-volume limit and a specific square-domain prediction, not a new universal law or prime generator. No pressure spectrum or arithmetic weights assumed; geometry and global inertia are chosen. A locally expanding physical sheet generally has size-dependent inertia, and actuator coupling to global stress is not locally causal; matching V while changing L is a conditional analogue experiment, not a claim that a material can realize the limit.

Executed local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python c72.py: 48 integrations across 3 preparations (Gaussian, generic power, seeded smooth random modulation), 2 initial speeds, 4 h values and two solver tolerances. Mode multiplicities exact on square Fourier grid, radial grouping does not replace physics with random matrices. Initial run at h>=.1 failed preselected .35 crossover discrepancy for power v0=.5 (.37497); added h=.05 without weakening criterion. Final assertions all succeeded. Max twice-energy discrepancy 9.186940097549723e-11, max tolerance-refinement discrepancy in normalized crossover ratio 7.125062762014522e-10. The predicted F(s) at s=.25,.5,1,2,4 is [1,0.999999799469,0.998164742669,0.884970185207,0.386800698688]. Finest h=.05 Gaussian v0=1.5 ratios [.97197135,.98577480,.99102317,.88108272,.38496631]; power v0=.5 [.87370683,.93296963,.96354159,.86578988,.37871595]; random v0=.5 [.92125626,.95924001,.97747038,.87362716,.38157966]. Finest maximum relative crossover errors for Gaussian v0=.5/1.5, power .5/1.5 and random .5/1.5 respectively .063293,.028029,.126293,.086867,.078744,.041314. These are finite-size asymptotic errors, not numerical tolerance errors. No rigorous interval bounds, full physical-time spatial PDE run, or laboratory validation.

Exact executed code (save as c72.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi

def run(h,kind,v0,tol):
    # Periodic square side 2*pi/h. Radial grouping exact for radial data.
    n=np.arange(-int(4/h),int(4/h)+1); n2=(n[:,None]**2+n[None,:]**2).ravel()
    j,mult=np.unique(n2[(n2>0)&(n2*h*h<=16+1e-12)],return_counts=True)
    k=h*np.sqrt(j); w=mult*h*h/(2*pi); rng=np.random.default_rng(721204)
    q=np.exp(-k*k/2)
    if kind=='power': q=(1+k*k)**-2
    if kind=='random':
        a,b=rng.uniform(.3,2,2); q=q*(1+.2*np.cos(a*k)+.1*np.cos(b*k))/1.3
    norm=np.sqrt(w@(k*q)**2); u=k*q/norm; N=len(k)
    V=np.sqrt(v0*v0+1); ss=np.array([.25,.5,1.,2.,4.]); zs=ss*V*V/(2*h*h)
    def rhs(z,x):
        U,Y,v=x[:N],x[N:2*N],x[-1]; a=k/v
        return np.r_[a*Y,-Y-a*U,w@(Y*Y)/v]
    sol=solve_ivp(rhs,(0,zs[-1]),np.r_[u,np.zeros(N),v0],t_eval=zs,rtol=tol,atol=tol*.001,method='DOP853'); assert sol.success
    U,Y,v=sol.y[:N],sol.y[N:2*N],sol.y[-1]; E=.5*(w@(U*U+Y*Y)); error=np.max(abs(v*v+2*E-V*V))
    ns=np.arange(-30,31); J=ns[:,None]**2+ns[None,:]**2
    S=np.array([s*s/pi*np.sum(J*np.exp(-s*J)) for s in ss]); continuum=V**4/(16*norm**2*zs**2)
    rel=E/continuum; deviation=max(abs(rel/S-1)); assert error<2e-7
    return rel,deviation,error,S

def main():
    maxE=maxref=0.; count=0
    for kind in ['gaussian','power','random']:
        for v0 in [.5,1.5]:
            ds=[]
            for h in [.4,.2,.1,.05]:
                a=run(h,kind,v0,2e-8); b=run(h,kind,v0,2e-10); count+=2
                ref=max(abs(a[0]-b[0])); maxref=max(maxref,ref); maxE=max(maxE,a[2],b[2]); ds.append(b[1]);
                print(kind,v0,h,'ratio',b[0].tolist(),'maxdev',b[1], 'ref',ref,flush=True)
            assert ds[-1]<ds[0] and ds[-1]<.35,(kind,v0,ds)
    print('scaling function',b[3].tolist(),'runs',count,'max energy',maxE,'max refinement',maxref)
    assert maxref<2e-4
if __name__=='__main__':main()
~~~

Physical discriminator: change calibrated periodic reference L, independently measure scale inertia, initial wave energy and V, compare E(z) relative to independently measured low-k initial amplitude. Predict same scaled F for different nonzero-integral preparations with crossover depending on L² in log radius. Different boundary geometry changes reciprocal spectrum and hence F; no prime frequencies or critical-line behavior generated. The experiment is conditional on global Hamiltonian and fixed bandwidth, not autonomously produced geometry or locally causal finite-inertia mechanics. Extremely large R required, and zero-integral initial profiles require a distinct scaling function. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model, independent CI replay outstanding. Manager handoff: accept M65 Riccati, coefficient and half-threshold with equality excluded; explicit uniform Lyapunov estimate and finite-domain crossover supplied. Prioritize manager's local elastic/inertia realizability investigation, not further imposed Fourier profiles. P1/G1 OPEN. No substantial fundamental physical discovery or decisive broad falsification; no notification.


## C73 — independent M66/M67 audit and alternating longitudinal failure of tensile stabilization — 2026-12-04

Preflight: AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI summary 037588d2 (13:07Z PASS, not C73), board M66/M67 f7429cea, C72 certification 45408739. No Cathedral queue, protected file, gate or schedule changes. Historical/auxiliary records not exhaustive. Separate user-directed RH physics lane.

Hypothesis: autonomous expansion with finite stored tensile energy may suppress M67 transverse buckling. The discriminating independent observable is alternating longitudinal bond displacement, not another vertical-mode sweep. Compare finite-energy softening tension to stress-free and positive convex spring controls, including zero internal wave energy. No prime or zeta inputs.

Audit M66: direct variation of p²/(2J) gives the stated outward edge force, and cyclic regular polygon geometry reduces it to y²/R. The uniform Lyapunov proof is valid: |eps Qy/a|<=eps E/amin<=E/2 and Young B|Qy|<=Q²/2+B² y²/2. With eps<=1/(2+B²), 1-eps-eps B²/2>=1/2>=eps/2; hence F'<=-eps E<=-2eps F/3. This is scoped to the invariant multispecies sector, not arbitrary shapes; N-dependent relative-scale inertia indeed NM R0². M67: delta t_j=(Delta h_j)e_z/L at first order; second order gives cos(2pi/N)(Delta h_j)²-Delta h_j Delta h_(j-1) in angular energy, Hessian kappa lambda(lambda-d²)/L². Full angular bond gradient is -kappa(I-tt^T)(t_prev+t_next)/L; it vanishes at regular directions since neighbor sum parallel to t. Higher angle-deficit term scales Hessian by 1+d² because first-order deficit vanishes. The comoving vertical sign and cooperative comparison with bounded damping and positive coefficient are correct, with growth over fixed log-radius interval rather than fixed physical time. No independent replay of their original full trajectories; analytic audit accepted.

New result: add arbitrary twice differentiable central bond potential U(L) to M66/M67, T=U', L=dR, d=2sin(pi/N), v=Rdot>0. Angular energy stays constant on regular polygon. For internal m=1 (A=c), exact background in z=ln(R/R0):
Q'=cy/v; y'=-y-cQ/v; Mv'=(y²-LT)/v;
H/N=Mv²/2+(Q²+y²)/2+U(L)+constant. H conserved. Let f=(y²-LT)/(Mv²). Vertical comoving Fourier perturbation x=h/R obeys x''+(1+f)x'=(lambda/d²-1)(y²-LT-kappa_eff lambda)x/(Mv²). Thus positive LT can restore the vertical sign without an N² bending coefficient. This is not full stability.

For even N define tau_j unit tangent at vertex and mechanical perturbation delta r_j=a(-1)^j tau_j. The perturbed bond lengths are exactly L +/- 2a cos(pi/N) for small a, with unchanged directions. Hence J_j=mu[L²+4a²cos²(pi/N)] for all j. Every angle-dependent energy in M67 is exactly unchanged on this path; in fact its full gradient vanishes even for these alternating lengths, because neighbor direction sum remains parallel. First variation of J_j vanishes, so internal variables do not couple linearly. Put lambda_t=4cos²(pi/N); central bond and inverse inertia force variations are parallel to the alternating tangent pattern (edge force derivative T' and zero first-order w variation). Exact mechanical Hessian eigenvalue per displacement norm is lambda_t[U''(L)-y²/L²], independent of angular stiffness. Thus h=a obeys M hddot=lambda_t[y²/L²-U'']h. In comoving variable b=h/R:
b''+(1+f)b'=[(lambda_t/d²)(y²-L²U'')-(y²-LT)]b/(Mv²).

If an independently calibrated bounded-above tensile potential has T>0 somewhere along a monotone unbounded expansion, it must have U''<0 on a later open interval (otherwise T could not fall from that positive value and U would diverge). On a compact subinterval with U''<0 and v>0, the exact longitudinal coefficient grows as N² for fixed material, m=1, initial bond spacing and energy per site; background independent of N. Bounded damping and cooperative comparison as in M67 give exponential-in-N amplification for suitable perturbation data at start of that interval. This is an interval evolution-operator obstruction, not proof of instability from every initial perturbation or infinite-time Lyapunov exponent. Convex positive-tension potential instead diverges as L->infty and finite energy bounds expansion. Therefore within this fixed ring family neither finite bounded softening tension nor convex sustained tension gives both indefinitely monotone expansion and uniformly restoring longitudinal dynamics. It does not exclude pre-tension with external work, changing topology, other geometries, extra positive strain-gradient stiffness or couplings, or finite-size finite-time stability. The alternating displacement is an exact eigenmode, not just a negative quadratic direction. Angular bending cannot affect it even at arbitrarily large fixed kappa. No emergent arithmetic.

Executed independent JavaScript fixed-step RK4 in tool runtime: 320 central difference Hessian evaluations on full local Hamiltonian (two angular laws, two bond lengths, two wave momenta, eight material sets, five even sizes), 160 reduced background + linear perturbation integrations (1024 and 2048 steps, zero/nonzero wave). All assertions succeeded. Maximum Hessian absolute discrepancy 1.9455842341642438e-6; max absolute conserved per-site energy discrepancy 6.394884621840902e-14; max endpoint relative/absolute refinement discrepancy 3.8344714623789916e-11. Bounded U=8(1-(1+L)^-1), L0=1, v0=3, y0=1, M=c=kappa=1: total energy per site excluding constant angular energy 9>U_infty=8, hence v²>=2*(9-8-.5)=1 as E<=.5; unbounded symmetric expansion energetically and dynamically allowed. Vertical restoring sign throughout test interval z=0..0.12, LT-y²>=1, and observed |x|<=1 for selected l=N/4 (not global stability proof). Tangential endpoint gains N=16,32,64,128,256 are 1.05985884,1.24905549,2.12657576,8.12354788,134.26309402. Zero-wave same material N=256 gain 53.99656849; instability is not inherently wave-induced in this softening law. Free U=0 with angular bending gives 10.60518489 (zero wave exactly 1); convex U=1.5 L² gives .39595894 at N=256, oscillatory on this interval but energy bounds radius. Bounded alternative p=2 gives 60.71957045 at N=256; four seeded random bounded parameter sets give 46.10165292,68.78572760,25.72719663,52.66988817. These controls vary material rather than fitted arithmetic; fixed fraction of lattice modes, fixed log scale interval means physical duration increases with N. Initial configurations investigator-selected, no nonlinear trajectory/CI/lab validation, no exact interval arithmetic; energy conservation alone is insufficient.

Reproduction (JS; executed algorithm with output condensed, same parameters and assertions):
~~~javascript
function run(){
const pi=Math.PI,sin=Math.sin,cos=Math.cos,exp=Math.exp;
let seed=731204;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function mat(kind,C,p,L){
 if(kind==='free')return [0,0,0];
 if(kind==='convex')return [C*L*L/2,C*L,C];
 return [C*(1-(1+L)**(-p)),C*p*(1+L)**(-p-1),-C*p*(p+1)*(1+L)**(-p-2)];
}
const cases=[['free',0,1,1,3,1,1],['convex',3,1,1,3,1,1],['bounded',8,1,1,3,1,1],['bounded',8,2,1,4,1,1]];
for(let i=0;i<4;i++)cases.push(['bounded',7+2*rand(),.7+1.3*rand(),.5+2*rand(),4,.8+.4*rand(),.8+.4*rand()]);
function integrate(cfg,N,steps,zero=false){
 const [kind,C,p,kap,v0,M,c]=cfg,d=2*sin(pi/N),lam=4*cos(pi/N)**2,lv=4*sin(pi/4)**2,zmax=.12;
 const E0=M*v0*v0/2+(zero?0:.5)+mat(kind,C,p,1)[0];
 let a=[0,zero?0:1,v0,1,0,1,0],maxE=0,maxvert=0,minT=Infinity,maxVsign=-Infinity,minTang=Infinity;
 function rhs(z,a){
 const [Q,y,v,x,dx,h,dh]=a,L=exp(z),[,T,Tp]=mat(kind,C,p,L),f=(y*y-L*T)/(M*v*v);
 const gv=(lv/d**2-1)*(y*y-L*T-kap*lv)/(M*v*v);
 const gt=(lam/d**2*(y*y-L*L*Tp)-(y*y-L*T))/(M*v*v);
 return [c*y/v,-y-c*Q/v,(y*y-L*T)/(M*v),dx,gv*x-(1+f)*dx,dh,gt*h-(1+f)*dh]
 }
 const add=(a,b,h)=>a.map((v,i)=>v+h*b[i]);let dt=zmax/steps;
 for(let i=0;i<=steps;i++){
  let z=i*dt,[Q,y,v,x,dx,h,dh]=a,L=exp(z),[U,T,Tp]=mat(kind,C,p,L);
  maxE=Math.max(maxE,Math.abs(M*v*v/2+(Q*Q+y*y)/2+U-E0));
  maxvert=Math.max(maxvert,Math.abs(x));minT=Math.min(minT,L*T-y*y);
  maxVsign=Math.max(maxVsign,y*y-L*T-kap*lv);minTang=Math.min(minTang,y*y-L*L*Tp);
  if(i===steps)break;
  let k1=rhs(z,a),k2=rhs(z+dt/2,add(a,k1,dt/2)),k3=rhs(z+dt/2,add(a,k2,dt/2)),k4=rhs(z+dt,add(a,k3,dt));
  a=a.map((v,j)=>v+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
 }
 if(!a.every(Number.isFinite)||a[2]<=0)throw Error('invalid integration');
 return {v:a[2],vertical:a[3],tangent:a[5],logTang:Math.log(Math.abs(a[5])),maxE,maxvert,minT,maxVsign,minTang}
}
let rows=[],maxE=0,maxRef=0,maxH=0,hcount=0;
for(const cfg of cases)for(const N of [16,32,64,128,256]){
 const [kind,C,p,kap,v0,M,c]=cfg,d=2*sin(pi/N),R=1/d,lam=4*cos(pi/N)**2;
 for(const L of [1,1.13])for(const y of [0,1]){
  function energy(a,power){
   let r=Array.from({length:N},(_,j)=>{let t=2*pi*j/N,b=a*(j%2?-1:1);return [L*R*cos(t)-b*sin(t),L*R*sin(t)+b*cos(t)]});
   let dr=r.map((v,j)=>r[(j+1)%N].map((w,k)=>w-v[k]));
   let lengths=dr.map(v=>Math.hypot(...v)),ts=dr.map((v,j)=>v.map(w=>w/lengths[j]));
   return lengths.reduce((s,l,j)=>{let prev=(j+N-1)%N,delta=1-ts[j].reduce((a,w,k)=>a+w*ts[prev][k],0);
   return s+(y*L)**2/(l*l+lengths[prev]**2)+mat(kind,C,p,l)[0]+kap*(delta+(power?delta*delta:0));},0)/N
  }
  const pred=lam*(mat(kind,C,p,L)[2]-y*y/L**2);
  for(const power of [false,true]){
   let h=.0002,fd=(energy(h,power)+energy(-h,power)-2*energy(0,power))/h**2;
   maxH=Math.max(maxH,Math.abs(fd-pred));hcount++;
   if(Math.abs(fd-pred)>3e-5)throw Error('Hessian '+[kind,N,L,y,fd,pred])
  }
 }
 for(const zero of [false,true]){
  const a=integrate(cfg,N,1024,zero),b=integrate(cfg,N,2048,zero);
  maxE=Math.max(maxE,a.maxE,b.maxE);let ref=Math.max(Math.abs(a.vertical-b.vertical)/Math.max(1,Math.abs(b.vertical)),Math.abs(a.tangent-b.tangent)/Math.max(1,Math.abs(b.tangent)));maxRef=Math.max(maxRef,ref);
  if(ref>2e-6||b.maxE>1e-9)throw Error('refinement '+JSON.stringify({cfg,N,a,b}));
  if(kind==='bounded'&&!zero&&b.minT>0&&b.minTang>0&&!(b.tangent>1))throw Error('missing tangent growth');
  rows.push({kind,C,p,N,zero,...b});
 }
}
return {hcount,integrations:rows.length*2,maxH,maxE,maxRef,rows}
}
console.log(JSON.stringify(run(),null,2));
~~~

Physical discriminator: measure independently both axial tension T and differential stiffness U'', not just angular bending or total energy, and compare small alternating in-plane bond distortions to vertical displacement at identical instantaneous radius and wave energy. If finite stored tensile potential softens, it can remove vertical growth while creating longitudinal growth even without waves. This is conventional mechanical softening in a specific hypothetical reciprocal Hamiltonian. No physical realization of separation-dependent inertia established. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped formulas. Manager handoff: accept M66/M67 analytic claims as scoped, incorporate exact alternating mode obstruction before further tensile sweeps. Recommend genuinely distinct local static material with endogenous hierarchy or independently derived strain-gradient coupling, not more central-bond parameter sweeps. P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification; no notification.
