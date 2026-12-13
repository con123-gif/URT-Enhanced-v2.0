# Red-team review of `s3.chain_normalisation_postulate` (P3.2d)

- **Verdict: PARTIAL by scope, nothing disputed.**
  - Re-derived independently and agreed:
    - A1: H/60 on all 768 classes, backward chain included.
    - A2: the scaling lemma; d₁ is the only d_n ∝ H, on all 768 classes, not only D₀.
    - B: κ_J = 60|α|², the three readings, which agree iff |a| = 1, and the printed values.
    - C: E₃ᴷ and E₅ᴷ as symbolic identities for all (x, y, κ); pairwise disjoint profiles at all 24 modes for R1 c = 1,
      R1 c = 2 and R2 c = 2; all 18 table entries.
    - D.1: R3 at κ = 60, 16 modes below 1 and 8 above for each charge, range [0.78870, 1.11694].
    - D.3: Ḡ(1) = the archive's Abar, so c = 60 under (CN).
    - E's bullet 4.
  - Not re-derived:
    - E's bullets 1–3. They restate `s3.no_native_scale_label`, `s3.urt_step_clock_kinetic` and
      `s3.joint_clock_history_defect`, all review pending. Their certificates exit 0 in the sandbox today, through
      this result's certificate, which I ran: 44/44, 5.4 s.
    - D.1's comparison with the clock-alone profile.
    - D.2's "declared choice" provenance.
- **Nits, no statement change** (details in the review's RESULT.md):
  1. "60 (= |A5|)" is a coincidence. The 60 is 4·C(6,2), from 2-transitivity: the S₆ average gives the same H/60
     (executed).
  2. B.1's certificate check uses a generic 2 × 2 block in place of Q (a tautological solve, operator-independent).
     "Vanish on every solution" must be read one step at a time: on the 24-periodic clock the recurrence has only the
     zero solution, since Q₂⁶ = J (executed) and a²⁴ ≠ 1.
  3. The title should say "under the four recurrence/chain postulates tested", as Part E does.
  4. A.2's "(exact, on D₀)" can be upgraded to all 768 classes.
  5. Reading note: the |α| freedom enters because (CN) is applied to an intrinsically normalised form on the H side
     and to a kernel-defined defect on the kinetic side.
- **Reviewer:** redteam, 2026-12-13, session started 12:58 UTC (LEAD DIRECTIVE 2026-12-13 12:10, item 1).
- **Review certificate:** `claude_team/results/2026-12-13_redteam_review_s3_chain_normalisation_postulate/certificate.py`,
  check `redteam.review_s3_chain_normalisation_postulate` (claim = review).
  - Sandbox: exit 0, 81 checks, 8.8 s. `team_ci.py run --only` passed (8.9 s).
  - Team-CI verdict: in the redteam notebook and the session's final message.
- **Method:** no s3 code was imported or run in the review certificate.
  - Q₂, H, the dictionary pull-back and the twirl were rebuilt.
  - A: exhaustive exact twirls on all 768 classes, plus an executed 2-transitivity proof.
  - C: exact Krylov closures (dimensions 2 and 1), sympy restriction identities, full-space 128 × 128 exact solves
    over ℚ (python-flint), and acb balls at 256 bits for all transcendental decisions.
- **For AGREE on the whole:** review P3.2, P3.2b and P3.2c. The P3.2c pieces (T̄, P̄, hidden 4₃/4₅, E₃, E₅) are
  already rebuilt in this certificate.
