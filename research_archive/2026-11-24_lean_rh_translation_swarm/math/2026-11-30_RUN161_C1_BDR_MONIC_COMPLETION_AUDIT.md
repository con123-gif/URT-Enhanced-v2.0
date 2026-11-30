# RUN161 — C1 monic regularity and completion-filtration audit

**Date:** 30 November 2026 (post-deadline continuation)
**Lane:** MATH translator; independent audit of the manager-assigned de Rham period-ring delta
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

The monic-regularity and power-ideal completion argument in
`specialists/galois_representations/RUN153_C1_BDR_MONIC_SEPARATION_REGULARITY.md` is valid at the
assigned callers.  In particular, it does **not** need to assume that `Amax`, `BPlus`, or the residue
coefficient ring `Ainf/(p,xi)` is a domain.  It supplies the regularity of `xi` in `BPlus` before the
later domain instances and therefore removes the apparent circularity in the human explanation of
the contraction at `BdR.lean:115–134`.

This accepts a human mathematical supplier only.  The original native declarations remain in
place; no Lean replay, source removal, terminal dependency audit, or RH closure is claimed.

## Authenticated source and exact callers

- `Lib/PadicHodge/PeriodRings/AmaxStructure.lean`: blob
  `1be9736d2c48bece6dd038c72d14b6f807cff9df`, SHA-256
  `c00ffe73f254eecccf8414c4ff56a2aa7334d6669eec8a234c07f7c5c3a0e855`.
- `Lib/PadicHodge/PeriodRings/BdRPlus.lean`: blob
  `f828ee87f4914572d457b364b38c6c6b0fbc8372`, SHA-256
  `edf85c9b43a2fd45542b6ea32f9630414eb453899122bbcfcb8a55d8290151fd`.
- `Lib/PadicHodge/PeriodRings/BdR.lean`: blob
  `326d41233ac7638a50194f3ade22350c9b038ad5`, SHA-256
  `123685b6fe4abd81560b30149063f03101f605c8a924fe96e8fcdc92d3799c83`.
- Audited RUN153 delta at branch head `a8c246d858177f4e3b27a961d356c867aef8af83`: blob
  `83aac5832449879133ebb96e5f7a5b7c0925265b`, SHA-256
  `663424eb440d7e82e666abd4af51b7d0657a475f7924a125a028ed7818493563`.

The exact native inputs are:

1. `Amax` is the `p`-adic completion of
   \(A_{\inf}[X]/(pX-\xi)\), `BPlus=Amax[1/p]`, and `BdRPlus` is the \(\xi\)-adic completion of
   `BPlus` (`AmaxStructure.lean:141–155`).
2. \(pX=\xi\) and `p` is regular in `Amax` (`186–193`).  Hence `Amax → BPlus` is injective
   (`BdRPlus.lean:19–20`).
3. `Amax.exists_reduction_mod_p` gives
   \(F:A_{\max}\to(A_{\inf}/(p,\xi))[T]\), with
   \(p\mid y\iff F(y)=0\), and sends polynomial evaluation at `X` to coefficient reduction
   (`AmaxStructure.lean:287–297`).
4. For every monic `Q`, `p_pow_dvd_of_monic_mul` reflects
   \(p^r\mid Q(X)z\) to \(p^r\mid z\) (`299–301`).
5. `BPlus.eq_zero_of_forall_pow_dvd` is the universal \((\xi-pa)\)-adic separation supplier
   (`BdRPlus.lean:65–75`); `BdRPlus.xi_pow_dvd_iff` is the exact base/completion power-ideal
   correspondence (`98–101`).  The faithful-completion, prime, domain and DVR receivers follow at
   `129–144`.
6. `BdR.lean:115–134` consumes the resulting regularity while reflecting \(\xi^n\)-divisibility in
   the original Frobenius contraction.  Every original set, lift, Frobenius, theta-kernel,
   completeness and filtration premise remains required.

## Regularity without a domain

Write `S=Ainf`, `A=Amax`, `B=A[1/p]`, and let `L=X-a` for `a∈S`.  If
\(Lz=0\) in `A`, then for every `r`,

\[
p^r\mid Lz.
\]

The monic reflection theorem for `Q(T)=T-a` gives \(p^r\mid z\) for every `r`.  The existing
`p`-adic separation of `A` gives `z=0`.  Thus `L` is regular in `A`.  If `Lw=0` in `B`,
clear a `p`-denominator, use injectivity `A → B`, and apply the same conclusion;
therefore `L` is regular in `B`.  Since

\[
\xi-pa=p(X-a)=pL
\]

and `p` is a unit in `B`, every \(\xi-pa\) is regular in `B`, including \(\xi\) at `a=0`.
No multiplication cancellation in an as-yet-unproved domain occurs.

## Universal separation over a possibly nonreduced residue ring

Suppose `y∈B` is divisible by \((\xi-pa)^n\) for every `n`.  If `y≠0`, clear its
`p`-denominator and remove the largest common `p`-power to obtain `c∈A` with `p∤c`.
Because `p` is a unit in `B`, `c` is divisible there by `L^n` for every `n`.  Write the
quotient as \(d_n/p^{m_n}\).  In `A`,

\[
p^{m_n}c=L^n d_n.
\]

Monic reflection forces \(p^{m_n}\mid d_n\); cancelling the regular element \(p^{m_n}\) gives
\(c=L^n e_n\) in `A`.  Applying `F` yields a nonzero polynomial

\[
h=F(c)=(T-\bar a)^nF(e_n)
\]

in \((S/(p,\xi))[T]\).  The coefficient ring need not be reduced: multiplication by a monic
degree-`n` polynomial preserves the leading coefficient and increases the degree by exactly
`n` whenever the other factor is nonzero.  Thus \(n\le\deg h\) for every `n`, contradicted by
\(n=\deg h+1\).  Hence the intersection of all \((\xi-pa)^nB\) is zero.  This validates the peer's
degree argument as a safe replacement for any unjustified field-valued root-multiplicity reading.

## Exact powers in the completion

Let `t=xi` and \(C=\varprojlim_k B/t^kB\).  Regularity of `t` is the only cancellation input.
If the `n`-th coordinate of `x∈C` is zero, represent its \((k+n)\)-th coordinate as
\(t^n b_k\).  Compatibility says

\[
t^n(b_{k+1}-b_k)\in t^{k+n}B.
\]

Cancelling regular `t^n` gives \(b_{k+1}-b_k\in t^kB\), so the `b_k` define `b∈C` and
\(x=t^n b\).  The converse is immediate.  Therefore

\[
\ker(C\to B/t^nB)=t^nC,
\qquad C/t^nC\cong B/t^nB,
\]

including the automatic `n=0` case.  This is precisely the content consumed through
`BdRPlus.xi_pow_dvd_iff`; it is not an assumed property of an arbitrary completion.

The same coordinate cancellation proves `t` regular in `C`.  The existing theta theorem gives
\(C/tC\cong\mathbf C_p\).  Completeness makes every lift of a nonzero residue invertible by the
geometric series.  Separation gives each nonzero `x` a finite maximal `t`-order, so
\(x=t^n u\) with `u` a unit.  Products are nonzero by regularity, and a nonzero ideal is generated
by an element of least `t`-order.  The domain and DVR receivers therefore follow without using
either receiver as an input.

The countermodel `B=Z/4Z`, `t=2` has `t·2=0` with `2≠0`.  It demonstrates that the
regularity step cannot be dropped from the coordinate-kernel argument.

## Adaptive branch decision and verification

Three local routes were compared: (a) invoke the later DVR instance, (b) treat the residue
coefficient ring as a field, or (c) use monic reflection and `p`-adic separation.  Route (a) is
circular for this human supplier; route (b) adds an unavailable premise.  Route (c) closes
regularity, after which the same live state propagates through universal separation and completion
coordinates.  The completion proof was not merged with the narrower contraction: downstream DVR
consumers still need it.

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run161_c1_bdr_monic_completion.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run161_c1_bdr_monic_completion.py
```

Actual stdout: `RUN161 PASS`; 4 authenticated files, 30 exact anchors, 5,645,631 monic
`p`-power-reflection checks, 1,822,902 monic-regularity checks, 5,588 completion-filtration checks,
and 993 each of series factorizations and geometric inverses.  The verifier also executes the
nonregular `Z/4Z` obstruction.  These finite checks validate the algebraic identities and negative
control, not Fontaine's period-ring premises or Lean elaboration.

**Status:** RUN153's monic regularity, universal separation, and exact completion-power argument are
accepted by this independent MATH audit.  The C1 period-ring chain and overall RH reconstruction
remain OPEN; `BPlus.mu_ne_zero`, the rest of the common-fit construction, and all terminal audits
remain separate obligations.

**RESUME HERE:** editor may integrate the one monic-regularity/separation paragraph at the existing
C1 contraction seam, retaining the full completion/DVR sentence for its actual downstream users.
The next distinct adjacent MATH action is the manager-assigned source audit of `BPlus.mu_ne_zero`
only if it returns to this lane; do not infer it from the domain conclusion audited here.
