import URTFiniteMeanTrace
import Lean

/-!
# RUN126 — actual B4 phase adapter and elementary split lift

29 November 2026. HUMAN SOURCE-MATCHED support proof and elementary
generator lift; Lean adapter PREPARED, not compiled. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Read sprint mission
1bcc460bf4a9049ab7897dba26b610ab463236ec, current spine
b55b97803890ff1bc33b99f66d3b693350c1d753, current ledger, relevant
human archive, five URT checkpoints, AGENTS/SWARM/HANDOFF/EXPANSION and
continuity/state/protocol excerpts. Preserve RUN109, older-family
confluence and RUN132 staging. Actual jobs of 46167991747,
46222270569 and 46232195227 all completed successfully; finite mean
status 67073eccd58c0baa4dc73459f75ef1b10b9d86d3 returncode 0;
confluence status 9e0f7f8ddd15c7af360d72208e82dfc23bee423b returncode
0. No new terminal graph or claimed native replay.

Actual edge: RUN124, RUN125 -> RUN121 conditional hNorm -> native
Fits.exists_translate_finrank_comap_le_run110 line 290 -> accepted
B4 spread, and preferred RUN131 rank draft. Keep same S,T,P,F,i,
section and both residual levels; no alternative manuscript.
GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610:
exists_toPlaces_eq 76–88, mem_latStabilizer_iff 96–97,
reduction_eq_iff 235–238, psi_simpleRootSum_eq_unipotentChar 240–243.
TopFloor.lean 9762970967aef90b3a4e025b7f2891d892c70111 lines 23–51.
Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 115–124.
The forward support lift below reuses the already compiled RUN117
pointwise proof (same lift and congruence argument), not its trace
division. Thus no column positivity is needed. The reverse is direct
phase_eq, and unit modulus follows from norm_selfDualChar. The
result is exactly the pointwise support/phase junction of hNorm.

MANUSCRIPT DELTA (RUN125 section 2, no new variant):
For R=Ô E let e be the idempotent of the union of chosen places.
e star(e)=0 since chosen places are disjoint from their stars.
Write J for the symmetric star-fixed invertible native split Gram,
and E_ab for a matrix unit with level(a)<level(b). For a coefficient
t in R, put X=e t E_ab, Z=J^(-1) X† J. Then X²=Z²=XZ=ZX=0
(the cross products have factor e star(e)). J conjugation reverses
the block levels after transpose, so Z remains strictly block-upper.
Consequently the elementary lift is just
    U=I+X-Z,   U^(-1)=I-X+Z.
Indeed U† J U=J: J^(-1) U† J=I+Z-X=U^(-1).
Both U and inverse are integral, and U is in besselU. At each chosen
place star(e) reduces to zero, so U reduces to I+reduceAt(t) E_ab.
Choose t simultaneously via exists_reduceAboveG_eq with prescribed
false coordinates and arbitrary (e.g. zero) true coordinates.
The construction uses only rank-one nilpotence, not a general
nilpotent matrix inverse, global GL lift, or Haar mass.

Every finite block-unitriangular matrix is a product of these
elementary matrices: order columns by increasing block level
(arbitrary within a block). For column b, each entry c in a strictly
earlier block row a is cleared by left multiplication by I-c E_ab.
Row b has zero in every earlier column and value 1 in column b,
so this leaves cleared columns unchanged and clears exactly the
desired entry in column b. Repeat, obtaining identity. Reverse the
operations to recover the original matrix. This argument works
componentwise on the full finite product (take coefficients zero
at other chosen factors, CRT simultaneously). Hence the image of
integral besselU contains the full product of finite block-upper
unitriangular groups; the reverse inclusion is entrywise from
mem_besselU. No chart cardinality theorem is needed.
Native anchors: Lib/DiscreteSeries/Bruhat/FloorGroups.lean
ec03810781f335ba1c19f6b818b015f6d4014bac (oppositeIndex_spec,
splitGram_eq_ite_oppositeIndex, unipotentBelow_eq_besselU);
Lib/Adelic/Adeles/AdeleIdempotent.lean
75ea801248b2b6881ee3c19233d6d7f06ce5f60f (idem, reduceAt_idem,
star_idem); LevelBridge.lean e2d344c09aa5a8da8707dc49b49f407005ddc487
(isUnimodular_latMiddle, intGL_map_reduceAboveG);
CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18
(exists_reduceAboveG_eq); EichlerFlag.lean
3da2606a049a092719b779802cb8ead3af7141ce (latMiddleGram).
This is a simpler implementation of the SAME RUN125 lift, not
a second selected proof path. Keep RUN125 conductor and nonzero
middle pairing uvN, RUN122 correlation and RUN115 count unchanged.

Adaptive choice: initial full-matrix lift required a general
nilpotent series and inverse-adjoint transport. Backtrack to
elementary generators; each square and cross product now vanishes.
After this deduction remaining native tasks are elementary
generation/lift with source matrix definitions, CRT character
transport, and the finite norm count. The phase bridge below
exposes the common exact caller context now, rather than building
another standalone finite norm variant. No general O(N) proof
discovery or dependency retirement claim.

Executed exact JS finite split-model regression (not a Lean test):
144 matrices, 1951 nonidentity elementary lifts, q=2,3,5,7,
r=1,2,3, m=2,3,4, four deterministic samples per configuration.
For each elementary step independently checked dual shape and
B^t J A=J, and both full elimination and reconstruction. Reproduce:
```js
const mod=(a,q)=>((a%q)+q)%q; let seed=126;
const rnd=q=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%q};
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const tr=a=>a[0].map((_,j)=>a.map(row=>row[j]));
const mul=(a,b,q)=>a.map(row=>b[0].map((_,j)=>mod(row.reduce((s,x,k)=>s+x*b[k][j],0),q)));
const eq=(a,b)=>a.every((row,i)=>row.every((x,j)=>x===b[i][j]));
const norm=(a,q)=>a.map(row=>row.map(x=>mod(x,q)));
let mats=0,gens=0;
for(const q of [2,3,5,7])for(const r of [1,2,3])for(const m of [2,3,4]){
 let n=m+2*r,I=eye(n),J=eye(n),K=eye(n),z=r+m-1;
 for(let j=0;j<r;j++){
  J[j][j]=J[n-1-j][n-1-j]=0;K[j][j]=K[n-1-j][n-1-j]=0;
  J[j][n-1-j]=J[n-1-j][j]=K[j][n-1-j]=K[n-1-j][j]=1
 }
 J[r][r]=0;J[r][z]=J[z][r]=-1;J[z][z]=-11;
 K[r][r]=11;K[r][z]=K[z][r]=-1;K[z][z]=0;
 J=norm(J,q);K=norm(K,q);if(!eq(mul(J,K,q),I))throw Error("Gram");
 let levels=Array.from({length:n},(_,j)=>j<r?j:j<r+m?r:j-m+1);
 for(let t=0;t<4;t++){
  let A=I.map((row,i)=>row.map((x,j)=>levels[i]<levels[j]?rnd(q):x)),B=A.map(row=>row.slice()),Q=I;
  for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(levels[i]<levels[j]&&B[i][j]){
   let c=B[i][j],E=eye(n),Ei=eye(n);E[i][j]=c;Ei[i][j]=mod(-c,q);
   let dual=mul(mul(K,tr(Ei),q),J,q);
   if(!eq(mul(mul(tr(dual),J,q),E,q),J))throw Error("unitary split");
   if(!dual.every((row,a)=>row.every((x,b)=>levels[a]<levels[b]||x===I[a][b])))throw Error("dual shape");
   B=mul(Ei,B,q);Q=mul(Q,E,q);gens++
  }
  if(!eq(B,I)||!eq(Q,A))throw Error("elimination");mats++
 }
}
if(mats!==144||gens!==1951)throw Error("count");
```
No actual native compilation or terminal graph performed this run.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Module Classical Complex EuclideanSpace Finset Fint Fintype
  InnerProductSpace Matrix MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling

variable {E} [Field E] [CMType E] {𝔰} (S : Filling E 𝔰) [S.IsAdmissible]
variable [WeilData E] {T : Finset (FinPlace E)} [T.StarStable]
  [P : IntegralPlace (LocProd T)] {F} [hF : S.IsFillingLevel T F]
  [Fact (↑S.gIdele⁻¹ ∈ integralOff T)]

/-- The phase equals the exact native character on a unipotent lift
of the same reduction. This is a source-matched candidate. -/
lemma urt_phase_eq_of_besselU_lift (k l : S.latStabilizer)
    (hu : k.1 ∈ besselU) (hr : S.reduction k = S.reduction l) :
    phase F.g (S.toPlaces T l) = S.unipotentChar k := by
  rw [phase_eq (hu.map_mem_unitriangularOn _) ((hF.reduction_eq_iff k l).1 hr)]
  exact hF.psi_simpleRootSum_eq_unipotentChar (mem_latStabilizer_iff.1 k.2).1

/-- Exact support of the finite phase, independent of amplitude or column
dimension; target at the actual hNorm interface. -/
lemma urt_phase_ne_zero_iff_reducedImage_besselU (l : S.latStabilizer) :
    phase F.g (S.toPlaces T l) ≠ 0 ↔ S.reduction l ∈ S.reducedImage besselU := by
  constructor
  · intro h
    obtain ⟨u, b, e⟩ := exists_besselU_of_phase_ne_zero h
    obtain ⟨k, r, o⟩ := exists_toPlaces_eq (S := S) (T := T) u
    rw [← r] at b e
    lift k to S.latStabilizer using mem_latStabilizer_iff.2 ⟨o.1, by
      simpa using div_mem (mem_latStabilizer_iff.1 l.2).2
        (unitaryLevel_le_unitaryLevel_one e)⟩
    exact ⟨k, o.2.1 b, (hF.reduction_eq_iff k l).2 e⟩
  · rintro ⟨k, b, e⟩
    rw [S.urt_phase_eq_of_besselU_lift k l b e]
    intro hz
    have hn : ‖S.unipotentChar k‖ = 1 := by simp [unipotentChar]
    rw [hz, norm_zero] at hn
    exact zero_ne_one hn

end Filling

open Lean in
run_cmd do
  for n in #[``Filling.urt_phase_eq_of_besselU_lift,
      ``Filling.urt_phase_ne_zero_iff_reducedImage_besselU] do
    let a ← getConstInfo n
    let some v := a.value? (allowOpaque := true) | throwError "missing proof"
    unless !v.getUsedConstants.contains ``Filling.re_trace_besselS_le do
      throwError "URT phase bridge circular direct dependency"
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "URT phase bridge unexpected axiom"
  logInfo "URT_PHASE_ADAPTER_GUARDS_OK"

#print axioms Filling.urt_phase_eq_of_besselU_lift
#print axioms Filling.urt_phase_ne_zero_iff_reducedImage_besselU

/- HANDOFF editor/integration: use the elementary lift paragraph to
simplify RUN125 section 2 at the same live B4 caller. Other suppliers
remain open. RESUME HERE: compile this exact support adapter in the
existing authenticated URTFiniteMeanTrace workspace (not a cold build);
then prove the elementary reducedImage equality at this interface
using the explicit square-zero generator lift and generation above.
The finite hNorm and unconditional original-type trace remain OPEN.
No canonical file, existing evidence, schedule or workflow modified. -/
