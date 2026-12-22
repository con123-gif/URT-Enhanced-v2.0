*From [URT_growth_feedback.zip](../files/URT_growth_feedback.zip), `README.md`.*

# Does replication choose its next route?

Two different rules appear in this question. We tested each in its original scope. No fit to Saturn, forces, springs, masses or rule for choosing a path were inserted. The calculation is a test of the model, not a simulation of Saturn.

## The local share rule

For x in [0,1], each centre value plus the product of its two neighbours equals one. On binary sequences each zero must have a one on either side. Each one must touch a zero. This allows exactly arbitrary concatenations of 01 and 011 on an unbounded chain. After the same past ending at zero either 010 or 0110 can follow, counting the shared zero once. All 65,536 combinations of eight past gaps and eight future gaps passed the cyclic constraint. Repeating a fixed five-step word by requirement would fix its future by stipulation.

There are five legal binary words on a labelled six-cycle, each repeating after two or three steps. This extends to fractional shares. Starting from zero gives 0,1,a. If a is zero the gap is two. If a is one the gap is three. Otherwise substitution forces 0,1,a,1-a,1,0. Only 2+2+2 and 3+3 can sum to six. With no zero every value is interior. Starting a,b, substitution gives (1-b)/a, (a+b-1)/(ab), (1-a)/b, a, b. Periods five and six together imply a constant. This is a result about a sequence. A spatial wave with six lobes is a separate question.

## The 3D placement experiment

The archived URT_replication_routes growth implementation is included as original.cpp. It uses a regular tetrahedron, unit contacts, non-overlap, triple intersections and preference for the most contacts. The distance to the seed origin and generation order resolve ties. These geometric choices come from that implementation. The scalar equation alone supplies none of them. The two controls change numerical tolerance and tie handling separately. Floating point arithmetic is used for positions.

The standard run had 31,996 additions. Every new site touched three older sites. No old site moved because the algorithm appends sites. The largest contact length error was 4.0e-15 and the smallest absolute determinant of a new site's three contact directions was 0.131856. With fixed-length contacts considered as bars, remove the seed's rigid motion. At each new site an allowed infinitesimal displacement must be perpendicular to three spanning directions, so it vanishes. In reverse order the newest free site's three independent directions require zero tensions to balance. Remove it and repeat down to the tetrahedron. This excludes self-balanced internal bar stress in these configurations with free boundaries. A loaded cluster with a fixed shell answers a different question.

Growth did change what could happen next. In 1,226 additions the runner-up candidate became unavailable. In 20,658 additions at least one pair of old neighbours of the new site changed from shortest distance three to two. There were 26,394 such pairs. Example 10–0–9–13 survives alongside 10–14–13. These undirected shortcuts do not imply transmission forward in creation order.

For routes following creation order we counted pairs of paths from a common old site to the same new site with distinct interiors and no extra contact among their vertices. We excluded transmissions within the seed. An example is 3–9–13 alongside 3–6–12–13.

| Path lengths | Pairs | Distinct arrivals |
|---|---:|---:|
| 2 and 2 | 45,382 | 26,086 |
| 2 and 3 | 49,302 | 24,014 |
| 3 and 3 | 50,386 | 23,440 |

14,659 arrivals supported all three. These counts depend on how paths are defined. Neither the placement code nor the local equation links a gap to a selected path. The same-prefix tests reuse the same mathematical witnesses and are not independent trials. The model gives no response of a moving pattern to an intervention from which an inertial mass could be measured. This leaves mass undetermined.

## The hexagon check

URT_growth.png shows projections. The right example was selected after searching all 50,386 pairs of length three. Its largest absolute error in squared diagonal lengths was 0.065685 in unit contact lengths squared. A regular unit hexagon has squared diagonals of 3 and 4. The drawing shows a best case, not the typical shape.

A different, stricter test asks about one central site in contact with all six neighbours. In a plane, non-overlap requires successive central angles of at least 60 degrees. Six use all 360 degrees and force equality. In 3D this planar arrangement is excluded for these runs. The last site of the seven would be either a centre born with six contacts or a rim site born with at least three coplanar contacts. Both contradict the observed three independent contacts at every addition.

centre.py independently searched all simple six-site circuits of neighbours around each hub, allowing extra contacts. It found 108 circuits at nine centres. Even the flattest had RMS perpendicular distance 0.40825 contact lengths to the best plane through the hub. These are different objects from the two-path circuits above. Saturn has a continuous jet, with no observed requirement of six equal units touching a central copy. The planar proof is conditional and cannot by itself account for the jet.

The observational targets are the preferred spatial wave number and the drift of its shape relative to the moving clouds. The Cassini final report describes eastward cloud motion near 100 m/s and a nearly stationary pattern in a rotating frame. A trapped Rossby wave is one published interpretation.

- [Cassini final report, Saturn, Hexagon and Polar Vortex](https://pds-rings.seti.org/cassini/report/Cassini%20Final%20Report%20-%20Volume%201%20-%20Saturn.pdf)
- [Sánchez-Lavega and colleagues, 2014](https://doi.org/10.1002/2013GL059078)

## Reproduce

Use Python 3, NumPy, Matplotlib, bash and g++ with C++17 support. Run inside the extracted folder. The CSV files are included so the first command can be skipped. Replaying overwrites generated files. Floating point differences can alter later placements.

    bash run.sh
    python3 paths.py
    python3 directed.py
    python3 compare.py
    python3 centre.py
    python3 plot.py

instrument.py adds diagnostics to original.cpp. The three prefixes standard, tight and reverse identify runs. The base CSV gives coordinates and parent indices. Events describe placements. Routes and witness tables describe undirected shortcuts. Directed and motifs tables describe forward paths with different filters. The six and hub tables describe the two separate geometry checks. Logs contain the recorded summaries.

---
