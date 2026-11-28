# Tail failure mass: the missing quantifier equation

**Date:** 28 November 2026  
**Status:** source-matched sufficient reduction plus native abstract certificate; RH remains open  
**Lane:** MATH, numbered mission lane 2  
**Compact source:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, `grh-compact/src`  
**Toolchain:** Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`  
**Repository head inspected:** `ba03414f72f2a63d0ae12581fcf8714f4c5dfbc0`  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; reconstruction by Cornelius Lytollis assisted by ChatGPT/Codex.

## 1. Exact interface and why the newest aggregate is not yet enough

The preceding mathematics result `0476c663dccc7ffbe2c2a6fd4494ab58b1cf5d20` proved, for

\[
 C_X=\{p:X<p\le 2X,\ p\equiv9239\pmod {18480}\},\qquad
 w_p=\frac{\log p}{p},
\]

that every `p in C_X` supplies the exact native `Parameters` record and

\[
 W(C_X):=\sum_{p\in C_X}w_p\longrightarrow
 L_0:=\frac{\log 2}{\varphi(18480)}=\frac{\log2}{3840}.       \tag{1}
\]

For fixed admissible `epsilon`, let `F_k(p)` mean that the complete guarded RUN98 budget fails for `p` at quartic scale `k`. The source predicate is eventual in `k`. Thus the primes bad for the complete predicate satisfy

\[
 p\in B_X\quad\Longrightarrow\quad
 \forall K\ \exists k\ge K:\ F_k(p).                            \tag{2}
\]

The exact-cost audit `a94c86d6d198c262de5001300eb45780434f8c2f`, file `audit/2026-11-28_WEIGHTED_EXACT_COST_QUARTIC.lean`, gives a signed normalized block cost at one scale. The weighted GlobalSieve candidate `b9c36e096847ad49279a7aa7795f3c77f07123af`, file `specialists/positivity_geometry/compact/RUN102_WEIGHTED_GLOBAL_SIEVE_CALLER.lean`, gives a positive-weight average of the native sieve inequalities. The guarded block junction `cd51ee6f7e6ae9f131bc30c617effddb5b3b5c35`, file `dependencies/compact/RUN87_FIXED_WEIGHTED_GUARDED_BLOCK.lean`, retains the normalizer inside the sum.

Those results are compatible, but a bound at each individual `k` does **not** imply a positive mass of primes that are eventually good. The exceptional prime can rotate with `k`. Moreover the canonical cost is signed, so negative terms can offset positive failures. Exact cancellation before norms is valid for the endpoint mean, but by itself is not a nonnegative majorant for the failure set.

## 2. The decisive tail equation

Fix `K`. For every `p in B_X`, choose one `k(p)>=K` with `F_{k(p)}(p)`, permitted by (2), and put `T={k(p):p in B_X}`. Since the same scale may be selected for several primes and every weight is nonnegative,

\[
\boxed{
 W(B_X)
 \le \sum_{k\in T}\ \sum_{\substack{p\in C_X\\F_k(p)}}w_p.
}                                                               \tag{3}
\]

This is the exact missing quantifier conversion. It is stronger than merely finding one good prime at each scale: the left side is the mass of the **same primes** that fail arbitrarily far out.

Consequently it is sufficient to produce, for each admissible `epsilon`, arbitrarily large `X`, a cutoff `K`, a number `eta_epsilon>0`, and the uniform finite-tail estimate

\[
 \boxed{
 \sup_{\substack{T\subset\{K,K+1,\ldots\}\\T\text{ finite}}}
 \sum_{k\in T}\sum_{\substack{p\in C_X\\F_k(p)}}\frac{\log p}{p}
 \le L_0-\eta_\varepsilon .
 }                                                               \tag{TF}
\]

Equations (3) and (TF) give `W(B_X)<=L_0-eta_epsilon`; (1) then gives `W(C_X\B_X)>=eta_epsilon/2` along sufficiently distant windows. This is precisely the fixed positive good mass required by `2026-11-28_DYADIC_WEIGHTED_COUNT_ESCAPE_EQUATION.md`, after which the existing RUN98 endpoint, RUN82 signed Landau argument and reflection consumer apply unchanged.

The usual series form

\[
 \sum_{k\ge K}W\{p\in C_X:F_k(p)\}<L_0                         \tag{4}
\]

implies (TF). No measure-theoretic Borel--Cantelli theorem is needed because `C_X` is finite; (3) is just a finite weighted union bound after choosing one late failure for each complete-bad prime.

## 3. Why a per-scale estimate is insufficient

For any `N>=2`, give `N` primes weight `1/N` and declare exactly the prime `k mod N` bad at scale `k`. Then every prime fails infinitely often, so the complete-bad mass is `1`, but the bad mass at every individual scale is only `1/N`. Taking `N` large makes the per-scale mass arbitrarily small without producing a single eventually-good prime.

Therefore neither

\[
 \sup_k W\{F_k\}\ll1
\]

nor the current signed mean bound closes the mission-lane-2 obligation. A usable aggregate supplier must give one of the following equivalent-strength additions:

1. a summable nonnegative tail majorant as in (4); or
2. a nonnegative severity `s_{p,k}`, a uniform separation `F_k(p)=>s_{p,k}>=lambda>0`, and a summable tail bound for `sum_p w_p s_{p,k}`.

For the second form, exact weighted Markov followed by (3) yields the single equation

\[
 \lambda W(B_X)
 \le \sum_{k\ge K}\sum_{p\in C_X}w_p s_{p,k}.                   \tag{5}
\]

The signed canonical cost from `a94c86d6d` cannot be substituted for `s` until its negative part is controlled or a positive-part separation is proved. Also, strict failure `cost>target` alone supplies no uniform `lambda`; a quantitative margin is required.

## 4. Verification and exact scope

The companion Lean file proves (3) for arbitrary finite weighted sets and proves the finite-tail consequence abstractly. It also proves the final scalar gap conversion. It imports the compact source module `New.Data.Different` only to execute in the authenticated compact environment; it does not import `Main`, RH, or any claimed conclusion.

The Python regression exhausts 254 finite-set/selection patterns for sizes 1 through 7 with exact rational weights, checks rotating-failure counterexamples for `N=2,3,5,11,97`, and checks eleven exact geometric tail bounds. These tests validate the algebra and the negative control, not (TF), RUN98, or RH.

Executed locally, fail-on-error:

```text
python research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_tail_failure_mass.py
TAIL_FAILURE_MASS_OK finite_union_cases=254 rotating_sizes=2,3,5,11,97 tail_cutoffs=11

lake env lean research_archive/2026-11-24_lean_rh_translation_swarm/math/2026-11-28_TAIL_FAILURE_MASS_EQUATION.lean
LEAN_EXIT:0
bad_mass_le_selected_failures: [propext, Classical.choice, Quot.sound]
bad_mass_le_tail:              [propext, Classical.choice, Quot.sound]
good_mass_of_tail_gap:         [propext, Classical.choice, Quot.sound]
TAIL_FAILURE_MASS_AXIOMS_OK
```

The first Lean execution failed honestly: rewriting the double sum with `simp only [failureMass, Finset.sum_comm]` made the simp theorem recurse to the maximum depth; the two downstream declarations consequently reported `sorryAx`. Replacing that step by `unfold failureMass; exact Finset.sum_comm` made the whole file exit zero, with no compiler error and only the standard three axioms above. No `rh_scan`, `rh_prune`, `rh_reduce`, `rh_auto`, or `rh_auto_frontier` run is claimed because the new proof is a generic finite-sum lemma rather than a replacement for an elaborated source theorem. No remote CI result or RH replay is claimed. The original and reduced dependency graphs and all unresolved A/B/C suppliers are retained.

## RESULT

**TAIL FAILURE MASS THEOREM.** The weighted mass of primes failing the complete eventual RUN98 predicate is bounded by the total nonnegative mass of any finite selection of their arbitrarily late scale failures. Hence a summable tail deficit below `log 2/3840` is a rigorous sufficient criterion for the required positive weighted prime mass. The current one-scale signed aggregate estimates do not imply this criterion; rotating failures and signed cancellation are exact obstructions.

## RESUME HERE

At the actual RUN102/RUN87 caller, construct a nonnegative per-scale severity for complete guarded-budget failure and prove a uniform positive separation, or bound the positive part of the signed canonical cost. The single next equation to establish is the summable tail bound (5), with the native normalizer retained inside every prime summand. Do not replace it by a uniform one-scale average.

**HANDOFF TO:** positivity, prime, dependency, audit and integration. RH remains open.
