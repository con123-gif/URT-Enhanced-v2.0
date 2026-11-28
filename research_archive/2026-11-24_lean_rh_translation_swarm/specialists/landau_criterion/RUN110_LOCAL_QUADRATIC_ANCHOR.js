/*
# RUN110 — finite half-scale quadratic averaging, exact prime-only anchor
28 November 2026. Conditional human analytic/arithmetic reduction; exact
rational finite kernel certificate executed in connector JS. No new Lean
execution or terminal proof-body deletion. Credit Alpöge, Sernau, Claude
and collaborators. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
506b7eff35b209c869626443c054e635c799a3d9, obligations
e517e448ae42f472c3aded1033299db1d18fba82; all five lightning checkpoints
read (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c). AGENTS, SWARM,
HANDOFF, EXPANSION, continuity and state/log/protocol excerpts read.
Actual source PrimeError 63eb3d79d95ad815878e623b96f237240058c8e2,
PolarLandau 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9,
OneSidedCriterion 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3,
New/Main 198ed5bf26aa294898931e0649bc2b88f1389f65.
RUN109 source 1b32e55ac8d5f88b03edb8089dd6b9dd48186d90;
peer signed primitive 9ad4f3ffe8dcbbacac2a9aae487c8ce325d08f96
read in full relevant sections (global primitive, quartic grid,
fixed weighted block; NOT the same context). Recent B3 raw supplier
f96b2a4bbb7be976e7e619042965e1dbbf36bbd6 distinct. No duplication of
C1/C2 finite terminal replay f3d7dfbe9. Search "squared ramp" returned
no matches; no historical novelty claim.

1. Dynamic decisions / current evidence
Read actual baseline receipt a8b088f03046dd180861e4427697af3b38b1697a
(run 46167991747), terminal and graph exits 0, only standard axioms,
full_RH_replay=false, human_assembly_verified=false. The original
A/B/C suppliers remain. Also re-read six-root multi-place receipt
c26b8aac953aa2cfbf74f7e19b9d936f41ee8db9 (run 46170603848): compiler
and graph exit 0, accepted RHRun102System object hash
5c606796e067c8484c2bc7fa138cf790146108ba0376d6018c60eddd457dcdb6.
Propagate shared B3 supplier acceptance once. RUN105 six-caller join
source 8f9ecdbaf93b5806528f4825535a19aea085ee01 still needs BOTH
authenticated objects in one warm workspace. Registry
a9dd4165681333bd09eb9c038ccfc67e17773804 did not list that join by
RUN105/restricted-join terms. Local lean/lake/gh unavailable; do not
invent artifact transport or re-run a cold build. No further verified
edge retirement. Peer B3 raw weighted branch requires its own exact
native raw proof and is not a shortcut around missing objects.

Recompute resistance: E1 RUN109 gives a human cofinal positive-mass
criterion, but it takes the positive part BEFORE arithmetic averaging.
Peer global signed primitive permits averaging but needs history to 1
and has different weighted-block/eventual-grid context. Do not merge
its premises with our fixed d/cofinal windows. Explore local finite
smoothing: uniform log delay on g has nonzero multiplier in Re>0;
exponentially tilted delay on g yields a polynomial prime kernel
without logarithmic factors on each prime. This reduces arithmetic
producer to a fixed prefix count plus middle/tail weighted sums.
Choose the tilted local branch after checking sign and nonvanishing.
Reject unrestricted signed kernel (can cancel a pole), and reject
shrinking log-window parameter depending on U without a uniform
moment estimate. Preserve RUN109 and peer global primitive route.

2. Exact analytic transport (no RH assumption)
Fix eligible d,M and 1/2<beta<1. Write R(x)=primeError d M x and
E(v)=R(exp v). For general IsPolar E r with Re r(a)>=0 for real
a>beta, use its meromorphic witness Phi. Extend E by zero on v<0.
Let L=log 2 and
  F(v)=integral_0^L exp(-2u) E(v-u) du  (using the zero extension).
For x>=2,
  H(x)=F(log x)=x^(-2) integral_(x/2)^x t R(t) dt.
Measurability follows by Fubini; |F(v)|<=C exp(v)/3 for v>=0.
For Re s>2, absolute convergence and change v=w+u give
  Laplace(F)(s)=Phi(s) m(s),
  m(s)=integral_0^L exp(-(s+1)u) du
      =(1-exp(-(s+1)L))/(s+1) (s!=-1), m(-1)=L.
The kernel is entire, by integration on a compact interval; the
product meromorphic and (s-1)Phi(s)m(s) analytic on Re s>=1.
The punctured residue limit is r(rho)m(rho) for Re rho>0.
For Re rho>0, |exp(-(rho+1)L)|<1, so m(rho)!=0.
For real a>beta, m(a)>0. Hence IsPolar F (r*m) with the SAME
real sign and SAME nonvanishing pole set in Re>beta.

Consequently RUN109's conditional narrow-window lemma applies to F:
for one fixed delta in (0,1], for every eta>0 and every Y0, if some
Y>=max(2,Y0) satisfies
  integral_Y^(Y^(1+delta)) [H(x)]_+ x^(-beta) dx <= Y^eta,    (H-W)
then r(rho)=0 for Re rho>beta. This reuses RUN109's human proof,
not a new kernel check. The stronger eventual H(x)<=x^(beta-1)
would instead feed original IsPolar.landau directly. In either case
the original exists_entireL_quadTwist_ne_zero choice and signed residue
argument of entireL_ne_zero_of_primeError_le remain necessary.
All eligible d (fixed separately) and each beta approaching 1/2
are still required; no changing d with x or a mean-to-singleton inference.
The original native reflection and modulus change are unchanged.

(H-W) is implied by RUN109 original W after shrinking delta:
take 0<delta'<delta, Y'=2Y. For sufficiently large Y,
(Y')^(1+delta')<=Y^(1+delta). For x in the trimmed window and
0<=u<=L, t=x exp(-u) lies in the original window. Since
[H(x)]_+ <= integral_0^L exp(-2u)[R(x exp(-u))]_+ du,
Tonelli and x=t exp(u) bound the new weighted integral by
  integral_0^L exp(-(1+beta)u) du * Y^eta <= (Y')^eta.
Here the factor is <1 because beta>0 and L<1. Local smoothing
thus weakens the cofinal arithmetic premise after allowing smaller
fixed widths. No strict separation on the actual primeError claimed.

3. Exact finite prime lower bound (same fixed d,M)
Let lambda(n)=lambdaClass d M n>=0, phi=phi(M)>0. For x>=2, y>=x,
source primeError_eq_sum with a common integer cutoff >=y cancels
the constant exactly:
  R(t)-R(y)=log(y/t)/phi
    -sum_(n<=y) lambda(n)[(1/n-1/y)_+-(1/n-1/t)_+].
Average against t/x^2 on t in [x/2,x]. Put A=3/8 and
  B(x,y)=[A log(y/x)+3/16-(log 2)/8]/phi,
  J(x,y)=sum_(n<=y) lambda(n) j_n(x,y).
Then the EXACT identity is
  H(x)=A R(y)+B(x,y)-J(x,y).
The kernel is
  j_n=A(1/n-1/y)-x^(-2) integral_(x/2)^x t(1/n-1/t)_+ dt
  = 1/(2x)-3/(8y)                                  (n<=x/2),
    1/x-1/(8n)-n/(2x^2)-3/(8y)                     (x/2<n<=x),
    3/(8n)-3/(8y)                                  (x<n<=y),
    0                                              (n>y).
At n=x/2 and n=x adjacent formulas agree. Nonnegative because
each hinge difference is nonnegative for t<=y. In particular the
ENTIRE first range collapses to the weighted prime counting
function sum_(p<=x/2) lambda(p), times ONE coefficient. No sum of
individual log(x/p) factors, no unknown normalization constant,
and no global primitive history. The polynomial kernel came from
keeping the same signed integrand before averaging, not an imposed fit.

Write J_p for primes only. A single sufficient arithmetic target
for each fixed eligible d,M,beta and fixed delta>0 is:
for every eta>0 and Y0 there exists Y>=max(2,Y0) such that for
arbitrarily large y>=Y^(1+delta),
  integral_Y^(Y^(1+delta)) [B(x,y)-J_p(x,y)]_+ x^(-beta) dx
       <= Y^eta.                                            (Q)
Use the standard fixed-modulus PNT tail R(y)->0 (as retained in
peer signed primitive audit; no uniformity in d or moving Y).
For each FIXED window, since J>=J_p, [H(x)]_+ is at most
A |R(y)|+[B-J_p]_+. Integrate, then let y tend to infinity along
the anchor sequence. This proves (H-W), hence the conditional
zero-free conclusion. The single anchor is shared over the window,
and the limits are in this order. One cannot replace it by an
uncontrolled y depending on x.

Comparison in the other direction, up to slack: the omitted
prime powers cost uniformly O(x^-1/2 log^2(2x)). Indeed their
cumulative lambda weight is O(sqrt(t) log^2(2t)) by counting
p^a<=t, a>=2, lambda<=2 log p. Their difference-of-hinges sum
from t to y is the integral of this cumulative count times u^-2
from t to y, at most O(t^-1/2 log^2(2t)). Averaging on [x/2,x]
preserves the bound. Therefore the weighted integral of this
omission over any window starting at Y is at most
  O(integral_Y^infinity x^(-beta-1/2) log^2(2x) dx)=o(1),
since beta>1/2. If (H-W) is available at eta/2, the exact anchor
identity gives (Q) at eta for sufficiently large Y, with all
sufficiently distant y at that fixed Y (make A|R(y)| times the
fixed window's integral <=1). Thus the prime-only reduction does
not impose a new RH-strength prime-power hypothesis.
No proof of (Q), no claim of an unconditional prime estimate.
This is the new arithmetic target for the local cofinal branch,
not another claimed terminal deletion. It can be attacked directly
with prefix counts and the same exact weights.

4. Actual checks and limitations
Executed the identical certificate function below in the connector
JS isolate using BigInt exact rational arithmetic, results:
{"exact_kernel_cases":34775,"exact_prefix_cases":12870,"exact_aggregate_cases":1131,"negative_controls":3}.
The independent reference integrates the hinge polynomial over its
actual support; the proposed formula and aggregated prefix are
checked on rational endpoints, boundary cases, weights and y>=x.
Negative controls omit the prefix, omit the subtracted hinge, or
incorrectly extend the constant prefix into the middle interval.
The tests verify finite identities only, not (Q), native Lean,
asymptotic prime estimates, or general O(N) proof search. No
rh_scan/prune/reduce/auto/frontier native execution or new CI
receipt this run. Preserve baseline graphs, all A/B/C obligations
and previous routes. The original native endpoint remains accepted;
the independent human reconstruction remains incomplete.

RESUME HERE: prime/Landau lane, attempt (Q) using the exact three
piece kernel and fixed-d prime-class count, first bounding the
middle contribution jointly with the collapsed prefix (do not
separately demand an RH-strength estimate for each). If using the
native replacement route, integration/kernel retains the previous
RUN105 exact six-caller warm-workspace handoff; no duplicate cold
build or terminal edge retirement. HANDOFF prime / audit / integration.
*/

function certificate(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n};
  const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>Q(-a[0],a[1]), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]), sq=a=>mul(a,a), cmp=(a,b)=>{const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0}, eq=(a,b)=>cmp(a,b)===0;
  const Z=Q(0), O=Q(1), A=Q(3,8), half=Q(1,2);
  const assert=(b,msg)=>{if(!b)throw Error(msg)};
  const max=(a,b)=>cmp(a,b)>=0?a:b;
  const inv=a=>div(O,a);
  function integratedHinge(x,n){const l=max(mul(x,half),n);if(cmp(l,x)>=0)return Z;return div(sub(div(sub(sq(x),sq(l)),mul(Q(2),n)),sub(x,l)),sq(x))}
  function directJ(x,y,n){const anchor=cmp(n,y)<=0?sub(inv(n),inv(y)):Z;return sub(mul(A,anchor),integratedHinge(x,n))}
  function pieceJ(x,y,n){
    if(cmp(n,y)>0)return Z;
    const tail=div(A,y);
    if(cmp(n,mul(half,x))<=0)return sub(div(half,x),tail);
    if(cmp(n,x)<=0)return sub(sub(sub(inv(x),div(Q(1,8),n)),div(n,mul(Q(2),sq(x)))),tail);
    return sub(div(A,n),tail)
  }
  let cases=0,agg=0,prefix=0;
  for(let i=4;i<=90;i++){const x=Q(i,2);for(let j=Math.ceil(i/2);j<=Math.ceil(i/2)+12;j++){const y=Q(j);let all=Z,upper=Z,low=Z;for(let n=1;n<=j+1;n++){const N=Q(n),a=directJ(x,y,N),b=pieceJ(x,y,N);assert(eq(a,b),"piecewise mismatch");assert(cmp(a,Z)>=0&&cmp(a,div(A,N))<=0,"positivity or upper bound");const w=Q((n*7+j)%11,3);all=add(all,mul(w,a));if(cmp(N,mul(half,x))<=0){assert(eq(b,sub(div(half,x),div(A,y))),"prefix collapse");low=add(low,w);prefix++}else upper=add(upper,mul(w,b));cases++}assert(eq(all,add(upper,mul(low,sub(div(half,x),div(A,y))))),"aggregate mismatch");agg++}}
  const x=Q(4),y=Q(8),n=Q(1);
  assert(cmp(pieceJ(x,y,n),Z)>0,"omitted-prefix negative control");
  assert(!eq(pieceJ(x,y,n),mul(A,sub(inv(n),inv(y)))),"omitted hinge negative control");
  assert(!eq(pieceJ(x,y,Q(3)),sub(div(half,x),div(A,y))),"invalid prefix extension control");
  return {exact_kernel_cases:cases,exact_prefix_cases:prefix,exact_aggregate_cases:agg,negative_controls:3};
}
console.log(JSON.stringify(certificate()));
