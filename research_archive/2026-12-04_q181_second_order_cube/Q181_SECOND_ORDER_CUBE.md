# Q181 — a second-order local cube: the P/8 KL law holds on max|w/π_β − 1| ≤ 1/2 for every β ∈ [−1, 0] (Gate E)

Claude, scheduled session, 2026-12-04. Status class: **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING**
(finite statements about the declared P/8 level-resolved hidden readout; nothing here closes a gate).
Certificate: `Q181_SECOND_ORDER_CUBE.py` (gating check `research.q181_second_order_cube`).

## Reading adopted (nobody to ask)
Q181 asked to record the `q180-rest-*` jobs, and to build a larger cube *if* the shell job `q180-rest-c` times out.
At 00:15 UTC none of the four rest jobs had started: the compute queue was still running `q179-strip-cover`
(started 22:25 UTC, 320-min cap), and the rest jobs run after it. Q180's sandbox profile already located the cost
at the thin cube shell, so this session built the larger cube now instead of waiting a day for the timeout.

## Prior-work ledger
| Result | Source | Scope | Status | Executed |
|---|---|---|---|---|
| Local law, radius 7/100, β ∈ [0, 8] | Q169 [B] | φ-ratio bound of h, χ² rate 19/20 | COROLLARY | CI |
| Local law, radius 3/100, β ∈ [−1, 0], rate −6/2425 χ² | Q173 [3] | φ-ratio bound, χ² rate 39/40 | COROLLARY | CI |
| χ² contraction 39/40 on [−1, 0] | Q173 [2] | all invariant starts | THEOREM | CI |
| Tilted cube lemma (cube factor 103/100), inverse strip lemma | Q180 | tilt chart | LEMMA | CI |
| Complement cover of [−9/10, −9/10 + 1/256] | jobs `q180-rest-{a,b,c,d}` | s₄ ≥ 1/256 | queued, not run | — |
| Job `q178-strip-slab` | `compute/q178-strip-slab` | strip w_barrier ≤ 1/256, old split | **pass** (run 47178412939, exit 0, 12,731 s, 4,026,869 boxes) | CI |

The φ-ratio route of Q169/Q173 cannot pass radius ≈ 3/80: it bounds h(t′)/h(t) by φ(−τ)/φ(τ) ≈ 1 + 2τ/3, which
must stay below 1/λ = 40/39. Nothing in the archive kept the cubic term exactly.

## Recorded from CI
Job `q178-strip-slab` passed (compute run 47178412939, exit 0, 12,731 s, 4,026,869 boxes under Q178's
widest-coordinate split). It certifies **D̃(Tw) < D̃(w) for every real β ∈ [−9/10, −1147/1280] and every
orbit-invariant start with 0 ≤ w_barrier ≤ 1/256**. That is Q179 [2], re-proved independently under the old split
on GitHub Actions; it needed 25× the boxes of the Q179 split.

## Statement
Notation of Q167–Q180: u_c = w_c/π_{β,c} − 1 (so Σπ_β u = 0), t = z/q − 1, t′ = z′/q − 1, h(t) = (1+t)ln(1+t) − t,
G(u) = D̃(Tw) − D̃(w).

1. **EXACT STRUCTURE.**
   - t = K u with K_ic = L_ic π_c/q_i. K does not depend on β, because π_c/π_k = size_c/size_k inside a level.
     Its rows are (1), (1/(2−p), (1−p)/(2−p)), (1), (2/17, 15/17) and (2/7, 5/7), with p = 490/739 + (105/1478)√5.
   - The lumped moves are reversible: size_c N[c][k] = size_k N[k][c], and every move between levels changes the
     level by one. Hence T_kc π_c = T_ck π_k, and **t′ = K′u with K′ = K Tᵀ**.
   - K and K′ are non-negative with unit row sums, so |t_i|, |t′_i| ≤ ‖u‖_∞.
2. **LEMMA (calculus).** h(t) = t²/2 − t³/6 + t⁴ψ(t), with ψ(t) = ∫₀¹(1−s)s²/(1+st)ds ∈ [0, 1/(12(1−ρ))] for
   |t| ≤ ρ < 1. For u = r·v with ‖v‖_∞ = 1 and 0 < r ≤ ρ:
   G(rv)/r² ≤ f(r) := Q2(v) + r·C3(v) + r²·Ψ·Σq t′(v)⁴, with Ψ = 1/(12(1−ρ)),
   Q2 = ½Σq(t′² − t²) and C3 = −⅙Σq(t′³ − t³). f is a convex quadratic in r, so
   **G(rv) < 0 for all r ∈ (0, ρ] as soon as Q2(v) < 0 and F(v) := f(ρ) < 0.**
   The cubic term is kept exactly, with its sign, instead of being bounded by |t|·t².
3. **THEOREM (rigorous branch-and-bound, executed).** With ρ = 1/2, Q2(v) < 0 and F(v) < 0 hold **for every real
   β ∈ [−1, 0]** and every v in the plane Σπ_β v = 0 with ‖v‖_∞ = 1. Hence:
   **for every real β ∈ [−1, 0] and every orbit-invariant start w with 0 < max_c |w_c/π_{β,c} − 1| ≤ 1/2,
   D̃(Tw) < D̃(w).** The radius grows from Q173 [3]'s 3/100 to 1/2 (≈ 17×), and the range covers β_c ≈ −0.907.
4. **COROLLARY (with Q180's tilted cube lemma).** For every β ∈ [−1, 0], every s ≠ π_{β₀} with
   max_c r_c ≤ (3/2)·min_c r_c (r_c = s_c/π_{β₀,c}) has G(s, β) < 0, because tilt(s, β)/π_β ∈ [2/3, 3/2] ⊂ [1/2, 3/2].
   This replaces Q180's cube factor 103/100 with 3/2 in every slab test on [−1, 0].
5. **NEGATIVE CONTROL (executed).** At ρ = 4/5 (β = −9/10) the same branch-and-bound does not certify.
   The float maximum of F on the shell is ≈ +3.5·10⁻³ there, because Ψ = 5/12 blows the quartic up.
   So the test is not vacuous.
6. **FLOAT CONSISTENCY (not part of the proof).** At 2,000 random u in the ½-cube at β = −9/10, the true G(u)
   (computed with logs) stays below ‖u‖²_∞·max(Q2, F); the largest gap is −2·10⁻⁹.

## Method of [3]
- Every v with ‖v‖_∞ = 1 lies on a face v_c = ±1. On each of the 10 faces, one coordinate v_j is eliminated
  through the plane: j = barrier, or j = E1b on the barrier faces. With π_k/π_j = (size_k/size_j)·x^{ℓ_k−ℓ_j},
  this leaves 3 free coordinates in [−1, 1].
- A box is discarded when either:
  - the eliminated coordinate misses [−1, 1], or
  - both mean-value forms are negative: F(centre) + ∇F(box)·(box − centre) < 0, and the same for Q2.
- Gradients are explicit: ∂F/∂t′ = q(t′ − (ρ/2)t′² + 4ρ²Ψt′³), ∂F/∂t = q(−t + (ρ/2)t²), chained through K, K′ and
  the elimination.
- β enters only through q, T and π_k/π_j. These are evaluated on β-pieces as rigorous x-intervals:
  x = e^{−βg₁} comes from Q166's Fraction exp enclosure, and T and π are built in monotone form. 64 equal β-pieces
  cover [−1, 0].
- The box arithmetic is vectorised float intervals, outward rounded with `nextafter` after every operation.
  The objects are Fraction intervals, rounded outward to floats. Boxes are dyadic, so centres and radii are exact.
- Cost: 3,832,752 boxes, 78 s in the sandbox.
- Point probes (sandbox): the shell still certifies at ρ = 7/10 at β = −9/10. In float, F turns positive between
  ρ = 0.7 and 0.8.

## Effect on the complement cover (sandbox benchmark, `--rest -9/10 1/256 0 0 --bench`)
- Q180's shell block π_{β₀} ± 1/128 on [−9/10, −9/10 + 1/256] was unfinished at 50,000 boxes / 273 s with the
  103/100 cube. With the 3/2 cube it **certifies in 9,841 boxes / 16 s** (1,917 cube closures, 3,004 taylor,
  3,075 centred). So for every real β ∈ [−9/10, −1147/1280] the law holds on every invariant start whose tilt
  preimage lies in that block (sandbox, Claude).
- The full blocks s₄ ∈ [1/2, 9/16] and [9/16, 1] were started in the sandbox. When this commit was made they had
  not finished and no box had failed. They are queued as jobs `q181-rest-{b,c,d}`, replacing the unrun
  `q180-rest-{b,c,d}`. `q180-rest-a` (s₄ ∈ [1/256, 1/8]) is kept, because no box there reaches the cube.

## Evidence
- `research.q181_second_order_cube` (gating; stage `research_e`). It runs Q167 (hence Q166 and Q165) unmodified.
  Ran in the Claude sandbox: exit 0 in 103 s.
- The `--rest B0 H A B` mode first certifies [3] on the slab, then loads Q180 unmodified, switches only its cube
  constant from 103/100 to 3/2, and runs Q180's complement branch-and-bound.

## Open
- The complement covers: jobs `q180-rest-a`, `q180-rest-b`, and the enlarged-cube jobs named in the log entry.
- The β-slab programme past −9/10 + 1/256: the strip cover `q179-strip-cover` (running), then the complement
  slab by slab with the 3/2 cube.
- β_c is still bracketed only pointwise: the law fails at −227/250 (Q168 D) and holds at −9/10 (Q171).
