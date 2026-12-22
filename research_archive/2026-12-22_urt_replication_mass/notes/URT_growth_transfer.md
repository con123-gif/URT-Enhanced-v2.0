*From [URT_growth_transfer.zip](../files/URT_growth_transfer.zip), `README.md`.*

# One change of neighbours can move a rotating pattern

The scalar rule, contact growth, and spin evolution are three distinct levels of this test. The first two have no spin kinetics. The third is a conditional experiment with the local Cathedral interactions. No coefficients were fitted. Applying those interactions to a changing graph, preparing the rotation, choosing the new site's state and scheduling growth are additional choices. The result does not derive mass or translational inertia from scalar URT.

## Replay

Run `python3 verify.py` in this directory to check the saved data and aligned states. Run `sh replay.sh` on Linux with Python 3, NumPy, SciPy, SymPy and Matplotlib to regenerate outputs, using up to six workers. The test uses the repository's faithful_growth.py on branch newtons-cathedral, Git blob c8c09fd9cfd52f6a31f7e6ada613b1c4afeabb37 in con123-gif/URT-Enhanced-v2.0, under claude_team/proposals/2026-12-20_replication_orientation_closure/. check.py verifies that hash. The local force reference is cathedral_active_full.py from the earlier linked model. The isolated graph experiment does not activate the entire Cathedral, its histories or E8.

## What follows from each rule

1. For x,y strictly between zero and one with x+y greater than one, F(x,y) = (y,(1−y)/x) has F⁵ equal to the identity. check.py verifies this symbolically. The constant α = (√5−1)/2 obeys α+α²=1. Assigning it to every old and new site satisfies every scalar triple throughout arbitrary growth. Thus even imposing the same scalar law on all contacts cannot force this rotation, a nonzero excitation or motion. There is no graph update, physical energy or time calibration in the scalar equation.
2. The separate geometric R1–R3 rule adds points at unit separation, forbids smaller separations and maximizes contact count. The saved implementation in three dimensions starts from a unit tetrahedron and breaks ties by distance to the seed and then candidate index. It keeps old points and relations fixed. Adding a site can break equality of two old neighbour lists if it touches only one member. Two different old lists can never become identical through additions alone because their old difference remains.
3. pair_spin.py evolves the existing spin terms on the contact graphs, without any direct pair transfer operation. This tests which dynamics the geometry can support. It is not the full fixed 16-cell or a rule for connecting the four opposite pairs of distinct Cathedral cells. In that fixed construction the contacts between cells still leave each swap symmetry intact.

## The geometrical change

In zero-based numbering, sites 3 and 4 are opposite apexes sharing 0,1,2 at size five. The exact candidate construction in check.py solves all ten possible three-sphere intersections. The base triple gives the two occupied apexes. Triples containing both apexes yield occupied base sites. Each remaining triple gives one new point across an exposed equilateral face. Thus all six maximum-contact placements distinguish the original apexes. Four also minimize seed distance here. The saved code takes neighbours 0,1,3 for site 5. The missing base site 2 and the new site 5 form a geometrically equivalent pair to 3,4 under a graph symmetry. The separation within each pair is √(8/3) and the pair midpoints differ by exactly 1/3 of the unit contact length. These facts hold for all six after relabelling.

At six sites the two original apexes have different neighbour lists. The exchange (3↔2, 4↔5) preserves the entire six-site graph. There is a useful exact identity for the unweighted contact Laplacian L. Put u = e₃−e₄, v = e₂−e₅, D = L−4I. Direct multiplication gives

    (I−D²)u = v,     D³u = 2Du.

Thus the contact eigenvalues present in u are 4 and 4±√2. The middle component is identical in v and the two outer components change sign. This supplies the geometry for near transfer by relative phase changes. The polynomial is an identity, not a prescribed update. junction.py checks this identity, the six placements and the separate spectral condition for seventh placements. It checks orthogonality of the cyclic subspaces of u+v and u−v using exact integer powers of L. This is a compatibility test, not a guarantee of dynamical transfer.

scan.py inspected every growth prefix from the original simplex through 2,048 sites in 3D and 1,024 in 2D. It found exactly one occurrence of identical open neighbour lists per run, at five sites in 3D and four in 2D. This counts nonadjacent twins only. It is specific to the code's tie choices and numerical contact tolerances. It cannot exclude other growth orders or more complex protected modes.

## Conditional dynamics and measurements

For every vertex use a visible and a hidden unit spin n,h. With e along z, ρ=|n+ηe|, r=1+η and η from the archive, the excess energy is the sum of

- |nᵢ−nⱼ|²/4 on each contact
- [nᵢ·(nⱼ×nₖ)]²/16 on each triangle
- h·(n+ηe)+r+log cosh(r)−log cosh(ρ) at each site.

Each derivative is the spin crossed with its energy gradient. In check.py the restricted forces were compared on 60 states with the original calc and rhs, feeding them the same contacts, triangles and no polygon faces. An uncoupled E8 block was held in the reference calls to preserve indexing and its constant subtracted. The maximum component error was below 4.1 × 10⁻¹⁵. The full linked engine has additional terms and a different graph.

jump.py starts on an exact rotating solution of the five-site equations. At one apex n=(a,0,w), h=(ak,0,z) with w=√(1−a²), z=−√(1−a²k²). The other is rotated by π around e. All other spins are aligned as n=e and h=−e. Axial torques cancel at all outside sites. At the active sites the visible and hidden angular speeds agree when

    3/2 + η tanh(ρ)/ρ − z + wk = z/k − w − η.

The small negative root fixes k on this branch. For the previous test amplitude a=1/4 this is −0.097727014. The state is prepared, with no external drive after insertion. The phase at insertion is immaterial by axial symmetry. The sixth site starts aligned and the old variables stay continuous.

The plotted overlap is the squared magnitude of the projection of all complex transverse spin components onto the normalized pair pattern, allowing a common phase. Specifically, use nᵢ⁺=nᵢₓ+i nᵢᵧ and similarly for h. The numerator is |nᵢ⁺−nⱼ⁺+k(hᵢ⁺−hⱼ⁺)|² and the denominator is 2(1+k²) times the total transverse squared norm. It measures shape, not energy or exact fidelity of the entire state. Energy fractions allocate half of each bond to each endpoint and one third of every triangle to each vertex. The signed axial charge is Q = −Σ(n_z+h_z), which can have negative local contributions. A local fraction of Q can therefore exceed one.

| Tilt | Peak time in first 8 units | Squared overlap | Target energy share |
|---|---:|---:|---:|
| 1/64 | 4.4032 | 99.9958% | 74.87% |
| 1/8 | 4.4147 | 99.9946% | 74.87% |
| 1/4 | 4.4507 | 99.9752% | 74.88% |
| 1/2 | 4.6118 | 99.6405% | 74.73% |

At 1/4 the projected energy centroid moved 0.2195 contact lengths towards the second pair, then returned within 0.008 contact lengths of its initial projection by t=8.90. The source overlap was 99.96% there. The trajectory reverses. Tightening the solver tolerance from 10⁻¹⁰ to 10⁻¹² changed the peak overlap by less than 3 × 10⁻¹³. Relative energy range after the join was below 10⁻¹² in the tighter run. With initially axial hidden spins the overlap with that different preparation peaked at 98.26%. pair_spin.py includes the reverse launch and larger frozen snapshots. It uses axial hidden spins throughout. For five sites no destination exists, and the dummy zero peak in peaks.csv has no timing significance.

## Energy at the join and onward motion

At the sixth addition the existing neighbour spins are e,e,n with n·e=w. For any new unit spin m the added contact energy is

    [3−m·(2e+n)]/2 ≥ [3−√(5+4w)]/2.

This is strictly positive for w below one. The other new terms are nonnegative since h·(m+ηe) ≥ −ρ and ρ ≤ r. No choice of the new state alone can preserve the old excess energy during this instantaneous addition. At a=1/4 the lower bound is 0.0106223 and the actual increment with the aligned addition is (1−w)/2 = 0.0158771. The pre-join and post-join energies are 0.2052489 and 0.2211260, a 7.74% increase. This limits the continuous-old-state addition experiment. Gradual growth or a compensating change in old spins would need dynamics that account for the work. Neither is specified.

seventh.py adds the actual seventh site with contacts 0,2,3 at 17 test times evenly spanning one observed round trip, then evolves for 12 units per case. At 0.01 sampling intervals the highest overlap on any pair containing that seventh site was 48.04%. This is a finite scan of one growth order. No time of addition was selected by the rule. The numerical result does not exclude a different schedule or a different kind of moving excitation.

Finally the aligned state remains at rest at every tested size. The energies tend to zero with the tilt. One reversible transfer does not select a stable nonzero rest energy or supply a relation between momentum and velocity for a mobile excitation. No physical mass or translational inertia is inferred.

---
