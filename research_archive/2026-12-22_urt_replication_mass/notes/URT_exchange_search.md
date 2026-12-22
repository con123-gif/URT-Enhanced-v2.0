*From [URT_exchange_search.zip](../files/URT_exchange_search.zip), `README.md`.*

# A local exchange search for binary URT

The result is a compact, conditional four-site oscillator. No coefficients were fitted. A time update has been proposed and tested. The original equation constrains individual rows and does not require this update. The rows are one-dimensional. No physical mass, energy or physical clock has been assigned.

![Two timelines](../files/URT_four_sites.png)

## Reading the rule

Write the binary equation as y = 1 − xz on every triple. For binary values this is NAND of the two neighbours. Each zero must have ones on both sides, and every one must touch a zero. Equivalently the only forbidden strings are 00 and 111. This proves that every legal row on a ring or infinite line is made of gaps of 2 or 3 between successive zeros. A gap 2 is encoded by 01 and a gap 3 by 011. Every ordering works. Every finite window used in the search extends to a legal row by completing these gaps.

Look for 322323 or its mirror 323223 in the gaps. In each occurrence exchange the middle two gaps. Do all matches simultaneously, leave everything else alone and repeat. Only the middle zero of each exchanged 2,3 pair moves by one binary site. The two matches can overlap in their outer parts. They cannot start one gap apart, so their exchanged pairs never overlap. Every update preserves the full length, number of zeros and number of each kind of gap. Overlapping contexts can make the next update different from the inverse of the previous one.

## A localised cycle with a direct perturbation test

Surround each displayed core by a continuing string of 3 gaps on each side. The core need not align to the same phase of the background at its two ends. In the code there are six padding gaps on either side of a ring, and larger buffers are also checked. This cycle has a core length of 21 binary sites, so both sides can have the same phase.

    223232322
    232232232
    223232322

For the top row the matches, counting the first core gap as index zero, start at −1 and 4. The next row has matches at the same two starts with the exchange reversed. No other match exists. The four changing binary sites are 4, 5, 16 and 17 relative to the first core zero. Exact return of a deterministic state proves indefinite repetition. The displayed rows are gap lists, not the binary rows. Zero count is conserved, with no assumption that it measures energy.

Reverse just the left pair from the second row. The result evolves as follows.

    223232232
    232223322
    232223322

The mismatch enables an extra exchange between the pairs, after which none is enabled. The picture shows both binary histories. There is no immunity to an arbitrary local change. Testing every single swap of unlike neighbouring gaps, including the two interfaces with the background, gives 16 cases over the two phases. Twelve settle to a static row and four to a two-site oscillator. Perturbations outside this family were not tested exhaustively.

A second example forms a four-site cycle after a transient from a nonuniform seed, with no further intervention.

    2323223232
    2322332232
    2232332322
    2322332232

Here the two pairs begin 15 binary sites apart rather than 12. Flipping just one pair preserves the four-site oscillation with altered relative phase. Four of the 16 single swaps leave four active sites in a different cycle, eight leave two and four leave none. See perturb.csv. The uniform gap backgrounds remain fixed forever. No isolated disturbance can arise from either exact uniform background under this law.

## Search space and what shortest means

We searched deterministic, simultaneous, translation-invariant binary updates. At radius r the new bit sees the old bit and r old neighbours on each side. There is no auxiliary state. Except in the directional control we require reflection symmetry, so reversing a window gives the same output. Zero conservation on every ring is a separately imposed filter. These are modelling decisions. We ranked by radius first and by the number of legal window entries changed relative to identity at the same radius. This is a finite simplicity measure, not Kolmogorov complexity or a unique measure of naturalness.

For every legal word of length 2r+3, its three overlapping windows must produce one of the four legal triples. explore.py enumerates truth tables by propagation and branching, rejecting a partial table only when no legal assignment remains on a constraint. This is necessary and sufficient for all lengths. The assignment of a table entry and its mirror is shared. To test conservation, each legal window acts as an edge from its prefix to its suffix of length 2r. Put output minus centre bit on the edge. Conservation on every cycle is equivalent to these edge values being differences of a vertex potential, by telescoping in one direction and by path independence in the other. The legal window graph is strongly connected because gaps can always be joined at zeros. rules.py constructs and checks the potential.

| Radius at most | Reflection-symmetric legal maps | Also conserve zeros |
|---|---:|---:|
| 0, 1, 2, 3 each | 1 | 1 |
| 4 | 2 | 1 |
| 5 | 3 | 2 |
| 6 | 24 | 2 |
| 7 | 347 | 24 |

Tables include smaller-radius maps. Through radius 6 the only nonidentity conservative symmetric rule exchanges the middle of 2233 and 3322. In a finite localised periodic motion on a fixed background, take the leftmost gap index ever exchanged. Its left neighbour is fixed. To exchange it, this gap must equal its left neighbour. After the first exchange it differs and can never change again, contradicting periodicity. Gap labels are fixed from the static exterior. A whole circulating ring need not have a leftmost change.

At radius 7 the fewest changed window entries for a nonidentity conservative symmetric rule is four out of 114. Two tables tie. The other swaps the middle of 222323 and 323222. Its leftmost changing pair would need fixed preceding gaps 22 for one exchange direction and 32 for the reverse. This also precludes a finite localised cycle. The displayed oscillator rule is thus the shortest by these criteria for this particular property. See catalogue.csv for the full tables as changed windows. The middle swaps follow by reading off the zero spacings of those windows. A boundary run of two ones forces the adjoining zero. The equivalence is independently checked in catalogue.py on every gap word through 11 gaps, including cyclic swaps across the site chosen as index zero.

## Motion, replication and reversibility

Allowing an imposed direction gives two mirrored radius-3 exchanges that fix both pure backgrounds, 23 to 32 or 32 to 23. A lone different gap travels by one gap index per update, verified at several sizes up to 203 gaps. This direction is supplied by the rule. Our symmetric oscillator rule preserves the outermost 2 gaps on a sea of 3s, because every changed pair needs another 2 on both sides. Similarly the outermost 3s on a sea of 2s cannot move. A finite disturbance on either pure background therefore cannot escape that interval. Internal exchanges can spread or die within it. Independent repetitions of a motif do not establish self-replication. Neither continued drift under an oriented update nor a bounded oscillation supplies a mass measurement.

The two-step return of some states does not imply global reversibility. For example two different rows, one static and the other reaching that row, have the same successor. The separate eight.py search tests radius 8 with both pure patterns additionally fixed. Of 48,260 symmetric legal tables satisfying that restriction, 637 conserve zeros. All except identity already have a collision on a ring with at most eight gaps. This is a restriction on that finite class only. The check for exact involutions is run on the surviving table.

## Verification and replay

The 128,336 test rows are all ordered gap lists of total binary length 21 through 40 with a zero at the origin. Rotations and shorter repeated periods can occur. This is an implementation cross-check of the window and gap versions, not independent physical observations. Of these, 86,004 were static, 20,948 returned for the first time after two updates and 21,384 did neither within two updates. No claim about the eventual periods of the last group is made.

Run the following in an extracted copy with Python 3.10 or later. Only the plot uses Matplotlib. Run with assertions enabled. The scripts overwrite local outputs.

    python3 catalogue.py
    python3 checks.py
    python3 eight.py
    python3 plot.py

scan.py is an optional exploratory scan. The tables in catalogue.csv are reproducible without running the slower radius-8 check. The order of discovery of tables has no physical interpretation. An entry in perturb.csv records one change at one phase and uses the zero-based left gap index relative to the core. The background first gap to the left has index −1.

---
