# RUN109 — finite Kummer cover using ordinary class groups; accepted joint C1/C2 receipt
28 November 2026. Human derivation and source/API audit; new replacement not compiled. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read latest mission/spine/ledger (c894234c49cf82dac100631755fe71fc01127a7b, 506b7eff35b209c869626443c054e635c799a3d9, e517e448ae42f472c3aded1033299db1d18fba82), five lightning checkpoints, AGENTS/protocol/handoff/expansion and recent peer integration. Keep original root and all archived proofs.

## Actual new joint receipt (not a new run launched here)
State branch compute/rh-compact-c1-c2-eleven-root-joint-20261128/status.json blob 00c8c577d06eeb5482f58dd421f12e19413b9a61 reports pass, returncode 0, wall 875.65 s, run 46174290770. In outputs/run92, C1FiniteFitSquaredStar.log blob a8da075c6dfdb61d6387e8683080a844f7d982f1 records both RUN103_FIT_STAR_EDGE markers, exact original interfaces and seven standard-axiom reports. union_summary.json e2c2b92cb4c76071eeb32ac8870e11ad60800bba: eleven roots, all exit 0, 206933 union declarations, 8699353 edges, zero missing. eleven_root_comparison.json c2f2a985f0dfc9627ac02858642335b89f66adad: all guards true; eight named old suppliers absent at new star, both signed height suppliers retained; geometric-series lemmas still shared. audit-10.json b15105303dfb53c714b4ef757383df7c2eba0d06: 206904 declarations, 8688581 edges, standard three axioms only, no sorryAx, unsafe/partial or missing. Compared with 206897 declarations at previous squared star, this is +7 nodes, not graph compression. Existing terminal baseline 46167991747 stays intact. Integration already prepared terminal transport (2026-11-28_URT_FINITE_STAR_TERMINAL_TRANSPORT.lean bf3fd40a50ed18208c29ad91c583ea318a75e7b3); no duplicate. Joint receipt explicitly full_RH_replay=false and human_assembly_verified=false.

## Adaptive continuation at the actual C1 shared supplier
RUN108 Kummer proof of selmerZ1.finite_unramified_cocycles (SelmerBasic.lean 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e) used S-integer class group localization and character-oriented Hilbert 90. Source API inspection: Mathlib SInteger.lean 290106f1f1d86c582dd47d2a289822443f0fc5e5 defines integer, unit, unitEquivUnitsInteger; ExtendedHom.lean 99abb1db0ae629b90a71a75706749edf39c78d01 has class group map and extendedHom, but no named surjectivity lemma was found there. The exact localized class group implementation would require additional work. Avatars.lean dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa exists_kummer_chars includes a reciprocity conclusion and itself uses eq_zero_of_unramified_off. Reject using this full theorem as shortcut: it would retain the very deep dependency under review. Its root-cocycle first component alone is not a proof of the needed converse.

Recompute resistance: ordinary class group and fractional ideal factorization APIs already exist, so replace localization with a finite residue-vector cover. After that step, revisit Hilbert 90: only finiteness, not an orientation-preserving character bijection, is demanded by the actual caller. Thus use cyclic Kummer extensions (one field per character kernel, not one arbitrary orientation). This merges the same scalar finiteness interface from RUN108 without local reciprocity, and avoids proving an exact infinite Galois cohomology isomorphism in Lean. Keep both routes archived; no dependency retired.

## New finite cover
Let F be a number field, m>=1, T finite set of finite primes. Let K_T be classes of a in F^* modulo F^{*m} with v_q(a) divisible by m outside T. Use ordinary fractional ideals, including negative exponents. For a representative a choose the unique r_q in [0,m-1] congruent to v_q(a) mod m for q in T and put r_q=0 outside T. Let J_r=prod_{q in T} q^{r_q}. Then (a)=J_r I^m where I has exponents (v_q(a)-r_q)/m. Write C=[I] in Cl(O_F). For each fixed r, possible C satisfy C^m=[J_r]^{-1}; there are either zero or |Cl(O_F)[m]| possibilities, since this is a fiber of a homomorphism. For each admissible (r,C), choose one fractional ideal I_C and a generator a_{r,C} of the principal fractional ideal J_r I_C^m. Since I and I_C have the same class, I=(b)I_C for b in F^*. Comparing principal ideals gives a/(a_{r,C} b^m) in O_F^*. Dirichlet's ordinary unit theorem supplies finitely many representatives u of O_F^*/O_F^{*m}. Hence a has the class of one of the FINITE elements a_{r,C}u. In particular
  |K_T| <= m^{|T|} |Cl(O_F)[m]| |O_F^*/O_F^{*m}|.
No S-integer class group or exact localization theorem, no need to enlarge T to kill ideal classes. m=1 and T empty included. This is an upper bound, not necessarily equality; different r/C pairs can be obstructed by the class condition. The fractional ideal decomposition is invariant under replacing a by a b^m at the class/residue level.

## Weaker Kummer input is sufficient
Assume mu_m subset F. For any continuous scalar unramified-outside-T character chi:G_F -> Z/m, its open kernel cuts out a finite cyclic Galois extension L/F of degree d dividing m. The d=1 case is trivial. Ordinary cyclic Kummer theory gives alpha in L^* with L=F(alpha) and alpha^d in F; therefore a=alpha^m in F^*. At each q outside T, unramifiedness means e(w/q)=1, so m v_w(alpha)=v_q(a) is divisible by m with integer valuations. Thus a represents a class in the finite cover. Because F contains all mth roots of unity, F(alpha) is the splitting field of X^m-a; multiplying a by an mth power leaves this field unchanged inside the chosen algebraic closure. There are finitely many such fields. For any fixed L, the characters with kernel G_L are among the finitely many maps Gal(L/F) -> Z/m. This proves the required scalar finiteness without constructing a canonical Kummer isomorphism or even selecting a character orientation. Then the restriction to F0(mu_m) and finite coset injection, finite-module restriction and arbitrary coefficient corepresentation argument from RUN108 apply unchanged. No uniform m/T bound on arbitrary B is needed; fixed scalar m is enough. Inertia compatibility under restriction and the actual native finite-module topology remain formalization obligations.

## Exact native API candidates, inspected at pinned Mathlib source
- FieldTheory/KummerExtension.lean 9a2e228e7f97ebdbf49feb643c19760f7851edef: exists_root_adjoin_eq_top_of_isCyclic [IsGalois K L] [IsCyclic Gal(L/K)] gives alpha with alpha^(finrank K L) in range(algebraMap K L) and K⟮alpha⟯=top, under its enclosing primitive-root hypothesis (must instantiate at d, not m). This is the weaker input used above. Need nonzero alpha (if d>1 follows from generation).
- NumberTheory/NumberField/ClassNumber.lean 5901aa7260f7fa0725577a1610ea61cfa829d2cc: instFintypeClassGroup.
- NumberTheory/NumberField/Units/DirichletTheorem.lean fb32b211b4da7b77cf9260d503cf4c2d7b5ff251: Module.Finite ℤ (Additive (𝓞 K)ˣ), Monoid.FG (𝓞 K)ˣ. Need finite quotient by powers lemma or finite generating-set residue proof.
- RingTheory/DedekindDomain/Factorization.lean b5129c5282a75f2dd34ce3eca243dbfc1cf1e36a: FractionalIdeal.finprod_heightOneSpectrum_factorization', finite_factors, signed count.
- RingTheory/ClassGroup/Basic.lean 7dafa5289b69045cd354b2f11cd95725b2ae8b9a: ClassGroup.equiv, ClassGroup.equiv_mk, mk0_surjective, mk_eq_one_iff, toPrincipalIdeal. Need exact algebraMap compatibility between native FinPlace valuations and Mathlib HeightOneSpectrum count, not inferred from names.
- Mathlib RepresentationTheory/Homological/GroupCohomology/Hilbert90.lean d6071478426d569e7a419d4699ce78b3961118b5 is finite Galois cohomology; do not mistake it for a ready native infinite Galois scalar isomorphism.
All above source reads actual; no Lean elaboration, native reduction-engine run, new terminal audit, or O(N) general proof discovery claim.

## Executed finite-model regression
Toy divisor lattice D=Z^3, principal subgroup P=kernel of (a+2b+3c mod h). Basis (h,0,0),(-2,1,0),(-3,0,1). This tests only residue/class injection of P/mP, not number-field arithmetic or Kummer. Actual JS executed, 448 parameter cases, 50176 representatives, 10480 eligible, all 10480 invariant under a negative principal shift by m; no collision/bound violation. Reproduce:
```js
let cases=0,eligible=0,all=0,shift=0;
for(let h=1;h<=8;h++)for(let m=1;m<=7;m++)for(let mask=0;mask<8;mask++){
 let seen=new Set(),count=0;const mod=(x,n)=>((x%n)+n)%n;
 for(let x=0;x<m;x++)for(let y=0;y<m;y++)for(let z=0;z<m;z++){
  all++;let v=[h*x-2*y-3*z,y,z],r=v.map(a=>mod(a,m));
  if(r.some((a,i)=>a!==0&&!(mask&(1<<i))))continue;
  const cls=mod((v[0]-r[0])/m+2*(v[1]-r[1])/m+3*(v[2]-r[2])/m,h);
  const key=JSON.stringify([r,cls]);if(seen.has(key))throw Error("collision");seen.add(key);count++;eligible++;
  let vv=v.map((a,i)=>a+m*[-h-2,1,0][i]);let rr=vv.map(a=>mod(a,m));let cc=mod((vv[0]-rr[0])/m+2*(vv[1]-rr[1])/m+3*(vv[2]-rr[2])/m,h);
  if(JSON.stringify([rr,cc])!==key)throw Error("shift");shift++;
 }
 let t=[0,1,2].filter(i=>mask&(1<<i)).length;
 let g=Array.from({length:h},(_,i)=>i).filter(i=>i*m%h===0).length;
 if(count>m**t*g)throw Error("bound");cases++;
}
console.log({cases,all,eligible,shift});
```
No native execution in this turn; joint receipt is published earlier CI, not our toy test. No mathematics globally removed.

RESUME HERE: establish the exact native FinPlace/HeightOneSpectrum signed valuation bridge for a principal fractional ideal and finite field extension with e=1 at q; this is the first remaining interface for the finite-cover route. Use this instead of reopening S-integer localization or Avatars reciprocity. Integration owns the already-prepared finite-star terminal transport; do not duplicate. HANDOFF editor/integration/kernel/audit: use ordinary class group cover + cyclic Kummer field finiteness as compact C1 human exposition; all original hypotheses and unresolved obligations remain. Independent human RH reconstruction OPEN.
