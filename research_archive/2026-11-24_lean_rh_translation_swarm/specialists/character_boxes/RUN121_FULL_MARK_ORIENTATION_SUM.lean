import New.Columns.LocalStatement

/-!
# RUN121 — use ALL full-mark orientations in one good column module
28 November 2026. Human source-matched derivation, exact modular model
regression executed; native candidate PREPARED, not compiled.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators. Existing terminal
runs 46167991747 and 46180107827 freshly retrieved completed/success;
no new terminal replay or graph deletion. No Lean/lake in local PATH.

Read current ONE_EQUATION_MISSION, LIVE_PROOF_SPINE, LIVE_OBLIGATIONS,
five required lightning checkpoints, AGENTS, relevant SWARM/HANDOFF/
EXPANSION sections, RUN117 and RUN118–120 lane scripts, integration
CONTRACTED_WEIGHTED_MINOR_JUNCTION, MARKED_FLAG_BOTTLENECK,
ORBIT_RANK_WEIGHTED_INDEX, HYBRID_RESIDUAL_MINOR_JUNCTION and prime
COMPACT_RUN110_PARTIAL_MARK_EXACT_RESIDUAL. Preserve all these routes.
The partial-mark scalar argument cannot omit a positive fraction of
pairs at the fixed-prime asymptotic scale; the global uniform scalar
budget is separately obstructed. Instead change the actual good
submodule without changing ANY normalized global row, twist, height or
budget. Do not merge operator identities of different orientations.

## Actual source and mathematical result

LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:
gaugeLe_Bmu_of_isMarked holds for EVERY full mark; the power of
p^jetCeil holds independently. hasType_prod_markOperator_pow gives
the old small-index certificate for any one full mark.
JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:
placeOfInt_mul_mem_tops_iff, inducedPlace_neg_pow_mul_of_odd,
exists_isMarked, markOperator, maxCompactAt_le_columnLevel.
CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2c:
IsMarked/IsFullMark, integralColumns and Bμ. Compact source
Lib/Weil/Unramified/SphericalHecke.lean heckeSplit_comm explicitly
covers equal and conjugate places as well as distinct pairs.
ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508:
IndexDvd. ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a:
the SAME q normalization and seesaw/goodProjTranslate consumer.

Fix native D, one served small nonsplit p, embedding, M=integralColumns,
J=jetCeil, beta from the original short_forms (ceil(gain-allowedLoss)).
Retain BOTH native exponent conditions
2 loss - gain <= -beta and loss - gain <= -beta.
They are the original full-mark and scalar guards; no changed beta.
Every full mark Lambda gives an O-linear operator Y_Lambda^m, and
p^(-beta) Bμ(theta,Psi) sends its image of M into integralFormsAt for
ALL coprime twists and good data. The same holds for p^J M. By linearity
it therefore holds on the strictly more permissive common submodule

  S_all = p^J M + sum_(Lambda full) Y_Lambda^m M.

No finite-generation assumption on M. The source's old chosen-mark
module lies inside S_all, so its IndexDvd witness remains valid, at
exactly the same cost, for every finite family in M. This preserves the
old proof while permitting cheaper local witnesses; it is not necessary
to find one good orientation for every input column. The Lean candidate
below expresses this span implication at the actual Bμ caller.

## Exact non-exponential reduction of all orientation choices

For served p the set of top-induced primes is conjugation-stable:
use the odd exponent o=o₀(p) in the two JetExponentBound lemmas above
(o odd from IsServed, o divides itself). The destination is a top and
induces the conjugate prime. Each conjugate pair is split and distinct
by the native marked conditions. Hence every independent choice of one
prime in each conjugate pair is a full mark. The operator at a place is
independent of the proof of mark membership, by the explicit definition.
Let A_i and B_i denote the two native scaled operators for pair i.
They preserve M by hasType_markOperator. They commute on Column by
heckeSplit_comm: column-level invariance at both places is exactly
maxCompactAt_le_columnLevel and levelSpace_anti. Scalar factors do
not change commutation. Thus (product of chosen operators)^m equals
the product of the corresponding individual m-th powers.

Put U_i=A_i^m, V_i=B_i^m. Define K_0=M, and

  K_i = U_i K_(i-1) + V_i K_(i-1) + p^J M.

Linear maps distribute over sums and preserve p^J M. Induction gives
K_i = p^J M + sum of all 2^i orientation-word images of M, so K_r=S_all.
No enumeration of 2^r words is needed: propagate submodules in
M/p^J M, merging identical actual submodule states. Commutation gives
K_(i+1) subset K_i (move the new maps past earlier words). Consequently
the final defect can never recover once a pair creates a proper image.
If each U_i M + V_i M + p^J M = M, all K_i=M and the actual marked
index exponent is ZERO, without a determinant construction.
Conversely if any such pair sum is proper, S_all lies inside it:
commute that pair to the outside of every word. Thus the zero-index
criterion is an exact equivalence, independent of pair order:

  S_all = M iff for every pair i, U_i M + V_i M + p^J M = M.

This is a new local supplier target, not a claim that the actual pair
condition holds. If M is finite generated over the local ring, it
suffices to check the combined image of U_i,V_i modulo the maximal ideal
when J>0, by Nakayama. Do NOT assume native M is finite generated;
alternatively use the exact quotient M/p^J M or prove integral
coordinate finite freeness. Do NOT replace sum of images by image of
U_i+V_i: cancellation can destroy surjectivity (e.g. U=V=I at p=2).
For nonzero costs, no additive pair-colength bound is asserted: the
native single-mark bound survives, and one may compute the actual
mixed-image determinant index on a justified finite lattice.

Dynamic choices: the previous fixed-orientation weighted profile is
valid but still charges every bad direction even if another orientation
repairs it. Merge its states only after proving common output
integrality; switch to pair-sum surjectivity as the cheaper sufficient
obligation. For any pair where it fails, backtrack to the full
mixed-image index and old weighted profile; retain original suppliers.
There are r submodule updates, not a claim of O(r) arithmetic time,
since actual rank/submodule computations and coefficient sizes matter.
No general proof-search complexity claim.

## Executed exact finite modular regression (connector JS)

The following is an exact finite-module model, NOT actual Hecke matrices.
360 cases, 540 pair updates, 1440 brute orientation product image
checks; 12 strict improvements over best single orientation, all
12 attain full combined image while no single orientation does.
No mismatches. Reproduce using the following JS:
```javascript
let seed=281121;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let cases=0, stages=0, strict=0, zero=0, checks=0;
for(const p of [2,3,5])for(const J of [1,2])for(let rep=0;rep<60;rep++){
const q=p**J, r=1+rnd(4), mod=x=>((x%q)+q)%q;
const mul=(A,B)=>A.map((row,i)=>row.map((_,j)=>mod(A[i][0]*B[0][j]+A[i][1]*B[1][j])));
const I=[[1,0],[0,1]], T=rep%2?[[rnd(q),rnd(q)],[rnd(q),rnd(q)]]:[[rnd(q),0],[0,rnd(q)]];
const pol=()=>{let a=rnd(q),b=rnd(q);return I.map((row,i)=>row.map((v,j)=>mod(a*v+b*T[i][j])))};
const powers=Array.from({length:r},()=>Array.from({length:2},()=>{let A=pol();return mul(A,A)}));
const M=new Set(Array.from({length:q*q},(_,i)=>i));const image=(A,S)=>new Set([...S].map(v=>{let x=v%q,y=Math.floor(v/q);return mod(A[0][0]*x+A[0][1]*y)+q*mod(A[1][0]*x+A[1][1]*y)}));
const sum=(S,U)=>{let out=new Set;for(const s of S)for(const u of U)out.add(mod(s%q+u%q)+q*mod(Math.floor(s/q)+Math.floor(u/q)));return out};
const eq=(S,U)=>S.size===U.size&&[...S].every(v=>U.has(v));
let K=M, products=[I];for(const [A,B] of powers){
const next=sum(image(A,K),image(B,K)); if(![...next].every(v=>K.has(v)))throw Error("monotonic");
products=products.flatMap(C=>[mul(A,C),mul(B,C)]);
let oracle=new Set([0]);for(const C of products){oracle=sum(oracle,image(C,M));checks++}if(!eq(next,oracle))throw Error("expansion");K=next;stages++}
const best=Math.max(...products.map(C=>image(C,M).size));if(K.size>best)strict++;if(K.size===M.size&&best<M.size)zero++;cases++}
console.log({cases,stages,checks,strict,zero});
```
No native Lean, rh_scan/prune/reduce/auto/frontier execution or fresh
dependency extraction here; preserve all prior graphs and axioms.
RESUME HERE: in the retained shared LocalStatement environment replay
the actual span lemma below; then ask the marked local frame owner
whether the two conjugate scaled Hecke powers have jointly full
residue image (or compute their mixed elementary-divisor budget).
HANDOFF TO: theta, prime, integration. No old math retired.
-/

open Polynomial Finset Gf Kernel Module Parameters Real Submodule

/-- All full-mark repairs and the scalar repair may be combined,
without changing the twist or the exponent beta. -/
lemma Data.IsGoodDatum.run121_fullMark_span_integral
    {P} {D : Data P} {p : ℕ} [hp : Fact p.Prime] [PadicPlace p]
    {ϑ : D.Twist} {Ψ} (H : Data.IsGoodDatum ϑ Ψ)
    (hQ : p.Coprime ϑ.levelNorm) (hs : D.IsSmallNonsplit p)
    {β : ℤ} (hβ : 2 * D.loss p - D.gain p ≤ -(β : ℝ))
    (hβ' : D.loss p - D.gain p ≤ -(β : ℝ))
    {v : D.Column}
    (hv : v ∈ Submodule.span embValRing
      {x : D.Column |
        (∃ Λ (hΛ : D.IsFullMark Λ) (u : D.Column),
          u ∈ D.integralColumns ∧
          x = ((Λ.attach.toList.map hΛ.toIsMarked.markOperator).prod ^ D.m) u) ∨
        (∃ u : D.Column, u ∈ D.integralColumns ∧
          x = (p : ℂ) ^ D.jetCeil p • u)}) :
    (p : ℂ) ^ (-β) • Bμ ϑ Ψ v ∈ integralFormsAt ⊤ 1 := by
  have k {φ : D.Column} {c : ℝ}
      (h : GaugeLe 1 (p ^ c) (D.Bμ ϑ Ψ φ)) (e : c ≤ -(β : ℝ)) :
      (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := by
    refine ⟨⟨⟩, fun g ↦ ?_⟩
    erw [weylGauge_smul]
    grw [h g, e] <;> simp [norm_p_eq_inv, rpow_neg, NeZero.one_le, NeZero.ne]
  let T := (((p : ℂ) ^ (-β) • D.Bμ ϑ Ψ).restrictScalars embValRing)
  have incl : Submodule.span embValRing
      {x : D.Column |
        (∃ Λ (hΛ : D.IsFullMark Λ) (u : D.Column),
          u ∈ D.integralColumns ∧
          x = ((Λ.attach.toList.map hΛ.toIsMarked.markOperator).prod ^ D.m) u) ∨
        (∃ u : D.Column, u ∈ D.integralColumns ∧
          x = (p : ℂ) ^ D.jetCeil p • u)} ≤
      (integralFormsAt ⊤ 1).comap T := by
    apply Submodule.span_le.2
    intro x hx
    rcases hx with ⟨Λ, hΛ, u, hu, rfl⟩ | ⟨u, hu, rfl⟩
    · exact k (H.gaugeLe_Bmu_of_isMarked hQ hu hΛ) hβ
    · exact k (H.gaugeLe_pow_jetCeil_smul hQ hu hs) hβ'
  exact incl hv

#print axioms Data.IsGoodDatum.run121_fullMark_span_integral
