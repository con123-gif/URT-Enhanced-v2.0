# RUN137 — C1 uniform-period matrix transport audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta at the exact `uniform_period_bound` caller; **not** a native
replay, **not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and
formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and provenance

The 16:07 GMT manager board assigns this lane to the `uniform_period_bound` use of
`radius_lemma` at `b = 0`: audit the matrix transport into `Amax`, the orientation
`U * U' = a * I`, Frobenius/Galois commutation, and the proof that the common multiplier is a unit
in `Bmax`. RUN136's chart/radius proof is preserved and not repeated.

Fresh coordination inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `455578652bc292b8ed757f2fcc06e302ca2f85a2`;
- `LIVE_PROOF_SPINE.md` blob `cc2c47ba6f3eaf6f28ffbf9051330ce7e6a56a19`;
- `LIVE_OBLIGATIONS.md` blob `93d8893caf2db0060b130be46702f34240c511c7`;
- RUN136 blob `51b9d2014afe7cab8ed2f26f36cb93b3f09ce302`.

All five mandatory URT checkpoints were reread at blobs
`99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
`52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
`e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
`d1222a0c4b223842a4364dae820ff8caf80e2aee`, and
`da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source blobs:

- refactored `Lib/PadicHodge/Limit/CrystallineLimit.lean`:
  `d7747f43e5bdc2bc27761ed5b6109ab0740d8d7d`;
- refactored `Lib/PadicHodge/RadiusLemma.lean`:
  `0e7134f44e6cf950892465c145345f4f56208a3a`;
- refactored `Lib/PadicHodge/Kisin/PeriodMatrixFrame.lean`:
  `b1bc160777511a2c869689bb4b07db325c4fa608`;
- refactored `Lib/PadicHodge/Kisin/PeriodMatrixBasis.lean`:
  `8eef53f937994711def892c7546ef9b3b033cea3`;
- refactored `Lib/PadicHodge/PeriodRings/CrystallineRings.lean`:
  `d85d97843299b48b5136e532498154a731c938ee`;
- refactored `Lib/PadicHodge/PeriodRings/Ainf.lean`:
  `aaa8e94df0b15012e4478050e025b117842b10f4`;
- compact `Lib/PadicHodge/Comparison/CrystallineLimit.lean`:
  `e3cf139874cd85a9e5642c277e8b51b9343add9a`.

## Exact theorem and uniformity

For a group `Gamma` with open image in `G_p` and a jump bound `h`, the theorem constructs one
element `a : Amax`, a unit after mapping to `Bmax`, such that every crystalline `Z_p`-lattice `T`
whose jumps lie in `[0,h]` admits matrices `U,U'` over `Amax` with

\[
UU'=aI,\qquad \rho(g)\,g(U)=U\quad(g\in\Gamma),\tag{1}
\]

and every `a tensor t` lies in the `Amax`-span of the invariant periods.

The quantifier order is essential: `a` is selected before `T`, its rank, basis and representation.
It depends only on `Gamma`, its `OverGp` map, and `h` through one Kummer chart and one Frobenius
level.

## 1. The common multiplier and its unit status

Choose the Kummer chart `k` for `Gamma`. Put

\[
l=\lceil\log_p(3e)\rceil,\qquad
m=(l,1)\in\mathrm{FrobGal},\qquad
\alpha:A_{\inf}\longrightarrow A_{\max},\quad
\alpha(x)=\iota(\varphi^l x),\tag{2}
\]

where `e = k.e`. The source takes

\[
a=\alpha(E\tau)^h.\tag{3}
\]

The chart theorem proves `E*tau` associated to `mu`, hence in particular

\[
E\tau\mid\mu\quad\text{in }A_{\inf}.\tag{4}
\]

`isUnit_smul_of_dvd_mu` says that for every `m=(n,g)`, the image in `Bmax` of
`m*(E*tau)=phi^n(g(E*tau))` is a unit whenever (4) holds. Its proof propagates divisibility by
`mu` through Galois and Frobenius, using that `mu` is inverted in `Bmax`; it does not assert that
`E*tau` is already a unit of `Amax`. For `m=(l,1)` this element is exactly the image of
`alpha(E*tau)`. Powers of units are units, proving

\[
\alpha(E\tau)^h\in B_{\max}^{\times}.\tag{5}
\]

No rank, lattice or representation occurs in (2)--(5).

## 2. The frame at jump range `[0,h]`

From `IsCrystallineUpTo h rho`, the source has crystallinity and the exact jump implication

\[
\operatorname{jump}_{\rho}(\gamma,k)\ne0\Longrightarrow0\le k\le h.\tag{6}
\]

At the identity embedding, `exists_isPeriodMatrixOf` is applied with lower bound `a=0` and upper
bound `b=h`. It produces a matrix `U_0` over `BPlus`, agreeing in `Bmax` with an invertible period
matrix `M` because the factor `(E*tau)^0` is one. The columns of `M`, and therefore those of
`U_0` after the injective map `BPlus -> Bmax`, satisfy

\[
R_g\,g(U_0)=U_0,\qquad R_g=\operatorname{Mat}_e(\rho(g)).\tag{7}
\]

The frame theorem then supplies `Q,L` over `Ainf` and `Z,Z'` over `BPlus` with

\[
QL=\tau^h I,\qquad U_0Z=E^hQ,\qquad Z'Z=E^hI,\qquad Z_{ij}\in S_B,\tag{8}
\]

and, whenever a Galois element fixes the chart constants and `theta(z)`, a matrix `G` over `Ainf`
such that `g(Z)=ZG`.

## 3. The `b=0` radius factorization

Choose `t` with `tz=[epsilon]z`. The Kummer-chart fixedness theorem supplies the hypotheses for
the frame Galois law, hence a corresponding `G`. Since

\[
3e\le p^{\lceil\log_p(3e)\rceil},\tag{9}
\]

RUN136's audited `radius_lemma` applies at `b=0`. It gives a unit matrix `V` over `Amax` and a
matrix `C` over `BPlus` such that

\[
\varphi^l(Z)=C\,\iota(V),\qquad
g(C)=C\quad\text{whenever }g\text{ fixes }\Lambda.\tag{10}

The normally present scalar `phi^l(E)^b` is one because `b=0`. The quantitative span component of
the radius theorem is not used by this caller.

Define entrywise maps

\[
\operatorname{act}_x(A)=x(A),\qquad
\iota:\operatorname{Mat}(A_{\max})\to\operatorname{Mat}(B^+),\tag{11}
\]

and put

\[
q=\alpha(E^hQ)\in\operatorname{Mat}(A_{\max}).\tag{12}

Applying `act_m` to `U_0 Z=E^hQ` and using (10) yields

\[
\iota(q)=\operatorname{act}_m(U_0)\,C\,\iota(V).\tag{13}

Right multiplication by `iota(V^{-1})` is legitimate because `V` is a matrix unit. Thus the new
integral period matrix is

\[
U_A=qV^{-1},\qquad
\boxed{\ \iota(U_A)=\operatorname{act}_m(U_0)C.\ }\tag{14}

This is the exact `b=0` transport. It does not divide by an entry or a determinant in `Ainf`; it
cancels the already constructed matrix unit `V` in `Amax`.

## 4. Orientation of the denominator identity

The second matrix is

\[
U'_A=V\,\alpha(L).\tag{15}

Now cancellation occurs before any estimate:

\[
\begin{aligned}
U_AU'_A
 &=qV^{-1}V\alpha(L)\\
 &=\alpha(E^hQ)\alpha(L)\\
 &=\alpha(E^hQL)\\
 &=\alpha(E^h\tau^h)I\\
 &=\alpha((E\tau)^h)I=aI.
\end{aligned}\tag{16}
\]

The source conclusion is `U_A * U'_A = a * I`, in this order. Reversing the factors is not a
harmless presentation change: the subsequent span proof uses the columns of `U_A` and the
coefficients obtained by applying `U'_A` to a vector.

## 5. Galois invariance of the new matrix

Fix `g : Gamma`. The original period matrix satisfies (7). The two entrywise actions commute:

\[
g\,\operatorname{act}_m(U_0)=
\operatorname{act}_m(gU_0),\tag{17}
\]

because Galois action commutes with Frobenius (`smul_frobEnd`, iterated in the radius proof), and
the coefficient matrix `R_g` comes from `Z_p`, so `act_m` fixes its entries. Moreover the Kummer
chart guarantees that `toGp(g)` fixes `Lambda`; therefore (10) gives

\[
g(C)=C.\tag{18}

Using (14), (17), (18), and (7),

\[
\begin{aligned}
R_g\,g(\iota(U_A))
 &=R_g\,g(\operatorname{act}_m(U_0)C)\\
 &=\operatorname{act}_m(R_g\,g(U_0))C\\
 &=\operatorname{act}_m(U_0)C\\
 &=\iota(U_A).
\end{aligned}\tag{19}
\]

Injectivity of `Amax -> BPlus` reflects (19) back to `Amax`, proving the second clause of (1).
This is where the Frobenius/Galois commutation and fixedness of `C` are both essential.

## 6. Why the order in (16) gives the period span

Let `b=e.baseChange Amax` and let the matrix `U_A` represent the `Amax`-linear map `u`. Equation
(19) says every column `u(b_n)` is an invariant period. Apply the two sides of (16) to
`1 tensor t`. In coordinates this is the exact formula

\[
a\otimes t=
\sum_n\bigl(U'_A\,b^{-1}(1\otimes t)\bigr)_n\,u(b_n).\tag{20}
\]

Thus `a tensor t` is in the `Amax`-span of the invariant columns. This proves the span clause from
the matrix clause without choosing a new denominator. With the reversed product `U'_A U_A`, the
rightmost map applied first would be `U_A`, and (20) would not be the displayed column expansion.

## Hypothesis ledger

| Premise | Exact use | What is not enough |
|---|---|---|
| `OverGp Gamma p` with open image | Kummer chart and common fixed coefficient ring | an arbitrary map into `G_p` |
| jumps in `[0,h]` | period matrix with lower bound zero, upper bound `h` | crystallinity without bounded jumps |
| `E*tau | mu` | unit status (5) after localization at `mu` | nonzeroness of `E*tau` |
| `3e <= p^l` | radius theorem at the chosen `l` | a smaller unproved Frobenius level |
| frame equalities (8) | transport (13) and product (16) | invertibility of `U_0` only over `Bmax` |
| `V` a matrix unit over `Amax` | right cancellation in (14) | entrywise nonzero `V` |
| `R_g g(U_0)=U_0` | first equality in (19) | fixed determinant only |
| Frobenius/Galois commutation | move `R_g` through `act_m` in (19) | commutation only after applying `theta` |
| `g(C)=C` for fixed constants | remove the final Galois action in (19) | `C` invertible or nonzero |
| injective `Amax -> BPlus` | reflect invariance back to the target ring | equality merely in `Bmax` without the source injections |
| orientation `U_A U'_A=aI` | invariant-column expansion (20) | the reversed product without an additional argument |

## Adaptive search record

Three local routes were compared.

1. **Selected:** multiply the `b=0` radius equality by the existing frame equality, then cancel
   the unit `V` on the right. This reaches the actual integral matrix with no new construction.
2. **Backtracked:** use the quantitative `p^(4*delta)` radius-span field. The actual caller discards
   that field; importing it would add irrelevant hypotheses and obscure the shorter transport.
3. **Rejected:** prove invariance directly from the formula `q V^-1` inside `Amax`. The source's
   shortest route is (14) in `BPlus`, where original period invariance and fixedness of `C` are
   already available, followed by injectivity.

After (14), the only remaining resistance was factor orientation. Equation (16) fixes it exactly,
and (20) shows why the orientation is semantically required. No mathematics is retired: this is a
human caller audit, not a replacement declaration or constructor-inclusive terminal audit.

## Verification and honest boundary

Executed this run:

- reread the current mission, 16:07 GMT manager board, spine, obligations, protocols, RUN136 and
  all five mandatory URT checkpoints;
- read the complete relevant compact and refactored proofs of `uniform_period_bound`, the period
  matrix/frame suppliers, `isUnit_smul_of_dvd_mu`, and the `b=0` radius fields at the pinned source;
- executed `verify_run137_uniform_period_transport.py` with exit code zero;
- exact finite-field checks reported `radius_b0_transport_checks=PASS 316464` and
  `UUprime_orientation_checks=PASS 37008`;
- an `F_9/F_3` semilinear model with nontrivial conjugation reported
  `semilinear_invariance_checks=PASS 7776`, across 48 invariant period matrices and 81 fixed
  `C` matrices;
- omitting fixedness of `C` produced 51,840 explicit counterexamples in the same model.

These regressions check only equations (14), (16), and (19) after their hypotheses are supplied.
They do not model `Ainf/Amax/Bmax`, prove the Kummer chart, prove `E*tau | mu`, establish the frame,
or replace Lean. No local Lean build, native reduction-engine run, axiom receipt, graph retirement,
C1 closure, or RH proof is claimed.

## RESUME HERE

**Single next action:** audit the exact use of this uniform multiplier in
`isCrystalline_of_trace_limit`: trace `delta tensor 1` through the finite quotients, the closed and
saturated invariant submodule, and the final division by the same `Bmax` unit. Preserve the common
`delta`, the `p^k` kernel estimates and every continuity/freeness hypothesis; do not reopen the
completed chart, radius or matrix-orientation proofs.

**HANDOFF TO:** manager/editor for one manuscript-ready conditional C1 delta. The primitive human
finite-fit, Selmer, denominator, Ribet and quantitative arithmetic suppliers remain OPEN.
