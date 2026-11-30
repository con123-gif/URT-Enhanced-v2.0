# RUN154 — Artin component descent at the original caller

30 November 2026. Mathematics-translator lane. Source-matched human derivation at
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Credit Levent Alpöge,
Luke Sernau, Anthropic collaborators and Claude for the pinned formal proof.

This reconstructs the original caller
`Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:233–251`, lemma
`artin_law_component`. It pays the requested human derivation of the
transported-q integrality and the local \(l\)-annihilator `L`, then records
exactly how the already-proved global Artin-sum lemma is instantiated. It does
**not** reprove `sum_ord_smul_frob_eq_zero`, translate the subsequent finite
prime argument, remove any source theorem, or prove RH.

## 1. Statement and premises retained

Let \(O\) be a commutative `PadicIntegerRing` at the prime \(l\), let \(N,m\ne0\),
let \(q\) be prime, and let \(\psi:(\mathbb Z/N\mathbb Z)^\times\to O^\times\).
Put

\[
 \beta=\operatorname{cyc}^{e}\psi,
 \qquad G=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q(\mu_{Nm}))
       =\texttt{cycloGalGroup}(Nm).
\]

Retain the source hypotheses:

* \(a\) is prime to \(l\) and \(a\equiv1\pmod N\);
* \(B(q)<1\), and \(\phi\) is a Frobenius at \(B\) with residue exponent \(q\);
* \(x\) lies in `component l e ψ ν`. Thus `hx.2` supplies the cocycle law
  \(Y\) for \(\beta^{-1}\) and the stated component vanishing condition \(Z\);
* \(q\equiv1\pmod{Nm}\), and \(m x(g)=0\) for every \(g\);
* \(y\in\overline{\mathbb Q}^{\times}\) is fixed by \(G\);
* at every closure place \(A\) with \(A(l)=A(q)=1\), either
  \(A(y-mr)=1\) for an inertia-fixed \(r\), or \(x\) kills the decomposition
  group at \(A\);
* for every \(u\in(\mathbb Z/Nm\mathbb Z)^\times\), the chosen lift \(s_u\)
  has cyclotomic value \(u\).

The conclusion is an integer family \(k_u\) such that

\[
 \operatorname{ord}_{\mathbb Q,B}(s_u y)=k_u,
 \qquad
 \left(\sum_u k_u\,u^e\psi(u)\right)
       \bigl(2(a^e-1)x(\phi)\bigr)=0. \tag{1}
\]

No normality, completeness, or extra unramifiedness premise is added.

## 2. Integer orders at the transported \(q\)-places

Because \(q\equiv1\pmod{Nm}\),
`decompGroup_le_cycloGalGroup` gives

\[
 D_B\le G. \tag{2}
\]

The fixedness of \(y\) and `ofBase_bijective` give a unique
\(y_K\in K^\times\), \(K=\mathbb Q(\mu_{Nm})=\Omega^G\), whose image is \(y\).
Let \(v\) be the rational place over \(q\) supplied by
`exists_rat_place_of_prime`. For each \(u\), set

\[
 B_u=s_u^{-1}B.
\]

The transported proof `b u` says that \(B_u\) lies above \(v\). Choose a
finite place \(w_u\) of \(K\) below \(B_u\), with proof `hw u`.

Apply `ramification_in_tower` to \(\mathbb Q\subset K\). The same splitting
argument as (2), now at \(B_u\), gives \(D_{B_u}\le G\). The first clause of
that lemma is the normalization identity actually consumed by the source:

\[
 w_u.q=v.q=q,
 \qquad
 \operatorname{ord}_{K,B_u}=\operatorname{ord}_{\mathbb Q,B_u}. \tag{3}
\]

For clarity, its second clause also gives ramification index one, since
\(I_{B_u}\le D_{B_u}\le G\). Thus (3) is not a convention silently imposed on
the two orders; it is the caller-visible consequence of the split/unramified
comparison. RUN153 supplies a source-matched derivation of that `e=1` clause,
still pending its separate audit. The present source line uses the stronger
decomposition containment and therefore obtains (3) directly.

Now use `ordRat_smul`, (3), and `ordRat_ofBase`:

\[
\begin{aligned}
 \operatorname{ord}_{\mathbb Q,B}(s_u y)
 &=\operatorname{ord}_{\mathbb Q,B_u}(y)\\
 &=\operatorname{ord}_{K,B_u}(y_K)\\
 &=-\log\bigl(w_u(y_K)\bigr)\in\mathbb Z.
\end{aligned} \tag{4}
\]

Define \(k_u=-\log(w_u(y_K))\). This is the witness synthesized by the first
field of the `refine` at lines 240–241. If the ramification index were not one,
only \(\operatorname{ord}_{K}=e\operatorname{ord}_{\mathbb Q}\) would be known;
integrality of the left-hand order in (4) would not follow.

The distinguished places are pairwise distinct. Indeed, if \(w_u=w_t\),
`IsPlaceOver.exists_smul` produces an element of \(G\) carrying \(B_t\) to
\(B_u\). Rewriting \(B_r=s_r^{-1}B\), (2) says the resulting difference of
the two lifts lies in \(G=\ker(\operatorname{cyc}_{Nm})\). Hence their
cyclotomic values agree, so `hs` gives \(u=t\). This is the injectivity
argument passed to the global sum lemma at line 249.

## 3. The character and the local \(l\)-annihilator

Put

\[
 d=2(a^e-1)\in O.
\]

To prove the second part of (1), the source uses
`eq_zero_of_forall_hom_eq_zero`. Fix one of its detecting additive maps
\(\lambda\) and define

\[
 \chi_\lambda:G\longrightarrow\mathbb Q/\mathbb Z,
 \qquad \chi_\lambda(g)=\lambda(d\,x(g)). \tag{5}
\]

For \(g,h\in G\), the source lemma `cycPowDirichlet_smul_eq_self` says that
both \(\beta(g)\) and \(\beta(g)^{-1}\) act trivially on every \(m\)-torsion
value of \(x\). The \(\beta^{-1}\)-cocycle law therefore becomes
\(x(gh)=x(g)+x(h)\) on \(G\). Thus (5) is a continuous character. Moreover
\(m\chi_\lambda=0\), by the retained premise \(m x(g)=0\).

Here is the exact local claim `L`. For every closure place \(A\), either

\[
 A(l)=1, \tag{6}
\]

or \(\chi_\lambda\) kills \(D_A\cap G\). Only the second case requires work.
Assume \(A(l)<1\), and take \(g\in D_A\cap G\). The pinned lemma
`exists_inertia_cycPowDirichlet_eq`, using both \((a,l)=1\) and
\(a\equiv1\pmod N\), supplies

\[
 \delta\in I_A,
 \qquad \beta(\delta)=a^e. \tag{7}
\]

The element

\[
 ((\delta^{-1}g)^{-1})(g\delta^{-1}) \tag{8}
\]

belongs to the precise local vanishing set in the definition of `component`:
the congruence on \(a\) puts it over \(\mathbb Q(\mu_N)\), while
\(\delta\in I_A\) and \(g\in D_A\) put it in the local commutator condition.
Consequently \(Z\) makes \(x\) vanish on (8). Sah's lemma for the
\(\beta^{-1}\)-cocycle gives

\[
 \bigl(\beta^{-1}(\delta^{-1})-1\bigr)x(g)
 =\bigl(\beta^{-1}(g)-1\bigr)x(\delta^{-1}). \tag{9}
\]

The left scalar is \(a^e-1\) by (7). The right side is zero because
\(g\in G\), \(m x(\delta^{-1})=0\), and
`cycPowDirichlet_smul_eq_self` applies. Hence

\[
 (a^e-1)x(g)=0,
 \qquad \chi_\lambda(g)=0. \tag{10}
\]

This is the complete mathematical content of lines 244–247. Notice that the
inertia twist is \(\delta^{-1}\), not \(\delta\): that is what changes
\(\beta^{-1}(\delta^{-1})\) back to the paid scalar \(a^e\).

The auxiliary claim `U` now proves that \(\chi_\lambda\) kills inertia at
**every** finite place of \(K\). At a place above \(l\), use (10). Away from
\(l\), an inertia element of \(G\) lies in the `inertiaOff` part of the
component's vanishing set, so \(Z\) gives \(x(g)=0\) directly. This is the
two-branch proof immediately after `L`; neither branch is discarded.

The factor two in \(d\) is not needed for (10), but it is needed at the next
shared dependency. If \(c\in G\) is a complex conjugation, then \(c^2=1\),
and \(\beta^{-1}(c)\) fixes the \(m\)-torsion element \(x(c)\). The cocycle
law yields

\[
 0=x(c^2)=x(c)+x(c)=2x(c). \tag{11}
\]

Thus \(\chi_\lambda(c)=0\). Equation (11) is exactly the hypothesis required
to invoke `char_artinMap_principalIdele_eq_one`; removing the factor two is
not justified by the local calculation (10).

## 4. The already-proved Artin sum at this caller

Instantiate `sum_ord_smul_frob_eq_zero` over \(K\) with

\[
 n=m,\quad \chi=\chi_\lambda,\quad J=(\mathbb Z/Nm\mathbb Z)^\times,
 \quad (w_j,A_j)=(w_u,B_u).
\]

Its hypotheses are supplied as follows.

1. \(m\chi_\lambda=0\) was proved after (5).
2. The principal-idele Artin value is trivial by global reciprocity and (11).
3. The places \(w_u\) are injective; `hw u` places \(B_u\) over \(w_u\);
   the conjugate of \(\phi\) is a Frobenius there; and `U` puts the inertia
   group in \(\ker\chi_\lambda\).
4. At every other finite place, `L` first separates the \(l\)-adic case. If
   \(\chi_\lambda\) already kills the decomposition group, the local Artin
   value is trivial. Otherwise (6) holds. Since the place is not one of the
   \(w_u\), uniqueness of the rational place over \(q\) forces \(A(q)=1\),
   and the retained hypothesis `H` gives exactly one of the two alternatives
   demanded by the global lemma: a local unit \(y-mr\) with inertia-fixed
   \(r\), or a decomposition group killed by \(x\). In the first branch `U`
   kills inertia; in the second (5) kills the local Artin value.

The global lemma now returns

\[
 \sum_u k_u\,\chi_\lambda(s_u^{-1}\phi s_u)=0. \tag{12}
\]

The conjugation formula for the cocycle, followed by
`cycPowDirichlet_smul` and `hs`, is

\[
 x(s_u^{-1}\phi s_u)=u^e\psi(u)\,x(\phi) \tag{13}
\]

with the source's chosen Frobenius convention. Substituting (5) and (13) in
(12) gives

\[
 \lambda\!\left(
  \left(\sum_u k_u u^e\psi(u)\right)d\,x(\phi)
 \right)=0.
\]

This holds for every detecting \(\lambda\), so
`eq_zero_of_forall_hom_eq_zero` proves (1).

## 5. Dynamic route, evidence, and dependency status

The first low-resistance deduction was (4), using the caller's existing
decomposition containment to obtain the order normalization; after that
success, resistance moved to the local \(l\)-branch. A direct attempt to make
\(x\) vanish on all \(l\)-adic decomposition groups was rejected: the
component definition does not say that. The successful branch retains the
original inertia twist (7), the component vanishing of the commutator (8),
and Sah's equality (9). The shared character and inertia-kernel state is then
propagated once through `U` to every global local term instead of rescanning
the component condition place by place.

`verify_run154_c1_artin_component_descent.py` checks seven pinned source
hashes and 31 exact anchors. Its finite exact regressions cover: order
normalization with ramification index one; injectivity of transported places;
the Sah implication (9)–(10); the independent factor-two requirement (11);
and the distributive simplification from (12) to (1). Negative controls drop
ramification index one, decomposition containment, the Sah/stabilizer
premise, the factor two, and the correct conjugation weight. These are finite
regressions, not Lean compilation or independent proofs of class field
theory. The verifier was run with Python 3; local `lean`/`lake` were not run.

**Status:** `artin_law_component` is source-matched human DERIVED, pending
independent audit. Its global dependencies remain the pinned theorems
`char_artinMap_principalIdele_eq_one` and `sum_ord_smul_frob_eq_zero`; its
local dependencies remain `ramification_in_tower`, `ordRat_smul`,
`ordRat_ofBase`, `exists_inertia_cycPowDirichlet_eq`, Sah's lemma, and the
exact `component` vanishing set. No terminal dependency is retired, no source
line is deleted, and no new root-level assumption is introduced.

## RESUME HERE

Independently audit equations (2)–(13) against
`ComponentBound.lean:233–251`, especially the inverse inertia twist in (9),
the factor-two complex-conjugation step (11), and the two alternatives of `H`
in the last local-place argument. If accepted, the editor may cite this note
at the original `artin_law_component` caller while retaining every global
Artin-reciprocity dependency above. Do not claim Lean replay or RH closure.
