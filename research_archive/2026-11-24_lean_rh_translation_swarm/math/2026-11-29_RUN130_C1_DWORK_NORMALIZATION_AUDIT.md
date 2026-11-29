# RUN130 — C1 Dwork fixed-factor normalization audit

**Date:** 29 November 2026  
**Lane:** MATH (independent human audit)  
**Status:** SOURCE-MATCHED AUDIT of one root-reachable supplier; **not** a native replay, **not** an RH proof, and **not** closure of C1/C3.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex; source mathematics and formalization by Levent Alpöge, Luke Sernau, and cited authors.

## Frozen context and exact sources

This run follows the consolidation sprint and does not modify the accepted native baseline, the
canonical live spine, or the live obligation ledger.

Fresh campaign inputs:

- `ONE_EQUATION_MISSION.md` blob `1bcc460bf4a9049ab7897dba26b610ab463236ec`.
- `LIVE_PROOF_SPINE.md` blob `006ae266ebf2cac8db186f5730fe23d343e9cf94`.
- `LIVE_OBLIGATIONS.md` blob `d6a123a4d0b738468406c8f888ac5f34a7ee9f11`.
- Parent branch head immediately before publication:
  `8a2df94669063c3799d555be907fe197b7634122`.

Pinned source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

Exact source files read:

- compact `grh-compact/src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`, blob
  `e3cf139874cd85a9e5642c277e8b51b9343add9a`, exact `radius_lemma` proof;
- refactored `grh/src/Lib/PadicHodge/RadiusLemma.lean`, blob
  `0e7134f44e6cf950892465c145345f4f56208a3a`, especially
  `exists_mul_eq_one_add_z_smul`, `exists_ev_eq_frobEnd_pow`,
  `IsRadiusFactorization`, and `radius_lemma`.

Existing checkpoints retained rather than repeated:

- `integration/2026-11-26_COMPACT_CRYSTALLINE_RADIUS.md`, blob
  `3ddaa24e860209fe8ab268ab1d8c271def562efb`, whose final section explicitly requested an
  independent audit of the Dwork normalization;
- RUN129 filtration transport, blob `5b08456079e1c8d4c910be1f64f663d9152db79a`.

The current live ledger already incorporates RUN129 and retains the primitive period-ring/frame
suppliers. Thus another transport proof would be duplicate. This note audits the immediately
preceding fixed-factor normalization consumed by RUN129.

## Exact premises preserved

Let `c` be the same chart, with coordinate `z`, Eisenstein element `E`, constant ring `Lambda`,
and rings `S`, `Amax`, and `BPlus`. Preserve all native hypotheses:

- `t` fixes `Lambda` and `theta(z)` and satisfies `t z = [eps] z`;
- every entry of `Z` lies in the chart bicommutant;
- `Z' Z = E^h I`;
- `t Z = Z G` for an integral matrix `G`;
- `3e <= p^l`;
- `b : Nat` is arbitrary.

The desired two outputs are the exact fields of `IsRadiusFactorization` used by RUN129:

\[
gC=C\quad\text{for every }g\text{ fixing }\Lambda,
\tag{F1}
\]

and

\[
\varphi^l Z=(\varphi^lE)^b\,C\,V,
\tag{F2}
\]

where `V` is a unit matrix over `Amax` and `C` is a matrix over `BPlus`.

## The shortest exact normalization

The prior Dwork iteration supplies a matrix `B` and a formal matrix unit `V'` with

\[
B Z=I+zW,
\qquad
\varphi^l(B)\,\varphi^l(Z)=\operatorname{ev}(V').
\tag{1}
\]

Every element fixing `Lambda` fixes every entry of `B`. The guard `3e <= p^l` supplies the
evaluation map at `X=z^{p^l}/p^2` in `Amax`.

Writing `E=p+zr`, define the scalar formal unit

\[
\varepsilon=1+X\,p\,\varphi^l(r).
\]

The exact source identity `h_pa` is

\[
\varphi^l(E)=p\,\operatorname{ev}(\varepsilon).
\tag{2}
\]

Because multiplication by the unit `epsilon^b` is bijective on formal matrix units, choose a
formal unit `V` satisfying

\[
\varepsilon^b V=V'.
\tag{3}
\]

The source then evaluates this `V` into a unit matrix over `Amax`. Define

\[
D=p^b\,\varphi^l(B),
\qquad
C=D^{-1}.
\tag{4}
\]

This `D` is a unit. Indeed (1) says `phi^l(B) phi^l(Z)` is the evaluation of the unit `V'`, so
the first factor is a unit by `isUnit_of_mul_isUnit_left`; multiplication by `p^b`, already a unit
in `BPlus`, preserves that property. No determinant-field argument is required.

## Fixedness audit

Let `g` be any element fixing `Lambda`. The source gives entrywise `g B = B`. The Galois action
commutes with Frobenius, so

\[
g\,\varphi^l(B)=\varphi^l(gB)=\varphi^l(B).
\tag{5}
\]

The scalar `p^b` is fixed. Hence (4) and (5) give `gD=D`. The action is multiplicative and sends
inverses to inverses, therefore

\[
gC=g(D^{-1})=(gD)^{-1}=D^{-1}=C.
\tag{6}
\]

This is exactly the compact proof term
`congrArg (fun U => U⁻¹.val)` applied after extending the entrywise fixedness of `B` through
`frobEnd^[l]`.

The quantifier is important: the final fixedness is for **every** fixer of `Lambda`, not only for
the distinguished element `t` used in the iterative construction.

## Factorization audit

Multiply the sought equality on the left by `D`. Using (1), (3), and evaluation preserving
products,

\[
\begin{aligned}
D\,\varphi^l(Z)
 &=p^b\,\varphi^l(B)\,\varphi^l(Z)\\
 &=p^b\,\operatorname{ev}(V')\\
 &=p^b\,\operatorname{ev}(\varepsilon)^b\operatorname{ev}(V)\\
 &=(p\,\operatorname{ev}(\varepsilon))^b\operatorname{ev}(V)\\
 &=(\varphi^lE)^b\operatorname{ev}(V).
\end{aligned}
\tag{7}
\]

Left-multiplying by `C=D^{-1}` gives precisely (F2). The order of factors is preserved; only the
scalar `(phi^l E)^b` commutes across the matrix product. The compact proof implements the same
calculation with `D.eq_inv_mul_iff_mul_eq`, `hD`, and the earlier unit identity.

Thus RUN129's two consumed outputs are justified by the short chain

\[
\boxed{
BZ=I+zW
\Longrightarrow \varphi^l(BZ)=\operatorname{ev}(V')
\Longrightarrow
D\varphi^lZ=(\varphi^lE)^bV,
\quad C=D^{-1}.}
\]

## Scope correction to the earlier human note

The earlier crystalline-radius checkpoint describes `C` as lying in the unramified coefficient
field `Lambda[1/p]`. The exact native `IsRadiusFactorization` packages only what the caller needs:

- `C : Matrix d d BPlus`;
- every fixer of `Lambda` fixes `C`.

The construction of `B` uses fixed constant terms and an inverse of `p`, so the stronger field
description may be recoverable. It is neither a field of the native theorem nor needed for
RUN129. This audit therefore narrows the manuscript claim to the exact proved interface instead
of silently adding a coefficient-field membership obligation.

## Verification and honest boundary

Executed this run:

- re-read the fresh mission, spine, ledger, RUN129, and the five mandatory URT checkpoints;
- compared the compact proof with the independently refactored proof at the same source pin;
- checked every displayed normalization identity against the exact source declarations and factor
  order;
- ran an exact rational `2 x 2` SymPy diagnostic of (7), obtaining
  `dwork_factorization_2x2_exact=PASS`; this is a regression diagnostic, not a universal proof;
- confirmed `lean`, `lake`, and `elan` are absent from the local PATH. No native replay was run and
  no new PASS or axiom receipt is claimed.

This closes only the **independent human audit of the final fixed-factor normalization**. It does
not independently prove the preceding successive approximation `exists_ev_eq_frobEnd_pow`, the
chart divisibility/reflection lemmas, the integral radius span, C1/C3, or RH. No graph node is
retired.

## Failed and retired routes

- Re-deriving RUN129's fixed-base/filtered-error transport: retired as already integrated.
- Using determinants to place `phi^l(B)` in a coefficient field: unnecessary for invertibility and
  stronger than the packaged interface.
- Proving only invariance under the distinguished `t`: insufficient; the caller requires every
  fixer of `Lambda`.
- Commuting non-scalar matrices while deriving (7): invalid. The proof keeps the order
  `phi^l(B) phi^l(Z)` and uses only central scalar powers.
- Calling the finite matrix diagnostic a proof: rejected.

## RESUME HERE

**Single next action:** independently audit the immediately preceding
`exists_ev_eq_frobEnd_pow` successive-approximation step at its actual `radius_lemma` caller:
verify the recurrence exponent
`n - v_p(n!) + 2`, its transition through `v_p(n+1)`, and the separated evaluation limit, while
preserving `tau*z | G-I`, bicommutant membership, `3e <= p^l`, and the absence of any unproved
decay assumption on the remainders. Do not reopen the normalization (4)–(7) unless that audit
finds a mismatch.
