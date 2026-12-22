*From URT_next_route.zip · [001](../parts/URT_next_route.zip.001) [002](../parts/URT_next_route.zip.002) [003](../parts/URT_next_route.zip.003) [004](../parts/URT_next_route.zip.004), `README.md`.*

# Does growth steer the next copy?

The archive contains two separate checks. The share equation does not specify spatial distances. The contact calculation uses the earlier 3D implementation in original.cpp. No masses, springs, force law, path weights or fitted constants enter either calculation.

## A direct case

In the default run sites 12, 13, 14 were born consecutively. The first two touched. After site 13 was placed, four possible new sites touched it and made three contacts in total apiece. Their turn angles from 12 to 13 were 50.18°, 120°, 110.01° and 120°. The respective distances to the original seed were 1.6323, 1.5716, 1.4567 and 1.4460. The code favours the smallest radius after maximising contacts, so the fourth position became site 14. It had a contact with site 12 as well. The graph then contained both 8 → 12 → 14 and 8 → 12 → 13 → 14. The engine records no unique supplying contact. Birth order is not an observed trajectory.

## Derivation

For any consecutive unit contacts A–B and B–C, let u=B−A and v=C−B. The non-overlap rule gives

    1 ≤ |C−A|² = |u+v|² = 2+2 u·v.

Thus u·v ≥ −1/2. The maximum turn from the incoming heading is 120 degrees. Equality holds precisely when A and C are in direct contact. Extending both routes by a common incoming edge gives two and three contacts to the same endpoint. This statement holds in any Euclidean dimension with these contact rules. A, B and C are distinct. Sending something backwards on existing links would be a different problem.

Occupied positions exclude some placements. All older coordinates stayed fixed by construction. At 31,992 of 31,996 insertions at least one other candidate was blocked. There is geometric memory of occupation. Neither the contact score nor the radius tie-break refers to an incoming heading. Keeping the same positions and candidate order while changing which earlier contact is labelled the supplier leaves the decision unchanged by inspection of original.cpp.

## What was counted

The 32,000-site run starts with a tetrahedron. Each of 31,996 added sites B makes three contacts to earlier neighbours A. We treat each possibility separately, giving 95,988 incoming labels. For each B we retained every next candidate C that touches B and maximises the number of simultaneous contacts, before applying the radius and enumeration tie-breaks. There were 216,770 such positions across the snapshots, ranging from 3 to 13 per B. They are alternatives and need not coexist. The last snapshot includes the uncommitted next candidates. Only 2 of the 31,995 transitions between consecutive additions in this run linked the two newest sites, so following a local branch is a diagnostic.

| Run | Incoming labels | Both signs of forward projection | Shortcut possible | Shortcut and forward alternative |
|---|---:|---:|---:|---:|
| Standard 32,000 | 95,988 | 92,142 | 72,805 | 72,805 |
| Tighter tolerance 8,000 | 23,988 | 23,126 | 18,550 | 18,550 |
| Reversed final tie 8,000 | 23,988 | 23,138 | 18,596 | 18,596 |

Positive projection means a turn under 90 degrees. A shortcut was checked independently by exact membership of A in C's recorded contact list and by the dot product. The coincidence of availability with a forward alternative is empirical. These are correlated cases, not estimates of probabilities of choosing a route. Numerical tolerances guard floating point comparisons. They are not physical model constants. The three generated location files matched the previous growth runs byte for byte.

## The original scalar equation

For interior shares use T(a,b)=(b,(1−b)/a). The five shares are a,b,(1−b)/a,(a+b−1)/(ab),(1−a)/b, followed by a,b. Thus T⁵ and its derivative are identities. The audit uses exact rational arithmetic on 4,851 interior inputs and both independent perturbation directions. The recurrence retains changes in the shares after a full cycle. There is no spatial displacement variable in this statement.

At zero the undivided equation y+xz=1 permits the sequence

    0,1,a,1−a,1,0,1,c,1−c,1,0,1

for every a,c in [0,1]. Holding a fixed, c=0 gives a gap of two to the next zero and c=1 gives a gap of three. We verified 10,201 assignments exactly. Imposing global five-periodicity would require c=a for this pair of blocks, independently of geometry. The contact algorithm does not read a or c. The two meanings of route length (share updates and spatial contacts) are distinct.

Neither the observation of an allowed turn nor a constraint on it gives a measured resistance to changing motion. The current rules do not determine a trajectory of a transported amount or its response to an interaction. Inertial mass remains undetermined.

## Replay

Run bash run.sh in an extracted working copy using Python 3, NumPy and g++ with C++17. Run python3 audit.py alone to check the supplied CSV data. The full replay overwrites generated files. instrument.py adds recording and consistency assertions to original.cpp without changing placement. Results are in results.log. For each run the basic CSV lists coordinates and contacts, events lists candidate changes, local lists possible next placements touching the latest site and turns records the directional range for each prior neighbour. In local, i,j,k are the proposed site's anchors. The three cosines are indexed by the three earlier neighbours of site B in the basic CSV, in the order stored there. Chosen indicates the implemented global ranking. Indices start at zero.

---
