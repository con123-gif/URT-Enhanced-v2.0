# RUN128 — C1 quantitative radius-span caller consolidation

**Date:** 29 November 2026  
**Lane:** MATH (human-readable derivation)  
**Status:** HUMAN-DERIVED caller delta; **not** a new native replay, **not** an RH proof, and **not** closure of C1/C3.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Frozen context and exact sources

This run obeys the 24-hour consolidation directive. It does not change the frozen RUN109 baseline, the canonical live spine, or the live obligation ledger.

Fresh campaign inputs:

- \`ONE_EQUATION_MISSION.md\` blob \`1bcc460bf4a9049ab7897dba26b610ab463236ec\`.
- \`LIVE_PROOF_SPINE.md\` blob \`72fe6b20cf3fd60caaf722b3b7b8ee379e2402b5\`.
- \`LIVE_OBLIGATIONS.md\` blob \`cf41b14c5ced2a1e2e985a2cb1f9f4e22918da96\`.
- Parent branch head before this write: \`22680fd97c16a50b10b8fa74ddc38fe64095318e\`.

Pinned compact source: \`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207\`.

Exact files read:

- \`grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean\`, blob
  \`e3cf139874cd85a9e5642c277e8b51b9343add9a\`: compact \`radius_lemma\`, including the
  \(p^{4\delta}\) span proof.
- \`grh-compact/src/Lib/PadicHodge/WachKisin/FrameTheorem.lean\`, blob
  \`57d6daa6060f9f00eb27be6525460ba942a73f08\`: exact \`frame_theorem\` caller.
- \`grh-compact/src/Lib/PadicHodge/WachKisin/PeriodMatrixFrame.lean\`, blob
  \`348d083320f3e9f59100db1a2f96f5a3f8e92923\`: frame data supplied to the caller.
- \`grh-compact/src/New/Selmer/CrystallineBound.lean\`, blob
  \`7b7ba1c2ac12f09651b5c1285109ff0435258e79\`: \`crystalline_defect_le\`.
- \`grh-compact/src/New/Selmer/OnePlaceDefect.lean\`, blob
  \`709e688740863f10dbbb284446ca20c0ba2a280a\`: \`block_defect_le_at_place\`.

Existing human inputs retained, not repeated:

- RUN61 chart approximation, blob \`31814a19abf27cc20e998b81d9bed981227ff6bf\`.
- RUN72 filtered coefficient lift, blob \`de9327b73cfe79745f34e37021a0a4b54e5ee135\`.
- RUN68 cup caller/letter transport, blob \`708871f4892749cbf9eb24459faaf1782b486926\`.
- RUN120 C1 finite-coordinate caller consolidation, blob
  \`ccce0afb1b7714a1d96c049a652ce7c44a2a99b3\`.

## Adaptive resistance update

The current C1 route is

\[
\texttt{selmerZ1.finite\_unramified\_cocycles}
\leftarrow \texttt{TwistForRows}
\leftarrow \texttt{IsRow.eventually\_isBalanced}
\leftarrow \texttt{block\_defect\_le\_at\_place}
\leftarrow \texttt{crystalline\_defect\_le}.
\]

A fresh comparison with existing notes shows that another reconstruction of
\`eventually_isBalanced\`, the outer three-case split in \`crystalline_defect_le\`, or the
RUN72 coefficient induction would duplicate accepted human work. The least-resistance unresolved
edge named by RUN72 is the quantitative frame clause. The compact source shows that its algebraic
\(p^{4\delta}\)-span step has a short exact proof. This note supplies that proof and moves the
surviving human obligation backward to the explicitly retained period-ring/radius inputs.

## Exact statement used by the caller

Let \(S\) be the chart ring, \(E\) its Eisenstein element, and
\(\operatorname{ev}:S[[X]]\to B^+\) evaluation at \(X=z^{p^l}/p^2\). Let
\(V\in \mathrm{GL}_d(A_{\max})\) arise from the radius factorization, and assume

\[
3e\le p^l,\qquad eA\le p^l\delta.
\]

Define

\[
\mathcal C_A=
\left\{y\in S^d:\exists r\in\mathbb N^d,\;
E^A\mid \bigl(Vy-r\bigr)_i\ \text{for every }i\right\}.
\]

The required conclusion is

\[
p^{4\delta}S^d\subseteq \operatorname{span}_S(\mathcal C_A).
\tag{R}
\]

The quantifiers \(l,A,\delta,x\), the rank \(d\), the chart, and the same matrix \(V\) are all
preserved. No rank-dependent denominator is introduced.

## The one approximation lemma actually needed

For every scalar power series \(G\in S[[X]]\), there is \(s(G)\in S\) such that

\[
s(G)\equiv p^{2\delta}\operatorname{ev}(G)\pmod{E^A B^+}.
\tag{1}
\]

Here is the exact source-matched derivation.

1. From \(eA\le p^l\delta\), the compact source's divisibility lemma gives
   \[
   z^{p^l\delta}=p^A y\qquad(y\in A_{\max}).
   \]
2. Truncation at order \(\delta\), using \(z^{p^l}=p^2\operatorname{ev}(X)\), gives
   \[
   p^{2\delta}\operatorname{ev}(G)
      =s_0+z^{p^l\delta}\operatorname{ev}(G')
      =s_0+p^A y\operatorname{ev}(G')
   \]
   for some \(s_0\in S\) and \(G'\in S[[X]]\).
3. RUN61's exact extended-coordinate projection, applied at exponent \(A\), writes
   \[
   p^A y\operatorname{ev}(G')=a+E^Aw
   \]
   with \(a\in S\), \(w\in B^+\). Taking \(s(G)=s_0+a\) proves (1).

This uses the actual integral projection and \(z\)-adic separation from RUN61. It does not assume
that the bicommutant is complete, that \(z\) is a uniformizer of \(B^+\), or that a generic rational
Kisin equivalence supplies an integral denominator.

## Two approximations and one cancellation

Work modulo \(E^A\). Let \(f\) be evaluation of matrices over \(S[[X]]\) in
\(B^+/E^AB^+\), and let \(g\) be reduction of matrices over \(S\). Applying (1) entrywise gives,
for every matrix \(F\),

\[
g(N(F))=p^{2\delta}f(F)
\tag{2}
\]

for a chosen matrix \(N(F)\) over \(S\). No additivity of the choice \(N\) is required.

Put

\[
M=N(V^{-1}),\qquad M'=N(V),\qquad q=p^{2\delta}.
\]

Since \(f(V)f(V^{-1})=I\), equation (2) yields

\[
f(V)g(M)=qI.
\tag{3}
\]

Therefore each column of \(M\) belongs to \(\mathcal C_A\), with the natural vector equal to the
corresponding column of \(qI\).

The same equations give

\[
f(V)g(q^2I-MM')=0.
\tag{4}
\]

Thus each column of \(q^2I-MM'\) belongs to \(\mathcal C_A\), now with natural vector \(0\).

For arbitrary \(x\in S^d\), the decisive identity is

\[
q^2x=(q^2I-MM')x+M(M'x).
\tag{5}
\]

The first term is an \(S\)-linear combination of columns certified by (4); the second is an
\(S\)-linear combination of columns certified by (3). Hence \(q^2x\) lies in
\(\operatorname{span}_S(\mathcal C_A)\). Since \(q^2=p^{4\delta}\), this is exactly (R).

This explains the exponent: \(4\delta\) is not an additional analytic loss. It is the sum of the
two \(2\delta\) entrywise approximation costs for \(V^{-1}\) and \(V\).

## Transport into the exact C1 caller

The compact \`FrameTheorem.frame_theorem\` calls \`radius_lemma\` with the same:

- chart and period matrix \(Z\);
- relation \(Z'Z=E^hI\);
- Galois relation \(tZ=ZG\);
- bound \(3e\le p^l\);
- weight bound \(b=\texttt{jumpBound}\).

It then applies the radius conclusion at the caller's \(A,\delta,x\). The fixed constant matrix
\(C\) transports the natural-congruence generators into vectors whose every invariant functional
has Galois difference in \(\mathrm{Fil}^A\). RUN72 then projects those vectors to its exact
\`constantsModE\` coefficient interface. Thus the derivation above is on the root-reachable
C1/C3 path and does not introduce a detached variant.

## Verification and honest boundary

Executed locally:

- Source and campaign files were read back from GitHub at the blobs listed above.
- Exact symbolic diagnostic:
  \[
  q^2x-\big((q^2I-MM')x+M(M'x)\big)=0
  \]
  was checked for a generic \(2\times2\) matrix pair with SymPy; output
  \`matrix_cancellation_2x2=PASS\`. This is only a diagnostic of (5), not a proof of the
  period-ring theorem.
- \`lean\`, \`lake\`, and \`elan\` were all absent from the local PATH. No native replay was run.
  No new PASS or axiom receipt is claimed.

Consequently this note closes only the **human algebraic \(p^{4\delta}\)-span subargument**,
conditional on the explicitly retained radius factorization and RUN61 integral projection inputs.
It does not close the period-ring construction, the local cup/Ext safety endpoint, C1/C3, or RH.

## Failed/retired routes

- Re-proving \`eventually_isBalanced\`: retired as duplicate of existing source-matched audits.
- Treating ordinary Kisin finite-height existence as enough for (R): invalid; it supplies no
  uniform \(p^{4\delta}\) integral span.
- Using only one approximation of \(V\): insufficient, because one must also construct an
  \(S\)-matrix approximating \(V^{-1}\) to generate columns with natural residue \(qI\).
- Calling the symbolic diagnostic a universal proof: rejected.

## RESUME HERE

**Single next action:** at the exact compact \`frame_theorem\` call, audit and write the
manuscript-ready transport from the radius factorization
\(\varphi^l Z=\varphi^l(E)^bCV\) and the natural-congruence generators above to the assertion
\[
g\mu(y)-\mu(y)\in\mathrm{Fil}^A
\]
for **every** \(\mu\in\texttt{forms}\) and \(g\in\Gamma'\), preserving the fixedness hypothesis on
\(C\), the value-field membership, and the signed filtration index. Do not revisit the
\(p^{4\delta}\) matrix cancellation unless that transport audit finds a hypothesis mismatch.
