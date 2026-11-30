# RUN146 — arbitrary-depth Casimir energy, exact general bound and subtraction gate
30 November 2026; manager 04:13 GMT assignment. Source-matched human proof, independently checkable exact negative control. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No new native replay, positive-net source patch, or RH closure.

## Actual live target
Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board c4d53920367e2473425169112ae2f152156b1298, live ledger 3118befcccad9340d8e39519bd4fa4e9803fba6f, latest spine bd4e2cede1f7a3ca45c49f50fc61a72533aa56a3, HUMAN_PROOF_COMPACT, SWARM_PROTOCOL, AGENTS and handoff. Read pinned sprint 6369213f644dce0fd862090490e048b4723ba17e, lightning 915f23bed902066111065dbdf0c5c3342d15fb52, allocation 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20 and five linked URT checkpoints. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/DiscreteSeries/Rigidity/CasimirGrowth.lean blob 46e437f11a82ea966051cc0edec3d6eaa2f9496b, target HCParam.IsKHighest.norm_apply_le_of_mem_filtration 68–83, complete body 71–83 = 13 nonblank lines (include last congruence).
- HighestVectors.lean 05e2716ad17f0ae4dc6043a359ff16f22687e7cb, 36–39 word-weight displacement, 58–70 finite filtration; CasimirBound.lean f47bbb602c8e77086cbc4506f6580739716dd2b7, signed adjoint, inner_casimir, abs_twoRho_le, filtration membership. RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea, casimirValue and GlModule.casimir definitions.
- Actual callers from authenticated RUN132 projection specialists/kernel_extractor/compact/class_mean_casimir.json blob 658384259946806e941bd0dd4e9a189ce16fd2d2: target mask 63, 3/3 nonself VALUE consumers, each mask 63, terminal bit 32. Raw graph hash a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff. AnalyticVectors.lean c77b2d775e1a82a2469866d779c9438fa46198d4, 23–35 generated coeffMap_eq_zero.f._unary uses both membership p and growth q; New/RealPlace/BesselCut.lean c9e66fa71ab3aff125e672b9fc93caac9f03fa5d, 48–54 IsBesselFunction.hasSchurBound_of_convolve_eq uses both outputs at arbitrary word length; FlenstedJensen/TailBounds.lean 3c13565c8bfecf91497747b0fe7cd7e39e50369c, 36–37 norm_dsCoeff_sub_le uses norm at s=0. This is a direct projection read, not a new full graph audit. Do not reopen local s=0 cut (RUN150 / integration RUN145).

## Manuscript-ready shared supplier, all original hypotheses
Let N=card n, t=L+s, M_s=filtration epsilon x s. Retain the original inner-product space (no completeness assumed), gl_n-module rho, signed adjoint plus full Casimir lower bound h, K-highest x of weight nu, HasGap A, |nu_a|<=L, y in M_s, and any complex matrix X with Euclidean operator norm. We prove the original membership AND original growth bound, in fact a smaller growth coefficient, conditional on the existing finite-filtration and compact spectral supplier.
Write E_ab=rho(e_ab). Membership rho(X)y in M_(s+1) follows from apply_eq_sum and E_mem_filtration_succ by linearity. On M_s, use the SAME compact spectral inequality casimirK_bound_of_highest, with J=(1), alpha=-1, beta=-N*t*(t+N), U=M_s. Its finite dimensionality and K-stability are the original finite_filtration and E_mem_filtration. The invariant form is D=1. Every tested word w has length <=s, hence mu=wordWeight(nu,w) has |mu_a|<=t, so casimirKValue(mu)=sum_a mu_a(mu_a+twoRho_c(a))<=N*t*(t+N), since |twoRho_c(a)|<=N. Thus K=Re<y,Omega_K y><=N*t*(t+N)||y||^2. This does NOT assume arbitrary y is K-highest or that all its weights are bounded by t.
Put S_+=sum_(epsilon_a=epsilon_b)||E_ba y||^2, S_-=sum_(epsilon_a!=epsilon_b)||E_ba y||^2. The signed inner_casimir identity gives K=S_+, F=Re<y,Omega y>=S_+-S_- and S=S_++S_-=2K-F. The original full bound F>=casimirValue(l)||y||^2 and casimirValue(l)=sum_a(l_a^2-twoRho_all(a)^2)/4>=-N^3/4 give
    S <= [2N*t*(t+N)+N^3/4]||y||^2.
Now triangle inequality followed by scalar Cauchy–Schwarz in the ordered pair (a,b) gives
    ||rho(X)y||^2 <= (sum_ab |X_ab|^2) S <= N||X||_op^2 S.
The last inequality is the column identity sum_ab|X_ab|^2=sum_b||Xe_b||_2^2<=N||X||_op^2, with each coordinate vector unit; empty index set gives rho(X)=0. The transpose of the E indices in S is immaterial by the bijection (a,b)->(b,a). Since
    2t(t+N)+N^2/4 <= (2t+N)^2,
    N(2t+N) <= (N+1)^2(t+1) <= (N+1)^4(t+1),
we obtain the stronger norm coefficient N(2t+N), and hence the EXACT ORIGINAL output (N+1)^4*(L+1+s)*||X||*||y||. No division by ||y|| or ||X||; zero cases included. Retain original output and constant at both recursive callers so no downstream hypotheses, Bessel powers or analytic recursion parameters change. The general compact spectral supplier 40–62 remains required and is not proved independently here.

## Exact obstruction to a depth-free substitution
A concrete infinite-dimensional algebraic complex inner-product gl_2-module satisfies the actual general theorem premises. Let epsilon=(+1,-1), l=(1,-1) (HasGap 1: injective, parity correct, gap 2), orthogonal basis e_j for j>=0, squared norms w_j=j!*(j+1)!, finite-support vectors. Define
    E11 e_j=(j+1)e_j; E22 e_j=-(j+1)e_j;
    E12 e_j=e_(j+1); E21 e_j=-j(j+1)e_(j-1), E21 e_0=0.
The matrix-unit bracket relations follow from the diagonal shifts and [E12,E21]e_j=2(j+1)e_j. The signed adjoints follow from w_(j+1)=(j+1)(j+2)w_j. The full Casimir acts as 2(j+1)^2-j(j+1)-(j+1)(j+2)=0, exactly casimirValue(l)=0. x=e_0 is K-highest of weight (1,-1), L=1, and e_j in M_j by induction. For X=e11 (operator norm 1), the action on normalized e_162 has norm 163, whereas replacing the arbitrary-depth bound by the original s=0 constant would give 3^4*2=162. This is a counterexample under the general theorem's actual HasGap assumptions, not a claim about any particular large-gap Bessel representation. It blocks the context-free depth-free replacement; it does not refute RUN150's generator-only local argument.

## Adaptive API gate
Route 1: local highest generator identity, then propagate through both arbitrary-depth callers. Counterexample above blocks replacing s by zero. Keep general theorem. Route 2: retain compact spectral inequality and combine K,F into one signed energy; both recursive callers share this same result, so no new supplier per caller. Route 3: try Cauchy–Schwarz instead of original entrywise max and squared sum. Pinned Mathlib source inspected:
- Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean f2bb38c019417c60952bdec15f29be02e9d21af9, 138–174, sum_sq_le_sum_mul_sum_of_sq_le_mul and sum_mul_sq_le_sq_mul_sq.
- Mathlib/Analysis/CStarAlgebra/Matrix.lean 93a673fe15b49c79b1d65c6762fb66f1cd703e0a, l2_opNorm_mulVec 220–226, not an already combined sum-of-columns inequality.
- Mathlib/Analysis/Matrix/Normed.lean 8c650b1f1df281498fe6697e24127ed0d0b74312, frobenius_norm_def 561–563, separate Frobenius norm scope; Mathlib/Analysis/InnerProductSpace/PiL2.lean faca794e57c6dbf186f94af4036b58d449d0d0d9, squared inner-product basis sums 494–521.
First unmatched native interface for this alternative: squared norm of rho(X)y <= (card n : R)*||X||_L2op^2*sum_ab||rho.E b a y||^2. The inspected API yields its two separate ingredients, not a direct shorter literal body without coordinate/scope transport. The original 13 lines already handle membership, compact spectral control, signed sums and polynomial comparison. No tested positive-net literal replacement (including imports) has been obtained. Recomputed resistance favors keeping the original body rather than adding a Frobenius transport helper; human argument above supplies a cleaner shared estimate, not a native subtraction. No claim of exhaustive Mathlib search or minimality. NO CANDIDATE for native intake; do not dispatch.

## Actual checks
20/20 exact pinned line anchors checked in the five source files above (Growth 68,71,72,75,76,78,80,83; Analytic 23,25,31; Bessel 48,51,52,53; Tail 36,37; Highest 36,38,58); 13 nonblank body lines. Native historical jobs freshly fetched: RUN109 46167991747 ids 141049757839,141049807770,141054376890; RUN132 46292558378 ids 141439225567,141439291679,141446926342, all six completed/success. No fresh Lean replay. Exact BigInt sandbox regression below executed: 33153 scalar pairs (two inequalities each), 4112 matrix-unit bracket equalities, 257 Casimir identities, 1027 nonzero signed-adjoint equalities, negative control 163>162. Finite tests supplement the algebraic proof; no inference of native acceptance or O(N) proof search.

```js
const assert=(b,m)=>{if(!b)throw Error(m)};
let scalar=0;
for(let n=0n;n<=128n;n++)for(let t=0n;t<=256n;t++){
 const A=8n*n*n*t*(t+n)+n**4n;
 assert(A<=4n*n*n*(2n*t+n)**2n,"energy");
 assert(n*(2n*t+n)<=(n+1n)**2n*(t+1n),"constant");scalar++;
}
const E=(a,b,j)=>a===b?[j,(a===0?1n:-1n)*(j+1n)]:a===0?[j+1n,1n]:[j-1n,-j*(j+1n)];
const compose=(a,b,c,d,j)=>{let [k,r]=E(c,d,j);if(r===0n)return [0n,0n];let [l,s]=E(a,b,k);return [l,r*s]};
const add=(m,[j,c],sgn)=>{if(c!==0n)m.set(j,(m.get(j)||0n)+sgn*c)};
let brackets=0,casimir=0,adjoint=0,w=[1n];
for(let j=0n;j<258n;j++)w.push(w[w.length-1]*(j+1n)*(j+2n));
for(let j=0n;j<=256n;j++){
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)for(let d=0;d<2;d++){
  let m=new Map();add(m,compose(a,b,c,d,j),1n);add(m,compose(c,d,a,b,j),-1n);
  if(b===c)add(m,E(a,d,j),-1n);if(a===d)add(m,E(c,b,j),1n);
  assert([...m.values()].every(x=>x===0n),"bracket");brackets++;
 }
 let m=new Map();
 for(let a=0;a<2;a++)for(let b=0;b<2;b++){
  add(m,compose(a,b,b,a,j),1n);let [k,r]=E(a,b,j);
  if(r!==0n){let [l,s]=E(b,a,k);assert(l===j&&r*w[Number(k)]===(a===b?1n:-1n)*s*w[Number(j)],"adjoint");adjoint++;}
 }
 assert([...m.values()].every(x=>x===0n),"Casimir");casimir++;
}
assert(163n>3n**4n*2n,"negative control");
console.log({scalar,brackets,casimir,adjoint});
```

RESUME HERE: manager/integration intake the NO CANDIDATE decision, retain all three callers and general growth theorem; on the next board select a distinct root-live supplier, not class mean, projector, isolation or general Casimir scalar algebra unless a concrete shorter literal body is available. If editor needs a shared human estimate, substitute the signed energy and Cauchy–Schwarz paragraph at the existing general-growth seam, not a competing manuscript. Keep spectral supplier, same filtration, all accepted native receipts and original constant. A1–C3 OPEN, D/E conditional, original Main replay and independent human assembly OPEN; no source retirement or schedule change. HANDOFF manager/integration/editor/audit.
