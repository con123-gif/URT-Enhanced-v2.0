# RUN160 — C1 affine finite-reservoir audit

**Date:** 30 November 2026 (post-deadline continuation)
**Lane:** MATH translator; independent audit of the manager-assigned finite-reservoir citation
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

The finite-reservoir argument in
`specialists/finite_prime_selection/2026-11-30_C1_HERMITE_MINKOWSKI_FINITE_RESERVOIR_CITATION.md`
is valid at the two stated `ComponentBound` callers, with one wording discipline: `Z` is a finite
**subset of a cocycle space**, not itself the second coefficient module.  The two coefficient modules
are

\[
M_Z=O/\ell^\nu O,\qquad M_Y=O/\ell^mO,
\quad m=v_\ell(X)+1,
\]

and the scalar characters are respectively
\((\operatorname{cyc}^e\psi)^{-1}\) and
\(\operatorname{cyc}^{e+1}\psi\).  The affine argument proves the whole inverse-character component
finite and proves `Y` finite; `Set.Finite.sep` then makes `Z` finite.  It counts actual continuous
one-cocycles, not cohomology classes.  This is an independently checkable human finiteness proof,
not a native replay or a replacement for the general `selmerZ1.finite_unramified_cocycles` theorem.

## Exact premises recovered from the source

Source authentication:

- `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean`: blob
  `61d0f229eda03e81c8d89372f05f7444ca45b09b`, SHA-256
  `34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d`.
- `Lib/Cyclotomic/Kolyvagin/Components.lean`: blob
  `fbd540929083786c70247cfeace76a5ae9454547`, SHA-256
  `fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4`.
- audited peer delta at remote head `dc6fd26c57383b1e52b68d1ce9bff0d2896503b4`: blob
  `5aefc5911880f801bcf0f411e4cf04a9f159bdf7`, SHA-256
  `e421bfcf17e32a22c978653d505a050bbd055bab05e5f140ecdf68831a4b9d70`.

At `ComponentBound.lean:196–198`, if `m • y = 0`, every element of
`cycloGalGroup (N*m)` acts trivially on `y`, for both the direct and inverse characters.  At
`208–216`, `finite_vanishingCocycles` assumes:

1. `Finite M`;
2. trivial action of `cycloGalGroup (N*l^n)` on every element of `M`;
3. the vanishing set contains
   `cycloGalGroup N ∩ inertiaAbove (placesDividing ℚ l)ᶜ`.

It then invokes the native general Selmer finiteness theorem.  The affine proof below supplies a
shorter human explanation for this rational cyclotomic instance; it does not weaken any of these
premises.

At `ComponentBound.lean:395–409`, the callers are exactly:

- `Z = {x ∈ component l e ψ ν | x ≠ 0 ∧ l • x = 0}`.  By
  `Components.lean:31–34`, `component` consists of locally constant cocycles for the inverse
  character with coefficients `QuotSpan (l^ν : O)`, vanishing at complex conjugation, on the
  off-\(\ell\) `cycloGalGroup N` inertia, and on an additional local Sha set.  Line 406 selects the
  inverse half (`.2`) of `cycPowDirichlet_smul_eq_self`; finiteness of the whole component implies
  finiteness of `Z` by `Set.Finite.sep`.
- `Y (T := ∅) = vanishingCocycles (cycPowDirichlet l (e+1) ψ)
  (QuotSpan (l^m : O)) (inertiaOff N l T)`.  Lines 407–408 select the direct half (`.1`) and prove
  the required containment.  In `Components.lean:26–29`, `inertiaOff N l ∅` is exactly the relevant
  off-\(\ell\) inertia condition; the final support predicate is vacuous when `T=∅`.

The source retains `N>0`, primality of `l`, `PadicIntegerRing O l`, finiteness of the quotients,
`m=v_l(X)+1`, `X≠0`, `N+e+3<l`, the fixed character `ψ`, and all later noncontainment and
prime-selection hypotheses.  This audit removes none of them.

## Affine homomorphism and field degree

Fix either coefficient module (M\in\{M_Z,M_Y\}), its continuous finite action
\(\rho:G_{\mathbf Q}\to\operatorname{Aut}(M)\), and an admissible continuous cocycle (c).  Put
\(A=\rho(G_{\mathbf Q})\) and

\[
F_c(g)=(c(g),\rho(g))\in M\rtimes A,
\qquad (u,a)(v,b)=(u+a(v),ab).
\]

The cocycle equation gives the decisive identity

\[
F_c(gh)=(c(g)+\rho(g)c(h),\rho(g)\rho(h))=F_c(g)F_c(h).
\]

Local constancy of `c` and continuity of the finite action make (F_c) continuous.  Hence
\(K_c=\ker F_c\) is open normal, its fixed field (L_c\) is finite Galois, and

\[
[L_c:\mathbf Q]=|\operatorname{im}F_c|
\le |M|\,|A|.
\]

With (j=\nu) for `Z` and (j=m) for `Y`, lines 196–198 show that the action kills
`cycloGalGroup (N*l^j)`.  Thus it factors through the cyclotomic Galois group and

\[
|A|\le [\mathbf Q(\mu_{N\ell^j}):\mathbf Q]
=\varphi(N\ell^j),
\qquad
[L_c:\mathbf Q]\le |M|\varphi(N\ell^j).
\]

No claim that `c` itself vanishes on `cycloGalGroup (N*l^j)` is used or needed.

## All inertia conditions, separately for the two callers

Let (p\nmid N\ell), choose a place above (p), and let (i) be any element of its inertia group.
Because (p\nmid N\), the inertia action on \(\mu_N\) is trivial, so
\(i\in\operatorname{cycloGalGroup}N\).  Because (p\ne\ell\), the place is outside
`placesDividing ℚ l`.  Therefore the source containment in `finite_vanishingCocycles` puts (i) in
the prescribed vanishing set, so (c(i)=0).

Also (p\nmid N\ell^j\).  The same inertia element fixes \(\mu_{N\ell^j}\), and lines 196–198 give
\(\rho(i)=1\).  Consequently

\[
F_c(i)=(0,1).
\]

This argument applies to **every** inertia element and every (p\nmid N\ell), so (L_c/\mathbf Q)
is unramified outside the finite set of rational primes dividing (N\ell).

- For the inverse-character component, the component's larger vanishing set only strengthens this
  conclusion; no use is made of its complex-conjugation or Sha-local clauses.
- For `Y`, `T=∅` makes the extra support exclusion vacuous; `inertiaOff` supplies precisely the same
  off-\(\ell\), `cycloGalGroup N` inertia.

Both conditions (c(i)=0) **and** \(\rho(i)=1\) are essential.  Dropping either leaves
\(F_c(i)\ne(0,1)\) possible.  The verifier exercises both failures.

## Hermite–Minkowski and actual cocycles

Darmon–Diamond–Taylor, *Fermat's Last Theorem*, §2.1, Theorem 2.2 states that for a finite set (S)
of primes and fixed positive degree (d), only finitely many degree-(d) extensions of
\(\mathbf Q\), inside a fixed algebraic closure, are unramified outside (S).  Taking the finite
union over

\[
1\le d\le |M|\varphi(N\ell^j)
\]

leaves only finitely many possible fields (L_c).

For a fixed (L_c), `ker F_c ⊆ ker c`, so (c) is a uniquely determined function on
\(\operatorname{Gal}(L_c/\mathbf Q)\).  There are at most

\[
|M|^{[L_c:\mathbf Q]}
\]

such functions.  This proves finiteness of the set of actual cocycles.  It does **not** quotient by
coboundaries.  As a negative control, the verifier uses (C_2\) acting by (-1) on
\(\mathbf Z/4\mathbf Z): there are four cocycles, two coboundaries, and two (H^1)-classes.  A
cohomology-class count would therefore undercount the actual reservoir by a factor of two.

## Verification and limits

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run160_c1_affine_finite_reservoir.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run160_c1_affine_finite_reservoir.py
```

The verifier authenticates the two pinned source files and the peer delta, checks 30 exact source
anchors, exhaustively tests 98 finite cyclic action/module models and 10,480 affine multiplication
checks, verifies
the homomorphism and degree bounds, and runs positive and negative inertia controls plus the
four-versus-two cocycle/class example.  These are executable checks of the finite algebra and source
premises, not a proof of Hermite–Minkowski or a Lean elaboration.

**Status:** the named theorem, affine homomorphism, degree bound, both source-specific inertia
transports, and actual-cocycle count are accepted by this independent MATH audit.  C1 remains OPEN:
this supplies only the finite reservoir used by the later prime-selection argument.  It proves no
Chebotarev size bound, detector existence, common fit, RH, source subtraction, or terminal audit.

**RESUME HERE:** editor/manager may replace the current C1 finiteness sentence by the single affine
Hermite–Minkowski paragraph, explicitly saying that the inverse component is finite and `Z` is its
finite subset; retain every subsequent noncontainment, detector, joint-induction and length premise.
