# RUN169 — C2 rigidity and exact coordinate-bundle reconstruction

**Date:** 1 December 2026
**Lane:** MATH
**Status:** source-matched reconstruction of the actual rigidity receiver; first manuscript-unpaid analytic supplier isolated; no new Lean theorem

## Pinned intake and exact scope

- Cathedral `newtons-cathedral` intake: `59d91db026731113ba5719c0b5c648888bace92b` (the intervening character-box checkpoint changes only `specialists/character_boxes/2026-12-01_C2_GENERIC_KERNEL_AND_SINGLETON_RECEIVER.md`; it does not overlap this rigidity audit).
- Mission / live spine / live ledger / manager-board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `1ad4446afc188f979f286faa7d3cd286f097738a`, `5d73ebf663dc9832cb7831c62645d67bacb0539e`, `a35585bd64584f8f67b204b25a61cd06ace614ca`.
- Direct predecessor: RUN168 blob `16ca033d50f0c2865964fb92a422a5b07191170a`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Primary source: `grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean`, blob `14bbae52b66264c378408640299431ed179755ca`, SHA-256 `fef6b0319c6521343d21faa443402a889badfa957259ffd136b134c5f7c4a2c2`, lines 23–77.
- Exact consumer: `Lib/Shimura/Uniformisation/LiftedIsogenies.lean`, blob `c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d`, SHA-256 `3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737`, lines 137–147.
- Direct suppliers: `ThetaCoords.lean` `b0e264cee20e4bc9c79c486b2a7fdceefec16e97`; `SerreSaturation.lean` `dc81e808943938ebddf839c58442963932bc6d50`; `ConstantFunctions.lean` `0b626061985054b1508b226e1ff79617b2050b8a`; `ThetaStructure.lean` `f3d41997e6439881323f151b18a985d78ccfbbb1`; `ComplexComparison.lean` `c793a64ee6c2dfc39e5d47f28dc611056a1b1aad`; `ThetaOrthogonality.lean` `759f783ca424063e815a89a9626fed7be4eba028`; `SectionLifts.lean` `10a2a6f648b48ff77ea48f81e908ec85da4044ac`.

Retain every source hypothesis: a CM base field `E`; the PEL datum `D`; a valuation ring `O` with fraction field `ℂ`; a finite-dimensional complex space `W`; a theta family `X`; an object `y/Spec O` modelled by a complex torus `Y`; an algebraically closed field `k`; a ring map `χ : O →+* k`; and the literal equality `specMap χ ≫ y = x₀`. Nothing below weakens the valuation arc, torus model, projective embedding, theta-coordinate, positive Riemann-form, or odd-level hypotheses.

## 1. What `IsRigid` actually quantifies over

`ThetaCoords.lean:15–20` defines `x₀.IsRigid` as follows. For every commutative **local Noetherian** ring `B`, every object `x/Spec B`, and every base map `b` with `b ≫ x₀ = x`, one must prove the pair

\[
 \operatorname{HasConstFunctions}(A_x/B),\qquad
 \operatorname{span}_B\{X_i(x)\}=H^0(A_x,L_x). \tag{R}
\]

Thus “arbitrary local tests” in RUN168 was too broad. Non-Noetherian local rings are not quantified by this definition. Arbitrary schemes may still occur later as point tests in pairings, but the rigidity base ring in `(R)` is local and Noetherian.

Write the affine map `Spec B → Spec k` as `specMap ϕ`; composing it with `specMap χ` and the equality defining `x₀` exhibits `x` as the pullback of the original valuation-ring object `y`. The first component of `(R)` is then exactly `hasConstFunctions_of_isPullback`: global functions on a base-changed abelian variety are pulled back from `B`, so two `B`-points with the same structural image have the same value under every global function.

## 2. High powers span, but that is not yet rigidity

Apply `eventually_span_coordSection` (`SerreSaturation.lean:38–67`) to the integral abelian variety `A_{x₀}/k`, its projective embedding `L_{x₀}`, and the base change `A_x/B`. Since `B` is Noetherian, there is a threshold `m` such that for every `d≥m`, the degree-`d` coordinate monomials span

\[
 H^0(A_x,L_x^{\otimes d}). \tag{1}
\]

Choose a natural number `c>m` whose image in `k` is nonzero. Such a `c` exists even in positive characteristic: if all integers above `m` vanished, both `m+1` and `m+2` would vanish and their difference would make `1=0`. Put

\[
 M_x=[c]^*L_x.
\]

The theorem of the square identifies `M_x` with `L_x^{\otimes c^2}`. Since `c^2>m`, (1) says that the coordinate monomials of `M_x` span all of `H^0(M_x)`. This is the only use of Serre saturation. It does **not** directly say that the original coordinates of `L_x` span `H^0(L_x)`.

## 3. Descent from `M_x` to the original coordinates

The remainder of `RigidFibres.lean:32–77` pays that missing descent.

1. Pull sections of `M_y=[c]^*L_y` to `M_x`, and use the square/class law to choose a section lift from a suitable power of `L_y` to `M_y`. The finite-flat-surjective map `[c]` and its finite torsion cardinality provide a finite index equivalence `F` for the lifted translations. These are literal section lifts, not equality only in the Picard group.
2. For any test ring and point map `j`, form the finite sum `τ(j)` of pullbacks followed by translations by the sections indexed by `F`. The span statement for `M_x` reduces the desired membership of an arbitrary section of `L_x` to showing that every translated pullback `τ(h^*j)(Qθ)` belongs to the span of the original coordinate sections.
3. Assume one such membership fails. On the complex generic fibre put

\[
 v(z)=\exp_Y(c^{-1}z),\qquad [c]v(z)=\exp_Y(z). \tag{2}
\]

Pulling the given theta coordinates along `v` produces theta coordinates for `M_y`. The translated sum `ω=τ(\mathrm{id})θ` is a genuine section. The complex comparison theorem represents `ω` by a theta function `r` and converts equality of its values on the separating family of complex points into equality of global sections.
4. The key relation `K` at `RigidFibres.lean:63–70` says: if a coordinate-span section `w` is pointwise `bω` on the separating family, then its residue behaviour is governed by the assumed failed membership. Constant functions are essential here because any two section lifts of the same line-bundle pullback differ by one scalar.
5. Apply `exists_sections_of_translation_stable` (`ComplexComparison.lean:65–92`) to the translation-stable module generated by the coordinates. It produces a nonzero scalar `γ` and finitely many sections whose values do not vanish simultaneously on any dual-lattice orbit over any field-valued point. The valuation-ring dichotomy says either `γ` or `γ⁻¹` is integral. In the first case `K` applied to the produced section contradicts `γ≠0`; in the second, rescale that section by the integral inverse and obtain the same contradiction. Therefore the assumed failed membership is impossible.

Consequently every section of `L_x` is in the span of its original coordinates. Together with constant functions, this proves `(R)` for every local Noetherian pullback and hence `x₀.IsRigid`.

The first manuscript-unpaid supplier is now precise: `ComplexComparison.lean:79` invokes

```lean
h.2.exists_proportional_orbit_lattice
```

whose full statement is `IsAppellHumbert.exists_proportional_orbit_lattice` in `ThetaOrthogonality.lean:223–250`. It is a finite theta-group Schur-orthogonality and valuation-maximality theorem: for positive `B`, `N·L^∨⊂L`, unit `N`, and unit products `c(a)c(-a)`, one nonzero theta family belongs to every translation-stable valuation-ring lattice exactly when a single nonzero scalar multiple of the other family does. This theorem is present in Lean; what remains unpaid is its independent human reconstruction at the exact hypotheses. Serre saturation is not the remaining gap.

## 4. Why the consumer gets literal bundle equality

At `LiftedIsogenies.lean:137–147`, let `x₁` be a pullback of the rigid object, let `x₂` be another theta object over the same local Noetherian ring, and let `j:A_{x₁}→A_{x₂}` be additive and `O_E`-linear. Retain:

- equality of base homomorphisms;
- pairing equality on every test scheme;
- equality of every level section after `j`;
- odd cardinality of the theta index group;
- the original class laws.

Pairing equality and the class laws give the Picard-class identity

\[
 [L_{x₁}]=j^*[L_{x₂}]. \tag{3}
\]

The proof of `IsThetaStructure.pull_eq_of_picClass_eq` (`ThetaStructure.lean:56–74`) upgrades (3) to literal equality:

\[
 j^*L_{x₂}=L_{x₁}. \tag{4}
\]

Indeed, (3) gives a section lift `T`. The two theta laws give translation operators `U,U'`. Because functions are constant, two lifts along the same map differ by a scalar. The resulting operator identity is first checked on coordinate sections and then on every section because the coordinates span. Oddness makes doubling bijective on the finite index group, so the identity holds for every theta index. Finally `pull_eq_of_intertwines` compares the coordinate transition functions and yields (4), not merely isomorphism classes or equality on geometric points.

With (4), base-map equality and the transported level sections, `X.eq_of_list_eq` gives `x₁=x₂`; `X.embeds.ext` gives the required family-map equality. This is exactly the output consumed at `CongruenceStep.lean:113–122` after RUN168's base-map, linearity, pairing and level premises.

## Verification, rejected routes, and status

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run169_c2_rigidity_bundle.py
RUN169 C2 RIGIDITY/BUNDLE: PASS
checks=60 failures=0
```

The verifier authenticates the intake, predecessor, nine source files and named proof anchors. Finite controls check the nonzero-integer choice in positive characteristic, valuation dichotomy, bijectivity of doubling exactly for odd cyclic groups, and failure of extension from a nonspanning coordinate set. These controls are not a Lean replay or a proof of the complex theta theorem.

Rejected routes: treating high-power Serre spanning as degree-one spanning; dropping Noetherianity from `IsRigid`; replacing the separating generic family by residue-field points; assuming `γ` itself is integral instead of using the valuation dichotomy; using Picard-class equality as literal bundle equality; omitting oddness when solving the doubled-index identity; or weakening all-test pairing equality to geometric points. No source deletion, native replay, CI dispatch, axiom scan, compression, RH proof, or `O(N)` discovery claim is made. A1–C3 remain open.

**RESUME HERE:** reconstruct `IsAppellHumbert.exists_proportional_orbit_lattice` at `ThetaOrthogonality.lean:223–250`: preserve positive Riemann form, finite nonzero theta families, valuation domain with fraction field `ℂ`, `N·L^∨⊂L`, unit `N`, and unit `c(a)c(-a)`. Explain the Schur-orthogonality sum and valuation-maximality choice; stop at the first unpaid finite theta-group or valuation lemma. Do not repeat rigidity, Frobenius base-map, unscaled descent, or level transport.
