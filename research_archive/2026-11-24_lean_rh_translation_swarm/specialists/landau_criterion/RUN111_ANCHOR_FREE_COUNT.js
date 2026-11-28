/*
RUN111 Landau lane — anchor-free Chebyshev count / finite scale alternative
28 November 2026. Conditional human analytic reduction; exact rational
finite checks executed in connector JS. No new Lean check, no terminal
edge deletion, no historical novelty claim. Credit Alpöge, Sernau, Claude
and collaborators. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations ff05be6e277abc5f9b955c52e1577d8712f0a86e;
all five lightning checkpoints read (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c).
AGENTS, SWARM, HANDOFF, EXPANSION, continuity excerpts read.
Actual source read: grh-compact/src/New/Endgame/PrimeError.lean
63eb3d79d95ad815878e623b96f237240058c8e2 (primeError_eq_sum,
isPolar_primeError, lambdaSum, lambdaClass_nonneg_and_abs_le);
Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9
(IsPolar, landau); New/Endgame/OneSidedCriterion.lean
93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3
(entireL_ne_zero_of_primeError_le, eventually_moment_le).
RUN109 narrow-window proof and RUN110 exact anchor read. Search commit
terms prime count deficit, finite difference, anchor-free and Chebyshev
did not locate this specific local criterion; search not exhaustive.

Baseline receipt a8b088f03046dd180861e4427697af3b38b1697a re-read:
run 46167991747 terminal and graph exit 0, standard axioms, human
assembly and original full replay false. Peer RUN111 integration
d2236eb1aa6c03674744f88c316572e528a1fad5 records actual newer terminal
run 46180107827; 22 old absent, 32 new reachable, 207803 shared.
Propagate accepted terminal state once; no duplicate replay. Both
signed heights, quantitative volume factorization, A/B/C remain live.
Local B3/B2 warm object handoff from RUN110 remains pending, separate.
No local native execution of rh_scan/prune/reduce/auto/frontier this run.

1. Dynamic branch search.
RUN110 finite anchor Q has common tail R(y), needs arbitrarily large y
at each fixed window and PNT limit. First explore direct combined
count integral: by hinge derivative, prefix and middle merge exactly
into one A(u), a nonnegative step count. Recompute resistance: if
subtract the same R at a FIXED relative scale c>1, constant and
remote anchor vanish identically, but need check pole sign. Forward
difference passes: multiplier 1-c^(s-1) is nonzero Re s<1 and
positive on real s<1. Reverse difference fails the sign guard.
Recompute: derivative of the same R is the infinitesimal version,
with entire multiplier 1-s and simpler arithmetic count; verify
local absolute continuity and growth directly from source. Both
routes share identical fixed d,M count context; retain both since
finite difference allows cancellation not captured by count positive
part. Reject replacing the remaining arithmetic bound by ordinary
PNT: relative o(1) need not give power decay. Preserve RUN109/110
routes, no implication from RUN110 to the new criterion asserted.

2. Exact source-matched derivative transport.
Fix eligible prime d, M>0, d=7 mod 8, gcd(d,M)=1, phi=phi(M).
Let lambda(n)=lambdaClass d M n, A(x)=sum_(n<=x) lambda(n),
A_p(x) the same sum over primes only; nonnegative weights.
For x>=1 source definition is
 R(x)=sum_n lambda(n)(1/n-1/x)_+ - log(x)/phi - kappa.
The sum is finite locally, and R is locally absolutely continuous
on (0,infinity). Away from the integer jump points,
 R'(x)=A(x)/x^2-1/(phi*x).
With E(v)=R(exp v), define C(v)=1/phi-A(exp v)/exp v.
Then E'=-C a.e. on v>=0, and C is measurable everywhere. Source
lambda(n)<=2n gives |C(v)|=O(exp v), sufficient for IsPolar.
If Phi is the original polar witness and r its residue, integrating
by parts for Re s>2 (boundary at infinity zero) gives
 Laplace(C)(s)=E(0)+(1-s)Phi(s).
This is meromorphic on C, analytic after multiplication by s-1
on Re s>=1, with residue r_C(rho)=(1-rho)r(rho) for Re rho>0.
Native IsPolar guarantees r=0 on Re>=1: off s=1 use analyticity
of (s-1)Phi, at 1 its analytic value is 0. Thus real residue sign
is preserved above beta for beta in (1/2,1), and no pole in the
target half-strip can vanish. For all admissible d in the native
twist family use the original signed residue argument; at the
selected d the quadratic twists are nonvanishing at the target
rho and real interval, giving nonnegative real residue signs.
No RH assumption, no Main import, no assumption of PNT uniformity.

By RUN109's conditional human narrow-window lemma, a new sufficient
arithmetic criterion is: for every fixed beta in (1/2,1), every
eligible d of the native family (fixed M), some fixed delta in (0,1],
for each eta>0 and Y0 there exists Y>=max(2,Y0) with
 integral_Y^(Y^(1+delta)) [x/phi-A_p(x)]_+ x^(-beta-1) dx <= Y^eta. (C)
Indeed A>=A_p, so the positive mass for C is no larger. Apply
RUN109 to C, then r_C=0 implies r=0 in beta<Re<1. Use the original
native twist selection, modulus bridge and reflection. The original
eventual variant C(v)<=exp((beta-1)v) also feeds native Landau.
This removes the remote anchor, unknown kappa, all reciprocal
prime weights, and the extra smoothing from the sufficient
arithmetic statement. Prime-only removal is harmless in either
direction up to slack: omitted cumulative weight
O(sqrt(x) log^2(2x)) follows by counting p^a<=x, a>=2,
lambda(p^a)<=2 log p. Its weighted integral from Y to infinity
is o(1) for beta>1/2. No proof of (C); cofinal transport relies on
the prior human lemma, not on a new kernel audit.

3. Alternative finite fixed-scale criterion with signed cancellation.
Fix c>1 and L=log c. Let D(x)=R(x)-R(cx)=integral_0^L C(log x+u) du.
Then exactly
 D(x)=log(c)/phi - A(x)(1/x-1/(cx))
      -sum_(x<n<=cx) lambda(n)(1/n-1/(cx)).
Equivalently log(c)/phi - integral_x^(cx) A(t)/t^2 dt.
The prefix/middle are combined before taking positive parts.
The Laplace transform of D(exp v) is
 (1-exp((s-1)L))*Phi(s)
 + exp((s-1)L)*integral_0^L E(w)exp((1-s)w) dw.
The last term is entire by local integrability on a compact
interval. The first multiplier never vanishes for Re s<1, and
is positive for real s<1. At Re>=1 original r=0, so the sign
condition is preserved everywhere needed. The same native growth
bound follows from |E(v+L)|<=C exp(v+L). Hence apply RUN109
or original eventual Landau to D. Prime-only D_p is obtained by
replacing A and lambda by prime terms in the displayed formula.
D<=D_p; power omission integrated is o(1) by the same count bound.
One sufficient criterion is the cofinal integral of [D_p]_+
against x^-beta <=Y^eta, with the same quantifiers as (C).
This is implied by (C) with narrower fixed delta' in (0,delta):
for x in [Y,Y^(1+delta')], cx<=Y^(1+delta) for sufficiently large Y.
Tonelli and substitution t=x exp(u) give the factor
 integral_0^L exp((beta-1)u) du times the original positive mass;
apply (C) with eta/2 to absorb this constant. No reverse or strict
separation asserted for the actual arithmetic function. Keep
both count and signed finite-scale branches; finite scale may
be cheaper arithmetically. No anchor y->infinity anywhere.

4. Obstruction to a PNT-only solution.
For the continuous model A_model(x)=x/phi-x^a with beta<a<1,
nonnegative monotone for sufficiently large x, PNT ratio holds,
but C_model=x^(a-1), D_model=(1-c^(a-1))/(1-a)*x^(a-1).
Both positive integrals on [Y,Y^(1+delta)] grow as
Y^((1+delta)(a-beta)) up to a positive constant and lower-order
term, failing the criterion for sufficiently small eta. This is
a deterministic model counterexample to the inference, not actual
primes or a disproof of RH. Do not turn relative o(1) into a
power bound or infer positivity from smoothing alone.

5. Executed checks.
Identical certificate below executed in connector JS using BigInt
rational arithmetic: {"finite_identities":2072,"telescoping":2072,"local_slopes":100,"negative_controls":3}.
Independent hinge, prefix/middle, and direct step integral compared,
including noninteger endpoints and jumps, additive intervals, local
slope checks and three damaged formulas rejected. Finite tests do
not prove the cofinal arithmetic estimate or native Lean transport.
No new graph/axiom evidence claimed, no protected edits, no deletion
of original or reduced graph. Status conditional human derivation,
independent audit and replay pending. No general O(N) proof-search claim.

RESUME HERE: prime/Landau lane, attempt the single finite-scale
prime count inequality log(c)/phi <= integral_x^(cx) A_p(t)/t^2 dt
plus a cofinal weighted positive error at fixed c=2. Use the same
d,M and control joint prefix/middle; investigate actual arithmetic
supplier rather than repeat smoothing or PNT. Audit may independently
check derivative and forward difference polar transports. Integration
retains the original B2/B3 warm-object handoff. HANDOFF prime/audit/integration.
*/
function certificate(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t}return a||1n};
  const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denom");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),inv=a=>q(a[1],a[0]),cmp=(a,b)=>{const t=a[0]*b[1]-b[0]*a[1];return t<0n?-1:t>0n?1:0}, eq=(a,b)=>cmp(a,b)===0,Z=q(0), max=(a,b)=>cmp(a,b)>=0?a:b;
  const assert=(v,m)=>{if(!v)throw Error(m)};
  const weight=n=>q((n*7+3)%13,3);
  function count(x){let A=Z;for(let n=1;cmp(q(n),x)<=0;n++)A=add(A,weight(n));return A}
  function hinge(x,n){return max(Z,sub(inv(q(n)),inv(x)))}
  function sumH(x){let s=Z;for(let n=1;cmp(q(n),x)<=0;n++)s=add(s,mul(weight(n),hinge(x,n)));return s}
  function split(x,y){let s=mul(count(x),sub(inv(x),inv(y)));for(let n=1;cmp(q(n),y)<=0;n++)if(cmp(q(n),x)>0)s=add(s,mul(weight(n),sub(inv(q(n)),inv(y))));return s}
  function stepIntegral(x,y){let l=x,A=count(x),s=Z;for(let n=1;cmp(q(n),y)<0;n++)if(cmp(q(n),x)>0){const b=q(n);s=add(s,mul(A,sub(inv(l),inv(b))));A=add(A,weight(n));l=b}return add(s,mul(A,sub(inv(l),inv(y))))}
  let cases=0,additive=0,slopes=0;
  for(let i=2;i<=75;i++){const x=q(i,3);for(let j=i;j<=i+27;j++){const y=q(j,3),z=q(j+8,3);const a=sub(sumH(y),sumH(x)),b=split(x,y),c=stepIntegral(x,y);assert(eq(a,b)&&eq(b,c),"anchor or step mismatch");assert(cmp(b,Z)>=0,"negative count integral");assert(eq(split(x,z),add(b,split(y,z))),"scale telescoping");cases++;additive++}}
  for(let n=1;n<=100;n++){const x=q(4*n+1,4),y=q(4*n+3,4);assert(eq(sub(sumH(y),sumH(x)),mul(count(x),sub(inv(x),inv(y)))),"local slope");slopes++}
  const x=q(2),y=q(4);assert(!eq(split(x,y),mul(count(x),sub(inv(x),inv(y)))),"omitted middle control");assert(!eq(split(x,y),sub(sumH(x),sumH(y))),"reversed difference control");assert(!eq(split(x,y),mul(count(y),sub(inv(x),inv(y)))),"right-end count substitution control");
  return {finite_identities:cases,telescoping:additive,local_slopes:slopes,negative_controls:3};
}
console.log(JSON.stringify(certificate()));
