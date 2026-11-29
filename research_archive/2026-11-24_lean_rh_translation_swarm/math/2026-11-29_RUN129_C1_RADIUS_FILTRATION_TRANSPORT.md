# RUN129 — C1 radius generator to universal filtration transport

**Date:** 29 November 2026  
**Lane:** MATH (human-readable derivation)  
**Status:** HUMAN-DERIVED caller delta; **not** a native replay, **not** an RH proof, and **not** closure of C1/C3.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Frozen context and exact sources

This run obeys the 24-hour consolidation directive. It does not change the frozen native baseline, the canonical live spine, or the live obligation ledger.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `1bcc460bf4a9049ab7897dba26b610ab463236ec`.
- `LIVE_PROOF_SPINE.md` blob `b55b97803890ff1bc33b99f66d3b693350c1d753`.
- `LIVE_OBLIGATIONS.md` blob `82cde4e8320b751e9972b5b0bebe4fccd3b8ada9`.
- Parent branch head immediately before publication: `3767d52329fbd3c47e5feee00d71a62fe3769a97`.

Pinned compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- `grh-compact/src/Lib/PadicHodge/WachKisin/FrameTheorem.lean`, blob
  `57d6daa6060f9f00eb27be6525460ba942a73f08`, especially `frame_theorem` and its
  local identities `I`, `G'`, `K`, `D`, and the exact `radius_lemma` caller.
- `grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, blob
  `e3cf139874cd85a9e5642c277e8b51b9343add9a`, the statement and construction of
  `radius_lemma`.

Existing human inputs retained, not repeated:

- RUN128 quantitative radius-span caller delta, blob
  `daf61fa4806a48e4a8d570f3a82bcd54ab981358`.
- RUN58 compact frame/retraction/Hodge reconstruction, blob
  `984471ea3622597e9c8a62b242c75f53929f6441`.

RUN58 explicitly leaves the uniform radius estimate retained rather than derived. It gives the
evaluation identity and frame background, but it does not supply the caller-level decomposition
below. Repository searches for the exact fixed-base/filtered-error transport found no duplicate.

## Adaptive resistance update

RUN128 closes the algebraic part of the radius statement: the natural-congruence generators span
the required `p^(4*delta)` multiple. The least-resistance live edge is therefore no longer the
matrix cancellation. It is the next line of the actual caller: prove that every such generator
has Galois difference in `Fil^A` for every crystalline form and every element of the designated
Galois subgroup.

The compact proof does not need a new norm estimate. It separates the evaluation into one exactly
fixed term and one term already in `Fil^A`.

## Exact caller data and quantifiers

Fix the data already present at `frame_theorem`:

- a level `l`, a natural filtration index `A`, and a radius parameter `delta`;
- the frame columns `n_i` and their Frobenius-linear combination `nu_l(t)`;
- a crystalline form `mu` with `hmu : mu in L.forms`;
- an element `g` of `Gp p`, used through the caller's subgroup hypothesis `fixes g`;
- the unit matrix `V` over `Amax` and constant matrix `D` over `BPlus` returned by
  `radius_lemma`;
- fixedness `hD : forall g, FixesLambda ... g -> g • D = D`;
- the factorization
  \[
  \varphi^l Z=E_l^a\,D\,V,
  \tag{F}
  \]
  where `E_l = frobE l` and `a` is the frame height.

Let `y` be one of RUN128's natural-congruence generators. Unpacking its membership gives a
natural vector `r : d -> Nat` and a vector `w` such that, after embedding into `BPlus`,

\[
Vy=r+E^A w.
\tag{N}
\]

The target is exactly

\[
g\,\mu(\nu_l(y))-\mu(\nu_l(y))\in\operatorname{Fil}^A
\tag{T}
\]

for every `mu`, `hmu`, and `g` above. No form, coordinate, or group element is selected once and
for all.

## Evaluation factorization

Define the row vector

\[
c_l(\mu)=\operatorname{basisValues}(\mu)\,\psi_l(M).
\]

The local source identity `G'` says

\[
E_l^a\,\mu(\nu_l(t))
 =c_l(\mu)\cdot\bigl(\varphi^l Z\,t\bigr).
\tag{G}
\]

Substitute (F), then use the unit/cancellation already implemented in the source's `simpa`. For
`t=y`, equation (N) gives

\[
\begin{aligned}
\mu(\nu_l(y))
 &=c_l(\mu)D(Vy)\\
 &=c_l(\mu)Dr+c_l(\mu)D(E^Aw).
\end{aligned}
\tag{1}
\]

Set

\[
B=c_l(\mu)Dr,
\qquad
F=c_l(\mu)D(E^Aw).
\tag{2}
\]

Thus the required evaluation is `B + F`. This is an equality in the caller's `BPlus`/`BdR`
ambient module; it is not merely a congruence modulo the filtration.

## The base term is exactly fixed

The local equivalence `I l` rewrites `hmu : mu in forms` as coordinatewise invariance of
`c_l(mu)`. Therefore

\[
g\,c_l(\mu)=c_l(\mu).
\tag{3}
\]

The radius output gives

\[
gD=D
\tag{4}
\]

from `hD g (fixes g).1`. Finally, every entry of `r` is a natural number embedded in the scalar
ring, hence is fixed. Equations (3) and (4), together with equivariance of matrix multiplication,
give

\[
gB=B.
\tag{5}
\]

This is the exact role of the constant factor `D`: natural residue alone would not make `B`
fixed if `D` were not fixed by the same subgroup.

## The error term is in `Fil^A`

The local lemma

\[
K(l,hmu)=\texttt{mem_valueField_of_fixed}((I(l)).1(hmu))
\]

has two outputs. Its first output puts every coordinate of `c_l(mu)` in `Fil^0`. The remaining
factors satisfy:

1. `frobE_zpow_mem_hodgeFil 0 A` puts `E_l^A` in `Fil^A`;
2. `algebraMap_mem_hodgeFil_zero` puts the algebra-map image of every coordinate of `D w` in
   `Fil^0`;
3. `mul_mem_hodgeFil` adds the indices under multiplication; and
4. `sum_mem` preserves `Fil^A` under the finite dot-product sum.

Consequently the exact source expression proves

\[
F=c_l(\mu)D(E^Aw)\in\operatorname{Fil}^A.
\tag{6}
\]

The index here is the caller's `A : Nat`. No conversion to the signed downstream exponent
profiles of RUN72 occurs at this step, so there is no hidden sign reversal or off-by-one shift.

## One decisive subtraction

The Hodge filtration is stable under the Galois action. Hence (6) implies both

\[
gF\in\operatorname{Fil}^A,
\qquad
F\in\operatorname{Fil}^A,
\]

and submodule closure gives

\[
gF-F\in\operatorname{Fil}^A.
\tag{7}
\]

Using (1), (2), and the exact fixedness (5), the target difference cancels to precisely this
error difference:

\[
\boxed{
g\mu(\nu_l(y))-\mu(\nu_l(y))
=g(B+F)-(B+F)=gF-F\in\operatorname{Fil}^A.}
\tag{8}
\]

This is the complete caller-level transport promised by RUN128.

## Value-field membership is independent and preserved

The Galois-difference argument does not itself prove that `nu_l(y)` lies in the intended
value-field module. The source supplies that separately before the radius call. Its local theorem
`D l` identifies the span of the Frobenius-shifted frame columns with
`valueFieldPoints (frobKisinAinf l)`. Since `nu_l(y)` is their linear combination, it has the exact
value-field membership required by the returned generator.

Keeping this argument separate prevents a false inference that a filtration congruence alone
implies value-field membership.

## Verification and honest boundary

Executed this run:

- Read back all campaign and source blobs named above from GitHub.
- Compared the exact `frame_theorem` body with RUN58 and RUN128; repository searches found no
  existing checkpoint containing this fixed-base/filtered-error caller proof.
- Checked the source term that closes (7):
  `sub_mem (smul_mem_hodgeFil (toGp g) F) F`, applied to the finite sum proving (6).
- `lean`, `lake`, and `elan` were absent from the local PATH. No native replay was run, and no
  new PASS or axiom receipt is claimed.

This checkpoint closes only the **human transport from a radius natural-congruence generator to
the universal `Fil^A` Galois-difference assertion at the actual `frame_theorem` caller**. It remains
conditional on the native radius factorization, fixedness output, frame evaluation identity, and
period-ring filtration lemmas. It does not close the quantitative radius construction itself,
the period-matrix frame foundations, C1/C3, or RH.

## Failed and retired routes

- Inferring fixedness from `r : d -> Nat` alone: invalid; the constant matrix `D` must also be
  fixed, and the caller uses `hD` explicitly.
- Treating `G'` as already divided by `E_l^a`: invalid without the unit/cancellation step supplied
  by the exact factorization and source `simpa`.
- Deriving value-field membership from (8): invalid; membership comes from the separate local
  span equality `D l`.
- Importing RUN72's signed exponent bookkeeping here: unnecessary and risks a sign mismatch;
  the present caller has `A : Nat`.
- Revisiting RUN128's `p^(4*delta)` matrix cancellation: retired because no hypothesis mismatch
  was found in this transport audit.

## RESUME HERE

**Single next action:** descend the exact `radius_lemma` construction of the fixed factor `D` and
unit factor `V` far enough to audit the two outputs consumed above—
`g • D = D` for every fixer of `Lambda`, and
`phi^l Z = frobE(l)^a • (D * V)`—at their first Dwork-iteration caller. Preserve the chart,
`3e <= p^l`, rank-independent denominator, and subgroup quantifiers; do not reopen the completed
RUN128 span cancellation or the transport (8) unless that supplier audit finds a mismatch.
