# RUN124 — common Frobenius defect lifted to an integral determinant filtration
29 November 2026. HUMAN DERIVATION at actual hY formula (one marking); two-mark simultaneous chart remains a premise. Exact finite-model regression executed; native Lean certificate prepared but not compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators. No RH closure or historical novelty claim.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations ff05be6e277abc5f9b955c52e1577d8712f0a86e, five lightning checkpoints, SWARM/HANDOFF/EXPANSION, AGENTS and continuity read. RUN123 fd603d9571b2a55da3a79aa7a3cad73ba73df6d0 retrieved. Actual baseline Actions 46167991747 jobs pick/run/record all success. Keep all baseline graphs; no re-execution or new terminal verification. Peer kernel 1a529dc0df25cd5e0b79ea351dd7201853cb322a actual jet split receipt and caller transport, integration 364986d6786d560b60c6a73ef6f21dad4f91e264 same-q scaled-first candidate, Galois fe02a6167a0ae5c8662eb865a49f6c8ea8236d41 contraction receipt and factor bound read relevant diffs. No duplication of those tasks.

## 1. Dynamic branch choice: lift the obstruction before solving any quotient
The previous common residue annihilator alone cannot give a positive valuation bound over the nondiscrete integral coordinate ring. Instead of materializing the huge matrices, reread TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 (structure, frobenius_congr, letterMatrix, polyAction, diagonal_pow_depth), ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 (hasType_twisted_hecke, exact hY), MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8 (actual construction uses quotient by span {p}), TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 (integral chart) and ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508 (IndexDvd, HasType). Source is grh-compact/src/New/{TwistedHecke,Columns,Core}/ as applicable. New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 gives actual marked product and integrality consumer.

Critical distinction: the Frobenius congruence is modulo the PRINCIPAL IDEAL pO, not merely modulo the maximal ideal. Thus the RUN123 contraction identity holds in O/pO, a possibly nonreduced ring of characteristic p. No field assumption is needed for this identity; inverse matrices remain inverse after reduction. This yields exact p-power divisibility, not just residue rank.

Use O=embValRing (domain), q0=D.k, n=D.a, L=orderOf c, P0=p^(D.o₀ p), and W_n the multihomogeneous coefficient module of degree n in each of L cyclic letters. Assume L positive even, 1<=r<q0, as in native marked data. Define C_s=sum_i X_(i,s)^P0 X_(i,s+1), F=product_s C_s over the integral polynomial ring. By the same index contraction as RUN123, rho(g)C_s=C_s mod pO coefficientwise for every g. This uses the characteristic-p Frobenius law and the inverse transpose identity, valid also over O/pO. Each monomial of C_s includes a deep variable for either alternating parity, so the diagonal depth scaling D_p (substitute p X for each deep variable, other variables unchanged) maps C_s into pO[X]. Since D_p and the polynomial action are algebra homomorphisms over O, D_p rho(g)(C_s) belongs to pO[X] for every g, and hence

    D_p rho(g)(F^t G) belongs to p^(L*t) O[X]

for every t>=0 and G in W_(n-t(P0+1)), whenever t(P0+1)<=n. This is a stronger, integral assertion than the old residue obstruction.

For actual hY, on dual polynomial blocks each transpose term is rho(g_e) D_p rho(b_e^-1), multiplied by integral spectator entries. Thus the rightmost action followed by D_p gives the stated divisibility, and subsequent integral maps/sums preserve it. For one marking the actual source supplies this exact chart/formula; export not yet replayed. For the two conjugate markings the same statement holds simultaneously IF the two hY formulas are expressed with the same class reps, coefficient indices, cyclic top ordering and integral chart (RUN122/123). Each parity works, without requiring the two matrices to have identical entries. Keep that simultaneous-chart premise explicit. Pair with arbitrary class and spectator coefficient vectors.

## 2. Recompute the path: no Smith normal form and no discrete valuation needed
Let L0=prod_s X_(0,s)^(P0+1), the leading monomial of F with coefficient 1 for lex order preferring variable index 0 at each letter. For each monomial mu in W_n, let t(mu) be the largest integer with L0^t dividing mu. Define b_mu=F^t(mu) * mu/L0^t(mu). Its leading monomial is exactly mu with coefficient 1. Ordered by lex, the basis change is unit triangular over O. In particular it is unimodular; no need for a field, a discrete valuation or even Smith reduction. For any t>=1 the span of the b_mu with t(mu)>=t equals F^t W_(n-t(P0+1)): apply the same leading monomial construction in the residual degree. Multiplication by F^t is injective; rank of this direct summand (including class and spectator copies) is

    d_t = |X| |H| binom(n-t(P0+1)+q0-1,q0-1)^L,

with d_t=0 once residual degree is negative. d_0=d=dim_C Column.

Every basis covector b_mu (with class/spectator index attached) takes the image of the scaled marked operator into p^(L*t(mu)) O. The same is true of its m-th power for m>=1, because the additional transpose factors preserve the integral module; do NOT multiply the guaranteed exponent by m absent a stronger stability theorem. For a fixed conjugate pair with the common-chart premise, this is true for BOTH orientations. Other marked factors can be moved after the chosen factor on the dual by the native commuting Hecke premise (RUN122); hence it is true for the sum of all full marking product-power images. Denote that sum plus p^J M by N_all, J>=0. On N_all the covector takes values in p^e(mu) O, e(mu)=min(J,L*t(mu)). Without the common-chart premise, the identical result applies to the one-mark image plus p^J M, or to a fixed full marking containing it.

## 3. Direct actual IndexDvd obstruction, not a heuristic rank proxy
Suppose IndexDvd M N_all (p^ell). Use the native definition on one integral primal basis. It returns a square recombination matrix m with det m dividing p^ell and rows in N_all. Pair its rows against the unimodular dual basis above. The resulting matrix differs from m by right multiplication with a unit-determinant-up-to-unit matrix; its column mu is divisible by p^e(mu). Taking these factors out of the determinant gives p^E | det m, E=sum_mu e(mu). Since p is nonzero and nonunit in the domain O, p^E | p^ell implies E<=ell (otherwise cancel p^ell and force p to be a unit). Counting the nested ranks gives the exact lower bound on ANY index exponent for that mixed-image construction:

    ell >= E = sum_{t=1}^{floor(n/(P0+1))}
                 (min(J,L*t)-min(J,L*(t-1))) * d_t.

This is a LOWER bound, not an upper bound on the cost required by Theorem A/C. It remains valid in a nondiscrete valuation ring because every factor is a power of the actual p. For t0=ceil(J/L), if n>=t0(P0+1), the simpler bound E>=J*d_t0 holds: those basis covectors already charge the full scalar cutoff. For J=0 all terms vanish as expected. The ratio d_t/d_0 admits the lower bound 1-L(q0-1)t(P0+1)/(n+1) by expanding the binomial ratios, provided the residual degree is nonnegative. Do not infer the ratio is near one at the actual jet cutoff without checking its scale.

Adaptive update: the naive quotient-by-residue-defect cannot make the cost disappear; even the best mixed orientation index must pay the integral filtration. Merge the one-mark and conditional two-mark paths at the common column-divisibility/determinant lemma. Do not spend another run on residue rank or exhaustive orientations; use the existing positive-index supplier as fallback. The candidate supplies a barrier against false deletion and a quantified target for any quotient upper bound. It does not obstruct an alternative local supplier which is not confined to these marked images. No global proof dependency retired, no general O(N) discovery claim. The source-extracted single-mark assertion is human mathematical evidence, not a compiled replacement.

## 4. Exact finite-model regression, executed in connector JavaScript
The following code used integer BigInt polynomial coefficients, L=2, q0=2, r=1, P0=p, p=2,3,5,7 (p=2,3 illustrative only). Independent integral lifts g,h are congruent modulo p; each is determinant one. Both alternating parities, t=1,2,3. Checked 600 powered divisibility models, 92,557 nonzero coefficient checks, 8,860 monic triangular basis elements and 75 nested rank counts. All checks succeeded. Four deliberately mismatched inverse/Frobenius lifts rejected the claimed p^2 divisibility. These are finite polynomial models, NOT actual RH Hecke matrices or Lean verification.

~~~javascript
const mul=(a,b)=>{let c=new Map;for(const [i,x] of a)for(const[j,y]of b){let k=i+j;c.set(k,(c.get(k)||0n)+x*y)}return new Map([...c].filter(([k,v])=>v!==0n))};
const add=(a,b)=>{let c=new Map(a);for(const[k,v]of b)c.set(k,(c.get(k)||0n)+v);return new Map([...c].filter(([k,v])=>v!==0n))};
const pow=(a,n)=>{let b=new Map([[0,1n]]);while(n-->0)b=mul(b,a);return b};
const invT=a=>[a[3],-a[2],-a[1],a[0]], mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const radix=64, w=[1,radix,radix**2,radix**3];
const lin=(u,s,i)=>new Map([[w[2*s],BigInt(u[i])],[w[2*s+1],BigInt(u[2+i])]]);
const con=(u,s,P)=>{let v=new Map;for(let i=0;i<2;i++)v=add(v,mul(pow(lin(u[s],s,i),P),lin(u[1-s],1-s,i)));return v};
const depth=(k,par)=>{let d=0;for(let i=0;i<4;i++)if(i%2!==((Math.floor(i/2)+par)%2))d+=Math.floor(k/w[i])%radix;return d};
let tests=0,coeffs=0,basis=0,filtration=0,negative=0;
for(const p of [2,3,5,7]){
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
  const g=mm([1,a,0,1],[1,0,b,1]), h=mm(g,[1,p*(a+1),0,1]);
  for(let par=0;par<2;par++){
   const u=par?[invT(g),h]:[g,invT(h)];
   const f=mul(con(u,0,p),con(u,1,p));
   for(let t=1;t<=3;t++){let z=pow(f,t);for(const[k,v]of z){let d=depth(k,par);if((v*BigInt(p)**BigInt(d))%BigInt(p)**BigInt(2*t)!==0n)throw Error("divisibility");coeffs++}tests++}
  }
 }
 for(let n=p+1;n<=3*(p+1);n++){
  const f=mul(con([[1,0,0,1],[1,0,0,1]],0,p),con([[1,0,0,1],[1,0,0,1]],1,p));
  const counts=Array(Math.floor(n/(p+1))+1).fill(0);
  for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
   let t=Math.min(Math.floor((n-i)/(p+1)),Math.floor((n-j)/(p+1)));
   let k=(n-i)*w[0]+i*w[1]+(n-j)*w[2]+j*w[3];
   let z=pow(f,t); let l=t*(p+1)*(w[0]+w[2]); if(z.get(l)!==1n)throw Error("not monic");
   for(const q of z.keys())if(q!==l){let ex=a=>w.map(v=>Math.floor(a/v)%radix);let x=ex(q),y=ex(l);let first=x.findIndex((v,i)=>v!==y[i]);if(x[first]>=y[first])throw Error("leading");}
   if(k-l<0)throw Error("not divisible");counts[t]++;basis++;
  }
  for(let t=1;t<counts.length;t++){if(counts.slice(t).reduce((a,b)=>a+b,0)!==(n-t*(p+1)+1)**2)throw Error("filtration");filtration++}
 }
 const u=[[1,1,0,1],[1,0,0,1]],f=mul(con(u,0,p),con(u,1,p));if([...f].some(([k,v])=>v*BigInt(p)**BigInt(depth(k,0))%BigInt(p)**2n!==0n))negative++;
}
console.log({tests,coeffs,basis,filtration,negative});
~~~

## 5. Prepared native leaf (not compiled)
Extract the generic determinant implication below into the retained native workspace and elaborate; the actual polynomial and dual-basis suppliers still require formalization. Local environment has no Lean executable. No native rh_scan/prune/reduce/auto/frontier executed this run; no CI PASS claim for this candidate. The lemma is in standard coordinates; transport by the unit triangular dual basis before applying it.

~~~lean
import New.Core.ModuleIndex
open Matrix Finset Submodule
set_option debug.skipKernelTC false
set_option Elab.async false

lemma run124_indexDvd_pow_lower_bound {O : Type*} [CommRing O] [IsDomain O]
    {p : O} (hp0 : p ≠ 0) (hp : ¬ IsUnit p)
    {n l : ℕ} {S : Submodule O (Fin n → O)} (e : Fin n → ℕ)
    (h : ∀ x ∈ S, ∀ j, p ^ e j ∣ x j)
    (H : IndexDvd ⊤ S (p ^ l)) : ∑ j, e j ≤ l := by
  obtain ⟨m, hm, hmem⟩ := H n (fun k => Pi.single k (1 : O)) (by simp)
  have hmd (i j : Fin n) : p ^ e j ∣ m i j := by
    simpa [Finset.sum_apply, Pi.smul_apply, Pi.single_apply, smul_eq_mul]
      using h _ (hmem i) j
  choose b hb using hmd
  have hm_eq : m = b * Matrix.diagonal (fun j => p ^ e j) := by
    ext i j
    rw [Matrix.mul_diagonal, hb i j, mul_comm]
  have hd : p ^ (∑ j, e j) ∣ m.det := by
    rw [hm_eq, Matrix.det_mul, Matrix.det_diagonal, Finset.prod_pow_eq_pow_sum]
    exact dvd_mul_left _ _
  exact (pow_dvd_pow_iff hp0 hp).mp (hd.trans hm)

#print axioms run124_indexDvd_pow_lower_bound
~~~

RESUME HERE: extract the two hY expressions for conjugate marks in one common native coefficient chart, then transport the integral Frobenius filtration to the exact IndexDvd consumer (including powered full products and actual jetCeil). Use this lower bound to check, not assume, the feasibility of the existing mixed-image quotient upper-bound path. Keep all original upper-bound suppliers and terminal graphs. HANDOFF theta, kernel, integration, editor. No RH root obligation closed.
