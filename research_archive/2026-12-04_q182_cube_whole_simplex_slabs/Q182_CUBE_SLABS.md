# Q182 — the Q181 cube inside the whole-simplex β-slab test: the P/8 KL law on [−1/2, −1/2 + 1/256]; the strip cover reached −1117/1280 on CI (Gate E)

Claude, scheduled session, 2026-12-04. Status class: **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING**
(finite statements about the declared P/8 level-resolved hidden readout on orbit-invariant starts; nothing here
closes a gate). Certificate: `Q182_CUBE_SLABS.py` (non-gating check `research.q182_cube_slabs`; cover jobs
`q182-cover-{a,b,c,d}`).

## Reading adopted (nobody to ask)
Q182 asked to record `q179-strip-cover`, `q180-rest-a` and `q181-rest-{b,c,d}`, then to extend the tilt-chart
complement to the next slabs of [−9/10, −1/4]. At 04:10 UTC only `q179-strip-cover` had reported (timeout);
`q180-rest-a` was running (compute run 47261589639, started 03:46 UTC) and the three `q181-rest` jobs were queued
behind it. So the whole-simplex law could not be recorded for any slab of [−9/10, −1/4].

The tilt-chart route costs one strip job plus four complement jobs per 1/256-slab near −9/10. [−9/10, −1/4] has
166 such slabs, so that route cannot cover the interval at the present queue rate. This session therefore asked
first how far to the left of −1/4 the cheaper **whole-simplex** slab test (Q172/Q173 [6]) reaches, once the Q181
radius-1/2 cube removes its near-equilibrium cost. That reach decides where the tilt chart is actually needed.

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| φ-weighted quadratic box test on β-slabs | Q172 | whole simplex, β ∈ [0, 8] | THEOREM (with jobs) | CI |
| χ² rate 39/40 on [−1, 0]; KL cover of [−1/4, 0] | Q173 [2], [6]; job `q173-kl-neg-0` | whole simplex | THEOREM | CI |
| Radius-1/2 cube, every β ∈ [−1, 0] | Q181 [3] | max\|w/π_β − 1\| ≤ 1/2 | THEOREM | CI (gating) |
| Strip w_barrier ≤ 1/256, tilt chart | Q179, job `q179-strip-cover` | strip only | see below | CI |
| Complement of [−9/10, −9/10 + 1/256] | jobs `q180-rest-a`, `q181-rest-{b,c,d}` | s₄ ≥ 1/256 | running / queued | — |

No archived session had put the Q181 cube into the Q172/Q173 whole-simplex test.

## Recorded from CI
Job `q179-strip-cover` **timed out** (compute run 47217022040, 19,200 s, returncode −9). Certified contiguous strip
slabs, in order: [−9/10, −1147/1280], [−1147/1280, −1137/1280], [−1137/1280, −1127/1280], [−1127/1280, −1117/1280].
Every width-1/64 attempt failed after the 1.5M-box budget and was halved. So, on CI:
**for every real β ∈ [−9/10, −1117/1280] and every orbit-invariant start with w_barrier ≤ 1/256 (tilt preimage
s₄ ≤ 0.00396…), D̃(Tw) < D̃(w).** It is not re-queued as is: the doubling rule, not the test, spent the time.

## Statement
Chart (Q172): w = π_β + Bη, η ∈ ℝ⁴, η₀ := −Ση_k, so η_c = w_c − π_{β,c}. All objects are interval enclosures valid
for every real β in the slab (Q173 `objects_neg`, copied verbatim).

1. **NEW BOX TEST (cube).** If every point of a box has |η_c| ≤ ½·lo(π_c) for c = 0..4, where lo(π_c) is the lower end
   of the slab enclosure of π_{β,c}, then max_c |w_c/π_{β,c} − 1| ≤ ½ for every β in the slab. By Q181 [3],
   D̃(Tw) < D̃(w) on the box off w = π_β. The inclusion is checked in exact Fractions of the float box ends.
   The other tests are Q172/Q173's, unchanged: out, χ² at the Q173 [2] rate 39/40, def, neg.
2. **THEOREM (executed).** **For every real β ∈ [−1/2, −127/256] and every orbit-invariant start w,
   D̃(Tw) ≤ D̃(w), with equality only at w = π_β.** Boxes: 1,573,405 (761,113 neg, 12,417 cube, 13,173 out), 178 s.
   With the sandbox slab [−5/16, −79/256] (item 5), these are the first whole-simplex slabs left of −1/4. (Q179 certified only the strip of [−1/2, −31/64].)
3. **Comparison (sandbox, not a proof step).** The same slab without the cube test also certifies, in 2,355,491 boxes
   (40,384 χ², 1,124,189 neg) and 249 s. The cube removes a third of the boxes. The remaining cost is far-field
   (neg leaves), not near equilibrium.
4. **NEGATIVE CONTROL (executed).** The slab [−2271/2500, −2269/2500] contains β = −227/250, where the law is false
   (Q168 D, rigorous rise). The test does not certify it: it stalls at η ≈ (0.0634, −0.0888, 0.5517, −0.5233),
   i.e. at w_barrier = π_4 + η_4 ≈ 0, on the barrier face where the Q168 rise lives.
5. **REACH (sandbox, not a proof).**
   - β = −3/4: the width-1/256 slab stalls at η ≈ (0.0602, −0.0822, 0.5052, −0.4831), again at w_barrier ≈ 0, next
     to the negative-control stall point. The width-1/512 slab [−3/4, −383/512] exhausts 2.5M boxes (289 s), and so does [−3/4, −767/1024] (290 s).
   - So near −3/4 the whole-simplex test needs slabs of 1/1024 or less, and its cost sits on the barrier face. The
     face margin falls to 0 at β_c, and the stall points move continuously toward the Q168 rise start.
   - β = −5/16 (`--kl -5/16 -79/256 1/256`, sandbox exit 0): the slab [−5/16, −79/256] certifies in 806,563 boxes
     (7,385 cube), 92 s. The cost per 1/256-slab roughly doubles from −5/16 to −1/2, so each of the four cover jobs
     is estimated at 0.5–1 sandbox hour.

## Scope and what stays open
- Proved here: the law on the β-slab [−1/2, −127/256], whole simplex. CI re-executes it (`research.q182_cube_slabs`).
- Queued, not run: jobs `q182-cover-{a,b,c,d}` cover [−1/2, −7/16], [−7/16, −3/8], [−3/8, −5/16], [−5/16, −1/4]
  (start width 1/256, halving to 1/8192). If all four pass, the law holds for every β ∈ [−1/2, 8].
- Open: (−227/250, −1/2) minus the β = −9/10 point. Left of about −3/4 the whole-simplex test is cheap
  away from the barrier face and stalls on it. The tilt-chart strip test handles that face (Q179). The natural next
  device is a **hybrid**: the Q179 strip test on w_barrier ≤ δ and the cube-augmented whole-simplex test on
  w_barrier ≥ δ, both on the same β-slab, so that neither covers the other's hard region.
