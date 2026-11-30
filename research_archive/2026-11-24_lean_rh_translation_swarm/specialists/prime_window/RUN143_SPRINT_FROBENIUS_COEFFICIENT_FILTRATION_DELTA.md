# RUN143 — A1 coefficient filtration at the actual Hecke projector
30 November 2026. Source-matched human derivation, conditional on the original twisting data, not a new Lean overlay or independent RH theorem. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Exact interface
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. New/TwistedHecke/FrobeniusFactors.lean blob c6cb25c36279a298cf4de03a6b788786354e00f3, 58–83, 88–96, 102–131, 133–138; TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 (structure, excessWeight, deepIndicator, frobenius_pow_congr); RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7 (adic and Gauss filtrations); actual caller ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, 167–178. Retain N>0, original commutative rings W local and O, TwistingData with p prime, P=p^o₀≥5, q=P^N, w²=p, and consecutive Frobenius congruence modulo p. Keep adjacent indices a'=a+1, r=a', ℓ≤N, n and k natural, Nnk(ℓ+2)≤P^ℓ, original h and ψ. No valuation domain or cancellation by w, no characteristic-zero assumption for this lemma. In caller, h is in the Levi, and the original stricter size condition suffices.

Write I(b)=(1_(b=a')−1_(b=a))/P^ℓ. Let ν_j be the matrix-variable exponent block at j. Assume row and column I-weights of ν_j agree for every j≠i, and put L=weight(I(row),ν_i), E=weight(excessWeight(i+ℓ,a,a'), exponentOf β). Original strict hypothesis is |E−L|>2c+1 for c≥0 natural. We prove w^c divides [X^ν]frobOperator(r,ℓ,n,ψ)_(βγ).

## 1. The signed cyclic weight (102–119)
Choose ε∈{−1,+1} with ε(E−L)=|E−L|, and define
    A_m(b) = I(b) ε P^m/(2q),  u=1/(2P^ℓ),
    α_(s,d)(b)=A_(d+[s−d−i]_N)(b),
    ω_(j,b,t) = A_N(b) if j=i, otherwise A_[j−i]_N(b)−A_[j−i]_N(t).
Here [ ]_N is the representative in [0,N). For m≤N, |A_m(b)|≤u, and Σ_b A_m(b)=0 for EVERY m. Thus α at d=0 has absolute value≤u and every α has zero sum, even if its index exceeds N. Also |ω|≤2u=1/P^ℓ.

With j=s−d and v=[j−i]_N, the difference α_(s,d+1)(b)−α_(s,d)(t) is P^d ω_(j,b,t) when v>0. When v=0, it is P^d(A_N(b)−A_0(t)). Since d≤ℓ≤N, |P^d A_0(t)|≤u. Consequently, in both cases,
    α_(s,d+1)(b)−α_(s,d)(t)−u ≤ P^d ω_(j,b,t) ≤ 1. (1)
The endpoint weight is EXACTLY
    sign(s) α_(s,ℓ+deepIndicator(r,b,s))(b)
       = ε/2 · excessWeight(i+ℓ,a,a')(b,s), (2)
where sign(s)=+1 on even letters and −1 on odd letters. Indeed the positive root variable (a' even, a odd) is deep and its cyclic exponent is ℓ+1+[s−i−ℓ−1]_N; the negative root variable is shallow and has exponent ℓ+[s−i−ℓ]_N. Divide by P^ℓ in I; when s=i+ℓ the positive exponent wraps to N and the negative to 0. Other coordinates vanish. No parity replacement or wrap suppression.

## 2. Entry grade from the original Frobenius congruence (88–96,118–129)
Use the Gauss filtration G_t={f: every coefficient f_μ is divisible by w^max(ceil(t−ω·μ),0)}. This is decreasing and multiplicative by coefficient convolution, additivity of weights and ceil(s+t)≤ceil(s)+ceil(t). The homogeneous polynomial ψ(s,d)_(bt) has degree P^d in the variables of block j. Modulo p it equals X_(j,b,t)^P^d: iterate the prescribed map congruence ι_(s)(x)=ι_j(x)^P^d mod p, use Frobenius as a ring homomorphism in O/(p), and cancel the two inverse conjugations in that quotient. In particular the difference from this pure monomial has every coefficient divisible by p=w², and is homogeneous of the same degree. This is p_dvd_cj_frobenius_sub, not a congruence merely modulo the maximal ideal of W.

For the pure monomial the grade is P^dω_(j,b,t), hence at least the target in (1). For every monomial of the error, ω·μ≥−P^d/P^ℓ≥−1; the factor w² therefore gives grade ≥1. By (1) the whole error meets the same target. Addition gives
    ψ(s,d)_(bt) ∈ G_(α_(s,d+1)(b)−α_(s,d)(t)−u).
This avoids estimating binomial coefficients separately, and works over the original ring even with zero divisors.

## 3. Propagate the grade through the SAME operator (58–83)
For the entry of M_m=ψ(s,m−1)…ψ(s,0), expand over intermediate matrix indices. Grades telescope to α_(s,m)(b)−α_(s,0)(t)−mu ≥ α_(s,m)(b)−(m+1)u. The m=0 identity matrix also satisfies this estimate. For the transposed adjugate, its entry is a signed sum of products over all rows except b. Each product has grade at least −α_(s,m)(b)−(k−1)(m+1)u by the zero-sum identity. With m=ℓ+deepIndicator(r,b,s)≤ℓ+1, either parity therefore has grade at least x(b,s)−k(ℓ+2)u, where x is the left side of (2). Expanding the degree-n symmetric powers in every letter and taking the Kronecker product adds these grades, giving grade ≥ εE/2−Nnk(ℓ+2)u for row β. This explicitly uses the native row convention of symPowMatrix (output exponent β), not column γ.

## 4. One scalar deficit proves the requested divisibility
By the balance hypotheses for j≠i, their entire contribution to ω·ν cancels. The marked block contributes A_N = εI/2, so ω·ν=εL/2. The Gauss condition on the coefficient consequently gives
    grade ≥ ε(E−L)/2 − Nnk(ℓ+2)/(2P^ℓ)
          ≥ (|E−L|−1)/2 > c. (3)
Thus ceil(grade)>c and w^c divides the coefficient (indeed w^(c+1) divides under these precise hypotheses). The actual caller requires only w^c. Do not weaken the strict test without changing the proof: equality at |E−L|=2c+1 only guarantees grade≥c. No division by p or w is used anywhere. All zero products and finite coefficient sums at ElementaryDivisors 174–178 remain valid by ideal closure. The degree guard at 133–138 is separate: using the unweighted degree of each ψ factor P^d, each product of at most ℓ+1 factors has degree≤(ℓ+1)P^ℓ, each adjugate cofactor has at most k−1 such factors, and a degree-n symmetric power across N letters gives the existing upper bound Nnk(ℓ+2)P^ℓ on each ν_j degree. This does not change the actual mean degree D.

## Reproducible exact finite indexing check (executed in JavaScript, not Lean)
The following uses integer numerators with common denominator 2P^(ℓ+N); no floating arithmetic. It tests the two identities and guards, not the universal ring-theoretic argument.
```js
let checks={endpoint:0,entry:0,weight:0,strict:0};
const abs=x=>x<0n?-x:x;
const assert=b=>{if(!b)throw Error("assertion")};
for(const P of [5n,7n,9n])for(const N of [2,4,6,8])
for(let l=1;l<=N;l++)for(let i=0;i<N;i++)
for(let r=1;r<4;r++)for(const sign of [-1n,1n]){
 let D=2n*P**BigInt(l+N),mod=x=>(x%N+N)%N,
 v=b=>BigInt((b===r?1:0)-(b===r-1?1:0)),
 A=(m,b)=>sign*v(b)*P**BigInt(m),
 alpha=(s,d,b)=>A(d+mod(s-d-i),b),
 omega=(j,b,c)=>j===i?A(N,b):A(mod(j-i),b)-A(mod(j-i),c),
 u=P**BigInt(N);
 for(let s=0;s<N;s++)for(let b=0;b<4;b++){
  let even=s%2===0,eps=even===(b>=r)?1:0,t=mod(s-i-l),
  root=even?r:r-1,opp=even?r-1:r,
  expected=sign*P**BigInt(l)*((b===root?P**BigInt(t||N):0n)-(b===opp?P**BigInt(t):0n));
  assert((even?1n:-1n)*alpha(s,l+eps,b)===expected);checks.endpoint++;
  for(let d=0;d<=l;d++)for(let c=0;c<4;c++){
   let w=omega(mod(s-d),b,c),z=P**BigInt(d)*w,
   target=alpha(s,d+1,b)-alpha(s,d,c)-u;
   assert(target<=z&&abs(z)<=D);checks.entry++;
   assert(abs(w)*P**BigInt(l)<=D);checks.weight++;
  }
 }
}
for(let c=0n;c<20n;c++)for(let a=0n;a<100n;a++)
 if(a>2n*c+1n){assert(a-1n>2n*c);checks.strict++;}
text(checks)
```
Actual output endpoint=57600, entry=1161216, weight=1161216, strict=1580; no assertion failures. Finite guards do not replace the proof; they cover k=4, even N, alternating parity, both signs, representative wrap and ℓ=N.

## Adaptive selection and receipt
Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board c4ac829cb6876cac00f8050dbcb5b416dfe1bb26 (03:12), spine b48b22813f7958483ac63892f465317f69c732d7, ledger 73eddf4a7e417b62954f99c1ce8d6ac05157d749, RUN142 cb53dbc6114481bbda6c0c14f3cb777e957da3e5 and five mandated checkpoints. Manager assignment is coefficient filtration, not native mean compression. Initially considered direct polynomial coefficient expansion; reject because congruence plus homogeneity gives the same bound uniformly. After proving the wrap guard (1), reuse the same signed weights for (2) and the marked cancellation, so no separate coefficient-by-coefficient proof. After establishing entry grade, propagate by telescoping intermediate indices and zero-sum cofactor rather than new valuation estimates. Strict deficit (3) pays the actual interface. Original Frobenius congruence remains a twisting-data premise, supplied at the marked frame; the first adjacent Frobenius primitive not paid in this note is frobOperator_map (44–56), the exact conjugation transport through row-dependent lengths, transposed adjugates and symmetric powers at ElementaryDivisors 169–173. Do not infer full A1 from this note.
Direct jobs read RUN109 46167991747 and RUN132 46292558378: pick/run/record all completed success for each; no new native Lean run, no dependency retirement or net source reduction, no general O(N) claim. Independent mathematical audit requested, especially row versus column and cyclic wrap. Manager owns native dispatch. Human assembly OPEN.

RESUME HERE: derive the exact frobOperator_map conjugation transport in FrobeniusFactors.lean 44–56 at ElementaryDivisors.lean 169–173, keeping the original Levi block condition and both parity orientations. HANDOFF editor/manager: substitute the signed Gauss deficit (3), with (1)–(2) and p=w² error payment linked, into A1's coefficient supplier; preserve the remaining cone shift and intertwiner obligations.
