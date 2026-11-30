# RUN156 — Floor-difference conductor descent at both C1 callers

30 November 2026. Mathematics-translator lane. Source-matched human derivation
at lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the
pinned formal proof.

This reconstructs Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:334–360,
sum_floorDiff_dvd. It is consumed twice: by nsmul_component_eq_zero at
line 376 and by exists_detecting_points_component at line 450. RUN147
already reconstructed the bounded Stickelberger input, and RUN150 identified
this divisibility result as the unpaid coefficient passed to the Artin law;
the present result pays the intervening conductor descent rather than
repeating either argument. It does **not** compile Lean, retire the original
theorem, or prove RH.

## 1. Exact statement and premises

Let \(l\) be prime, \(O\) a commutative PadicIntegerRing at \(l\), \(N\ne0\),
\(\psi\) a Dirichlet character modulo \(N\), and \(e>0\). Retain

\[
 h:\operatorname{IsStickelbergerBound}(N,e,X),\qquad
 (\operatorname{cyc}_l^e\psi)(c_\infty)=-1.                 \tag{1}
\]

For \(a\equiv1\pmod N\), \((a,l)=1\), and \(n\ge0\), put

\[
 M_n=Nl^n,\qquad Q_n=O/(l^n),
\]

and define

\[
 S_n=\sum_{u\in(\mathbf Z/M_n\mathbf Z)^\times}
 m_a(u/M_n)\,u^e\psi(u),                                  \tag{2}
\]

where

\[
 m_a(x)=\lfloor a\langle x\rangle\rfloor
        -\lfloor a\langle-x\rangle\rfloor
        =\operatorname{floorDiff}(a,x).
\]

The conclusion is the divisibility in the quotient ring

\[
 \boxed{S_n\mid(a^{e+1}-1)X\quad\text{in }Q_n.}             \tag{3}
\]

No cancellation in \(Q_n\), no assumption that \(O/l^n\) is a domain, and
no premise that \(l\nmid N\) is used.

## 2. The same Stickelberger witness at two adjacent conductors

Write

\[
 B=(a^{e+1}-1)X,\qquad
 T_j=\sum_{0\le t<M_j}\left\lfloor\frac{at}{M_j}\right\rfloor
                 t^e\psi(t).                               \tag{4}
\]

The second clause of IsStickelbergerBound supplies **one element** \(w\in O\)
such that, for every \(m>0\) coprime to \(a\),

\[
 m\mid B-2w\sum_{0\le t<Nm}
          \left\lfloor\frac{at}{Nm}\right\rfloor t^e\psi(t).
                                                                    \tag{5}
\]

Because \((a,l)=1\), apply (5) with \(m=l^n\) and, when \(n>0\), with
\(m=l^{n-1}\). Thus

\[
 B\equiv2wT_n\pmod {l^n},\qquad
 B\equiv2wT_{n-1}\pmod {l^{n-1}}.                         \tag{6}
\]

The quantifier order in (5) is essential: the same \(w\), chosen before
\(m\), occurs in both congruences.

## 3. Exact primary-conductor difference

Put

\[
 q=l^e\psi(l).                                              \tag{7}
\]

Separate the residues \(0\le t<M_n\) into units modulo \(M_n\) and
nonunits. A residue nonunit modulo \(N\) contributes zero because a
Dirichlet character is zero there. Every remaining nonunit is uniquely
\(t=ls\), \(0\le s<M_{n-1}\), and multiplicativity gives

\[
 \left\lfloor\frac{a(ls)}{Nl^n}\right\rfloor(ls)^e\psi(ls)
 =q\left\lfloor\frac{as}{Nl^{n-1}}\right\rfloor s^e\psi(s).
\]

Consequently, with \(U_n\) denoting (4) restricted to units,

\[
 \boxed{T_n=U_n+qT_{n-1}.}                                 \tag{8}
\]

This remains valid when \(l\mid N\): then \(\psi(l)=0\), so the entire
\(l\)-divisible part already vanishes.

Multiplying the second congruence in (6) by \(q\) promotes it from modulus
\(l^{n-1}\) to modulus \(l^n\), because \(e\ge1\). Subtract it from the first
and use (8):

\[
 (1-q)B=2wU_n\qquad\text{in }Q_n.                           \tag{9}
\]

## 4. Oddness turns the unit sum into floorDiff

The complex-conjugation premise in (1) is exactly

\[
 (-1)^e\psi(-1)=-1.                                       \tag{10}
\]

Hence the weight \(\theta(u)=u^e\psi(u)\) is odd. Reindexing the unit sum by
\(u\mapsto-u\) gives

\[
\begin{aligned}
 S_n
 &=\sum_u\left(
    \left\lfloor\frac{au}{M_n}\right\rfloor
   -\left\lfloor\frac{a(-u)}{M_n}\right\rfloor\right)\theta(u)\\
 &=2\sum_u\left\lfloor\frac{au}{M_n}\right\rfloor\theta(u)
 =2U_n                                                     \tag{11}
\end{aligned}
\]

in \(Q_n\). Here the representatives \(M_n-u\) and \(-u\) give the same
power modulo \(l^n\), since \(l^n\mid M_n\). Substituting (11) in (9),

\[
 (1-q)B=wS_n.                                              \tag{12}
\]

## 5. Nilpotence replaces illegal cancellation

In \(Q_n\), \(q^n=0\): the factor \(l^{en}\) is divisible by \(l^n\).
Therefore

\[
 G=1+q+\cdots+q^{n-1},\qquad G(1-q)=1-q^n=1.              \tag{13}
\]

Multiplying (12) by \(G\) gives the explicit divisibility witness

\[
 B=(Gw)S_n,                                                \tag{14}
\]

which proves (3). This is what the source encodes through
one_sub_dvd_one_sub_pow and the nilpotence of \(l\) in QuotSpan.

If \(n=0\), \(Q_0=O/(1)\) is the zero ring and (3) is immediate. If \(N=1\)
or \(l=2\), the same decomposition and geometric inverse work unchanged.

## 6. Adaptive route, rejected shortcuts, and status

The initial live state was RUN147's congruence (5). Using only its
\(m=l^n\) instance leaves the \(l\)-divisible residues inside \(T_n\), so
that route was obstructed. Recomputing resistance selected the adjacent
conductor \(l^{n-1}\); the shared witness \(w\) makes their difference (8)
exact. The remaining two local deductions are (11) and the nilpotent inverse
(13), after which both downstream callers receive the same context-bound
state.

Rejected shortcuts:

* choosing separate witnesses \(w_n,w_{n-1}\) destroys (9);
* dropping oddness destroys the factor-two identity (11);
* taking \(e=0\) can make \(1-q\) noninvertible;
* dividing by \(1-q\) without (13) would be invalid in the quotient;
* dropping \((a,l)=1\) prevents the lower-conductor use of (5).

The companion verifier hashes four pinned source files and checks 17 exact
anchors. It executes exact integer/congruence regressions for (8), (11),
(12)–(14), including principal odd weights, odd Dirichlet characters with
even \(e\), \(l\mid N\), \(N=1\), \(l=2\), and negative controls for parity,
\(e=0\), and loss of the shared witness. These are transcription and finite
algebra checks, not a Lean replay or an independent proof of the bounded
Stickelberger theorem.

This completes a source-matched human reconstruction of
sum_floorDiff_dvd, conditional only on the already retained
IsStickelbergerBound supplier and standard Dirichlet-character algebra.
Independent audit and native caller replay remain pending, so the original
mathematics is not retired. No claim is made that this adaptive walk proves
general theorem discovery in \(O(N)\).

### Source SHA256 receipts

* ComponentBound.lean —
  34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d
* StickelbergerInteger.lean —
  e1413c22afaa68717a901a61d5e42045d2b149c75d97a61c904038b27a3cb3a4
* GaussSums.lean —
  f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270
* Components.lean —
  fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4

## RESUME HERE

Independently audit equations (8), (11), and the explicit witness (14)
against ComponentBound.lean:337–360, especially the same-\(w\) quantifier in
IsStickelbergerBound, the promotion of the \(l^{n-1}\) congruence by
\(q=l^e\psi(l)\), and the representative change in (11). Then check both
actual callers at lines 376 and 450; retain the original bounded
Stickelberger theorem and all oddness, positivity, congruence, and
prime-to-\(l\) guards.
