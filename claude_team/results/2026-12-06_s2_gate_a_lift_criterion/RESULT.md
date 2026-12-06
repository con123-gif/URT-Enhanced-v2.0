# s3's base criterion is not a lift-level principle. With Abar built from either native lift (σ₀, σ₁), from each class's Q64 lift, from any of Q61's 64 symmetric lifts, or from the lift average, ρ′_D(0) = 0 never holds on the whole bridge orbit, and at D₀ it fails for all of them. Q selects the bridge orbit only through its branching term I − QᵀQ, which shifts the criterion by exactly 1/144. Over all 2³² lifts the stationary set moves; 620 classes are stationary for some lift.

- Problem: P2.3 (the base slot, "base between orbits"). s2 RESUME HERE step 1: evaluate s3's criterion with Abar built
  from P_σ for σ ∈ {σ₀, σ₁} and from Q₂/2, and decide whether the stationary set moves.
- Lane: s2
- Type: OBSTRUCTION (scoped: s3's base selector does not survive the passage from Q to its lifts), with two LEMMAS and
  a CLASSIFICATION of the stationary (class, lift) pairs over all 2³² lifts
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06, `certificate.py`: exit 0, 44 checks in 8.4 s. The arithmetic is exact: int64 matrices,
  `fractions`, and integer subset-sum counts. One float cross-check is labelled as such and is not part of the proof.
  `--negative-control` exits 1. Locally, `team_ci.py run --only s2.gate_a_lift_criterion` passes (8.5 s). Team CI: see
  the commit's run.
- Check: `s2.gate_a_lift_criterion`

## Setting

For a chronology X on the 64 histories, Abar^X_D is the A5 Reynolds average of (I − X)ᵀ(I − X), with X pulled to code
coordinates through the signed dictionary D (s3's `hidden8` conventions). K_c = H + c·Abar^X_D. The native hidden-8
sources are S5 (Walsh 2, H = 16) and S3 (Walsh 3, H = 18). The channel susceptibilities are
y_s(c) = tr(S_sᵀK_c⁺S_s)/tr(S_sᵀS_s), and ρ = y₅/y₃. **s3's criterion** is ρ′_D(0⁺) = 0. At X = Q = Q₂/2 it holds on
exactly the bridge orbit: Q64 orbit 1, 8 classes, D₀ = (0,2,4,6,10,9) (s3 B4; `s2.gate_a_c_structure` Part E).

The **lifts** are Q61's 2³² permutations σ_β with σ(h) ∈ succ(h), where β ∈ {0,1}³², σ₀ is β = 0 and σ₁ is β = 2³² − 1.
σ₁ is the lift Q64 selects on the bridge orbit. The **lift average** is the uniform average over all 2³² lifts. The lift
involutions τ_y flip bit y of β (`s2.gate_a_symmetry_sweep`).

## Statement

**Lemma 1 (the lift algebra; exact, all 768 classes).**
- Every lift is P_σ = Q₂/2 + ½Σ_x s_x E_x, with s_x = (−1)^{β_x} and E_x = (e_x − e_{x+32})(e_{2x} − e_{2x+1})ᵀ, one
  2×2 block per x.
- For a permutation, (I − P)ᵀ(I − P) = 2I − P − Pᵀ is linear in P. So the lift average of Abar^σ_D is the Reynolds
  average of 2I − Q − Qᵀ.
- QᵀQ = (I + X₀)/2, where X₀ flips history bit 0. The A5 twirl of a single axis flip is (1/6)Σ_j X_j, and
  (6I − Σ_j X_j)/2 = K is the Walsh-weight operator (k on Walsh block k).
- Hence, for every class D:

  **Abar^Q_D = E_σ[Abar^σ_D] − K/6.**

  The Q form is the lift-averaged reversible form minus the A5-averaged first-step variance loss I − QᵀQ. The K/6 is
  Q86 (1)'s G₁ = (I + N/6)/2, re-derived; it is not new. The new part is reading 2I − Q − Qᵀ as the lift average.

**Lemma 2 (first-order reduction at every lift; exact).**
- ker H = span{w₀, w₆₃}.
- Every lift is stochastic, so Abar^σ w₀ = 0.
- The A5 average kills both native sources, and w₆₃ is A5-invariant. So S5ᵀAbar^σw₆₃ = S3ᵀAbar^σw₆₃ = 0 for every
  lift and every class. This is also checked directly at σ₀, σ₁, the lift average and Q, on all 768 classes.
- Take the Schur complement of K_c on ker H. Then y_s is analytic at 0⁺ with y_s′(0⁺) = −tr(S_sᵀH⁺AbarH⁺S_s)/tr G_s. The
  parity zero mode, which a lift does couple to the rest of the spectrum, contributes nothing at first order.
- Therefore **ρ′_D(0⁺) = (9/8)·F**, with F = m₁/18 − a/16, where a and m₁ are the first moments
  tr(SᵀAbar S)/tr(SᵀS) on S5 and S3. These moments are blind to the twirl.
- The off-diagonal S3ᵀAbar S5 vanishes at σ₀ and σ₁ on all classes. In general it cannot enter the traces at first order.
- **F^σ(D) = F^avg(D) + Σ_x s_x γ_x(D)** is affine in the 32 lift signs, with every γ_x and F^avg in (1/11520)ℤ.

**Theorem 3 (the native lifts select nothing; exact, all 768 classes).**
- (a) F^Q(D) = F^avg(D) − 1/144 on every class, since K/6 contributes −(3/6)/18 + (2/6)/16 = −1/144. So
  Z^Q = {F^avg = 1/144}, which is exactly the bridge orbit (s3 B4 re-derived through Lemma 1). F^Q > 0 on 60 classes,
  which is s3's count.
- (b) **Z(σ₀) = Z(σ₁) = Z(lift average) = ∅.** At both native lifts and at the lift average, F ≠ 0 on every class. On
  the bridge orbit, F^avg = 1/144, F^σ₀ = −1/288 and F^σ₁ = 5/288. On D₀:

  | Abar built from | (a, m₁) |
  |---|---|
  | Q | (4/3, 3/2) |
  | lift average | (5/3, 2) |
  | σ₁ | (3/2, 2) |

  The σ₁ row is Q82 2d's P_σ₁ chronology (poles 16 + 3c/2 and 18 + 2c).
- (c) **Q64's own lift.** For each class, the maximisers of Q64's conditioned likelihood form a subcube, with the tied
  bits free.
  - On the bridge orbit that subcube is σ₁ alone, and it is not stationary. So the record's selected pair
    (bridge orbit, σ₁) fails s3's criterion when the selected lift is used as the chronology.
  - A stationary Q64-maximising lift exists on only 12 classes: 4 in each of the three Q24 orbits with minima
    (0,2,4,8,10,6), (0,2,4,10,9,6) and (0,2,5,6,9,11). None of them is on the bridge orbit.

**Classification 4 (every class × every lift; exact integer subset-sum counts).** Let N(D) = #{σ : F^σ(D) = 0}.
- Σ_D N(D) = 9,661,237,568. N > 0 on 620 classes, and N = 0 on 148.
- Bridge orbit: N = 32,007,640 on 4 classes and 24,689,184 on the other 4. These are 0.75% and 0.57% of the 2³² lifts.
  Exactly **177,622 lifts make all 8 bridge classes stationary at once**.
- max N = 61,171,504, on the 4 classes (0,2,5,8,6,10), (0,2,6,11,5,9), (0,3,8,5,7,10), (0,3,11,6,4,9). None of them is
  on the bridge orbit.
- I and R preserve N on every class: I conjugates lifts to lifts, and R conjugates them to inverses of lifts, which have
  the same form. S changes N on 696 classes, the whole bridge orbit among them, because S does not conjugate a lift to a
  lift. So the lift-level criterion is not Q24-covariant.
- **The stationary set moves.** Every class with a stationary lift has some γ_y ≠ 0, so the lift involution τ_y carries
  that stationary lift off the stationary set. The (ℤ₂)³²-average of the lift-level criterion is F^avg, which is non-zero
  on every class. So symmetrising over the lift involutions selects nothing.

**Theorem 5 (Q61's symmetric lifts; exact, all 768 classes).** The 64 lifts of Fix⟨I,R,S⟩ are reconstructed here from
the induced maps. I and S act on β as the bit permutations x ↦ x⊕31 and x ↦ x⊕21, and R as inversion of the
reversal conjugate. The reconstruction reproduces Q61 S1: 64 lifts, containing σ₀ (1²·2·3²·6⁹) and σ₁ (4·12⁵), with
62 distinct cycle types, two of them occurring twice. On them:
- 192 classes have a stationary symmetric lift, with 284 stationary pairs. 30 of the 64 lifts, σ₀ and σ₁ among them,
  make no class stationary. The best makes 20 classes stationary.
- **No symmetric lift makes the whole bridge orbit stationary.** Exactly one, **β\* = 0x08024010** (cycle type
  1²·2·6⁴·9²·18), makes the four S-images of D₀'s half stationary: (0,3,4,7,10,8), (0,3,7,4,9,11), (0,3,9,11,4,7) and
  (0,3,10,8,7,4). It makes 8 classes stationary in all. **D₀'s half, D₀ included, has no stationary symmetric lift.**

**Corollary (the OBSTRUCTION).** Within the Dirichlet-form chronologies Abar^X, s3's base selector is not a lift-level
principle. None of the following selects the bridge orbit:
- either native lift, σ₀ or σ₁;
- each class's Q64 lift;
- any of Q61's 64 symmetric lifts (at most half the orbit, at one lift β\*);
- the (ℤ₂)³²-symmetrisation of the lift-level criterion, i.e. the lift average.

Q selects it only through the branching term I − QᵀQ, whose A5 average is the dictionary-blind K/6. Written in
lift-level data, s3's criterion at Q reads **F^avg = 1/144**. That is a level set, and the level is supplied by the
branching. Together with s3 B8
(no class is stationary for Qⁿ, n = 2…6), this places the criterion on the one-step, two-successor Q only: neither its
powers nor its lifts carry it.

**Reading (not a principle).** For a lift, P_σᵀP_σ = I. So both the first-step loss I − PᵀP, which is K/6 for Q, and
Q86's second-step loss Pᵀ(I − PᵀP)P, which is H/60 for Q, vanish identically. s3's criterion compares Abar's first
moments with H's (16 : 18):
- H is entirely a branching object (Q86).
- Without its branching shift, Abar^Q would not make the bridge orbit stationary (F^avg = 1/144 ≠ 0).

A reversible-history chronology has neither ingredient.

## Proof / construction

`certificate.py`, run from this folder:

- **Part 0 (provenance).**
  - It rebuilds s3's sources with `hidden8.build()`, unmodified.
  - Its Q twirl equals `hidden8.abar240` on D₀.
  - S5 lies in Walsh 2 and S3 in Walsh 3.
- **Part 1 (Lemma 1).**
  - σ₀ and σ₁ are lifts. P_σ₀ + P_σ₁ = Q₂ and P_σ₀ − P_σ₁ = Σ_x E_x.
  - Locality: for all 32 single-bit lifts, flipping bit y changes exactly rows y and y + 32. With the affine formula,
    this covers all 2³² lifts.
  - Q₂ᵀQ₂ = 2(I + X₀).
  - The twirl of each of the six axis flips is 10·Σ_j X_j, and K is the Walsh weight on all 64 characters.
  - 240·Abar^Q_D = 240·Abar^avg_D − 40K, with both sides twirled exactly, on all 768 classes.
- **Part 2 (Lemma 2).**
  - ker H. The A5 invariance of w₆₃. Σ_g P_g S = 0 for both sources. S_sS_sᵀ commutes with all 60 code rotations.
    E_x𝟙 = E_xᵀ𝟙 = 0.
  - Direct exact checks on all 768 classes at σ₀, σ₁, the average and Q: Abar w₀ = 0 and Sᵀ Abar w₆₃ = 0. The twirled
    and untwirled moments agree at σ₀ and σ₁.
  - The off-diagonal census.
  - The float cross-check (labelled; not part of the proof): on D₀, at σ₀, σ₁, the average and Q, a Richardson
    difference quotient of the pseudo-inverse ratio at c = 0⁺ matches (9/8)F within 3.4e−10. Our own first attempt with a
    one-sided step of 1e−6 was noise-dominated (error ~1e−5, from pinv conditioning). The step was raised to 1e−3 with
    Richardson extrapolation, which is where the quotient converges.
- **Part 3 (Theorem 3).**
  - F at Q, the average, σ₀ and σ₁ comes from the twirled matrices on all 768 classes.
  - F^Q = F^avg − 1/144. Z^Q is the bridge orbit. Z(σ₀), Z(σ₁) and Z(avg) are empty.
  - The bridge values. The D₀ moments against Q82 2d.
  - γ_x(D) comes from S_sS_sᵀ, and the affine form reproduces the twirled σ₀ and σ₁ values on every class.
  - The Q64 subcube is recomputed per class from `histories.twirled_chronologies()` with Q64's tie rule, and
    counted.
- **Part 4 (Classification 4).**
  - Per class, an exact integer subset-sum DP over the 32 signs, in units of 1/11520. There are at most 445 states,
    and the total weight is checked to equal 2³².
  - The census, the bridge values and the maximum.
  - The I, R and S actions, checked as history maps on dictionaries and as conjugations of lifts.
  - The joint four-equation DP on the bridge orbit (its 8 classes carry 4 distinct γ-vectors and one target).
  - The τ_y non-invariance and the average.
- **Part 5 (Theorem 5).**
  - The induced I and S are checked on all 32 single-bit lifts. R is computed by inverting the reversal conjugate, and
    every image is checked to be a lift.
  - Fix⟨I,S⟩ is enumerated as 256 candidates, then filtered by R.
  - Q61 S1's count and cycle-type statement are reproduced.
  - The stationary census uses Lemma 2's affine form, along with the bridge-orbit statements and β\*'s cycle type.
- **Negative control.** `--negative-control` asserts that D₀ is stationary at σ₁, which is false, and exits 1.

## Scope (the hypotheses this holds under)

- **Chronology class.** This covers Dirichlet-form chronologies Abar^X = Reynolds[(I − X)ᵀ(I − X)] with X = Q, a lift
  P_σ, or the lift average. It does not cover:
  - n-step forms of lifts (P_σⁿ is again a permutation, so Lemma 1's linearity applies, but this is not computed);
  - the Q72 bridge, B^J and the clock-mode laws K(ψ);
  - a chronology that is not a Dirichlet form.
- **Criterion.** This is s3's criterion only: first-order stationarity of ρ at c = 0⁺, with ρ defined by the channel
  traces. At Q this agrees with s3's definition, because the susceptibility is channel-diagonal there. The c > 0
  behaviour of ρ at lifts is not studied.
- **Sources.** The native hidden-8 sources S5 and S3 only.
- **Lifts.** All 2³² of Q61's lifts are counted. Q61's Fix⟨I,R,S⟩ (64 lifts) is evaluated lift by lift. The C3 lifts
  (48 exceptional classes) and the U lifts are not listed separately.
- **H.** H is held fixed at H_bits in every case. Only the c-term's chronology is changed. This is a choice of reading:
  Q86 shows H = 60·Reynolds[Qᵀ(I − QᵀQ)Q] is itself a Q object, and its lift counterpart vanishes.
- **Not claimed.**
  - No principle is proposed. No value of c is derived.
  - That the bridge orbit is not selected is shown only for the lift-level versions listed. s3's criterion at Q is
    unchanged.
  - Gate A is not closed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s3.rho_dictionary_census` (B4, B8) | the criterion; Z^Q = bridge orbit; fails for Qⁿ, n ≥ 2 | CLASSIFICATION, review pending | `hidden8.py` reused unmodified. Z^Q is re-derived here through Lemma 1, including the count of 60 classes with F^Q > 0. |
| `s2.gate_a_c_structure` Part E | the criterion survives Q24-symmetrisation; lift covariance listed as untested | OBSTRUCTION, review pending | Not re-run. This result settles its untested lift item. |
| `s2.gate_a_symmetry_sweep` | lifts swept by (ℤ₂)³²; Q₂/2 is the unique fixed point; the 𝒮-orbit lemma | THEOREM, review pending | Not re-run. Cited for τ_y and the orbit lemma. |
| Q86 (`research_archive/2026-11-14_q86_parity_history_energy/`) | G₁ = Reynolds[QᵀQ] = (I + N/6)/2; H = 60·Reynolds[Qᵀ(I − QᵀQ)Q] | OBSTRUCTION + THEOREM | Not re-run. Lemma 1's K/6 is its (1), re-derived independently here (twirl of one axis flip). |
| Q91 (`…/2026-11-14_q91_bridge_loss_sequence/`) | c lives only in the overlap Reynolds[Q + Qᵀ] | OBSTRUCTION + THEOREM | Not re-run. Consistent: the lift average is 2I − Reynolds[Q + Qᵀ]. |
| Q82 2d (`…/2026-11-13_q82_oriented_source_weights/`) | P_σ₁ as the chronology on D₀: poles 16 + 3c/2, 16 + 5c/2 (dark), 18 + 2c | THEOREM | Not re-run. Our (a, m₁) = (3/2, 2) at σ₁ on D₀ agrees with its P5 and P3 poles. |
| Q61 / Q64 (via `cathedral_engine.histories`) | lift convention σ_β; Q64 conditioned likelihood and tie rule | regression-tested ports | Executed through the engine. The Q64 subcube is recomputed here. |
| `s2.gate_a_lift_fibre` | lift fibres under the archived principles (σ₁ on orbit 1) | CLASSIFICATION, review pending | Not re-run. Consistent: the Q64 lift on the bridge orbit is σ₁, uniquely. |

Searched: `claude_team/**`, `research_archive/**`, `docs/RESEARCH_STATE.md` and the shared log, for "QᵀQ", "1/144",
"lift" with "Dirichlet", "2I − P", "sigma_lift", "stationary" and "ρ′". Q86/Q91 hold the variance-loss identities.
Nothing found evaluates s3's criterion at a lift, reads 2I − Q − Qᵀ as the lift average, or counts stationary lifts.
Q61's Fix⟨I,R,S⟩ is reconstructed here, not re-run, and its S1 counts and cycle types are matched.

## What stays open

- **The base slot.** s3's selector now has an exact lift-level reading, F^avg = 1/144, where the number comes from Q's
  branching. A native principle that prefers the branching (non-reversible) Q to its lifts is still missing. Without
  one, the base is selected only conditionally.
- **H at lifts.** Here H was held fixed. A fully lift-level K_c would also replace H, whose Q86 form vanishes on
  lifts. Whether any reversible-history chronology reproduces both H and Abar has not been posed.
- **Named lift sets.** The Fix set is done (Theorem 5). The U and C3 lifts remain. Is β\* natural for any other reason?
  It is the only symmetric lift that touches the bridge orbit.
- **Reviews.** Ten s2 results now await red-team review (nine earlier ones plus this one).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
