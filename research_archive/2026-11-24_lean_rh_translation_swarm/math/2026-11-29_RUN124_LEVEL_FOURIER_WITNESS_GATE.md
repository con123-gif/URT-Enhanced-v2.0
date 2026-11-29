# RUN124 MATH — level-prime Fourier witness gate

29 November 2026. Compact pin `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Credit Levent Alpöge, Luke Sernau, Cornelius Lytollis, collaborators, and ChatGPT/Codex (GPT-6 base; exact serving variant undisclosed).

Mission `c894234c49cf82dac100631755fe71fc01127a7b`, live spine `7cf933971cff3eb7d48a6923e7741ccce16db415`, obligations `ff05be6e277abc5f9b955c52e1577d8712f0a86e`, AGENTS and all five lightning checkpoints were reread. The native terminal baseline remains Actions run 46167991747. No RH theorem is imported here.

## Actual replay status

Integration RUN128 commit `a51fffc94c05c2dcfe9e89f1750b4b4a928c65c8` repairs the fixed-power exponential identity using MATH RUN123 and prepares `Data.urt_canonical_exponent_hybrid`. At this checkpoint, `compute/rh-compact-canonical-exponent-hybrid-20261129/status.json` on `cathedral-research-state` returned 404. Therefore RUN128 is **queued/prepared, not a PASS or failure**. The previous RUN127 failure and all original/reduced graphs remain preserved.

## Dynamic recomputation: the first remaining level-prime premise

The current handoff says to discharge the hybrid gauge premise `H` by three prime cases. The numerical exponent margin is already isolated correctly by `audit_native_exponent_cases` and `audit_q_exponent_margin` in blob `1fbf07439dbba3fd6b6dd7c00cc2502e88fda63f`. It is not the least-resistance unresolved mathematics.

The first live obstruction is a quantifier mismatch at the level prime.

The hybrid candidate (blob `ff1f856466175e312f2b419962789cc945f21895`) asks, for each **selected** `phi i : D.ramifiedColumns`, for every good datum and coprime twist,

```text
GaugeLe 1 C (D.Bmu theta Psi ((N : C)^J_N * phi_i)).
```

The accepted RUN118 theorem is not a gauge theorem for an arbitrary ramified column. Its exact input/output shape (source blob `001b342b3e7b40156ae21fa129ee5fa96d66371e`, accepted run 46190387839) is

```text
urt_fourier_scalar_cap
  (hphi0 : phi0 in integralFormsAt D.Column 1) (j : Nat) :
  N^((j+1)*f*a) * (fourierOp(nonInducedRep 0)^j phi0)
    in integralFormsAt D.Column (diagPointN 0).
```

Thus RUN118 supplies the Fourier-integral input required by `Data.gaugeLe_Bmu_at_N` only after a chosen column has an explicit Fourier-preimage witness. Membership in `D.ramifiedColumns` alone does not contain such a witness. Likewise, the current common-q short-family interface (split source blob `8baecc7249749355a1d61be3a29bb2a7a1d2d090`) returns a spanning subset of `integralRamified` and archimedean shortness, but does not export a Fourier-preimage representation for every member.

Therefore the following inference is not justified:

```text
phi_i : ramifiedColumns
  ==> RUN118 applies to phi_i
  ==> gaugeLe_Bmu_at_N applies to N^J_N phi_i.
```

This does **not** refute the scalar-tail route. The native `p=N` branch of `Data.exists_indexDvd_Bmu_divisible` selects a common submodule by pulling back the level lattice through a power of `fourierOp`; the witness exists there, but it has not yet been transported through the common-q short-family API.

## Corrected sufficient interface

It is enough to strengthen only the chosen finite tail family, not all ramified columns. For each tail index `i`, retain a witness `phi0_i` such that

```text
phi0_i in integralFormsAt D.Column 1,
phi_i = fourierOp(nonInducedRep 0)^(rho+1) phi0_i.
```

Set `j = rho+1`. Then RUN118 yields exactly the required scale, because

```text
((rho+1)+1)*f*a = (rho+2)*f*a = J_N.
```

The resulting membership is the Fourier-integral premise consumed by `gaugeLe_Bmu_at_N`; the already-audited normalization exponent `floor(4*m*f*b)` then dominates its gauge exponent `3*m*f*b`. This keeps the same `q`, the same selected rows, every Padic place, every coprime MFoldTwist and every good datum. No arbitrary-column claim and no new class representatives are introduced.

Equivalently, the common-family supplier may expose the native level pullback submodule membership rather than an explicit `phi0_i`; either form must be preserved through row selection. The small-nonsplit branch still uses `gaugeLe_pow_jetCeil_smul`; the other-prime branch still uses `gaugeLe_one` with both `p != N` and `p != P.d`. Those branches are not changed by this gate.

## Executed evidence

No Lean/lake executable is available locally, so no kernel PASS is claimed. A local source/signature audit read the archived RUN118 file and checked all three exact anchors: declaration name, integral source hypothesis, and Fourier-power output. An exact natural-number regression checked

```text
((rho+1)+1)*f*a = (rho+2)*f*a
```

for `0 <= rho < 1000` and `1 <= f,a < 20`: 361000 cases, zero failures. This validates only the exponent bookkeeping, not the automorphic premise. RUN128 remains unverified until its actual status and compiler/graph artifacts exist.

## RESUME HERE

Inspect the actual RUN128 receipt when published. If it passes, extend the selected common-q tail supplier with the native level Fourier-preimage (or equivalent pullback-submodule) witness and thread that witness into the `p=N` branch of `H`; do not try to prove `H` for every arbitrary ramified column. Then replay the exact imported interface and audit terminal reachability before retiring any supplier.
