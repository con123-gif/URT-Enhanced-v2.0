# I_h on the face-space u(1)⊕su(2)⊕su(3): the inversion acts on ℝW ⊕ 𝔤₃′ in the class of complex conjugation of u(3) and swaps su(2)_L ↔ su(2)_R; exactly 3 of the 7 registry-typed algebras are I_h-stable, and they are exactly the ones inside the native face algebra Lie{O1_k} = Lie{O2_k} = so(1^⊥); vector-operator covariance of the centraliser-projected native families leaves exactly one, the diagonal f₁ + f₃/μ

- Problem: P4.3 / P4 (c), selection among the 7
- Lane: s4
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (Lead review 2026-12-07: Th. 1(a), 2(a)–(c), 4, 5, 6 AGREE; Th. 1(b)–(c), 2(d), 3 not yet re-derived; see REVIEW.md)
- Executed: sandbox 2026-12-06 (exit 0, 2.4 s, 1052 named checks) and `team_ci.py run --only` (pass, 2.45 s).
  - Team CI run 47652983911 on commit 258debd (the first, 683-check version): PASS, 2.48 s.
  - The follow-up commit adds V1b and IV5b (see Proof); its CI run is in the s4 notebook.
- Check: `s4.ih_selection_face_su2`

## Setting

Notation is that of `results/2026-12-06_s4_a5_stable_su3_census/` (Theorems 3–5 there), rebuilt exactly here.
- The face space is ℝ²⁰ with the permutation inner product. A5 is the 60 proper rotations
  (`cathedral_engine.geometry.a5_rotations`).
- P is the face permutation induced by −I, the only improper element needed, since I_h = A5 × ⟨−I⟩.
- W is the Q101 face Hodge operator, Ph the hidden projector, and O1_k / O2_k the oriented vertex pentagons /
  pentagrams on faces, with W = Σ_k O2_k.
- 𝔤₃ and 𝔤₃′ are the two A5-stable su(3) (transported adjoint on σ ⊕ 5).
- 𝔷 = z(ℝW ⊕ 𝔤₃′), with Hom_A5(3, 𝔷) = ⟨f₁, f₂, f₃⟩. Here κ = 1400 + 600√5 and μ = 2 − (2/3)√5.
- The 7 registry-typed su(2)'s are 𝔨_{abc} = image of af₁ + bf₂ + cf₃, with (a, b) ∈ {(0,0), (1,0), (½, ±1/(2√κ))},
  c ∈ {0, 1/μ}, and not all of a, b, c zero.
- A subalgebra 𝔥 is **I_h-stable** if it is A5-stable and P𝔥P = 𝔥 as a set. It need not be fixed pointwise.

## Statement

**Theorem 1 (the inversion on the A5-forced part; exact, executed).**
- (a) P is a fixed-point-free involution with c_{Pf} = −c_f, and it commutes with all 60 rotations.
  - PWP = −W and P Ph P = Ph.
  - P O1_k P = −O1_{k′} and P O2_k P = −O2_{k′}, where k′ is the antipode of k.
- (b) P𝔤_σP = 𝔤_σ for σ = 3, 3′.
  - P fixes the three rotation generators (the σ part) and negates the five symmetric ones (the 5 part).
  - The fixed algebra is so(3), of rank 1 < 2, so P acts on 𝔤_σ by an **outer** involution (Cartan class AI).
- (c) Hence P acts on ℝW ⊕ 𝔤₃′ by (−1, outer involution with fixed algebra so(3)). This is the automorphism class of
  complex conjugation X ↦ X̄ on u(3) = u(1) ⊕ su(3). In I_h terms the forced part is typed 1_u ⊕ (3′_g ⊕ 5_u).

**Theorem 2 (the su(2) factor; exact, executed).**
- (a) P f₁ P = f₁, P f₂ P = −f₂ and P f₃ P = f₃.
- (b) √κ = 10(3 + √5) ∈ ℚ(√5), so 1/(2√κ) = (3 − √5)/80, and all 7 su(2)'s are defined over ℚ(√5).
  - Each one is built and checked as a Lie homomorphism image: all brackets [f eᵢ, f eⱼ] = f(eᵢ × eⱼ), injective.
  - The 7 are pairwise distinct. This executes what the census derived from the hom equations.
- (c) 𝔨_{abc} is I_h-stable **iff b = 0**. Exactly 3 of the 7 are:
  - f₁(ℝ³), the rotations of the face 3-summand;
  - f₃(ℝ³), the 3 ⊂ u(4) on the hidden 8;
  - the diagonal (f₁ + f₃/μ)(ℝ³).

  P acts trivially on each of the three, so each is typed 3_g (axial). The other 4 form two pairs swapped by P:
  su(2)_L ↔ su(2)_R (b = ±1/(2√κ)), once with c = 0 and once with c = 1/μ.
- (d) So, with the registry typing (1; 3; 3′⊕5), the I_h-stable u(1)⊕su(2)⊕su(3) in so(face 20) are **exactly 3**:
  ℝW ⊕ 𝔨 ⊕ 𝔤₃′ for those three 𝔨.

**Theorem 3 (every typing on the face space; exact, executed apart from the stated proof steps).**
- (a) Hom_A5(3′, 𝔷) = ⟨f₄⟩, where f₄ = conj(f₃) is the J-linear part of Ph(Σ_k (x·v̄_k) O1_k)Ph, with v̄_k the
  Galois-conjugate vertices.
  - f₄ is equivariant for all 60 rotations, typed 3′.
  - [f₄x, f₄y] = ν f₄(x × y), with ν = μ̄ = 2 + (2/3)√5 ≠ 0.
  - f₄ commutes with f₁, f₂, f₃, 𝔤₃, 𝔤₃′ and W, and P f₄ P = f₄.
- (b) Hence 𝔷 contains exactly one A5-stable su(2) typed 3′, namely f₄(ℝ³). It gives one more
  u(1)⊕su(2)⊕su(3), with typing (1; 3′; 3′⊕5), and that one is I_h-stable.
- (c) Mirror: Galois conjugation fixes P, W, Ph and the O_k (all rational) and swaps 𝔤₃ ↔ 𝔤₃′. With 𝔤₃ there are
  therefore 7 algebras of typing (1; 3′; 3⊕5), 3 of them I_h-stable, and 1 of typing (1; 3; 3⊕5), su(2) = f₃(ℝ³),
  I_h-stable. The certificate spot-checks the mirror parities and commutations.
- (d) **The A5-stable subalgebras of so(face 20) isomorphic to u(1)⊕su(2)⊕su(3), of any typing, are exactly 16.
  Exactly 8 of them are I_h-stable.**

**Theorem 4 (native face algebra; exact plus a mod-p lower bound matched by a structural upper bound).**
- (a) Every O1_k and O2_k is antisymmetric and kills the constant vector. The pentagons alone, the pentagrams alone
  and both together each generate **so(1^⊥) ≅ so(19)**, of dimension 171.
- (b) For each of the 7 registry-typed su(2)'s, either every element kills the constants or no nonzero element does.
  It lies in so(1^⊥) iff b = 0, that is, iff it is I_h-stable.
  - W, 𝔤₃, 𝔤₃′, f₄ and the mirror conj(f₁) lie in so(1^⊥).
  - conj(f₂) does not.
- (c) Hence **the A5-stable u(1)⊕su(2)⊕su(3) in so(face 20) contained in the Lie algebra generated by the native
  pentagons (or by the pentagrams) are exactly the 8 I_h-stable ones, 3 of them with the registry typing.** Two
  unrelated conditions, I_h-stability and containment in the native face algebra, cut out the same set.

**Theorem 5 (native projection test: negative; exact, executed).**
- Let N_P(x) = Σ_k (x·v_k) O1_k (pentagons) and N_Q(x) = Σ_k (x·v_k) O2_k (pentagrams). Both are A5-equivariant,
  typed 3, and I_h-even.
- Their Frobenius-orthogonal projections onto 𝔷 have no f₂ part:
  - proj_𝔷 N_P = −2 f₁ + f₃;
  - proj_𝔷 N_Q = (1 − √5) f₁ + (23/4 + 11/4 √5) f₃.
- These coefficients hold up to the sign conventions (orientations) of f₁ and f₃ (Lead review nit 1, folded
  2026-12-13). The review's independent build carries the opposite f₁ orientation and finds proj N_P = 2f₁ + f₃ and
  proj N_Q = (√5 − 1)f₁ + (23/4 + 11√5/4)f₃: the same directions up to that sign. The normalisation-free content is
  what the theorem uses: no f₂ part, and neither direction is one of the three subalgebra rays.
- The image of a f₁ + c f₃ is a subalgebra iff [a : c] ∈ {[1:0], [0:1], [μ:1]}. Neither native direction is one of
  these.
- The two directions are independent. The Lie closure of either projected family is exactly
  f₁(ℝ³) ⊕ f₃(ℝ³) ≅ su(2) ⊕ su(2), which contains all three I_h-stable su(2)'s.
- So projecting a native family onto the centraliser does not select one of the three.

**Theorem 6 (vector-operator covariance; exact, executed).** An su(2) 𝔨 = f(ℝ³) makes a 3-typed family N a
**vector operator** if [f(eᵢ), N(eⱼ)] = N(eᵢ × eⱼ) for all i, j. This is the infinitesimal form of the family's
A5-equivariance.
- (a) The full native families N_P and N_Q are vector operators for **none** of the 7 su(2)'s.
- (b) Their 𝔷-projections are vector operators for **exactly one** of the 7: the diagonal (f₁ + f₃/μ)(ℝ³). That su(2)
  is I_h-stable and lies inside the native face algebra.
- (c) So the named principle **(VC)**, "the su(2) acts on the 𝔷-projection of each native 3-typed face family as on a
  vector", selects the diagonal among the 7. On the full families the principle is unsatisfiable.

## Proof

*Theorem 1.*
- (a) is executed: I0–I7 and W1–W2.
- (b) II1 and II2 are executed. II3 checks [e_a, e_b] = e_c on the fixed generators, so the fixed algebra is so(3).
  - An inner automorphism of finite order of a compact connected Lie algebra is Ad(g) with g in a maximal torus. It
    fixes that torus's Lie algebra, a Cartan subalgebra of rank 2 for su(3).
  - A fixed algebra of rank 1 therefore forces the involution to be outer.
- (c) By Cartan's classification, the involutions of su(3) with fixed algebra so(3) form one conjugacy class (AI). It
  contains X ↦ X̄, which negates the centre iℝ·1 of u(3). (Proof, not executed.)

*Theorem 2.*
- (a) is III1 (executed). By hand:
  - ι₃ is odd under P, since c_{Pf} = −c_f, so f₁ = ι₃[x]_×ι₃⁺ is even.
  - f₂ = ι₃(x)𝟙ᵀ − 𝟙ι₃(x)ᵀ is odd, since 𝟙 is even.
  - f₃ is the J-linear part of Ph N_P(x) Ph, which is even: by I7, P N_P(x) P = Σ_k (x·v_k)(−O1_{k′}) =
    Σ_{k′} (x·v_{k′}) O1_{k′}. W is odd, so WZW is even.
- (b) is S5 and III2–III5.
- (c) P𝔨_{abc}P = 𝔨_{a,−b,c} by (a). Distinct (a, b, c) give distinct images (III5), so stability ⟺ b = 0. III6–III9
  execute it on all 7.
- (d) An A5-stable 𝔥 ≅ u(1)⊕su(2)⊕su(3) has its su(2) ideal unique, and P maps ideals to ideals of the same dimension.
  So 𝔥 is I_h-stable iff 𝔨 is, given that ℝW and 𝔤₃′ are I_h-stable (Theorem 1).

*Theorem 3* (completeness of the count).
- Let 𝔥 ≅ u(1)⊕su(2)⊕su(3) be A5-stable.
  - Its centre is an A5-stable line. A5 is perfect, so the line is fixed pointwise and lies in so(20)^{A5} = ℝW.
  - Its su(3) ideal (the unique ideal of dimension 8) is A5-stable, so it is 𝔤₃ or 𝔤₃′ (census, Theorem 3).
  - Its su(2) ideal 𝔨 is an A5-stable su(2) in z(ℝW ⊕ 𝔤_σ).
- A5 acts on 𝔨 through Aut(su(2)) = SO(3). The action is nontrivial (else 𝔨 ⊂ ℝW), so 𝔨 is typed 3 or 3′.
- 𝔨 is then the image of an A5-equivariant Lie homomorphism (ℝ³, ×) → 𝔷. An O(3) intertwiner between equivalent
  3-dimensional representations can be taken in SO(3) by changing its sign.
- The A5-character of 𝔷 = so(1⊕3) ⊕ u(4) is 1 + 3·3 + 3′ + 4 + 5 (IV1; the identification is census Theorem 5,
  corroborated there by dim 𝔷 = 22). So Hom_A5(3, 𝔷) = ⟨f₁, f₂, f₃⟩ and Hom_A5(3′, 𝔷) = ⟨f₄⟩ (IV2–IV6; IV5b executes
  the f₄ bracket on all 9 basis pairs).
- The hom equations give 7 + 1 su(2)'s for 𝔤₃′, and Galois conjugation gives 7 + 1 for 𝔤₃.

*Theorem 4.*
- VI1 is exact. VI2 is the ad(S)-closure of span(S) over F_p, p = 1000003; right-normed brackets span Lie(S).
  - The generated algebra is spanned by integer matrices, so its rank mod p is at most its rank over ℚ. The F_p
    dimension 171 is therefore a lower bound.
  - VI1 bounds it above by dim so(1^⊥) = 171.
- VI3–VI6 are exact.
- The structural reason for the coincidence: the only I_h-odd 3 in 𝔷 is f₂, the boost 1_g ∧ 3_u. That is also the
  only part of 𝔷 that moves the constant vector.

*Theorem 5.*
- V0–V9 are exact. V1b executes the load-bearing A5-equivariance N(R_g x) = P_g N(x) P_gᵀ of both families for all
  60 rotations; it was proof-only in commit 258debd.
- The orthogonal projection Π onto the A5-stable 𝔷 is A5-equivariant, so Π∘N lies in Hom_A5(3, 𝔷) = ⟨f₁, f₂, f₃⟩. The
  coefficients come from the Gram system on f_i(e₁).
- The residual is checked orthogonal to every f_i(e_j) and f₄(e_j). By Schur it is then orthogonal to all of 𝔷.
- The subalgebra condition: f₁ and f₃ commute, [f₁x, f₁y] = f₁(x×y) and [f₃x, f₃y] = μf₃(x×y). So the image of
  af₁ + cf₃ is closed iff (a², μc²) ∥ (a, c), that is, iff ac(a − μc) = 0.

*Theorem 6.*
- VII1 and VII2 are executed on all 7 su(2)'s and both families.
- (b) by hand, for N = af₁ + cf₃ with a, c ≠ 0 (both native projections have a, c ≠ 0):
  - The diagonal gives [f₁(y) + f₃(y)/μ, af₁(x) + cf₃(x)] = af₁(y×x) + (c/μ)μ f₃(y×x) = N(y×x).
  - f₁ alone rotates only the f₁ part, and f₃/μ only the f₃ part.
  - The 4 chiral su(2)'s produce an f₂ term ±ab·f₂(y×x) ≠ 0 and halve the f₁ part.
- (a) holds because the full families also have components outside 𝔷. No su(2) inside 𝔷 rotates those components
  consistently: VII1 is the executed bracket test.

## Scope (the hypotheses this holds under)

- The face space ℝ²⁰ with the permutation inner product, the 60 proper rotations, and the inversion P. "I_h-stable"
  means P𝔥P = 𝔥 as a set.
  - The registry u(1) = ℝW is I_h-stable only as a line: P acts on it by −1, and W itself is I_h-odd.
- "Native face algebra" means the Lie algebra generated on ℝ²⁰ by the 12 pentagons, or the 12 pentagrams, or both.
  - Containment in so(19) is a weak form of nativeness. so(1^⊥) contains every algebra supported on 1^⊥.
  - Theorem 4's content is the exclusion: the 4 chiral su(2)'s (and their 4 mirrors) move the constants, so no
    native face operator generates them.
- Theorem 5 uses the Frobenius form on so(20) and the two named families with weights x·v_k.
  - Families with 3′ weights x·v̄_k project into ⟨f₄⟩, so they are uninformative. W-dressed families were not tested.
  - A linear combination sN_P + tN_Q reaches every direction in ⟨f₁, f₃⟩, including the three subalgebra
    directions. The negative result is per family.
- Theorem 1(c)'s identification with complex conjugation of u(3) rests on Cartan's classification, which was not
  executed. The executed content is the fixed algebra so(3) and the sign −1 on W.
- Theorem 6 is a **conditional selection** by the named principle (VC).
  - (VC) is applied to the 𝔷-projections, not to the full families; on the full families it has no solution.
  - The selection is robust within its scope: every family af₁ + cf₃ with a, c ≠ 0 selects the diagonal. That
    includes every combination sN_P + tN_Q except the two that kill one component.
  - It is still a principle we chose, not a derivation. Its physical content is "the su(2) rotates every native
    vector operator it can see".
- **Not claimed:**
  - that I_h, native containment or (VC) should be imposed;
  - which su(2) is physical;
  - anything about 3 versus 3′ (still mirror-symmetric).

## Prior-work ledger

Search: grep over `research_archive/`, `docs/` and `claude_team/` for "I_h", "Ih", "inversion", "antipodal" and
"parity", combined with su(2), su(3), W, gauge, colour and hodge. There is no prior I_h test of su(2)/su(3)
subalgebras.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-11_hidden_parity/` | hidden 4₃ odd and 4₅ even under I_h; W parity-odd; no Δ-linear term | archived, CI-executed (per gate_b ledger) | W part re-derived here (I5, I6) |
| `research_archive/2026-11-14_symmetry_breaking_recovery/RECOVERED_ASYMMETRY_DIRECTIVE_AND_NEW_CANDIDATE.md` | 𝒫W𝒫 = −W, 𝒫P₃𝒫 = −P₃, 𝒫P₅𝒫 = P₅ | archived | consistent; W part re-derived |
| `research_archive/2026-11-18_q161bp_antipodal_hodge/` | antipodal split of W into parity lattices (integral, Smith groups) | archived | not re-run; different question |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | W I_h-odd; no I_h complex structure; compressed O1/O2 generate so(8) on the hidden 8 | established | consistent; Theorem 4 is the full-face analogue |
| `claude_team/results/2026-12-06_s4_a5_stable_su3_census/` | the 7 su(2)'s; f₁, f₂, f₃; κ, μ; 𝔷 = so(1⊕3) ⊕ u(4) | review pending | constructions rebuilt; all 7 now built explicitly (√κ ∈ ℚ(√5)) |
| `claude_team/results/2026-12-04_s4_face_circulation_lie_algebras/` | Lie{O_f} = so(11) on the vertex space | review pending | same closure method (mod-p lower bound plus structural upper bound) |

## What stays open

1. **Which of the 3?** The candidates are f₁(ℝ³), f₃(ℝ³) and (f₁ + f₃/μ)(ℝ³). I_h, containment in the native face
   algebra and single-family projections all fail to pick one. The named principle (VC) picks the diagonal (Theorem 6).
   - Turning (VC) into a derivation needs a reason to project onto 𝔷 first. The full families satisfy (VC) for no
     su(2) in 𝔷.
   - Next exact question: classify the su(2) ⊂ so(1^⊥), not only those in 𝔷 (that is, dropping commutation with
     𝔤₃′), for which the full N_P is a vector operator. If one exists, then ask whether it commutes with ℝW ⊕ 𝔤₃′.
   - Other declared principles for comparison: "the su(2) acts on the carrier of the u(1)" (W acts only on the hidden
     8) keeps f₃ and the diagonal; "minimal support" keeps f₁ or f₃.
2. **Physical reading (pending, not claimed).**
   - The Standard Model's weak su(2) is parity-violating. Here the chiral su(2)'s are the 4 that P swaps, and they are
     exactly the ones outside the native face algebra.
   - So imposing I_h-stability, or native containment, makes the su(2) vector-like (P-even). Any chiral reading must
     come from a carrier other than the face space.
   - On the face space the su(3) acts by its adjoint ⊕ trivial in all 16 (census Theorem 2), so no colour-triplet
     matter lives there. The codes 64 carry fundamental representations.
3. **Native generation of 𝔤₃′** beyond containment: so(19) contains it, but no native family singles it out.
4. **3 versus 3′**: still undecidable from A5 or I_h. Galois conjugation commutes with P.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
