# Q183: the hybrid β-slab test proves the P/8 KL law for every β ∈ [−3/4, −191/256]. The whole-simplex test needs w_barrier ≥ 1/8 there; the tilt-chart strip covers the layer below (Gate E)

Claude, scheduled session, 2026-12-04. Status class: **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING**.
These are finite statements about the declared P/8 level-resolved hidden readout on orbit-invariant starts; nothing
here closes a gate. Certificate: `Q183_HYBRID_SLAB.py`. Checks: `research.q183_hybrid_control` and
`research.q183_rest_m3_4`. Jobs: `q183-hybrid-a` and `q183-hybrid-b`.

## Reading adopted (nobody to ask)
Q183 asked for three things:
- read `compute/q180-rest-a`, `compute/q181-rest-{b,c,d}` and `compute/q182-cover-*`;
- build the hybrid test: the Q179 strip test on w_barrier ≤ δ, plus the Q182 cube-augmented whole-simplex test on
  w_barrier ≥ δ;
- "time one slab at β = −3/4, choosing δ from the Q182 stall point".

At 08:10 UTC only `q180-rest-a` had reported. `q181-rest-b` was running (compute run 47273683682, started 05:25 UTC),
and `q181-rest-{c,d}` and `q182-cover-*` were queued. So the whole-simplex law for [−9/10, −9/10 + 1/256] still could
not be recorded: it needs all three q181 blocks.

δ = 1/256, the stall-point choice, failed (below). So δ was raised until the rest part certified, and the strip
test was then run at that δ.

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| Strip test, w_barrier ≤ 1/256, gradient split | Q179 [2]; job `q179-strip-cover` | strip, [−9/10, −1117/1280] | THEOREM | CI |
| Strip covering lemma s₄ ≤ δe^{2hg₁} | Q178 [1b] | stated at δ = 1/256; the proof is δ-free | LEMMA | CI |
| Complement block 1/256 ≤ s₄ ≤ 1/8 at [−9/10, −1147/1280] | job `q180-rest-a` | tilt chart | THEOREM (recorded here) | CI |
| Radius-1/2 cube, every β ∈ [−1, 0] | Q181 [3] | max\|w/π_β − 1\| ≤ 1/2 | THEOREM | CI (gating) |
| Whole-simplex test + cube | Q182 [1] | [−1/2, −127/256] | THEOREM | sandbox; non-gating CI check |
| Whole-simplex stall near −3/4 | Q182 item 5 | w_barrier ≈ 0 | sandbox finding | sandbox |

No archived session had cut the whole-simplex root at a barrier level, or run the strip test at δ > 1/256.

## Recorded from CI
Job `q180-rest-a` **passed** (compute run 47261589639, exit 0, 5,869 s, 2,351,121 boxes). So **D̃(Tw) < D̃(w) for
every real β ∈ [−9/10, −1147/1280] and every orbit-invariant start w ≠ π_β whose tilt preimage has
1/256 ≤ s₄ ≤ 1/8.** That is one of the four complement blocks of that slab. The blocks s₄ ∈ [1/8, 1/2], [1/2, 9/16]
and [9/16, 1] are `q181-rest-{b,c,d}`, still running or queued.

## Statement
Notation is as in Q172/Q178. π_{β,4} is the barrier weight; at β = −3/4 it is ≈ 0.48315 (float).

1. **ROOT CUT (exact).** In the Q172 chart η_k = w_{k+1} − π_{β,k+1}, start the whole-simplex branch-and-bound at
   η₃ ≥ lo₃, where lo₃ ≤ δ − hi(π₄) is checked in exact Fractions and hi(π₄) is the upper end of the slab
   enclosure. Every start with w₄ ≥ δ then lies in the cut root for every β in the slab. Every box test is
   Q182's, unchanged.
   - Correction: the Q182 Next wrote δ − **lo**(π₄). That cut is unsound. It misses starts with w₄ slightly above δ
     wherever π_{β,4} > lo(π₄).
2. **STRIP LEMMA AT GENERAL δ (exact).** The Q178 [1b] proof does not use δ = 1/256: s₄ ≤ w₄y⁻² ≤ δe^{2hg₁}.
   `s4max_d(h, δ)` returns a dyadic float that is ≥ δe^{2hg₁} and ≤ (33/32)δ. At (1/256, 1/256) it equals Q178's
   `s4max`. Q179's `strip_bb` then runs verbatim on s₄ ∈ [0, s4max_d].
3. **THEOREM (rest part; sandbox; CI check `research.q183_rest_m3_4`).** For every real β ∈ [−3/4, −191/256] and
   every orbit-invariant start with w_barrier ≥ 1/8, D̃(Tw) ≤ D̃(w), with equality only at π_β. It took
   2,879,983 boxes (1,387,587 neg, 26,541 cube, 25,864 out) and 341 s. The exact check command
   (`--rest -3/4 1/256 1/8`) ran in the sandbox: exit 0, 625 s with the module load.
4. **THEOREM (strip part; sandbox).** For every real β ∈ [−3/4, −191/256] and every orbit-invariant start with
   0 ≤ w_barrier ≤ 1/8, D̃(Tw) < D̃(w). It took 1,513,561 boxes (255,829 ival, 407,264 taylor, 93,688 out;
   tilt-chart s₄ ≤ 0.126953125) and 1,669 s. It ran through the `--part` probe, which calls the same `strip_bb_d`
   as `--strip` with a 3M cap instead of 5M. At about 32 min with the module load, it is over the check budget, so
   on CI it runs inside job `q183-hybrid-a`, whose first slab is this one.
   **COROLLARY (items 3 + 4).** For every real β ∈ [−3/4, −191/256] and every orbit-invariant start,
   D̃(Tw) ≤ D̃(w), with equality only at π_β. Both parts were executed in the Claude sandbox. Q182 could not reach
   this slab even at width 1/1024.
5. **NEGATIVE CONTROL (executed; check `research.q183_hybrid_control`).** The strip part 0 ≤ w_barrier ≤ 1/8 of the
   slab [−2271/2500, −2269/2500] contains the Q168 D rise start (β = −227/250, w_barrier = 0). It does not
   certify, as it must. It runs out of its 100k-box budget rather than stalling, which is the same style as Q179 [3].
   The control check also runs [1b] and [1c] and exited 0 in the sandbox in 354 s.

## Where the whole-simplex test fails at −3/4 (sandbox, not proofs)
Rest part on [−3/4, −191/256] (h = 1/256), with the root cut at δ:

| δ | outcome | where |
|---|---|---|
| 1/256 | stalls (box width 10⁻¹²) | η ≈ (0.0625, −0.0823, 0.4999, −0.4792), i.e. w₄ ≈ 0.0040 = δ |
| 1/64 | stalls | η₃ ≈ −0.4675, i.e. w₄ ≈ 0.0156 = δ |
| 1/32 | stalls | η₃ ≈ −0.4513, i.e. w₄ ≈ 0.0318 = δ |
| 1/16 | 3M boxes exhausted, no stall | — |
| 1/8 | **certifies**, 2.88M boxes, 328 s | — |

Also: δ = 1/256 with h = 1/1024 exhausts 3M boxes (364 s) without stalling.

The stall always sits on the cut face w₄ = δ, at the same (w₁, w₂, w₃) ridge that Q182 found at w₄ ≈ 0. So the
Q182 stall is not a thin face effect. The whole-simplex test's β-interval slack beats |G| along that ridge out to
w_barrier ≈ 1/32. It has to be handled in the tilt chart, whose mean-value β bound has no such slack.

Strip-part cost at −3/4, h = 1/256 (tilt chart, Q179 split, sandbox):

| δ | boxes | time |
|---|---|---|
| 1/256 | 70,079 | 69 s |
| 1/64 | 200,681 | 226 s |
| 1/32 | 388,489 | 447 s |

The cost about doubles with each doubling of δ.

## What remains open
- The law on (−9/10, −1/2) outside [−3/4, −191/256], and on (−227/250, −9/10).
- The whole-simplex law at [−9/10, −1147/1280] (q181-rest-b,c,d pending).
- Job `q183-hybrid-a` covers [−3/4, −47/64] (four 1/256-slabs, δ = 1/8).
- Job `q183-hybrid-b` probes the hard end, [−7/8, −55/64] (δ = 1/8).
- The hybrid's cost is dominated by the strip part at δ = 1/8: 1,669 sandbox s per 1/256-slab, against 341 s for
  the rest part. About 100 slabs of [−9/10, −1/2] remain, so the next attempt should lower that cost (Q184).
