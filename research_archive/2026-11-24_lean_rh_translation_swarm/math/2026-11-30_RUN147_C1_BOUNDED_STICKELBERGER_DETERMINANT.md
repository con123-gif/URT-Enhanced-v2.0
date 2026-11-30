# RUN147 — bounded Stickelberger determinant and full Voronoi clause

**Status:** SOURCE-MATCHED human reconstruction; exact finite arithmetic regression executed; no Lean replay.  
**Compact source pin:** `72fead102f663d5c7a407964a13dc0cf9d977207`.  
**Source:** `Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean` 19–117, blob `8745d5ed91856758a39027c95fbc0b97087005be`; `Lib/General/NumberTheory/ZeroSymmetry.lean`, blob `d4e2973ef7840d3bad35c09f1f97bc9b01e9653a`.  
**Consumer:** `Lib/Cyclotomic/OddSha/OddShaBound.lean` 63–79, blob `71e1148ba135da7530abe211af57ba8a0d63f195`; RUN146.  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the formal source; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this reconstruction.

## Result and exact quantifiers

Fix natural numbers `N,e`, with `[NeZero N]` and `e ≠ 0`. The source theorem constructs a natural number

\[
 0<X\le 2^{(N+e+3)^6}
 \tag{1}
\]

with `IsStickelbergerBound N e X`. This means the conjunction of the following two statements.

1. For every natural prime `ℓ`, there is `c` such that
   \[
   c\equiv1\pmod N,\qquad (\ell,c)=1,\qquad
   (c^e-1)(c^{e+1}-1)\mid X.
   \tag{2}
   \]
2. For every `c≡1 (mod N)`, every commutative characteristic-zero domain `O`, and every Dirichlet character `χ` modulo `N` with values in `O` and
   \[
   \chi(-1)=-(-1)^e,
   \tag{3}
   \]
   there is `w∈O` such that, for every nonzero natural `m` coprime to `c`,
   \[
   m\mid(c^{e+1}-1)X-
   2w\sum_{0\le a<Nm}\left\lfloor\frac{ca}{Nm}\right\rfloor a^e\chi(a).
   \tag{4}
   \]

All casts in (4) are the natural maps to `O`. The witness `X` is chosen before `ℓ,c,O,χ,m`; only `w` may depend on `c,O,χ`.

## 1. Integral Bernoulli lift

Let `n=e+2` and

\[
 A=(e+3)!N^{e+2}.
\]

The recursive Bernoulli denominator lemma `smul_bernoulli_mem_lifts` produces an integral polynomial `p∈ℤ[T]` whose rational image is

\[
 p(T)=A B_{e+2}(T/N).
 \tag{5}
\]

The factor `(e+3)!` clears every Bernoulli denominator appearing in the recurrence, while `N^{e+2}` clears the substitution `T/N`. Put

\[
 D=(e+3)!(e+2)N,\qquad b(t)=p'(t),\qquad
 M=D N^e(e+1)!.
\]

Differentiating (5), and using `B'_{r} = rB_{r-1}`, gives

\[
 b(t)=D N^e B_{e+1}(t/N).
 \tag{6}
\]

The Bernoulli translation identity `B_r(x+1)-B_r(x)=r x^{r-1}` gives the integral finite-difference identity

\[
 p(t+N)-p(t)=D t^{e+1}.
 \tag{7}
\]

These are source lines 72–80; the verifier checks (5)–(7) with exact rational arithmetic for a deterministic finite range.

## 2. Character matrix and its nonzero determinant

For `u∈(ℤ/Nℤ)ˣ`, define

\[
 g(u)=2b(\bar u)+\mathbf1_{u=1}(-1)^e+\mathbf1_{u=-1},
\]

and form the group-circulant integer matrix

\[
 T_{s,t}=g(ts^{-1}),\qquad s,t\in(\mathbb Z/N\mathbb Z)^\times.
 \tag{8}
\]

Every multiplicative character `χ` is an eigenvector:

\[
 T(\chi(t))_t=\lambda_\chi(\chi(s))_s,qquad
 \lambda_\chi=\sum_{t\in(\mathbb Z/N\mathbb Z)^\times}\chi(t)g(t).
 \tag{9}
\]

Extending `χ` by zero to the nonunits and using the standard value of a Dirichlet `L`-function at a negative integer,

\[
 L(\chi,-e)=-\frac{N^e}{e+1}
 \sum_{a\bmod N}\chi(a)B_{e+1}(a/N),
\]

(6) turns (9) into the decisive equation

\[
 \boxed{\lambda_\chi=-2D(e+1)L(\chi,-e)+(-1)^e+\chi(-1).}
 \tag{10}
\]

There are exactly two parity states.

* If `χ(-1)=(-1)^e`, the trivial-zero theorem gives `L(χ,-e)=0`, while the last two terms in (10) equal `2(-1)^e≠0`.
* If `χ(-1)=-(-1)^e`, the last two terms cancel, while the same theorem says `L(χ,-e)≠0`.

Thus every character eigenvalue is nonzero. Fourier inversion on the finite abelian group, implemented in the source by `sum_characters_eq`, shows that `T` has trivial left kernel; hence

\[
 \det T\ne0.
 \tag{11}
\]

The only analytic input in this nonvanishing step is the exact trivial-zero equivalence proved at source lines 38–49 from the functional equation:

\[
 L(\chi,-e)=0\iff\chi(-1)=(-1)^e\quad(e\ge1).
 \tag{12}
\]

## 3. The explicit integer and prime coverage

Write

\[
 Q(c)=(c^e-1)(c^{e+1}-1),\qquad c_0=N+1,\qquad c_1=2N+1=2c_0-1,
\]

and take the source witness, up to harmless reassociation of products,

\[
 \boxed{X=Q(c_0)Q(c_1)|\det T|.}
 \tag{13}
\]

It is nonzero because `e≥1`, `c_i>1`, and (11). For a prime `ℓ`, if `(ℓ,c₀)=1`, choose `c=c₀`. Otherwise `ℓ∣c₀`; then `c₁=2c₀-1` implies `(ℓ,c₁)=1`, so choose `c=c₁`. In both cases `c≡1 (mod N)` and `Q(c)∣X`. This proves (2). It also explains why one congruence representative is insufficient uniformly in `ℓ`.

## 4. Full Voronoi congruence

Set `f=Nm`. If `c≡1 (mod N)` and `(c,m)=1`, then `(c,f)=1`, so multiplication by `c` permutes `ℤ/fℤ` and `χ(ca)=χ(a)`. Put `q_a=⌊ca/f⌋`. The elementary binomial identity

\[
 (ca-q_af)^{e+1}\equiv
 (ca)^{e+1}-(e+1)(ca)^e q_af\pmod {f^2}
\]

and reindexing the sum by multiplication by `c` give

\[
 f^2\mid(c^{e+1}-1)\sum_{0\le a<f}\chi(a)a^{e+1}
 -(e+1)c^ef\sum_{0\le a<f}q_a\chi(a)a^e.
 \tag{14}
\]

This is exactly `voronoi_congruence` at source lines 51–66. The square modulus is essential: one factor `f` is consumed in the next cancellation.

## 5. From the determinant to clause (4)

For a character satisfying the odd-parity condition (3), the correction terms in `g` cancel. Hence

\[
 \lambda_\chi=2\sum_{a\bmod N}\chi(a)b(a).
 \tag{15}
\]

Apply the adjugate of `T` to (9) and read the coordinate at `1`. Since `χ(1)=1`, this gives `λχ∣det T` after mapping to `O`; multiplying by the other factors in (13) and replacing `det T` by its signed absolute value gives some `u∈O` with

\[
 X=u\lambda_\chi=2u\sum_{a\bmod N}\chi(a)b(a).
 \tag{16}
\]

Iterating (7) `m` times and summing over one complete residue system modulo `N` yields

\[
 \sum_{a\bmod N}\chi(a)\bigl(p(a+f)-p(a)\bigr)
 =D\sum_{0\le a<f}\chi(a)a^{e+1}.
\]

Taylor expansion of the integral polynomial `p` at the increment `f` therefore gives

\[
 f\sum_{a\bmod N}\chi(a)b(a)
 \equiv D\sum_{0\le a<f}\chi(a)a^{e+1}\pmod {f^2}.
 \tag{17}
\]

Multiply the bracket below by `f` and combine (14) with (17):

\[
 f^2\mid f\left((c^{e+1}-1)\sum_{a\bmod N}\chi(a)b(a)
 -D(e+1)c^e\sum_{0\le a<f}q_a\chi(a)a^e\right).
\]

Because `O` is a characteristic-zero domain and `f≠0`, cancel one `f`. Thus the bracket is divisible by `f`, hence by `m`. With

\[
 w=uDc^e(e+1),
 \tag{18}
\]

and (16), the result is exactly (4). This records the source's final `Dvd.elim`, binomial-expansion, and domain-cancellation argument rather than naming “Voronoi” without its consumed square modulus.

## 6. Explicit size bound

The Fourier-series estimate for the Bernoulli function used at source lines 103–108 gives, for `0≤t≤N`,

\[
 |b(t)|<17M.
\]

Consequently every matrix entry satisfies `|T_{s,t}|≤64M`. The Leibniz determinant estimate gives

\[
 |\det T|\le\varphi(N)!(64M)^{\varphi(N)}.
 \tag{19}
\]

Combining (13), (19), `Q(c)≤c^{2e+1}`, `φ(N)≤N`, `r!≤r^r`, and `r≤2^r` yields the deliberately coarse source bound

\[
 X\le2^{(N+e+3)^6}.
 \tag{20}
\]

For transparency, put `q=N+e+3≥5`. Then `M≤q^{3e+6}`, `64≤q^3`, `φ(N)!≤q^q`, and `Q(c₀)Q(c₁)≤q^{8e+4}` after the harmless bound `c₁≤q²`. Hence

\[
 X\le q^{(3e+10)q+8e+4}\le q^{q^4}\le2^{q^5}\le2^{q^6},
\]

where `e≤q-4`. This supplies a direct readable domination; the source proves the same advertised (20) by normalized power inequalities at lines 109–113.

## Consequence for RUN146 and remaining boundary

RUN146's first named supplier is now expanded through its actual witness (13), eigenvalue equation (10), congruence (14), cancellation (17), and size estimate (20). Therefore the uniform odd-Sha assembly may cite this delta without silently dropping either clause of `IsStickelbergerBound`.

This is still a source-matched human reconstruction, not an independent formal replay. The clean remaining audit boundary is the trio of classical identities already present and proved in the source: Bernoulli denominator integrality in (5), the Dirichlet functional-equation/trivial-zero equivalence (12), and finite-character Fourier inversion. No additional conjectural input or RH is used.

## Adaptive branch record

* The single-`c` route was rejected: a prime divisor of `N+1` violates its required coprimality. The adjacent second representative `2N+1` repairs it without changing the context.
* A determinant bound without the correction terms in `g` was rejected: one parity has a trivial zero, so those terms are what keep its eigenvalue nonzero.
* A congruence only modulo `f` was rejected: (17) requires cancellation of one factor from a modulus `f²`.
* Reassembling RUN146's product `W` was rejected as duplicate work. The selected route ends at its live supplier `X_e`.

## Verification

Run:

```bash
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run147_c1_bounded_stickelberger.py \
  --compact-src /path/to/grh-compact/src
```

The verifier checks three pinned source blobs and exact anchors. With rational arithmetic it checks the Bernoulli lift, derivative and translation identities; with integer arithmetic it checks the Voronoi `f²` congruence for principal characters, two-representative prime coverage, witness divisibility and the advertised coarse size bound. It is not Lean execution and does not prove the cited classical identities or RH.

## RESUME HERE

Independently audit equation (10) against the exact `HurwitzZeta.hurwitzZeta_neg_nat` normalization and the sign in (14); then editor may replace the open Stickelberger placeholder by §§1–6 while keeping the three named classical identities and native replay status explicit.
