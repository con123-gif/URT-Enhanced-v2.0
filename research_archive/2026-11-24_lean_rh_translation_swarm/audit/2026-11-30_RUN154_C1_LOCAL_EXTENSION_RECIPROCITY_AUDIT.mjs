/*
RUN154 — formal audit, 30 November 2026. One combined manager-assigned C1 intake.
Credit Alpöge, Sernau, Anthropic collaborators and Claude for native source.
Pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read mission 6369213f644dce0fd862090490e048b4723ba17e, lightning directive 915f23bed902066111065dbdf0c5c3342d15fb52, current mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, five checkpoint files, protocol, AGENTS, ledger 021216680c2d827422767917558f9952aec3c147 and spine f9a4e97ff848ae980ba0546fd0eb7bed354308e4; manager 09:15 board.
Peer inputs math/2026-11-30_RUN153_C1_LOCAL_EXTENSION_EF_ORDER.md blob 59f751a1a74e04af134968cbb0b62c81a38523d8 and specialists/finite_prime_selection/2026-11-30_C1_RECIPROCITY_MOD_ELL_GOOD_SET_DELTA.md blob 69054cf2f7eacdb50a11acd79fe340d5e2a10331.
Direct pinned source reads: LocalExtension.lean a70d3ea615228f1efb4e604097eaf828c8208aab (19–56), LocalFrobenius.lean f20dc1011ac7fc3237acf289acdb7d07c2e63dc3 (frobenius_spec), ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b (32–60, 188–317, 414–434). All 3 blob matches and 21 exact string anchors independently checked in connector before writing; source matching not kernel replay.
Native baseline jobs: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 all 9 jobs completed success. Direct RUN132 job 141439291679 log line 2026-11-29T18:24:03.9801106Z ==> job rh-compact-run132-rank-parser-20261129: PASS (1485.24s). Not a new candidate build.

A. AGREE with LocalExtension clauses, with exact scope.
Let O,P be the valuation rings of k,k' for the SAME valuation A. The integral finite extension construction, Noetherian/DVR input, torsion-free P over O and fraction-field rank d are essential: P is finite free rank d over O, as used by the native quotient/tensor equivalence and finBasis. Hence P/xP ≅ (O/xO)^d as O-modules. At x=uniformizer pi, finite cardinal comparison gives q'^e=q^d. The native hc is formulated with Nat.card, including x=0; do not infer finiteness for x=0. The source's final public quotient clause is for natural n, not arbitrary x; arbitrary x is internal hc. Residue extension gives q'=q^f; q>1 and d=V.index imply ef=index. Both uniformizers have value <1, and v(pi) nonzero, so e>0. For x in Omega^× and r=ord_k(x)=a/n, n>0, the two exact uniformizer comparisons give n ord_k'(x)=ea; divide in Q, not in a coefficient residue ring.
For I≤V, arithmetic Frobenius sigma for k and sigma' for k' satisfy (sigma^f)^(-1)sigma'∈I by the same q^f residue action, so sigma^f∈V. Right-factor inertia disappears from LEFT cosets gV, and sigma^n V=sigma^(n mod f)V. The finite union of these cosets is closed since V open (quotient finite discrete); contains the dense products sigma^n i by frobenius_spec, so covers Γ. Thus V.index≤f and ef=index>0 give e=1. No normality of V required; never use quotient-group multiplication. Finite-model nonnormal subgroups are controls for coset combinatorics, not models of local fields or their inertia. Retain all original field/algebra/tower, finite dimensional, DVR, residue and profinite hypotheses. This pays two clauses for the actual exists_ordRat_eq_intCast bridge; does not re-prove frobenius_spec or DVR foundations.

B. AGREE with reciprocity_mod_ell 279–317 and actual good-set caller 426–434, conditional on Artin.
Let kappa be l-killed, A=O*kappa(tau) ⊆ M[l], finite F_l vector space. Extend F_l basis coordinates from A to M[l] via a vector-space complement, then identify F_l additively with mu_l by one primitive root. No O-linearity of coordinates is assumed; no extension to all M is needed in the human route since every kappa value lies in M[l]. On cyclotomic kernel H_K, kappa is additive since the twist acts trivially on l-torsion. Finite Hilbert 90 is legitimate: each coordinate homomorphism has open normal kernel, and its finite quotient acts trivially on mu_l since K contains mu_l. Its coboundary r_i yields y_i=r_i^l fixed by H_K. The H alternative at each place off l,q either kills x on decomposition, or implies kappa kills inertia over K: the latter fixes mu_N, l is a unit at the place, and the place avoids T. In that branch y_i/r_i^l=1 and inertia fixes r_i. Use the original artin_law_component with exactly same q,B,phi,a,x, all lifts s_u and m=l, giving integer m_i(u)=ord_Q,B(s_u y_i) and R_i D=0, D=2(a^e−1)x(phi)≠0, R_i=Σ_u w(u)m_i(u), w(u)=u^e psi(u). Do not infer the integer order or Artin conclusion from Hilbert 90 alone.
Choose pi^l=q (rational normalized order 1/l). At B, tau fixes q and s_u(y_i), and tau pi/pi=zeta^j for one common j. The normalized unit v=s_u(r_i)/pi^{m_i(u)} is a unit also for negative integer m_i(u). Its inertia quotient is both principal and l-torsion, hence 1 since q≠l. Thus tau(s_u r_i)/(s_u r_i)=zeta^{j m_i(u)}. The same quotient by Hilbert 90 and cocycle conjugation equals s_u(L_i(chi'(s_u)^(-1)kappa(tau))). This value lies in mu_l and s_u acts there by u, giving j m_i(u)=u b_i^*(chi'(s_u)^(-1)kappa(tau)) in F_l. Reassemble the original basis to get w(u) Σ_i j m_i(u)b_i=kappa(tau), since chi'=cyc^{e+1}psi acts on A as u*w(u). Only multiply by w, no cancellation of j or division by valuations. j=0 already forces kappa(tau)=0.
For each i, R_iD=0 with D≠0 implies R_i nonunit and in maximal ideal m_O. Sum F over the entire unit group: t kappa(tau)=Σ_i R_i(j b_i)∈m_O A, t=phi(Nl) a unit by exact native hypothesis. Hence kappa(tau)=c kappa(tau) with c∈m_O (A cyclic). The unit 1−c kills only zero; therefore kappa(tau)=0. Works for ramified O, no assumption O/l a field, no cancellation of j. Equivalently use native t−c unit. At the good-set caller W and not v(q,z) force the Frobenius value nonzero at the same place; the existing scalar guard makes D≠0. The away-q alternatives and existing off-support vanishing transport to Y(T), then J(T). Keep all places, all inertia elements, the same z, q and twist, totient-unit, original H, and distinct x and kappa twists.
First unpaid deep supplier: artin_law_component 233–271, especially the local annihilation at l (250–256), real-place factor 2 and off-support alternatives (257–271). Keep as named conditional input, no proof of Artin reciprocity by this audit.

Adaptive route: start at exact order scaling and coset payment; share existing uniformizer/frobenius_spec rather than import larger unramified theorem, backtrack from quotient-group and nonfree rank-only shortcut. Recompute remaining obligation: finite-prime reciprocity. Reuse accepted local root rigidity, shift to one normalized unit for all basis coordinates, preserve H and Artin as shared supplier. Reject j division, missing u, field assumption and totient cancellation without unit. Actual root ledger stays open; neither native pruning nor native Lean available in this execution; no duplicate dispatch. No actual graph cut, source deletion, new axiom evidence, or general O(N) discovery claim.

Independent exact finite regression executed in JS isolate: {"freeQuotient":108,"orderScaling":13908,"cosetSurjections":9078,"nonnormalSurjections":3732,"missingDensityControls":8057,"missingInertiaControls":10202,"nonfreeControls":15,"coordinateIdentities":5652,"weightedSumIdentities":414,"nonunitAnnihilator":360,"cyclicNakayama":1806,"zeroJControls":15,"missingCyclotomicFactorControls":2412,"nonunitTotientControls":15,"basisExtensions":208}.
Run node on this file to reproduce; tests are arithmetic/finite-group/finite-ring controls only, not validation of classical Artin/Hilbert 90, p-adic fields, source theorem elaboration, or proof completeness. The orderScaling counter checks only integer distributivity/cross multiplication. The local-ring weight model is not a global character construction.
RESUME HERE: editor can substitute the two scoped audited results at existing C1 callers; audit lane next independently examines the translator/finite-prime artin_law_component 233–271 split when available, preserving all above premises. No ledger or canonical spine edit.
Verdict: AGREE scoped human derivations; PARTIAL complete independent RH reconstruction.
*/

function regress(){
 const c={freeQuotient:0,orderScaling:0,cosetSurjections:0,nonnormalSurjections:0,missingDensityControls:0,missingInertiaControls:0,nonfreeControls:0,coordinateIdentities:0,weightedSumIdentities:0,nonunitAnnihilator:0,cyclicNakayama:0,zeroJControls:0,missingCyclotomicFactorControls:0,nonunitTotientControls:0,basisExtensions:0};
 const ck=(b,k)=>{if(!b)throw Error(k);c[k]++};
 const mod=(a,p)=>((a%p)+p)%p;
 for(const p of [2,3,5])for(let k=1;k<=3;k++)for(let a=0;a<=k;a++){
   const n=p**k,x=p**a;const image=new Set(Array.from({length:n},(_,i)=>i*x%n));
   for(let d=1;d<=4;d++)ck((n/image.size)**d===p**(a*d),"freeQuotient");
   if(k>1&&a>0)ck(p!==p**(a*2),"nonfreeControls");
 }
 // Integer cross-multiplication only, not a test of valuations on algebraic fields.
 for(let e=1;e<=12;e++)for(let n=1;n<=19;n++)for(let a=-30;a<=30;a++)ck((e*a)*n===e*(a*n),"orderScaling");
 // D_n: (0,a) rotations, (1,a) reflections; enumerate all subgroups.
 for(let n=2;n<=14;n++){
  const G=Array.from({length:2*n},(_,i)=>i),mul=(a,b)=>((Math.floor(a/n)+Math.floor(b/n))%2)*n+mod(a%n+(a<n?1:-1)*(b%n),n);
  const sub=[];for(let d=1;d<=n;d++)if(n%d===0){const H=G.filter(g=>g<n&&g%d===0);sub.push(H);for(let r=0;r<d;r++)sub.push([...H,...G.filter(g=>g>=n&&(g-n)%d===r)])}
  for(const V of sub){const vs=new Set(V),cos=g=>Math.min(...V.map(v=>mul(g,v))),index=new Set(G.map(cos)).size;
   const normal=G.every(g=>V.every(v=>vs.has(mul(mul(g,v),G.find(h=>mul(g,h)===0)))));
   for(const I of sub){const contained=I.every(i=>vs.has(i));
    for(const sigma of G){let powers=[0],u=sigma;while(u!==0){powers.push(u);u=mul(u,sigma)}
     const dense=new Set(powers.flatMap(g=>I.map(i=>mul(g,i)))).size===G.length;
     const f=powers.slice(1).findIndex(x=>vs.has(x))+1||powers.length;
     if(contained&&dense){for(let r=1;r<=3;r++){const F=f*r;ck(new Set(Array.from({length:F},(_,j)=>cos(powers[j%powers.length]))).size===index,"cosetSurjections");if(!normal)ck(true,"nonnormalSurjections")}}
     if(contained&&!dense&&f<index)ck(true,"missingDensityControls");
     if(!contained&&dense&&f<index)ck(true,"missingInertiaControls");
    }
   }
  }
 }
 // F_l[t]/t^2 models a local ring with nonfield O/l. Weights below are arbitrary
 // units, not claimed to arise from actual global Dirichlet characters.
 for(const l of [2,3,5,7,11]){
   const ring=Array.from({length:l*l},(_,i)=>[i%l,Math.floor(i/l)]);
   const add=(a,b)=>[mod(a[0]+b[0],l),mod(a[1]+b[1],l)],mul=(a,b)=>[mod(a[0]*b[0],l),mod(a[0]*b[1]+a[1]*b[0],l)],sc=(n,a)=>[mod(n*a[0],l),mod(n*a[1],l)],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],zero=[0,0];
   const inv=a=>{const b=ring.find(b=>eq(mul(a,b),[1,0]));if(!b)throw Error("inverse");return b};
   for(const D of ring.filter(a=>!eq(a,zero)))for(const R of ring)if(eq(mul(R,D),zero))ck(R[0]===0,"nonunitAnnihilator");
   for(const k of ring.filter(a=>!eq(a,zero)))for(const c0 of ring.filter(a=>a[0]===0))ck(!eq(k,mul(c0,k)),"cyclicNakayama");
   // Extend the coordinate on the radical line to F_l^2; many choices.
   for(let h=0;h<l;h++)for(let y=0;y<l;y++)ck(mod(h*0+y,l)===y,"basisExtensions");
   for(const k of [[1,0],[0,1],[1,1]]) {
     const full=k[0]!==0,basis=full?[[1,0],[0,1]]:[[0,1]],coords=a=>full?a:[a[1]];
     const build=v=>v.reduce((z,a,i)=>add(z,sc(a,basis[i])),zero);
     const units=Array.from({length:l-1},(_,i)=>i+1);
     for(let e=0;e<=5;e++)for(let j=1;j<l;j++){
       let R=basis.map(()=>zero);
       for(const u of units){
         const w=[mod(u**e,l),mod(e*u,l)],chi=sc(u,w);
         const v=sc(u,mul(inv(chi),k)),m=coords(v).map(a=>mod(a*inv([j,0])[0],l)-l);
         ck(eq(build(m.map(a=>j*a)),v),"coordinateIdentities");
         ck(eq(mul(w,build(m.map(a=>j*a))),k),"coordinateIdentities");
         if(u!==1)ck(!eq(mul(w,sc(inv([u,0])[0],build(m.map(a=>j*a)))),k),"missingCyclotomicFactorControls");
         R=R.map((a,i)=>add(a,sc(m[i],w)));
       }
       ck(eq(R.reduce((z,a,i)=>add(z,mul(a,sc(j,basis[i]))),zero),sc(l-1,k)),"weightedSumIdentities");
     }
     ck(!eq(build(basis.map(()=>0)),k),"zeroJControls");
     ck(eq(sc(l,k),zero),"nonunitTotientControls");
   }
 }
 return c;
}
console.log(JSON.stringify(regress(),null,2));
