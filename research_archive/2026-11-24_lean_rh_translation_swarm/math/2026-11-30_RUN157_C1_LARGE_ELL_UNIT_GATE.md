# RUN157 — the exact large-\(\ell\) unit gate in the C1 detector

30 November 2026. Mathematics-translator lane. Source-matched human
derivation at `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`;
Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the
pinned formal proof.

The target is the arithmetic gate in
`Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:387--402`, inside
`exists_detecting_points_component`.  RUN150 deliberately kept this detector
separate from the annihilator; RUN156 paid the later floor-difference
conductor descent.  The finite-prime lane has reconstructed the detector's
selection/descent and final receiver.  After merging those context-bound
states, the first short source assertion still lacking a detailed MATH-lane
derivation is the single large-prime calculation which makes

\[
  2\varphi(N\ell)(a^e-1)(a^{e+1}-1)                         \tag{1}
\]

a unit at \(\ell\).  This note pays exactly that assertion.  It does not
repeat floorDiff, the Kolyvagin derivative family, reciprocity, or the final
descent, and it does not prove the whole detector or RH.

## 1. Exact hypotheses and choices

Retain all source hypotheses:

* \(N\ne0\), \(e\ne0\), and \(\ell\) is prime;
* \(O\) is a `PadicIntegerRing O l`;
* \(N+e+3<\ell\);
* \(b\in(\mathbf Z/\ell\mathbf Z)^\times\) is a primitive root of order
  \(\ell-1\);
* \(a\) is the Chinese-remainder solution
  \[
       a\equiv1\pmod N,\qquad a\equiv b\pmod\ell.           \tag{2}
  \]

The source chooses these objects once, before its auxiliary primes, support
sets, and two coefficient exponents.  In particular, \(a\) is not reselected
inside the detector induction.

## 2. The unit calculation

Since \(N\ge1\) and \(N+e+3<\ell\), we have \(N<\ell\).  Primality of
\(\ell\) therefore gives

\[
  (N,\ell)=1.                                               \tag{3}
\]

The CRT solution (2) is nonzero modulo \(\ell\), so \((a,\ell)=1\); it is
also prime to \(N\), because it is \(1\) modulo \(N\).

The same strict inequality, together with \(e\ge1\), gives

\[
  0<e<e+1<\ell-1.                                          \tag{4}
\]

Because the residue of \(a\) is the primitive root \(b\), whose order is
exactly \(\ell-1\), (4) implies

\[
  a^e\not\equiv1\pmod\ell,qquad
  a^{e+1}\not\equiv1\pmod\ell.                             \tag{5}
\]

Thus both last factors of (1) are \(\ell\)-adic units.

For the totient factor, (3), multiplicativity, and primality give

\[
  \varphi(N\ell)=\varphi(N)\varphi(\ell)
                 =\varphi(N)(\ell-1).                      \tag{6}
\]

Now \(1\le\varphi(N)\le N<\ell\), so \(\ell\nmid\varphi(N)\), and also
\(\ell\nmid\ell-1\).  Hence \(\varphi(N\ell)\) is an \(\ell\)-adic unit.
Finally \(N+e+3<\ell\), with \(N,e\ge1\), forces \(\ell>2\), so \(2\) is
a unit as well.  Every factor of (1) is therefore nonzero modulo \(\ell\).
The corresponding integer is a unit in \(\mathbf Z_\ell\), and its image
under the structural map to the original `PadicIntegerRing O l` remains a
unit.  This is exactly the `IsUnit.of_map PadicInt.toZMod ...` proof at
lines 399--402.

## 3. Exact consumers and the three different moduli

This gate must not collapse three context-bound states:

1. `reciprocity_mod_ell` (lines 279--317) requires only
   \(\varphi(N\ell)\in O^\times\), and its internal
   `artin_law_component` call uses **\(m=\ell\)**.  The factor
   \(2(a^e-1)\) makes the selected Frobenius value nonzero.
2. The annihilator reconstructed in RUN150 calls `artin_law_component` with
   **\(m=\ell^\nu\)**, where \(\nu\) is the arbitrary coefficient exponent
   of the original component.  It does not use the large-\(\ell\) detector
   hypothesis and cannot be substituted for the reciprocity call.
3. In the detector, the auxiliary derivative modulus is
   **\(\ell^d\)** with \(d=v_\ell(X)+1\), while the original component still
   has exponent \(\nu\).  The unit \(a^{e+1}-1\) normalizes the derivative
   character and later turns \((a^{e+1}-1)S_d=0\) into \(S_d=0\).  Only then
   does RUN156's same-\(a\), same-\(d\) floorDiff divisibility feed the final
   contradiction.

Thus the large-\(\ell\) gate is a shared live dependency of the original
detector interfaces, but it is not a license to identify \(\ell\),
\(\ell^\nu\), and \(\ell^d\), or to derive detection from annihilation.
The downstream `OddShaBound.lean:127--134` keeps the same character, detector
count \(v_\ell(X)+1\), and translated evaluation points.

## 4. Adaptive route and rejected shortcuts

The initial local branches were: repeat the now-pending formal audit of
RUN156, restate the already reconstructed detector induction, or reopen the
full derivative family.  The first two merge with existing live states and
would duplicate work; the third retains far more resistance.  Recomputing
after those merges selected the unit assertion (1), which is both original
and shared by the exact surviving callers.

The proof backtracks from four invalid weakenings:

* if \(e=0\), then \(a^e-1=0\);
* if the upper bound \(e+1<\ell-1\) is dropped, Fermat gives
  \(a^{\ell-1}-1=0\) modulo \(\ell\);
* if the residue of \(a\) is not primitive, a smaller positive exponent can
  already make \(a^e-1=0\);
* if \(\ell\mid N\), the totient product can itself be divisible by \(\ell\).

So neither positivity, primitiveness, nor the strict large-\(\ell\) condition
is cosmetic.  No division occurs in `O/l^d`; inversion is performed in
\(O\) before passing to the quotient.

## 5. Reproducible evidence and limitations

`verify_run157_c1_large_ell_unit_gate.py` hashes the exact pinned
`ComponentBound.lean` and `OddShaBound.lean`, checks 19 source anchors, and
exhaustively enumerates all \((N,e,\ell)\) satisfying the gate for primes
\(\ell\le127\).  For each triple it constructs a primitive root and the
actual CRT residue, verifies (2)--(6), and checks that all four factors and
their product are nonzero modulo \(\ell\).  It also executes the four
negative controls above and separate modulus-identity guards.

These are source/transcription and finite arithmetic checks, not a Lean
replay, a proof of the Kolyvagin derivative construction, or a source
reduction.  The original theorem remains live; independent audit and native
caller replay are pending.  This local adaptive traversal establishes no
general \(O(N)\) theorem-discovery claim.

### Source SHA256 receipts

* `ComponentBound.lean` —
  `34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d`
* `OddShaBound.lean` —
  `ae4040bbc1a816ccf4834bf4d27392fc930673bf139ecab748f6ec81dd2fdbf5`

## RESUME HERE

Independently audit the inequalities (3)--(6) and the map-of-unit step against
`ComponentBound.lean:389--402`, then check that the detector alone consumes
the strict hypothesis `N + e + 3 < l`.  At the two Artin contexts retain
`m=l` inside `reciprocity_mod_ell` and `m=l^nu` inside the annihilator; do not
merge them.  Leave the derivative-family audit and RUN156 floorDiff audit to
their assigned lanes.
