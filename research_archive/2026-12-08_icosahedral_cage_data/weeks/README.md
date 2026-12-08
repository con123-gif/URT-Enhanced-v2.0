# Successive exits in seven measured colloidal suspensions

The seven Weeks-lab 3-D confocal sequences contain 8,145,879 particle positions across 2,172 image frames. A graph search found 2,986 distinct 13-particle groups with an icosahedral Delaunay link at least once. Across 180,441 tracer/cage frames in which the original twelve outer particles formed their original labelled convex hull, the central tracer always lay closer to their centroid than to any outer site. The data yield **zero resolved exits and zero successive exit pairs** under this rule. The Cathedral curvature is undefined for this sample. The acquisition intervals span 10–120 seconds, so a particle could have left and returned between images.

| Approx. volume fraction | Seconds per frame | Image frames | Distinct 13-ID groups | Intact tracer/cage frames | Successive pairs with intact hull | Pairs with identities alone |
|---:|---:|---:|---:|---:|---:|---:|
| 0.459 | 10 | 271 | 1,020 | 29,269 | 0 | 36 |
| 0.517 | 18 | 431 | 490 | 30,240 | 0 | 0 |
| 0.528 | 60 | 169 | 466 | 18,201 | 0 | 0 |
| 0.562 | 18 | 480 | 343 | 36,361 | 0 | 0 |
| 0.596 | 120 | 334 | 267 | 27,792 | 0 | 0 |
| 0.611 | 120 | 276 | 203 | 19,914 | 0 | 0 |
| 0.617 | 120 | 211 | 197 | 18,664 | 0 | 0 |
| **Total** | | **2,172** | **2,986** | **180,441** | **0** | **36** |

## What was counted

1. In each frame, tetrahedralize the measured particle centers. Keep an interior center when the triangles opposite it in its incident tetrahedra form the icosahedral graph on 12 neighbours and 30 edges. This tests exact adjacency. The measured shells have varying lengths and angles. The 65,136 cage appearances include repeated observations of the same groups.
2. Seed each distinct set of 13 particle IDs once at its first observed match. Follow the initially central particle and the same twelve outer IDs in consecutive frames until the first missing observation. Assign the tracer to the nearest of the twelve instantaneous outer-particle positions or their instantaneous centroid using Euclidean distance. This defines a spatial-region crossing; the sites are occupied colloidal particles. There are no adjustable distance cutoffs or estimated steer-field parameters.
3. Require every original triangular face to support the outer hull with the other nine sites strictly inside its plane. Count complete hub-to-port-to-hub trips and consecutive completed trips within a contiguous segment only. “Intact” in the table includes all such segments, including restoration of the hull after a break. Retaining only the uninterrupted initial segment gives 126,350 frames and zero exits. The largest ratio of tracer–centroid distance to nearest tracer–port distance over all intact frames is 0.85321, below the crossing value of 1. Cage/frame exposures can overlap across nominal cages.
4. For the field-of-view sensitivity check, require all 20 empty Delaunay circumballs at the first match to lie strictly inside the measured cloud’s convex hull. This certifies against additional points outside that hull. In the 1,027 passing seeds there are 101,941 intact tracer/cage frames and zero exits. Rechecking this certificate independently at every topological sighting yields 37,204 certified cage appearances and 27,960 adjacent-frame same-shell pairs, with zero changes of central identity between adjacent sightings.
5. Keeping the same IDs after hull changes gives 56 outward region crossings, 50 complete excursions, and 36 successive pairs. All resolved port-region frames occur outside the matched hull. Applying the first-frame field-of-view certificate leaves 26 crossings, 24 complete excursions and 18 successive pairs under this relaxed criterion. In the broader topological scan, 16 changed-center sightings occurred after gaps, and none of their old/new center tracks overlapped in time. We excluded these ambiguous ID changes from the exit counts.

The original seed graph assigns the 36 relaxed pairs to graph distances 0, 1, 2 and 3 with counts **24, 9, 3 and 0**, respectively. They come from nine tagged particles in the lowest-volume-fraction sequence. Among the first-frame certified seeds the counts are **13, 3, 2 and 0**, from five tagged particles. Each distance uses the original layout even after its faces change. The full pair ledger records seed IDs, departure and return frames, port identities and distances in `relaxed_pairs.json`.

The experiment measured particle coordinates. The port and hub regions above are analysis definitions. The experiment supplies neither a calibrated Cathedral field nor exact regular edge lengths. With no qualifying ordered departures, it yields no directional frequencies, likelihood comparison, or measured curvature for the intact geometry.

## Reproduce

From this directory, using Python 3.12, run the following commands. The seven source archives total about 65 MB. For parallel runs specify an appropriate worker count, for example `--jobs 3`.

```sh
python -m pip install -r requirements.txt
python replay.py --cache weeks-cache --work weeks-replay
```

The replay downloads each missing archive, checks its compressed size and SHA-256 against `sources.json`, and verifies every regenerated per-sequence statistic against `results.json`. Counts must agree exactly. Floating-point diagnostics allow a relative difference of 1e-9 or absolute difference of 1e-11. It also writes the full sequence of topological cage sightings and first-frame seed identities under the working directory. To use locally archived inputs, point `--cache` at their directory. `--sample t20156q.txt.gz` replays just the first table row. Per-sequence result dictionaries omit some zero-valued counters. Aggregate mobile counts include explicit zeros. Four separate stirred-aging sequences listed by the lab and the mean-square-displacement tables are outside this seven-sequence analysis.

To regenerate the 36-pair ledger after a full replay, run the following commands.

```sh
python relaxed_pairs.py weeks-replay --output weeks-replay/relaxed_pairs.json
cmp relaxed_pairs.json weeks-replay/relaxed_pairs.json
```

## Data credit

Eric R. Weeks, John C. Crocker, Andrew C. Levitt, Andrew Schofield and David A. Weitz, “Three-Dimensional Direct Imaging of Structural Relaxation Near the Colloidal Glass Transition,” *Science* 287, 627–631 (2000). This is the source for the first six sequences in the lab’s table. [Paper](https://doi.org/10.1126/science.287.5453.627)

Eric R. Weeks, John C. Crocker and David A. Weitz, “Short- and long-range correlated motion observed in colloidal glasses and liquids,” *Journal of Physics: Condensed Matter* 19, 205131 (2007). This is the source for the seventh sequence. The lab documents approximate volume fractions and occasional particle-tracking errors. [Paper](https://doi.org/10.1088/0953-8984/19/20/205131) · [Data and column definitions](https://faculty.college.emory.edu/sites/weeks/data/mono.html)
