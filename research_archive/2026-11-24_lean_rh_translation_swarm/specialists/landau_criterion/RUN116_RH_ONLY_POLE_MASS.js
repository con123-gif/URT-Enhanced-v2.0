/*
RUN116 Landau, 29 Nov 2026 — RH-only logarithmic derivative and recurrent pole mass.
Human derivation, exact finite regression executed, native replay NOT done.
No new arithmetic estimate at RH strength, no dependency retired.
Credit Alpoge, Sernau, Claude and collaborators for original compact mathematics.
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Preflight mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five lightning checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c; AGENTS and protocols read.
Current peer commits: 6794a022 prime Hermite repair, 1a529dc0 kernel jets,
447d5768 dependency relative terminal, c517ff49 acceleration A2,
364986d6 integration twist repair, c6bacccd positivity B4. Distinct lane.
Baseline 46167991747 actual status.json blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c
reports pass, returncode 0; all three actual workflow jobs success.
Original/reduced graphs, RUN111 joined endpoint and all A/B/C suppliers retained.
Reread compact PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2,
OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3,
PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9
(analyticAt_entireL, entireL_ne_zero, LSeriesHasSum_mul_vonMangoldt,
tendsto_sub_mul_logDeriv_entireL). At level 1 the base entireL is
riemannZeta1, the pole-removed zeta (see re_logDerivMean_one).
RUN114 274786a9 and RUN115 932dded0 exact commits read. No novelty claim.

1. Dynamic local route.
Start at RUN115 base coefficient obstruction. Three neighbours: (a) more
twist averaging, rejected by its uniform subexponential equivalence;
(b) use PNT/absolute estimates, rejected because these lose signed
exponential cancellation; (c) remove unnecessary all-modulus GRH demand
and change logarithmic derivative to its natural coordinate differential.
Choose (c) for an independent RH-only alternative; not a replacement of
the native all-modulus theorem. Recompute: normalized pole residues now
positive multiplicities with no complex Jacobian factors. This unlocks
uniform block power-sum lower bounds. Thus all-k quantifier can be weakened
to existence of arbitrarily long good blocks. Merge same pole phases
before estimating second moment. Sparse cofinal singleton branch rejected
by conjugate +/-i example. No automatic proof search complexity claim.

2. One finite RH-only equation.
Fix 1/2<beta<1, a=3-beta, b=2-beta. Set s(z)=beta+a(1-z)/(1+z).
Let H(s)=1/(s-1)-sum_p log(p)p^(-s), initially Re s>1.
Euler product gives H=E'/E+P(s), E=(s-1)zeta(s),
P(s)=sum_{p,j>=2}log(p)p^(-js), holomorphic on Re s>1/2 by absolute
local convergence (same bound as RUN114). E is entire and nonzero for
Re s>=1, including s=1. Every pole is simple with positive integer
residue m=zero order. Hence G(z)=-z s'(z) H(s(z)) meromorphic on unit
disk and analytic at zero, real Taylor coefficients. At a pole z_j
corresponding to rho_j its residue is -m_j z_j: the Jacobian cancels.
Define K_k by exp(X z/(1+z))=sum K_k(X) z^k as in RUN114.
For k>=1, d_k=[z^k]G(z) equals exactly
  b^k+(-1)^(k-1) - k sum_p p^(-3) K_k(2a log p).
Indeed -z d/dz log(s(z)-1) = b z/(1-bz)+z/(1+z);
the prime contribution is -z d/dz sum_p p^(-s(z)).
Termwise Cauchy and differentiation valid near 0. On |z|<=1/4,
Re s(z)>=beta+(3-beta)*3/5>2; |p^(-3)K_k|<=4^k p^(-2).
Cutoff at P=8^k leaves absolute coefficient error <= k 2^(-k)
by sum_{n>P} n^(-2)<=1/P. Thus define the finite deficit
  D_k(beta)=b^k+(-1)^(k-1)-k sum_{p<=8^k} p^(-3) K_k(2a log p).
No log(p) multiplier, progression, twist, or density theorem needed.
This is a new RH-only alternative, not a reduction of A/B/C.

3. Pole-mass theorem (uniform in the starting index).
If G has any pole, let R<1 be the smallest pole modulus. There are
finitely many distinct nearest poles z_j=R u_j with |u_j|=1, and a
circle R<r<1 on which subtracting all nearest simple pole terms gives
a holomorphic function in a neighbourhood of the closed disk radius r.
Subtract sum_j m_j/(1-z/z_j); these terms have exactly the required
residue. Cauchy implies
  R^k D_k = P_k + O((R/r)^k)+O(k (R/2)^k),
  P_k=sum_j m_j u_j^(-k), real by conjugation.
Set S=sum m_j>0 and Q=sum m_j^2>0. For any block k=N,...,N+L-1
the mean of w^k for a fixed unit w!=1 has modulus <=2/(L|1-w|),
independent of N. Consequently the mean of P_k tends uniformly to
the weight at u=1 (or 0 if absent), which is nonnegative. The mean
of P_k^2=|P_k|^2 tends uniformly to Q, because distinct phases have
u_i/u_j !=1. This argument does not require irrational phases, simple
zeta zeros, distinct radii, or a zero-free real axis.
Choose finite L0 (depending on nearest poles) so every block length
L>=L0 has mean P>=-Q/(4S), mean P^2>=3Q/4. Since |P|<=S, mean
|P|>=3Q/(4S), and mean positive part >=Q/(4S).
If f is fraction of indices with P_k>=Q/(8S), then
mean positive part <= Q/(8S)+f*S, hence f>=Q/(8S^2).
For sufficiently large N, normalized remainder above has magnitude
<=Q/(16S). Thus on that fraction, D_k>=Q R^(-k)/(16S).
For every 0<epsilon<log(1/R), eventually this exceeds exp(epsilon k).
Uniform block lower density >=Q/(8S^2)>0 of violations. The constants
are proof-dependent, not known numerically for actual zeta.

4. Exact sufficient target and converse.
For beta in any sequence tending to 1/2 from above, and every
epsilon>0, require arbitrarily long consecutive integer blocks of
positive k on which the ONE inequality
  k sum_{p<=8^k} p^(-3) K_k(2(3-beta)log p)
      >= (2-beta)^k+(-1)^(k-1)-exp(epsilon*k)
holds at every k in the block. Arbitrarily long blocks necessarily
contain a suffix with arbitrarily large starting index, so Section 3
contradicts any off-line pole for epsilon<log(1/R). Conversely, if no
pole in disk, Cauchy gives subexponential absolute coefficients; cutoff
error negligible, and all sufficiently large k meet the inequality.
Thus equivalence to zeta nonvanishing in Re>beta. Functional equation
then gives RH. Alternative sufficient condition: good indices have
upper asymptotic density one for each epsilon (positive lower density
of violations excludes this). The block condition is weaker than
all sufficiently large k and does not demand knowing the nearest poles.
It is not justified to assert a uniform bound on L0 independent of beta.
Cofinal good indices alone do NOT suffice.

5. Actual limits.
This removes excess analytic and quantifier constraints, but does NOT
establish prime cancellation or close RH. The signed kernel sum
remains exponentially delicate. No source-matched connection to
native star yet; original analytic endpoint is already accepted, so
do not replace or delete it. Local command -v lean/lake empty;
no rh_scan/prune/reduce/auto/auto_frontier, native CI or new graph audit.
Finite model tests below check exact kernel differentiation, block
moment argument with periodic and rational unit phases, and negative
controls. They are NOT tests of RH or actual infinite prime inequality.
RESUME HERE: prime/audit lanes inspect the exact pole-mass argument,
then try to prove the displayed signed prime bound on arbitrarily long
blocks using a genuinely new arithmetic estimate (or return to native
star suppliers); do not repeat pooling or analytic transport absent a
specific discrepancy. HANDOFF TO prime/audit/integration.
*/

function certificate(){
  function assert(v,msg){if(!v)throw Error(msg)}
  let kernel=0, derivative=0, periodic=0, aperiodic=0, negatives=0;
  const fact=[1n];for(let k=1;k<=30;k++)fact.push(fact[k-1]*BigInt(k));
  function choose(n,j){return fact[n]/(fact[j]*fact[n-j])}
  for(let X=-12;X<=36;X++){
    let x=BigInt(X),J=[1n,x];
    for(let k=1;k<30;k++)J.push((x-2n*BigInt(k))*J[k]-BigInt(k*(k-1))*J[k-1]);
    for(let k=1;k<=30;k++){
      let direct=0n;
      for(let j=1;j<=k;j++)direct+=((k-j)%2?-1n:1n)*choose(k-1,j-1)*x**BigInt(j)*(fact[k]/fact[j]);
      assert(direct===J[k],"kernel");kernel++;
      // z d/dz exp(X z/(1+z)) = X z/(1+z)^2 exp(...).
      let rhs=0n;
      for(let j=0;j<k;j++)rhs+=x*BigInt(k-j)*((k-j-1)%2?-1n:1n)*J[j]*(fact[k]/fact[j]);
      assert(rhs===BigInt(k)*J[k],"derivative");derivative++;
    }
  }
  function checkBlock(vals,den,S,Q){
    let L=BigInt(vals.length),sum=0n,sq=0n,count=0n;
    for(const v of vals){sum+=v;sq+=v*v;if(8n*S*v>=Q*den)count++}
    assert(4n*S*sum>=-Q*den*L,"mean");
    assert(4n*sq>=3n*Q*den*den*L,"second moment");
    assert(8n*S*S*count>=Q*L,"positive frequency");
  }
  for(let a=0n;a<=8n;a++)for(let b=0n;b<=8n;b++)for(let c=0n;c<=8n;c++){
    let S=a+b+2n*c,Q=a*a+b*b+2n*c*c;if(!S)continue;
    const vals=[a+b+2n*c,a-b,a+b-2n*c,a-b];
    for(let start=0;start<4;start++){checkBlock(Array.from({length:4},(_,j)=>vals[(j+start)%4]),1n,S,Q);periodic++}
  }
  const D=65n,N=128,starts=[0,17,71],end=198;
  const pow=[1n];for(let k=1;k<=end;k++)pow.push(pow[k-1]*D);
  function rePowers(x,y){let re=1n,im=0n,arr=[];for(let k=0;k<=end;k++){arr.push(re);[re,im]=[re*x-im*y,re*y+im*x]}return arr}
  const u=rePowers(39n,52n),v=rePowers(25n,60n);
  for(let a=0n;a<=2n;a++)for(let b=0n;b<=2n;b++)for(let c=0n;c<=2n;c++)for(let d=0n;d<=2n;d++){
    const S=a+b+2n*c+2n*d,Q=a*a+b*b+2n*c*c+2n*d*d;if(!S)continue;
    for(const start of starts){
      const vals=Array.from({length:N},(_,j)=>{const k=start+j;return ((a+(k%2?-b:b))*pow[k]+2n*c*u[k]+2n*d*v[k])*pow[end-k]});
      checkBlock(vals,pow[end],S,Q);aperiodic++;
    }
  }
  // Sparse good indices cannot suffice: conjugate +/-i pair is zero on odd k.
  assert([2n,0n,-2n,0n][1]===0n&&[2n,0n,-2n,0n][0]>0n,"sparse");negatives++;
  // A negative real residue reverses the needed one-sided conclusion.
  let caught=false;try{checkBlock([-1n,-1n,-1n,-1n],1n,1n,1n)}catch(e){caught=true}assert(caught,"sign");negatives++;
  // Equal phases must merge before computing Q (cross terms otherwise survive).
  assert(1n*1n+2n*2n!==(1n+2n)**2n,"merge");negatives++;
  return {kernel,derivative,periodic_blocks:periodic,rational_phase_blocks:aperiodic,negative_controls:negatives}
}
console.log(JSON.stringify(certificate()));
// Executed result: {"kernel":1470,"derivative":1470,"periodic_blocks":2912,"rational_phase_blocks":240,"negative_controls":3}
