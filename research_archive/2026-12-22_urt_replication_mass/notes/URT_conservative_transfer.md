*From [URT_conservative_transfer.zip](../files/URT_conservative_transfer.zip), `README.md`.*

# Can the sixth site be paid for?

The earlier 99.975% squared overlap required a 7.7355% energy increase. Here two different rearrangements conserve both the original excess energy E and axial charge Q. Neither is selected by scalar URT. For the earlier quarter-tilt launch a bound independent of the rearrangement excludes even 98.2% overlap on the target pair at any time in the six-site model at the original E and Q.

## Reproduce

Run `sh replay.sh` under Linux with Python 3, NumPy, SciPy and mpmath. Up to six workers are used. Run `python3 certify.py` alone to check the bound's numerical inequalities with interval arithmetic. The files pair_spin.py, growth3.csv and faithful_growth.py come from URT_growth_transfer.zip. The contact file contains the original 2,048-site growth order. The new tests read that fixed sequence. The full linked Cathedral and its independent histories are not evolved here. All energies are relative to the aligned state.

The graph at size five has a base triangle 0,1,2 and opposite apexes 3,4. Copy 5 joins 0,1,3. The earlier target is the pair 2,5. At every vertex there are visible and local hidden unit vectors n and h. Put e along z, η as in pair_spin.py, r=1+η and ρ=|n+ηe|. E sums |nᵢ−nⱼ|²/4 over contacts, squared scalar triple products divided by 16 over triangular faces, and h·(n+ηe)+r+log cosh(r)−log cosh(ρ) over sites. Q is −Σ(n_z+h_z). Cross products with the energy gradients evolve both spin species. Axial invariance gives Q conservation. The earlier initial condition has transverse vectors (a,ka) on apex 3 and their negatives on 4. Their visible axial components are w=√(1−a²) and hidden ones z=−√(1−k²a²). The exact rotating solution of the five-site problem fixes k by equality of visible and hidden angular speeds in test.py. Other sites have n=e and h=−e.

## Two possible continuations

Full reassignment moves both spins from 3 to the fresh site 5 and restores 3 to its aligned state. This is an imposed rearrangement. The on-site sum and Q stay unchanged by permutation. Each active site still has three aligned neighbours and there is no bond between the two active sites. All triangle terms vanish. This preserves E exactly. It moves the support to 4,5 immediately, while the earlier target for comparison remains 2,5.

For a partial reassignment allocate the same fraction u of the donor's visible axial deficit 1−n_z and hidden axial deficit 1+h_z to the new copy. Leave 1−u on the donor. Keep transverse signs and choose transverse magnitudes by unit length. This conserves Q identically. Solve E_after(u)=E_before on [0,1/2]. The full reassignment u=1 is a separate solution. In the small-tilt limit the leading change in energy is a²[(1−u)−2√(u(1−u))]/4. The interior root thus tends to 1/5. This concerns a fraction of the donor's axial deficits under the specified construction. It is not a universal allocation of one fifth of the energy. At a=1/4 the root is 0.199760227132.

Energy and axial charge alone cannot select between these outcomes. Both adjust old spins instantaneously. No automatic process that executes either adjustment was inserted into the continuous dynamics. The old control keeps all initial spins intact and adds an aligned site at extra energy (1−w)/2.

## Executed six-site trials

For a=1/4, E=0.2052489242 and Q=0.0629113272 before addition. The partial case gave peak target overlap 0.89478309 at t=4.41796, with 0.72554997 of the energy on the target sites using half of each outgoing bond and one third of each triangle. The full reassignment gave 0.49997991 to the same target. These peaks are in the first eight time units, after the imposed join. The integration extends through time 20. Tightening the tolerance from 10⁻¹⁰ to 10⁻¹² reproduced the partial peak within 10⁻¹². See summary.csv for smaller and larger amplitudes. The shape score is the squared normalized projection of the complex transverse visible and hidden components onto the target pattern, allowing an overall phase. It is distinct from energy or physical mass.

## Bound for any six-site continuation with this E and Q

Let A=Σ(1−n_z), B=Σ(1+h_z), so Q=A−B. Each on-site energy is at least c(1−n_z), with c=(η/r)[1+tanh(η−1)]. This follows from h·(n+ηe)≥−ρ, r−ρ=2η(1−n_z)/(r+ρ), and the lower bound on the derivative of log cosh over [η−1,r]. Hence Q≤A≤E/c<1 for the quarter-tilt launch.

Write V for the complex visible transverse vector over all six sites. Then ||V||²≥2A−A²≥Q(2−Q). Since the contact energy contains V*LV/4 for the graph Laplacian L, its Rayleigh quotient R is at most 4(E/Q−c)/(2−Q)<3.197533. This inequality allows arbitrary simultaneous changes of all six visible and hidden spins.

Let u=(e₂−e₅)/√2 be the normalized target difference and let s=1−|u*V|²/||V||². Direct multiplication gives u*Lu=3.5 and ||Lu−3.5u||²=0.75. Resolving V along u and its orthogonal complement, positivity of L and Cauchy–Schwarz imply

    R ≥ 3.5(1−s) − √[3s(1−s)].

At s=0.0189 the lower bound is above 3.19799, and for smaller s it only increases. Therefore s>0.0189. The full normalized target is (u,ku)/√(1+k²). Even allowing any hidden components, its squared projection onto the space consisting of the single visible direction V and arbitrary hidden vectors is 1−s/(1+k²). This bounds the score of the actual state. With k in [−0.097727015,−0.097727013] the result is below 0.981279. This is an upper bound, not an attained maximum. It applies to the specified target shape and original E and Q in the six-site Hamiltonian. It does not exclude a deformed object or a different model.

## Keeping both original spins intact as the graph grows

This separate test concerns possible instantaneous placements, not dynamical trajectories. At any size let i,j carry the same opposite spin pair and let all other sites be aligned. Its bond energy equals (1−w)[(dᵢ+dⱼ)/2 + w Aᵢⱼ], where d denotes degree and Aᵢⱼ is one for an edge and zero otherwise. The on-site energy is unchanged and every triangle gives zero. For this growth order all degrees are at least three. Thus maintaining the original energy requires two nonadjacent degree-three sites. Reassigning only when one member is touched works through size 13. At size 14 both members are touched at once. At size 15 only one vertex has degree three, excluding even nonlocal intact placement. The 2,044 tested sizes from 5 to 2,048 contain just this one such size in the saved order. See prefixes.csv. Other growth orders, different shapes or other budgets need separate tests.

Scalar URT fixes no growth clock, spin variables, contact energy or redistribution. The test shows that a conservative reshaping can be constructed and that the old high-overlap result cannot survive the two conservation laws unchanged. Neither construction establishes a freely moving object or its inertial mass.

---
