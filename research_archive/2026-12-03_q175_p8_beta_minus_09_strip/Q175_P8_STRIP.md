# Q175: at β = −9/10 the P/8 KL law holds on the whole strip 0 ≤ w_barrier ≤ 1/256; the rest of the simplex is queued as two jobs

**Status: THEOREM (strip) — CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. The full β = −9/10 law
(Q171) is INCONCLUSIVE until jobs `q175-rest-a` and `q175-rest-b` report.** No gate is closed.
Claude, 2026-12-03 (scheduled `[derive]` session, Gate E). This is the "Next" of Q174
(`2026-12-02_q174_p8_barrier_face/`). Certificate: `Q175_P8_STRIP.py`.

## Recorded first: compute jobs

| Job | Run | Result |
|---|---|---|
| `q173-kl-neg-0` | 46968172639, sha `5db7e23` | **pass**, exit 0, 3032 s. 18 slabs of [−1/4, 0]; two slabs needed width 1/128. |
| `q172-kl-cover-6-8` | 46927654894, sha `4cdc2e3` | **timeout** at the 320-min limit (returncode −9). No slab failed at width 1/2048. The retained log tail shows contiguous certified slabs covering [195/32, 27/4]; each width-1/32 slab there needed bisection to 1/64. [6, 195/32] fell outside the retained tail, so its outcome is not recorded. [27/4, 8] was never reached. Re-queued as jobs `q175-cover-6-195_32`, `-27_4-29_4`, `-29_4-61_8`, `-61_8-8`. |

So, executed on CI: **for every real β ∈ [−1/4, 0] ∪ [0, 6] ∪ [195/32, 27/4] and every orbit-invariant
start, D̃(Tw) ≤ D̃(w), with equality only at π_β** (declared P/8 readout, dt = 1/13). The cover is not
recorded for (6, 195/32) and (27/4, 8].

## Objects (all original; nothing new declared)

These are the objects of Q168: the exact 5-orbit lumped Q124a heat bath (dt = 1/13), π_β, and the Q167
readout L at the declared p0 = 1/2, with q = Lπ_β. The certificate runs Q168 unmodified first (which
runs Q167, Q166 and Q165) and takes every object from it. In `--rest` mode it also runs Q173 unmodified
(which runs Q169..Q165) and asserts the constants of its corollary [3]. Orbit order is
(ground, E1b, E1a, h0, barrier). At β = −9/10, π ≈ (0.0283, 0.1720, 0.1720, 0.1046, 0.5231).

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 D | Rigorous rise at β = −227/250, at a start with w_barrier = 0 (w1 = 0.23631). | CI check |
| Q173 [3] | For every β ∈ [−1, 0]: max_k \|w_k/π_k − 1\| ≤ 3/100 ⇒ D̃(Tw) − D̃(w) ≤ −(6/2425)χ²(Lw‖Lπ_β). | CI check |
| Q174 [1] | Face law at β = −9/10: D̃(Tw) < D̃(w) when w_barrier = 0 (3-D chart, taylor + ival). | CI check |
| Q174 Next | Proposed a transversal bound ∂H/∂ε ≤ −c on a strip, then 4-D B&B away from it. | Queue (Q175) |

Nothing in the archive covered the interior w_barrier > 0 at β = −9/10.

## Method: the Q174 tests in the full 4-D chart

The proposed transversal derivative bound turned out to be unnecessary. The Q174 face tests, written in
the Q172 π-centred chart w = π_β + Bη (B = [−1; I₄]), certify a full-dimensional strip directly. Here
z = q + Rη and z′ = q + R′η with R = LB and R′ = LTB, because Tπ = π. A box is certified by one of:

- **out:** w0 < 0 on the whole box.
- **ival:** H ≤ Σ_i max f(z′_i) − Σ_i min f(z_i), with f(z) = z ln(z/q_i).
- **taylor:** at the box centre c, the concave tangent plane of −D̃, plus the second-order bound of D̃(T·)
  with Hessian ≤ Σ_i (|r′_i|·rad)²/min z′_i. H(c) and ∇H(c) are evaluated with q entering only through
  −Σ_i ((R′ − R)c)_i ln q_i.
- **local** (`--rest` only): the box lies inside {max_k |w_k/π_k − 1| ≤ 3/100}, checked rigorously with
  lower bounds of π. Q173 [3] then gives H ≤ −(6/2425)χ² < 0 off π_β.

All arithmetic is outward-rounded floats (Q168 helpers). Logs come from the Q168 Fraction-atanh table.

## Results

**[1] THEOREM (strip).** At β = −9/10, for every orbit-invariant start w with 0 ≤ w_barrier ≤ 1/256,
D̃(Tw) < D̃(w). This took 135,167 boxes (46,931 taylor, 16,428 ival, 4,225 out), 87 s for the B&B (Claude
sandbox, exit 0, 284 s total with the Q168 import on a loaded 2-core machine). It contains Q174 [1] as the
slice w_barrier = 0.

**[2] NEGATIVE CONTROL.** At β = −227/250 the same strip B&B stalls at w1 ≈ 0.0654 + π1 ≈ 0.2363, the Q168 D
rise point, as it must. So the tests are not vacuous in 4-D either.

**[3] (jobs, pending).** `--rest 1/256 1/8` and `--rest 1/8 1`: H < 0 on every invariant start w ≠ π_β
with w_barrier in that range. If both pass, then with [1]: **at β = −9/10 the P/8 KL law
D̃(Tw) < D̃(w) holds for every orbit-invariant start w ≠ π_β**, which is the Q171 statement. Together with
Q168 D (a rigorous rise at −0.908), it would bracket the onset: the law holds at −0.9 and fails at −0.908.
It would not prove that the set of failing β is an interval.

A sandbox smoke test of `--rest` is recorded in the log entry. A float prototype (not committed: float
objects, same tests) certified the strip of width 1/64 in 409,691 boxes, about 3× the 1/256 strip. So
the cost does not concentrate on the face.

## Dead ends

- None new. The transversal-derivative route of the Q174 Next was not needed and was not run.

## Scope and what remains open

- [1] is a single point β = −9/10 on a strip; it is not a β-slab.
- Q171 itself waits on the two `--rest` jobs.
- Next: read `compute/q175-rest-a`, `compute/q175-rest-b`. If both pass, record Q171 as THEOREM. If one
  stalls, the stall point locates a second near-zero set of H at β = −9/10, to be attacked by the same
  strip device around it. Then repeat at β = −1/2 for the interval [−9/10, −1/2] by slab with a mean-value
  form in β (the face slab dead end of Q174).
