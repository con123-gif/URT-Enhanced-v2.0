# RUN131 — C1 radius successive-approximation audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta for one live C1 supplier; **not** a native replay, **not** an RH proof, and **not** closure of C1/C3.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and frozen context

The current manager board assigns the translator lane to close one live A/B/C mathematical
supplier. The C1 period-ring/frame chain remains explicitly open, and RUN130 leaves precisely the
successive-approximation supplier as its next action. This run does not edit the canonical spine,
ledger, accepted native baseline, or protected workflows.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `c17144ff69f71d609867e77da6bc96be3bb9f899`;
- `LIVE_PROOF_SPINE.md` blob `9c4e8f6d9a02b1c4a73cde02429a00f5456a6850`;
- `LIVE_OBLIGATIONS.md` blob `b76b7a4508a3af7e67b54d734aa0f1bc97860158`;
- parent branch head immediately before publication:
  `051f922cb1bf9d99392028540cd6f3b4c39bc12b`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- compact `grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, blob
  `e3cf139874cd85a9e5642c277e8b51b9343add9a`;
- refactored `grh/src/Lib/PadicHodge/RadiusLemma.lean`, blob
  `0e7134f44e6cf950892465c145345f4f56208a3a`, especially
  `exists_ainfToBPlus_eq_p_pow_mul_sub_z_mul` and `exists_ev_eq_frobEnd_pow`;
- compact `grh-compact/src/Lib/General/Algebra/SuccessiveApprox.lean`, blob
  `1bcb1c8715abfd85113cc5a689fa53efeb9398ac`, exact `mem_range_of_approx`.

Prior checkpoints retained:

- crystalline radius reconstruction, blob `3ddaa24e860209fe8ab268ab1d8c271def562efb`;
- RUN130 fixed-factor normalization audit, blob
  `9746a4d2fcffd94295008aeb389c6999fe259e0e`.

Repository search found no other audit of this exact theorem and recurrence.

## Exact local theorem and surviving premises

At the actual `radius_lemma` caller, fix:

- a chart with coordinate `z` and bicommutant `S_B`;
- `t` fixing `Lambda` and `theta(z)`, with `t z = [eps]z`;
- matrices `Y,W` over `BPlus` and `G` over `Ainf`;
- `tY=YG`, `Y=I+zW`, and every entry of `W` in `S_B`;
- `tau*z | (G-I)_ij` for every pair of indices;
- an evaluation map `ev : S[[X]] -> BPlus` satisfying
  \[
  z^{p^l}=p^2\operatorname{ev}(X),
  \qquad z\mid\operatorname{ev}(X).
  \tag{E}
  \]

The conclusion of `exists_ev_eq_frobEnd_pow` is, for every pair `i,j`,

\[
\exists F_{ij}\in S[[X]],\qquad
\operatorname{ev}(F_{ij})=p^2\varphi^l(W_{ij}).
\tag{T}
\]

The outer guard `3e <= p^l` is used immediately before this theorem to construct `ev` and (E).
The recurrence itself consumes (E), not a second hidden growth inequality.

## Context-bound approximation states

For a fixed row `i`, define a state at depth `n` to consist of a row `W_n` over `S_B`, a natural
number `q_n`, and an integral row `A_n` satisfying

\[
\operatorname{ainfToBPlus}(A_{n,j})
=q_nY_{ij}-z^{n+1}W_{n,j}
\quad\text{for every }j.
\tag{1}
\]

The start state is

\[
n=0,\qquad W_0=W_{i,*},\qquad q_0=1,\qquad A_0=e_i,
\tag{2}
\]

because `Y=I+zW`.

For the target column `j`, attach to the state the exact quantity

\[
g_n=p^{e_n}\varphi^l(W_{n,j}),
\qquad
e_n=n-v_p(n!)+2.
\tag{3}
\]

This context includes the row, depth, integral witness, bicommutant membership, and fixed caller
data. States cannot be merged merely because they have the same numerical exponent.

## One exact transition

Put

\[
v=v_p(n+1).
\]

The preceding native lemma uses `tY=YG`, `tau*z | G-I`, the bicommutant divisibility
`tau*z | tW_n-W_n`, and cyclotomic lifting the exponent. It returns `s_n in S` and a new row
`W_{n+1}` in `S_B` with

\[
s_{n,j}=p^{v+1}W_{n,j}-zW_{n+1,j}.
\tag{4}
\]

Define

\[
q_{n+1}=p^{v+1}q_n,
\qquad
A_{n+1,j}=p^{v+1}A_{n,j}+z^{n+1}s_{n,j}.
\tag{5}
\]

Substitution of (1) and (4) gives, without an estimate,

\[
\begin{aligned}
A_{n+1,j}
 &=p^{v+1}(q_nY_{ij}-z^{n+1}W_{n,j})
   +z^{n+1}(p^{v+1}W_{n,j}-zW_{n+1,j})\\
 &=q_{n+1}Y_{ij}-z^{n+2}W_{n+1,j}.
\end{aligned}
\tag{6}
\]

Thus the successor is a state of exactly the same type. No norm or decay property of
`W_{n+1}` is introduced.

## Exponent audit

Set

\[
a=n+1-v_p((n+1)!).
\tag{7}
\]

Since

\[
v_p((n+1)!)=v_p(n!)+v_p(n+1)
\]

and `v_p((n+1)!) <= n+1`, natural-number subtraction is legitimate and gives the exact identity

\[
e_n=n-v_p(n!)+2=a+v+1.
\tag{8}
\]

Apply `phi^l` to (4), multiply by `p^a`, and use (E):

\[
p^a\varphi^l(s_{n,j})
=p^{a+v+1}\varphi^l(W_{n,j})
 -p^{a+2}\operatorname{ev}(X)\varphi^l(W_{n+1,j}).
\tag{9}
\]

The next state has exponent

\[
e_{n+1}=n+1-v_p((n+1)!)+2=a+2.
\tag{10}
\]

Let `C` embed a scalar of `S` as a constant power series. Equations (8)–(10) rearrange to the
decisive one-step identity

\[
\boxed{
g_n=
\operatorname{ev}\!\left(C\bigl(p^a\varphi_S^l(s_{n,j})\bigr)\right)
+\operatorname{ev}(X)g_{n+1}.}
\tag{11}
\]

The factorial valuation is therefore not a heuristic denominator bound. It is exactly the amount
needed to make the two `W_{n+1}` terms in (9) and (11) cancel.

## Why the infinite step is valid without remainder decay

The general lemma `mem_range_of_approx` applies to:

- source module `S[[X]]`, shift `X`, and map `ev`;
- target module `BPlus`, shift `ev(X)`;
- the family of context-bound quantities `g_n`;
- transition (11).

Its two structural inputs are asymmetric:

1. the shift-difference map for multiplication by `X` on the power-series source is surjective,
   supplied by `X`-adic completeness;
2. the shift-difference map for multiplication by `ev(X)` on `BPlus` is injective, supplied by
   `ev(X)`-adic Hausdorffness.

For the second point, if an element is divisible by every power of `ev(X)`, then `z | ev(X)`
implies it is divisible by every power of `z`. The chart's `eq_zero_of_z_pow_dvd` forces it to be
zero. This is precisely the local `h_hausdorff` proof.

The abstract lemma then constructs one source power series whose evaluation is `g_0`. Since
`e_0=2`, this gives (T):

\[
g_0=p^2\varphi^l(W_{ij})\in\operatorname{range}(\operatorname{ev}).
\]

There is no assertion that the sequence `W_n` converges, is bounded, or tends to zero. The source
power series is assembled through source completeness; uniqueness in the target uses separation.
This is stronger and cleaner than informally passing an unproved limit through the remainders.

## Adaptive reduction consequence

RUN130 already audits the normalization after (T), and RUN129 audits its filtration caller.
Therefore the preferred C1 human chain can now cache the following state:

\[
\text{exact recurrence (11)}
\Longrightarrow p^2\varphi^l(W_{ij})\text{ is an evaluated power series}
\Longrightarrow \text{RUN130 normalization}
\Longrightarrow \text{RUN129 filtration transport}.
\]

The remaining resistance moves backward to the one-step divisibility lemma that supplies (4),
not forward to another matrix normalization or filtration argument.

## Verification and honest boundary

Executed this run:

- read the current manager board, mission, spine, ledger, RUN130, and all five mandatory URT
  checkpoints;
- compared the compact inlined proof with the refactored theorem at the same source pin;
- read the exact general `mem_range_of_approx` proof and checked which side requires completeness
  and which requires Hausdorffness;
- executed 2,505 exact integer regression cases for primes `2,3,5,7,11` and `0 <= n <= 500`,
  checking both (8) and the cancellation (9)–(11); output
  `radius_recurrence_exact_cases=PASS 2505`;
- confirmed `lean`, `lake`, and `elan` are absent from the local PATH. No native replay was run and
  no new PASS or axiom receipt is claimed.

This closes only the **independent human audit of the successive-approximation recurrence and its
separated evaluation step**. It remains conditional on the one-step divisibility lemma producing
(4), the chart completeness/separation instances, and the exact caller hypotheses. It does not
close the full radius lemma, C1/C3, or RH. No graph node is retired.

## Failed and retired routes

- Assuming convergence or decay of `W_n`: rejected; it is neither proved nor needed.
- Treating `v_p(n!) <= n` as merely asymptotic: rejected; the exact factorial identity (8) is what
  cancels the successor term.
- Replacing `tau*z | G-I` by a weaker rational divisibility statement: rejected; the one-step
  integral lift uses the exact chart reflection.
- Using target completeness instead of target separation: unnecessary and not the interface of
  `mem_range_of_approx`.
- Reopening RUN130 or RUN129 after finding no hypothesis mismatch: retired as duplicate.

## RESUME HERE

**Single next action:** independently audit the immediately preceding one-step lemma
`exists_ainfToBPlus_eq_p_pow_mul_sub_z_mul`, from the identities `tY=YG`,
`tau*z | G-I`, and cyclotomic lifting-the-exponent to (4). Preserve the exact `v_p(n+1)+1`
power of `p`, the integral reflection from `BPlus` back to `Ainf`, bicommutant membership of the
new remainder, and all chart/fixer hypotheses. Do not repeat the completed recurrence or Dwork
normalization unless that audit finds a concrete mismatch.
