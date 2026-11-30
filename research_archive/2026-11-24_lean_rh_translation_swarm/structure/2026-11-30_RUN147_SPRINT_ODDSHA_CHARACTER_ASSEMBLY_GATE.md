# RUN147 — odd-Sha character assembly: no positive-net native candidate

30 November 2026; URT lane, manager 05:12 assignment. **SOURCE-MATCHED human caller delta; NO CANDIDATE for native subtraction.** Credit Alpöge, Sernau, Anthropic collaborators and Claude. No new Lean compilation or RH closure.

## Exact source and context
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- OddShaBound.lean (Lib/Cyclotomic/OddSha), blob 71e1148ba135da7530abe211af57ba8a0d63f195, lines 69–72 original quantifiers, 86–120 actual assembly, specifically 90–120 (31 nonempty lines), 121–134 both detector branches.
- Lib/Cyclotomic/Kolyvagin/Components.lean blob fbd540929083786c70247cfeace76a5ae9454547, 17–24, 33–34 actual twist, continuity, cocycle and vanishing predicates.
- Pinned Mathlib/NumberTheory/DirichletCharacter/Orthogonality.lean blob 333bdc9aaeb5c94814f2e11f01910c1e9f1b7566, 29–30, 53–81: integral-domain orthogonality already used at caller lines 116,131. Alternate sum_char_inv_mul_char_eq (79–81) itself calls sum_characters_eq, no new cancellation or descent API.
- Same-commit *long*, not compact, grh/src/Lib/Cyclotomic/OddSha.lean blob 4f00115d45a76fb9f3ccb96e9e6261b946e1fa36, 349–367 private four_mul_totient_smul_eq_zero_of_sum_eq, 369–505 local transport and character components. This provides explanatory cross-check only, not an importable compact theorem or compact verification.
- Manager board blob 809edd0c1fa20f4426e7d9934766a050263e61b0; live ledger 057b5c3eec159f1e71eda489c6591f15dd5e8269; reuse translator RUN149 C1_ODDSHA_ANNIHILATOR_ASSEMBLY, do not duplicate its determinant/length/count or component primitives. Correct its explanatory (8) to the weaker actual premise: only odd components need vanish, as at source 113. All-component vanishing remains sufficient for the large-prime detector.

## Manuscript substitution at RUN149 (6)–(8)
Fix the original N>=1, CM E inside Q(mu_N), l prime, O satisfying PadicIntegerRing and enough roots of unity, e>0, n arbitrary. Let G=Gal(Omega/Q), H=Gal(Omega/E), i:H→G its closed embedding, K=ker(cycCharMod_N) contained in i(H), c=cmConj=c^-1, M=O/(l^n). Use i to identify H with its image only within the following explanation. Let a=cyc_l^e, U_psi=a·psi, both characters on G (psi inflated); x is the actual odd cocycle for a^-1 on H, with original local vanishing. Set D(g)=cgcg^-1; it lies in K and a(D(g))=1. Choose representatives s(t)=S(t)/S(1), so s(1)=1. Define b(u,g) by i(b(u,g))=uD(g)u^-1, unique by injectivity. These choices do not depend on x.

For A in H with a(A)=1 the cocycle identity gives x(hAh^-1)=a(h)^-1 x(A) for h in H (expand three terms and cancel x(h)+a(h)^-1 x(h^-1)=0). Thus T_psi(u,g)=U_psi(u)x(b(u,g)) is unchanged under u→hu for h in K, since psi(h)=1. The identity D(gk)=D(g)gD(k)g^-1 and a(D(g))=1 give
 T(u,gk)=T(u,g)+U_psi(g)^-1 T(ug,k).
Sum over representatives; right multiplication permutes the cosets, yielding z_psi(gk)=z_psi(g)+U_psi(g)^-1 z_psi(k). Continuity follows by composing the continuous commutator/conjugation map into the closed embedded H with x; finite sums preserve it. Since D(c)=1, z_psi(c)=0. If g∈K lies in either specified local set, each conjugate ugu^-1 has a lift w_u in H; transported inertia away from l or decomposition above l with cyc_l=1 gives x(w_u)=0, using e≠0 for the latter. The relation b(u,g) w_u=w_(uc) gives x(b(u,g))=x(w_(uc))-x(w_u)=0 since a(b)=1. This preserves both original local conditions rather than pretending Fourier alone proves component membership. Hence z_psi belongs to the original component, subject to the same native embedding, continuity and local-place transport suppliers.

Write d=phi(N). Orthogonality is evaluated over O (a domain), then acts on M, NOT normalized Fourier inversion over M. Only t=1 survives, so for h in H
 F(h):=sum_psi z_psi(i(h))=d[x(conjGal h)-x(h)]=-2d x(h).
Since z_psi(c)=0, cocycle identity gives z_psi(cgc)=U_psi(c)^-1 z_psi(g). The character value is ±1 because c²=1 and O is a domain. If the odd z_psi vanish, every surviving even z_psi is invariant under c-conjugation. Thus F(conjGal h)=F(h), but oddness of x gives F(conjGal h)=-F(h). Therefore 4d x(h)=0. This is the actual source 113–120, with no division by d or 2. Applying to the scalar multiple 4 X_e² x produces RUN149's Y_e x=0 under the original component annihilator for odd characters. Preserve the separate e=0 branch, detection cardinality, and large-prime coprimality; no change to W or to native statement.

## Adaptive search and first API obstruction
1. Follow actual root caller 90–120 rather than length wrapper (manager already rejected it). Orthogonality immediately closes the scalar Fourier sum using existing sum_characters_eq. Recompute: the unresolved work is component membership and sign/conjugation transport, not Fourier inversion.
2. Try inverse-character orthogonality as shared projector. Pinned API 79–81 only reduces a scalar character sum, with a unit index and domain O; no lemma packages the twisted H-valued commutator cocycle or place transport. At this junction merge with existing sum_characters_eq path; changing API adds coordinate conversion and does not replace 98–112. Normalized projector would additionally require d a unit in M, not a hypothesis. Reject.
3. Search source for the final sign helper: exact long-source lemma is private, 19 lines including statement/body, uses long-source names. Compact inline closing block 113–120 is eight lines and already uses the orthogonality API. Importing/porting this helper cannot certify a shorter complete replacement and crosses source scope. Reject; retain original.
4. Try reducing factor 4d to 2d by using F=-2dx. The equality F(h)=F(conjGal h) implies only 2F=0; at l=2 cannot divide. Abstract additive counterexample M=Z/8, d=2, x(h)=1, x(chc)=-1, F(h)=F(chc)=4: all final scalar identities hold, but 2d x=4≠0. This is a countermodel to the *scalar inference*, not claimed an actual Sha cocycle. For odd l, 2 invertible in M does yield 2d annihilation, but universal caller includes l=2 and the separate large-prime branch already uses stronger coprimality. No global reduction.
5. Reuse shared component membership, scalar sign and exact original hypotheses. Remaining Jacobi/Kolyvagin suppliers assigned to translator/finite-prime lanes. No unproved node retired; no graph deletion or O(N) general search claimed. No new native patch or build requested.

## Actual verification
Direct pinned source reads as above, manager and live ledger/spine read, sprint and lightning directives read, prior five checkpoint identities consulted. RUN109 46167991747 actual job listing: pick, run (rh-compact-urt-native-endpoint-join-20261128), record all completed/success. No fresh endpoint replay.
Executed exact JS finite scalar regression (integer operations all within exact safe range):
```js
let tests=0,fail2=0,oddFail=0;
for(let m=1;m<=64;m++)for(let d=1;d<=32;d++)for(let a=0;a<m;a++){
 if((4*d*a)%m!==0)continue;
 tests++;
 if((2*d*a)%m!==0){fail2++;if(m%2)oddFail++;}
}
console.log(tests,fail2,oddFail)
```
Observed 8322 admissible triples, 1416 counterexamples to unguarded halving, zero odd-modulus counterexamples. This is finite scalar regression only, not a native cocycle or Lean test. Mathematical proof of obstruction is the explicit Z/8 example above; no reliance on test coverage.

**Gate result: NO CANDIDATE.** Original 31-line assembly retained; zero verified source deletion. First API obstruction is scalar orthogonality not supplying the twisted cocycle/coset/continuity/vanishing interface. Editor can substitute the paragraph above at actual C1 character assembly; no extra manuscript and no claim of primitive payment. Independent reconstruction OPEN.

**RESUME HERE:** return this exact gate to manager/integration; take next assigned root-reachable positive-net candidate after the odd-Sha assembly, not a repeat of component annihilation/detection assigned to other lanes. No new CI unless manager accepts a literal positive-net patch.
