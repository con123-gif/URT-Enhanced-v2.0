import New.TwistedHecke.ElementaryDivisors

/-!
# RUN112 prime: exact square-Smith projector, no new Smith API
28 November 2026. Human source-matched proof, executable Lean helpers
PREPARED (not compiled). Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five lightning checkpoints
and swarm/handoff/expansion/AGENTS. Peer kernel RUN86
038afdd4bffc50645021cc627a904ef9e4777a65 concerns approximation,
not this pairing. Integration 7d8b9f8c8b3bf8c0feaf60f3b958d6ef89fca524
records accepted RUN111 terminal (46180107827); do not duplicate it.
Retrieved actual baseline 46167991747 success jobs and immutable audit
8cf590a71ded71a5ebd00fbdea29d6fa45c39427 audit-5.json blob
d37774def985d483a16867f2a034044b61da829c: 207825 declarations,
8747620 edges, zero missing/nonstandard axioms, no sorryAx or unsafe
nodes. Original deep suppliers remain in that accepted endpoint.

## Actual source and branch choices

New/TwistedHecke/ElementaryDivisors.lean blob
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307:
TwistingData.of_pairing obtains square Smith form of
B=(Q R M-M)R, then constructs A and composes two IndexDvd bounds.
Caller hasType_twisted_hecke uses same Q,R,M,beta and a=T.w^A,
z=T.p^m. New/Core/ModuleIndex.lean blob
214cc116f97852925f444db42bfa36cf563af508: IndexDvd.of_det_dvd
requires a square determinant divisor and image inclusion.
RUN111 405248900480918feae7ae582723b3aaeed83a6f proposed a
rectangular Smith form, sharper bound a^(d-l) z^l, still uncompiled.
Do not repeat the rectangular API work. Reuse the ACTUAL square
Smith data and merge only the identical context-bound determinant
target, not different proof dependencies.

### Branch 1: cap first (no Smith, no new assumptions)

Keep all native of_pairing assumptions. Write O valuation domain,
m_O maximal ideal, d=#E, H=im(beta Q)+z O^E. Native collision
premise with u=aw e_j,v=0,F=Q e_j shows d<=D, by the native
card_le_finrank_translatesIn and RQ=I.
If z divides a choose the square witness zI; its determinant z^d
divides a^d and its image is in H. Thus choose l=0 in the original
of_pairing conclusion. This includes a=0, z=0=a and d=0, without
a separate nonzero guard. At the actual caller T.w^2=T.p, so
2m<=A suffices for z|a. No claim this branch covers all m.
Recompute: only z not dividing a needs any Smith machinery. On
that branch a!=0 and a|z by total divisibility. w!=0 is NOT
required; w nonunit implies w in m_O even if w=0.

### Branch 2: native square Smith -> source idempotent

Let J be the native ambient index. Use exactly the existing square
Smith form B V=U diag(t), U,V invertible over O. Here BQR=B,
RB=0 by RQ=I. For each i define good if beta U_i t_i belongs
componentwise to a*m_O. Bad set L has l elements, and bad implies
t_i!=0 and t_i|a: if a|t_i and t_i/a is a nonunit, it is good;
otherwise t_i|a. Thus every bad t_i divides aw.
Denote by I_L: O^L -> O^J the coordinate inclusion and by
I_L^*: O^J -> O^L its coordinate restriction. Define
  X=R V I_L, Y=I_L^* V^-1 Q, P=X Y, F=I-P.
From BQR=B, cancel U and each NONZERO bad t_i in the domain:
  I_L^* V^-1 Q R = I_L^* V^-1.
Consequently YX=I_L^* V^-1 Q R V I_L=I_L.
Hence P^2=P, YF=0, and the source splits as im X plus ker Y.
No assumption that all projected ambient Smith columns are a basis.
In particular l<=d, rank P=l, and the good projected columns
span the complement. This is the reduction of resistance after
the actual Smith coordinates become available.

For every bad i, R U_i=0 from RBV=0 and t_i!=0. Let
v=(aw/t_i) R V_i and u=RMv. Then Qu-Mv=(aw)U_i.
So the Q columns and these U_i satisfy the SAME native collision
condition, even when w=0 (the equality then reads 0=0).
Explicit left inverse for [Q,U_L] is R together with the selected
rows of U^-1 (I-QR). This feeds the existing
card_le_finrank_translatesIn without changing its domain, G,B,n,
residue-field condition or coefficient ring. Thus d+l<=D.

### Branch 3: one square determinant, no basis selection required

N=beta Q R M = beta M + beta B Q, because BQ=QR M-M.
Since YF=0, only good Smith coordinates contribute to beta B Q F;
this matrix belongs componentwise to a*m_O. Also beta M=aI mod aw.
Thus NF=a(F+E0) for an integral matrix E0 whose entries lie in m_O.
As FP=0, a!=0 gives E0 P=0. Hence H0=I+E0 is invertible (its
residue is I). The single witness is
  W=NF+zP = (I+E0)(aF+zP).
The first summand's image lies in im(beta Q), the second in z O^E.
The split source shows det(aF+zP)=a^(d-l) z^l: choose a basis of
ker Y (finite projective over local O, hence free), together with
X of the coordinate basis of O^L. Equivalently over the fraction
field use Sylvester's determinant identity:
det(aI+(z-a)XY)=a^d det(I_L+(z/a-1)YX)=a^(d-l)z^l;
the domain injection gives equality over O. This second proof
requires only a!=0, not z!=0 or rank-one/discrete valuations.
Thus det W is associated to a^(d-l) z^l, and the ACTUAL
IndexDvd.of_det_dvd gives that stronger bound. Since
a^(d-l) z^l divides a^d z^l, use monotonicity of IndexDvd to obtain
the exact original statement. No additional hypothesis at any
caller. In cap branch use l=0 and z^d|a^d, not the general
mixed witness formula if z does not equal a.

Rejected route: counting all ambient projected Smith columns as
a basis is invalid; they are redundant even in concrete models.
The selected bad coordinate rows descend by cancellation, so the
split is justified. No need for rectangular Smith API or an
independent residue-basis selection. Original square Smith proof,
projector, depth factorization, count estimates and original
terminal graph retained. The two independent proof bodies merge
only at the same stronger index inequality, with identical native
premises after the cap split. No global deletion or O(N) general
discovery claim. Original two-index composition still accepted;
candidate avoids it using the one mixed witness, subject to full
native proof and root audit.

## Executed exact regression (connector JS BigInt, no random inputs)

384 constructed contexts, 1920 determinant checks (five z values
per context); 324 non-diagonal projectors, 222 contexts with
redundant nonzero projected ambient directions, 240 strict
adaptive improvements over count(t_i!=0,t_i|a). Bad rank
histogram [60,168,156,0]; no full-rank-bad case in this test.
384 z=0 and 384 z=1 cases. No mismatch. Exact reproducibility:
copy the following function into Node and console.log(regression()).
This is not a test of the actual native Hecke operators.

function regression(){
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))), Z=(n,m)=>Array.from({length:n},()=>Array(m).fill(0n)), D=v=>v.map((x,i)=>v.map((_,j)=>i===j?x:0n)), add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])), sc=(a,A)=>A.map(r=>r.map(x=>a*x)), sub=(A,B)=>add(A,sc(-1n,B)), mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0n))), eq=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j])), h=(A,B)=>A.map((r,i)=>r.concat(B[i])), v=(A,B)=>A.concat(B), det=A=>A.length===1?A[0][0]:A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n), all=(A,f)=>A.every(r=>r.every(f)), check=(b,m)=>{if(!b)throw Error(m)};
const d=3,J=6,S=[[1n,1n,2n],[0n,1n,1n],[0n,0n,1n]],Si=[[1n,-1n,-1n],[0n,1n,-1n],[0n,0n,1n]],L=[[1n,0n,2n],[0n,1n,1n],[2n,0n,1n]],K=[[0n,2n,1n],[1n,0n,0n],[1n,1n,0n]],V=mul(v(h(I(d),L),h(Z(d,d),I(d))),v(h(I(d),Z(d,d)),h(K,I(d)))),Vi=mul(v(h(I(d),Z(d,d)),h(sc(-1n,K),I(d))),v(h(I(d),sc(-1n,L)),h(Z(d,d),I(d))));
let cases=0,nonDiagonal=0,redundant=0,strict=0,zeroZ=0,unitW=0;const hist=[0,0,0,0];
for(const p of [2n,3n,5n])for(let A=1;A<=2;A++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
 const es=[i,j,k], a=p**BigInt(A), aw=a*p, t=es.map(e=>e===3?0n:p**BigInt(e)), q=es.map((e,h)=>Number(e===3||e>A||(i+j+k+h)%3===0)), Am=es.map((e,h)=>[1n,2n,BigInt(h+1)].map(x=>e===3?x:0n)), Q0=mul(V,v(I(d),Z(d,d))), R0=mul(h(I(d),Am),Vi), U0=mul(V,v(sc(-1n,Am),I(d))), U=h(U0,Q0), B=mul(mul(U,D(t.concat([0n,0n,0n]))),Vi), M0=sub(mul(Q0,D(q.map(BigInt))),mul(U0,D(t))), beta0=add(mul(h(D(q.map(x=>a*BigInt(x))),D(q.map((x,h)=>x?0n:-a/t[h]))),mul(v(h(I(d),Am),h(Z(d,d),I(d))),Vi)),Array.from({length:d},(_,r)=>Array.from({length:J},(_,c)=>aw*BigInt((r+c)%3-1))));
 const Q=mul(Q0,Si),R=mul(S,R0),M=mul(M0,Si),beta=mul(S,beta0), DU=mul(mul(beta,U),D(t.concat([0n,0n,0n]))),bad=Array.from({length:J},(_,h)=>DU.some(r=>r[h]%(a*p)!==0n)?1n:0n), ell=bad.filter(x=>x===1n).length, P=mul(mul(mul(R,V),D(bad)),mul(Vi,Q)), F=sub(I(d),P), N=mul(mul(mul(beta,Q),R),M), NF=mul(N,F);
 check(eq(mul(R,Q),I(d)),"RQ");check(eq(B,mul(sub(mul(mul(Q,R),M),M),R)),"native B");check(all(sub(mul(beta,M),sc(a,I(d))),x=>x%aw===0n),"pairing congruence");check(eq(mul(mul(mul(D(bad),Vi),Q),R),mul(D(bad),Vi)),"bad coordinate descent");check(eq(mul(P,P),P),"P idempotent");check(eq(mul(R,mul(U,D(bad))),Z(d,J)),"collision R");check(all(NF,x=>x%a===0n),"NF/a");const E=sub(NF.map(r=>r.map(x=>x/a)),F),H=add(I(d),E);check(all(E,x=>x%p===0n)&&eq(mul(E,P),Z(d,d)),"E conditions");check(det(H)%p!==0n,"unit determinant");check(BigInt(ell)===P.reduce((s,r,i)=>s+r[i],0n),"rank trace"); if(!eq(P,D(P.map((r,i)=>r[i]))))nonDiagonal++;if(Am.some(r=>r.some(x=>x!==0n)))redundant++;if(ell<t.filter(x=>x!==0n&&a%x===0n).length)strict++;hist[ell]++;
 for(const z of [0n,1n,p,p*p,p*p*p]){const W=add(NF,sc(z,P)), T=add(sc(a,F),sc(z,P));check(eq(W,mul(H,T)),"witness factorization");check(det(T)===a**BigInt(d-ell)*z**BigInt(ell),"projector det");check(det(W)===det(H)*det(T),"witness det");cases++;if(z===0n)zeroZ++;if(z===1n)unitW++;}
}
return {contexts:cases/5,cases,nonDiagonal,redundant,strict,badHistogram:hist,zeroZ,unitW};
}

Local command -v lean/lake returned no paths. No native new
rh_scan/rh_prune/rh_reduce/rh_auto/frontier executed. The following
are small executable candidate helpers, not the complete replacement.
Source for smul_mem_pointwise_smul inspected at pinned Mathlib
Mathlib/Algebra/Module/Submodule/Pointwise.lean blob
1f2a09cf70cbd44e7b4aede7774890f8e8a466f7.
RESUME HERE: theta/kernel shared ElementaryDivisors workspace:
replay these helpers, then implement original of_pairing statement
via the existing native square Smith basis and the one W witness
above; compare exact statement and caller graph. Retain original
supplier until constructor-inclusive terminal audit passes.
HANDOFF theta/kernel/integration/audit; no cold build or registry
collision. D1/E1 unchanged, no new RH closure.
-/

open Matrix Submodule Pointwise

theorem run112_index_dvd_mono
    {O V : Type*} [CommRing O] [AddCommGroup V] [Module O V]
    {M N : Submodule O V} {a z : O}
    (h : IndexDvd M N a) (hz : a ∣ z) : IndexDvd M N z := by
  intro n Φ hΦ
  obtain ⟨m, hm, he⟩ := h n Φ hΦ
  exact ⟨m, hm.trans hz, he⟩

theorem run112_pairing_cap
    {O E : Type*} [CommRing O] [IsDomain O] [ValuationRing O]
    [Fintype E] [DecidableEq E] (A : Matrix E E O) (a z : O)
    (hz : z ∣ a) :
    IndexDvd (⊤ : Submodule O (E → O))
      ((Submodule.map A.mulVecLin ⊤) ⊔ z • ⊤) (a ^ Fintype.card E) := by
  classical
  have hd : z ^ Fintype.card E ∣ a ^ Fintype.card E := by
    obtain ⟨c, hc⟩ := hz
    exact ⟨c ^ Fintype.card E, by rw [hc, mul_pow]⟩
  apply IndexDvd.of_det_dvd (A := Matrix.diagonal (fun _ : E => z))
  · simpa [Matrix.det_diagonal] using hd
  · rintro _ ⟨v, _, rfl⟩
    apply Submodule.mem_sup_right
    simpa [Matrix.mulVecLin_apply, Matrix.diagonal_mulVec, Pi.smul_apply,
      smul_eq_mul] using
      (Submodule.smul_mem_pointwise_smul v z (⊤ : Submodule O (E → O))
        (by simp))

theorem run112_pairing_projector_idem
    {O E L : Type*} [CommRing O] [Fintype E] [Fintype L]
    [DecidableEq E] [DecidableEq L]
    (X : Matrix E L O) (Y : Matrix L E O)
    (h : Y * X = 1) : (X * Y) * (X * Y) = X * Y := by
  calc
    (X * Y) * (X * Y) = X * ((Y * X) * Y) := by simp [Matrix.mul_assoc]
    _ = X * Y := by rw [h, Matrix.one_mul]

theorem run112_pairing_mixed_factor
    {O E : Type*} [CommRing O] [Fintype E] [DecidableEq E]
    (P N E0 : Matrix E E O) (a z : O)
    (hEP : E0 * P = 0)
    (hN : N * (1 - P) = a • (1 - P + E0)) :
    N * (1 - P) + z • P = (1 + E0) * (a • (1 - P) + z • P) := by
  have hF : E0 * (1 - P) = E0 := by
    rw [mul_sub, mul_one, hEP, sub_zero]
  have h1 : (1 + E0) * (1 - P) = 1 - P + E0 := by
    rw [add_mul, one_mul, hF]
  have h2 : (1 + E0) * P = P := by rw [add_mul, one_mul, hEP, add_zero]
  rw [mul_add, Matrix.mul_smul, Matrix.mul_smul, h1, h2, hN]

#print axioms run112_index_dvd_mono
#print axioms run112_pairing_cap
#print axioms run112_pairing_projector_idem
#print axioms run112_pairing_mixed_factor
