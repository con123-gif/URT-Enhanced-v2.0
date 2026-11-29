# RUN133 — C1 integral divisibility-reflection audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta for the exact radius reflection primitive; **not** a native replay, **not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and current caller

The current manager board assigns this lane to audit `tau_mul_z_pow_dvd_of_dvd_E_pow_mul` and the underlying `tau_pow_mul_z_pow_dvd_of_dvd_E_pow_mul` at the exact \(h=0,n+1\) radius caller. RUN132 established
\[
\operatorname{ainfToBPlus}(\alpha R_j)
=\operatorname{ainfToBPlus}(\tau z^{n+1})
 \bigl(p^{v+1}W_j-zW''\bigr), \tag{1}
\]
so the precise remaining question is whether divisibility of the image of the integral left side by the image of \(\tau z^{n+1}\) reflects back to \(A_{\inf}\).

This run does not edit the canonical spine, ledger, accepted native baseline, schedules, or protected workflows.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `eb3684a266003a2a433cd52628975fdbcacf71bf`;
- `LIVE_PROOF_SPINE.md` blob `930d93b23b50dac292954de5a3c00ddc0d4d6261`;
- `LIVE_OBLIGATIONS.md` blob `63a8715b6ceba2694ad165fb4a6d1adb30ecc938`;
- RUN132 blob `eb3389c41c5ab02bedf02ab3b013d9a4d2405a77`.

All five mandatory URT checkpoints were reread at blobs `99916ed1a2060ab6df89ed2c5e98304e71e887e3`, `52b7e4ba0f017c3a381cfa300db940b6cbe514bc`, `e3ffa2510895ddfda715a50fed35d11c9a1d5352`, `d1222a0c4b223842a4364dae820ff8caf80e2aee`, and `da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- `grh/src/Lib/PadicHodge/RadiusLemma.lean`, blob `0e7134f44e6cf950892465c145345f4f56208a3a`;
- compact actual caller `grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, blob `e3cf139874cd85a9e5642c277e8b51b9343add9a`;
- `grh/src/Lib/PadicHodge/Kisin/Bicommutant.lean`, blob `a1935050d4c10b2f1e9340cecda5fc89f04fb28f`;
- `grh/src/Lib/PadicHodge/PeriodRings/CrystallineRings.lean`, blob `d85d97843299b48b5136e532498154a731c938ee`;
- `grh/src/Lib/General/Algebra/AdicCompletion.lean`, blob `6e4f2377ceab92d13bfc829a509b3ce9c51c7459`;
- `grh/src/Lib/PadicHodge/PeriodRings/Ainf.lean`, blob `aaa8e94df0b15012e4478050e025b117842b10f4`.

Repository search found only the manager assignment and RUN132's next-action reference, not another completed independent audit of this exact primitive.

## Exact general statement and specialization

For \(m,n,h\ge0\) and \(a\in A_{\inf}\), the refactored theorem says
\[
\operatorname{ainfToBPlus}(\tau^m z^n)
 \mid\operatorname{ainfToBPlus}(E^h a)
\quad\Longrightarrow\quad
\tau^m z^n\mid a. \tag{2}
\]
The wrapper used by the radius proof is \(m=1\). The actual RUN132 caller is moreover \(h=0\) and replaces \(n\) in (2) by \(n+1\):
\[
\operatorname{ainfToBPlus}(\tau z^{n+1})
 \mid\operatorname{ainfToBPlus}(a)
\quad\Longrightarrow\quad
\tau z^{n+1}\mid a. \tag{3}
\]
Thus the caller has no hidden \(E\)-denominator. The stronger \(h\)-uniform theorem is useful infrastructure, but (3) is the exact live obligation.

## 1. The generic one-factor reflection

The common one-factor lemma is the following. Let \(y\in A_{\inf}\) satisfy

1. \(p\nmid y\);
2. \(y\mid\xi-pb\) for some \(b\in A_{\inf}\);
3. \(\theta(y)\ne0\).

Then
\[
\operatorname{ainfToBPlus}(y)\mid
\operatorname{ainfToBPlus}(E^h a)
\quad\Longrightarrow\quad y\mid a. \tag{4}
\]

Here is the exact mechanism.

First, \(E\) is associated to \(\xi\), so the hypothesis implies
\[
\operatorname{ainfToBPlus}(y)\mid
\operatorname{ainfToBPlus}(\xi^h a). \tag{5}
\]
The contraction lemma `dvd_of_algebraMap_BPlus_dvd` reflects (5) to
\[
y\mid\xi^h a\qquad\text{in }A_{\inf}. \tag{6}
\]
This contraction is not injectivity alone. If a quotient in \(B^+=A_{\max}[1/p]\) has a \(p\)-denominator, multiply by \(p^k\) to put it in \(A_{\max}\). The relation \(y\mid\xi-pb\) lets the \(A_{\max}\) quotient be lifted modulo \((y,p^r)\) for every \(r\). Hence \(p^ka\) is congruent to a multiple of \(y\) modulo every \(p^r\). The principal ideal \(yA_{\inf}\) is \(p\)-adically closed because \(p\nmid y\), so \(y\mid p^ka\). Since \(p\) is prime and \(p\nmid y\), the factor \(p^k\) cancels, proving (6).

Finally, \(\ker\theta=(\xi)\). Therefore \(\theta(y)\ne0\) implies \(\xi\nmid y\). Since \(\xi\) is prime, Euclid cancellation through \(\xi^h\) in (6) yields \(y\mid a\), proving (4).

The roles of all three hypotheses are distinct: \(p\nmid y\) controls localization and closedness; \(y\mid\xi-pb\) controls the quotient lifts; \(\theta(y)\ne0\) makes \(y\) coprime to the remaining \(\xi^h\).

## 2. Instantiate the one-factor lemma for tau and z

For \(y=\tau=[\epsilon^{1/p}]-1\), the source supplies
\[
p\nmid\tau,\qquad \tau\mid\xi-p,\qquad\theta(\tau)\ne0. \tag{7}
\]
Consequently
\[
\operatorname{ainfToBPlus}(\tau)\mid
\operatorname{ainfToBPlus}(E^h a)
\Longrightarrow \tau\mid a. \tag{8}
\]

For \(y=z\), the chart supplies
\[
p\nmid z,\qquad z\mid\xi-pb\text{ for some }b,\qquad\theta(z)\ne0. \tag{9}
\]
The last fact follows because \(\theta(z)\mid p\) and \(p\ne0\). Hence
\[
\operatorname{ainfToBPlus}(z)\mid
\operatorname{ainfToBPlus}(E^h a)
\Longrightarrow z\mid a. \tag{10}
\]

No `FixesThetaZ`, Galois element, matrix, or completeness hypothesis occurs in (4), (8), or (10). Those belong to neighbouring radius steps, not reflection.

## 3. Lift one-factor reflection to powers

The general algebra lemma `pow_dvd_of_map` says: if
\[
T(\pi x)=\varpi T(x),\qquad
\varpi\text{ is a non-zero-divisor},\qquad
\varpi\mid T(x)\Rightarrow\pi\mid x, \tag{11}
\]
then
\[
\varpi^r\mid T(x)\Rightarrow\pi^r\mid x. \tag{12}
\]

Its induction is exact. For \(r+1\), one-factor reflection gives \(x=\pi b\). Then
\[
\varpi^{r+1}\mid T(x)=\varpi T(b).
\]
Cancel the non-zero-divisor \(\varpi\), apply the induction hypothesis to \(b\), and restore the outer \(\pi\). No completeness, limit, or valuation estimate is used in this power lift.

For the period-ring application,
\[
T_h(x)=\operatorname{ainfToBPlus}(E^h x). \tag{13}
\]
Commutativity gives \(T_h(\tau x)=\operatorname{ainfToBPlus}(\tau)T_h(x)\) and similarly for \(z\). Equations (8), (10), and the non-zero-divisor properties of the two images therefore lift reflection to every power.

## 4. Separate tau first, then z

Assume the hypothesis of (2). Because
\[
\operatorname{ainfToBPlus}(\tau^m)
\mid\operatorname{ainfToBPlus}(\tau^m z^n),
\]
transitivity gives
\[
\operatorname{ainfToBPlus}(\tau)^m\mid T_h(a). \tag{14}
\]
Power reflection for \(\tau\) yields \(a=\tau^m b\).

Substitute this into the original hypothesis. After commuting \(E^h\) past \(\tau^m\), both sides contain the nonzero factor \(\operatorname{ainfToBPlus}(\tau)^m\). Cancelling it in the domain \(B^+\) leaves
\[
\operatorname{ainfToBPlus}(z)^n\mid T_h(b). \tag{15}
\]
Power reflection for \(z\) gives \(b=z^nc\), hence
\[
a=\tau^mz^nc. \tag{16}
\]
This proves (2). The wrapper rewrites \(\tau=\tau^1\), and the live caller takes \(h=0\), proving (3).

The order matters for the source proof: the first power lift extracts \(\tau^m\); only after cancelling its nonzero image does the second lift see a clean \(z^n\)-divisibility hypothesis. No coprimality between \(\tau\) and \(z\) is assumed or required.

## 5. Compact theta/Frobenius route for the tau factor

The compact actual caller presents the first stage more directly. To prove \(\tau\mid a\), it applies `tau_dvd_of_theta_frobEnd`, whose exact criterion is
\[
\forall j\ge0,\quad \theta(\varphi^{j+1}a)=0
\quad\Longrightarrow\quad \tau\mid a. \tag{17}
\]
This criterion follows because \(\varphi(\tau)=\mu\), Frobenius is bijective, and an element killed by every \(\theta\circ\varphi^j\) is divisible by \(\mu\).

From the compact divisibility hypothesis, replace \(E\) by its associate \(\xi\), apply \(\varphi^{j+1}\), and then apply \(\theta\). The factor \(\varphi^{j+1}(\xi)\) is killed by \(\theta\), so every right-hand side vanishes and (17) supplies \(\tau\mid a\). The compact proof then cancels this \(\tau\) and invokes the same power-lifting mechanism for \(z^{n+1}\).

Thus the compact and refactored proofs agree on the exact caller statement but package the first reflection differently:

- compact: explicit \(\theta\)/Frobenius test for \(\tau\);
- refactored: the uniform localization-contraction lemma instantiated at \(\tau\).

This comparison preserves, rather than erases, the requested \(\theta\)/Frobenius dependence of the actual compact proof.

## Adaptive reduction result

The live context was branched into three possible routes:

- **selected:** extract \(\tau\), cancel its nonzero image, then lift \(z^{n+1}\);
- **retained as equivalent packaging:** use the generic localization-contraction lemma for both factors;
- **rejected:** infer (3) from injectivity of \(A_{\inf}\to B^+\), which cannot control a quotient with a \(p\)-denominator.

Once the selected route closed, the reflection node could be cached for the RUN132 caller. It is not a graph retirement: this is an independent source-matched human audit, not a new native replay or terminal dependency proof.

## Verification and honest boundary

Executed this run:

- reread the current mission, manager board, spine, obligations, RUN132, and all five URT checkpoints;
- read the full refactored reflection theorem, both one-factor instantiations, the generic \(B^+\)-to-\(A_{\inf}\) contraction, `pow_dvd_of_map`, and `tau_dvd_of_theta_frobEnd`;
- compared the compact direct \(\theta\)/Frobenius route with the refactored generic route;
- repository search found no other completed audit of this exact theorem;
- executed an exact integer-localization regression model for 12,992 admissible one-factor cases and 7,979 caller-shaped \(\tau z^{n+1}\) cases; outputs `localized_one_factor_reflection_model=PASS 12992` and `caller_tau_z_power_reflection_model=PASS 7979`. These test only the analogous localization/cancellation algebra, not the period-ring theorem;
- `lean`, `lake`, and `elan` are absent from the local PATH. No native replay, new Lean PASS, or axiom receipt is claimed.

## Failed or duplicate routes

- Treating divisibility in \(B^+\) as divisibility in \(A_{\inf}\) by injectivity: rejected; localization introduces possible \(p\)-denominators.
- Cancelling \(\xi^h\) without checking \(\theta(y)\ne0\): rejected; that premise is exactly what proves \(\xi\nmid y\).
- Applying the \(z\)-power lift before removing \(\tau^m\): rejected as a mismatch with the clean one-factor map hypothesis.
- Reopening RUN132's matrix algebra or RUN131's recurrence: retired as duplicate after no mismatch.

## RESUME HERE

**Single next action:** independently audit `tau_mul_z_dvd_smul_sub` at the exact RUN132 caller. Preserve the two-stage proof \(z\mid t\!\cdot y-y\) followed by \(\tau\mid\) the quotient, the hypothesis \(y\in S_B\), `FixesThetaZ(t)`, every Frobenius/\(\theta\) commutation, and the nonzero \(\theta(z)\) cancellation. Do not repeat the completed reflection, one-step matrix cancellation, or successive approximation unless that audit finds a concrete mismatch.
