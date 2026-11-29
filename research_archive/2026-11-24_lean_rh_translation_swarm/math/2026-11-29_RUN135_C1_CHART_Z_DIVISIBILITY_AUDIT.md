# RUN135 — C1 chart z-divisibility audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta for the exact chart primitive and radius callers; **not** a native replay, **not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and live callers

The current manager board assigns this lane to Chart.z_dvd_sub and its exact supplier
eventually_exists_pow_mul_eq_add_z_mul. This pair is root-reachable in two distinct but
shared-context ways:

1. tau_mul_z_dvd_smul_sub uses z_dvd_sub to extract the first factor from
   \(t\!\cdot y-y\);
2. the compact and refactored radius_lemma call the eventual decomposition directly,
   entrywise, when constructing the constant matrix \(B\) and the remainder \(W\).

The result below reconstructs those existing declarations. It does not introduce a new
variant or edit the canonical spine, ledger, accepted native baseline, schedules, or
protected workflows.

Fresh campaign inputs:

- ONE_EQUATION_MISSION.md blob 0ff8999d0e5ed97c446c0e76828f76d4077c9502;
- RH_MANAGER_BOARD.md blob 19c2c018e6ba2d41db877bf2136b8b161ce088fd;
- LIVE_PROOF_SPINE.md blob ead77c2dbae121333d6444723f8d08784284ded1;
- LIVE_OBLIGATIONS.md blob 5a734696e4e4bc3398509fe3d594f92a2b6141f7;
- RUN134 blob d03f1bd5838379a464264c7e345f632a9992ae3c.

All five mandatory URT checkpoints were reread at blobs
99916ed1a2060ab6df89ed2c5e98304e71e887e3,
52b7e4ba0f017c3a381cfa300db940b6cbe514bc,
e3ffa2510895ddfda715a50fed35d11c9a1d5352,
d1222a0c4b223842a4364dae820ff8caf80e2aee, and
da755b6ca49f64b39a6c97c120ceb68b8f956cb8.

Pinned source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.

Exact sources read:

- refactored Kisin/Bicommutant.lean, blob a1935050d4c10b2f1e9340cecda5fc89f04fb28f;
- refactored Kisin/Charts.lean, blob 66c7b2e3a4b585c86555e50fa0da7b09fee84b79;
- refactored PeriodRings/CrystallineRings.lean, blob
  d85d97843299b48b5136e532498154a731c938ee;
- refactored RadiusLemma.lean, blob 0e7134f44e6cf950892465c145345f4f56208a3a;
- refactored Limit/CrystallineLimit.lean, blob
  d7747f43e5bdc2bc27761ed5b6109ab0740d8d7d;
- compact WachKisin/ChartScalars.lean, blob
  8dc59315a323816ecb0eedf46b5aae0a8c714fc5;
- compact WachKisin/HodgeFrame.lean, blob 158f4df424f222f593b6f2baee57a294ab221f03;
- compact PeriodRings/ThetaKernel.lean, blob
  ab5766dd9ea95412ad15247cef74b9b701250797;
- compact PeriodRings/CpIntegers.lean, blob
  5bdf800142b60f2e172f68769707df7dd3bae965;
- compact Comparison/CrystallineLimit.lean, blob
  e3cf139874cd85a9e5642c277e8b51b9343add9a.

Repository search found RUN134's next-action reference but no completed independent audit
of this exact primitive.

## Exact statements

Let \(S_B=c.\mathrm{bicommutant}\subset B^+\), \(S=c.S\), \(\Lambda=W(\mathbf F_{p^f})\),
and \(z=c.z\).

The decomposition theorem is

\[
 y\in S_B\quad\Longrightarrow\quad
 \forall^{\mathrm{eventually}}m,\ \exists w\in\Lambda,\ \exists x\in S_B,\qquad
 p^m y=w+zx. \tag{1}
\]

The divisibility theorem is

\[
 g\text{ fixes }\Lambda\text{ pointwise},\quad y\in S_B
 \quad\Longrightarrow\quad z\mid g\!\cdot y-y\quad\text{in }B^+. \tag{2}
\]

The first theorem is stronger than the one witness needed for (2): it holds for every
sufficiently large exponent. The radius construction likewise takes an .exists witness,
but the eventual quantifier must not be silently weakened in the reconstructed supplier.

## 1. Clear the B-plus denominator

Because \(B^+=A_{\max}[1/p]\), for any \(y\in B^+\) there are \(k\ge0\) and
\(b\in A_{\max}\) with

\[
 p^k y=b \qquad\text{in }B^+. \tag{3}
\]

This is BPlus.exists_p_pow_mul_eq_amax, a localization statement. It does not yet use
\(y\in S_B\). Fix \(m>k\), and write at the level of natural-number existence

\[
 m=k+1+n,\qquad n\ge0. \tag{4}
\]

The strict inequality is why the eventual filter uses Ioi k, not Ici k.

## 2. Project an A-max element into S plus z times S_B

The chart relation gives

\[
 \exists d\in A_{\inf},\qquad z\mid \xi-pd. \tag{5}
\]

For a general \(\nu\in S\) satisfying the analogue of (5), the source first proves

\[
 p^M b'=a+\nu^M q\quad\text{in }A_{\max},\qquad
 a\in A_{\inf},\ q\in A_{\max}. \tag{6}
\]

Apply the extended distinguished coordinate
\(\widehat\lambda_0=c.\mathrm{extendedCoord}(c.\mathrm{oneIndex})\). It is \(S\)-linear,
maps \(A_{\max}\) into \(S_B\), and its restriction to \(A_{\inf}\) is the ordinary
coordinate, hence lies in \(S\). Therefore (6) gives

\[
 p^M\widehat\lambda_0(b')=s+\nu^M x,\qquad s\in S,\ x\in S_B. \tag{7}
\]

For (1), take \(M=1\), \(\nu=z\), and \(b'=p^n b\). The membership hypothesis
\(y\in S_B\) enters now: \(\widehat\lambda_0\) is the identity on \(S_B\), so (3) implies

\[
 \widehat\lambda_0(p^n b)=p^n(p^k y). \tag{8}
\]

Substituting (8) into (7) and using (4) yields

\[
 p^m y=s+zx,\qquad s\in S,\ x\in S_B. \tag{9}
\]

This explains the exact purpose of the bicommutant definition in the supplier: it makes
the extended one-coordinate projection fix \(y\). Mere membership \(y\in B^+\) would only
give denominator clearing (3), not (8).

## 3. Split the chart element into its constant term and z-tail

The chart ring is the image of \(\Lambda\llbracket X\rrbracket\), with \(z\) the image of
\(X\). Every \(s\in S\) therefore has the exact power-series decomposition

\[
 s=w+zr,\qquad w\in\Lambda,\ r\in S. \tag{10}
\]

Concretely, \(w\) is the constant coefficient and \(r\) is the shifted series. Since
\(S\subset S_B\), equations (9) and (10) give

\[
 p^m y=w+z(r+x),\qquad r+x\in S_B. \tag{11}
\]

This proves (1) for every \(m>k\), not just for a selected exponent.

## 4. Galois action: z divides its own translate

Write \(z=[\varpi^\flat]\). For \(g\in G_p\),

\[
 g z=[g\varpi^\flat]. \tag{12}
\]

The source proves \(z\mid gz\) by transporting divisibility through the untilt map. The
untilts of \(\varpi^\flat\) and \(g\varpi^\flat\) have the same norm because the Galois
action on \(C_p\) is isometric. In the valuation ring \(O_C\), equal norms give

\[
 \operatorname{untilt}(\varpi^\flat)\mid
 \operatorname{untilt}(g\varpi^\flat). \tag{13}
\]

untilt_dvd_iff reflects (13) to the tilt, and map_dvd for Teichmueller lifts gives

\[
 z\mid gz. \tag{14}
\]

Thus there is \(u\in A_{\inf}\) with \(gz=zu\). This argument uses the actual Galois
action and valuation-ring divisibility; it is not the false assertion \(gz=z\).

## 5. Act on one decomposition and cancel the p-unit

Choose any witness of (1), say

\[
 p^m y=w+zx. \tag{15}
\]

Because FixesLambda(g) says exactly that \(g\) fixes the embedded coefficient \(w\),
and because \(gz=zu\), applying \(g\) to (15) and subtracting gives

\[
\begin{aligned}
 p^m(g y-y)
 &=g(w+zx)-(w+zx)\\
 &=zu\,(gx)-zx\\
 &=z\bigl(u(gx)-x\bigr). \tag{16}
\end{aligned}
\]

Hence \(z\mid p^m(g y-y)\). The element \(p\) is a unit in \(B^+=A_{\max}[1/p]\), so
\(p^m\) cancels from divisibility and proves (2).

There is no use here of FixesThetaZ's second component, of the theta kernel, or of
\(\theta(z)\ne0\). The RUN134 caller supplies FixesThetaZ and passes only its
FixesLambda component to z_dvd_sub; theta/Frobenius enters later when extracting
\(\tau\) from the quotient. The compact file containing untilt_frobGal_smul is named
ThetaKernel.lean, but this proof uses its untilt/Galois identity, not a theta-kernel
argument. This is a scope correction to the manager shorthand, not a missing premise.

## Hypothesis ledger

| Premise | Exact use | What fails without it |
|---|---|---|
| \(y\in S_B\) | projection identity (8); closure of \(r+x\) | denominator clearing alone does not produce (11) |
| \(m>k\) | writes \(m=k+1+n\) for the \(M=1\) chart split | the supplier is not stated at \(m=k\) |
| \(z\mid\xi-pd\) | feeds the general A-max decomposition (6) | no justified \(S+zS_B\) projection |
| chart power-series structure | constant-plus-\(z\)-tail split (10) | an arbitrary subring lacks this division |
| FixesLambda(g) | cancels \(g w-w\) in (16) | a residual constant term may remain |
| Galois isometry and untilt divisibility | proves \(z\mid gz\) | \(z\ne0\) or \(\theta(z)\ne0\) is insufficient |
| \(p\in(B^+)^\times\) | cancels \(p^m\) after (16) | localization denominator remains |

No fixedness of \(x\), theta nonvanishing, Frobenius iterate, convergence bound, or matrix
invertibility is assumed.

## Adaptive reduction and rejected routes

Three local branches were examined.

1. **Selected:** construct the full eventual decomposition, then apply the Galois action
   once and cancel the shared \(p^m\). This proves both the direct radius supplier and the
   z_dvd_sub consumer in one shared state.
2. **Backtracked:** try to use \(\theta(gz)=\theta(z)\) to infer \(gz=z\). Equality after
   theta does not imply equality in \(A_{\inf}\), and z_dvd_sub assumes only
   FixesLambda.
3. **Rejected:** choose a single localization exponent and record only an existential
   decomposition. That would suffice for (2) but would not reconstruct the stronger
   eventual theorem called independently by the radius matrix construction.

Once (11) was established, the remaining resistance was exactly the local statement
\(z\mid gz\); after the untilt/norm identity closed it, equation (16) propagated to both
callers. No branch or source mathematics is retired: no replacement declaration or
constructor-inclusive terminal audit was performed.

## Verification and honest boundary

Executed this run:

- reread the current mission, manager board, spine, obligations, RUN134, and all five URT
  checkpoints;
- read the complete compact and refactored proofs of both declarations, their chart,
  coordinate, localization, untilt and actual radius callers;
- confirmed the exact stronger eventual quantifier and the absence of theta hypotheses;
- repository search found no completed duplicate audit;
- executed verify_run135_chart_z_divisibility.py, an exhaustive dual-number regression
  of (11), the Galois expansion (16), and cancellation of the invertible scalar \(p^m\);
  it reported eventual_chart_decomposition_checks=PASS 72280 and
  z_divisibility_and_unit_cancellation_checks=PASS 72280;
- the regression checks only the displayed algebra after its hypotheses are supplied. It
  does not model \(B^+\), prove the topological coordinate theorem, or replace
  untilt_dvd_iff;
- no local Lean build, native reduction-engine run, new axiom receipt, graph retirement,
  C1 closure, or RH proof is claimed.

## RESUME HERE

**Single next action:** independently audit the exact projection identity
extendedCoord_oneIndex_eq_self from the bicommutant definition, including the
\(S_B\)-linearity of extendedCoord, its preservation of amaxImage, and why the
distinguished coordinate sends \(1\) to \(1\). Do not repeat the completed eventual
decomposition, z_dvd_sub, or RUN134 tau-quotient argument unless that projection audit
finds a concrete mismatch.
