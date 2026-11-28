import Mathlib
import Lean

/-!
RUN110 acceleration: finite exponential cancellation, candidate for the
actual A2 torsion evaluation span. 28 November 2026. HUMAN derivation
with exact finite-model regression; Lean candidate NOT compiled.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission blob c894234c49cf82dac100631755fe71fc01127a7b; live spine
506b7eff35b209c869626443c054e635c799a3d9; ledger
e517e448ae42f472c3aded1033299db1d18fba82. Read five mandatory URT
checkpoints, protocol, handoff, expansion, AGENTS and latest peer
commits; no duplicate C or B replay. RUN109 f0467a5db061f00d7cd9a11dab10e52b16b97ee6
source blob da858fa7d78d470422b03ee952b48e6ab8858451.
Verified native baseline run 46167991747: fetched actual job conclusions
(all three success) and terminal audit blob d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, 242200 extra structural edges, zero missing,
three standard axioms, no sorryAx or unsafe/partial nodes. Unchanged.

Dynamic search on actual A2 span:
(1) Prior Lagrange route explicitly constructs each inverse coordinate.
It needs polynomial coefficient machinery and inverses, even though
the caller asks only whether a linear map is zero.
(2) A Fourier route gives a shorter algebraic expression but uses all Q
powers, potentially far more than the N support exponents; keep as fallback.
(3) Recompute resistance from actual zero-map interface: apply the shift
minus scalar operator to the zero sequence, not a polynomial interpolant.
This eliminates one exponent at a time without division. Repeat on the
same finite support and use the nonzero scalar action only at the end.
The finite Lagrange and shift paths merge at the identical zero-map
conclusion, not at a new assumption. No old dependency is retired.
The difference route needs only a field, vector space, finite support,
distinct scalar nodes, and N consecutive zero moments starting at t=0.
No root-specific or analytic assumptions in the generic lemma.
Backtrack from a repeated scalar (alias), N-1 samples, and replacing a
field by a ring with zero divisors: explicit controls below.

Exact human proof. Let f(t)=sum_i u_i^t c_i for i in S, |S|=N.
If f(t)=0 for t=0,...,N-1, choose a in S. For t<N-1,
f(t+1)-u_a f(t)=sum_{i in S\{a}} u_i^t (u_i-u_a)c_i=0.
Induction on |S| gives (u_i-u_a)c_i=0 for every i != a.
Distinctness implies c_i=0. Then f(0)=0 gives c_a=0.
Empty support is trivial. Equivalently, for any fixed i,
(product_{j!=i}(shift-u_j) f)(0)=c_i product_{j!=i}(u_i-u_j).
This is an explicit annihilator identity; no Vandermonde determinant,
inverse interpolation matrix, or polynomial-coefficient manipulation.
For general vector-valued c_i the proof is unchanged.

ACTUAL caller: ChainValuation.lean blob 19e853dfa8c645bfcdf3b3e21183f9b432620ef7,
span_isShort_eq_top; Gram.lean blob 8fe5056636a40d11e2d287f94fbd8ae2cfc03c57,
ext_weylEval; ZerosCostDegree.lean blob f572d0f6d5038d5e13b6de766797f44128a5990b,
nablaBasis and weylEval. Keep RUN109's mixed-radix finite support:
u_alpha=z^code(alpha), Q>max code, B greater than each exponent,
y_t(j)=z^(t B^j), and c_alpha the vector of coefficients of nablaBasis.
Then weylEval(y_t)=sum_alpha u_alpha^t c_alpha exactly. Basis
independence implies coefficient vectors span full coordinate space:
a linear functional zero on all c_alpha is zero on every polynomial
coefficient, hence its linear combination of basis polynomials is
zero, and all its coordinates vanish. The quotient-map F in
span_isShort_eq_top already annihilates every finite-order evaluation
using its actual norm and gauge proof. Apply cancellation to F(c_alpha).
Same q, A, b, Y, hZ, hB, class c, prime and automorphism guards; no change
to short forms or their heights. Only the e=0 ext_weylEval call is targeted.
The later span_short_ramifiedColumns and Data.short_forms still need the
original arithmetic suppliers. No general e>0 extensionality claim.
No claimed native or global dependency reduction.

Complexity: N samples suffice and no inverse interpolation coefficients
need to be built to prove zero. Naive target extraction costs O(N^2)
vector operations, not O(N); all-target naive extraction costs O(N^3).
General proof discovery complexity is unproved. This is a shorter proof,
not a measured speedup. Native rh_scan/prune/reduce/auto/frontier and
constructor-inclusive graph replay pending; no duplicate cold build.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open scoped BigOperators

namespace RHAccelerationRun110

theorem finite_exponential_zero
    {I K M : Type*} [Field K] [AddCommGroup M] [Module K M]
    (s : Finset I) (u : I → K) (hu : Set.InjOn u (↑s : Set I))
    (c : I → M)
    (h : ∀ t : ℕ, t < s.card → (∑ i ∈ s, u i ^ t • c i) = 0) :
    ∀ i ∈ s, c i = 0 := by
  classical
  induction s using Finset.induction_on generalizing c with
  | empty => simp
  | @insert a s ha ih =>
    have hc : (insert a s).card = s.card + 1 := Finset.card_insert_of_notMem ha
    have hs : Set.InjOn u (↑s : Set I) := by
      intro i hi j hj hij
      exact hu (Finset.mem_insert_of_mem hi) (Finset.mem_insert_of_mem hj) hij
    let d : I → M := fun i => (u i - u a) • c i
    have hd : ∀ t : ℕ, t < s.card → (∑ i ∈ s, u i ^ t • d i) = 0 := by
      intro t ht
      have h0 := h t (by omega)
      have h1 := h (t+1) (by omega)
      rw [Finset.sum_insert ha] at h0 h1
      have haa : u a ^ (t+1) • c a = u a • (u a ^ t • c a) := by
        rw [pow_succ, smul_smul, mul_comm]
      rw [haa] at h1
      have hh := congrArg (fun x : M => u a • x) h0
      rw [smul_add, smul_zero] at hh
      calc
        (∑ i ∈ s, u i ^ t • d i) =
            ∑ i ∈ s, (u i ^ (t+1) • c i - u a • (u i ^ t • c i)) := by
          apply Finset.sum_congr rfl
          intro i hi
          simp only [d, smul_smul, pow_succ, ← sub_smul]
          congr 1 <;> ring
        _ = (∑ i ∈ s, u i ^ (t+1) • c i) -
              u a • (∑ i ∈ s, u i ^ t • c i) := by
          rw [Finset.sum_sub_distrib, Finset.smul_sum]
        _ = 0 := sub_eq_zero.mpr (add_left_cancel (h1.trans hh.symm))
    have hz : ∀ i ∈ s, d i = 0 := by
      apply ih <;> assumption
    have hcz : ∀ i ∈ s, c i = 0 := by
      intro i hi
      have hne : u i - u a ≠ 0 := by
        intro hzero
        have heq : i = a :=
          hu (Finset.mem_insert_of_mem hi) (Finset.mem_insert_self a s) (sub_eq_zero.mp hzero)
        exact ha (heq ▸ hi)
      calc
        c i = (u i - u a)⁻¹ • ((u i - u a) • c i) := by
          rw [smul_smul, inv_mul_cancel₀ hne, one_smul]
        _ = 0 := by rw [← show d i = (u i - u a) • c i from rfl, hz i hi, smul_zero]
    have hsum : (∑ i ∈ s, u i ^ 0 • c i) = 0 :=
      Finset.sum_eq_zero fun i hi => by rw [hcz i hi, smul_zero]
    have hca := h 0 (by omega)
    rw [Finset.sum_insert ha, hsum, pow_zero, one_smul, add_zero] at hca
    intro i hi
    rcases Finset.mem_insert.mp hi with rfl | hi
    · exact hca
    · exact hcz i hi

theorem map_eq_zero_of_finite_orbit
    {I K V M : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup M] [Module K M]
    (s : Finset I) (u : I → K) (hu : Set.InjOn u (↑s : Set I))
    (c : I → V) (hc : Submodule.span K (c '' (↑s : Set I)) = ⊤)
    (F : V →ₗ[K] M)
    (h : ∀ t : ℕ, t < s.card → F (∑ i ∈ s, u i ^ t • c i) = 0) :
    F = 0 := by
  classical
  have hz : ∀ i ∈ s, F (c i) = 0 :=
    finite_exponential_zero s u hu (fun i => F (c i)) (by
      intro t ht
      simpa only [map_sum, map_smul] using h t ht)
  have hle : Submodule.span K (c '' (↑s : Set I)) ≤ F.ker := by
    apply Submodule.span_le.mpr
    rintro x ⟨i, hi, rfl⟩
    exact LinearMap.mem_ker.mpr (hz i hi)
  apply LinearMap.ext
  intro x
  have hx : x ∈ Submodule.span K (c '' (↑s : Set I)) := by rw [hc]; exact Submodule.mem_top
  simpa using LinearMap.mem_ker.mp (hle hx)

end RHAccelerationRun110

#print axioms RHAccelerationRun110.finite_exponential_zero
#print axioms RHAccelerationRun110.map_eq_zero_of_finite_orbit

open Lean in
run_cmd do
  for n in #[`RHAccelerationRun110.finite_exponential_zero, `RHAccelerationRun110.map_eq_zero_of_finite_orbit] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[`propext, `Classical.choice, `Quot.sound].contains x) do
      throwError "RUN110 unexpected axiom {n}"
  logInfo "RUN110_AX_GUARDS_OK"

/-
Executed finite-field certificate (V8 exact BigInt), output:
{"cases":27,"targets":303,"coordinateChecks":909,"differenceUpdates":1642812,"zeroCases":27,"negative":3,"maxN":100}
Extract the code between JS_BEGIN and JS_END to a .js file and execute Node.
JS_BEGIN
function certificate(){
 const P=65537n, mod=x=>(x%P+P)%P;
 const pow=(x,n)=>{let y=1n; for(n=BigInt(n);n;n>>=1n,x=mod(x*x))if(n&1n)y=mod(y*x);return y};
 const check=(x,m)=>{if(!x)throw Error(m)};
 const simplex=(d,a)=>{let S=[];function f(v,left){if(v.length===d){S.push(v);return}for(let j=0;j<=left;j++)f([...v,j],left-j)}f([],a);return S};
 const orbit=(S,B)=>{let codes=S.map(v=>v.reduceRight((c,x)=>c*BigInt(B)+BigInt(x),0n));let Q=1n;while(codes.some(x=>x>=Q))Q*=2n;check(Q<=65536n,"order budget");let z=pow(3n,65536n/Q);check(pow(z,Q)===1n&&(Q===1n||pow(z,Q/2n)!==1n),"order");return codes.map(x=>pow(z,x))};
 let cases=0,targets=0,coordinateChecks=0,differenceUpdates=0,zeroCases=0,negative=0,maxN=0;
 function trial(u){
   const N=u.length;check(new Set(u).size===N,"alias");cases++;maxN=Math.max(maxN,N);
   const c=u.map((_,i)=>[mod(BigInt(i*i+3)),mod(BigInt(2*i-7)),i%3===0?0n:BigInt(i+1)]);
   const initial=Array.from({length:N},(_,t)=>[0,1,2].map(k=>mod(u.reduce((a,x,i)=>a+pow(x,t)*c[i][k],0n))));
   for(let target=0;target<N;target++){
     let v=initial.map(x=>x.slice()),live=u.map((_,i)=>i).filter(i=>i!==target),den=1n;
     // All pivots commute. Pick a fresh valid pivot; update current state and drop it.
     while(live.length){
       let j=live.pop();den=mod(den*(u[target]-u[j]));
       v=v.slice(1).map((row,t)=>row.map((x,k)=>{differenceUpdates++;return mod(x-u[j]*v[t][k])}));
     }
     check(v.length===1&&den!==0n,"terminal");
     for(let k=0;k<3;k++){check(v[0][k]===mod(den*c[target][k]),"annihilator");coordinateChecks++}
     targets++;
   }
   // Zero input stays zero without divisions; distinctness is still essential.
   let v=Array(N).fill(0n);for(let j=0;j<N-1;j++)v=v.slice(1).map((x,t)=>mod(x-u[j]*v[t]));
   check(v.length===1&&v[0]===0n,"zero case");zeroCases++;
 }
 for(let d=0;d<=4;d++)for(let a=0;a<=3;a++)trial(orbit(simplex(d,a),Math.max(2,a+1)));
 for(let d=1;d<=2;d++)for(let a=1;a<=3;a++){let S=simplex(d,a);trial(orbit(S.flatMap(x=>S.map(y=>[...x,...y])),a+1))}
 trial(orbit([[0,3,1],[3,0,2],[1,1,3],[0,0,0]],4));
 // Alias: two nonzero coefficients cancel for ALL t.
 for(let t=0;t<8;t++)check(mod(pow(7n,t)-pow(7n,t))===0n,"alias witness");negative++;
 // N-1 samples: distinct nodes 1,2 and coefficients 1,-1.
 check(mod(1n-1n)===0n&&mod(1n-2n)!==0n,"short sample witness");negative++;
 // Characteristic-independent obstruction in a ring with zero divisors: 2*(3-1)=0 mod 4.
 check((2*2)%4===0&&2!==0,"field hypothesis witness");negative++;
 return {cases,targets,coordinateChecks,differenceUpdates,zeroCases,negative,maxN};
}
console.log(JSON.stringify(certificate()));
JS_END

RESUME HERE: compile RUN110_FINITE_EXPONENTIAL_ZERO.lean in the authenticated compact workspace, fix any elaborator diagnostics, then substitute the checked generic zero-map bridge into the exact A2 caller using the RUN109 support identity. Verify complete statement and caller graph before retiring anything. HANDOFF integration / theta / kernel / audit. Human RH remains OPEN.
-/
