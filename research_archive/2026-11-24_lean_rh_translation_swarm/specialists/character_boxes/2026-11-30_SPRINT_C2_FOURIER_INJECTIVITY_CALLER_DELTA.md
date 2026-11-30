# C2 — quotient-mean Fourier injectivity at Frobenius's actual dimension caller
30 November 2026, 05:40 GMT cycle. Scoped human derivation; no new native replay or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 05:12 assigns ThetaDimension.lean 153–181. Read pinned sprint directive, current mission, five lightning checkpoints, latest spine (8650146a7cd7efab8c148d82266a5b4717e2b3f9), ledger (057b5c3eec159f1e71eda489c6591f15dd5e8269), prior orbit delta 3441b0a2a0a5b6eb4eaeda9e90a08ee7648d0b56. Keep the same positive full-rank lattice, not a new theta model.

## Manuscript-ready substitution: injectivity of 'up'
Let V be the finite-dimensional complex ambient space, L the full real lattice, (B,chi) the original Appell–Humbert datum: B real-linear first, complex-linear second, Re B symmetric, chi unit on L with original semicharacter law. E(u,v)=Im(B(u,v)-B(v,u))/(2pi), E(u,iu)>0 for u!=0, A=L^# the E-dual, H=thetaSpace(B,chi). Let U_a f(z)=exp(-B(a,z)-B(a,a)/2) f(z+a), so U_u U_a=exp(pi i E(u,a)) U_(u+a) and U_u U_a=e(E(u,a)) U_a U_u, e(r)=exp(2pi i r). Define the source's symmetric complex-bilinear T(u,v)=(i B(iu,v)-B(u,v))/2. Indeed B splits into symmetric complex-bilinear -T and Hermitian C=B+T by Re symmetry. In particular Im T(b,b)=-Im B(b,b), and C(b,b)=pi E(b,ib)>0 for b!=0.

For any finite independent family s=(s_i) of H and arbitrary t=(t_i) of H (same indices), set
 P_(s,t)(b,u)=exp(T(b,b)/2) sum_i conj(U_u s_i(0)) U_u t_i(b),
 m_(s,t)(b)=mean_(u in V/L) P_(s,t)(b,u).
Both shift factors acquire the same unit scalar under u -> u+l for l in L, hence P descends continuously to V/L for fixed b. The probability Haar integral is entire in b: the integrand is jointly continuous on compact quotient times each compact b-neighbourhood and holomorphic in b, so Cauchy's integral formula on coordinate discs (or Morera on complex lines followed by separate holomorphy) permits integrating the Cauchy formula. No uniform bound over all b is asserted. This pays source lines 159–167 with standard compact parameter holomorphic integration.

Exact shift identity (write b for the second parameter):
 U_(u+a) f(b) = exp(-B(a,b)-B(a,a)/2 + pi i E(u,a)) U_u f(b+a).
Using a=b for the two factors at parameters 0 and -b, the phases cancel in P_(t,s)(-b,u+b); the remaining exponential equals conj(exp(T(b,b)/2)) by Im T(b,b)=-Im B(b,b). Haar translation invariance gives
 m_(t,s)(-b)=conj(m_(s,t)(b)).
Consequently the entire function exp[-m_(s,t)(-b) m_(t,s)(b)]=exp[-|m_(t,s)(b)|^2] has modulus <=1. Liouville on complex lines makes it constant. If m_(s,t)(0)=0, that constant is 1, hence m_(t,s)(b)=0 for every b, and also m_(s,t)(b)=0 by the adjoint identity. Do NOT claim that m itself is bounded without this exponential trick. This pays 168–173.

Choose one representative a_q in A for each q in A/L; define psi:H^n -> C^(A/L) by psi(t)(q)=m_(U_(a_q)s,t)(0), with U acting componentwise. This is complex-linear in t. Suppose psi(t)=0. Every a in A differs from a_q by l in L, so U_a s is the same family up to a common unit scalar, by U_(a_q+l)=exp(-pi i E(a_q,l)) chi(l) U_(a_q) on H. Thus m_(U_a s,t)(0)=0 for all a, and by the preceding result m_(t,U_a s)(c)=0 for all a,c. Now use the exact commutator (not a norm estimate):
 P_(t,U_a s)(c,u)=D(a,c) e(E(u,a)) P_(t,s)(c+a,u),
 D(a,c)=exp([T(c,c)-T(c+a,c+a)]/2 -B(a,c)-B(a,a)/2) !=0.
Set c=b-a. Divide by this nonzero constant to get the decisive identity
   mean_(V/L) e(E(u,a)) P_(t,s)(b,u)=0  for ALL a in A and b in V.
The original E-dual characters separate points of V/L (nondegenerate real E, L full and double dual equals L), contain constants and are conjugation-closed. Stone–Weierstrass gives density of their complex span in C(V/L); approximate the conjugate of P uniformly and integrate to conclude mean |P|^2=0. Haar has full support, so P_(t,s)(b,u)=0 everywhere. Equivalently use the exact original IsDualFamily.eq_zero_of_coeff; no absolute summability of Fourier coefficients is needed.

For arbitrary x,y choose b=x-y and u=y. The theta-shift exponential factors and exp(T(b,b)/2) are common nonzero scalars independent of i, giving sum_i conj(t_i(y)) s_i(x)=0 for all x,y. Independence of s forces every t_i(y)=0, every y, hence psi injective. This establishes 'up' as stated, without assuming H finite-dimensional, Schur, orbit span, or Frobenius. Once A/L is known finite, even a single nonzero s proves finite-dimensionality of H; with s a basis this gives (dim H)^2 <= [A:L]. Do not infer the reverse inequality yet.

## Nonzero s: exact same Poincare kernel, not another witness
For the same C=B+T, the Riemann form is E, chi unchanged; define K(x,y)=sum_(l in L) exp(C(x,y-x+l)-C(l,y)-C(l,l)/2)/chi(l). On compact x,y sets the summands are bounded by exp(-c||l||^2+M||l||+M) for some c>0,M finite, since C positive and chi unit. A full lattice has polynomial point count, so this is summable and locally uniform. Hence K continuous, entire in y. Reindex l'=l+m for y+m, m in L; semicharacter and integral E(m,l') cancel exp(2pi i E(m,l')), leaving chi(m) exp(C(m,y)+C(m,m)/2). Thus K(x,.) belongs to thetaSpace(C,chi). On the diagonal,
 K(x,x)=sum_l e(E(x,l)) exp(-C(l,l)/2)/chi(l).
Only l=0 has trivial character, by nondegenerate E. Termwise Haar mean is chi(0)^(-1)=1, so some w satisfies K(w,w)!=0. Multiplying K(w,y) by exp(-T(y,y)/2) transports from C to B, without changing nonzero status or character. This is the positive fixed-form case of poincareSeries_spec; the more general analytic varying-parameter theorem at 105–123 is not required in this human route. The remaining analytic inputs are classical Cauchy/Morera, Liouville, compact Haar, Stone–Weierstrass and Gaussian lattice summability, with scopes above. No additional unproved theta identity used here.

## Adaptive URT navigation
Start from psi kernel with original independent family. Candidate direct pointwise evaluation cannot invert an averaged value; reject. Candidate Fourier reconstruction via absolutely summable coefficients would add a regularity estimate; backtrack to uniqueness by density. Candidate use Schur or finite dimension here circular. Exact shift commutator pays every Fourier coefficient using the same m=0 state propagated from quotient representatives; recompute resistance, merge all a differing by a lattice element only with same family and scalar; then bounded entire exponential transports the zero to all b, leaving only classical uniqueness and independent-family evaluation. For nonzero theta, fixed positive C avoids the stronger variable-T analyticity branch; keep original theorem in archive. No theorem deletion, no generic O(N) proof-discovery claim, no new proof framework.

## Evidence and reproducible local algebra regression
Direct compact source: ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e lines 19–20, 42–68, 105–139, 148–197; LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa lines 60–93, 141–146, 155–206; FundamentalDomain.lean edbeb426f91aff1da8493091c26709ee1a3ded93 lines 19–90; PeriodicMean.lean 43a8fd17229284717d2df1f5aae1678023d879b7 lines 25–50; ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028 209–219 actual later caller. All under grh-compact/src/Lib (Shimura/ComplexTheta, Shimura/Uniformisation, General/Analysis, Adelic/QuotientMeasure, Shimura/GoodReduction respectively). No old pin transferred.

Exact Gaussian integer exponent regression executed in JS tool (no floating-point exponentiation). S symmetric complex-bilinear, H Hermitian positive, B=S+H and T=-S. Enumerate u,a,c in {-1,0,1}^4 identified with C^2. Check doubled exponent ratio, commutator frequency and adjoint identity; 531441/531441 triples each passed. Reversed frequency exponent rejected on 479520 triples, zero antisymmetric phase on 51921. This is exponent equality testing, NOT proof that distinct exponents always have distinct exponentials, nor a native or analytic verification. Initial test script had wrong sign on B(u,u) in the ratio calculation; fixed directly from U definition, then reran all checks. Reproduce with Node or JS:
```js
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[0],-a[1]], sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], conj=a=>[a[0],-a[1]], twice=a=>add(a,a), eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const va=(a,b)=>a.map((x,i)=>add(x,b[i])), vn=a=>a.map(neg);
const form=(M,u,v)=>u.reduce((z,x,i)=>v.reduce((w,y,j)=>add(w,mul(mul(x,M[i][j]),y)),z),[0,0]);
let count=0, wrong=0, zeros=0;
const S=[[[2,3],[-1,2]],[[-1,2],[1,-2]]], H=[[[4,0],[1,2]],[[1,-2],[3,0]]];
const B=(u,v)=>add(form(S,u,v),form(H,u.map(conj),v)),T=(u,v)=>neg(form(S,u,v));
let vs=[];for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let c=-1;c<=1;c++)for(let d=-1;d<=1;d++)vs.push([[a,b],[c,d]]);
const ratio=(u,a,c)=>sub(add(sub(twice(B(u,va(c,a))),twice(B(va(u,a),c))),B(u,u)),B(va(u,a),va(u,a)));
const dif=(u,a)=>sub(B(u,a),B(a,u));
for(const u of vs)for(const a of vs)for(const c of vs){
 const rhs=add(sub(neg(twice(B(a,c))),B(a,a)),dif(u,a));
 if(!eq(ratio(u,a,c),rhs))throw Error("shift ratio");
 const actual=add(dif(u,a),ratio(u,a,c));
 const expected=add(sub(neg(twice(B(a,c))),B(a,a)),twice(dif(u,a)));
 if(!eq(actual,expected))throw Error("frequency");
 const lhs=add(T(a,a),add(conj(ratio(u,a,[[0,0],[0,0]])),ratio(u,a,vn(a))));
 if(!eq(lhs,conj(T(a,a))))throw Error("adjoint");
 if(!eq(actual,sub(sub(neg(twice(B(a,c))),B(a,a)),twice(dif(u,a)))))wrong++;
 if(eq(dif(u,a),[0,0]))zeros++;
 count++;
}
if(count!==531441||wrong!==479520||zeros!==51921)throw Error("counts");
console.log({count,wrong,zeros});
```

Direct Jobs API this run: RUN109 46167991747 and RUN132 46292558378, each pick/run/record completed/success, six total. Existing receipts only. Native Lean unavailable in this run; no rh_scan/prune/auto/frontier execution, no new dependency retirement, no new CI request. To reproduce named source check in authenticated environment: import Lib.Shimura.ComplexTheta.ThetaDimension; #check IsAppellHumbert.poincareSeries_spec; #check IsAppellHumbert.finrank_sq_eq_relIndex; #print axioms IsAppellHumbert.finrank_sq_eq_relIndex. Prepared, not executed. No claim of a shorter native body. A1–C3 remain OPEN and independent human RH remains OPEN.

RESUME HERE: ThetaDimension.lean 183–197, derive finite A/L and the distinct conjugation-character independence of U_(a_q), using this same nonzero K(w,.) and up; then compare dimensions for actual endomorphism span without assuming Schur. HANDOFF editor/manager: use the quotient mean, bounded exponential and exact Fourier coefficient transport as a scoped replacement/explanation of the Frobenius supplier at C2. Retain all deep arithmetic coefficient and frame hypotheses; no alternate manuscript.
