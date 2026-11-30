# RUN153 — finite local extension: normalized order scaling and the inertia criterion

30 November 2026. Mathematics-translator lane. Source-matched human derivation at
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Credit Levent Alpöge,
Luke Sernau, Anthropic collaborators and Claude for the pinned formal proof.

This pays the two clauses left open by RUN152 inside
`Lib/ClassField/Places/LocalExtension.lean:19–49`:

\[
  \operatorname{ord}_{k'}=e\,\operatorname{ord}_k,
  \qquad I_A\le V\Longrightarrow e=1.
\]

It does **not** repeat the finite-stabilizer bridge in
`DecompositionLocal.lean:169–171`, and it does not prove RH or remove any source.

## 1. Exact setting and retained premises

Let \(\Gamma\) act continuously and faithfully on the algebraically closed field
\(\Omega\), let \(A\) be a valuation subring, and assume
`G : IsLocalGalois Γ k A`. Thus the action is the pinned profinite Galois action,
every element of \(\Gamma\) stabilizes \(A\), \(A\cap k\) is a DVR, and its
residue field is finite. Let \(V\) be an **open**, not necessarily normal,
subgroup and

\[
  k'=\Omega^V=\texttt{fixedFieldOf V}.
\]

Retain exactly the source typeclass hypotheses at `LocalExtension.lean:19–20`:
the field and algebra structures on \(k'\), `IsProGalois V k' Ω`, the scalar
tower \(k\subset k'\subset\Omega\), and finite-dimensionality of \(k'/k\).
The proof at lines 28–32 first establishes that \(A\cap k'\) is again a DVR
with finite residue field, hence obtains
`L : IsLocalGalois V k' A`. No completeness assumption and no normality of
\(V\) are added.

Write

\[
 O=A\cap k,\quad P=A\cap k',\quad
 q=|\kappa(O)|,\quad q'=|\kappa(P)|.
\]

Choose uniformizers \(\pi\in k\) and \(\pi'\in k'\). The DVR factorization
lemma `IsUniformiser.exists_val_eq_zpow` gives a unique integer \(e\) with

\[
  A(\pi)=A(\pi')^e. \tag{1}
\]

Both uniformizer values are strictly below one. Equation (1), together with
the fact that \(A(\pi)\le1\), forces \(e>0\); this is the `lift e to ℕ` step at
lines 36–37. Henceforth \(e\in\mathbb N_{>0}\).

Let

\[
  f=[\kappa(P):\kappa(O)].
\]

The finite-field cardinality formula gives

\[
  q'=q^f. \tag{2}
\]

The quotient/tensor calculation `hc` at lines 33–35 says, for every
\(x\in O\),

\[
  |P/xP|=|O/xO|^{[k':k]}.
\]

Apply this to \(x=\pi\). The uniformizer quotient formula
`IsUniformiser.card_quot` and (1) give

\[
  (q')^e=q^{[k':k]}.
\]

By `eq_fixingSubgroup_of_isProGalois`, \([k':k]=[\Gamma:V]=V.index\).
Substitute (2). Since `finite_residue.one_lt_card` gives \(q>1\), powers of
\(q\) are injective, so

\[
  e f=V.index. \tag{3}
\]

This is the exact `Nat.pow_right_injective` step at lines 38–40. It is not an
extra degree theorem smuggled into either requested clause.

## 2. The normalized-order scaling

Fix \(x\in\Omega^\times\), and put
\(r=\operatorname{ord}_k(x)\in\mathbb Q\). Write
\(n=\operatorname{den}(r)>0\) and \(a=\operatorname{num}(r)\), so

\[
 nr=a. \tag{4}
\]

The uniformizer characterization
`IsUniformiser.val_pow_eq_iff_mul_ordRat` for \(\pi\) turns (4) into

\[
 A(x)^n=A(\pi)^a.
\]

Use (1), including integer powers:

\[
 A(x)^n=A(\pi')^{ea}.
\]

Apply the same characterization over \(k'\), now with \(\pi'\):

\[
 n\operatorname{ord}_{k'}(x)=ea.
\]

Using (4) and \(n>0\),

\[
 \operatorname{ord}_{k'}(x)=e\operatorname{ord}_k(x). \tag{5}
\]

As this holds for every \(x\), extensionality gives the equality of additive
homomorphisms in the source statement. Lines 46–49 implement exactly this
argument with `den_mul_eq_num`, `zpow_mul`, and the two uniformizer
characterizations. In particular, (5) is not inferred from a convention about
normalizations: it is proved by comparing the same valuation \(A\) against
the two chosen uniformizers.

## 3. Inertia containment forces \(e=1\)

Let \(I_A=\texttt{inertiaGroup Γ A}\), and assume

\[
 I_A\le V. \tag{6}
\]

Choose an arithmetic Frobenius \(\sigma\in\Gamma\) for \(k\), so its residue
exponent is \(q\). The pinned theorem `IsLocalGalois.frobenius_spec` also says
that

\[
 \{\sigma^n i:n\ge0,\ i\in I_A\}
 \quad\text{is dense in }\Gamma. \tag{7}
\]

Choose an arithmetic Frobenius \(\sigma'\in V\) for \(k'\). By (2),
\(\sigma^f\) and \(\sigma'\) both have residue exponent \(q'=q^f\). The
`IsFrob.inv_mul` lemma therefore gives

\[
 \tau=(\sigma^f)^{-1}\sigma'\in I_A.
\]

By (6), \(\tau\in V\); also \(\sigma'\in V\). Hence

\[
 \sigma^f=\sigma'\tau^{-1}\in V. \tag{8}
\]

Now use the finite **coset set** \(\Gamma/V\); no quotient-group structure and
no normality of \(V\) are used. Consider

\[
  \{[1],[\sigma],\ldots,[\sigma^{f-1}]\}\subseteq\Gamma/V.
\]

For an element \(\sigma^n i\) in the dense set (7), (6) deletes the inertia
factor in its coset, and (8) reduces \(n\) modulo \(f\). Thus its coset is one
of the displayed \(f\) cosets. That finite subset is closed because
\(\Gamma/V\) is finite discrete; its inverse image is closed and contains the
dense set (7), hence contains all of \(\Gamma\). Equivalently, the source's
map

\[
  \operatorname{Fin}(f)\longrightarrow\Gamma/V,
  \qquad j\longmapsto[\sigma^j]
\]

is surjective. This is precisely the `isClosed_property (D s)` and
`card_le_card_of_surjective` block at lines 41–45. Consequently

\[
 V.index=|\Gamma/V|\le f. \tag{9}
\]

The index is positive (`finrank_pos`), so (3) gives \(f>0\). Combining (3)
and (9),

\[
 ef\le f,
\]

and the positive integer \(e\) must be \(1\). This proves the second requested
clause without invoking the larger theorem that the fixed field of inertia is
the maximal unramified extension.

## 4. Dynamic route decision, verification, and status

The lowest-resistance branch was (5): exact cancellation through the two
uniformizer characterizations. After that success, the remaining resistance
was the implication \(I_A\le V\Rightarrow e=1\). A first shortcut through a
“quotient group \(\Gamma/V\)” was rejected because \(V\) is not assumed
normal. The successful branch keeps the quotient as a finite coset set and
propagates the shared Frobenius/inertia data through (7)–(9). The alternative
maximal-unramified-field theorem was not imported.

`verify_run153_c1_local_extension_ef.py` checks the six pinned source hashes
and the exact source anchors; exhaustively exercises the exponent/cardinality
algebra; and tests the coset argument in cyclic and dihedral finite groups,
including nonnormal subgroups. It also contains negative controls for each
essential dependency: \(q>1\), density, inertia containment, and \(ef=index\).
These are finite exact regressions, not Lean compilation or proofs of the
local-field helper theorems. Local `lean`/`lake` were not invoked.

**Status:** the two caller-relevant clauses of `IsLocalGalois.of_finite` are
now source-matched human DERIVED, pending independent audit. The derivation
uses already proved pinned helpers: `frobenius_spec`,
`val_pow_eq_iff_mul_ordRat`, finite residue-field cardinality, the DVR
uniformizer factorization, and the quotient/tensor cardinality calculation.
There is no further unpaid theorem *inside these two clauses*. Those helper
theorems remain explicit dependencies; no terminal dependency is retired.
RUN152's `ordRat_int_of_inertia_fixed` may now cite this derivation for its
finite-extension step, but remains pending its independent audit.

## RESUME HERE

Independently audit equations (1)–(9) against
`LocalExtension.lean:33–49`, especially the nonnormal coset-set surjectivity
at lines 41–45; if accepted, replace RUN152's “first unpaid
`IsLocalGalois.of_finite`” marker by links to this derivation while retaining
all five helper dependencies above. Do not claim Lean replay or RH closure.

