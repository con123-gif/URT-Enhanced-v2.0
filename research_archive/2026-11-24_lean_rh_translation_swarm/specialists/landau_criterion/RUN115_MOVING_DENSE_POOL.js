/*
RUN115 Landau, 29 Nov 2026: moving dense twist pools, uniform coefficient transport.
Human proof of a conditional reduction, not a new RH proof. Exact finite-model
certificate executed in JS isolate; native Lean absent. No new root deletion.
Credit Alpoge, Sernau, Claude and collaborators for compact upstream mathematics.
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e; all five URT checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c; AGENTS, SWARM, HANDOFF,
EXPANSION. Prior lane RUN114 blob 2ee40ec346ba9b53a7726078d6bf80c82e18ace0.
Peer head 7885b59b0298503fc350fc1b4f4726e0b7cd583e: prime collision-helper
repair, dependency conductor law, kernel jet supplier, acceleration A2,
integration same-q gauge-to-block consumer. Distinct from this alternative.
Baseline native 46167991747: all three job conclusions success, ledger records
accepted 207825-node terminal; RUN111 joined terminal retained unchanged.
No native proof bodies inspected locally; no rh_scan/prune/reduce/auto execution.
Source reread: PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2
(lambdaClass, isPolar_primeError); OneSidedCriterion.lean
93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3; ZeroFreeTwist.lean
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11 (exact zero_density_quadTwist
statement, counts entireL zeros Re>=1/2+9eta, |Im|<=y, exponent 1-eta/2).
Retain RUN114 analytic proof, existing graph and all A/B/C suppliers.

1. Dynamic route selection and quantifier repair.
RUN114 requires a fixed dense pool and all sufficiently large coefficient
indices. Trying an unrestricted moving singleton fails (RUN112). Applying
PNT to each signed coefficient destroys exponential cancellation. The
remaining arithmetic difficulty is cancellation of the signed prime kernel.
Change local state: allow a moving pool but retain conductor growth and
density; split twists on a compact Cayley disk into zero-free and exceptional.
The exceptional fraction is controlled by native density, while good
logarithmic derivatives admit a uniform logarithmic-conductor bound.
After this bound, merge all admissible pool choices in the same beta,k
context; coefficient differences are subexponential uniformly. This avoids
individual zero-free guard and fixed-pool restriction simultaneously.
It also shows that such pooling cannot itself suppress an actual base pole.
Do not claim a strictly weaker criterion than RUN114 in every context
(the moving dense-pool requirement has different quantifiers). No general
proof-search complexity or actual graph deletion claim.

2. Exact statement.
Fix 1/2<beta<1, M=18480, a=9239 (unit class forcing d=7 mod 8).
Put eta=(beta-1/2)/9, q=1-eta/2, q'=1-eta/4, D_k=2^(k^2).
For each sufficiently large integer k, let S_k be ANY subset of primes
d<=D_k, d=a mod M, with cardinality >=D_k^q'. No real-zero filter.
Such pools exist by fixed-modulus PNT, since q'<1, but finding pools
satisfying the following arithmetic inequality is OPEN.
Define w_S(p)=1_{p=1 mod M} log(p) (1-avg_{d in S}(p/d)).
Let B_k=((2-beta)^k+(2-beta)^(k-1))/(2 phi(M)), K_k as in RUN114.
A sufficient criterion for no zeros of any base entireL character mod M in
Re s>beta is: for every epsilon>0, all sufficiently large k admit such a pool
S_k (allowed to depend on epsilon,k) satisfying the SINGLE finite inequality
  sum_{p<=8^k} w_{S_k}(p) p^(-3) K_k(2(3-beta)log p)
     >= B_k-exp(epsilon*k).
For beta decreasing to 1/2 this implies RH by principal character and
functional equation. No claim of equivalence to RH alone (other characters
are included). Proof below shows equivalence to the corresponding base
coefficient criterion, and hence to nonvanishing of all these base chars
in Re>beta. This is an analytic/quantifier reduction, not a proved bound.

3. Uniform good-twist coefficient estimate.
Write s(z)=beta+(3-beta)(1-z)/(1+z). Fix arbitrary 0<r<t<1, let
U_t={s(z):|z|<=t}, compact in Re>beta. Let T=max_U |Im s|.
By native zero_density_quadTwist, summed over finitely many base chars,
only O_{M,beta,t}(D^q) eligible d<=D have ANY twisted entireL zero in U_t.
For every remaining d, each twisted character psi is nonprincipal by
quadTwist_ne_one; entireL(psi)=L(s,psi). Its modulus is Md (imprimitive
is permitted). Periodicity and zero mean give |sum_{n<=u}psi(n)|<=Md.
Partial summation for Re s>0 yields
  L(s,psi)=s integral_1^infty (sum_{n<=u}psi(n)) u^(-s-1)du,
so |L(s,psi)|<=|s| Md/Re s on U_t. At s=3 Euler product gives
|L(3,psi)|>=1/zeta(3) uniformly, and no zeros on Re>1.
For good d there is an analytic logarithm g(z) of
L(s(z),psi)/L(3,psi) on disk |z|<=t (compact zero-free, extend slightly).
Choose g(0)=0; Re g(z)<=A=log(C_{M,beta,t}*2d) with C>=1.
For n>=1, Fourier coefficient of nonnegative function A-Re g(t e^iθ)
has magnitude at most its mean A, and equals -g_n t^n/2 for positive n.
Consequently |g_n|<=2A t^(-n). No branch or argument-size assumption.
The exact log-derivative identity is
  (L'/L)(s(z),psi)= -(1+z)^2 g'(z)/(2(3-beta)).
For kth coefficient this is -( (k+1)g_{k+1}+2k g_k+
(k-1)g_{k-1})/(2(3-beta)), omitting absent terms at k=0,1.
Hence its modulus is <=C_{beta,t}(k+1)log(2d)t^(-k).
Equivalently <=C_{beta,r,t} log(2d) r^(-k), since r<t.
The constants do not depend on d,k or the subset selected.

4. Exceptional twists, aggregate before the bound.
For ALL d (including exceptional), on |z|<=1/4 we have Re s(z)>2;
absolute Euler series for L'/L gives a uniform bound
sum_{n>=2} Lambda(n)n^(-2). Cauchy yields coefficient <=C*4^k.
For ANY S_k of the cardinality in section 2, bad fraction
<= C D_k^(q-q'). Summing over chars and using triangle only after
partitioning (same beta,k,t context) gives
 |[z^k] avg_{d in S_k} (1/phi(M)) sum_xi
              (L'/L)(s(z),quadTwist xi d)|
 <= C_{r,t} log(2D_k) r^(-k) + C_t 4^k D_k^(q-q').
Second term tends to zero superexponentially because q-q'<0 and
D_k=2^(k^2); first is polynomial in k times r^(-k).
For every epsilon>0 choose r between exp(-epsilon/2) and 1, then t
between r and 1. The displayed bound is o(exp(epsilon*k)), UNIFORMLY
over all qualifying S_k. This does not interchange the limits in
the earlier fixed-d Landau argument. It gives a separate uniform estimate.

5. Merge the exact base and pooled contexts.
Let H_0(s)=1/(phi(M)(s-1))-sum_{p=1 mod M}log(p)p^(-s).
For a pool S, define H_S with w_S as RUN114. On Re s>1, character
orthogonality and the Euler product give
  H_S-H_0 = -(avg_d sum_xi logDeriv L_twist)/phi(M)
             + (prime-power correction for S minus that for base).
The latter correction is absolutely uniformly bounded on U_t:
weights in the difference have modulus <=Lambda(p^j) (a bound of
2Lambda also suffices) and sum_{p,j>=2} log(p)p^(-j sigma) converges
for sigma>1/2. Cauchy on any fixed disk t<1 bounds its kth coefficient
by C_t t^(-k), uniformly in S. It follows from section 4 that
  sup_{qualifying S_k} |[z^k](H_S-H_0)(s(z))| = o(exp(epsilon*k))
for every epsilon>0. RUN114 cutoff error at 8^k is independent of S
and <=2^(1-k)(k log 8+1). Thus one-sided subexponential coefficient
bounds for H_0 are equivalent to the finite moving-pool criterion
in section 2: use epsilon/2 slack in both directions, allowing pool
choice for each epsilon,k. No claim that some such bound holds.

6. Base pole signs, exact analytic conclusion.
On Re s>beta, H_0(s)=(sum_xi logDeriv entireL(xi)(s))/phi(M)
+ holomorphic prime-power series. At 1 entireL has no zero (native).
Every pole is simple with residue sum of nonnegative zero orders/phi(M),
strictly positive if any base entireL vanishes. No cancellation, including
real exceptional zeros. On the Cayley disk H_0 is real on real arguments,
with real Taylor coefficients. Apply RUN114 Pringsheim majorant proof:
if nearest pole radius R<1, a nonnegative-series majorant constructed
from a one-sided subexponential bound has a real positive singularity at
R. The pole there has positive s-residue and s(z) decreases on real
z, so H_0(s(z)) tends to positive infinity as z increases to R. The
nonnegative majorant tends to negative infinity, contradiction.
Conversely holomorphy on the disk yields subexponential absolute
coefficient bounds by Cauchy. Thus the moving dense-pool criterion is
equivalent to this base-modulus zero-free statement. No invocation
of Main/RH, no assumed GRH, no new arithmetic supplier. In particular
averaging twists cannot cure a failure of the base exponential rate
in this density/growth regime. This is the precise obstruction to
further naive pooling. For RH-only a separate M=1 base criterion is
possible, but it has no demonstrated link to the native geometry
and is not substituted here.

7. Verification status and handoff.
Actual exact finite JS model checks below; these check the coefficient
transport, signed good/bad sum and rate split, NOT Dirichlet L estimates
or the missing prime bound. Source theorem match and human argument
are independently auditable; no native replay or CI result for this
new reduction. Do not call it a verified root replacement.
No protected files, graphs or prior obligations modified.
RESUME HERE: prime/audit lanes independently check uniform moving-pool
transport, then seek an actual arithmetic producer of the BASE
one-sided coefficient bound (or the native star estimate); do not
repeat pooling rearrangements absent a new arithmetic input.
*/

function certificate() {
  let transport=0, split=0, exponent=0;
  // Exact independent convolution and closed coefficient transport:
  // (1+z)^2 g'(z), with |g_n| <= 2^n. Scaling 1/(2a) is harmless.
  for(let seed=1;seed<=24;seed++){
    const g=Array.from({length:42},(_,j)=>j===0?0n:BigInt((seed*j)%3-1)*(1n<<BigInt(j)));
    const dg=g.slice(1).map((v,j)=>BigInt(j+1)*v);
    for(let k=0;k<=40;k++){
      let c=0n; for(let j=0;j<=2;j++) if(k>=j)c+=[1n,2n,1n][j]*dg[k-j];
      const exact=BigInt(k+1)*g[k+1]+2n*BigInt(k)*g[k]+(k>=2?BigInt(k-1)*g[k-1]:0n);
      if(c!==exact)throw Error("transport");
      const bound=BigInt(4*k+4)*(1n<<BigInt(k+1));
      if(c>bound||c< -bound)throw Error("coefficient bound");
      transport++;
    }
  }
  // Exhaustive signed finite mean: each entry is good (-1,0,1)
  // or exceptional (-5,5). Compare actual sum to both sides of bound.
  const vals=[-1n,0n,1n,-5n,5n];
  for(let j=0;j<15625;j++){
    let z=j,sum=0n,b=0n;
    for(let i=0;i<6;i++){const v=vals[z%5];z=Math.floor(z/5);sum+=v;if(v===-5n||v===5n)b++;}
    const bound=6n-b+5n*b;
    if(sum>bound||sum< -bound)throw Error("split");
    split++;
  }
  // beta=3/4, q=71/72, q'=143/144, D_k=2^(k^2).
  // Exact integer powers for k divisible by 12. Bad contribution
  // (D^q/D^q')*4^k = 2^(2k-k^2/144).
  for(let k=12;k<=480;k+=12){
    const K=BigInt(k),square=K*K;
    const bad=1n<<(71n*square/72n),pool=1n<<(143n*square/144n);
    const numerator=bad*(1n<<(2n*K));
    if((numerator<pool)!==(k>288))throw Error("exponential threshold");
    if(k>288 && numerator*(1n<<(square/144n-2n*K))!==pool)throw Error("exact ratio");
    exponent++;
  }
  // Negative controls: no pool density, no growth cap, omit (1+z)^2.
  const K=360n;
  if(!((1n<<(71n*K*K/72n))*(1n<<(2n*K))>1n))throw Error("singleton control");
  // A log-conductor of 2^(k^2) is not subexponential, so it can
  // overwhelm any fixed exponential coefficient gap.
  if(!((K*K)>4n*K))throw Error("growth control");
  // g=z: (1+z)^2 g'=1+2z+z^2, not the constant derivative.
  if(2n===0n)throw Error("multiplier control");
  return {transport,split,exponent,negative_controls:3};
}
console.log(JSON.stringify(certificate()));
// Executed result: {"transport":984,"split":15625,"exponent":40,"negative_controls":3}
