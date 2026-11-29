# MATH RUN127 — C1 has two live caller mouths; RUN119 is not yet an adapter

29 November 2026. Consolidation-sprint, source-matched human audit. This is
not a Lean pass, a terminal cut, or a proof of RH.

Pins: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
Frozen native endpoint baseline: Actions run `46167991747`. Current mission,
spine, and obligations were reread before this audit. Credit Levent Alpöge,
Lukas Sernau, Cornelius Lytollis (@con123-gif), the named source authors, and
the collaborating model agents; this delta was prepared by ChatGPT/Codex
(GPT-6 base; serving variant undisclosed).

## 1. Exact root-reachable C1 mouths

The original compact theorem is

```lean
lemma exists_isFitFamily {P} (D : Data P) : ∃ θ, D.IsFitFamily θ
```

in `grh-compact/src/New/Selmer/FitTwistsExist.lean`, source blob
`da769eba595af2f883eed9b82dbd322a521aea14` in the campaign audit. Its proof
has two separate arithmetic mouths which must not be merged merely because
both have been labelled C1:

1. **Row mouth.** The first two choices call `exists_row_for_all_twists` and
   `exists_hasRow_auxPair` from `New/Selmer/RowsExist.lean`. The latter calls
   the original `sphericalCompat_std` from
   `Lib/GaloisRep/Main/SphericalAllRanks.lean`. That theorem constructs the
   attached representation and invokes the original local-clause machinery,
   including `local_clauses_of_trace_limit`.
2. **Budget mouth.** The prime-budget calculation calls the original
   `exists_length_shaOdd_le` from
   `Lib/Cyclotomic/OddSha/OddShaBound.lean`. That theorem has its own explicit
   detector `exists_detecting_points_cocycles`; in the printed proof it builds
   a finite detector from cyclotomic/ray-class data and then feeds the
   Stickelberger/component bounds. It is not discharged by a different-ideal
   estimate alone.

Therefore a local different/Hermite theorem is not yet an actual caller
replacement. It becomes root-reachable only after a named, type-correct
adapter reaches an original declaration used by one of the two mouths above.
No such adapter is present in RUN119.

## 2. What RUN119 really supplies

The prepared Galois RUN119 joins the candidate roots
`RHGaloisRun117.different_count_lt_of_fixed_orbit` and
`RHGaloisRun118.actual_galois_factor_bound`. Under the retained finite Galois
number-field hypotheses it aims to prove, for a prime `p` of `K` and a prime
`P` above it,

\[
 d_P < e(P/p)\bigl(\operatorname{ord}_p(n)+1\bigr),
 \qquad n=[L:K].
\]

RUN119 is prepared, not accepted: no state branch or completed workflow
receipt for `rh-compact-galois-different-orbit-20261129` was found in this
run. RUN118 itself says that unramified support, discriminant norm transport,
Hermite, and the actual Selmer caller remain open. Those qualifications are
mathematical dependencies, not replay-only bookkeeping.

## 3. Correct global valuation equation

The informal sentence “`v_P(q) ≥ 1`” is too weak to justify the advertised
global divisibility. The exact tower calculation is as follows. Let `ell` be
the rational prime below `p`, let `P | p | ell`, and let the squarefree
integer `q` contain `ell` once. For the rational integer `n`,

\[
 \operatorname{ord}_p(n)=e(p/\ell)v_\ell(n),
 \qquad e(P/\ell)=e(P/p)e(p/\ell).
\]

Hence the decisive equation is

\[
\begin{aligned}
 \operatorname{ord}_P(nq)
 &= e(P/p)\operatorname{ord}_p(n)+e(P/\ell) \\
 &= e(P/p)e(p/\ell)\bigl(v_\ell(n)+1\bigr).
\end{aligned}
\]

Since ramification indices are positive,

\[
 d_P<e(P/p)(\operatorname{ord}_p(n)+1)
 \quad\Longrightarrow\quad
 d_P\le \operatorname{ord}_P(nq).
\]

Together with `d_P=0` outside the chosen ramified support, this is the exact
prime-by-prime statement needed for

\[
 \mathfrak D_{L/K}\mid (nq)\mathcal O_L.
\]

Taking ideal norms then gives

\[
 N_{L/\mathbf Q}(\mathfrak D_{L/K})
 \le (nq)^{[L:\mathbf Q]},
\]

and the discriminant tower identity yields the advertised Hermite input.
This step still requires the original support theorem and the library's
ideal-divisibility/norm orientation; the arithmetic equation does not supply
them automatically.

## 4. Reproducible finite sanity check

The integer implication above was exhaustively checked for
`1 ≤ e(P/p), e(p/ell) ≤ 8`, `0 ≤ v_ell(n) ≤ 8`, and every
`0 ≤ d_P < e(P/p)(ord_p(n)+1)`. Command:

```text
python3: enumerate e_PK,e_KQ,vQ,d; assert
d <= e_PK*e_KQ*(vQ+1)
```

Actual output:

```text
{'cases': 49248, 'status': 'ok',
 'identity': 'ord_P(nq)=e(P/p)*e(p/l)*(v_l(n)+1)'}
```

This is only a regression of the elementary inequality, not a universal
proof or a Lean receipt.

## 5. The exact adapter target and its mathematical proof spine

A fresh search of the pinned compact source identifies the missing original
declaration: `selmerZ1.finite_unramified_cocycles`. It is used directly in
`Lib/Cyclotomic/Kolyvagin/ComponentBound.lean` to prove
`finite_vanishingCocycles`. That result feeds the component detector and hence
the budget mouth ending at `exists_length_shaOdd_le`. It is also consumed by
the compact Selmer triangle/reciprocity files. Thus RUN119 has a legitimate
root-reachable destination, but the adapter has not been written.

The shortest human proof of that adapter is the following standard affine
action argument, with all hypotheses visible. Fix the finite discrete module
`V`, its continuous action `rho`, and a finite set `S`. For each continuous
cocycle `z` unramified outside `S`, let the absolute Galois group act on the
finite affine set underlying `V` by

\[
 g\star x=\rho(g)x+z(g).
\]

The cocycle identity is exactly the equation making this an action. Its
kernel is open and normal, so its fixed field `L_z/K` is finite Galois, and

\[
 [L_z:K]\le |\operatorname{Aff}(V)|.
\]

Continuity of the fixed finite-image linear action gives one finite set
`R_rho` outside which inertia acts trivially on `V`. Since `z` vanishes on
inertia outside `S`, the affine action is unramified outside the single fixed
set `S union R_rho`. RUN119's different estimate, after the support and norm
steps in section 3, gives a discriminant bound depending only on `K`,
`|Aff(V)|`, and `S union R_rho`, not on `z`. Hermite therefore leaves only
finitely many possible fields `L_z`.

For a fixed such field `L`, every `z` factors through the finite group
`Gal(L/K)` and is determined by a function

\[
 \operatorname{Gal}(L/K)\longrightarrow V.
\]

There are finitely many such functions; imposing the cocycle and inertia
equations only takes a subset. A finite union over the Hermite list proves
the exact original finiteness statement.

This locates the genuine shared junction: the RUN111 affine-action supplier
and RUN119 discriminant supplier must be joined at the full original type of
`selmerZ1.finite_unramified_cocycles`, not merely at a new finiteness
reformulation. The proof still needs authenticated implementations of the
uniform coefficient ramification set, affine fixed-field/unramified
transport, Hermite enumeration, and the final factor-through injection.

## 6. Consolidation decision and surviving gap

Dynamic resistance is now lower at the caller boundary than in another local
different variant. Preserve RUN114–119 as a candidate local supplier, but do
not retire `sphericalCompat_std`, `local_clauses_of_trace_limit`,
`exists_detecting_points_cocycles`, or `exists_length_shaOdd_le` on its basis.
The precise next mathematical action is singular:

**RESUME HERE:** write one type-correct adapter to the complete original
`selmerZ1.finite_unramified_cocycles` statement by composing the accepted
RUN111 affine action with RUN119's candidate discriminant bound. Preserve the
finite module, continuity, arbitrary finite `S`, and cocycle (not only
cohomology-class) quantifiers. First replay RUN117+118 and prove unramified
support plus norm orientation. Then audit the affine fixed field, the uniform
ramification set of `rho`, Hermite enumeration, and the injective
factor-through map. Replay success alone still does not create this adapter.

