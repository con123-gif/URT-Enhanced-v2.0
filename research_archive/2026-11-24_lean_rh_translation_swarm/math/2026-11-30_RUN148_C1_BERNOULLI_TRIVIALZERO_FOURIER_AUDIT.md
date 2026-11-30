# RUN148 — C1 Bernoulli, trivial-zero, and Fourier audit

Date: 2026-11-30  
Lane: MATH  
Status: **source-linked supplier delta; no RH claim and no new Lean replay**

## Pins and downstream use

- Compact source: `leanprover-community/riemann-hypothesis`, commit
  `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Mathlib dependency: `leanprover-community/mathlib4`, commit
  `56a005855ea17e0b0958f73ec801ae140b0a1679` (the exact revision in the compact
  source `lakefile.toml`).
- Primary caller: `src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean`, lines
  21–26 and 38–49; the results are consumed in lines 72–94 by
  `exists_isStickelbergerBound`.
- Imprimitive functional-equation bridge:
  `src/Lib/General/NumberTheory/ZeroSymmetry.lean`, lines 19–32.
- Downstream accepted reconstruction: MATH RUN147, especially its assertion
  that the group-circulant matrix has no zero character eigenvalue.  This note
  pays the three hypotheses hidden in that sentence; it does **not** replace or
  alter the RUN147 determinant witness.

Source SHA-256 values used by the executable audit are recorded in the verifier.

## 1. The exact integral-lift statement

For `N >= 1`, put

\[
  \mathcal L_N=\{P\in\mathbf Q[X]:P(X/N)\in\mathbf Z[X]\}.
\]

The source theorem `smul_bernoulli_mem_lifts` says, for every `n >= 0`,

\[
  (n+1)!N^n B_n(X)\in\mathcal L_N. \tag{1}
\]

This is stronger and more precise than merely saying that Bernoulli
denominators are bounded: the factor `N^n` is part of the theorem and is what
makes substitution by `X/N` integral.

### Source induction, expanded

Mathlib's pinned `Polynomial.bernoulli_eq_sub_sum` is the exact identity

\[
 (n+1)B_n(X)=(n+1)X^n-
   \sum_{0\le k<n}\binom{n+1}{k}B_k(X). \tag{2}
\]

Multiply (2) by `n! N^n`.  The leading term becomes

\[
  (n+1)!N^nX^n,
\]

which becomes `(n+1)! X^n` after `X -> X/N`, hence lies in
`mathcal L_N`.  For `k<n`, the induction hypothesis supplies

\[
  (k+1)!N^k B_k(X)\in\mathcal L_N. \tag{3}
\]

The coefficient of this element in the `k`-summand is the natural number

\[
 q_{n,k,N}=
 \frac{n!}{(k+1)!}\,N^{n-k}\binom{n+1}{k}. \tag{4}
\]

Indeed `k+1 <= n`, so `(k+1)!` divides `n!`, and `N^k` divides
`N^n`.  Therefore

\[
 n!N^n\binom{n+1}{k}B_k
   =q_{n,k,N}\big((k+1)!N^kB_k\big)\in\mathcal L_N. \tag{5}
\]

Closure under finite sums and subtraction proves (1).  This is exactly the
work performed by lines 23–26: `bernoulli_eq_sub_sum` opens (2), the recursive
call supplies (3), and `Nat.div_mul_cancel` plus the two monotonicity goals
certifies the divisibility used in (4).

A coefficient check gives the same conclusion independently.  Since

\[
 B_n(X)=\sum_{i=0}^{n}\binom ni B_iX^{n-i},
\]

the coefficient of `X^(n-i)` in `(n+1)!N^n B_n(X/N)` is

\[
 (n+1)!\binom ni B_iN^i\in\mathbf Z. \tag{6}
\]

The executable audit checks (2), (4), and (6) exactly over `Fraction`, not by
floating point.

## 2. Trivial zeros: exact quantifiers and the imprimitive correction

The compact theorem is

\[
 \forall N\ge1\ \forall e\in\mathbf N_{>0}\ 
 \forall\chi\pmod N,\qquad
 L(\chi,-e)=0\iff \chi(-1)=(-1)^e. \tag{7}
\]

There is **no primitivity hypothesis** in (7).  The source first reduces an
arbitrary character to its primitive character at conductor `M | N`.  The
change-of-level formula introduces the finite Euler product

\[
 \prod_{p\mid N}\left(1-\chi(p)p^{-s}\right). \tag{8}
\]

`prod_euler_factor_ne_zero` proves that (8) is nonzero whenever
`Re(s) != 0`; at `s=-e` this follows from `e>0`.  Thus the imprimitive Euler
factors cannot create or remove the zero under discussion.

The remaining implications are source-local:

1. `s=-e` has `Re(s) != 0` and `s != 1`, so
   `LFunction_one_sub_eq_zero` applies.
2. Its reflected point is `1-s=1+e`.  The source invokes
   `LFunction_ne_zero_of_one_le_re`, so the reflected L-value is nonzero.
3. Hence a zero at `-e` is exactly a zero of the gamma factor.  For an even
   character the factor is `Gamma_R(s)`; for an odd character it is
   `Gamma_R(s+1)`.  The pinned criterion
   `Gamma_R(z)=0 iff z=-2m` (`m` natural, with Mathlib assigning zero at the
   gamma poles) gives

\[
 \gamma_\chi(-e)=0
 \iff
 \begin{cases}
 e\text{ even},&\chi(-1)=1,\\
 e\text{ odd},&\chi(-1)=-1,
 \end{cases}
 \iff \chi(-1)=(-1)^e. \tag{9}
\]

This also fixes the sign convention used by RUN147: the nonvanishing branch is
`chi(-1) = -(-1)^e`, not the same-parity branch.

## 3. Fourier inversion: the missing field hypothesis and orientation

The pinned Mathlib theorem `DirichletCharacter.sum_characters_eq` assumes

- `N != 0`;
- the coefficient ring is an integral domain; and
- it has enough roots of unity of exponent `exp((ZMod N)^x)`.

All three hold for the actual caller over `C`.  The theorem says

\[
 \sum_\chi\chi(u)=
 \begin{cases}
 \varphi(N),&u=1,\\
 0,&u\ne1.
 \end{cases} \tag{10}
\]

Let `G=(ZMod N)^x` and suppose the left-kernel vector `w:G -> C` obtained in
lines 87–94 satisfies

\[
 k(\chi):=\sum_{s\in G}w(s)\chi(s)=0
 \quad\text{for every character }\chi. \tag{11}
\]

For fixed `a in G`, multiply (11) by `chi(a^{-1})` and sum over all
characters.  Finite sums may be interchanged, and multiplicativity gives

\[
 \begin{aligned}
 0
 &=\sum_\chi k(\chi)\chi(a^{-1})\\
 &=\sum_{s\in G}w(s)\sum_\chi\chi(sa^{-1})\\
 &=\varphi(N)w(a). \tag{12}
 \end{aligned}
\]

Because `N>=1`, `phi(N)>0`, and `C` has characteristic zero, (12) implies
`w(a)=0`.  Thus `w=0` and the circulant matrix has trivial left kernel.
The inverse `a^{-1}` is essential: no unproved conjugation convention is being
used.  This is precisely the orientation in source line 94 (`chi a⁻¹`).

## 4. What changed, and what did not

This audit resolves three manuscript omissions in RUN147:

1. it supplies the exact quotient (4) behind Bernoulli integrality;
2. it states why the trivial-zero theorem is valid for imprimitive characters;
3. it states the roots-of-unity hypothesis and derives the inverse-oriented
   Fourier inversion (12).

It does **not** independently replay `StickelbergerInteger.lean` in Lean, and
it does not certify the separate eigenvalue normalization/sign computation in
RUN147.  Those remain audit/replay work, not missing mathematics in the three
steps above.  No mathematics is retired until that terminal audit succeeds.

## Verification performed

Command:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run148_c1_bernoulli_trivialzero_fourier.py \
  --source-root /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact
```

The verifier checks the pinned source hashes and anchors, the Mathlib pin, the
Bernoulli recurrence and all scaled coefficients for a finite exact grid, the
factorial/power quotient (4), gamma parity, and cyclic character orthogonality.
These are regression certificates, not a proof of the universal theorems and
not a Lean build.

Observed output after correction:

```text
RUN148 finite/source audit PASS
source_hashes=3 anchors=10 mathlib_pin=1
bernoulli_recurrence=18 quotient=2052 scaled_coefficients=2280
gamma_parity=80 cyclic_orthogonality=2080
scope=finite regression plus source identity; not Lean and not an RH proof
```

## Failed routes retained

- **Primitive-only shortcut rejected.**  It would drop the Euler product (8)
  and would not establish the theorem actually called by the compact source.
- **Bare Bernoulli denominator bound rejected.**  Without `N^n`, it does not
  imply integrality after `X -> X/N`.
- **Conjugate-character inversion rejected.**  The source uses the algebraic
  inverse `chi(a^{-1})`; (12) proves exactly that orientation.
- **Verifier boundary failure retained.**  The first run applied the scalar
  zero-evaluation Bernoulli recurrence at `n=0` and failed.  At `n=0` the
  polynomial recurrence has the nonzero leading term `X^0`; the scalar
  recurrence starts at `n=1`.  The certificate now treats that boundary
  explicitly and the full rerun passed with the output above.

## RESUME HERE — single next action

Independently audit the RUN147 character eigenvalue formula against source
lines 81–92, including the Hurwitz-zeta normalization and both correction
terms, and record either the corrected scalar or a source-exact confirmation;
do not rebuild the determinant or the three premises paid here.

