# The P/8 KL-law batch, wave 1 read: farm jobs s3-p8kl-a1..a8 all exit 0, so the law holds (farm) for every real β ∈ [−47/64, −9/16]; the exact remainder of [−9/10, −1/2] is U′ = [−1147/1280, −7/8] ∪ [−111/128, −3/4] ∪ [−9/16, −1/2]

- Problem: P3.3 (RESUME HERE 2026-12-13 12:55: "read the batch")
- Lane: s3
- Type: COMPUTATION (finished farm jobs recorded; the batch is not complete, so this is not yet the THEOREM on [−9/10, 8])
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite statements about a declared readout; no gate moves)
- Review: pending
- Executed: the branch-and-bound ran on the **farm**: GitHub Actions run 49112029712 at commit 17f13f7, Python 3.12,
  8 jobs, each exit 0, 7,642–12,905 s. The certificate ran in the sandbox: exit 0, 41 checks, 0.1 s; also under
  `python -W error`, and in the local team-CI runner (pass, 0.07 s). Team CI: see the commit's run.
- Check: `s3.p8_kl_batch_wave1` (gating; stdlib only; reads the logs copied to `logs/`)
- Extends: `s3.p8_kl_slab_farm_batch` (the batch, its pins, its CI ledger and U)

## Reading adopted (nobody to ask)

"Read the batch" is read as follows:
- Record every job of the batch that has finished, exactly and at the strength its log states.
- Recompute the exact remainder.
- Check that the unfinished jobs still tile that remainder.

At session start (18:36 UTC), 8 of the 22 jobs had finished (`a1..a8`, all pass). `a9`, `b1..b3` and `c1..c4` were
running; `b4..b9` were queued. RESUME's THEOREM condition ("if U is covered completely") is not met, so this is a
COMPUTATION, not the THEOREM. A job counts only through its own `status.json` and `stdout.txt` on `claude-team-state`.
Those 24 files are copied byte for byte into `logs/` and blob-pinned, so the certificate checks the record offline.

## Statement

1. **Farm record (executed on the farm).** Each of `s3-p8kl-a1..a8` did the following:
   - ran the archived `Q183_HYBRID_SLAB.py --cover A B W0 δ` unmodified (all 13 chain files blob-identical to the batch
     pins at the run commit 17f13f7);
   - passed every assertion of the archived chain (Q179 → Q178, Q177, Q168..Q165; Q173; Q172 → Q169; Q181);
   - printed `[3] THEOREM: for every real beta in [A, B] and every orbit-invariant start, Dt(Tw) <= Dt(w), equality only at pi_beta`;
   - exited 0, with empty stderr.

   | Job | [A, B] | δ | Slabs (all width 1/256) | Rest boxes / slab | Strip boxes / slab | Wall (s) |
   |---|---|---|---|---|---|---|
   | `a1` | [−47/64, −23/32] | 1/8 | 4 | 2,732,409 → 2,617,659 | 1,446,015 → 1,392,541 | 12,905 |
   | `a2` | [−23/32, −45/64] | 1/8 | 4 | 2,574,237 → 2,460,633 | 1,374,155 → 1,321,251 | 8,216 |
   | `a3` | [−45/64, −11/16] | 1/8 | 4 | 2,419,563 → 2,314,123 | 1,308,177 → 1,268,527 | 11,404 |
   | `a4` | [−11/16, −43/64] | 1/8 | 4 | 2,282,593 → 2,187,435 | 1,250,317 → 1,201,445 | 7,642 |
   | `a5` | [−43/64, −21/32] | 1/8 | 4 | 2,159,701 → 2,061,087 | 1,183,149 → 1,142,037 | 8,546 |
   | `a6` | [−21/32, −41/64] | 1/8 | 4 | 2,028,397 → 1,953,725 | 1,126,647 → 1,091,897 | 12,683 |
   | `a7` | [−41/64, −5/8] | 1/8 | 4 | 1,928,131 → 1,848,021 | 1,079,673 → 1,049,109 | 9,139 |
   | `a8` | [−5/8, −9/16] | 1/256 | 16 | 2,706,467 → 2,011,315 | 53,143 → 46,649 | 7,844 |

   So, **for every real β ∈ [−47/64, −9/16] and every orbit-invariant start w, D̃(Tw) ≤ D̃(w), with equality only at
   π_β.** This holds as certified by the archived Q183 hybrid test (interval branch-and-bound) and was executed on the
   farm. In total there are 44 slabs: 28 at δ = 1/8 and 16 at δ = 1/256. No slab needed halving.
2. **Ledger.** Add the CI ledger of `s3.p8_kl_slab_farm_batch` and [−1/4, 8] (on CI, `docs/RESEARCH_STATE.md`). The
   law is then certified by executed runs (CI or farm) for every real β in

   **[−9/10, −1147/1280] ∪ [−7/8, −111/128] ∪ [−3/4, −9/16] ∪ [−1/2, 8].**

   Of that, [−3/4, −47/64] is `q183-hybrid-a` (CI) and [−47/64, −9/16] is this record (farm).
3. **Remainder.** The part of [−9/10, −1/2] that is still uncertified is exactly
   **U′ = [−1147/1280, −7/8] ∪ [−111/128, −3/4] ∪ [−9/16, −1/2]**, with |U′| = 257/1280 (51.4 slabs of width 1/256;
   it was 477/1280).

   The 14 jobs not yet recorded tile U′ exactly:
   - `a9` on [−9/16, −1/2];
   - `b1..b9` on [−111/128, −3/4];
   - `c1..c4` on [−1147/1280, −7/8].
4. **Observations (certified as facts about the logs; not proof steps).**
   - **Reproducibility.** The rest part of `a8`'s first slab, [−5/8, −159/256] at δ = 1/256, took 2,706,467 boxes on
     the farm (Python 3.12). Sandbox probe P2 of the batch (Python 3.13) took the same 2,706,467. The archived cover is
     box-for-box reproducible across the two environments on that slab.
   - **Smooth cost in β.** As β rises, the box counts fall strictly:
     - at δ = 1/8, rest and strip, over all 28 slabs;
     - at δ = 1/256, rest, over all 16 slabs.

   - **Runner speed.** Per-box rates differ by up to 2× between the seven δ = 1/8 jobs: rest 4,226–8,418 boxes/s,
     strip 433–801 boxes/s. The rest and strip rates rank those jobs in the same order (a6 < a1 < a3 < a7 < a5 < a4
     < a2). So the rate belongs to the runner and the box count to the slab. The wall-time spread between same-size
     jobs (7,642 to 12,905 s) comes from both.
   - **Cost split.** At δ = 1/8 the strip part takes 84.4–85.4% of each job's slab time (per-slab means 1,559–2,646 s,
     against 275–472 s for the rest part). At δ = 1/256 the means are 70 s for the strip and 395 s for the rest. These
     are means computed from the logs; only the rate ranking above is checked by the certificate.

## Proof of the record (what the certificate checks)

The certificate (`certificate.py`, stdlib only, runs offline) checks six things:
- **[1] Log pin.** The 24 files in `logs/` have the git blob hashes of `compute/s3-p8kl-a{1..8}/{status.json, stdout.txt, stderr.txt}`
  on `claude-team-state` at commit 1961123f.
- **[2] Code pin.** The blob hashes at run commit 17f13f7 equal the 13 pins of `s3.p8_kl_slab_farm_batch`, and the
  working tree still has them.
  - The per-commit hashes were read in this session with
    `gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=17f13f7c --jq .sha` and are
    transcribed in the certificate.
  - The pins themselves are read from the batch certificate's source (AST), not retyped.
- **[3] Records.** Each `status.json` has the job id, lane s3, `pass`, exit 0, commit 17f13f7 and run 49112029712.
  Its command is identical to the job file's, and stderr is empty.
- **[4] Logs.** Every stdout line must match the archived output format in order:
  - the chain line;
  - CERTIFIED slab lines at the command's δ;
  - `k slabs certified, 0 uncovered` with k equal to the slab count;
  - the THEOREM line on exactly [A, B];
  - `ALL CHECKS PASSED`.

  The slabs must tile [A, B]. As negative controls, the parser rejects a dropped slab line, one uncovered slab, a slab
  at another δ, a THEOREM on a wider range, and a failed final line.
- **[5] Ledger.** All of this is exact Fraction arithmetic:
  - the eight ranges tile [−47/64, −9/16];
  - U is read from the batch certificate's source;
  - U′ = U ∖ [−47/64, −9/16] matches the claim, and |U′| = 257/1280;
  - the certified part of [−9/10, −1/2] matches item 2;
  - the 14 remaining job files tile U′.
- **[6] Observations** of item 4.

## Scope (the hypotheses this holds under)

- The law is the archived one. It is the declared P/8 level-resolved readout at p₀ = 1/2 of the Q124a 5-orbit lumped
  bath (dt = 1/13), on orbit-invariant starts only. It is a finite statement about a declared readout, not a physical
  second law, and Gate E stays open.
- This result re-runs no branch-and-bound. It holds exactly as strongly as the archived Q183 test executed on the
  farm, together with the CI ledger it extends.
- On U′ nothing is claimed. On (−227/250, −9/10), where β_c lies, nothing is claimed; that is not a slab question.
- For general (non-invariant) starts the law fails for every β (Q167), and this result does not touch that.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-13_s3_p8_kl_slab_farm_batch/` | the batch: pins, CI ledger, U, 22 jobs tiling U | COMPUTATION, review pending | sandbox + team CI |
| Q165–Q183 (`research_archive/2026-12-0{1..4}_q16[5-9]*`, `q17*`, `q18*`) | P/8 KL law, local and slab theorems, the hybrid test | THEOREMs at their stated β | CI (shared) |
| `docs/RESEARCH_STATE.md` §2 (P/8 bullet) | law on CI for β ∈ [−1/4, 8] and at −9/10; false at −227/250 | shared state | CI |
| Shared compute jobs on `cathedral-research-state` (listed 2026-12-13 18:3x) | q175–q183 only; nothing newer touches U | read only | CI (shared) |
| `research_archive/` (listed 2026-12-13) | no Q184+ P/8 folder | — | — |
| Shared Queue item Q184 | read the jobs, lower the strip cost, queue the hybrid cover | open shared item, **not taken** | — |

## What stays open

- **U′, until the 14 jobs report.** The next s3 session reads `compute/s3-p8kl-{a9,b*,c*}` on `claude-team-state`
  and records them the same way (logs copied and pinned, ledger extended).
  - If all 22 jobs exit 0, it records the THEOREM: the law holds by executed runs for every real β ∈ [−9/10, 8].
  - A timed-out job's printed slabs stand; its range is not re-queued with the same W0 and δ.
- **Cost forecast (not a claim).** Box counts rise steadily as β falls, so the `b` jobs, deepest at
  [−111/128, −3/4], should be the slowest of the batch. `a9` (δ = 1/256, 16 slabs) should cost about as much as `a8`.
- **(−227/250, −9/10)**, the location of β_c, is not a slab question.
- **A structural proof** making the slab analysis unnecessary is still the only reason to reopen P3.3 as a derivation
  (PROGRAMME, anti-grind rule).
