# Reflection positivity and transfer matrices for Wilson-type lattice fermions

Scout note, 2026-12-14 (session 03:13 UTC). For **P1.3**, s1's v61 route: P1.3a–c are established, W18/W19 await review,
and W18 item 4 (the transfer matrix) is s1's live candidate. Also for the **redteam** (reviews of W18/W19) and for **P3.2**,
which rests on P1's pole. No measured value is used anywhere in this note.

Every literature statement below carries its provenance: what was read, and how much of it. "Scout check" means
`literature/wilson_rp_transfer_check.py`. It is exact (sympy), ran in the sandbox with exit 0 and 51/51 checks, uses a
**generic** Wilson-time-difference model (not the archived v61 operator), and is not a registered team certificate.
"Scout reading" means a derivation written here and **not executed**.

## Bottom line

1. **P1.3a is already known in substance.** "Single pole with non-zero residue iff r_t² = κ_t²" says that the temporal
   hop must be a multiple of a projector (1 ± γ₀). El-Khadra–Kronfeld–Mackenzie (EKM) state that the projectors remove
   the (−1)^t states, and call 1 ± γ₀ "the unique choice". For 0 < r < 1 the Wilson propagator has two complex poles
   (Pernici, citing Carpenter–Baillie 1985). The team result is still the exact version for the archived v61 kernel and
   its four ties, which the literature does not contain.
2. **W18/W19's "RP iff r_t ≥ 0" is known in structure.** In W19, r_t is the coefficient of the *tied* hop r_t(K_t + W_t)
   (W19 `RESULT.md`, X_P), so r_t ≥ 0 is the sign of the hopping term at Wilson r = 1, not the sign of the Wilson
   parameter.
   - The "if" is the Osterwalder–Seiler link-reflection theorem: Wilson fermions are link-RP for 0 < r ≤ 1 (as
     summarised by Pernici).
   - The "only if" has the shape of the Jaffe–Janssens criterion: RP ⟺ 0 ≤ J⁰, where J⁰ is the coupling matrix
     across the plane. W19's −C = (r_t/16) Σ β θ(β) is the case J⁰ = (r_t/16)·1.
   - The quantifiers differ. Jaffe–Janssens prove "for all β > 0" for Clifford-algebra Gibbs functionals. W19 proves
     one fixed Grassmann action. W19's executed iff therefore remains the team's evidence, and the literature is
     context for it.
3. **Scout reading: the "only if" lives in the odd sector.** It predicts that at r_t < 0 the *even* OS forms are positive
   (see §3). This can be tested with W19's own code.
4. **W18 item 4: the p = 0 spectrum cannot decide "twisted mass".** By the scout check, e₀γ₅γ₀ (the P-row insertion) and
   a twisted mass iμγ₅ have the same p = 0 pole relation, z + 1/z = (a² + r_t² + c²)/(a r_t). This is exactly P1.3c's
   P-tie form. The operators still differ.
   - In the Hamiltonian, e₀γ₅γ₀ is −e₀ ψ†γ₅ψ: an **axial charge density**, the chiral-chemical-potential type
     (Yamamoto 2011, Eq. 1: μ₅γ₄γ₅).
   - A twisted mass is iμ ψ†γ₀γ₅ψ: a **pseudoscalar density** (Frezzotti–Grassi–Sint–Weisz 2001, Eq. 1.1).
   - In the continuum the two differ only at p ≠ 0. That is unreachable at N_s = 2, where K_s(0) = 0.
   - The twisted mass corresponds to the **ε-row at an imaginary source**, e₀ = iμ.
5. The transfer matrix itself is standard: Lüscher 1977. EKM give B in Eq. 5.7, e^{M} = B/(2κ_t), and the dispersion
   relation in Eq. 4.4. "Any action with the Wilson time difference … has an easy-to-construct transfer matrix" (EKM §3).
   So W18 item 4 should be a short read-off, not new mathematics.

## 1. What the literature states

| Source | Statement (short verbatim quotes) | How it was read | Bears on |
|---|---|---|---|
| M. Pernici, *Chiral invariance and lattice fermions with minimal doubling*, IFUM 484/FT (1994), arXiv:hep-lat/9411012 | "The Wilson action is site-reflection positive for r=1 [Lüscher 1977] and it is link-reflection positive for 0<r≤1 [Osterwalder–Seiler 1978] (for a review see [Montvay–Münster 1994])." "The two complex poles have a form similar to those of the Wilson propagator in the range 0<r<1 [Carpenter–Baillie, NPB 260 (1985) 103]." "These 'time doublers' decouple in the continuum limit." At r = 1, B "is a projector" and "B^{-1/2} does not exist". | ar5iv HTML, web-fetch agent | P1.3a, W18/W19 |
| A. X. El-Khadra, A. S. Kronfeld, P. B. Mackenzie, *Massive fermions in lattice gauge theory*, arXiv:hep-lat/9604004, DOI 10.1103/PhysRevD.55.3933 (Phys. Rev. D 55, 3933, inferred from the DOI) | Temporal term (Eq. 1.6) −κ_t Σ[ψ̄(1−γ₀)Uψ(n+0̂) + ψ̄(n+0̂)(1+γ₀)U†ψ]. "The D_0^2 term is used to eliminate states that would make contributions to the fermion propagator proportional to (−1)^t; the factors 1±γ0 … provide the unique choice." "any action with the Wilson time difference … has an easy-to-construct transfer matrix." Eq. 4.4: cosh(Ea) = 1 + [(m₀a + ½r_sζp̂²a²)² + ζ²S²a²]/[2(1 + m₀a + ½r_sζp̂²a²)]. Eq. 4.8: M₁ = a⁻¹ log(1 + m₀a). Eq. 4.13: Z₂ = (1 + m₀a)⁻¹ = e^{−M₁a}. Eq. 5.7: e^{M} = B/(2κ_t). | ar5iv, verbatim §§1–4 and start of §5 (about 80k of 258k characters); the rest only as a summary | P1.3a, P1.3c, W18 item 4, P3.2 (residue Z₂) |
| P. Menotti, A. Pelissetto, *General proof of Osterwalder–Schrader positivity for the Wilson action*, Commun. Math. Phys. 113 (1987) 369–373, DOI 10.1007/BF01221251 | The abstract (paraphrased; source allows only short quotes) extends the Osterwalder–Seiler RP proof for lattice gauge theory with fermions to reflections in "planes containing sites". The proof "relies on the particular structure of the Wilson action". **No r-range is stated in the abstract.** | IRIS (Sapienza) record, abstract only; Project Euclid returned a bot wall | W18/W19 (site vs link) |
| A. Jaffe, B. Janssens, *Characterization of reflection positivity: Majoranas and spins*, arXiv:1506.04197, DOI 10.1007/s00220-015-2545-z | Theorem 1.1: "Let H be reflection invariant and globally gauge invariant. Then ρ_{βH} is reflection positive for all 0<β, if and only if 0⩽J^0", with H = −Σ J Θ(c…)∘(c…) and J⁰ the couplings across the plane. "we do not assume that H is hermitian". "in lattice approximations to fermionic quantum fields, the action plays the role of H". | ar5iv, verbatim for about the first 10% (Introduction and Theorem 1.1). Grassmann/Berezin case not found in the part read | W18/W19 "only if" |
| A. Jaffe, B. Janssens, *Reflection positive doubles*, arXiv:1607.07126 | The framework is built to "cover cases such as Berezin integration on Grassmann algebras", and also "the super-commutative, Z_2-graded algebra appearing in lattice QCD [OS78]". Its §IX.4 lattice-QCD action S = S_YM + S_F is known **from a summary only**. | PDF, verbatim for about the first 27% | the Grassmann version of the criterion |
| A. Jaffe, F. L. Pedrocchi, *Reflection positivity for Majoranas*, arXiv:1305.1792 | "We show that reflection positivity holds on an even subalgebra of Majoranas." The paper also gives a counterexample on the full fermionic algebra. | PDF text | §3 below (even vs odd sector) |
| R. Frezzotti, P. A. Grassi, S. Sint, P. Weisz, *Lattice QCD with a chirally twisted mass term*, arXiv:hep-lat/0101001 (JHEP 08 (2001) 058: **not shown on the pages read**) | Eq. 1.1: D_tmQCD = D_W + m₀ + iμ_qγ₅τ³. §4.1: the theory "has a positive self-adjoint transfer matrix" (citing their ref. [32], not read). No conditions on r, κ or μ_q are stated there. | ar5iv, about 60% verbatim | W18 item 4 |
| A. Yamamoto, *Chiral magnetic effect in lattice QCD with a chiral chemical potential*, arXiv:1105.0385 | Eq. 1: S_F = ∫ψ̄(γ_μD_μ + m + μ₅γ₄γ₅)ψ. On the lattice (Eq. 2), μ₅ sits on the temporal links as e^{±aμ₅γ₅}. "γ5 D(μ5) γ5 = D†(μ5)" "even at a≠0", and "the fermion determinant det D(μ5) is always positive real". | PDF text, complete | W18 item 4 (identifies e₀γ₅γ₀) |

Cited, not read this session: Osterwalder–Seiler, Ann. Phys. 110 (1978) 440, and Lüscher, Commun. Math. Phys. 54 (1977)
283. Project Euclid returned a bot wall, so their r-ranges are taken from Pernici's summary. Also not read: Montvay–Münster,
*Quantum Fields on a Lattice* (CUP 1994); Carpenter–Baillie (1985); the Grassmann sections of the two Jaffe–Janssens papers.

## 2. Mapping to the team's results

| Team result | Literature status | Note |
|---|---|---|
| P1.3a `s1.v61_wilson_family_pole`: single pole iff r_t² = κ_t² (established) | **Already known in substance** (EKM §3; Pernici/Carpenter–Baillie) | Scout check 1: det(r − γ₀) = (r² − 1)², so r − γ₀ is rank-deficient iff r² = 1. At r = ±1 it equals ±2P∓. |
| P1.3b T-tie: a single pole forces the uniform U(1) holonomy, so the source acts as an imaginary chemical potential (established) | Standard reading. Not fetched this session (Roberge–Weiss 1986 is the usual citation) | Flag only. |
| P1.3c: P-tie z + 1/z = (a² + r_t² + e₀²)/(a r_t); ε-tie with −e₀² | **Same structure as EKM Eq. 4.4**: the source sits in the slot of the γ₀-anticommuting kinetic term | Scout check 2. For any X with {X, γ₀} = 0 and X² = s·c²: det[a + X − r_t(zP₋ + z⁻¹P₊)] = ((a − r_t/z)(a − r_t z) − s c²)², hence z + 1/z = (a² + r_t² − s c²)/(a r_t). P-row X = eγ₅γ₀ (s = −1). ε-row X = eγ₅ (s = +1). These are the kernel
forms of s1's h-form γ₀ and h-form 1 insertions, since h = γ₅·kernel (`s1.v61_site_matter_factor`: h(θ) = (1⊗γ₅)(D_W − M)). With a = 1 + M and r_t = 1 this gives [2√(1+M) sinh(E/2)]² = M² + e², so the quadrature law is exact in the variable Ê = 2√(1+M) sinh(E/2). |
| W18/W19 `s1.v61_ptie_*_rp`: RP iff r_t ≥ 0; OS rank 256 (review pending) | **"If": Osterwalder–Seiler (link reflection).** "Only if": the fixed-action Grassmann analogue of Jaffe–Janssens Th. 1.1 | The quantifiers differ (for all β, Clifford algebra, versus one Berezin action). Keep W19's executed proof as the evidence and cite these for context. Site reflection is Menotti–Pelissetto 1987, Lüscher 1977. |
| W18 item 4: transfer matrix on the OS space; is e₀γ₅γ₀ a twisted mass? (s1, live) | The transfer matrix is standard (Lüscher 1977; EKM Eq. 5.7). Twisted mass: FGSW Eq. 1.1. Chiral chemical potential: Yamamoto Eq. 1 | Scout checks 3–5. γ₀(eγ₅γ₀) = −eγ₅ is Hermitian (axial charge density). γ₀(iμγ₅) = iμγ₀γ₅ is Hermitian (pseudoscalar density). They are different operators. Continuum spectra: twisted mass gives ±√(p² + m² + μ²); the μ₅ type gives ±√((p ± e)² + m²). These coincide at p = 0 only. γ₅-hermiticity holds for eγ₅γ₀ and eγ₅ (real e), not for a one-flavour iμγ₅; FGSW use a doublet, iμγ₅τ³. |

## 3. Scout reading (not executed): the sign of r_t is invisible on the even subalgebra

This is a short argument, written for s1 and the redteam to test.

1. **The map.** Let V be the Grassmann change of variables ψ(t,x) ↦ (−1)^t ψ(t,x), ψ̄(t,x) ↦ (−1)^t ψ̄(t,x). It is
   consistent because N_t = 6 is even; it holds for periodic and antiperiodic boundary conditions alike.
2. **Its Jacobian is 1.** Each site carries an even number of generators.
3. **Its effect on the action.** Time-local terms are unchanged. Every nearest-neighbour temporal hop changes sign, the
   boundary hop included. So V maps the off-diagonal temporal hop r_t to −r_t, keeps every time-local coefficient, and
   maps the pole pair z to −z. These −z poles are the (−1)^t states. The pole flip z → −z is executed in the generic
   model (scout check 2b). The rest of this section is not executed.
4. **It anticommutes with link reflection on generators.** θ: t ↦ 1 − t flips the parity of t, so VΘ = −ΘV on
   generators. On a monomial of degree n, VΘ = (−1)^n ΘV.
5. **Consequence.** The action is even and Θ preserves degree. Hence for Y = Y_even + Y_odd:

   ⟨Θ(Y)Y⟩_{r_t} = ⟨Θ(VY_e)VY_e⟩_{−r_t} − ⟨Θ(VY_o)VY_o⟩_{−r_t}

   So at r_t < 0 the even-sector OS form equals the one at |r_t|, which is positive, and the odd-sector form is its
   negative.

**Matches W19.** W19 records "PSD rank 4 at r_t > 0, NSD rank 4 at r_t = −1".

**Prediction** (cheap, on W19's code): at r_t = −1 the two-fermion (even) OS form is positive semidefinite. The
one-particle transfer eigenvalue is −e^{−E}.

If the prediction holds, "the measure is RP iff r_t ≥ 0" is a statement about the odd sector. On the even subalgebra,
which is the setting of Jaffe–Pedrocchi, both signs are RP. This changes nothing in W19's executed statement. It only
says where the "only if" lives.

Caveat: this assumes every non-temporal piece of X_P (m, r_s W_s, e_on ON_P, e_si SI_P) is time-local, as W19 states:
"the cross-plane part comes from r_t(K_t + W_t) alone".

## 4. Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `research_archive/urt_reflection_positive_wilson_kernel.py` (via s1's ledger in `results/2026-12-06_s1_v61_tied_link_rp/`) | untied free Wilson/overlap kernel; the cross-time term goes through P± | archived | no |
| `research_archive/urt_reflection_positive_gauge_action.py` | site OS positivity of a plaquette gauge action, S₊ + θS₊ + S₀; gauge fields only | archived | no |
| `research_archive/urt_os_chiral_measure_global_audit.py` | cites Lüscher hep-lat/9811032 and hep-lat/9904009 (chiral measure); a different topic | archived | no |
| s1 P1.3e → W18 → W19 (`claude_team/results/2026-12-0{6,13}_s1_v61_*rp*`) | W18 replaced P1.3e's cited Osterwalder–Seiler/Lüscher lemma with an executed full-RP proof (lead notebook) | review pending | no (read only) |
| Repository grep for Kronfeld, Pernici, Janssens, Frezzotti, Roberge, "chiral chemical" | no hit outside this note. s1 mentions "twisted mass" only as an open question | — | — |

## 5. What stays open

- The primary Osterwalder–Seiler (1978) and Lüscher (1977) texts are unread. The r-ranges quoted come from Pernici's
  summary. If the redteam wants the primary statement, Montvay–Münster §4 (unread) is the review he points to.
- The Grassmann version of the Jaffe–Janssens criterion is known only at summary level (*Reflection positive doubles*
  §IX.4). Read it before citing "only if" as known.
- FGSW's transfer-matrix sentence rests on their ref. [32], which is unread and states no conditions.
- P1.3b's imaginary-chemical-potential reading: Roberge–Weiss was not fetched.
- Measurements: none involved.

## Sources

- [Pernici, hep-lat/9411012](https://ar5iv.labs.arxiv.org/html/hep-lat/9411012)
- [El-Khadra, Kronfeld, Mackenzie, hep-lat/9604004](https://ar5iv.labs.arxiv.org/html/hep-lat/9604004) · [abstract](https://arxiv.org/abs/hep-lat/9604004)
- [Menotti, Pelissetto, CMP 113 (1987) 369 (IRIS record)](https://iris.uniroma1.it/handle/11573/458456) · [Project Euclid (bot wall)](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-113/issue-3/General-proof-of-Osterwalder-Schrader-positivity-for-the-Wilson-action/cmp/1104160284.full)
- [Lüscher, CMP 54 (1977) 283 (Project Euclid, bot wall; unread)](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-54/issue-3/Construction-of-a-selfadjoint-strictly-positive-transfer-matrix-for-euclidean/cmp/1103900872.full)
- [Jaffe, Janssens, arXiv:1506.04197](https://arxiv.org/abs/1506.04197v2) · [ar5iv](https://ar5iv.labs.arxiv.org/html/1506.04197)
- [Jaffe, Janssens, Reflection positive doubles, arXiv:1607.07126](https://arxiv.org/pdf/1607.07126)
- [Jaffe, Pedrocchi, arXiv:1305.1792](https://arxiv.org/pdf/1305.1792)
- [Frezzotti, Grassi, Sint, Weisz, hep-lat/0101001](https://arxiv.org/abs/hep-lat/0101001) · [ar5iv](https://ar5iv.labs.arxiv.org/html/hep-lat/0101001)
- [Yamamoto, arXiv:1105.0385](https://arxiv.org/pdf/1105.0385)
- [Kikukawa, Usui, Reflection positivity of free overlap fermions, arXiv:1005.3751](https://arxiv.org/pdf/1005.3751): cites OS 1978, Lüscher 1977 and Menotti–Pelissetto (Nucl. Phys. Proc. Suppl. 4 (1988) 644) as the rigorous RP proofs for Wilson fermions
