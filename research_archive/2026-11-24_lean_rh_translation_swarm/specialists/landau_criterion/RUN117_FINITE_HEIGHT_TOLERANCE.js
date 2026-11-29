/*
RUN117 Landau — 29 November 2026: a proven nonzero tolerance for RUN116,
and a finite-height obstruction to extending it to all tolerances.
Human analytic derivation + exact integer geometry check, NOT Lean replay.
Credit Alpöge, Sernau, Claude and collaborators for compact source.
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Preflight latest mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five lightning checkpoints,
AGENTS, protocols and expansion read. RUN116 5bc3e335 exact diff read.
Peers: b79f3feb prime rank caller, a17c75ff dependency triangle cost,
5a4bc8a9 A2 terminal, caa0d626 integration relative endpoint, c74d5552
kernel jets. No duplicate work on their current callers.
Baseline actual status.json b79fa2f7645c9a43ba4568bea712d13dbb1a847c
reports pass, returncode 0; independently fetched all 3 successful jobs
for run 46167991747. Original graph and all native obligations retained.
The relative endpoint run 46206535867 is described in the current spine;
not independently replayed here. No import of a claimed RH theorem.

1. Dynamic decisions.
RUN116 gives a prime-only coefficient condition equivalent to nonvanishing.
Try applying known finite-height verification to its nearest-pole geometry,
rather than another formal re-expression. The finite-height input is an
external rigorous published theorem (not assumed full RH):
D. Platt, T. Trudgian, Bull. Lond. Math. Soc. 53 (2021), 792–797,
"The Riemann hypothesis is true up to 3*10^12",
https://doi.org/10.1112/blms.12460, https://arxiv.org/abs/2004.09765.
Publisher abstract actually retrieved: all zeta zeros with
0<gamma<=3*10^12 have real part 1/2. Use conjugation for negative gamma,
Euler product/nonvanishing for Re>=1, alternating series for 0<s<1:
eta(s)>0 and eta(s)=(1-2^(1-s))*zeta(s), hence no real zero there.
No assertion this is the largest verified height currently available.

2. Proven prime coefficient estimate.
Use exactly RUN116's fixed beta in (1/2,1), a=3-beta, b=2-beta,
s(z)=beta+a(1-z)/(1+z), and
G(z)=-z*s'(z)*(1/(s(z)-1)-sum_p log(p)*p^(-s(z))).
Use the meromorphic extension E'/E+P (E=(s-1)zeta(s),
P=sum_(p,j>=2) log(p)p^(-js), locally holomorphic Re>1/2).
All potential poles in the unit disk arise from zeta zeros rho with
Re(rho)>beta, simple poles with residue -m*z_rho; no cancellation by P.
For rho=beta+x+it, 0<x<1-beta, |t|>T=3*10^12 by the external result,
the exact inverse Cayley radius is
 |z_rho|^2 = ((a-x)^2+t^2)/((a+x)^2+t^2)
           = 1-4*a*x/((a+x)^2+t^2).
For fixed t, x/((a+x)^2+t^2) has positive derivative because
a^2+t^2-x^2>0. For fixed x>0 it decreases with |t|.
Therefore |z_rho| >= R_beta where
 R_beta^2=(T^2+4)/(T^2+(4-2*beta)^2).
This disk is zero-free for E(s(z)) and G is holomorphic inside it.
No need to assume a pole exists. The boundary is not claimed holomorphic.

Set kappa_beta= -log R_beta = .5 log(1+((4-2*beta)^2-4)/(T^2+4)).
Since log(1+y)<=y and beta>1/2,
  kappa_beta < 5/(2*T^2) = 1/3600000000000000000000000.
For ANY fixed epsilon>kappa_beta choose r with exp(-epsilon)<r<R_beta.
Cauchy on this fixed circle yields |[z^k]G|<=M_r*r^(-k).
The RUN116 coefficient identity and cutoff error <=k*2^(-k) give
 |D_k(beta)| <= M_r*r^(-k)+k*2^(-k) <= exp(epsilon*k)
for all sufficiently large k, where
 D_k(beta)=(2-beta)^k+(-1)^(k-1)
            -k*sum_(p<=8^k) p^(-3)*K_k(2*(3-beta)*log p).
The cutoff proof is unchanged: on |z|=1/4, Re s(z)>2;
Cauchy gives |p^(-3)K_k|<=4^k*p^(-2); sum n>8^k <=8^(-k).
Thus for every fixed beta in the interval and every epsilon >=
5/(2*T^2) the RUN116 signed inequality holds eventually, even two-sided.
This is a genuine partial bound for the original coefficient target,
deduced from established finite-height verification, NOT an RH proof.
The starting k is nonexplicit and depends on beta and epsilon; no
uniformity in beta or explicit finite-prime computation is asserted.

3. Recompute resistance, backtrack from finite-height-only route.
The remaining tolerance interval is 0<epsilon<=kappa_beta, not removed
by the published finite-height theorem. At T=3*10^12 the extreme
beta->1/2 squared radius is the EXACT fraction
  9000000000000000000000004 / 9000000000000000000000009.
Double precision rounds it to 1, so a numerical near-unit-disk
pole-radius test cannot certify holomorphicity. This is a precision
obstruction, not a proof that a hypothetical zeta zero exists.
One possible off-line pole at this height contributes a factor at most
exp(k*kappa_beta); fixed-center coefficient amplification by e would
require k>=1/kappa_beta (>3.6*10^24 in the universal bound).
This is a per-pole radius amplification observation, not a lower bound
on every possible detection algorithm and not a claim that computation
of this many terms would settle RH.

Why positivity/PNT plus finite-height and residue guards alone cannot
prove the missing tolerances: choose sigma in (beta,1), t>T, and
U>=log(2)/(1-sigma). Define a positive continuous model in log variable u:
  g(u)=e^u for 0<=u<U;
  g(u)=e^u-2*e^(sigma*u)*cos(t*u) for u>=U.
g>=0 by choice of U. Its cumulative mass is e^u+O(e^(sigma*u));
in x=e^u this has a power-saving PNT-like error, hence every fixed
logarithmic PNT saving. For Re s>1 its Laplace transform satisfies
  1/(s-1)-int_0^infty g(u)e^(-s*u)du
    = exp(-(s-rho)*U)/(s-rho)
      +exp(-(s-conj(rho))*U)/(s-conj(rho)), rho=sigma+i*t.
The right side extends meromorphically with exactly two poles, positive
unit residues, above height T, and no real pole. Under the same Cayley
differential as RUN116 these poles become -z_rho residues and force
exponential violations by RUN116's pole-mass theorem. Consequently
finite-height, nonnegative mass, ordinary PNT (even a fixed power
saving above beta), and positive pole residues are logically insufficient
within this enlarged model class. This is not a discrete prime or Euler
product counterexample; the actual zeta/prime problem retains that
additional arithmetic structure. Do not conflate it with a zeta zero.
No further coefficient rearrangement justified by just these premises.
Rejected branch: pretend arbitrarily small numerical tolerance equals
the universal all-epsilon quantifier.

4. Actual evidence and live dependencies.
Exact BigInt check below was executed in connector JavaScript (1700
radius comparisons, exact endpoint fraction and high-pole negative
control). It checks formula geometry, not finite zero verification or
an infinite prime sum. External result cited, not recomputed. The
analytic proof is human and requires independent audit; no Lean/CI
verification of this alternative, no rh_scan/prune/reduce/auto/frontier
execution and no changed native dependency. Existing E1 native endpoint
uses original A/B/C, do not retire it. No general O(N) claim.
RESUME HERE: return to actual B3/B2 same-data spread join
COMPACT_RUN105_DIRECT_RESTRICTED_B2_B3_JOIN.lean; inspect registered
shared-runner/cache evidence for both accepted objects and replay its
six-caller transport in one authenticated environment if not already
claimed. Do not create another equivalent prime inequality; the
remaining arithmetic estimate needs new prime-specific structure.
HANDOFF prime/audit/integration. Human RH reconstruction remains OPEN.
*/
function certificate(){
 const T=3000000000000n,n=100n;
 let checks=0;
 for(let B=51n;B<100n;B+=3n){
  const A=300n-B,M=100n-B;
  for(let X=1n;X<=M;X++)for(const t of [T,T+1n,2n*T,10n*T]){
   const lhs=(A-X)**2n+(n*t)**2n,ld=(A+X)**2n+(n*t)**2n;
   const rn=4n*n*n+(n*T)**2n,rd=(400n-2n*B)**2n+(n*T)**2n;
   if(lhs*rd<ld*rn)throw Error("radius");checks++;
  }
 }
 const n0=T*T+4n,d0=T*T+9n;
 if(d0-n0!==5n)throw Error("endpoint");
 // beta=5/8, sigma=3/4, a=19/8, x=1/8, t>T.
 const a=19n,x=1n,t=T+1n;
 const mn=(a-x)**2n+(8n*t)**2n,md=(a+x)**2n+(8n*t)**2n;
 if(!(mn<md))throw Error("model pole");
 return {checks,T:String(T),endpoint_radius_squared:{num:String(n0),den:String(d0)},float_rounds_to_one:Number(n0)/Number(d0)===1,model_exact_inside_disk:mn<md};
}
console.log(JSON.stringify(certificate()));
// Executed: {"checks":1700,"T":"3000000000000","endpoint_radius_squared":{"num":"9000000000000000000000004","den":"9000000000000000000000009"},"float_rounds_to_one":true,"model_exact_inside_disk":true}
