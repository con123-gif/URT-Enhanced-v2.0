# Compact RH math: the fixed-class budget-failure equation

Date: 28 November 2026

Lane: MATH / mission lane 2

Status: **source-matched human reduction; native compact Lean certificate passed locally with standard axioms; executable finite regression passed locally; full root integration pending; RH remains open**

## Exact source and nonduplication

- Compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- `New/Data/Different.lean`, blob `44f64349db3642e89b752cc92979999edac5c185`, defines `Parameters` by four fields: `18480 | N0`, primality of `d`, `N0 | 2(d+1)`, and `not N0 | d+1`.
- `New/Main.lean`, blob `198ed5bf26aa294898931e0649bc2b88f1389f65`, constructs the RH-only parameter with `q=1` by `Parameters.mk`.
- The preceding math result `2026-11-28_DYADIC_WEIGHTED_COUNT_ESCAPE_EQUATION.md` proves that the canonical RUN98 count escape is equivalent to an exact weighted dyadic-window equation. The current audit result `audit/2026-11-28_WEIGHTED_BLOCK_RESIDUE_CONTAMINATION.lean` instead controls zero-density contamination inside a fixed block under an open weighted prime-error mean. Neither identifies the complement of budget-good primes inside the full principal residue class.

This note resolves a source-constructor ambiguity and gives one strictly simpler sufficient criterion. It does **not** prove the criterion.

## 1. Every prime in the principal class has the native parameter

Put

\[
 M=18480=2^4\cdot3\cdot5\cdot7\cdot11,
 \qquad \varphi(M)=3840,
 \qquad a=9239=M/2-1.
\]

For every natural number `d`,

\[
 M\mid2(d+1)\quad\hbox{and}\quad M\nmid d+1
 \quad\Longleftrightarrow\quad d\equiv9239\pmod M.                 \tag{1}
\]

Indeed, the first divisibility says `M/2 | d+1`. Modulo `M`, this leaves only `d+1=0` or `M/2`; the second condition removes the first. Conversely, `d+1=M/2` modulo `M` gives both statements immediately.

Consequently every prime `d=9239 mod 18480` yields the exact source record

\[
 P_d=\{N_0=18480,\ d=d,\ 18480\mid N_0,\ d\text{ prime},\ (1)\}.
                                                                    \tag{2}
\]

Conversely, every native `P` with `P.N0=18480` has `P.d=9239 mod 18480`. Thus no additional Heegner, coprimality, or parameter-existence density theorem is missing here: `P.instHeegD` and `P.coprime_N1_d` are derived later from this record in the source. The open per-prime input is precisely the guarded arithmetic budget retained by RUN98.

## 2. Exact complement equation

Fix admissible `epsilon`, and let `G_epsilon` be the canonical set of RUN98 budget-good primes from the preceding math note. For real `X>=2`, define

\[
 \begin{aligned}
 C(X)&=\{p:X<p\le2X,\ p\text{ prime},\ p\equiv9239\pmod M\},\\
 B_\varepsilon(X)&=C(X)\setminus G_\varepsilon,\\
 W_C(X)&=\sum_{p\in C(X)}\frac{\log p}{p},\qquad
 W_B(X)=\sum_{p\in B_\varepsilon(X)}\frac{\log p}{p},\\
 W_G(X)&=\sum_{p\in C(X)\cap G_\varepsilon}\frac{\log p}{p}.
 \end{aligned}
\]

The sets are a disjoint partition and all weights are nonnegative, so exact cancellation before any limit gives

\[
 \boxed{W_G(X)=W_C(X)-W_B(X).}                                      \tag{3}
\]

This is the useful decisive equation: ordinary fixed-modulus prime distribution completely determines the first term; all missing mathematics is now localized in the budget-failure mass `W_B`.

## 3. The class mass is fixed and positive

The ordinary prime number theorem in the fixed reduced residue class `a mod M` states

\[
 \vartheta_a(t):=\sum_{\substack{p\le t\\p\equiv a\ (M)}}\log p
 =\frac{t}{\varphi(M)}+o(t).                                       \tag{4}
\]

Abel summation on the half-open interval `(X,2X]` gives the exact identity

\[
 W_C(X)=\frac{\vartheta_a(2X)}{2X}-\frac{\vartheta_a(X)}{X}
       +\int_X^{2X}\frac{\vartheta_a(t)}{t^2}\,dt.                 \tag{5}
\]

Substituting (4), the two endpoint main terms cancel exactly and the integral contributes `log 2 / phi(M)`. The error is `o(1)` uniformly on this one fixed multiplicative interval. Hence

\[
 \boxed{W_C(X)\longrightarrow \frac{\log2}{3840}.}                 \tag{6}
\]

This is unconditional classical input for a fixed modulus. It does not use RH, GRH, a growing-modulus theorem, or the claimed result.

## 4. One simpler sufficient criterion

Equations (3) and (6) imply the following source-faithful sufficient condition:

\[
 \boxed{
 \forall\varepsilon\ \text{admissible},\qquad
 \liminf_{X\to\infty}W_B(X)<\frac{\log2}{3840}.}                   \tag{BF}
\]

More explicitly, it is enough that for each `epsilon` there are `eta_epsilon>0` and arbitrarily large `X` with

\[
 W_B(X)\le\frac{\log2}{3840}-\eta_\varepsilon.                     \tag{7}
\]

Along a sufficiently distant subsequence, (6) and (7) give `W_G(X)>=eta_epsilon/2>0`. The previous math result then supplies the exact weighted-window escape, because its required threshold

\[
 A\log X\,X^{-2\varepsilon/9}
\]

tends to zero. Therefore (BF), with the existing RUN98 endpoint and RUN82 signed Landau/reflection consumers, is sufficient for RH.

The stronger and cleaner target

\[
 W_B(X)=o(1)                                                        \tag{8}
\]

also suffices, but is not necessary for this reduction. A density-zero statement for bad primes is insufficient by itself unless it controls their logarithmic weight on these windows. Conversely, no estimate for parameter-record failures is needed: by (1)–(2), there are none inside `C(X)`.

## 5. Quantifiers and remaining obstruction

For each `epsilon`, `G_epsilon` retains the exact RUN98 quantifier order: a prime-dependent `P`, then fixed `eps,K,C`, then the eventual quartic-scale guarded budget. The bad set in (BF) is the complement of that complete predicate, not merely primes failing one selected scale or one twist. The residue class and `P` are fixed before the scale variable in the endpoint argument.

What remains open is a theorem showing that the full guarded-budget failure mass stays strictly below the fixed class mass on arbitrarily distant windows. The newest weighted-block audit offers a possible aggregate route, but its signed weighted prime-error mean is itself open. PNT alone cannot control `W_B`, because budget-goodness is extra arithmetic structure.

Original candidate graph retained:

`canonical budget-good count escape -> RUN98 endpoint -> RUN82 density/signed Landau -> reflection`.

Reduced sufficient graph:

`budget-failure mass gap (BF) -> (3)+(6) -> fixed positive good mass -> previous weighted-window equation -> same RUN98/RUN82 consumers`.

No original obligation, premise, failed replay, graph, or axiom evidence is deleted.

## 6. Executed evidence and verification boundary

Local fail-on-error Python checks:

```text
python research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_fixed_class_budget_failure.py
```

The script exhausts all 18,480 residue classes for (1), checks the source record fields on 133 actual primes in the class below `2^23`, checks 262,144 exact weighted set partitions, checks 23 exact partial-summation identities, and checks the factorization and totient `phi(18480)=3840`. These are regression evidence for the constants and directions, not a proof of PNT, (BF), or RH. Its first execution used an incorrect expected fixture count `115` and failed honestly with observed count `133`; only that expected count was corrected before the successful rerun.

The companion Lean file proves the source `Parameters` constructor/reverse class equivalence against the actual pinned `New.Data.Different`, plus the abstract finite complement and positive-gap lemmas. Native local execution used Lean 4.35.0 and the pinned compact workspace:

```text
lake build New.Data.Different
# exit 0; 9062 jobs; exact source module built

lake env lean .../2026-11-28_FIXED_CLASS_BUDGET_FAILURE_EQUATION.lean
# exit 0
# all six selected declarations: [propext, Classical.choice, Quot.sound]
```

Failed attempts are preserved: the first compile stopped before elaboration because `New/Data/Different.olean` did not yet exist. After building the exact module, the first certificate elaboration exited 1 at the finite disjointness proof and printed `sorryAx` only for the two declarations downstream of that unsolved goal. Replacing the faulty `simp` with an explicit `Finset.mem_sdiff` contradiction made the next whole-file run exit 0 with no `sorryAx`. No native `rh_scan`, `rh_prune`, `rh_reduce`, `rh_auto`, or `rh_auto_frontier` execution, remote CI result, full dependency graph, or RH replay is claimed.

## RESULT

**THEOREM (fixed-class budget-failure reduction):** every prime `d=9239 mod 18480` automatically has the exact native `Parameters` record, and the dyadic logarithmic mass of the full class tends to `log 2 / 3840`. Hence it suffices to prove that, for every admissible `epsilon`, the logarithmic mass of class primes failing the complete RUN98 guarded-budget predicate has liminf strictly below `log 2 / 3840`. RH remains open because no current supplier proves this budget-failure mass gap.

## RESUME HERE

Use the exact aggregate identity in `dependencies/compact/RUN87_FIXED_WEIGHTED_GUARDED_BLOCK.lean` to bound `W_B(X)` directly. Preserve the normalizer inside the sum and cancel the signed aggregate before taking absolute values. The single next mathematical question is whether the existing B2/B3 aggregate estimates imply a uniform strict deficit in bad logarithmic mass, rather than another pointwise endpoint or count reformulation.
