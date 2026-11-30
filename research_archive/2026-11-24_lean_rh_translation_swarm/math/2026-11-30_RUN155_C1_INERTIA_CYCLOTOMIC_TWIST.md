# RUN155 — The exact inertia element for the cyclotomic–Dirichlet twist

30 November 2026. Mathematics-translator lane. Source-matched human derivation at
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Credit Levent Alpöge,
Luke Sernau, Anthropic collaborators and Claude for the pinned formal proof.

This reconstructs `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:44–48` and
the actual caller `:220–226`, `exists_inertia_cycPowDirichlet_eq`. It is the
precise predecessor used by `artin_law_component` at line 252. It does **not**
replace the local cyclotomic ramification theorem, compile Lean, remove any
source theorem, or prove RH.

## 1. Exact statement and retained premises

Let (l) be prime, (O) a commutative `PadicIntegerRing` at (l),
(N\ne0), and

\[
 \psi:(\mathbb Z/N\mathbb Z)^\times\longrightarrow O^\times,
 \qquad \beta=\operatorname{cyc}_l^e\,(\psi\circ\operatorname{cyc}_N).
\]

Let (B) be a place of the algebraic closure with (B(l)<1). For natural
numbers (a,e), retain exactly

\[
 (a,l)=1,\qquad a\equiv1\pmod N. \tag{1}
\]

Then the source proves

\[
 \exists i\in I_B,\qquad \beta(i)=a^e. \tag{2}
\]

There is no premise that (a) is prime to (N), no positivity premise on
(e), and no oddness premise on (l). The congruence in (1) itself makes the
class of (a) modulo (N) equal to the unit (1).

## 2. Realizing (a) on local inertia

The helper at lines 44–48 first proves

\[
 B(l)<1, (a,l)=1
 \quad\Longrightarrow\quad
 \exists i\in I_B, \chi_l(i)=a. \tag{3}
\]

Here are all of its mathematical dependencies.

1. `exists_comap_intQpBar_eq` chooses an embedding
   (j:\overline{\mathbb Q}\hookrightarrow\overline{\mathbb Q_l}) for which
   (j^{-1}(\mathcal O_{\overline{\mathbb Q_l}})=B). The hypothesis
   (B(l)<1) is exactly what selects an (l)-adic embedding.
2. `exists_galois_restrict` supplies a continuous equivariant restriction
   homomorphism
   (f:G_{\mathbb Q_l}\to G_{\mathbb Q}), with
   (j(f(\gamma)x)=\gamma j(x)).
3. `exists_inertia_cyclotomicGp_eq` says that the cyclotomic (l)-power
   tower over (mathbb Q_l) is totally ramified in the needed form: for every
   ((a,l)=1), some (gamma\in I_l) has (chi_l(\gamma)=a).
4. Equivariance maps (gamma) into (I_B), and
   `cycChar_eq_of_equivariant` transports its cyclotomic value unchanged.

Thus (i=f(\gamma)) proves (3). Step 3 is substantive local mathematics. The
pinned proof obtains it from the primitive (l^{k+1})-root orbits and a
closedness/compactness argument; this checkpoint retains it rather than
quietly treating local surjectivity as elementary.

## 3. From the (l)-adic value to fixed (N)-th roots

Write the canonical factorization used by the source as

\[
 m=N.\mathrm{ordProj}(l),\qquad c=N.\mathrm{ordCompl}(l),
 \qquad mc=N. \tag{4}
\]

Here (m) is the (l)-primary part of (N), while (c) is prime to (l).
Since (B) is (l)-adic, `valuation_eq_one` gives

\[
 B(c)=1. \tag{5}
\]

Because (m\mid N), (1) gives (a\equiv1\pmod m). Combining this with
(chi_l(i)=a), `cycCharMod_prime_pow_eq` gives

\[
 \chi_m(i)=1,
 \quad\text{or equivalently}\quad i\in\operatorname{cycloGalGroup}(m). \tag{6}
\]

The important point is that (6) controls only the (l)-primary roots. It
does not by itself say that (i) fixes all (N)-th roots.

The source pays the complementary factor with
`mem_cycloGalGroup_of_inertia` (lines 39–42). If (z\in\mu_N), then (c z)
is an (m)-th root by (4), so (6) fixes (c z). Consequently the quotient
between (i(z)) and (z) is (c)-torsion. Since (i\in I_B) and (c) is a
unit at (B) by (5), `inertia_fixes_root_of_unit` fixes this residual
prime-to-(l) root. Therefore (i(z)=z) for every (z\in\mu_N), i.e.

\[
 i\in\operatorname{cycloGalGroup}(N),\qquad \chi_N(i)=1. \tag{7}
\]

This is the exact role of the `ordProj`/`ordCompl` split. A direct inference
from (chi_l(i)=a\equiv1\pmod N) to (7) would suppress the prime-to-(l)
inertia argument and is not accepted.

## 4. Exact value of the twist

By definition,

\[
 \beta(i)=\chi_l(i)^e\,\psi(\chi_N(i)). \tag{8}
\]

Substitute (3) and (7). A character sends the identity to the identity, so

\[
 \beta(i)=a^e\psi(1)=a^e. \tag{9}
\]

This proves (2) with the same (i); no cancellation, norm bound, or field
property of the coefficient ring is used. In particular:

* if (e=0), (9) reads (1\cdot1=1=a^0);
* if (N=1), both factors in (4) are (1), and the Dirichlet character is
  already evaluated at the unique identity class;
* if (l=2), the local theorem merely requires (a) odd, and the same
  primary/complementary split applies.

At the downstream caller, (9) is inserted into Sah's equality with
(\delta=i). The caller actually uses (\delta^{-1}), so that
(\beta^{-1}(\delta^{-1})=\beta(\delta)=a^e). This produces precisely the
annihilator ((a^e-1)x(g)=0); changing the inverse convention changes the
scalar and is not harmless.

## 5. Failed routes, evidence, and dependency status

The adaptive search first closed the local realization state (3), after
which the lowest-resistance live obligation became the passage from (m) to
(N). Two tempting shortcuts were rejected:

* Dropping (a\equiv1\pmod N) loses (6): an inertia element with the desired
  (l)-adic value need not fix the (l)-primary roots.
* Dropping (B(c)=1) loses the last step in (7): fixing (mu_m) does not
  force fixedness of the complementary roots.

The companion verifier hashes the six pinned source files and checks their
exact theorem anchors. It then performs finite exact regressions for the
primary/complementary factorization, the congruence passage, the two-factor
root action, equivariant transport, and equation (9), including explicit
counterexamples when either guard is removed. These tests are reproducible
checks of the transcription and algebra; they are not a Lean replay or a
finite proof of total ramification.

This result is root-reachable at
`ComponentBound.lean:252` through `artin_law_component`, but it remains
pending independent human audit and caller integration. The original
mathematics is not retired. No claim is made that adaptive traversal proves
general theorem discovery in (O(N)); only this finite dependency walk was
linear in the inspected source anchors.

### Source receipts

* `ComponentBound.lean` —
  `34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d`
* `CyclotomicRamification.lean` —
  `e3b8ce086302a2816a7ef697a94e9ec40c20e74e1ddc64ab0308df140ebbb1d4`
* `CyclotomicCharacter.lean` —
  `0a4c46b37868d88898c88e00beeec6fbe57958009ab7c77c1d26650270141193`
* `ProfiniteGalois.lean` —
  `310121091d9142271a41b71905dfe43e93cb9c303441b6101dd5fe5c6f543512`
* `DecompositionLocal.lean` —
  `338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801`
* `TameInertia.lean` —
  `b8e49136c2210240fb9ddf3096cec0678fd69c4576f5469deb854e5bd5e37f96`

## RESUME HERE

Independently audit `ComponentBound.lean:44–48` and `:220–226`, especially
the transport of local inertia through the chosen (l)-adic embedding, the
prime-to-(l) unit guard in `mem_cycloGalGroup_of_inertia`, and the exact
identity (eta(i)=a^e); retain `exists_inertia_cyclotomicGp_eq` as a paid
local theorem rather than an implicit assumption.
