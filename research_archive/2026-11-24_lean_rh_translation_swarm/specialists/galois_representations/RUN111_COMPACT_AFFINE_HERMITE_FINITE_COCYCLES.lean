import Lib.ClassField.GreenbergWiles.SelmerBasic
import Mathlib.NumberTheory.NumberField.Discriminant.Different
import Lean

/-!
# RUN111 Galois — replace scalar Kummer reduction by finite affine quotients
28 November 2026. HUMAN derivation of the actual finite-unramified-cocycle
supplier using classical Hermite–Minkowski; executable generic Lean
interfaces PREPARED, not elaborated. Credit Alpöge, Sernau, Anthropic
collaborators and Claude for original source.
Compact pin lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e.
All five lightning checkpoints read. Baseline 46167991747 job status
actually checked: pick, native endpoint job, record all success.
Peer RUN111 integration reconciliation d2236eb1aa6c03674744f88c316572e528a1fad5
accepts 46180107827; do not duplicate terminal integration. Retain both
graphs and original A/B/C suppliers. No human RH closure.

## Actual source and adaptive branch choices
Target selmerZ1.finite_unramified_cocycles in
grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean,
blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e:
[Finite V], S.Finite, continuous Z1 cocycles vanishing on inertia outside S.
Original proof invokes exists_openNormalSubgroup_apply_eq V.continuous,
exists_sup_idelesUnitOff_eq_top, finite_Z1_local, QZChar.eq_zero_of_unramified_off.
Only set finiteness is requested; no cardinality estimate or character orientation.

A: RUN110 c855eea6 signed principal divisor branch is valid conditional
on named source lemmas but still needs actual compilation, Kummer
generation, residue/class/unit cover and finite-module restriction.
Re-read exact pinned DecompositionLocal.lean
8d8afd07cba175e74c5d7f7b1794179509fc26ac and Mathlib factorization
b5129c5282a75f2dd34ce3eca243dbfc1cf1e36a / adic valuation
7118f8af153d610ef827397c0bbf929270a5c2bd. Retain this branch.
B: Since target is mere finiteness, avoid even scalar Kummer. Try a
uniform bound on the degree of the field cut out by the WHOLE cocycle.
Affine action makes this possible for nontrivial coefficients as well.
Recompute resistance after the group-law identity: only finite bounded
degree/ramification fields and a finite common quotient are needed.
C: Native Hermite is not just a literature reference: pinned Mathlib
NumberTheory/NumberField/Discriminant/Basic.lean
38c2a61ae3ac659097dc4b137c80f3b3f9d4096e has
NumberField.finite_of_discr_bdd in the SAME fixed ambient field.
Discriminant/Different.lean cff57534c75dcc2e20a85edf32b5c5dde8b8c79c
has NumberField.not_dvd_discr_iff_isUnramifiedIn (verify namespace at replay).
The old Discriminant.lean path returned 404; backtracked to Basic.
A uniform upper bound on local discriminant exponents is still needed
for this native route. No such pinned theorem was identified this run.
Classical human route below is complete under named standard results.
The branches meet at the same exact finiteness conclusion for V and S,
not just at scalar H1 or finite cohomology modulo coboundaries.
No graph deletion claimed; preserve RUN108–110 as alternatives.

## Short human proof (arbitrary finite module, not just trivial action)

Let G=Gal(Omega/K), V a finite additive module with continuous action rho,
and S a finite set of finite places. Fix once and for all an open normal
N acting trivially on V, supplied in the original proof by
exists_openNormalSubgroup_apply_eq V.continuous. Its fixed field M/K
is finite Galois. Enlarge S to T by the finitely many primes ramified in M.
For every continuous cocycle c satisfying c(gh)=c(g)+rho(g)c(h) and
vanishing on all inertia outside S, define affine permutations of V by
                 A_c(g)(x)=c(g)+rho(g)x.
Then A_c(gh)=A_c(g) A_c(h); the inverse is A_c(g^-1).
Its kernel is exactly {g : c(g)=0 and rho(g)=id}, by evaluating at x=0.
It is open normal (finite discrete continuous affine action). The image
has at most |V| [G:N] elements, because A_c(g) is specified by c(g)
and gN. For inertia outside T both parts are trivial; hence the fixed
field L_c of ker A_c is finite Galois over K, unramified outside T,
and [L_c:K] <= |V| [G:N]. No restriction to cyclotomic fields or
trivial coefficient modules is made; no local reciprocity used.

To apply Hermite over Q, let D=[K:Q]|V|[G:N] and let P be rational
primes below T or ramified in K. By multiplicativity of ramification
indices in towers, every L_c/Q is unramified outside P and has degree
n <= D. For completeness, the classical local different bound follows
by taking the maximal unramified subextension F of a local extension
E/Q_p and a uniformizer pi with Eisenstein minimal polynomial
f(X)=X^e+sum_{i<e} a_i X^i over F. The different of E/F is generated
by f'(pi) (the integer ring is monogenic in pi), and the different
of F/Q_p is trivial. Valuations of the nonzero derivative terms
i*a_i*pi^(i-1), for 1<=i<=e with a_e=1, are distinct modulo e,
since coefficients lie in F and ord_E|F=e*ord_F. Thus no minimum-term
cancellation and ord_E(f'(pi)) <= e-1+e*v_p(e).
This also handles e=1. Summing residue-degree-weighted different
exponents over places above p, using sum e_w*f_w=n, gives
              v_p(|disc L_c|) <= D*(1+floor(log_p D)).
In particular |disc L_c| <= product_{p in P} p^(D*(1+floor(log_p D))).
Hermite–Minkowski in the fixed algebraic closure of Q implies there
are finitely many possible embedded fields L_c, equivalently finitely
many possible kernels (not merely fields up to isomorphism; each
number field has finitely many embeddings). Classical references:
Neukirch, Algebraic Number Theory, III §2, Hermite and different;
MIT 18.785 lecture 13 (Hermite finiteness, Thm 13.27).
For each kernel J, c vanishes on J and c(gj)=c(g), so c is determined
by a function on the finite G/J with values in V. Therefore finitely
many c. More strongly the intersection J_* of the finitely many
possible kernels is open normal, and every such cocycle factors
through the SAME finite quotient G/J_*; one quotient and one finite
function-space bound serve all subsequent consumers.
This proves the native target as a classical mathematical argument,
not a native replacement theorem. No new hypothesis on K,V,S and no
RH premise. Uniform discriminant bound uses only classical local
different, ramification and Hermite theorems, not class field theory.

## Executed exact finite regression (JS, 28 November)
The following code was executed with four finite groups/actions,
including nontrivial and nonfaithful actions. 8704 functions examined,
16 cocycles accepted, 8688 noncocycles rejected by both cocycle and
affine composition tests. 1664 pointwise affine checks on accepted
cocycles, 80 fiber evaluations; all passed. Common kernels respectively
[0,2], [0], [0], [0,3,4] in the chosen enumerations; quotient sizes
2,4,6,2. This tests algebraic reduction only, not arithmetic finiteness.
Reproduce:
const permutations=[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]];
const permMul=(a,b)=>permutations.findIndex(c=>c.every((x,i)=>x===permutations[a][permutations[b][i]-1]));
const models=[
 {name:"C4 inversion on Z4",n:4,k:4,mul:(a,b)=>(a+b)%4,add:(a,b)=>(a+b)%4,rho:(g,x)=>(g%2?-x+4:x)%4},
 {name:"C4 trivial on Z4",n:4,k:4,mul:(a,b)=>(a+b)%4,add:(a,b)=>(a+b)%4,rho:(_,x)=>x},
 {name:"S3 natural on F2^2",n:6,k:4,mul:permMul,add:(a,b)=>a^b,rho:(g,x)=>x===0?0:permutations[g][x-1]},
 {name:"S3 sign on Z4",n:6,k:4,mul:permMul,add:(a,b)=>(a+b)%4,rho:(g,x)=>{let p=permutations[g];let odd=(+(p[0]>p[1]) + +(p[0]>p[2]) + +(p[1]>p[2]))%2;return (odd?-x+4:x)%4;}}
];
for(const {name,n,k,mul,add,rho} of models){
 let G=[...Array(n).keys()],V=[...Array(k).keys()],cocycles=[],rejected=0,checks=0;
 for(let a=0;a<k**n;a++){let c=G.map((_,g)=>Math.floor(a/k**g)%k);let coc=G.every(g=>G.every(h=>c[mul(g,h)]===add(c[g],rho(g,c[h]))));
 let aff=(g,x)=>add(c[g],rho(g,x));let hom=G.every(g=>G.every(h=>V.every(x=>aff(mul(g,h),x)===aff(g,aff(h,x)))));
 if(coc!==hom)throw Error("affine equivalence");
 if(!coc){rejected++;continue}
 let ker=G.filter(g=>V.every(x=>aff(g,x)===x));let ker2=G.filter(g=>c[g]===0&&V.every(x=>rho(g,x)===x));
 if(JSON.stringify(ker)!==JSON.stringify(ker2))throw Error("kernel");
 cocycles.push({c,ker});checks+=n*n*k;
 }
 let N=G.filter(g=>cocycles.every(({ker})=>ker.includes(g))),repr=[],classes=[];
 for(let g of G){let i=repr.findIndex(r=>N.some(h=>mul(r,h)===g));if(i<0){repr.push(g);i=repr.length-1}classes.push(i)}
 let seen=new Set(),fiber=0;for(const {c} of cocycles){for(let g of G){if(c[g]!==c[repr[classes[g]]])throw Error("fiber");fiber++}let key=JSON.stringify(repr.map(r=>c[r]));if(seen.has(key))throw Error("injection");seen.add(key)}
 console.log({name,examined:k**n,accepted:cocycles.length,rejected,affinePointChecks:checks,commonKernel:N,quotientSize:repr.length,fiberChecks:fiber})
}
Actual local command -v lean and lake returned no paths; no native run,
rh_scan/prune/reduce/auto/frontier or new CI result this turn. Generic
Lean interface below is executable candidate, not claimed PASS.
No O(N) general proof-discovery guarantee.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

namespace RHGaloisRun111

lemma affine_mul {G V : Type*} [Group G] [AddMonoid V]
    (rho : G → V → V) (c : G → V)
    (hc : ∀ g h, c (g * h) = c g + rho g (c h))
    (hmul : ∀ g h x, rho (g * h) x = rho g (rho h x))
    (hadd : ∀ g x y, rho g (x + y) = rho g x + rho g y)
    (g h : G) (x : V) :
    c (g * h) + rho (g * h) x = c g + rho g (c h + rho h x) := by
  rw [hc, hmul, hadd, add_assoc]

lemma affine_identity_iff {G V : Type*} [AddMonoid V]
    (rho : G → V → V) (c : G → V) (g : G)
    (hzero : rho g 0 = 0) :
    (∀ x, c g + rho g x = x) ↔ c g = 0 ∧ ∀ x, rho g x = x := by
  constructor
  · intro h
    have hz : c g = 0 := by simpa [hzero] using h 0
    exact ⟨hz, fun x => by simpa [hz] using h x⟩
  · rintro ⟨hz, h⟩ x
    simp [hz, h x]

/-- No quotient cohomology: all cocycles themselves are finite once a
single finite quotient and common vanishing are supplied. -/
lemma finite_cocycles_of_section {G H V : Type*}
    [Group G] [Group H] [AddMonoid V] [Finite H] [Finite V]
    (pi : G →* H) (r : H → G) (hr : ∀ h, pi (r h) = h)
    (rho : G → V → V) (hzero : ∀ g, rho g 0 = 0) :
    Finite {c : G → V //
      (∀ g h, c (g * h) = c g + rho g (c h)) ∧
      (∀ g, pi g = 1 → c g = 0)} := by
  classical
  let C := {c : G → V //
      (∀ g h, c (g * h) = c g + rho g (c h)) ∧
      (∀ g, pi g = 1 → c g = 0)}
  change Finite C
  refine Finite.of_injective (fun (c : C) (h : H) => c.1 (r h)) ?_
  intro c d he
  apply Subtype.ext
  funext g
  have hk : pi ((r (pi g))⁻¹ * g) = 1 := by simp [hr]
  have hd : r (pi g) * ((r (pi g))⁻¹ * g) = g := by
    simp [← mul_assoc]
  have reduce (u : C) : u.1 g = u.1 (r (pi g)) := by
    calc
      u.1 g = u.1 (r (pi g) * ((r (pi g))⁻¹ * g)) :=
        congrArg u.1 hd.symm
      _ = u.1 (r (pi g)) := by rw [u.2.1, u.2.2 _ hk, hzero, add_zero]
  exact (reduce c).trans ((congrFun he (pi g)).trans (reduce d).symm)

end RHGaloisRun111

#check selmerZ1.finite_unramified_cocycles
#check NumberField.finite_of_discr_bdd
#print axioms RHGaloisRun111.affine_mul
#print axioms RHGaloisRun111.affine_identity_iff
#print axioms RHGaloisRun111.finite_cocycles_of_section

open Lean in
run_cmd do
  for n in #[``RHGaloisRun111.affine_mul,
      ``RHGaloisRun111.affine_identity_iff,
      ``RHGaloisRun111.finite_cocycles_of_section] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN111 unexpected axiom {n}"
  logInfo "RUN111_AFFINE_GENERIC_GUARDS_OK"

/- RESUME HERE: in the authenticated compact workspace, first compile
these three generic declarations. Then establish the exact finite
bounded-discriminant field interface at NumberField.finite_of_discr_bdd
from the local different bound (locate existing pinned API before
implementing it). Only after transport into the exact native Selmer
statement and constructor-inclusive terminal audit may original
idele/Kummer/reciprocity paths be retired. If local different interface
is heavier in Lean, retain RUN110 as an alternative; editor may use
the already derived classical affine/Hermite proof in the human C1
supplier. HANDOFF editor/integration/kernel/audit. Human RH OPEN. -/
