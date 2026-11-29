# RUN132 — C1 radius one-step divisibility audit

**Date:** 29 November 2026  
**Lane:** MATH / translator (independent human audit)  
**Status:** SOURCE-MATCHED proof delta for one live C1 supplier; **not** a native replay, **not** closure of C1/C3, and **not** an RH proof.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Manager assignment and frozen context

The current manager board assigns the translator lane to the actual radius recurrence and its next C1 primitive. RUN131 reconstructed the recurrence and separated successive approximation; the next unmet local supplier is `exists_ainfToBPlus_eq_p_pow_mul_sub_z_mul`. This run audits that theorem at its real caller and does not edit the canonical spine, ledger, accepted native baseline, schedules, or protected workflows.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `0ff8999d0e5ed97c446c0e76828f76d4077c9502`;
- `RH_MANAGER_BOARD.md` blob `cfc5bc886eebd65012297d4ae3a37c27c9881fee`;
- `LIVE_PROOF_SPINE.md` blob `b8b2afb75df1a135ebc0b308a5a0a83948ff35a8`;
- `LIVE_OBLIGATIONS.md` blob `988c99e73d30c8da4e87b468418cc86ec383961f`;
- RUN131 blob `c4cb5f711ecc5f599d4bb6e64630898493a894e9`.

All five mandatory URT checkpoints were reread at blobs `99916ed1a2060ab6df89ed2c5e98304e71e887e3`, `52b7e4ba0f017c3a381cfa300db940b6cbe514bc`, `e3ffa2510895ddfda715a50fed35d11c9a1d5352`, `d1222a0c4b223842a4364dae820ff8caf80e2aee`, and `da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- refactored `grh/src/Lib/PadicHodge/RadiusLemma.lean`, blob `0e7134f44e6cf950892465c145345f4f56208a3a`;
- compact caller `grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, blob `e3cf139874cd85a9e5642c277e8b51b9343add9a`;
- LTE supplier `grh/src/Lib/PadicHodge/Kisin/PeriodMatrixBasis.lean`, blob `8eef53f937994711def892c7546ef9b3b033cea3`;
- projection supplier `grh/src/Lib/PadicHodge/Kisin/Bicommutant.lean`, blob `a1935050d4c10b2f1e9340cecda5fc89f04fb28f`.

Repository search found no independent checkpoint proving this exact one-step theorem; RUN131 only names it as the remaining premise.

## Exact theorem and hypotheses

Fix a chart `c`, finite index type, and one distinguished Galois element `t`. Put
\[
z=c.z,\qquad u=[\epsilon],\qquad \tau=[\epsilon^{1/p}]-1,\qquad S_B=c.\mathrm{bicommutant}.
\]
The theorem assumes, without suppressed uniformity:

1. `c.FixesThetaZ t` and \(tz=uz\);
2. \(Y\) is over \(B^+\), \(G\) is over \(A_{\inf}\), and \(tY=Y\,\operatorname{ainfToBPlus}(G)\);
3. \(\tau z\mid(G-I)_{lj}\) in \(A_{\inf}\) for all indices;
4. every \(W_j\) belongs to \(S_B\);
5. for fixed row \(i\), depth \(n\), and natural \(q\), an integral row \(A\) satisfies
   \[
   \operatorname{ainfToBPlus}(A_j)=qY_{ij}-z^{n+1}W_j. \tag{1}
   \]

For each \(j\), with \(v=v_p(n+1)\), the exact conclusion is
\[
\boxed{\exists s\in S,\ \exists W'\in S_B,\quad
\operatorname{ainfToBPlus}(s)=p^{v+1}W_j-zW'.} \tag{2}
\]
The element \(t\) is the distinguished transition element; later invariance under all fixers is separate.

## 1. The two divisible differences

Because \(W_j\in S_B\) and \(t\) fixes the chart, the preceding chart lemma gives
\[
\tau z\mid tW_j-W_j\qquad\text{in }B^+. \tag{3}
\]
Mapping the entrywise hypothesis on \(G-I\) to \(B^+\), multiplying by \(W_l\), and summing gives a quotient \(D\in B^+\) satisfying
\[
\tau zD=\sum_lW_l(G-I)_{lj}-u^{n+1}(tW_j-W_j). \tag{4}
\]

## 2. Cyclotomic LTE and the extra p

The exact cyclotomic lifting-the-exponent theorem supplies \(\alpha,\beta\in A_{\inf}\) such that
\[
\tau E(p^v+\beta z)=\alpha(u^{n+1}-1). \tag{5}
\]
Its source proof factors \(u^{n+1}-1\) through \(\tau E\) and the Frobenius transforms of \(E\), then uses \(\varphi^a(E)\equiv p\pmod z\). The chart supplies \(r\) with
\[
E-p=zr. \tag{6}
\]
The decisive exact scalar cancellation is
\[
\tau E(p^v+\beta z)-p^v\tau(E-p)=\tau(p^{v+1}+\beta Ez). \tag{7}
\]
Thus the extra \(+1\) comes from the constant term \(p\) in \(E=p+zr\), not from an estimate or RUN131's factorial valuation.

## 3. Cancel the matrix terms before projection

Set
\[
R_j=\sum_lA_lG_{lj}-tA_j\in A_{\inf}. \tag{8}
\]
Using (1), \(tY=YG\), and \(tz=uz\), all \(qY\) terms cancel before any norm or completion. The remainder is exactly
\[
\operatorname{ainfToBPlus}(R_j)
=z^{n+1}\bigl((u^{n+1}-1)W_j-\tau zD\bigr). \tag{9}
\]
Define only in \(B^+\)
\[
W''=\alpha D-(p^vr+\beta E)W_j. \tag{10}
\]
Multiplying (9) by \(\alpha\), then substituting (5)–(7), gives
\[
\boxed{\operatorname{ainfToBPlus}(\alpha R_j)
=\operatorname{ainfToBPlus}(\tau z^{n+1})
 \bigl(p^{v+1}W_j-zW''\bigr).} \tag{11}
\]
The inner identity is
\[
\tau E(p^v+\beta z)W_j-\alpha\tau zD
=\tau\left(p^{v+1}W_j-z(\alpha D-(p^vr+\beta E)W_j)\right). \tag{12}
\]
This checks both the exponent and the sign in (10).

## 4. Reflect divisibility from BPlus to Ainf

Equation (11) says in \(B^+\) that the image of \(\tau z^{n+1}\) divides the image of the integral element \(\alpha R_j\). The source invokes `tau_mul_z_pow_dvd_of_dvd_E_pow_mul` with \(E^0=1\), so there is no hidden \(E\)-denominator:
\[
\tau z^{n+1}\mid\alpha R_j\qquad\text{in }A_{\inf}. \tag{13}
\]
Choose \(x\in A_{\inf}\) with \(\alpha R_j=\tau z^{n+1}x\). Substitute in (11) and cancel the nonzero image of \(\tau z^{n+1}\):
\[
\operatorname{ainfToBPlus}(x)=p^{v+1}W_j-zW''. \tag{14}
\]
This step explains why fraction-ring equality or rational divisibility is insufficient: the recurrence needs an integral coordinate.

## 5. Project to S and manufacture the bicommutant remainder

Let \(P=c.\mathrm{extendedCoord}(c.\mathrm{oneIndex})\), and define
\[
s=c.\mathrm{adicBasis.coord}(c.\mathrm{oneIndex})(x)\in S,\qquad W'=P(W''). \tag{15}
\]
The projection theorem gives \(W'\in S_B\) for every \(W''\in B^+\). Apply \(P\) to (14). It extends the integral coordinate map, fixes \(W_j\in S_B\), commutes with the natural \(p\)-power scalar, and is linear over the bicommutant factor containing \(z\). Hence
\[
\operatorname{ainfToBPlus}(s)=p^{v+1}W_j-zW',
\]
which is (2). The logical order matters: \(W''\) need not already be in the bicommutant; projection creates the required new remainder.

## Adaptive reduction result

Three neighbouring branches were retained until their contexts were compared:

- **selected:** cancel \(qY\), expose (9), use LTE and integral reflection, then project once;
- **rejected:** prove \(W''\in S_B\), which is stronger than the caller and unnecessary;
- **rejected:** remain in \(B^+\) or a fraction ring, which loses the integral \(s\).

After the direct cancellation succeeded, resistance moved backward to `tau_mul_z_pow_dvd_of_dvd_E_pow_mul`. States were merged only with the same chart, distinguished \(t\), row, depth, integral witness, and column. No graph dependency is retired: this is human/source-matched, while native replay and constructor-inclusive caller evidence remain separate stages.

## Verification and honest boundary

Executed this run:

- reread the current mission, manager board, spine, obligations, RUN131, and all five URT checkpoints;
- compared the compact inlined proof with the named refactored theorem at the same source pin;
- read the exact LTE, divisibility-reflection, \(\tau z\)-difference, and coordinate-fixing suppliers;
- repository search found only RUN131's reference to the exact theorem, not another independent audit;
- symbolic commutative-ring expansion reduced (7) and (12) identically to zero;
- 2,500 exact modular regression cases over fields of orders `101,103,107,109,113` checked (12) with \(E=p+zr\); output `combined_cancellation_modular=PASS 2500`;
- `lean`, `lake`, and `elan` are absent from the local PATH. No native replay, new PASS, or axiom receipt is claimed.

## Failed or duplicate routes

- Inferring the extra \(p\) from an asymptotic valuation bound: rejected; (7) supplies it exactly.
- Assuming \(D\) or \(W''\) already lies in \(S_B\): rejected; not a hypothesis and not needed.
- Cancelling only in \(B^+\) without integral reflection: rejected; it proves no integral preimage.
- Repeating RUN131's recurrence or RUN130's normalization: retired as duplicate after no mismatch.

## RESUME HERE

**Single next action:** independently audit `tau_mul_z_pow_dvd_of_dvd_E_pow_mul` and its underlying `tau_pow_mul_z_pow_dvd_of_dvd_E_pow_mul` at the exact \(h=0,n+1\) caller. Preserve the separate \(\tau\) and \(z\) cancellations, nonzero hypotheses, the role of \(\theta\)/Frobenius, and the direction from \(B^+\) divisibility back to \(A_{\inf}\). Do not reopen the completed one-step algebra, recurrence, or normalization unless that foundational audit finds a concrete mismatch.
