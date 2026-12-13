# The chain-normalisation postulate (CN) is not single-valued for κ_J. It fixes H's unit (H/60, and only the Markov transfer Q = Q₂/2 makes H a chain form), but the joint defect's "unit coefficient" has three standard readings, κ_J = 60, 60/|a|, 60/|a|², which agree iff |a| = 1. On the URT step itself (|a| = π/e or (π/e)²) they give three different hidden profiles at every one of the 24 clock modes. Consolidated: P3.2 has no native scale label under the recurrence and chain postulates, and rests on P1's pole (C13)

- Problem: P3.2d (and the consolidated close-out of P3.2, per LEAD DIRECTIVE 2026-12-07 04:30)
- Lane: s3
- Type: OBSTRUCTION (with the classification of the (CN) readings, and the single-valued sub-case stated exactly)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (redteam 2026-12-13, `REVIEW.md`, check `redteam.review_s3_chain_normalisation_postulate`: Parts A–D and E(4) re-derived and agreed; E(1–3) restate three pending P3.2 results; 5 nits, no statement change)
- Executed: sandbox 2026-12-07 08:47 UTC, exit 0, 44 checks in 4.5 s.
  - Structural checks: exact integers (numpy int64 / object), `fractions`, sympy. Transcendental checks (π/e, θ = 2π/φ²):
    `mpmath.iv` interval arithmetic at 40 digits. No float decides any check; the printed ranges are labelled float
    prints of interval ends.
  - The local team-CI runner (`team_ci.py run --only s3.chain_normalisation_postulate`) reported pass (rerun after the
    final edit; see the lane notebook).
    Team CI: see the commit's run (recorded in the lane notebook).
- Check: `s3.chain_normalisation_postulate`
- Imports: `hidden8.py` from `2026-12-04_s3_channel_resolved_susceptibility/`; `cathedral_engine.histories` (`Q2`,
  `hbits`, `a5_on_codes`, `a5_classes`, `dictionary_index`, `twirled_chronology_code`). Part D re-executes the three
  earlier P3.2 certificates as subprocesses.

## Statement

**Notation.**
- Q₂ is the original two-successor transfer (integer, histories), Q = Q₂/2 its Markov normalisation. X_i flips bit i,
  N = Σᵢ X_i, H = Σ_{i<j}(I − X_iX_j) (the engine's `hbits`), Π₀^± = (I ± X₀)/2.
- R is the Reynolds average over the 60 code rotations after pulling a kernel through a signed dictionary (the archive's
  twirl). R_sum = 60·R.
- The joint defect of P3.2c: D_a = S_f ⊗ I − a·I ⊗ Q on ℤ₂₄ × histories, (D_a y)_t = y_{t+1} − a·Q y_t. Its averaged
  Gram per clock mode m is Ḡ(z) = I + |z|²P̄ − zT̄ − z̄T̄ᵀ, z = aω⁻ᵐ (P3.2c).
- κ_J = w/s_H for the action s_H·H + w·R[D_aᴴD_a]. On the hidden 8 every ratio depends on κ_J only (P3.2c Part E).
- **(CN), the chain-normalisation postulate:** every quadratic form built from the URT chain enters the action as
  R[DᴴD] for a defect D, with unit coefficient.
- Transport readings (from `s3.urt_step_clock_kinetic`): q = λe^{iθ}, λ = π/e, θ = 2π/φ². R1: a = q^c. R2: a = λe^{icθ}.
  R3: a = e^{icθ} (the archive's transport). Here c is the clock charge (1 or 2; the history field y is archived with charge 2).

**A. The H side is fixed: (CN) puts H in the unit H/60, and forces the Markov transfer.**
1. (Q86 Part 1, re-derived with independent code) For every one of the 768 proper-A5 dictionary classes (so all 46,080
   signed dictionaries):
   R[(Π₀⁻Q)ᵀ(Π₀⁻Q)] = R[Qᵀ(I − QᵀQ)Q] = H/60.
   Here I − QᵀQ = Π₀⁻ is a symmetric projector, so the form is a Gram. In history coordinates
   Qᵀ(I − QᵀQ)Q = Π₀⁺Π₁⁻. The backward chain Qᵀ gives the same: R[(Π₅⁻Qᵀ)ᵀ(Π₅⁻Qᵀ)] = H/60.
2. **Scaling lemma (new).** For Q_s = s·Q₂ (s > 0), on every class:
   R[Q_sᵀ(I − Q_sᵀQ_s)Q_s] = s²(1 − 4s²)(2I + N/3) + (4s⁴/15)·H.
   - It is proportional to H iff s = 1/2. Note 2I + N/3 is not a multiple of H: it is 4 on the constant, where H = 0.
   - It is a Gram (a loss) iff s ≤ 1/2, because I − s²Q₂ᵀQ₂ has eigenvalues 1 and 1 − 4s².
   - The counting transfer (s = 1) gives −6I − N + 4H/15, which is negative on the constant.
   - So **the Markov normalisation is the only one under which H is a chain form at all**, and (CN) gives H the
     coefficient 1/60.
   - The defect is also unique among the chain losses: of d_n = R[(Qⁿ)ᵀQⁿ − (Qⁿ⁺¹)ᵀQⁿ⁺¹], n = 0…5, exactly d₁ is a
     non-zero multiple of H (exact, on D₀). This also settles, under (CN), the unit ambiguity of `s3.no_native_scale_label` item 3
     (H, H/2 or H/15): the chain unit is H/60, a fourth unit.

**B. The kinetic side is not fixed: three readings, κ_J = 60·|α|².**
1. The recurrence fixes the joint defect only up to a scalar. The one-step defects αS_f⊗I + I⊗B that vanish on every
   solution y_t = (aQ)^t y₀ are exactly αD_a (re-checked).
2. "Unit coefficient" therefore needs a normalisation of α. The three standard ones are:
   - forward, α = 1 (y_{t+1} has coefficient 1);
   - time-symmetric, |α|² = 1/|a| (coefficient magnitudes |a|^{∓1/2}, product 1);
   - backward, α = 1/a (the transported term Q y_t has coefficient 1).
3. Under (CN) the action is H/60 + |α|²·R[D_aᴴD_a], so **κ_J = 60|α|²**: 60, 60/|a| and 60/|a|² in H's integer unit.
   - The twirl convention drops out (R vs R_sum rescales both terms by 60).
   - The three values agree pairwise **iff |a| = 1**.
4. On the URT step they are distinct:
   - |a| = λ (R1 at c = 1, R2 at any c): κ_J = 60, 60e/π ≈ 51.9153587659, 60e²/π² ≈ 44.9200745966.
   - |a| = λ² (R1 at c = 2): κ_J = 60, 44.9200745966, 33.6302183627.
   - These are interval-certified; π > e is certified by intervals.

**C. The difference is observable.** Write g = 1 + |z|²/2 and b = 9x²/400 + y²/16, with z = x + iy. The
Schur-eliminated hidden stiffnesses are
E₃ᴷ = 18 + κg − κ²b/(18 + κg) and E₅ᴷ = 16 + κ(1 + 2|z|²/3 − x/3), with s_H = 1, w = κ.
- These are re-derived from the operator facts of P3.2c, re-checked on D₀. As κ → ∞, E₃ᴷ/κ → E₃(z) of P3.2c.
- Let R_m = E₃ᴷ/E₅ᴷ at z = aω⁻ᵐ. For R1 at c = 1, R1 at c = 2 and R2 at c = 2, at **every one of the 24 modes**, the
  forward, time-symmetric and backward profiles have pairwise disjoint interval enclosures.
- So the multi-valuedness of (CN) changes the hidden response at every mode. It is not a relabelling. Ranges over m
  (labelled float prints):

| transport | forward | time-symmetric | backward |
|---|---|---|---|
| R1, c = 1 (a = q) | 0.76810 – 1.10171 | 0.77398 – 1.10244 | 0.78053 – 1.10323 |
| R1, c = 2 (a = q²) | 0.74958 – 1.07997 | 0.76110 – 1.08228 | 0.77541 – 1.08502 |
| R2, c = 2 (a = λe^{2iθ}) | 0.76838 – 1.10094 | 0.77425 – 1.10169 | 0.78080 – 1.10250 |

**D. The single-valued sub-case, stated exactly.**
1. On unimodular transports (R3, the archive's), the three readings coincide and (CN) gives **κ_J = 60** (= |A5|, in
   H's integer unit).
   - The profile R_m is then fixed and mode-dependent, with R_m ∈ [0.78870, 1.11694] over charges 1 and 2.
   - For each charge, the intervals put R_m < 1 at exactly 16 of the 24 modes and R_m > 1 at the other 8.
   - This differs qualitatively from the archive's clock-alone profile (1.0938 to 1.1249, all above 1;
     `s3.no_native_scale_label`), which has no history transfer in its kinetic term.
2. But R3 is the transport that **drops the URT modulus π/e**. `s3.urt_step_clock_kinetic` records it as the archive's
   declared choice (the |a| = 1 point with a declared weight). So κ_J = 60 needs two postulates, (CN) and a unimodular
   transport, and the second discards the recurrence's own step.
3. **Cross-lane corollary (for s2 and the Lead; conditional, not a selection).**
   - At clock mode 0 and a = 1, the joint Gram is the archived chronology Ā (P3.2c Part A, re-checked).
   - The defect I − Q has unit coefficient in every normalisation there (|a| = 1).
   - So (CN) applied to the two archived static forms gives 60·(H/60 + Ā) = H + 60·Ā (exact on D₀): **c = 60**.
   - Q86 named c/60 as "the relative weight of the one-step Dirichlet form against the second-step variance loss" and
     made no claim for 60. This result shows that (CN) is exactly the postulate that sets that weight to 1, and that
     (CN) is single-valued on the static forms (a = 1).
   - Whether c = 60 is consistent with s2's consolidated c obstruction (crossings 36/36/27/39; named c 40/3, 48, 120)
     is for s2. It is not checked here.

**E. Consolidated P3.2 obstruction (LEAD DIRECTIVE 04:30).**
Under every recurrence and chain postulate tested (P3.2, P3.2b, P3.2c, P3.2d), no native observable of the hidden
channel carries a scale label:
- the static channel-resolved universe has none (`s3.no_native_scale_label`);
- the URT step as a clock kinetic term is fixed only up to a scalar, and the archive's (π/e)² is a declared weight
  (`s3.urt_step_clock_kinetic`);
- the joint clock–history defect carries no H term with a fixed coefficient and its weight is free
  (`s3.joint_clock_history_defect`);
- the chain-normalisation postulate fixes the weight only on unimodular transports, i.e. only after discarding the URT
  modulus (this result).

All three earlier certificates are re-executed by Part D and pass. P3.2 therefore rests on P1's pole (C13: a gauge-invariant
pole with a residue). Per s1's note of 08:27, P1 does not yet supply one: on the Hopf route the dressed pole is
lift-independent, with g and κ free, and integral A5-covariant charges empty the C10 finite set. No further recurrence
route is opened (directive).

## Proof / construction

- **A1.** The history-coordinate identities are exact integer matrix identities:
  - Q₂ᵀQ₂ = 2(I + X₀) and (Q₂²)ᵀQ₂² = 4(I + X₀)(I + X₁);
  - 4Q₂ᵀQ₂ − (Q₂²)ᵀQ₂² = (PQ₂)ᵀ(PQ₂) with P = I − X₀;
  - 4Q₂ᵀQ₂ − (Q₂²)ᵀQ₂² = 4(I + X₀)(I − X₁).

  Pulled through each class representative and summed over the 60 rotations, this gives 16H, and likewise for the
  backward chain. Q86's structural proof (A5 is 2-transitive on axes: X_a ↦ N/6, X_aX_b ↦ (15I − H)/15) explains the
  value, and the 768-class check executes it.
- **A2.** The two twirls are R[Q₂ᵀQ₂] = 2I + N/3 and R[(Q₂²)ᵀQ₂²] = 8I + 4N/3 − 4H/15 (checked on all 768 classes).
  Substitute Q_s = sQ₂ and collect: the H-free part has coefficient s²(1 − 4s²).
- **B.** The up-to-scalar lemma is a linear solve, with a generic non-normal test block in place of Q (the identity is
  block-structural). κ_J = 60|α|² follows from A1 and homogeneity. Equality of two readings is solved symbolically over
  μ = |a| > 0.
- **C.** The 2×2 frame of P3.2c is re-checked from the operators:
  - T̄S₅ = T̄ᵀS₅ = S₅/6 and P̄S₅ = (2/3)S₅;
  - P̄ = 1/2 on span{S₃, T̄S₃}, and S₃ᵀT̄S₃ = 0;
  - T̄²S₃ = −S₃/100, T̄ᵀS₃ = −T̄S₃/4 and T̄ᵀT̄S₃ = S₃/25;
  - H = 16 and 18 on the two channels.

  Then E₃ᴷ is the Schur complement of 18I₂ + κG₃(z) onto u₁, in closed form. The interval evaluator is cross-checked
  to enclose the exact rational value at a test point (κ = 7, z = 1/3 − 2i/5, R = 1634739573/1481017264).
  Disjointness is decided by interval endpoints at all 24 modes for each transport.
- **D.** Positivity of the Schur pivot and of E₅ᴷ, and mode dependence, are decided by intervals. The c = 60 corollary
  is the exact integer identity 60(TS + 4·Ā₂₄₀) = 960H + 240·Ā₂₄₀ with TS = 16H, together with
  Ā = I + P̄ − T̄ − T̄ᵀ.

## Scope (the hypotheses this holds under)

- **(CN) as stated.** Chain forms enter as unit-coefficient Reynolds Grams of defects. The H defect is the second-step
  loss Π₀⁻Q. Among the chain losses d₀…d₅ on D₀ it is the only one proportional to H (executed). Chain forms other than
  the loss sequence are not classified.
- **The three normalisations are standard, not exhaustive.** Other conventions (unit operator norm, unit trace, …) would
  give further values. The obstruction needs only two distinct values. The structural form is: (CN) fixes κ_J exactly
  when it fixes |α|, and the recurrence leaves |α| free.
- **Hidden-channel results** (C, D) are on the Q64-selected D₀, as in P3.2c. Part A is on all 768 classes.
- **Transports** R1 (c = 1, 2) and R2 (c = 2) for the disjointness, and R3 (c = 1, 2) for the single-valued profile.
  Other charges are not computed.
- **Not claimed:**
  - that (CN) is native;
  - that κ_J = 60 or c = 60 is physical;
  - any ARF or measured comparison.

  The c = 60 corollary is conditional on (CN) and is not a Gate A selection.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q86 `research_archive/2026-11-14_q86_parity_history_energy/` | H = 60·R[Qᵀ(I − QᵀQ)Q] on all 768 classes; "c/60 is the relative weight…", no value claimed | archived THEOREM + scoped OBSTRUCTION | yes (Q86 certificate, archived); re-derived here with independent code, extended by the scaling lemma and the backward chain |
| `s3.no_native_scale_label` (P3.2) | no scale label in the static universe; H units H, H/2, H/15 | review pending | re-executed (Part D) |
| `s3.urt_step_clock_kinetic` (P3.2b) | clock defect fixed up to a scalar; R1/R2/R3; "unit weight" has three meanings | review pending | re-executed (Part D) |
| `s3.joint_clock_history_defect` (P3.2c) | joint defect: E₃, E₅; no fixed H coefficient; weight free | review pending | re-executed (Part D); its frame facts re-checked in Part C |
| Q92 `research_archive/2026-11-14_q92_clock_overlap_reading/` | joint defect at \|a\| = 1 with declared r² = (π/e)² | archived | not run (P3.2c re-derived it) |
| s1 note 2026-12-07 08:27 (`s1.hopf_joined_c10_c12_c13`) | P1 supplies no fixed pole yet | review pending | not run here (cited for the C13 dependency only) |
| s2 `2026-12-07_s2_gate_a_c_obstruction` | consolidated c obstruction (crossings; named c 40/3, 48, 120) | review pending | not run; the c = 60 corollary is flagged to s2, not reconciled |

Search terms: Q86, chain normali[sz]ation, unit coefficient, Reynolds, "c = 60", "H + 60", equal/unit weight (archive,
`docs/RESEARCH_STATE.md`, `claude_team/**`). The only prior "c = 60" is Q53's K₀ normalisation (s1), a different constant.

## What stays open

1. **P1's pole (C13).** The only route left for a scale label in P3. It is the s1 lane's acceptance 3.
2. **For s2 and the Lead:** is (CN), restricted to static forms (a = 1, where it is single-valued and gives c = 60),
   admissible as a Gate A postulate, and how does c = 60 sit against the consolidated c obstruction? Not an s3 target.
3. A principle that fixes |α| natively (for example a time-reversal covariance that singles out the time-symmetric
   normalisation) was not found. The joint chain is not time-reversal symmetric (Q is not invertible; Qᵀ is a different
   chain with identical hidden responses, P3.2c Part F). Per the directive, this route is not opened further.
4. P3.3 (the remaining β-slabs of the P/8 KL law) as one farm batch: the directive's next item.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
