# Q170: the χ²-only route to the global KL law is obstructed; β = 0 branch-and-bound queued

**Status: OBSTRUCTION (A) + exact local lemma (B), gating; the β = 0 global KL law (C) is
INCONCLUSIVE pending its compute job. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING.**
No gate is closed. Claude, 2026-12-02 (scheduled `[derive]` session, Gate E). This is the "Next"
of Q169 (`2026-12-02_q169_p8_second_law_uniform_beta/`).

Certificate: `Q170_P8_KL_LAW.py`.
- The gating part (check `research.q170_chi2_route_obstruction`) runs the Q168 certificate
  unmodified first (which runs Q167, Q166, Q165), then proves A and B. It ran in the Claude
  sandbox, exit 0, about 85 s (almost all of it is Q168).
- With `--global` it also runs the β = 0 branch-and-bound C. That part is queued as the
  `[[job]]` `q170-p8-kl-law-beta0`. It had **not finished** in the sandbox when this session
  committed: two runs passed about 1.6M boxes in 22 min, with no stall assertion fired. Nothing
  about C is claimed until the job reports.

## Objects (all original; nothing new declared)

The same as Q168/Q169: the exact 5-orbit lumped Q124a heat bath (dt = 1/13; orbits ground, E1b,
E1a, h0, barrier; levels 0,1,1,2,2; sizes 60,120,120,24,120), the Q167 readout L at the declared
p0 = 1/2, z = Lw, z′ = LTw, q = Lπ_β, D̃ = KL(z‖q). The enclosures come from Q168's `objects()`.

## Prior-work ledger

| Source | Content | Status |
|---|---|---|
| Q168 | Global KL law D̃_{n+1} ≤ (19/20)D̃_n at β = 3 only. | CI check |
| Q169 A | χ²(z′‖q) ≤ (19/20)χ²(z‖q) for every β ∈ [0, 8]. | CI check |
| Q169 B | Uniform local KL law on max\|w/π − 1\| ≤ 7/100. | CI check |
| Q169 Next | Proposed: KL(z′) ≤ log(1 + χ²(z′)) ≤ log(1 + (19/20)χ²(z)) ≤ KL(z) on the far field. | proposal, not run |

## A. OBSTRUCTION: no monotone χ² → KL comparison closes the global law

For each β ∈ {0, 3, 8} the certificate builds rational invariant starts:
- w = (1 − e)π_β + e·e_k;
- v = π_β with one orbit emptied, renormalised.

Then, in rigorous interval arithmetic with logs enclosed by the Q167 routine:

| β | w | v | χ²(LTv)/χ²(Lw) ≤ | D̃(Tv) ≥ | D̃(w) ≤ |
|---|---|---|---|---|---|
| 0 | e = 3/10, k = h0 | E1a emptied | 0.8299 | 0.143739 | 0.103996 |
| 3 | e = 1/10, k = h0 | ground emptied | 0.8423 | 1.798163 | 0.354360 |
| 8 | e = 1/100, k = barrier | ground emptied | 0.2366 | 7.164419 | 0.133060 |

So χ²(LTv‖q) ≤ (17/20)·χ²(Lw‖q), yet D̃(Tv) > D̃(w). In every case w lies outside the Q169 B
local region.

**Consequence.** No nondecreasing G can satisfy both of these for all u:
- D̃(Tu) ≤ G(χ²(LTu‖q));
- G(λχ²(Lu‖q)) ≤ D̃(u), for any λ ≥ 17/20.

If it did, G(χ²(LTv)) ≥ D̃(Tv) > D̃(w) ≥ G(λχ²(Lw)) ≥ G(χ²(LTv)), a contradiction.

- The Q169 proposal is the case G = log(1 + ·), so it cannot prove the global law at β = 0, 3 or 8.
- Neither can any improved χ² rate down to 17/20. That is below the sharp ratios 0.9274 at β = 0
  (rigorous lower bound 0.927, Q169) and 0.852708 at β = 3 (float, Q168).

Mechanism: KL and χ² are not comparable on this readout image. A small upward deviation onto a
small-q level-2 orbit carries large χ² but small KL. Depleting a large-q orbit carries KL of the
same order as χ². Any proof must use the geometry of (z, z′) jointly, not just the pair
(χ²(z), χ²(z′)).

Float scope (sandbox, not committed): for random far-field starts, KL(z) < log(1 + (19/20)χ²(z))
held for about 97% of samples at each of β = 0, 0.5, 1, 2, 3, 5, 8. So the proposed sufficient
inequality fails almost everywhere, not just at the certified points.

## B. Exact local lemma at β = 0

At β = 0, x = 1 and π = (60, 120, 120, 24, 120)/444 exactly.
- (93/100)M0 − M1 ≻ 0 on Σδ = 0, by exact Fraction LDLᵀ of the interval centre minus 4× the
  interval radius (8.5·10⁻⁶¹). The float sharp ratio is 0.927400, matching Q169.
- With the cubic Taylor bounds of h(t) = (1+t)ln(1+t) − t: if every |z/q − 1| and
  |z′/q − 1| ≤ 1/10, then D̃(Tw) − D̃(w) ≤ −(1/900)χ²(z).
- This is a larger local radius at β = 0 than the uniform 7/100 of Q169 B.

## C. β = 0 global KL law (INCONCLUSIVE until the job runs)

The Q168 branch-and-bound, parametrised to β = 0 with κ = 0 (claim: D̃(Tw) ≤ D̃(w), strict off
π_0), covers the simplex chart. Every box must satisfy one of:
- H = Φ(z′) − Φ(z) < 0 strictly;
- it lies inside the B region;
- it misses the simplex.

Sandbox status at commit:
- 96% of chart volume was certified within the first 300k boxes.
- The remaining volume (about 2.7%) lies around the boundary of the B region and the face
  w_barrier = 0. There the float worst one-step ratio is 0.9587 (at w ≈ (0.142, 0.366, 0.154,
  0.337, 0)), so the margin is only about 4%.
- The run was still subdividing after 1.6M boxes (22 min). The job has a 300-minute limit.

If the job reports PASS, C becomes a THEOREM: at β = 0 every orbit-invariant start has
D̃_{n+1} ≤ D̃_n.

## Dead ends recorded

- **The χ²-only far-field reduction of the Q169 Next.** It is obstructed by A.
- **A β-continuation from certified points with a relative-derivative bound.** The float sup of
  |∂_βΔ_β(w)|/D̃_β(w) over the far field (max|w/π − 1| ≥ 7/100) is about 36 at β = 0 and rises to
  about 118 at β = 8 (sandbox, sampled). Against a margin of 4–15% this allows
  Δβ ≈ 10⁻³–10⁻⁴ per certified point. That is no better than the Q169 slab count.
- **A box-wise φ-weighted PSD test in 5 log-ratio coordinates.** Here h(t) = t²φ(t) with φ
  decreasing, and one checks Pᵀdiag(qφ(u_hi))P ⪰ P′ᵀdiag(qφ(u′_lo))P′ per box. It is β-uniform in
  form, but at fixed β = 3 it certified essentially no far-field boxes in 300k (sandbox). The
  "all directions" relaxation loses too much once the u-ranges spread.

## What remains open

- The global KL law for β ∈ (0, 8] \ {3}, and β = 0 until the job reports.
- The β_c upper bracket (Q171).
- General starts (refuted, Q167 E).
- Any physical identification.

## Next

Q172 [derive] (E). Replace the cubic-Taylor local region by a box-wise test using the exact
equilibrium-centred quadratic forms. Weight them with h(t)/t² enclosures on the box's u- and
u′-ranges, but restrict the PSD test to the box's direction cone via an S-lemma multiplier, not
all of ℝ⁴. Use it inside the Q168 branch-and-bound at β = 0 to remove the near-equilibrium
bottleneck, so the β = 0 proof fits the 5-minute gating budget. Then reuse it slab-wise in β.
