# C2 — generic kernel detection and the exact singleton receiver
1 December 2026, 00:38 GMT cycle. Human source-matched proof of the generic-section and receiver implications, **conditional on the original finite-flat and full-structure suppliers and the common-parameter theorem**. Independent audit pending; no native retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board a35585bd64584f8f67b204b25a61cd06ace614ca (00:12); spine 1ad4446afc188f979f286faa7d3cd286f097738a; ledger 5d73ebf663dc9832cb7831c62645d67bacb0539e. Read pinned sprint/URT/lane-6 directives, five URT checkpoints and swarm/queue/expansion protocols plus root AGENTS. The board assigns this lane KernelReduction 20–55,90–102,204–226; independent formal audit owns 147–200, so do not self-audit the previous localized ideal proof. Reuse [that proof](2026-11-30_C2_COMMON_PARAMETER_LOCAL_IDEAL_EQUALITY.md), blob 5d4a719904a890b829ef99d82dc8616f6e6ea62a. Do not add a second common parameter.

## 1. One generic detection argument (actual cartier and both kernel factorization callers)

Pinned compact source paths relative to grh-compact/src/:
- Lib/Shimura/CongruenceRelation/KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9, 22–42 (cartier), 44–54 (ker_factors_of_points), 59–67 (good-prime arithmetic), 90–101 (ker_factors_of_torsionPoint), 204–226 (receiver).
- Lib/Shimura/AbelianScheme/KernelRing.lean af38bbcbedf6335a11577c22051bed923e8e4a26, 152–160 (finite flat closed kernel by pullback of zero section).
- Lib/Shimura/Uniformisation/ThetaCoords.lean b0e264cee20e4bc9c79c486b2a7fdceefec16e97, 55–77 (nonzero scalar isogeny; all complex torsion).
- Lib/Shimura/Uniformisation/HolomorphicFamily.lean eaa6bde4656b02bb0307bedc120a6885de21457b, 37–44 (generic restriction).
- Lib/Shimura/AbelianScheme/ThetaFamily.lean bd3ea7d6355f81c816e7811596193b0a27612b99, 135–149 (dimension/signature), 252–263 (FullStructure).
- Lib/Shimura/CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159, 41–43 and 75–80 (two live consumers), 84–112 (weighted fibres).

For cartier keep V embedded in an algebraically closed characteristic-zero field K, S finite flat over V, and the monomorphism Spec S into the original commutative group scheme stable under the ternary operation x-y+z on ALL test schemes. Flatness gives S→S_K injective. If S_K≠0, choose a K-point e. The ternary operation defines a group law x+y-e on Spec S_K, inverse 2e-x, identity e: it factors on all tests, hence as scheme morphisms by Yoneda, and the identities follow by the monomorphism. The case S_K=0 forces S=0 and is vacuous.

Write H=S_K, ε:H→K the counit, Δ:H→H⊗H its comultiplication. The finite-dimensional commutative K-algebra H is a product of Artinian local K-algebras. At the identity factor, if its maximal ideal m is nonzero, m/m²≠0 by Nakayama; a nonzero linear functional gives a derivation d:H→K at ε, vanishing on other factors and on scalars. The invariant derivation D=(id⊗d)Δ:H→H satisfies Leibniz (using (id⊗ε)Δ=id) and εD=d. Pick x in m, extended by zero in other factors, with d(x)≠0. It is nilpotent. In the identity local factor D(x) is a unit, since its residue is d(x). If n is the minimal exponent with x^n=0, then

    0 = D(x^n) = n x^(n-1) D(x),

contradicting minimality in characteristic zero after projection to that factor. Thus the identity factor is K; translation by each K-point identifies every local factor with it (algebraic closedness ensures all residues K). Hence H is a product of copies of K, so the evaluations jointly detect elements of S. This proves precisely the native cartier statement, including the heap rather than subgroup hypothesis. No assumption of reduced special fibre or regularity over V. This short invariant-derivation proof is a classical Cartier argument, not a new discovery.

For an actual finite flat isogeny ψ:A_y→A, the zero section of the separated target is closed; its pullback is a closed affine kernel Spec S_ψ, finite flat by base change (KernelRing 152–160). It is a group scheme. If r:A_y→Y is the original morphism and j:Z→Y the original closed immersion, pull the defining ideal back to S_ψ, obtaining I. Every generic point in the finite group Spec S_ψ(K) is torsion. The hypothesis of ker_factors_of_points says every such evaluation kills I. Detection above gives I=0, so the entire kernel maps through Z, and composing with any test point proves the required factorization. **Nilpotent test rings are included**; evaluating only special-fibre field points is insufficient.

For ker_factors_of_torsionPoint, take K=C and x_gen the original generic pullback. Restrict the given full injection e.torsionPoint to the generic fibre; it stays injective by separatedness over the integral valuation base (native bijective_restrict_genericPt 37–44 uses dominance for injectivity, properness for extension). Let g=n[E^+:Q] be the original dimension, n=|D.Index|. For every positive m, the m-torsion in the adelic domain has cardinal |O_E/m O_E|^n=m^[E:Q]n=m^(2g) by the native ideal-norm count, and complex uniformization C^g/L gives (1/m)L/L of cardinal m^(2g). Thus the restricted injection on m-torsion is a bijection. Any generic kernel point is m-torsion for some m, hence comes from a unique full torsion section. Its composition with ψ vanishes already over V by separatedness and generic injectivity. The hypothesis about full torsion sections now gives the generic factorization, and the preceding detection argument upgrades it to ALL tests. This pays the actual coverage step, not the construction of the original full structure, pairing, complex uniformization or dimension theorem themselves. Retain those named inputs.

## 2. Same parameter at the exact singleton/nonzero-line receiver

Keep w=ker x.baseHom, a=β-b∈w, coprime to star(β)-b, as in 59–67. Native good-prime arithmetic gives nonzero c∈w and t∈O_E with t-1∈w and t w⊆(c). Define T=AdelicTorsion(E,D.Index)[w] and ν:T→A_x[w](k) by reduction of the SAME full torsion section using the original base-change group equivalence. It is additive. For any local k-algebra B, z∈A_x[w](B), retraction π:B→k, transport z to A_y over V. Apply the already selected exists_ker_parameter once, M=1 since az=0, producing τ∈ker π before ψ or family is selected.

Choose ψ=[c], which is an isogeny by c≠0 and ThetaCoords 55–64, family the identity embedding of all T, υ=t and u=z. Then [t]z=z because t-1∈w; [c]z=0 because c∈w. For every full torsion section s killed by [c], injection and linearity give cs=0. For any w-element b', b't∈(c) so b'ts=0. Thus ts∈T, exactly the family coverage hypothesis. Apply the first implication of exists_ker_parameter with G=id_B:

    τ^|ν⁻¹(πz)| = 0.                                      (1)

If πz=0, now choose ψ=id and the singleton family consisting of 0∈T, using the very same τ. Its fibre above πz has cardinal one. The second implication for any k-algebra map G:B→C, with its original compatible test morphism, gives

    G(τ)=0  ⇒  G_*z=0.                                     (2)

This is the actual 220–226 receiver; no second local parameter and no inference from the cardinality alone. In particular z reduces to zero after quotient by (τ), but (1) alone does not give (2).

The native signature line supplies a nonzero infinitesimal Z(1)∈A_x[w](k[ε]) with zero residue: every b'∈w acts by the residue scalar zero. Suppose ker ν were trivial. Apply (1) and (2) to z=Z(1), B=k[ε] with its augmentation. The zero fibre of ν would contain only the zero section, so (1) forces τ=0. Taking G=id in (2) forces Z(1)=0, a contradiction. Thus the very same ν has a nonzero kernel, as required at 217–219. This proves the receiver under exists_ker_parameter, native signature and good-prime suppliers, with no extra field closure or residue surjectivity assumption. As a consistency consequence, an empty fibre for an actual residue point would give 1=0 in B, impossible as B retracts onto k.

**Editor in-place instruction:** reuse these generic detection/full torsion coverage and same-τ receiver explanations at the existing common-parameter passage; no separate manuscript or extra native wrapper. The earlier localized ideal equation still requires independent audit. The [c] isogeny, signature and full structure existence, theta rigidity and full quantitative C2 supplier remain live. CongruenceStep 75–80 uses generic factorization independently of its weighted-fibre consumer; local replacement does not justify globally retiring cartier or its dependencies.

## 3. Adaptive search and actually executed checks

From the live common-parameter state, route A: use reducedness of the special kernel—rejected (nonreduced is precisely the case the parameter controls). Route B: try to enumerate all special points—rejected, does not detect nilpotents. Route C: move only the **detection** to the characteristic-zero generic fibre; translate a nonzero tangent to an invariant derivation, and use minimal nilpotence. After this succeeds, all generic section cases share one finite-flat ideal argument. Residual resistance shifts to the fixed ν and parameter, so use the good-prime multiplier t to map ker[c] into T, then select the singleton only for the zero-fibre implication. Backtrack from ψ=[a] as a replacement for [c]: a∈w alone does not imply t w⊆(a). Do not replace full torsion coverage by injectivity alone; equal cardinalities are necessary. Remaining resistance: independent common-parameter audit and actual congruence pairing rigidity; no terminal graph deletion or general O(N) discovery claimed.

Executed exact integer JavaScript finite model checks (not a proof of the Shimura geometry). Cyclic Z/c models with w=(p), c=p q^r; enumerate all multipliers and check t-1∈w, t w⊆(c), t maps c-torsion into p-torsion and acts identically on p-torsion. Results: 24 moduli, 24 valid multipliers, 1178 transfer checks, 102 fixed-torsion checks; 78 counterexample multipliers missing congruence, 288 missing ideal containment. The scalar obstruction in truncated polynomial models: 115 nonzero characteristic-zero n a coefficients, 27 characteristic-p cases p|n allowing the derivative of X^n to vanish, 65 p∤n obstructions. Reproduce the exact executed code:
```js
let counts={moduli:0,validMultipliers:0,kernelTransfers:0,fixedTorsionChecks:0,missingCongruence:0,missingIdeal:0};
for(const p of [2,3,5,7])for(const q of [2,3,5,7])if(p!==q)for(let r=1;r<=2;r++){
 const c=p*q**r;counts.moduli++;
 for(let t=0;t<c;t++){
  let a=(t-1)%p===0,b=(t*p)%c===0;
  if(a&&b){counts.validMultipliers++;for(let s=0;s<c;s++){
   if((p*t*s)%c!==0)throw Error("transfer");counts.kernelTransfers++;
   if(p*s%c===0){if((t*s-s)%c!==0)throw Error("fixed");counts.fixedTorsionChecks++}
  }}else if(!a&&b){
   if(Array.from({length:c},(_,s)=>s).some(s=>p*s%c===0&&(t*s-s)%c!==0))counts.missingCongruence++
  }else if(a&&!b){
   if(Array.from({length:c},(_,s)=>s).some(s=>p*t*s%c!==0))counts.missingIdeal++
  }
 }
}
let d={char0:0,positiveControls:0,positiveObstructions:0};
for(let n=2;n<=24;n++){for(let a=1;a<=5;a++){if(n*a===0)throw Error("char0");d.char0++}
 for(let p of [2,3,5,7]){if(n%p===0)d.positiveControls++;else d.positiveObstructions++}}
console.log({counts,d});
```
Direct GitHub Actions jobs fetched this run: RUN109 46167991747, RUN119 46232195227, RUN132 parser 46292558378, literal 46437806433, all pick/run/record success (12/12 historical jobs). No lean/lake executable locally; no new compilation, rh_prune/rh_scan execution, replay dispatch, source removal or CI claim. Manager's matched positive-net gate unsatisfied. This is a conditional human proof delta, not a native certificate, and the original accepted endpoint and hypotheses remain untouched.

RESUME HERE: after the formal audit of the localized ideal equality, check its same-τ composition with this exact 204–226 receiver and the live CongruenceStep 41–43 and 75–80 callers; retain independent pairing rigidity. HANDOFF manager/editor/formal audit.