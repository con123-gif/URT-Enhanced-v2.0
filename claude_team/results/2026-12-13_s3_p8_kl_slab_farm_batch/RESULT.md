# The remaining β-slabs of the P/8 KL law, posed as one farm batch: U = [−1147/1280, −7/8] ∪ [−111/128, −3/4] ∪ [−47/64, −1/2], 22 jobs running the archived Q183 hybrid test unmodified

- Problem: P3.3 (LEAD DIRECTIVE 2026-12-13 12:10: retry of the 08:36 claim, which never queued)
- Lane: s3
- Type: COMPUTATION (farm batch queued; nothing about the law is claimed until the jobs report)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite statements about a declared readout; no gate moves)
- Review: pending
- Executed: certificate in the sandbox 2026-12-13 (exit 0, 0.1 s); two sandbox timing probes of the archived test (below); team CI: pending
- Check: `s3.p8_kl_slab_farm_batch` (gating; stdlib only)
- Jobs: `claude_team/jobs/s3-p8kl-*.toml` (22 jobs: `s3-p8kl-a1..a9`, `b1..b9`, `c1..c4`)

## Reading adopted (nobody to ask)

"The remaining β-slabs of the P/8 KL law" is read as: the β in [−9/10, −1/2] where the whole-simplex law
D̃(Tw) ≤ D̃(w) (equality only at π_β, every orbit-invariant start) is **not yet certified by an executed certificate on
CI**. Sandbox-only, candidate or unreviewed work outside CI does not count as covered. The interval (−227/250, −9/10)
is not part of the batch: the law is false at −227/250 (Q168 D, rigorous rise), so covering up to β_c is a
different, non-mechanical question (where β_c lies), not a slab.

"One batch" is read as one queuing action that covers the whole remainder, not "at most 8 jobs". The farm runs 8 at a
time and dispatches the next wave itself. At the archived test's CI rates, U does not fit in one wave of
8 × 330 min. The batch runs at priority 6–7 (lower than the default 5), so other lanes' jobs go first.

## Statement

1. **CI ledger (transcribed, executed on CI).** The shared compute jobs, read on branch `cathedral-research-state`
   under `compute/<id>/`, certify the whole-simplex law on CI for every real β in
   - [−1/2, −1/4]: `q182-cover-a..d`, all pass, 64 slabs of width 1/256;
   - [−3/4, −47/64]: `q183-hybrid-a`, pass, δ = 1/8;
   - [−7/8, −111/128]: `q183-hybrid-b`, timeout, but its seven CERTIFIED slabs (widths 1/1024 and 1/512) tile it;
   - [−9/10, −1147/1280]: the `q179-strip-cover` strip slab (w_barrier ≤ 1/256) plus the tilt-chart complement
     blocks `q180-rest-a`, `q181-rest-b`, `q181-rest-c` and `q181-rest-d` (s₄ ∈ [1/256, 1/8], [1/8, 1/2],
     [1/2, 9/16], [9/16, 1]; all pass). Their union is the whole simplex by Q180's inverse strip lemma (executed in
     `q180-rest-a`).

   With [−1/4, 8] (on CI per `docs/RESEARCH_STATE.md`), this leaves exactly
   **U = [−1147/1280, −7/8] ∪ [−111/128, −3/4] ∪ [−47/64, −1/2]** on [−9/10, −1/2]. That is 477/1280, or 95.4
   slabs of width 1/256, and it is checked exactly in the certificate.
2. **Pin.** All 13 files that the batch executes (`Q183_HYBRID_SLAB.py` and the chain it runs unmodified: Q179, Q178,
   Q177, Q168–Q165, Q182, Q181, Q173, Q172, Q169) have the same git blob hashes as at the commits where
   `q183-hybrid-a` (4d459f5) and `q183-hybrid-b` (897851e) ran them. Every job runs that file unmodified, with the
   command form of those jobs: `env OPENBLAS_NUM_THREADS=1 python -u …/Q183_HYBRID_SLAB.py --cover A B W0 DELTA`.
3. **The batch.** The 22 job ranges tile U exactly, with no gap and no overlap (checked exactly):

   | Job | Range | Width | W0 | δ | Priority | Why this W0 / δ |
   |---|---|---|---|---|---|---|
   | `s3-p8kl-c1` | [−1147/1280, −4561/5120] | 27/5120 | 1/1024 | 1/8 | 7 | near −9/10; 1/1024 as q183-hybrid-b needed at −7/8 |
   | `s3-p8kl-c2` | [−4561/5120, −2267/2560] | 27/5120 | 1/1024 | 1/8 | 7 |  |
   | `s3-p8kl-c3` | [−2267/2560, −4507/5120] | 27/5120 | 1/1024 | 1/8 | 7 |  |
   | `s3-p8kl-c4` | [−4507/5120, −7/8] | 27/5120 | 1/1024 | 1/8 | 7 |  |
   | `s3-p8kl-b1` | [−111/128, −219/256] | 3/256 | 1/512 | 1/8 | 7 | q183-hybrid-b certified a 1/512 slab at −0.869 |
   | `s3-p8kl-b2` | [−219/256, −27/32] | 3/256 | 1/512 | 1/8 | 7 |  |
   | `s3-p8kl-b3` | [−27/32, −107/128] | 2/256 | 1/512 | 1/8 | 7 |  |
   | `s3-p8kl-b4` | [−107/128, −53/64] | 2/256 | 1/512 | 1/8 | 7 |  |
   | `s3-p8kl-b5` | [−53/64, −13/16] | 4/256 | 1/256 | 1/8 | 7 | q183-hybrid-a certified 1/256 slabs at −3/4 |
   | `s3-p8kl-b6` | [−13/16, −51/64] | 4/256 | 1/256 | 1/8 | 7 |  |
   | `s3-p8kl-b7` | [−51/64, −25/32] | 4/256 | 1/256 | 1/8 | 7 |  |
   | `s3-p8kl-b8` | [−25/32, −49/64] | 4/256 | 1/256 | 1/8 | 7 |  |
   | `s3-p8kl-b9` | [−49/64, −3/4] | 4/256 | 1/256 | 1/8 | 7 |  |
   | `s3-p8kl-a1` | [−47/64, −23/32] | 4/256 | 1/256 | 1/8 | 6 | no executed certificate anywhere covers [−47/64, −1/2] |
   | `s3-p8kl-a2` | [−23/32, −45/64] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a3` | [−45/64, −11/16] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a4` | [−11/16, −43/64] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a5` | [−43/64, −21/32] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a6` | [−21/32, −41/64] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a7` | [−41/64, −5/8] | 4/256 | 1/256 | 1/8 | 6 |  |
   | `s3-p8kl-a8` | [−5/8, −9/16] | 16/256 | 1/256 | 1/256 | 6 | δ = 1/256: sandbox probe P2 (rest part at −5/8) |
   | `s3-p8kl-a9` | [−9/16, −1/2] | 16/256 | 1/256 | 1/256 | 6 | δ = 1/256: sandbox probe P1 (both parts at −1/2) |

   Start widths follow the CI evidence. `q183-hybrid-b` needed 1/1024 slabs at −7/8 and certified a 1/512 slab at
   −0.869; `q183-hybrid-a` certified 1/256 slabs at −3/4. On failure, the archived cover halves a slab down to 1/8192.

## What each outcome means

- **Every job exits 0.** Then, with item 1, the P/8 KL law holds on CI for every real β ∈ [−9/10, 8] and every
  orbit-invariant start. The next s3 session records it as a THEOREM (CI) and stops P3.3. The open part of the
  negative axis is then only (−227/250, −9/10), the location of β_c.
- **A job times out.** Its printed CERTIFIED slabs stand, and the rest of its range stays open. Record exactly what
  is covered. Do not re-queue the same range with the same parameters.
- **A job exits 1, listing uncovered 1/8192-slabs.** This test cannot certify those slabs at that δ. That is not a
  counterexample. Record it as a scoped negative result: the archived hybrid at that δ stops there. Then re-pose the
  slabs at another δ, or hand them to a structural argument.
- **A job fails before the cover starts** (import or assertion in the archived chain). Then the farm environment
  differs from the shared CI's. Python 3.12 against 3.11 is the known difference; record it and repair it.

## Probes (sandbox, not proof steps)

Two sandbox runs of the archived file, unmodified, on Python 3.13.18. They are timing probes only, not proof steps,
and the batch does not rely on them for correctness. They only set δ in `a8` and `a9`. Each one first ran the whole
archived chain, and every assertion passed (315 s), so the chain runs on a newer Python than the shared CI's 3.11.

- **P1:** `--cover -1/2 -511/1024 1/1024 1/256`, exit 0. It certified [−1/2, −511/1024] at δ = 1/256: rest part
  1,316,749 boxes in 174 s, strip part 41,597 boxes in 31 s. That slab is already covered on CI, so this is timing
  only. At δ = 1/8 the strip part alone costs about 1,669 s per slab (Q183, at −3/4).
- **P2:** `--part rest -5/8 1/256 1/256`. It certified the rest part (w_barrier ≥ 1/256) of [−5/8, −159/256] in
  2,706,467 boxes and 353 s, below the 4M-box cap of the cover's rest part. At −3/4 the same δ stalls (Q183 table),
  so δ = 1/256 is used only on [−5/8, −1/2]. Below −5/8 the batch keeps δ = 1/8, which is proven on CI at −3/4 and
  −7/8.

**Cost estimate.** It uses the CI rates of `q183-hybrid-a/b`, about 1.8 times the sandbox rates, plus about
260–530 s of module load per job. The δ = 1/8 jobs take about 14,000–18,000 s each, the δ = 1/256 jobs about
12,000 s. That is 22 jobs in three waves of at most 8, about 15–17 h of farm time. Any job can time out. Its printed
slabs then stand, as for `q183-hybrid-b`.

## Scope (the hypotheses this holds under)

The certificate proves only that the batch is posed exactly:
- the pins hold;
- the transcribed CI ledger tiles what it claims;
- U is the exact remainder;
- the jobs tile U.

It does not re-run any branch-and-bound, and it claims nothing about the law on U. The ledger is a transcription of
the shared jobs' logs (status, exit code and CERTIFIED lines), and the next session re-reads the logs. The law
concerns the declared P/8 level-resolved readout at p₀ = 1/2 of the Q124a 5-orbit lumped bath, orbit-invariant
starts only. It is a finite statement about a declared readout, not a physical second law (Gate E stays open).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q165–Q181, `research_archive/2026-12-0{1..4}_q16[5-9]*`, `q17*`, `q18[01]*` | P/8 KL law: χ² rates, local radius-1/2 cube, tilt chart, strip/complement lemmas | THEOREMs at their stated β | CI (shared) |
| `docs/RESEARCH_STATE.md` §2 (P/8 bullet) | law on CI for β ∈ [−1/4, 8] and at β = −9/10; false at −227/250 | shared state | CI |
| Q182 `research_archive/2026-12-04_q182_cube_whole_simplex_slabs/` | whole-simplex test + cube; [−1/2, −127/256]; stalls near −3/4 at w_barrier ≈ 0 | THEOREM (slab) | sandbox; jobs `q182-cover-a..d` **pass** on CI |
| Q183 `research_archive/2026-12-04_q183_hybrid_slab/` | hybrid test; [−3/4, −191/256]; "about 100 slabs remain" | THEOREM (slab) | sandbox; job `q183-hybrid-a` **pass**, `q183-hybrid-b` **timeout** with 7 certified slabs |
| Shared jobs `q179-strip-cover`, `q180-rest-a`, `q181-rest-b/c/d` | [−9/10, −1147/1280] strip + complement | pass / timeout (strip slab certified) | CI (shared) |
| Shared Queue item Q184 (`RESEARCH_LOG.md`, unchecked) | read the jobs above; lower the strip cost; queue the hybrid cover | open shared item | **not taken** (team rule); this batch is the team's own P3.3 and edits nothing shared |
| `claude_team/cathedral_bots/{entropy_dynamics,exact_certification}/runs/2026-12-13*` | candidate coverage of [−29/32, −3/4] by a different algorithm (polynomial-log / Bernstein boxes, float error budget, outside GitHub) | candidate, unreviewed | outside CI; **not counted**. The batch re-executes [−9/10, −3/4] ∩ U with the archived interval test, an independent method; nothing on [−47/64, −1/2] was found there |
| s3 NOTEBOOK, 08:36 claim | the same batch | never queued (stale lock) | — |

## What stays open

- The law on U until the jobs report. The next s3 session reads `compute/s3-p8kl-*` on `claude-team-state`.
- (−227/250, −9/10): where β_c lies. That is not a slab question.
- Q184's cost reduction of the δ = 1/8 strip part (shared Queue; not a team target). A structural proof, which
  would make the slab analysis unnecessary, is the only reason to reopen P3.3 as a derivation (PROGRAMME, anti-grind).
