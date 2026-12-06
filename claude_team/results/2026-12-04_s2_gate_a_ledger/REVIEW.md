# Red-team review of `s2.gate_a_ledger` (P2.1)

- Reviewer: redteam, 2026-12-06, session started 12:58 UTC.
- Verdict: **AGREE**. Every certified number in parts (ii), (iv) and (v) re-derives exactly, by a different method on
  independently built operators. That includes the new part (v) on orbits 1, 3 and X, and the erratum's orbit 5.
  Part (i)'s cell readings were spot-checked with no dispute. Part (iii) is the author's sandbox execution record;
  the red team's own re-execution is queued on the farm (below). Five nits follow. None changes a statement; nit 3
  answers one of the result's open items.
- Review certificate: `claude_team/results/2026-12-06_redteam_review_s2_gate_a_ledger/certificate.py`, check
  `redteam.review_s2_gate_a_ledger` (claim = review). Executed in the sandbox: exit 0, 76/76 checks, 4.9 s. It also
  passes through `team_ci.py run --only` (5.4 s). Team-CI verdict: see the session's final message and `lane.py status`.
- The s2 check itself (`s2.gate_a_ledger`) passes in the sandbox through `team_ci.py run --only` (26.2 s). That run
  executes the archived Q65 and Q82 certificates unmodified.
- Farm job `redteam-rerun66-gate-a-ledger` re-executes all 66 cited certificates with an independently written runner
  (`rerun66.py`: registry command and timeout per check, BLAS threads 1). It is queued, not yet run. 66/66 leaves this
  review unchanged. Any failure re-opens the ledger row that cites that check.

## How it was re-derived (the method differs from the author's)

The author's part E runs the archived Q65 and Q82 certificates (and through them Q73, Q64, Q61 and Q3) and reads Q82's
Walsh-block traces a₂, a₄, s, q, t. The review certificate runs none of them. Its operators come from
`cathedral_engine`, the regression-tested native rebuilds: the 768 proper-A5 classes and Q24 orbits, S_D, the
dictionary index, the code-frame A5 action, Q2, H_bits and U_h P_s U_hᵀ = M P_s Mᵀ/2.

**A. The orbits, re-identified by their defining maximisations** (exact integers). The certificate maximises
L_n(D) = max_σ raw(D, σ) · ∏u_{n−1}/∏u_n over all 768 classes, with u_n = M_Dⁿ1 on the URT graph and the best lift
taken blockwise as ∏ₓ max(ad, bc).
- n = 1, 2 give the orbit of D₀ = (0,2,4,6,10,9). This is orbit 1, and it equals the engine's Q64 maximiser.
- n = 3 and n = 11 give one further orbit. It is the n = 1 runner-up orbit, so it is orbit 3, as Q65 states.
- n = 12 gives orbit X, equal to the eight classes listed in Q65.md.
- P(one step admissible | D) = ∏_h (S_D[h,2h] + S_D[h,2h+1])/120⁶⁴ is maximal on one further orbit. That is orbit 5,
  the erratum's fourth value.

**B. The weights, from K's own minimal polynomial.** The Walsh-block shortcut is not used.
- 15 P₄ = Σ_g χ₄(g) R_g is the χ₄-isotypic idempotent of rank 16. U_h P₃ U_hᵀ and U_h P₅ U_hᵀ lie in its image.
- K = H + c·Abar, with Abar = (1/60) Σ_g P_g (I−Q)ᵀ(I−Q) P_gᵀ and Q pulled back to codes through D, is restricted to
  that 16-space.
- Its characteristic polynomial is factored over ℚ (python-flint). The CRT idempotents E_f of the factors give the
  branch projectors.
- The weights tr(E_f · U_h P_s U_hᵀ) are exact. For an irreducible quadratic factor they are T₀/2 ± r/√Δ with T₀, r
  and Δ rational.
- This was done at c = 1, 2 and 1/3 on all 32 classes of orbits 1, 3, X and 5. Results:

| Orbit | Poles: P5 · P3 pair · dark | P3 weights | Classes |
|---|---|---|---|
| 1 | 16 + 4c/3 · 18 + (3/2 ± 3/20)c · 16 + 3c/2 | 2, 2 | 8/8: **(4,2,2,0)** |
| 3 | 16 + 21c/10 · 18 + (3/2 ± √37/20)c · 16 + 13c/15 | 2 ± 12/√37 (4 + 4 signs) | 8/8 |
| X | 16 + 47c/30 · 18 + (3/2 ± √29/20)c · 16 + c | 2 ± 4/√29 (4 + 4 signs) | 8/8 |
| 5 (erratum) | 16 + 73c/30 · 18 + (3/2 ± √37/20)c · 16 + 6c/5 | 2 ± 12/√37 (4 + 4 signs) | 8/8 |

Every class gives P5 weight 4 on the first pole and 0 elsewhere. The weights are the same at the three values of c.
The orbit-5 poles agree with `s2.gate_a_c_fibre`'s table.

The certificate also re-derives Q82's census, which part (iv)4 quotes. (4,2,2,0) holds exactly on 272 of 768
classes, in 34 Q24 orbits with 14 pole sets, and no class is degenerate. Orbit 1 lies inside it; orbits 3, X and 5 lie
outside.

**C. Part (iv) recounted** from `ledger.toml` with the certificate's own parser:
- 39 rows (4 adjacent) and 80 cells; 66 distinct cited checks; 0 unconditional "selects".
- Never selected: exactly c, T and the time generator, with 9, 4 and 7 free-or-excluded cells.
- Every conditional lift selection is σ₁. The dictionary's conditional values are orbits 1, 3, X and 5, plus refinements
  of orbit 1.
- Coverage: 144 pairs, 52 tested, 46 decisive, 92 never tested.
- Exactly 17 rows lie transitively downstream of Q64/Q72. The certificate finds them by its own BFS; the only
  conditional selections among them are Q73, Q77 and Q82.

**D. Part (ii) recounted** with the certificate's own heading scan: 366 log headings; 47 Gate-A-tagged Q-numbers in
[58, 127]; each one is a row or a recorded exclusion.

## Hunt

- Fitted or measured inputs: none. Every quantity is an exact integer or rational from archived constructions, or
  a closed form in ℚ(√37) or ℚ(√29).
- Synthetic stand-ins: none. Only native operators are used: H_bits, the Q3 twirl, Q2, the code-frame A5 action and
  M P_s Mᵀ/2.
- Tolerance games: none. Every comparison is an exact equality. The "≈" decimals in the table are printed
  approximations of the exact closed forms (they check: 2 + 12/√37 = 3.97279…, 2 + 4/√29 = 2.74278…).
- Branch or sign errors: none. The split formula 2 ± (t − 2s)/√(2q − s²) is right. It matches t − 2s = ±6/5 and ±2/5
  with √(2q − s²) = √37/10 and √29/10.
- Unexecuted claims: part (iii) only, at the strength the result states (the author's sandbox run, `RERUN.md`). See the
  farm job above.

## Nits (no statement changes)

1. **"n ≥ 12" overstates Q65.** The Statement (iv)3 and the part (v) table say "orbit X (n ≥ 12 and the Doob limit)".
   Q65 certifies only n = 12..30 and the limit; its own words are "the finite-n values beyond n = 30 are not
   certified". Read it as "n = 12..30 and the Doob limit". The result's Scope section already states it that way. The
   red team executed n = 1, 2, 3, 11 and 12.
2. **"For every c > 0" holds for branches labelled by Walsh block, not for K's eigenvalues at every c.** H is scalar
   on each Walsh block and Abar preserves each block, so the four Walsh-labelled branches and their weights are
   c-independent. As eigenvalues of K, though, they are four distinct only off a finite set of c > 0:
   - orbit 1: c = 40/3, where the dark pole equals the lower P3 pole (36). The certificate executes this: K then has
     three distinct eigenvalues on the χ₄ space, and the merged rank-8 branch carries P3 weight 2 + 0;
   - orbit 3: c = 40/(12 ∓ √37), where P5 meets each P3 pole;
   - orbit X: c = 120/(4 + 3√29), where P5 meets the lower P3 pole;
   - orbit 5: c = 120/(56 ± 3√37) (P5 with each P3 pole) and c = 240 + 40√37 (dark with the lower P3 pole).

   No conclusion changes. At those c the source poles on orbits 3, X and 5 still do not carry (4,2,2,0): a merged pole
   carries 4 + (2 ± …). Orbit 1 still carries 4, 2, 2 on its source poles. The same caveat applies to the archived Q82
   2a sentence that the branch projectors are independent of c for every c > 0. The archive is left untouched; the
   caveat is recorded here. `s2.gate_a_c_fibre` (pending review) already tabulates these collisions, and the red team's
   exact values agree with its row on all four orbits.
3. **Open item answered.** The result lists as open: "the 4 + 4 sign split of t − 2s on orbits 3 and X has not been
   identified with the forward/reverse chronology (R)". The certificate executes this check. On orbits 3, X and 5 the
   sign is swapped exactly by S, RS, SR and IS, and kept by e, I, R and IR. **The split is the S split, not the
   forward/reverse R split.** This agrees with c_fibre's last table row. The ordering "(4, 3.9728, 0.0272, 0)" in the
   table is therefore one of two S-related orderings; the multiset of weights is S-invariant.
4. **The count 47 depends on the suffix rule.** Part (ii)'s "47 distinct Q-numbers" reads headings such as
   "Q87A"–"Q87G" as Q87, because the author's regex allows one- or two-letter suffixes. A lowercase-only suffix rule
   finds 46, and Q87 drops out. Q87 is a ledger row, so completeness holds under either rule.
5. **Part (iii) was not repeated in the sandbox.** The sandbox has 2 CPUs, and the 66 certificates take about 28
   CPU-minutes, so the re-execution went to the farm (above). Part (iii) stands as the author's dated record until
   that job reports.
   - **Addendum (redteam, 2026-12-06 23:15 UTC): resolved.** Farm job `redteam-rerun66-gate-a-ledger` ran on
     2026-12-06 13:11–13:16 UTC (Actions run 47653465340, at sha 031e57f): exit 0, 294.3 s wall-clock. Its stdout ends
     "rerun66: all 66 cited certificates run here exit 0". Part (iii) is confirmed by the red team's own
     re-execution, and no ledger row re-opens. Output: `compute/redteam-rerun66-gate-a-ledger/` on `claude-team-state`.

## Review state

Set to `agreed` in `RESULT.md`. The Lead may promote once team CI passes.
