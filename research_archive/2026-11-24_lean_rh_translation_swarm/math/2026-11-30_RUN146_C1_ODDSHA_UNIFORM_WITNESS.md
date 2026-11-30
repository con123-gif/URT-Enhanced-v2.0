# RUN146 — exact uniform odd-Sha witness and first quantitative supplier

**Status:** SOURCE-MATCHED human derivation and finite valuation audit; no Lean replay.  
**Compact source pin:** `72fead102f663d5c7a407964a13dc0cf9d977207`.  
**Primary source:** `Lib/Cyclotomic/OddSha/OddShaBound.lean` 63–134, blob `71e1148ba135da7530abe211af57ba8a0d63f195`.  
**First quantitative supplier:** `Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean` 28–35 and 68–117, blob `8745d5ed91856758a39027c95fbc0b97087005be`.  
**Downstream caller:** `New/Selmer/RibetElement.lean` 204–210, compact-pin blob `188eeb68d437bfa58bcc30042d4eee66c2111e18`.  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the formal source; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this reconstruction.

## Result

RUN145 used `exists_length_shaOdd_le` as a black box. Its proof actually constructs one explicit witness before the prime, coefficient ring, twist and level are introduced. Fix `N,t,E` with all the hypotheses of that theorem, and for every positive integer `e` choose the source witness

\[
 X_e\ne0,\qquad X_e\le 2^{(N+e+3)^6},\qquad
 \operatorname{IsStickelbergerBound}(N,e,X_e).
 \tag{1}
\]

Put

\[
 y=N+t+3,\qquad Y_e=4\varphi(N)(4X_e^2)=16\varphi(N)X_e^2,
\]

and define the single integer

\[
 \boxed{W=\left(\prod_{0<e<t}Y_e\right)^{y^{20}}h_E},
 \tag{2}
\]

where `h_E = classNumber E`; an empty product is `1`. Lean's right-associative powers parse the source expression `prod Y ^ y ^ 20` as `prod Y ^ (y ^ 20)`.

Then the source proves

\[
 W\ne0,\qquad W\le 2^{4y^{27}}h_E,
 \tag{3}
\]

and, with no dependence of `W` on the following variables,

\[
 \forall\ell\,[\operatorname{ThePrime}\ell]\ \forall O\,[\operatorname{CommRing}O]
 [\operatorname{PadicIntegerRing}(O,\ell)],
\]
\[
 \operatorname{HasEnoughRootsOfUnity}\bigl(O,\exp((\mathbb Z/N\mathbb Z)^\times)\bigr)
 \Longrightarrow
 \forall e<t\ \forall n,\quad
 \operatorname{length}_O\operatorname{shaOdd}(\ell,E,O,e,n)
 \le \operatorname{addVal}_O(W).
 \tag{4}
\]

This is the exact `X_D` used at `RibetElement.lean` 204–210. Thus RUN145's cost is precisely `A = addVal O' W`, paid for each of the `t` Tate blocks; no new witness is selected inside that loop.

## 1. Nonzero and size calculations

The class number is nonzero. For `0<e<t`, (1), positivity of `\varphi(N)` and `N>0` make every `Y_e` nonzero, hence (2) is nonzero.

For the size bound, `e<t` implies `N+e+3\le y`, so `X_e\le2^{y^6}`. The elementary estimates used in source lines 77–79 give

\[
 Y_e\le2^{4y^6}.
\]

There are `card(Ioo 0 t)=t-1\le y` factors. Therefore

\[
 \prod_{0<e<t}Y_e\le2^{4y^7},\qquad
 \left(\prod_{0<e<t}Y_e\right)^{y^{20}}
 \le2^{4y^{27}},
\]

which is (3) after multiplication by `h_E`. The exponent `27` is exactly `1+6+20`; it is not an extra analytic loss.

## 2. Why the same witness handles `e=0`

At source lines 80–85 the proof separates `e=0`. A detecting-points theorem for homomorphisms, together with the ideal-class relation denoted `d`, gives

\[
 \operatorname{length}_O\operatorname{shaOdd}(\ell,E,O,0,n)
 \le \operatorname{addVal}_O(h_E).
 \tag{5}
\]

Since `h_E` divides `W`, monotonicity of additive valuation under divisibility turns (5) into (4). No `X_0` is required, which is why the product in (2) is over `0<e<t`.

## 3. Positive twists: shared annihilator, adaptive detectors

Fix `0<e<t`. The proof first constructs the character components `z_\psi` of a Sha cocycle. Source lines 93–120 show the exact cancellation statement

\[
 \bigl(\forall\psi\text{ of the required parity},\ z_\psi=0\bigr)
 \Longrightarrow 4\varphi(N)\,x=0.
 \tag{6}
\]

The Kolyvagin–Stickelberger theorem in `ComponentBound.lean` 362–378 gives

\[
 4X_e^2 z_\psi=0.
 \tag{7}
\]

Multiplying (6) and (7) explains the exact factor `Y_e=4\varphi(N)(4X_e^2)`. The proof then chooses detectors adaptively rather than paying both constructions:

* If `\ell\le y^2`, `exists_detecting_points_cocycles` supplies at most `y^{20}` global detecting points.
* If that cardinality argument cannot close the assumed counterexample, its contrapositive forces `\ell>y^2`. Since `N+e+3\le y<\ell`, `exists_detecting_points_component` supplies the large-prime component detectors; the factorization bound coming from (1) again puts their combined cardinality within `y^{20}`.

In either branch `length_le_of_detecting_points` yields, for some `c\le y^{20}`,

\[
 \operatorname{length}_O\operatorname{shaOdd}(\ell,E,O,e,n)
 \le \operatorname{addVal}_O(Y_e^c).
 \tag{8}
\]

Because `Y_e` is a factor of the product in (2) and `c\le y^{20}`,

\[
 Y_e^c\mid
 \left(\prod_{0<j<t}Y_j\right)^{y^{20}}h_E=W.
 \tag{9}
\]

Equations (8)–(9) give (4). This is the precise context-sensitive merge: both prime regimes terminate at the same divisibility state (9), so the caller sees one `W` and no branch-specific cost.

## 4. First unreconstructed quantitative primitive

The uniform product argument above is now explicit. The first deep quantitative supplier not independently reconstructed in the live human proof is `exists_isStickelbergerBound N e` for every `e\ne0`. It is stronger than the abbreviated phrase “Stickelberger annihilator.” Its exact output is (1), where `IsStickelbergerBound N e X` means both:

1. for every prime `l`, there is `c ≡ 1 (mod N)`, coprime to `l`, such that
   \[
   (c^e-1)(c^{e+1}-1)\mid X;
   \]
2. for every such `c`, every characteristic-zero domain `O`, and every Dirichlet character `ψ : (\mathbb Z/N\mathbb Z)^\times\to O` satisfying `ψ(-1)=-(-1)^e`, there is `w\in O` such that for every `m\ge1` coprime to `c`,
   \[
   m\mid (c^{e+1}-1)X
   -2w\sum_{0\le a<Nm}\left\lfloor\frac{ca}{Nm}\right\rfloor a^e\psi(a).
   \tag{10}
   \]

The formal source proves this via a Bernoulli polynomial lift, the determinant of a character-separating matrix, Voronoi congruence, and the explicit determinant estimate at `StickelbergerInteger.lean` 72–117. For the independent human proof draft, (1) and (10), with the bound `2^{(N+e+3)^6}`, must either be reconstructed or cited as a named classical input with its hypotheses. Merely retaining (7) loses the congruence data used to prove it.

This is missing independent mathematical reconstruction, not pending caller audit. Conversely, the witness assembly (2), the zero-twist branch, the small/large-prime merge, and the downstream multiplicity `t·addVal(W)` are source-matched and finite-audited here. No theorem is retired from the formal dependency graph.

## Editor-ready delta

Choose for every `0<e<t` the bounded Stickelberger integer `X_e` and put `Y_e=16φ(N)X_e²`, `y=N+t+3`, and `W=(∏_{0<e<t}Y_e)^{y²⁰}h_E`. Then `W≠0` and `W≤2^{4y²⁷}h_E`. For `e=0`, class-group detection gives `length shaOdd≤v(h_E)≤v(W)`. For `e>0`, character cancellation contributes `4φ(N)`, Stickelberger annihilation contributes `4X_e²`, and either the small-prime global detectors or the large-prime component detectors use at most `y²⁰` evaluations. Hence `length shaOdd≤v(Y_e^c)≤v(W)` for every prime, coefficient DVR and level. The caller therefore uses this single `W` for all `e<t` but pays its valuation `t` times. The first unreconstructed quantitative input is the full bounded Stickelberger-integer theorem (including (10)), not the product uniformization.

## Verification

Run:

```bash
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run146_c1_oddsha_uniform_witness.py \
  --compact-src /path/to/grh-compact/src
```

The script checks four exact source blobs and source anchors, then exhaustively checks the valuation form of (5), (8), and (9), the necessity of including every positive twist, the necessity of exponent `y^20`, and the exponent arithmetic behind (3). It does not invoke Lean, independently prove the Stickelberger theorem, or prove RH.

## Failed routes

* Repeating RUN145's block aggregation was rejected: it does not expose the construction of `W`.
* Using one separately chosen witness per `(ℓ,O,e,n)` was rejected: it destroys the quantifier order required by the caller.
* Replacing `y^20` by a smaller unproved exponent was rejected: a detector set of cardinality exactly `y^20` makes the divisibility in (9) fail.
* Calling only `4X_e²` the input was rejected: the source also needs the `4φ(N)` character-recombination factor and the full Voronoi congruence property (10).

## RESUME HERE

Reconstruct or explicitly cite `exists_isStickelbergerBound` with both clauses (1) and (10), starting from the Bernoulli-lift determinant in `StickelbergerInteger.lean` 72–94; do not revisit the uniform product, block aggregation, or Galois graph.
