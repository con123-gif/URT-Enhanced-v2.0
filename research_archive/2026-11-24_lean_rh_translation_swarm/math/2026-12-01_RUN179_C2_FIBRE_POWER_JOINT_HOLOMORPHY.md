# RUN179 — fibre-power joint holomorphy at the first immersion consumer

**Date:** 1 December 2026

**Lane:** MATH / Translator

**Status:** one source-matched downstream implication at `isHolImmersionAt_datumPoint`; conditional pending independent audit; the two theta holomorphy receivers are independently accepted; derivative injectivity remains separate

## Pinned intake and exact frontier

- Cathedral intake: `03cc2cef6a7d2f84d9656416ad3cd2ddf79d0aa9` on `newtons-cathedral`.
- Mission / spine / ledger / board blobs: `d659bda372380d2f4ce11ced0abb469a0bff9e64`, `38535ea502337b991a57f8105d1c93140d5884e4`, `5de1b177b8da5b00ee2266a142525b57ca9f8a19`, `93d1064ae46933afb595af9c8c5fd9aee72aa5cb`.
- Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Accepted total-family field: RUN178 report blob `63adc7af5026ada47d5506344736dde47c9d01f4`, verifier blob `d3c9a700e0f0473fa9cfbf678593981f3e9eb133`, independent audit blob `3339ef0b05f6ef535af6f8cef8874dc4b7ad2874`.
- Actual consumer: `grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean`, blob `b49eb22689f215ae9d81ccad33b24eff8e7fe961`, SHA-256 `420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784`, lines 72–90.
- Fibre-power and datum-point definitions: `grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean`, blob `351bd08e69b067f029357acbe4de7f8d7e87d6ac`, SHA-256 `08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737`, lines 34–40, 123–179, 242–245.
- Joint-monomorphism and analytic-composition lemmas: `grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`, blob `eaa6bde4656b02bb0307bedc120a6885de21457b`, SHA-256 `84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9`, lines 158–169 and 206–207.
- Moving ball point: `grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean`, blob `08ef4face0ff09f68b97acd5ba98146ff6437ff0`, SHA-256 `9c62a1dfd07aaa5ee75419df7559c08bdd7c8147c3741b92d219035a785731de`, lines 118–122.
- Original period lift and full torsion structure: `grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean`, blob `acf69cc1edaed9e6ec6523f85aae7d5a35f9f192`, SHA-256 `7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6`, lines 31–45, 92–98 and 121–142.
- Fibre projective embedding retained: `grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean`, blob `bd3ea7d6355f81c816e7811596193b0a27612b99`, SHA-256 `45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123`, lines 128–145.

The first use of the accepted field is `UniversalFamily.lean:77`: it supplies the hypothesis `U.holomorphic f _ hp` to the already proved `AnalyticFamily.holomorphic_immersive`, producing a base-object immersion `I`. This run does not rederive that theorem. Its new contribution is the next expression, lines 80–84: the `HasGermAt.of_jointly_mono` proof that the complete datum point in the fibre power is holomorphic. Lines 85–90, which prove tangent injectivity, remain the exact next unprocessed step.

## 1. Statement and retained quantifiers

Retain the source context: a field `E` with `CMBase E`, PEL datum `D`, universal family `U` over `R`, an analytic family `f`, a natural number `ν` with `[NeZero ν]`, vectors `P : Fin ν → _`, a nonzero arithmetic level `𝔪`, a parameter point `p=(b,z)`, and `hp:b∈f.U`. Define

\[
K=\operatorname{NonzeroTorsion}_{\mathfrak m}(D.\operatorname{Index})\;\sqcup\;\operatorname{Fin}(\nu). \tag{1}
\]

The datum point is valued in the `K`-fold fibre power of the abelian scheme. Put

\[
\Psi(q)=U.\operatorname{datumPoint}_{\mathfrak m}
          \bigl(f.\operatorname{ballPoint}_P(q)\bigr).1. \tag{2}
\]

The implication proved here is

\[
\boxed{\operatorname{HolomorphicAt}(\Psi)(p).} \tag{3}
\]

This is the term named `H` by the continuation on line 80. Together with a later tangent-injectivity proof it will form `IsHolImmersionAt`; (3) alone is not immersion.

The source first rewrites (2) by `IsPt.eq_datumPoint` using the *same* model `U.model (f,q.1)`. Thus no independently chosen lift, frame, level point, or uniformisation is introduced. The point becomes `ThetaObject.pointOf` with components given by the model's original full torsion structure and the original vectors of `ballPoint`.

## 2. Holomorphy of every fibre projection

Let \(\pi_k\) be the `k`-th projection from the fibre power to the abelian scheme. We prove

\[
\operatorname{HolomorphicAt}(q\mapsto\Psi(q)\mathbin{\gg}\pi_k)(p)
\quad(k\in K). \tag{4}
\]

There are two branches.

### Torsion branch

For `k=inl(s)`, the full structure of the model uses the fixed original frame and the original rational lift. If

\[
r_s=\operatorname{toRealVectors}
       (\operatorname{ratLift}(f.\operatorname{frame},s)), \tag{5}
\]

then the projected point is the accepted total-family uniformisation evaluated at

\[
g_s(q)=\bigl(q_1,Q_{q_1}r_s\bigr). \tag{6}
\]

The vector \(r_s\) is fixed while `q` varies, so `f.analyticAt` makes `q↦Q_{q_1}r_s` analytic. Hence \(g_s\) is analytic at `p`. Compose the accepted `U.holomorphic` field at `g_s(p)` with this analytic map using `HolomorphicAt.comp`; the result is (4) for the torsion projection. The nonzero chart denominator and localized `G/H^n` denominator are exactly those already audited inside `U.holomorphic`; analytic composition pulls back their neighbourhoods and introduces no new division.

### Moving-vector branch

For `k=inr(i)`, the `i`-th vector of `ballPoint P q` is

\[
Q_{q_1}^{-1}(q_2(i))+P_i. \tag{7}
\]

The model map `m.π` applies the *same* period map before uniformisation. Cancel before taking derivatives or norms:

\[
\boxed{
Q_{q_1}\bigl(Q_{q_1}^{-1}(q_2(i))+P_i\bigr)
=q_2(i)+Q_{q_1}P_i. }
\tag{8}
\]

Therefore this projection is the accepted total-family uniformisation composed with

\[
g_i(q)=\bigl(q_1,q_2(i)+Q_{q_1}P_i\bigr). \tag{9}
\]

Coordinate evaluation `q₂↦q₂(i)` is complex-linear and analytic; `q₁↦Q_{q₁}P_i` is analytic by `f.analyticAt` applied to the fixed original `P_i`. Thus \(g_i\) is analytic, and `HolomorphicAt.comp` again proves (4). Equation (8) is the least-resistance simplification in this receiver: differentiating the moving inverse separately would add a false obligation and obscure exact cancellation.

These are the two cases implemented by the source tactic

```lean
by rintro ⟨⟩ <;> simp <;>
  apply (U.holomorphic f _ hp _).comp (g := (Prod.fst ·, _))
    (ContDiffAt.analyticAt _) <;> (try simp) <;> fun_prop
```

at lines 83–84.

## 3. Why the projections are jointly monomorphic

The index type `K` is nonempty because `[NeZero ν]` makes `Fin ν` nonempty, hence `inr` supplies an element even without using a torsion class. This is the exact role of `ofNonempty` on line 82.

Suppose `x,y` are two test morphisms into the fibre power and

\[
x\mathbin{\gg}\pi_k=y\mathbin{\gg}\pi_k\qquad\text{for every }k\in K. \tag{10}
\]

Choose `k₀=ofNonempty`. Composing the equality at `k₀` with the abelian scheme structure map proves that `x` and `y` have the same map to the universal base. For each `k`, (10) gives equality of the corresponding underlying component. The exact extensionality theorem `fibrePower_ext_iff` (`UniversalPoints.lean:178–179`) now yields `x=y`. This is precisely the source term

```lean
fun e ↦ OverMorphism.ext
  (fibrePower_ext_iff.2 ⟨
    by simpa using congr($(e ofNonempty).1 ≫ U.family.A.hom),
    (congr($(e ·).1))⟩)
```

The nonempty condition cannot be discarded: for an empty fibre power there are no projections from which to recover a varying map to the intermediate universal base.

## 4. Assembly by the existing projective germ theorem

Each projection target is the same projective abelian family, so it has the required projective embedding. The fibre power is proper over `Spec R`. Equations (4) and (10) meet the hypotheses of `HasGermAt.of_jointly_mono` (`HolomorphicFamily.lean:158–169`). The family (2) has one fixed composite structure point in `Spec R`, supplied natively by

```lean
(by simp; rfl)
```

and not inferred from connectedness. The jointly-monomorphic lemma forms product homogeneous coordinates from the analytic coordinate systems of all projections, retains a nonzero product coordinate, and invokes the already corrected localized affine-germ argument. Its conclusion is exactly (3).

Thus the accepted chart-to-uniformisation field is propagated through every actual component and then reconstructed into the full fibre-power point. The original frame, `ratLift`, moving period map, vectors `P`, unit neighbourhoods, chart denominator and localized denominator all remain in their native contexts.

## 5. Downstream boundary

After obtaining (3), lines 85–90 must still prove that a total first-order jet has zero tangent only in the zero direction. The native proof first composes the jet with the fibre-power structure map and uses the previously obtained base immersion `I.2` to kill the base tangent. It then composes with every `inr(i)` projection and uses `Uniformisation.immersive_of_isPullback` to kill all fibre coordinates. None of those derivative/jet implications follows from (3) alone; they remain the next exact frontier.

Adaptive branching considered differentiating `Q_b^{-1}`, proving the whole fibre-power map directly in one chart, or projecting first. Equation (8) removes the inverse before analysis. The projection route then reuses the accepted `U.holomorphic` state for both index branches and merges them only after their quantified contexts agree. The direct-chart route duplicates the existing `of_jointly_mono` proof and was rejected. This is a local context-sensitive reduction, not a benchmarked URT advantage or an `O(N)` general proof-discovery claim.

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run179_c2_fibre_power_joint_holomorphy.py
RUN179 C2 FIBRE-POWER JOINT HOLOMORPHY: PASS
checks=6034561 failures=0

python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run179_c2_fibre_power_joint_holomorphy.py
PASS
```

The verifier authenticates the current live documents, accepted RUN178 receipts, six pinned source files, both projection branches, the exact cancellation (8), nonempty `ofNonempty` recovery, `fibrePower_ext_iff`, fixed structure point, and next jet consumer. Finite-field controls test (8) for invertible noncommuting matrices, component reconstruction for nonempty products, and the empty-index counterexample. These are algebraic regression controls, not a Lean replay or proof of complex analyticity.

Rejected routes and failed stronger statements: differentiating the moving inverse before cancellation; a new frame, torsion lift, or uniformisation; assuming a globally nonzero chart coordinate; conflating a Cartesian product with the fibre product; omitting `[NeZero ν]`; claiming the total map immersive from holomorphy; or retiring either theta receiver. No CI job, native engine run, source deletion, dependency retirement, RH proof, or A1–C3 closure is claimed. Current recorded status is a 13,387-word spine after two accepted editorial cuts, verified native subtraction zero, A1–C3 OPEN, D/E conditional, and the ten-page target unmet.

**RESUME HERE:** independently audit equations (6)–(10) against `ThetaModuli/UniversalFamily.lean:79–84`, especially the full torsion lift, exact period cancellation, the `[NeZero ν]` witness used by `ofNonempty`, and recovery of the intermediate base map. If accepted, translate only the jet-injectivity continuation at lines 85–90, preserving `I.2`, the pullback uniformisation and every fibre coordinate.
