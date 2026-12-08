# Does the spatial loss determine the angular coupling?

8 December 2026 · Independent finite calculation for Cornelius Lytollis’s Cathedral / Pure URT programme

**Result.** A local response rule on the centred icosahedron gives exactly 80π/(1053φ). Its centre occupancy follows from the actual rates, without an occupancy controller. The unperturbed spatial action, spin ground states, angular clock and calibrated pair field permit other responses. A necessary and sufficient condition below identifies precisely when this experiment gives the historical rail.

## The angular experiment

On the unweighted icosahedral shell the two odd three-dimensional spring sectors have stiffnesses 5−√5 and 5+√5. With equal inertias, the slow sector advances by θ = π/φ during a fast half-cycle. Including the spokes as additional oscillator springs would define a different experiment. For the archived centre-to-shell spin coupling φ, the 60 spin ground states each have eight spokes aligned with the centre and four opposed. Take any one ground state. An unforced departure along a uniform spoke gives a sign X with P(+)=2/3, P(−)=1/3 and mean m=1/3. Successive departures are independent at zero field.

Use the continuous-time centred walk. From the centre the total departure rate is 12. From any outer vertex the rate of return to the centre is 1. For a new departure, choose its sign from a two-sign transition rule, then choose uniformly within the given sign. The twelve outgoing rates still sum to 12. Writing I_c for the indicator of being at the centre, the generator satisfies L I_c = 1−13I_c. This fixes the stationary centre probability p=1/13 for every field value. The exponential centre holding time is independent of the stored sign. The field can be applied successively on a single trajectory. No repeated uniform restart is needed.

Write B=XY for two successive departure signs. The signed angular readout is θ times B when observed at the centre and zero otherwise. It can use the last two completed departures. With the shell clock independent of the walk, its steady value is pθ E_h[B]. An angular susceptibility is the derivative of this value at zero field h.

## One calibration and three exact source laws

Calibrate h by the adjacent-sign table w: w₊₊w₋₋/(w₊₋w₋₊)=exp(4h). This fixes the strength of the interaction between the two signs. It leaves room for the individual sign population to respond. All three laws share this calibration, the original independent departure probabilities, the same shell oscillator and the same centre residence time. Each has a positive, reversible two-sign Markov realization near zero field.

1. **Bias the next spoke locally.** If the old sign is i, choose the new sign j with probability proportional to pⱼ exp(hij). The old sign normalizes its own row. At stationarity the adjacent pair has weight pᵢpⱼ exp(hij)/M, with M=cosh h + m² sinh h. This follows from detailed balance of the sign chain. Its pair susceptibility is (log M)″(0)=1−m⁴=80/81. Thus the local experiment exactly recovers the December 4 result in continuous operation.
2. **Keep the individual sign populations fixed.** A balanced correlation probe keeps the stationary plus and minus fractions fixed while changing their pairing. The two unlike-sign probabilities both equal w. The like-sign probabilities are p₊−w and p₋−w. The calibration determines w uniquely near the unperturbed value p₊p₋, through (p₊−w)(p₋−w)=exp(4h)w². Dividing this pair table by its row marginals gives the transition probabilities. The pair susceptibility is (1−m²)²=64/81. Both this result and the local one give positive gaps below the classical rail 3/20.
3. **Bias the entire history.** A sustained field couples to the sum of the overlapping products XₙXₙ₊₁. The stationary path response comes from the largest eigenvalue of the positive symmetric matrix Tᵢⱼ=√(pᵢpⱼ) exp(hij). Its stochastic realization is Pᵢⱼ=Tᵢⱼvⱼ/(λvᵢ) for the positive eigenvector v. The stationary pair table is proportional to vᵢTᵢⱼvⱼ, hence it has the same field calibration. At zero field the adjacent products have covariance m²−m⁴=8/81 at lag one and zero covariance for lags two and above. The integrated response is 80/81+2(8/81)=32/27. Its value above one is allowed for an integrated susceptibility.

## Complete identification test within this class

For any differentiable stationary binary process let m(h) denote its single-sign mean and b(h) its adjacent product mean. The pair table is fixed by these two quantities. Its diagonal entries are (1±2m+b)/4 and its off-diagonal entries are (1−b)/4. Start from independent signs. Differentiating the cross-odds calibration at zero gives exactly

    b′(0) = (1−m²)² + 2m m′(0).

For the native 8:4 counts the angular response is therefore

    δ = π/(13φ) · [64/81 + (2/3)m′(0)].

Consequently δ=80π/(1053φ) **if and only if** m′(0)=8/27. The fixed-population and sustained-path laws give m′(0)=0 and 16/27, respectively. The test needs only first-order calibration and stationarity of adjacent signs. Its physical use presumes the specified angular and centre readouts. It does not assume that an experiment elsewhere in the full theory must measure this observable.

## Cross-check against the full action

The previously checked spatial filter has positive gains 1/2 and 1/6 on two four-dimensional sectors. The relative determinant is 1/81. Under the same charge-one clock rotation on both sectors, both determinants gain the same phase and their relative phase stays zero. An ordinary phase of this ratio therefore cannot explain the angular rail.

For the November 7 all-five action at fixed clock twist, the classical minimum is exactly zero at every total holonomy. A separate quantum-statistical interpretation can also be decided: with the ordinary finite-dimensional bosonic Euclidean measure at any inverse temperature β>0, factor out the exactly free paths in 47 charge-one and two charge-two carrier directions. The remaining nonlinear partition function is finite and is strictly maximized by trivial total holonomy. The factorization is exact and does not introduce an infrared mass. Away from singular twists the free multiplier is proportional to (2−2cos Φ)⁻⁴⁷(2−2cos 2Φ)⁻². At singular twists the unrestricted integral diverges. A maximum over backgrounds and a sharp angle for every sample are distinct statements.

**Why the nonlinear result holds.** The retained onsite potential is confining. Its geometry has positive stiffness; the history quadratic form is at least 10I; completing its source square controls the nonlinear term; the entropy feedback is nonnegative. The common U(1) action preserves the real onsite potential. Moving the link phases into one seam expresses the reduced integral as Tr(T²⁴U(Φ)) for a positive injective trace-class transfer T. A Gaussian convolution flanked by positive onsite factors yields that transfer. Its charge-sector traces are nonnegative and the charge-one trace is strictly positive. Conjugation pairs opposite charges, so the reduced partition loses a strictly positive amount for each Φ other than zero modulo 2π. The companion certificate proves the mode counts and replays the original nonlinear action.

This equilibrium theorem concerns the internal 24-link clock. The angular susceptibility above is a different experiment. The November 7 action inserts Δ upstream. The archived 13-site evolution likewise imports δ★ in the term proportional to δ−δ★. A fixed point of that evolution checks dynamical consistency; it cannot independently select the value already in its force.

## Reproduce

Run `python angular_source_check.py` and `python nov7_equilibrium_check.py` from the extracted folder. The first script enumerates all 4,096 shell spin configurations, checks the shell spectrum, derives the three susceptibilities symbolically and verifies two full 26-state spatial realizations. The second script checks the five polyhedral incidence complexes and the 64-history source; pass `--source /path/to/cathedral_constructed_joint_dynamics_2026_11_07.py` to replay the original action. The exact tests require Python 3 and SymPy. The optional replay also requires NumPy, SciPy and mpmath. Captured outputs are included. No measured constant or numerical fit enters the new calculations.

- [December 4 shell clock and local angular probe](https://chatgpt.com/library?file_id=libfile_cfa80cd632608191be2214780ba990e3&account_id=personal)
- [v60 tensor-product phase observable](https://chatgpt.com/library?file_id=libfile_c5fd3cc52d888191ba321ed7ac353b83&account_id=personal)
- [Native November 7 action](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24778c6d47ffa1b4eba7e1c884840313324c859/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py#L243-L320)
- [13-site evolution and its imported fixed point](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24778c6d47ffa1b4eba7e1c884840313324c859/newtons_cathedral/dynamics.py#L25-L44)
- [Prior spatial response audit](https://chatgpt.com/library?file_id=libfile_5a3aaf1fc4ac8191be488d6630859e5c&account_id=personal)
