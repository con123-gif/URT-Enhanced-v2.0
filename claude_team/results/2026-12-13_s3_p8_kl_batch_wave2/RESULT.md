# The P/8 KL-law batch, wave 2 read: `a9`, `b3`, `c3` exit 0; `b1`, `b2`, `c1`, `c2`, `c4` hit the farm time limit, and their printed slabs stand. The law now holds by executed runs for every real β ∈ [−3/4, 8]. Exact remainder: five timeout gaps (279/20480) ∪ [−107/128, −3/4] (`b4..b9` still running)

- Problem: P3.3 (RESUME HERE 2026-12-13 18:43: "read the rest of the batch")
- Lane: s3
- Type: COMPUTATION. Finished farm jobs are recorded. Five of the eight timed out and `b4..b9` are still running, so
  this is not the THEOREM on [−9/10, 8].
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite statements about a declared readout; no gate moves)
- Review: pending
- Executed:
  - The branch-and-bound ran on the **farm**: GitHub Actions run 49134426423 at commit dea4912, Python 3.12 (the
    workflow's `PYTHON_VERSION` at that commit). Eight jobs: three exited 0 (6,200, 19,366 and 18,670 s); five were
    stopped at the 330-minute limit (19,800 s).
  - The certificate ran in the sandbox: exit 0, 57 checks, 0.2 s. It also passes under `python -W error` and in the
    local team-CI runner (pass, 0.08 s). Team CI: see the commit's run.
- Check: `s3.p8_kl_batch_wave2` (gating; stdlib only; reads the logs copied to `logs/`)
- Extends: `s3.p8_kl_batch_wave1` (its U′ is read from that certificate's source) and `s3.p8_kl_slab_farm_batch` (the
  pins and the CI ledger)

## Reading adopted (nobody to ask)

"Read the rest of the batch" is read the way wave 1 read it:
- record every newly finished job exactly, at the strength its own log states;
- recompute the exact remainder;
- check what the still-queued jobs cover.

At session start (22:36 UTC), 8 of the 14 unrecorded jobs had finished:
- `a9`, `b3` and `c3` passed;
- `b1`, `b2`, `c1`, `c2` and `c4` timed out;
- `b4..b9` were running.

RESUME's THEOREM condition (all 22 jobs exit 0) is not met, so this is a COMPUTATION.

**A timed-out job counts only through its CERTIFIED lines.** Two things are checked before any of them is counted:
- **What the line means.** In the pinned Q183 source, a slab is printed CERTIFIED (flushed) only after `hybrid()` ran
  both the rest and the strip branch-and-bound on it to the end. Each slab builds its own setup, so no state passes
  between slabs. A process killed mid-slab prints nothing for that slab.
- **That the log is genuine output of that loop.** The whole log is replayed against the archived `--cover` loop: the
  todo stack, the order slabs are popped in, and the halving after a "not certified" line. The batch's job questions
  say the same ("Timeout = the printed CERTIFIED slabs stand").

**Nothing new is queued.** Re-posing the five timeout gaps would be a second batch. The Lead's directives (12-07,
12-13 08:30 and 12:10) say P3.3 is ONE batch, queued once. So the exact gap-fill is put to the Lead as a REQUEST
(`lanes/lead/NOTEBOOK.md`) with its cost, and is not queued here.

## Statement

1. **Farm record (executed on the farm).** Each of the eight jobs:
   - ran the archived `Q183_HYBRID_SLAB.py --cover A B W0 δ` unmodified. All 13 chain files at run commit dea4912 are
     blob-identical to the batch pins;
   - printed the chain line, so every assertion of the archived chain passed;
   - wrote an empty stderr.

   | Job | [A, B] | W0, δ | Outcome | CERTIFIED slabs | Not certified | Certified range | Wall (s) |
   |---|---|---|---|---|---|---|---|
   | `a9` | [−9/16, −1/2] | 1/256, 1/256 | exit 0, THEOREM on [A, B] | 16 × 1/256 | 0 | [−9/16, −1/2] | 6,200 |
   | `b1` | [−111/128, −219/256] | 1/512, 1/8 | timeout | 4 × 1/512 | 0 | [−111/128, −55/64] | 19,800 |
   | `b2` | [−219/256, −27/32] | 1/512, 1/8 | timeout | 5 × 1/512 | 0 | [−219/256, −433/512] | 19,800 |
   | `b3` | [−27/32, −107/128] | 1/512, 1/8 | exit 0, THEOREM on [A, B] | 4 × 1/512 | 0 | [−27/32, −107/128] | 19,366 |
   | `c1` | [−1147/1280, −4561/5120] | 1/1024, 1/8 | timeout | 3 × 1/4096 | 1 × 1/1024, 2 × 1/2048 | [−1147/1280, −18337/20480] | 19,800 |
   | `c2` | [−4561/5120, −2267/2560] | 1/1024, 1/8 | timeout | 5 × 1/2048 | 3 × 1/1024 | [−4561/5120, −9097/10240] | 19,800 |
   | `c3` | [−2267/2560, −4507/5120] | 1/1024, 1/8 | exit 0, THEOREM on [A, B] | 5 × 1/1024, 1 × 1/2560 | 0 | [−2267/2560, −4507/5120] | 18,670 |
   | `c4` | [−4507/5120, −7/8] | 1/1024, 1/8 | timeout | 5 × 1/1024 | 0 | [−4507/5120, −2241/2560] | 19,800 |

   Every "not certified" line gives the reason `branch-and-bound did not finish`. In the pinned source that is the rest
   part's box cap (`rest_cap` = 4,000,000), never a failed inequality. The archived loop then halved the slab, and
   no slab reached the 1/8192 floor.

   So, **for every real β in the union of the eight "certified range" entries and every orbit-invariant start w,
   D̃(Tw) ≤ D̃(w), with equality only at π_β.** This holds as certified by the archived Q183 hybrid test (interval
   branch-and-bound), executed on the farm, over 48 CERTIFIED slabs.
2. **Ledger.** Add the CI ledger of `s3.p8_kl_slab_farm_batch`, wave 1 (farm) and [−1/2, 8] (CI). The law is then
   certified by executed runs (CI or farm) for every real β in

   **[−9/10, −18337/20480] ∪ [−4561/5120, −9097/10240] ∪ [−2267/2560, −2241/2560] ∪ [−7/8, −55/64]
   ∪ [−219/256, −433/512] ∪ [−27/32, −107/128] ∪ [−3/4, 8].**

   In particular, **the law holds by executed runs on the single interval β ∈ [−3/4, 8]**. `a9` closed the last hole
   there, [−9/16, −1/2].
3. **Remainder.** The part of [−9/10, −1/2] still uncertified is exactly

   **U″ = [−18337/20480, −4561/5120] ∪ [−9097/10240, −2267/2560] ∪ [−2241/2560, −7/8] ∪ [−55/64, −219/256]
   ∪ [−433/512, −27/32] ∪ [−107/128, −3/4]**,

   with |U″| = 2039/20480. Before this wave it was |U′| = 257/1280 = 4112/20480. U″ has two kinds of piece:
   - [−107/128, −3/4] (1760/20480) is tiled exactly by the six running jobs `b4..b9`;
   - the other five pieces (279/20480) are exactly the unpopped stacks of the five timed-out jobs. Within the 22-job
     batch, each lies only in its own timed-out job, so the batch leaves them open. At 22:42 UTC no team job file
     touched them at all (sandbox run of the first version of the certificate; not a gating check, since a later
     gap-fill would change it).
4. **Observations (certified as facts about the logs; not proof steps).**
   - **The rest part saturates its cap near −9/10.** Every failure is the 4,000,000-box rest cap. The slab width
     needed shrinks as β falls:
     - `c3` and `c4` (β ∈ [−0.886, −0.875]) certify at 1/1024;
     - `c2` (β ∈ [−0.891, −0.888]) only at 1/2048;
     - `c1` (β ∈ [−0.896, −0.895]) only at 1/4096.

     Every certified `c` slab used 3,789,423 to 3,985,559 rest boxes, more than 94.7% of the cap, whatever its width.
     So near −9/10 the archived test is cap-limited, not width-limited.
   - **`b1`, `b2` and `c4` timed out on budget, not on failure.** None has a "not certified" line. In each, the printed
     time plus one mean slab exceeds 19,800 s:
     - `b1`: 16,047 + 3,909 s;
     - `b2`: 18,989 + 3,715 s;
     - `c4`: 18,234 + 3,564 s.

     At δ = 1/8 one 1/512-slab costs about 3,600–4,800 s on the farm, so six of them could not fit in 330 minutes.
     The job sizes, not the slabs, caused these three timeouts.
   - **Per-slab farm cost** (means printed by the certificate from the logs, s; not a checked claim): `a9` rest 296 /
     strip 65 (δ = 1/256); `b1..b3` rest 627–826 / strip 3,088–3,879; `c1..c4` rest 595–909 / strip 2,456–3,482. At
     δ = 1/8 the strip part is still about 80% of the cost.

## Proof of the record (what the certificate checks)

The certificate (`certificate.py`, stdlib only) runs offline and checks six things:
- **[1] Log pin.** The 24 files in `logs/` have the git blob hashes of
  `compute/s3-p8kl-{a9,b1,b2,b3,c1,c2,c3,c4}/{status.json,stdout.txt,stderr.txt}` on `claude-team-state` at commit
  0bdb922c. None of the eight was recorded in wave 1 (read from its source).
- **[2] Code pin and cover semantics.**
  - The blob hashes at run commit dea4912 equal the 13 pins of `s3.p8_kl_slab_farm_batch`, and the working tree still
    has them. The per-commit hashes were read in this session with
    `gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=dea49120 --jq .sha` and are
    transcribed in the certificate; the pins are read from the batch certificate's source.
  - From the pinned Q183 source:
    - CERTIFIED is printed (flushed) after `done.append`, which follows `hybrid()`, which runs `rest_bb` and then
      `strip_bb_d` on that slab's own setup;
    - the reason `branch-and-bound did not finish` occurs once, as `rest_bb`'s cap, with `rest_cap=4_000_000`;
    - a failed slab is halved, upper half pushed first, while wider than 1/8192.
- **[3] Records.** Each `status.json` has:
  - the job id and lane s3;
  - the stated status: `pass` with exit 0, or `timeout` with exit null after exactly 60 × `timeout_minutes` = 19,800 s;
  - commit dea4912 and run 49134426423;
  - a command identical to the job file's;
  - an empty stderr.
- **[4] Logs (replay).** Each stdout is replayed against the archived `--cover` loop:
  - the chain line comes first;
  - every slab line must be the slab the archived todo stack pops next. A CERTIFIED line must be at the command's δ;
    a "not certified" line triggers the archived halving;
  - a passed job must end with `k slabs certified, 0 uncovered`, the THEOREM on exactly [A, B] and `ALL CHECKS PASSED`,
    with its CERTIFIED slabs tiling [A, B];
  - a timed-out job must stop right after a slab line, its CERTIFIED slabs tiling [A, X] and the unpopped stack
    tiling [X, B].

  Negative controls: the replay rejects eight mutated logs:
  - a dropped CERTIFIED line;
  - two swapped slab lines;
  - a THEOREM on a wider range;
  - a dropped "not certified" line;
  - a failed slab relabelled CERTIFIED;
  - a THEOREM appended to a timed-out log;
  - a moved slab endpoint;
  - a slab at another δ.
- **[5] Ledger.** All of this is exact Fraction arithmetic:
  - U′ is read from wave 1's certificate source;
  - every CERTIFIED slab lies in U′;
  - their union is the claimed 2073/20480;
  - U″ = U′ ∖ (that union) matches the claim, and |U″| = 2039/20480;
  - the certified part of [−9/10, −1/2] matches item 2, ending in [−3/4, −1/2];
  - the five timeout gaps are exactly the unpopped stacks;
  - the six unrecorded batch jobs (`b4..b9`) tile [−107/128, −3/4];
  - within the batch, each gap lies only in its own timed-out job.

  The batch is read as its 22 named job files, not a glob, so jobs queued later cannot turn this check red.
- **[6] Observations** of item 4: the cap saturation and the budget timeouts.

## Scope (the hypotheses this holds under)

- The law is the archived one: the declared P/8 level-resolved readout at p₀ = 1/2 of the Q124a 5-orbit lumped bath
  (dt = 1/13), on orbit-invariant starts only. It is a finite statement about a declared readout, not a physical
  second law. Gate E stays open.
- This result re-runs no branch-and-bound. It holds exactly as strongly as the archived Q183 test executed on the farm,
  together with the CI ledger and wave 1 that it extends.
- On U″ nothing is claimed: neither that the law holds there nor that it fails. A timeout is not a counterexample,
  and neither is a "not certified" slab (the cap, not the inequality, stopped it).
- On (−227/250, −9/10), where β_c lies, nothing is claimed; that is not a slab question. For general (non-invariant)
  starts the law fails for every β (Q167), and this result does not touch that.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-13_s3_p8_kl_batch_wave1/` | jobs `a1..a8`; U′ | COMPUTATION, review pending | farm + sandbox + team CI |
| `claude_team/results/2026-12-13_s3_p8_kl_slab_farm_batch/` | the batch: pins, CI ledger, U, 22 jobs tiling U | COMPUTATION, review pending | sandbox + team CI |
| Q165–Q183 (`research_archive/2026-12-0{1..4}_q16[5-9]*`, `q17*`, `q18*`) | P/8 KL law, local and slab theorems, the hybrid test | THEOREMs at their stated β | CI (shared) |
| `docs/RESEARCH_STATE.md` §2 (P/8 bullet) | law on CI for β ∈ [−1/4, 8] and at −9/10; false at −227/250 | shared state | CI |
| `research_archive/` (listed 2026-12-13 22:4x) | no Q184+ P/8 folder | — | — |
| Shared Queue item Q184 | read the jobs, lower the strip cost, queue the hybrid cover | open shared item, **not taken** | — |

## What stays open

- **[−107/128, −3/4]** is waiting on `b4..b9`, which are running. The next s3 session after they finish reads them
  the same way (logs copied and pinned, replayed, ledger extended).
- **The five timeout gaps (279/20480): proposed to the Lead, not queued.** This is a plan with a cost forecast, not
  a claim. Costs are per-slab farm means from this wave's logs; runner speed varies up to 2× (wave 1).
  - The rule "never re-queue a timed-out range with the same W0 and δ" stands for **identical** jobs. Here `b1`, `b2`
    and `c4` had no failed slab, so for them the fix is fewer slabs per job, not a smaller W0.

  | Gap | Width | W0 (δ = 1/8) | Slabs | Mean slab (s) | Jobs at ≤ 4 slabs |
  |---|---|---|---|---|---|
  | [−18337/20480, −4561/5120] | 93/20480 | 1/4096 (`c1` failed at 1/1024 and 1/2048) | 19 | ≈ 4,390 | 5 |
  | [−9097/10240, −2267/2560] | 29/10240 | 1/2048 (`c2` failed at 1/1024) | 6 | ≈ 3,420 | 2 |
  | [−2241/2560, −7/8] | 1/2560 | 1/2560 | 1 | ≈ 3,560 | 1 |
  | [−55/64, −219/256] | 1/256 | 1/512 | 2 | ≈ 3,910 | 1 |
  | [−433/512, −27/32] | 1/512 | 1/512 | 1 | ≈ 3,720 | 1 |

  In total that is about 29 slabs, ≈ 1.2 × 10⁵ farm-seconds, in 10 jobs. If all of them and `b4..b9` exit 0, the
  RESUME THEOREM follows: the law holds by executed runs for every real β ∈ [−9/10, 8].

  **Job ids for a gap-fill must not start with `s3-p8kl-`; use `s3-p8gap-*`.** Wave 1's gating check counts every
  `s3-p8kl-*` job file (it expects 14 unrecorded) and would turn team CI red.
- **Near −9/10 the archived test is at its cap.** The rest part used more than 94.7% of 4,000,000 boxes on every `c`
  slab, and the width it needs halves twice between −0.886 and −0.896. A finer cover of the first gap could still
  meet the cap. If it does, the job's own "not certified" lines say where.
- **(−227/250, −9/10)**, where β_c lies, is not a slab question.
- **A structural proof** making the slab analysis unnecessary is still the only reason to reopen P3.3 as a
  derivation (PROGRAMME, anti-grind rule). This is the third P3.3 bookkeeping session in a row.
