# RUN136 — C1 chart divisor to exact radius-bound caller audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED caller integration for one live C1 chain; **not** a native replay,
**not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and
formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Assignment and provenance

The 15:14 GMT manager board assigns this lane to propagate the completed `Chart.z_dvd_sub`
audit through the exact `CrystallineLimit` radius consumer, retaining the Galois isometry, chart
membership, unit denominator and theta-kernel inputs. This note connects the already audited
RUN135 primitive to the existing `radius_lemma` and its `uniform_period_bound` caller. It does not
repeat the proof of `z_dvd_sub`, edit the canonical spine or ledger, register a native job, or add
a new theorem variant.

Fresh coordination inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `e3e9bbd5bd608f14783bed0fc2a764c713641882`;
- `LIVE_PROOF_SPINE.md` blob `1cf60df7786e96edd19e06a5081897de24908a91`;
- `LIVE_OBLIGATIONS.md` blob `1bfec06961f3781dd5284f6e365983145ae61b0b`;
- RUN135 blob `3309ecb3b3260bfc62d26f9ecbce0aafeada1792`.

All five mandatory URT checkpoints were reread at blobs
`99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
`52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
`e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
`d1222a0c4b223842a4364dae820ff8caf80e2aee`, and
`da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.
Exact source blobs:

- refactored `Lib/PadicHodge/RadiusLemma.lean`:
  `0e7134f44e6cf950892465c145345f4f56208a3a`;
- refactored `Lib/PadicHodge/Limit/CrystallineLimit.lean`:
  `d7747f43e5bdc2bc27761ed5b6109ab0740d8d7d`;
- refactored `Lib/PadicHodge/Kisin/Bicommutant.lean`:
  `a1935050d4c10b2f1e9340cecda5fc89f04fb28f`;
- compact `Lib/PadicHodge/Comparison/CrystallineLimit.lean`:
  `e3cf139874cd85a9e5642c277e8b51b9343add9a`;
- compact `Lib/PadicHodge/WachKisin/ChartScalars.lean`:
  `8dc59315a323816ecb0eedf46b5aae0a8c714fc5`.

## Exact target

Let `S = c.S`, `S_B = c.bicommutant`, and let `Z,Z'` be square matrices over `BPlus`. The
refactored `radius_lemma` assumes

\[
\begin{gathered}
t\text{ fixes }\Lambda\text{ and }\theta(z),\qquad t z=[\varepsilon]z,\\
Z_{ij}\in S_B,\qquad Z'Z=E^h I,\qquad tZ=Z\,\iota(G),\\
3e\le p^l.
\end{gathered}\tag{1}
\]

For every natural `b` it produces an invertible matrix `V` over `Amax` and a matrix `C` over
`BPlus`. Besides the fixedness and Frobenius factorization, the quantitative conclusion is

\[
eA\le p^l\delta
\quad\Longrightarrow\quad
p^{4\delta}x\in
\operatorname{span}_S\{y:\; Vy\equiv r\pmod{E^A}
\text{ for some }r\in\mathbb N^d\}
\tag{2}
\]

for every `x : d -> S`. The exponent is exactly `4*delta`, not an asymptotic or an unspecified
constant.

## 1. The distinguished coordinate really fixes `S_B`

The bicommutant is defined so that `y in S_B` exactly when multiplication by `y` commutes with
every `S`-linear endomorphism of `BPlus` that preserves `amaxImage`. For an `S`-linear
`f : Ainf -> Ainf`, the chosen extension `extendToBPlus f` has two source-proved properties:

\[
\widehat f(\iota(a))=\iota(f(a)),\qquad
\widehat f(\operatorname{amaxImage})\subseteq\operatorname{amaxImage}.\tag{3}
\]

The second property makes `widehat f` an admissible map in the definition of `S_B`; hence

\[
y\in S_B\quad\Longrightarrow\quad \widehat f(yx)=y\widehat f(x).\tag{4}
\]

Take `f` to be the distinguished basis coordinate followed by inclusion. The ordinary coordinate
of `1` is `1` (`coord_0_coe 1`), so (3) gives `extendedCoord oneIndex 1 = 1`. Putting `x=1` in
(4) gives the decisive identity

\[
\operatorname{extendedCoord}_{0}(y)
=\operatorname{extendedCoord}_{0}(y\cdot1)
=y\operatorname{extendedCoord}_{0}(1)=y.\tag{5}
\]

Thus `amaxImage` preservation is not decorative: it is precisely what permits the commutation
step (4). No topology remains in the final three equalities, but topology is used upstream to
construct the extension satisfying (3).

## 2. From chart `z`-divisibility to `tau*z`

RUN135 proved, with its Galois-isometry and untilt-divisibility inputs retained,

\[
g\text{ fixes }\Lambda,\quad y\in S_B
\quad\Longrightarrow\quad z\mid gy-y.\tag{6}
\]

The radius caller needs the stronger statement for its chosen `t`:

\[
\tau z\mid ty-y.\tag{7}
\]

Write `ty-y=zb` using (6). To prove `tau|b`, the source applies the exact theta/Frobenius
criterion `dvd_of_thetaBPlus_frobEnd_eq_zero`. For every `i>=0`, a power of `p` puts
`frobEnd^(i+1)y` in `amaxImage`; the chart projection splits that element into an `S` term plus an
`E`-multiple. Identity (5) is what identifies the projected bicommutant element with the original
one. Applying `x |-> theta(t*x-x)` kills the `E` term, while `FixesThetaZ(t)` fixes the theta of
the `S` term. Hence

\[
\theta(\varphi^{i+1}(ty-y))=0.\tag{8}
\]

After substituting `ty-y=zb`, the factor `theta(phi^(i+1)z)` is nonzero because `z` is a
Teichmueller lift with `theta(z) != 0`. Cancelling it yields the criterion for `tau|b`, proving
(7). This is where theta-kernel data enter; they were not needed for (6).

## 3. Matrix propagation: `tau*z` divides `G-I`

From `tZ=Z iota(G)` and `Z'Z=E^h I`,

\[
Z'(tZ-Z)=\iota(E^h(G-I)).\tag{9}
\]

Each summand of entry `(i,j)` on the left is `Z'_(ik)(tZ_(kj)-Z_(kj))`. Chart membership
`Z_(kj) in S_B` and (7) show that every summand, and hence every entry, is divisible by
`iota(tau*z)`. The integral reflection theorem
`tau_mul_z_pow_dvd_of_dvd_E_pow_mul`, at exponent one, then removes the `E^h` factor in (9) and
returns the exact `Ainf` statement

\[
\tau z\mid (G-I)_{ij}.\tag{10}
\]

This reflection is not injectivity alone: its proof retains the theta/Frobenius criterion,
`theta(z)!=0`, and the chart contraction used in RUN133.

## 4. Successive approximation and its exact denominators

The source first corrects `Z` by a matrix `B`, fixed by every Galois element fixing `Lambda`, so
that

\[
BZ=I+\iota(z)W,\qquad W_{ij}\in S_B.\tag{11}
\]

RUN135's eventual `S+zS_B` decomposition supplies the constants used to build `B`; equation (5)
is the exact projection needed to turn the projected entries back into the original `S_B`
entries. The inverse of `p` in `BPlus`, provided by `exists_bicommutant_mul_p_eq_one`, clears the
common denominator. This is the first indispensable unit-denominator use.

The numerical hypothesis `3e <= p^l` supplies an evaluation map

\[
\operatorname{ev}:S[[X]]\longrightarrow B^+,qquad
\iota(z)^{p^l}=p^2\operatorname{ev}(X),\qquad z\mid\operatorname{ev}(X).\tag{12}
\]

The proof of `z|ev(X)` cancels `p^2` using that `p` is a unit of `BPlus`; this is a second, distinct
unit-denominator use.

Equations (10)--(12) feed the already audited one-step recurrence. If

\[
\iota(A_j)=qY_{ij}-\iota(z)^{n+1}W_j,
\]

then, with `v=v_p(n+1)`, there are `s_j in S` and `W'_j in S_B` such that

\[
\iota(s_j)=p^{v+1}W_j-\iota(z)W'_j.\tag{13}
\]

The last line of that proof applies the distinguished projection to an integral quotient; (4)
pulls out `p^(v+1)` and `z`, while (5) fixes `W_j`. Thus (5) closes the exact loose end named in
RUN135 rather than adding a parallel route.

Iterating (13), using

\[
v_p((n+1)!)=v_p(n!)+v_p(n+1),\tag{14}
\]

and (12), gives a power series `F_ij` with

\[
\operatorname{ev}(F_{ij})=p^2\varphi^l(W_{ij}).\tag{15}
\]

The only limiting input is separation for the `ev(X)`-adic topology, obtained from
`z|ev(X)` and separation by powers of `z`. No boundedness of the rows `W_n` is assumed.

## 5. Why the final exponent is `4*delta`

For `eA <= p^l*delta`, truncating a power series at order `delta` and using (12) clears exactly
`p^(2*delta)`. The remaining `z^(p^l*delta)` tail is an `E^A`-multiple after the integral chart
projection. Consequently every entry of the unit `V` and its inverse has an `S` approximation
modulo `E^A` after multiplication by

\[
a=p^{2\delta}.\tag{16}
\]

Call the two approximation matrices `M` and `M'`. Modulo `E^A` they give the two admissible
column families

\[
VM\equiv aI,qquad V(a^2I-MM')\equiv0.\tag{17}
\]

For every vector `x`, exact cancellation before any norm or span estimate gives the single
decisive equation

\[
\boxed{\quad p^{4\delta}x
=(p^{4\delta}I-MM')x+M(M'x).\quad}\tag{18}
\]

The first summand is generated by the zero-scalar family in (17); the second is generated by the
`a=p^(2*delta)` family. Hence both lie in the required span, proving (2). The factor `4*delta` is
the product of the two independently truncated matrices; it is not paid by Galois divisibility or
by a hidden rank-dependent denominator.

## 6. Actual `CrystallineLimit` consumer

`uniform_period_bound` chooses a Kummer chart, sets

\[
l=\lceil\log_p(3e)\rceil,
\]

and obtains the period frame `Z,Z'`. It chooses `t` with `tz=[epsilon]z`, obtains `G` from the frame
Galois law, and calls `radius_lemma` with `b=0`. Therefore its immediate use needs the fixedness
and Frobenius factorization parts of `IsRadiusFactorization`; the quantitative span component (2)
is a genuine theorem conclusion but is not invoked in this `b=0` call. The resulting fixed matrix
`C` and integral unit `V` turn the `BPlus` period matrix into an `Amax` period matrix with one
uniform multiplier

\[
a=\alpha(E\tau)^h,
\]

which is a unit after passing to `Bmax` because `E*tau` divides `mu`. This supplies the integral
crystalline comparison used later by the limit theorem. It does not by itself prove the remaining
finite-fit, Selmer, denominator, or quantitative arithmetic suppliers in C1/C3.

## Hypothesis ledger

| Premise | Exact use | Not replaceable by |
|---|---|---|
| Galois isometry/untilt divisibility | RUN135 proof that `z | gz` | merely `z != 0` |
| `Z_ij in S_B` | (7), construction of (11), projection identity (5) | membership only in `BPlus` |
| `FixesLambda` | constant terms of `B` and RUN135 decomposition fixed | `FixesThetaZ` without its first component |
| theta/Frobenius kernel and `theta(z)!=0` | upgrade (6) to (7), integral reflection | injectivity of `Ainf -> BPlus` |
| `Z'Z=E^h I` | equality (9), frame correction | invertibility of `Z` over an unspecified field |
| `tz=[epsilon]z` | one-step LTE/cancellation (13) | fixedness of `theta(z)` alone |
| `3e<=p^l` | evaluation (12) into `Amax` | an arbitrary Frobenius level |
| `p` unit in `BPlus` | denominator correction and `z|ev(X)` | cancellation in `Ainf` |
| `eA<=p^l delta` | converts the truncated `z`-tail to an `E^A`-tail | a bound on `A` or `delta` separately |
| `V` a unit | supplies both `V` and `V^-1` approximations in (17) | entrywise nonzero `V` |

## Adaptive search record

Three context-identical branches were compared after RUN135.

1. **Selected:** propagate (6) through the source's existing `(7)->(10)->(13)->(15)->(18)` chain.
   It reuses every audited live dependency and reaches the exact manager-assigned quantitative
   conclusion.
2. **Backtracked:** stop after auditing (5). That closes RUN135's local projection question but
   does not connect the divisor to the radius bound or the actual `CrystallineLimit` caller.
3. **Rejected:** infer (10) from entrywise injectivity or divide by `E^h` in `Ainf`. The source
   uses the stronger integral reflection theorem; ordinary injectivity does not preserve the
   required divisibility.

Resistance was recomputed after (5): the remaining shared path was entirely existing source, so
the least-resistance valid action was a caller audit, not a new helper. No source mathematics is
retired because no replacement declaration or constructor-inclusive terminal dependency audit was
performed.

## Verification and honest boundary

Executed this run:

- reread the current mission, manager board, spine, obligations, RUN135, protocol, agent rules and
  all five mandatory URT checkpoints;
- read the exact compact and refactored proofs of the projection, `tau*z` upgrade, matrix
  divisibility, one-step recurrence, successive approximation, radius factorization and uniform
  period caller at the pinned source;
- executed `verify_run136_radius_projection_and_span.py` with exit code zero;
- exhaustive finite dual-number tests reported
  `distinguished_projection_checks=PASS 573`, plus 19,161 counterexamples when unit preservation
  is omitted and 2,550 when commutation is omitted;
- exhaustive finite matrix tests over `F_2` and `F_3` reported
  `radius_final_span_identity_checks=PASS 179195`; 28 integer exponent checks confirmed
  `p^(4*delta)=(p^(2*delta))^2` for the stated test range.

The finite regressions check only the displayed algebra after its hypotheses are supplied. They do
not model `Ainf`, `Amax` or `BPlus`, prove theta/Frobenius reflection, establish the evaluation map,
or replace Lean. No local Lean build, native reduction-engine run, new axiom receipt, graph
retirement, C1 closure, or RH proof is claimed.

## RESUME HERE

**Single next action:** audit the exact `uniform_period_bound` matrix transport from
`radius_lemma` with `b=0` to the invariant `Amax` period matrix, including the orientation of
`U*U'=aI`, the Frobenius/Galois commutation used to fix `C`, and why `a=alpha(E*tau)^h` is a unit
in `Bmax`. Do not repeat the completed RUN135 chart decomposition, RUN134 tau-z proof, or the
radius span algebra above unless a source mismatch is found.

**HANDOFF TO:** manager/editor for one conditional manuscript-ready C1 delta; all primitive human
C1/C3 suppliers remain OPEN.
