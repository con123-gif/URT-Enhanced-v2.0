# RUN134 — C1 tau-z Galois-difference audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta for the exact radius caller; **not** a native replay, **not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and source correction

The current manager board assigns this lane to `tau_mul_z_dvd_smul_sub`, preserving
`y ∈ S_B`, `FixesThetaZ`, nonzero `theta(z)`, Frobenius commutation, and both divisibility
stages. The declaration is in the pinned refactored file
`grh/src/Lib/PadicHodge/RadiusLemma.lean`, not in `Kisin/PeriodMatrixBasis.lean`; the latter
is its import. The compact version is in
`grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, immediately before its
actual `radius_lemma` caller.

This run does not edit the canonical spine, ledger, accepted native baseline, schedules, or
protected workflows.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `5c0a3d04df12b6f5857909f1339edf286ffc2c9c`;
- `LIVE_PROOF_SPINE.md` blob `5951c3624c0fd12a950ca5db5f40b48f5ea73086`;
- `LIVE_OBLIGATIONS.md` blob `f3f51831b1ffa0b5f49f6523f71385b82fd50082`;
- RUN133 blob `0148b52baa69b7e326bae45591866f7fe7dfd47a`.

All five mandatory URT checkpoints were reread at blobs
`99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
`52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
`e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
`d1222a0c4b223842a4364dae820ff8caf80e2aee`, and
`da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- refactored `RadiusLemma.lean`, blob `0e7134f44e6cf950892465c145345f4f56208a3a`;
- compact `Comparison/CrystallineLimit.lean`, blob `e3cf139874cd85a9e5642c277e8b51b9343add9a`;
- `Kisin/Bicommutant.lean`, blob `a1935050d4c10b2f1e9340cecda5fc89f04fb28f`;
- `Kisin/Charts.lean`, blob `66c7b2e3a4b585c86555e50fa0da7b09fee84b79`;
- `PeriodRings/CrystallineRings.lean`, blob `d85d97843299b48b5136e532498154a731c938ee`;
- `PeriodRings/Ainf.lean`, blob `aaa8e94df0b15012e4478050e025b117842b10f4`;
- refactored actual caller `Limit/CrystallineLimit.lean`, blob
  `d7747f43e5bdc2bc27761ed5b6109ab0740d8d7d`.

Repository search found RUN133's next-action reference but no completed independent audit of
this exact theorem.

## Exact statement and actual use

Let `c` be a chart, put (S_B=c.\mathrm{bicommutant}\subset B^+), let
(z=c.z), and let (t\in G_p). The theorem states

\[
  c.\mathrm{FixesThetaZ}(t),\quad y\in S_B
  \quad\Longrightarrow\quad
  \tau z\mid t\!\cdot y-y\qquad\text{in }B^+. \tag{1}
\]

Here `FixesThetaZ(t)` is exactly the conjunction

\[
  t\text{ fixes the constants }\Lambda=W(\mathbf F_{p^f})\text{ pointwise},
  \qquad t\!\cdot\theta(z)=\theta(z). \tag{2}
\]

The compact `radius_lemma` applies (1) entrywise to each (W_j\in S_B). It combines this
with the already available hypothesis (	au z\mid(G-1)_{lj}), proving that a sum of
matrix terms minus a scalar multiple of (tW_j-W_j) is divisible by (	au z). Thus (1)
is root-reachable at the successive radius step; it is not an isolated strengthening.

The refactored `CrystallineLimit.lean` chooses a chart `k`, an element (t) with
(t z=[\epsilon]z), and passes `h_fix t.val : k.FixesThetaZ t.val` to `radius_lemma`.
No hypothesis in (1) is manufactured after the call.

## 1. First stage: extract the z-factor

Because (y\in S_B) and (t) fixes (Lambda), `z_dvd_sub` gives a (b\in B^+) with

\[
  t\!\cdot y-y=z b. \tag{3}
\]

This stage uses only the first half of `FixesThetaZ`; it does **not** use
(t\theta(z)=\theta(z)). Its source proof chooses (k,w,x) such that

\[
  p^k y=w+zx,\qquad w\in\Lambda,\quad x\in S_B. \tag{4}
\]

The constant (w) is fixed by (t), while (z\mid t z) because (z) is the
Teichmueller lift of `varpiFlat` and the Galois action preserves its untilt valuation.
Therefore (z\mid t(p^k y)-p^k y). Since (p) is a unit in (B^+), the factor (p^k)
cancels and proves (3).

The membership (y\in S_B) is essential twice already: it supplies (4), and later it is
propagated through every Frobenius iterate.

## 2. The theta-Frobenius test for the quotient

It remains to prove (	au\mid b). The exact `BPlus.dvd_of_thetaBPlus_frobEnd_eq_zero`
criterion, specialized with (s(i)=i+1) and the integral theorem
`tau_dvd_of_theta_frobEnd`, reduces this to

\[
  \theta\!\left(\varphi^{i+1}b\right)=0
  \qquad\text{for every }i\ge0. \tag{5}
\]

The passage from (A_{\inf}) to (B^+) is not formal localization. Its source proof
approximates (p^n b) by an (A_{\inf})-element plus a multiple of (p^n\mu); both
terms satisfy the same theta-Frobenius vanishing test, and the unit (p^n\in B^+)
cancels. RUN133's reflection theorem is not being reused as a shortcut here.

## 3. Produce the numerator vanishing

Fix (i\ge0) and write (Y_i=\varphi^{i+1}y). First clear the (p)-denominator:

\[
  p^kY_i=\operatorname{algebraMap}(a),\qquad a\in A_{\max}. \tag{6}
\]

Frobenius preserves (S_B), so (Y_i\in S_B). Apply
`exists_pow_mul_extendedCoord_eq_add` to (a), (\nu=E), and (M=1). Because the
`oneIndex` extended coordinate is the identity on (S_B), equations (6) and that chart
decomposition give

\[
  p^{k+1}Y_i=s+Ev,qquad s\in S,\quad v\in S_B. \tag{7}
\]

Apply the additive map (x\mapsto\theta(t\!\cdot x-x)) to (7).

- For (s\in S), the full hypothesis `FixesThetaZ(t)` implies
  (t\theta(s)=\theta(s)). This is `smul_theta_of_fixesThetaZ`: fixing
  (Lambda) controls constants and fixing (	heta(z)) extends the equality through the
  chart.
- The (Ev) term vanishes because (	heta(E)=0), also after applying (t).
- The nonzero scalar (p^{k+1}) cancels in the field (O_C).
- The Galois action commutes with Frobenius, so
  (tY_i-Y_i=\varphi^{i+1}(t y-y)).

Consequently

\[
  \theta\!\left(\varphi^{i+1}(t\!\cdot y-y)\right)=0. \tag{8}
\]

This is the only place where the second half (t\theta(z)=\theta(z)) of
`FixesThetaZ` enters: indirectly, through theta-invariance of every (s\in S).

## 4. Divide by the nonzero z-factor after theta

Apply (\varphi^{i+1}) and then (	heta) to (3). Equation (8) becomes

\[
  \theta(\varphi^{i+1}z)\,
  \theta(\varphi^{i+1}b)=0. \tag{9}
\]

Because (z=[\varpi^\flat]), its Frobenius iterates are Teichmueller lifts of positive
(p)-powers of (\varpi^\flat). Thus

\[
  \theta(\varphi^{i+1}z)
  =\operatorname{untilt}(\varpi^\flat)^{p^{i+1}}\ne0. \tag{10}
\]

The source obtains the required nonvanishing from `c.theta_z_ne_zero`, which itself
follows from (	heta(z)\mid p) and (p\ne0). Cancelling (10) in (9) proves (5) for this
(i). Since (i) was arbitrary, the theta-Frobenius criterion gives (	au\mid b).
Combining this with (3) and commuting the two factors proves

\[
  \tau z\mid t\!\cdot y-y, \tag{11}
\]

which is exactly (1).

## Hypothesis ledger

| Premise | Exact use | Not replaceable by |
|---|---|---|
| (y\in S_B) | `z_dvd_sub`; Frobenius stability; `extendedCoord oneIndex = id` | mere (y\in B^+) |
| `FixesLambda(t)` | fixes (w\in\Lambda) in (4); first input to chart theta-invariance | only fixing (	heta(z)) |
| (t\theta(z)=\theta(z)) | extends theta-invariance from constants and (z) to all (s\in S) | `FixesLambda` alone |
| (t\varphi=\varphi t) | identifies the transformed left side of (7) with (8) | an unproved equivariance slogan |
| (	heta(E)=0) | kills the error term (Ev) in (7) | smallness of (E) |
| (	heta(z)\ne0) | cancels the first factor in (9) | (z\ne0) in (B^+) alone |
| integral tau criterion | converts all vanishings (5) into (	au\mid b) | one finite set of Frobenius tests |

No convergence estimate, matrix invertibility, RH assumption, or finite truncation proves
(11). The infinitely quantified theta-Frobenius criterion is an actual supplier.

## Adaptive reduction and rejected routes

The local state had three plausible branches.

1. **Selected:** (z\)-divisibility first, then the theta-Frobenius test for the quotient.
   It is the exact source route and shares the caller's (S_B), chart and Galois data.
2. **Backtracked:** try to show (	au\mid t y-y) before removing (z). The available
   theta vanishing concerns the product (zb); without (	heta(\varphi^jz)\ne0), this
   branch cannot expose the quotient required by the tau criterion.
3. **Rejected:** treat (t\theta(z)=\theta(z)) as (tz=z). The theorem only assumes
   equality after theta, and the actual radius caller separately has (tz=[\epsilon]z).

After (8) was established, the resistance changed: the entire remaining branch collapsed
to the single nonzero factor (10). The identical quotient-vanishing state was cached for
every (i), with (i) still universally quantified. No mathematical node is retired:
this is a source-matched human reconstruction, not a checked replacement plus terminal
dependency audit.

## Verification and honest boundary

Executed this run:

- reread the current mission, manager board, spine, obligations, RUN133, and all five URT
  checkpoints;
- read both complete versions of `tau_mul_z_dvd_smul_sub`, its actual compact and
  refactored callers, and the complete supplying declarations named above;
- confirmed the board's file-location mismatch and the actual source location;
- repository search found no completed duplicate audit;
- executed `verify_run134_tau_z_galois_difference.py`, a dual-number regression of the two
  exact algebraic cancellations after their hypotheses are supplied. It reported
  `dual_number_clearing_checks=PASS 96760` and
  `nonzero_theta_quotient_checks=PASS 96760`;
- the regression models only the algebra (p^{k+1}(tY-Y)=0\Rightarrow\theta(tY-Y)=0)
  and (	heta(zb)=0,\theta(z)\ne0\Rightarrow\theta(b)=0). It does not model (B^+), prove
  the chart approximation, or replace the Lean theorem;
- no local Lean build, native reduction engine, new axiom receipt, terminal graph, or RH
  closure is claimed.

## RESUME HERE

**Single next action:** independently audit `Chart.z_dvd_sub` and its exact supplier
`eventually_exists_pow_mul_eq_add_z_mul`, preserving the eventual quantifier, the
(p\)-unit cancellation in (B^+), the Teichmueller divisibility (z\mid tz), and the
use of `FixesLambda`. Do not repeat RUN133 reflection or this theta-Frobenius quotient
argument unless that primitive audit exposes a concrete mismatch.
