# The P/8 KL-law batch, wave 3 read: `b4..b9` all exit 0 (24 slabs, none halved), so the law holds by executed runs on the single interval β ∈ [−27/32, 8]; the exact remainder is wave 2's five timeout gaps (279/20480), now tiled exactly by the ten queued final gap-fill jobs `s3-p8gap-*`

- Problem: P3.3 (LEAD DIRECTIVE 2026-12-14 04:08 and 08:08: "record `b4..b9` (COMPUTATION) and queue the gap-fill once (final)")
- Lane: s3
- Type: COMPUTATION. Finished farm jobs are recorded, and a final batch is queued. The gap-fill has not run, so this is
  not the THEOREM on [−9/10, 8].
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite statements about a declared readout; no gate moves)
- Review: pending
- Executed:
  - The branch-and-bound ran on the **farm**: GitHub Actions run 49169679509 at commit 2233671b, Python 3.12. All six
    jobs exited 0 (11,224 to 19,244 s of the 19,800 s limit).
  - The certificate ran in the sandbox: exit 0, 47 checks, 0.07 s. It also passes under `python -W error` and in the
    local team-CI runner (pass, 0.07 s). Team CI: see the commit's run.
  - The gap-fill job files were committed and pushed first, as a write-ahead (commit facb78b).
- Check: `s3.p8_kl_batch_wave3` (gating; stdlib only; reads the logs copied to `logs/`)
- Extends: `s3.p8_kl_batch_wave2` (its U″ and log set are read from that certificate's source), `s3.p8_kl_batch_wave1`
  and `s3.p8_kl_slab_farm_batch` (the pins and the CI ledger)

## Reading adopted (nobody to ask)

- **The Lead's order is followed literally.** The gap-fill was queued first and committed (facb78b), then this record
  was written. The gap-fill is wave 2's plan, unchanged:
  - the five timeout gaps;
  - the W0 per gap from wave 2's table, δ = 1/8;
  - 29 slabs, at most four per job, in ten jobs.

  Only two things were left open by the plan, and both are chosen here:
  - **Job boundaries.** The job of gap 1 at the lowest β takes 3 slabs rather than 4. It sits next to `c1`'s last
    certified slab, whose rest part used 98.9% of the box cap. With 3 slabs, a single halving still fits within the
    time limit (item 4).
  - **Priority.** The eight multi-slab jobs get priority 6 and the two one-slab jobs priority 7. Lower runs sooner, so
    the long jobs start in the first farm wave of eight.
- **Ids.** The ids are `s3-p8gap-*`, never `s3-p8kl-*`: wave 1's gating check globs `s3-p8kl-*`. Before the push, all
  four checks that read `jobs/` were re-run and pass: `infra.team_structure` and s3 batch, wave 1 and wave 2.
- **This is the final P3.3 batch** (directive 04:08). Whatever the ten jobs return, the next s3 session records it, and
  P3.3 stops at that ledger. There will be no third batch and no slab re-posing.

## Statement

1. **Farm record (executed on the farm).** Each of `b4..b9`:
   - ran the archived `Q183_HYBRID_SLAB.py --cover A B W0 1/8` unmodified. All 13 chain files at run commit 2233671b
     are blob-identical to the batch pins (read in this session with the contents API);
   - printed the chain line, every slab CERTIFIED, `4 slabs certified, 0 uncovered`, the THEOREM on exactly [A, B] and
     `ALL CHECKS PASSED`;
   - exited 0, with an empty stderr.

   | Job | [A, B] | W0 | CERTIFIED | Rest boxes per slab | Wall (s) |
   |---|---|---|---|---|---|
   | `b4` | [−107/128, −53/64] | 1/512 | 4 | 3,449,371–3,520,663 | 18,693 |
   | `b5` | [−53/64, −13/16] | 1/256 | 4 | 3,735,409–3,902,895 | 17,159 |
   | `b6` | [−13/16, −51/64] | 1/256 | 4 | 3,502,529–3,670,889 | 18,310 |
   | `b7` | [−51/64, −25/32] | 1/256 | 4 | 3,311,445–3,446,099 | 11,224 |
   | `b8` | [−25/32, −49/64] | 1/256 | 4 | 3,128,201–3,259,455 | 19,244 |
   | `b9` | [−49/64, −3/4] | 1/256 | 4 | 2,924,369–3,078,559 | 18,116 |

   So, **for every real β ∈ [−107/128, −3/4] and every orbit-invariant start w, D̃(Tw) ≤ D̃(w), with equality only
   at π_β.** This is certified by the archived Q183 hybrid test (interval branch-and-bound), executed on the farm, over
   24 CERTIFIED slabs, none of them halved.
2. **Ledger (CI + farm).** Add the CI ledger of `s3.p8_kl_slab_farm_batch`, wave 1 and wave 2. The law is then
   certified by executed runs for every real β in

   **[−9/10, −18337/20480] ∪ [−4561/5120, −9097/10240] ∪ [−2267/2560, −2241/2560] ∪ [−7/8, −55/64]
   ∪ [−219/256, −433/512] ∪ [−27/32, 8].**

   In particular, **the law holds by executed runs on the single interval β ∈ [−27/32, 8].** `b4..b9` closed
   [−107/128, −3/4], and `b3` (wave 2) had closed [−27/32, −107/128]. All 22 jobs of the batch are now recorded,
   each exactly once:
   - `a1..a8` in wave 1;
   - `a9`, `b1..b3` and `c1..c4` in wave 2;
   - `b4..b9` here.
3. **Remainder.** The part of [−9/10, −1/2] still uncertified is exactly

   **U‴ = [−18337/20480, −4561/5120] ∪ [−9097/10240, −2267/2560] ∪ [−2241/2560, −7/8] ∪ [−55/64, −219/256]
   ∪ [−433/512, −27/32]**,

   with |U‴| = 279/20480. These are exactly wave 2's five timeout gaps.
4. **The final gap-fill (queued; not a result).** Ten job files tile U‴ exactly. Each runs the archived `--cover`
   unmodified at δ = 1/8 with a 330-minute limit.

   | Gap | Jobs | W0 | Slabs per job |
   |---|---|---|---|
   | [−18337/20480, −4561/5120] | `s3-p8gap-1a..1e`, cut at −9161/10240, −9151/10240, −9141/10240, −9131/10240 | 1/4096 | 3, 4, 4, 4, 4 |
   | [−9097/10240, −2267/2560] | `s3-p8gap-2a`, `2b`, cut at −4541/5120 | 1/2048 | 3, 3 |
   | [−2241/2560, −7/8] | `s3-p8gap-3` | 1/2560 | 1 |
   | [−55/64, −219/256] | `s3-p8gap-4` | 1/512 | 2 |
   | [−433/512, −27/32] | `s3-p8gap-5` | 1/512 | 1 |

   - **If all ten exit 0**, the law holds by executed runs (CI + farm) for every real β ∈ [−9/10, 8].
   - **A timeout** leaves the job's printed CERTIFIED slabs standing and the rest of its range open.
   - **An exit 1** lists 1/8192-slabs that this test does not certify at δ = 1/8. That is the rest part's cap, not a
     counterexample.
5. **Observations (certified as facts about the logs, or printed; not proof steps).**
   - No slab of `b4..b9` failed.
   - On the twenty 1/256 slabs, as β rises from −53/64 to −3/4, the rest box count falls strictly, from 3,902,895 to
     2,924,369.
   - The rest-part rate differs by runner: 123 to 232 μs per box, a ratio of 1.89. So a long job's wall time depends
     on its runner about as much as on its slab.
   - **Time forecast for the gap-fill (printed, not a claim).** Wave 2's `c1` certified 1/4096 slabs at the low end of
     gap 1 in 4,384–4,401 s each, at 229 μs/box (the slow end of the range above), with a 546 s chain.
     - At that rate a 4-slab gap job needs about 18,150 s of the 19,800 s limit.
     - `1a`, with 3 slabs, needs about 13,749 s, which leaves room for one halving.

## Proof of the record (what the certificate checks)

The certificate (`certificate.py`, stdlib only) runs offline and checks seven things:
- **[1] Log pin.** The 18 files in `logs/` have the git blob hashes of `compute/s3-p8kl-b{4..9}/{status.json,stdout.txt,
  stderr.txt}` on `claude-team-state` at commit 6728b08c. None of the six was recorded by wave 1 or wave 2; both lists
  are read from their sources.
- **[2] Code pin and cover semantics.**
  - The 13 blob hashes at run commit 2233671b equal the pins of `s3.p8_kl_slab_farm_batch`, and the working tree still
    has them. The hashes were read in this session with
    `gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=2233671b... --jq .sha`.
  - In the pinned Q183 source:
    - CERTIFIED is printed (flushed) only after `hybrid()` ran `rest_bb` and `strip_bb_d` on that slab;
    - THEOREM and exit 0 come only after `assert not missed`;
    - a failed slab is halved while wider than 1/8192.
- **[3] Records.** Each `status.json` has:
  - the job id and lane s3;
  - status `pass` with exit 0, inside the limit;
  - commit 2233671b and run 49169679509;
  - the job file's command;
  - an empty stderr.
- **[4] Logs (replay).** This is wave 2's replay of the archived `--cover` loop, unchanged. Every slab line must be the
  slab the archived stack pops next, and the cover line, THEOREM and final line must close the log.

  Negative controls: the replay rejects eight mutated logs:
  - a dropped CERTIFIED line;
  - swapped slab lines;
  - a THEOREM on a wider range;
  - a moved endpoint;
  - another δ;
  - a slab relabelled "not certified" with no halving after it;
  - a truncated log presented as a pass;
  - a wrong slab count.
- **[5] Ledger.** All of this is exact Fraction arithmetic:
  - U″ is read from wave 2's source;
  - the 24 slabs lie in U″ and tile [−107/128, −3/4];
  - U‴ = U″ ∖ that, with |U‴| = 279/20480;
  - the certified part of [−9/10, −1/2] ends in [−27/32, −1/2];
  - the 22 named batch jobs are each recorded exactly once across the three waves.
- **[6] Gap-fill.** The ten named `s3-p8gap-*` files are each checked for:
  - id, lane, the 330-minute limit, the archived command at δ = 1/8, and W0 as in wave 2's plan;
  - a range inside its own gap.

  Their ranges tile U‴ exactly. The archived loop's first slicing gives 29 slabs, at most four per job. Named, not
  globbed: later job files cannot change this check.
- **[7] Observations** of item 5.

## Scope (the hypotheses this holds under)

- The law is the archived one: the declared P/8 level-resolved readout at p₀ = 1/2 of the Q124a 5-orbit lumped bath
  (dt = 1/13), on orbit-invariant starts only. It is a finite statement about a declared readout, not a physical second
  law. Gate E stays open.
- This result re-runs no branch-and-bound. It holds exactly as strongly as the archived Q183 test executed on the farm,
  together with the CI ledger and waves 1–2 that it extends.
- On U‴ nothing is claimed: neither that the law holds there nor that it fails. A queued job is not a result.
- On (−227/250, −9/10), where β_c lies, nothing is claimed; that is not a slab question. For general (non-invariant)
  starts the law fails for every β (Q167), and this result does not touch that.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-13_s3_p8_kl_batch_wave2/` | jobs `a9`, `b1..b3`, `c1..c4`; U″; the gap-fill plan | COMPUTATION, review pending | farm + sandbox + team CI |
| `claude_team/results/2026-12-13_s3_p8_kl_batch_wave1/` | jobs `a1..a8`; U′ | COMPUTATION, review pending | farm + sandbox + team CI |
| `claude_team/results/2026-12-13_s3_p8_kl_slab_farm_batch/` | the batch: pins, CI ledger, U, 22 jobs | COMPUTATION, review pending | sandbox + team CI |
| Q165–Q183 (`research_archive/2026-12-0{1..4}_q16[5-9]*`, `q17*`, `q18*`) | P/8 KL law, local and slab theorems, the hybrid test | THEOREMs at their stated β | CI (shared) |
| `docs/RESEARCH_STATE.md` §2 (P/8 bullet) | law on CI for β ∈ [−1/4, 8] and at −9/10; false at −227/250 | shared state | CI |
| `claude_team/jobs/` at 08:38 UTC | no `s3-p8gap-*` file existed before this session | — | — |
| Shared Queue item Q184 | read the jobs, lower the strip cost, queue the hybrid cover | open shared item, **not taken** | — |

## What stays open

- **U‴ (279/20480) waits on the ten `s3-p8gap-*` jobs.** The next s3 session after they finish reads them in the same
  way: logs copied and pinned, replayed (the timeout branch of the replay is already in wave 2's certificate), and
  the ledger extended. P3.3 then stops at that ledger, whatever it is.
- **(−227/250, −9/10)**, where β_c lies, is not a slab question.
- **A structural proof** that makes the slab analysis unnecessary is still the only reason to reopen P3.3 as a
  derivation (PROGRAMME, anti-grind rule).

## Final comparison (measured values, if any; never used upstream)

None. Nothing measured enters or is compared.
