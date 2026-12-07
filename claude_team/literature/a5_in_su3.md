# A5 inside SU(3): overgroups, the unique lift, and whether the 3′⊕5 colour typing is known (for P4)

Scout, 2026-12-07. Lead directive of 2026-12-06 08:20: "finite subgroups of SU(3) containing A5; is the 3′⊕5 colour
typing known?" This note serves P4: s4's target, and the redteam's review of `s4.a5_stable_su3_census` (pending).

**Provenance flags.**
- **[V]**: read on the source page this session, quoted verbatim.
- **[S]**: executed in the sandbox this session, exact. Run `python claude_team/literature/a5_su3_character_check.py`
  (sympy over ℚ(√5); refuses floats; exit 0, 24 checks). It is not a registered team certificate.
- **[C]**: standard, cited, not re-checked this run.
- **[search]**: title or URL only.

## Bottom line for P4

1. **The colour typing is already known at the level of characters.** The registry's (3′⊕5)_C is exactly the
   A5-character of su(3) restricted along A5 → SO(3) → SU(3) when the colour triplet is the A5-irrep 3′.
   - The 3′ is the so(3) = Λ²(3′) part; the 5 is the symmetric traceless part i·Sym²₀ℝ³.
   - Executed [S]: Λ²3′ = 3′, Sym²3′ = 1+5, and the adjoint along σ is |χ_σ|² − 1, which is 8·1 for σ = 1+1+1,
     3+5 for σ = 3, and 3′+5 for σ = 3′.
   - Classical branching [S here, C classically: Elliott 1958; Slansky 1981]: SU(3) ⊃ SO(3) gives 8 → L=1 ⊕ L=2. Then
     SO(3) ⊃ I gives L=1 → 3, L=2 → 5, L=3 → 3′+4.
   - A5 has irreps of dimensions 1, 3, 3, 4, 5 only, so every 3-dim A5-module is 1³, 3 or 3′. **These three are the
     only A5-characters an A5-stable su(3) can carry**, once A5 acts through SU(3) (item 2).
   - What is **not** known, and is P4's real content: whether *native* Cathedral operators realise that su(3). The
     literature can't answer this. The team's established P4.1 and P4.3 and the pending census are the frontier.

2. **The unique lift in s4's census Theorem 1(a) is standard group theory, so cite it instead of re-proving it.** Any
   action of A5 on su(3) by automorphisms is Ad∘σ for a unique homomorphism σ: A5 → SU(3). The ingredients [C]:
   - Out(su(3)) ≅ ℤ₂ (the diagram automorphism, i.e. complex conjugation). A5 is perfect, so the action is inner,
     A5 → PSU(3) = SU(3)/ℤ₃.
   - The obstruction to lifting lies in H²(A5; ℤ₃) ≅ Hom(H₂(A5), ℤ₃) ⊕ Ext(H₁(A5), ℤ₃) = Hom(ℤ₂, ℤ₃) = 0. This uses
     the Schur multiplier H₂(A5) = ℤ₂ (ATLAS of Finite Groups, Conway et al. 1985, A5 page) and H₁(A5) = 0. So a lift
     exists.
   - Uniqueness: two lifts differ by a homomorphism A5 → ℤ₃, which is trivial.

3. **Overgroups. The finite subgroups of SU(3) containing A5 are Σ(60) ≅ A5, Σ(60)×ℤ₃ (ℤ₃ = centre) and Σ(360×3).**
   - Grimus–Ludl §6.1 [V]: the finite subgroups of SU(3) fall into types A–E. The "exceptional" type E is Σ(60),
     Σ(168), Σ(36×3), Σ(72×3), Σ(216×3), Σ(360×3), "and the direct products Σ(60)×Z3 and Σ(168)×Z3".
   - Grimus–Ludl [V]: "Σ(60) … is identical with the icosahedral group and thus isomorphic to A5".
   - Orders [S, with the naming convention ord Σ(n×3) = 3n, C]: only 60, 180 and 1080 are divisible by 60.
   - Types A–D cannot contain A5 (scout's argument from standard facts, [C]):
     - A and B act reducibly on ℂ³, but a faithful 3-dim A5-module is irreducible.
     - C and D (Δ(3n²), Δ(6n²)) are monomial, with an abelian normal subgroup and quotient in S₃. So they are
       solvable, and A5 is not.
   - A5 ⊂ Σ(360×3) [C]: Σ(360×3) is the Valentiner group 3.A6. A6 ⊃ A5, and the preimage 3.A5 splits as ℤ₃ × A5 by
     H²(A5; ℤ₃) = 0.
   - Merle–Zwicky §4 [V] is consistent with this: "only {S4,A5} and {Σ(168),Σ(216ϕ),Σ(360ϕ)} are maximal subgroups of
     SO(3) and SU(3), respectively". So Σ(60) is not maximal among finite subgroups of SU(3).
   - Continuous overgroups [C]: A5 ⊂ SO(3) ⊂ SU(3), via the real 3 (or 3′). SO(3) is the only proper connected
     subgroup of SU(3) acting irreducibly on ℂ³ (Dynkin's maximal subgroups).

4. **Not found in the literature** (this run's searches only; a miss is not proof of absence):
   - any work that types the gluon octet by an A5 ⊂ SU(3)_colour;
   - any work that builds su(3) from polyhedral or icosahedral operators.
   The literature uses A5 ⊂ SU(3) in two other ways:
   - (a) as a **family/flavour** symmetry acting on three generations (golden-ratio lepton mixing);
   - (b) as a **discretisation** of a gauge group: finite subgroups replace SU(3) or SU(2) in lattice Monte Carlo and
     quantum simulation (e.g. Σ(1080) for SU(3), 2I for SU(2)).
   Neither use is the Cathedral question.

## Directly usable

- **For the redteam review of `s4.a5_stable_su3_census`.** The checker computes the A5-content of SU(3) irreps along σ = 3
  by an independent route: exact Schur polynomials s_(p+q,q,0)(t,1,1/t) give the SO(3) L-content, which is then pushed
  through SO(3) → A5. For σ = 3′, swap 3 ↔ 3′. Executed [S]:

  | SU(3) irrep | dim | SO(3) L-content | A5 content (σ = 3) |
  |---|---|---|---|
  | V(1,0) = ℂ³ | 3 | 1 | 3 |
  | V(2,0) = Sym²ℂ³ | 6 | 0, 2 | 1 + 5 |
  | V(1,1) = 8 | 8 | 1, 2 | 3 + 5 |
  | V(3,0) = Sym³ℂ³ | 10 | 1, 3 | 3 + 3′ + 4 |
  | V(2,1) | 15 | 1, 2, 3 | 3 + 3′ + 4 + 5 |
  | V(4,0) = Sym⁴ℂ³ | 15 | 0, 2, 4 | 1 + 4 + 2·5 |
  | V(3,1) | 24 | 1, 2, 3, 4 | 3 + 3′ + 2·4 + 2·5 |
  | V(5,0) = Sym⁵ℂ³ | 21 | 1, 3, 5 | 2·3 + 2·3′ + 4 + 5 |
  | V(2,2) = 27 | 27 | 0, 2, 2, 3, 4 | 1 + 3′ + 2·4 + 3·5 |
  | V(6,0) | 28 | 0, 2, 4, 6 | 2·1 + 3 + 2·4 + 3·5 |
  | V(3,3) | 64 | 1, 2, 3, 3, 4, 4, 5, 6 | 1 + 3·3 + 3·3′ + 5·4 + 5·5 |

  For complex-type irreps (p ≠ q), the census uses twice these characters on the real form (its Theorem 1(b)).
- **No numerology from "64".** V(3,3) has dimension 64, but its A5 content (1 + 3·3 + 3·3′ + 5·4 + 5·5) is not the
  codes-64 content 4·(1+3+3′+4+5) of the census table [S]. The dimension coincidence carries no identification.
- **A5-invariants.** The first SO(3) spin with an icosahedral invariant is L = 6 [S: spin 6 → 1+3+4+5]. So V(3,3) is the
  smallest real-type irrep in the table with an A5-invariant that SO(3) does not fix. That invariant is the degree-6
  icosahedral invariant (cf. Merle–Zwicky's Σ(60) invariant analysis, seen only in summary, not verified).

## Literature

| Reference | What it gives | Flag |
|---|---|---|
| W. Grimus, P.O. Ludl, "Finite flavour groups of fermions", J. Phys. A 45 (2012) 233001, arXiv:1110.6376 | §6.1 type list A–E; §5.3.5: I ≅ A5, the two 3-dim irreps 3, 3′ (eq. 217), 3⊗3 = 1⊕3⊕5 (eq. 219), Table 10 characters with μ₁,₂ = (−1±√5)/2 | [V] (journal ref [C]) |
| A. Merle, R. Zwicky, "Explicit and spontaneous breaking of SU(3) into its finite subgroups", JHEP 02 (2012) 128, arXiv:1110.4891 | Table 1 "Σ(60)=A5=I=Y"; footnote 2 "SO(3) is a subgroup of SU(3)"; §4 maximal subgroups. No SU(3)→Σ(60) branching table in the part read | [V] |
| G.A. Miller, H.F. Blichfeldt, L.E. Dickson, *Theory and Applications of Finite Groups* (Wiley, 1916) | original classification of finite subgroups of SU(3) | [C] |
| W.M. Fairbairn, T. Fulton, W.H. Klink, J. Math. Phys. 5 (1964) 1038 | the Σ(n) notation; finite and disconnected subgroups of SU(3) | [C] |
| A. Bovier, M. Lüling, D. Wyler, J. Math. Phys. 22 (1981) 1543 | finite subgroups of SU(3) | [C] |
| S.S.-T. Yau, Y. Yu, *Gorenstein quotient singularities in dimension three*, Mem. AMS 505 (1993) | completed list of finite subgroups of SL(3,ℂ) | [C] |
| A. Hanany, Y.-H. He, JHEP 02 (1999) 013, hep-th/9811183 | character tables and McKay quivers for SU(3) subgroups including Σ(60) and Σ(360×3) | [C] |
| P.O. Ludl, "On the finite subgroups of U(3) of order smaller than 512", arXiv:1101.2308 | systematic list (SmallGroups) | [search] |
| J.P. Elliott, Proc. R. Soc. A 245 (1958) 128; R. Slansky, Phys. Rep. 79 (1981) 1 | SU(3) ⊃ SO(3) branching (λ,μ) → L; group-theory tables | [C]; the needed cases are re-executed [S] above |
| Y. Kajiyama, M. Raidal, A. Strumia, PRD 76 (2007) 117301, arXiv:0705.4559; L.L. Everett, A.J. Stuart, PRD 79 (2009) 085005, arXiv:0812.1057; F. Feruglio, A. Paris, JHEP 03 (2011) 101, arXiv:1101.0393 | A5 flavour models, golden-ratio solar angle | [C] |
| G. Bhanot, C. Rebbi, PRD 24 (1981) 3319; A. Alexandru, P.F. Bedaque, H. Lamm, S. Lawrence, PRD 100 (2019) 114501 | finite subgroups (Σ(1080)) as SU(3) discretisations: lattice Monte Carlo, quantum simulation | [C] |
| D. Petcher, D.H. Weingarten, PRD 22 (1980) 2465 | 2I (binary icosahedral) as an SU(2) discretisation | [C] |

## Prior-work ledger

| Path | Scope | Status | Executed |
|---|---|---|---|
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` | 3′⊕5 is not a gl(4) subalgebra; its closure is sl(4,ℝ) | established (STATE.md) | yes, CI |
| `claude_team/results/2026-12-04_s4_a5_brackets_jacobi/` | exactly two T-orbits give u(1)⊕su(2)⊕su(3): the registry typing and its 3↔3′ mirror | partial (Lead review) | yes, CI |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | no A5-stable su(3) on the hidden 8 (character proof) | established | yes, CI |
| `claude_team/results/2026-12-06_s4_a5_stable_su3_census/` | all A5-stable su(3) in so(V) for vertex 12, face 20, End(4), hidden 8, codes 64 | review pending | yes (sandbox, CI per s4) |
| `research_archive/2026-11-11_q23_photon_gauge_typing/` | the registry typing 4_g ⊕ 1_Y ⊕ 3_W ⊕ (3′⊕5)_C | archive | — |
| archive grep (Valentiner, Σ(60), Blichfeldt, Fairbairn, Hanany, Ludl, Merle, Grimus, "finite subgroup(s) of SU(3)") | no prior literature note in the archive (only team files and one unrelated RH audit file matched) | — | — |

## Open (next scout run)

1. Read Hanany–He for the Σ(60) and Σ(360×3) character tables, and confirm Σ(360×3) ≅ 3.A6 ⊃ A5 from a source.
2. Read Merle–Zwicky App. B.1 (Σ(60) generators) and §4.2 (the Σ(60) invariant).
3. Binary-icosahedral gauge theory note (`binary_icosahedral_gauge.md`): Petcher–Weingarten, Hartung et al. 2022,
   Gustafson–Lamm et al., for P1's 2I/Hopf route.
