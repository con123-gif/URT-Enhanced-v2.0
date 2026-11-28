# Selected severity collapses the rotating-failure obstruction

**Date:** 28 November 2026  
**Status:** mathematical bridge RECHECKED in native Lean; upstream RUN103 interface remains PREPARED, not replayed. RH remains open.  
**Compact source:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.  
**Repository head inspected:** `7783693c8b765a330243901bf65d392eddb8e503`.  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; reconstruction by Cornelius Lytollis assisted by ChatGPT/Codex.

## 1. New supplier and exact scope

The previous math checkpoint `62c41c7c3649c2aa393b51cb630826a20f0f92b8` proved the tail-union equation and showed why a small bad mass at each separate scale is insufficient: failures could rotate forever among the primes.

Acceleration RUN103, commit `c480abc959b1ec0c80567fec0d5f6c7340aaab79`, file `specialists/on_acceleration/compact/RUN103_SELECTED_SEVERITY.lean`, now supplies the missing **candidate** nonnegative severity for the existential selected-record route. For a native admissible record `D`, write

\[
 E=\sum_s\operatorname{energy}_s,
 \quad M=\operatorname{mainEnergy}\ge0,
 \quad \eta=(4b x^{200})^{-1}>0.
\]

RUN103 defines a totalized severity

\[
 s(D)=
 \begin{cases}
 \max\left(0,\dfrac{E-M}{\eta M}\right),&M>0,\\
 1,&M=0<E,\\
 0,&M=0\text{ and }E\le0.
 \end{cases}                                                    \tag{1}
\]

The zero-main-energy branch is essential. Its prepared theorems state:

\[
 \neg\operatorname{EnergyAt}(D)\Longrightarrow s(D)\ge1,         \tag{2}
\]

and, using the retained native moment estimate `Data.run101_global_energy`,

\[
 s(D)\le \frac{9/b^4}{\eta}=\frac{36x^{200}}{b^3}.               \tag{3}
\]

This route controls the existential `SelectedEnergyOn` predicate, not the stronger universal RUN98 predicate. That weakening is legitimate because `RUN100_SELECTED_ENERGY.lean` transports `SelectedEnergyOn` to the exact existing selected-count endpoint. No universal-data claim is made here.

## 2. The decisive equation

At quartic scale `x=k^4`, the selected record has

\[
 \log b=\varepsilon_p\log x,
 \qquad b=\exp(k^{4\varepsilon_p}),
 \qquad \varepsilon_p>0.
\]

Therefore (3) becomes

\[
 \boxed{
 s_{p,k}\le 36k^{800}\exp(-3k^{4\varepsilon_p})\longrightarrow0.
 }                                                               \tag{4}
\]

The exact reparameterization used in the Lean proof is

\[
 k^{800}=\bigl(k^{4\varepsilon_p}\bigr)^{200/\varepsilon_p},     \tag{5}
\]

so (4) is the standard limit `y^(200/epsilon) exp(-3y) -> 0` with `y=k^(4epsilon)->infinity`. There is no numerical uniformity as `epsilon_p->0`, and none is required.

Combining (2) and (4), for each fixed prime `p` there is `K_p` such that

\[
 k\ge K_p\Longrightarrow s_{p,k}<1
 \Longrightarrow \operatorname{EnergyAt}(D_{p,k}).              \tag{6}
\]

For the finite dyadic block `C_X`, take

\[
 K_X=\max_{p\in C_X}K_p.                                        \tag{7}
\]

Then every prime in the block is selected-good at every `k>=K_X`. Hence the complete selected-failure mass is eventually exactly zero:

\[
 \boxed{
 \forall k\ge K_X,qquad
 \sum_{p\in C_X}\frac{\log p}{p},
 1_{\{\text{selected failure at }k\}}=0.
 }                                                               \tag{8}
\]

Thus the rotating-failure obstruction is not merely summably bounded on this route; it disappears after one finite-block cutoff. Combining (8) with the earlier fixed-class identity

\[
 \sum_{\substack{X<p\le2X\\p\equiv9239\ (18480)}}\frac{\log p}{p}
 \longrightarrow\frac{\log2}{3840}                             \tag{9}
\]

gives the requested positive weighted lower bound for the selected predicate, conditional on actual selected-record existence and native acceptance of RUN100/RUN101/RUN103.

## 3. Quantifiers preserved

For each analytic tolerance, `p` first receives its fixed native `Parameters` and a positive `epsilon_p`; only then does the quartic scale grow. The record `D_{p,k}` may vary with `k`. The cutoff `K_p` may depend on `p` and `epsilon_p`. A common cutoff is taken only after restricting to the finite block `C_X`. No maximum over an infinite prime family and no uniform lower bound on `epsilon_p` is assumed.

The surviving source obligations are:

1. actual eventual existence of guarded selected records `D_{p,k}`, including the polar and thickness fields;
2. native replay of RUN100, RUN101 and RUN103 in one authenticated compact workspace;
3. the existing selected-count/zero-density endpoint and its exact reflection consumer.

The new bridge does not prove these suppliers. It shows that once their stated interfaces hold, no additional weighted tail estimate, Abel averaging, or per-scale prime packing theorem is needed for this selected-energy route.

## 4. Executed verification

The companion Lean file proves:

- the exact exponent identity (5);
- convergence of the cap in (4) to zero;
- eventual strict inequality `cap<1`;
- the finite-set common-cutoff theorem;
- the failure-separation consequence (6)–(8).

Executed with the pinned compact environment:

```text
lake env lean .../2026-11-28_SELECTED_SEVERITY_COLLAPSE_EQUATION.lean
LEAN_EXIT:0
SELECTED_SEVERITY_COLLAPSE_AXIOMS_OK
```

All six declarations report exactly `[propext, Classical.choice, Quot.sound]`. The first compile failed at the constant-multiplication limit because Lean left the constant type implicit; the second stopped at a definitional mismatch between the named cap and its expanded function. The final proof made the real constant explicit and changed the goal to the expanded function before applying the reparameterization. Those failed runs printed `sorryAx` only downstream of the open goal; the final whole-file run has no `sorryAx` or compiler error.

The Python regression executed:

```text
SELECTED_SEVERITY_COLLAPSE_OK checks=13 eps=0.005,0.01,0.02,0.05,0.1 finite_blocks=3
```

It checks log-domain crossover/monotonicity and finite maxima; it is not evidence for the native energy theorem, selected-record existence, or RH. No new `rh_scan`, `rh_prune`, `rh_reduce`, `rh_auto`, `rh_auto_frontier`, remote CI or constructor-inclusive graph result is claimed. All prior graphs and unresolved obligations are retained.

## RESULT

**SELECTED-SEVERITY COLLAPSE THEOREM.** Under the precise RUN103 severity bound and selected-record existence, every prime in any fixed dyadic class block is eventually selected-good at all quartic scales. The weighted selected-failure mass is therefore eventually zero, not merely small. This closes the mathematical tail-quantifier bridge; native supplier replay and the selected-record construction remain open.

## RESUME HERE

Compile `RUN100_SELECTED_ENERGY.lean`, `RUN101_NATIVE_ENERGY.lean`, and `RUN103_SELECTED_SEVERITY.lean` together in the authenticated compact workspace, then instantiate `eventually_no_selected_failure` with the actual `recordSeverity`, selected records, and `EnergyAt` failure predicate. The single next check is the exact bridge from the native selected-record quantifiers to the finite-block family used in the zero-density endpoint.

**HANDOFF TO:** acceleration, positivity, prime, integration, dependency and audit. RH remains open.
