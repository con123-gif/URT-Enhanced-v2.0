/*
RUN155 — C1 combined Artin component audit, 30 November 2026.
AGREE (scoped human derivation), PARTIAL (RH). Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the original proof.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager 10:12 board 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697, current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger f7054ddac31dbd2a37422135f112e13960862c8d, spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1. Pinned mission revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52, all five URT checkpoints, protocol, AGENTS and handoff consulted.
Peer inputs math/2026-11-30_RUN154_C1_ARTIN_COMPONENT_DESCENT.md (db6f412e4204284f35af98a556d3d5f3f46c0ef0), specialists/finite_prime_selection/2026-11-30_C1_ARTIN_PRINCIPAL_IDELE_SUM_DELTA.md (008cb325527f8ea04d8623789c9ca94caaabb1bd).
Direct source blob and anchor checks in connector: 3 blobs / 22 anchors, exact matches:
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b (15 anchors)
Lib/ClassField/Global/Avatars.lean dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa (4 anchors)
Lib/ClassField/Global/ArtinReciprocity.lean 72cbcb94dd0762e91178fe6c0d04acb0e642414b (3 anchors)
ComponentBound 188–203, 220–271, 273–317 and Avatars 80–100, ArtinReciprocity 117–124 control the seam.

MANUSCRIPT-READY SINGLE CALLER ARGUMENT:
Retain the full artin_law_component context: N,m nonzero, l,q prime, original O and x in component with inverse-beta cocycle and vanishing Z, beta=cyc^e psi, m*x(g)=0 for EVERY g; a prime to l, a=1 mod N, B over q, actual Frobenius phi, q=1 mod Nm, y fixed by G=Gal(Omega/Q(mu_Nm)), all-place H and section s of cycCharMod_Nm. Put K=Q(mu_Nm), d=2(a^e-1). The split q implies D_B <= G; hence the transported places B_u=s_u^(-1)B have local degree one over Q, using the same rational q-place. Descend y to K. By ramification_in_tower, ord_Q,B(s_u y)=ord_K,B_u(y)=ord_wu(y)=k_u in Z, not merely Q. The w_u exhaust the q-places bijectively: the cyclotomic quotient acts simply transitively on split primes; for two lifts with the same restricted place, transport by G and use D_B<=G, forcing equal cyclotomic values. This includes all units, and does not presume s is a group homomorphism or s(1)=1.

For all m-killed values the beta action and its inverse are trivial on G, so x|G is additive and locally constant. At A above l, g in D_A intersect G, the original inertia supplier gives delta in I_A with beta(delta)=a^e. Use A0=delta^(-1), B0=g; the commutator (A0 B0)^(-1)(B0 A0) is in the original local vanishing set. Its cyclotomic component is trivial because the cyclotomic quotient is abelian (the a congruence is needed for the inertia supplier, not for this commutator fact). Cocycle expansion/Sah gives (beta(delta)-1)x(g)=(beta(g)^(-1)-1)x(delta^(-1))=0 by the m-torsion action. Thus (a^e-1)x(g)=0. Do not infer x(g)=0. Away from l, the relative inertia group lies in the off-l component vanishing set because G fixes mu_N. Consequently f=d*x|G kills every relative inertia group, and all decomposition groups above l. For real-place conjugation c in G, c^2=1 gives 2x(c)=0, hence f(c)=0. The factor 2 needs no invertibility; retain it (not a claim it is minimal for the actual component). Complex places contribute trivially. The image of f is finite: a continuous map from compact G to discrete target is finite, and the kernel of this homomorphism is open normal. It is killed by m. Thus f factors through the Galois group of a finite abelian extension of K. This direct finite quotient is only a human simplification of the native Q/Z-character separation; that separation remains selected natively.

By classical local reciprocity for that finite abelian extension (units map into inertia, uniformizers into arithmetic Frobenius when unramified) and global reciprocity on a principal FULL idele, 0=sum_w ord_w(y) f(Frob_w), with finitely many nonzero terms, including possibly negative orders; archimedean terms vanish as above. For w not above q, above l use local annihilation; otherwise H at a lift A either kills the entire decomposition group by x or gives y/r^m a unit, r fixed by relative inertia. The latter implies ord_K,A(r) is an INTEGER by ordRat_int_of_inertia_fixed (or finite unramified valuation normalization). Thus ord_w(y)=m ord_K,A(r), and m*f=0 annihilates it. Do NOT assume r descends to K, or is already in K_w; no cancellation by m in the coefficient ring. If q=l, the q-terms also vanish by L, harmless. This is exactly the support payment in Avatars 80–100; H is not weakened.
At w_u the same Frobenius is phi_u=s_u^(-1) phi s_u, in G, residue degree one. Cocycle expansion yields x(phi_u)=beta(s_u)x(phi) because the phi action fixes every m-killed value including x(s_u). Then the original cycPowDirichlet_smul and hs replace beta(s_u) by u^e psi(u) on x(phi), the POSITIVE weight. Consequently
    0 = sum_u k_u f(phi_u)
      = (sum_u k_u u^e psi(u)) * [2(a^e-1)x(phi)].
This is the exact original conclusion. No division by 2, m, a^e-1, character sums or nonunits. No RH premise. Retain the exact two callers (reciprocity_mod_ell and nsmul_component_eq_zero), not an extra wrapper.
The underlying classical reciprocity statements are scoped citations, not proved by the finite regression; the actual source also retains exists_inertia_cycPowDirichlet_eq, ordRat_int_of_inertia_fixed, ramification_in_tower, the exact component and cyclotomic action. First still-unpaid local input at the chosen seam: exists_inertia_cycPowDirichlet_eq, ComponentBound 220–226 (translator assigned). No duplicate translation here.

Adaptive route: use existing split-place order supplier; recompute to L and reuse the exact inverse-inertia cocycle; reject stronger x=0 and inverse weight. Merge f/chi states at the same G and same x; propagate inertia annihilation to all finite terms. Recompute off-support using H and prior integer-order supplier instead of imposing global ramification assumptions. Reject fractional orders and cancellation of the factor 2. No actual terminal dependency retirement: native Q/Z separation and all shared hypotheses stay. No local lean/lake available (checked); no new native dispatch or source deletion. Native job lists directly rechecked RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: all 9 jobs completed success; these are baseline receipts only. No new kernel axiom claim. No general O(N) discovery claim.

Executed independent exact finite arithmetic/affine group regression in JS isolate:
{"sahIdentity":26766,"localAnnihilator":5774,"positiveConjugation":26766,"inverseWeightControls":16352,"realFactor":319,"halvingControls":55,"offSupport":1881,"fractionalOrderControls":1436,"weightedAssembly":133602}
These are checks of algebraic identities and countermodels to unjustified shortcuts, not models of number fields or proof of class field theory. In particular halving controls show factor two cannot be dropped on the basis of order-two plus m-torsion alone; no claim of a counterexample to the actual component with all its hypotheses. Fractional order controls illustrate why integer-order premise matters; not a counterexample to inertia-fixed integrality. Reproduce: node this file.
RESUME HERE: editor may replace the one artin_law_component placeholder by the merged argument, conditional on the original inertia supplier and scoped class field theory; keep all source and axioms. Audit translator's next exact 220–226 inertia-character supplier when available, coordinated by manager.
*/

function regression(){
 const counts={sahIdentity:0,localAnnihilator:0,positiveConjugation:0,inverseWeightControls:0,realFactor:0,halvingControls:0,offSupport:0,fractionalOrderControls:0,weightedAssembly:0};
 const ck=(v,k)=>{if(!v)throw Error(k);counts[k]++};
 for(let m=2;m<=20;m++){
  const mod=x=>((x%m)+m)%m, units=Array.from({length:m},(_,i)=>i).filter(i=>Array.from({length:m},(_,j)=>j).some(j=>mod(i*j)===1)), inv=a=>units.find(b=>mod(a*b)===1);
  // Affine group, cocycle x(t,b)=t, inverse-character action b.
  const mul=([t,b],[u,c])=>[mod(t+b*u),mod(b*c)];
  const inverse=([t,b])=>[mod(-inv(b)*t),inv(b)];
  for(const b of units)for(let t=0;t<m;t++)for(let z=0;z<m;z++){
   const delta=[t,b], g=[z,1], A=inverse(delta), B=g, AB=mul(A,B), BA=mul(B,A), comm=mul(inverse(AB),BA);
   const defect=mod((inv(b)-1)*z);
   ck(mod(comm[0]*AB[1]+defect)===0,"sahIdentity");
   if(comm[0]===0)ck(defect===0,"localAnnihilator");
   const conj=mul(mul(inverse(delta),g),delta);
   ck(conj[0]===mod(inv(b)*z),"positiveConjugation");
   if(conj[0]!==mod(b*z))counts.inverseWeightControls++;
  }
  for(let z=0;z<m;z++)if(mod(2*z)===0){
   for(let a=0;a<m;a++){
    ck(mod(2*(a-1)*z)===0,"realFactor");
    if(mod((a-1)*z)!==0)counts.halvingControls++;
   }
  }
  for(let r=-4;r<=4;r++)for(let f=0;f<m;f++){
   ck(mod(m*r*f)===0,"offSupport");
   // r/m could occur for ramified roots, not for inertia-fixed units.
   if(mod(r*f)!==0)counts.fractionalOrderControls++;
  }
  for(const u of units)for(const v of units)for(let D=0;D<m;D++)for(let k=-3;k<=3;k++){
   // Signed valuations, same positive character and common D.
   const j=mod(-k*u*inv(v));
   ck(mod(k*mod(u*D)+j*mod(v*D))===mod((k*u+j*v)*D)&&mod((k*u+j*v)*D)===0,"weightedAssembly");
  }
 }
 if(!counts.inverseWeightControls||!counts.halvingControls||!counts.fractionalOrderControls)throw Error("missing negative controls");
 return counts;
}
console.log(JSON.stringify(regression(),null,2));
