*From [URT_conservation_replay.zip](../files/URT_conservation_replay.zip), `README.md`.*

# The conserved quantity in URT and the test of energy transfer

**Result.** The scalar rule has a positive conserved quantity relative to its uniform state. The two terms in its decomposition trade exactly. They are not the energies of the two Cathedral modes. In the archived engine those modes exchange zero energy. There is an exact obstruction to using any one fixed sampling interval to reconcile the trajectories in the symmetric family tested here.

![Conserved total over a five-step copy](../files/URT_conservation.png)

## 1. A calculation from the scalar rule alone

Take three successive shares x,y,z with y+xz=1. In the interior, z=(1−y)/x. The five successive values starting with x,y are

    x, y, (1−y)/x, (x+y−1)/(xy), (1−x)/y.

The next two are x,y. The five-share product P is unchanged by a one-step shift. More strongly it is observable from just two adjacent shares. Substitution gives

    P(x,y) = (1−x)(1−y)(x+y−1)/(xy) = P(y,z).

This uses no time scale or coupling parameter. At the boundary with a zero, extend P by zero on the valid singular pairs (0,1) and (1,0). All legal joins through the zero retain P=0 even when their continuation is different. A constant P does not prescribe the next branch. invariant.py checks the formulas symbolically and tests 4,851 rational interior cycles and 9,801 such joins.

Write α=(√5−1)/2. This is the positive fixed share and P there is α⁵. Put t=√(1−y)=√(xz). Define H as the shortfall of P from its maximum. The following is an exact identity for interior shares.

    H = α⁵ − P = V + K
    V = (t−α)² (t+α³)/(1+t)
    K = ((1−y)/y) (√x−√z)².

Indeed P=(1−y)(1−x)(1−z)/y. At fixed y it is largest at x=z=t because their product is fixed and their sum is smallest there. That maximum is t²(1−t)/(1+t). Subtracting this maximum from α⁵ gives V. Subtracting P from the fixed-y maximum gives K. Both terms are nonnegative, and H vanishes only at the uniform interior state. K vanishes when the outer shares coincide. At y=0 use the continuous limit V=α⁵, K=0. Every increase in one term equals the decrease in the other.

The earlier comparison of 0.9375 and 1.457177 used two separate zero-velocity preparations. It correctly compared two Cathedral potential energies, but it could not test the conserved quantity of an evolving URT sequence. For the same aligned input on the full sequence we find

| Stage | V | K | H |
|---|---:|---:|---:|
| Initial row | 0.13694532 | 0.05776263 | 0.19470795 |
| Symmetric middle row | 0.19470795 | 0 | 0.19470795 |
| Return to initial row | 0.13694532 | 0.05776263 | 0.19470795 |
| Fourth row | 0.02072516 | 0.17398279 | 0.19470795 |
| Fifth row | 0.02072516 | 0.17398279 | 0.19470795 |

These dimensionless quantities are summed over the twenty vertices. At the initial row the raw low-mode displacement vanishes while K is nonzero. At the middle row that displacement is nonzero while K vanishes. This directly rules out identifying K with the energy stored as that displacement.

## 2. How the two vibrations were tested

The spatial indexing and the real-time Hamiltonian are taken from the saved work, not implied by the scalar rule. We use the five inscribed cube indicators Zᵢ. A centred cube vibration d=Σ cᵢ Zᵢ has Σ cᵢ=0. Its vertex stiffness is 5. Its input to the history interaction is zero. The second vibration belongs to the five dodecahedral modes of stiffness 2. With u=α+d, the exact temporal sequence at each vertex is

    u, 1−u², u, 1/(1+u), 1/(1+u), then repeat.

The middle displacement is −2αd−d². Its square term has a stiffness-two projection for generic d. This tests the temporal relation independently at each vertex. The separate spatial face-corner constraints do not hold throughout these arbitrary temporal trajectories. Imposing both strictly in the archived shared-vertex construction leaves only the uniform triple.

We replayed 15 structured directions and 64 random centred cube directions at three maximum absolute amplitudes, 1/4, 1/16 and 1/64. The seed is 20261221, as in the previous copy experiment. These are numerical test choices. Across 237 cycles the maximum range of total H was below 1.1 × 10⁻¹⁵. As an additional diagnostic, ledger.csv resolves signed square roots of V and K into the three orthogonal spatial subspaces. That decomposition is a choice of coordinates. The entries are not the Hamiltonian mode energies. The remaining columns show raw modal norms and the saved potential, with centred finite-difference velocities used only as a check. The two required inverse squared tick lengths in ticks.csv disagree in every test.

## 3. A stronger result independent of the velocity estimates

Let D project onto the four-dimensional centred cube subspace. On the vertices D=(ZᵀZ−(4/5)J)/6, where J is the all-ones matrix. Extend D by zero on other fields. The saved force satisfies D q''=−5 D q exactly. The linear stiffness is 5 on this subspace and its projection of the nonlinear force vanishes, even for arbitrary hidden history values. Thus the derivative of (||D q'||²+5||D q||²)/2 is identically zero. This excludes energy flow either way across this separation in the existing engine. The internal geometry and driven history directions within the other sector can still exchange energy.

Every sample sequence of this harmonic oscillator taken at constant spacing h must obey

    w[n−1]+w[n+1] = 2 cos(√5 h) w[n],   w[n] = D q[n].

This is necessary for any starting velocity. For a nonzero sequence repeating every five samples, the cosine must be one of cos(2πk/5), as follows from the five Fourier components. At the middle copy the neighbours both equal d in this subspace. Hence

    d = cos(√5 h) (−2αd − D(d²)).

The inner product of d with the bracket is strictly negative since |dᵢ|≤α for valid shares and Σ|dᵢ|³≤α||d||². The only negative five-step cosine is −1/(2α). This would require D(d²)=0.

But with Q=Σ cᵢ² the exact identity is

    D(d²) = (1/3) Σ (cᵢ²−Q/5) Zᵢ.

Each vertex is shared by two labels and carries their sum. Expanding the square and projecting proves the identity, checked symbolically by allcases.py. The centred coefficients are uniquely determined. Vanishing would require all five cᵢ to have the same magnitude. An odd number of equal nonzero magnitudes cannot have signed sum zero. Thus d must vanish.

**Consequently no nonzero member of this symmetric, centred-cube family can be the full equally spaced five-cycle of the saved engine** under the previous direct share-to-displacement identification. The proof permits arbitrary velocities, hidden initial data and any fixed sample interval. It makes no claim about every possible mapping between the two models. In the 237 numerical tests even a fit to the middle sample and its two neighbours already failed. The extra collinear cases in allcases.py illustrate why the five-step argument is stronger.

The full real-time comparison uses all 190 geometry and 64 history coordinates. It starts at the copied middle row with zero velocities and zero histories, as in the previous release. The aligned 401 and random 45 cases ran for 64 reference periods with DOP853 at relative tolerance 2 × 10⁻¹². Directly measured absolute power into the cube subspace stayed below 1.3 × 10⁻¹⁵. Total energy varied by less than 8 × 10⁻¹¹ relatively. This supplements the analytic zero-flux result. No separate E8, gauge or clock dynamics was spliced into this engine.

## 4. Stability, inertia and mass

Every regular interior two-share state returns after five updates. Locally, perturbations remain small because only five smooth maps are repeated. They are not damped. Applied independently at each vertex, URT keeps every vertex's H constant. A one-vertex excitation stays there even if its value oscillates. There is no transport in that construction. Over 64 additional random two-row starts the H-weighted centre moved by less than 8 × 10⁻¹⁵ in the vertex coordinates. This is independent-site conservation and supplies no inertial motion law.

For centred change v=(z−x)/2 per copy step,

    K = 2(1−y)/y [√(1−y+v²) − √(1−y)].

The second derivative of H with respect to v at zero is 2√(1−y)/y, equal to 2 at the uniform share. This is a curvature in share coordinates per step. Its interpretation as a physical mass is not forced. H² is also conserved and has zero such curvature at the same equilibrium. Neither a unique energy scale nor a spatial velocity follows from the recurrence. The saved engine already sets kinetic curvature to one for all normalised velocity directions. mass.py verifies that it stays one when the displacement is changed.

For the one-site input u=α+ε, the exact invariant is ε²(u+α³)/(1+u). The positive values approach zero continuously. There is no smallest positive H on this family. That fact alone would not exclude a frequency gap. The lack of a derived moving excitation and energy–momentum relation prevents a physical rest mass or induced inertia claim.

## Replay

Use sh replay.sh on Linux with Python 3, SymPy, NumPy, SciPy, mpmath and Matplotlib. The standalone identity is in invariant.py. Geometry and engine imports are included from the existing saved setup. Run the supplied replay, since unrelated standalone routines in the older imports can expect additional archived files. Outputs include the numerical ledgers, full integrations, trajectory obstruction tests, scale checks and diagram. No adjustable physical coupling, time interval or mass was fitted.

---
