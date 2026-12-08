# Directions of successive radial maxima inside colloidal cages

In seven Weeks-lab confocal sequences, 22,420 of 34,438 successive pairs of radial maxima (65.1%) pointed toward the same shell particle. Counting just the first pair per tracer gives 577 of 1,043 (55.3%). At those maxima the tracer was still in its central spatial region. The counts describe directional persistence of cage rattling. They do not measure the curvature of a law for successive exits. [Trajectory data and acquisition intervals](https://faculty.college.emory.edu/sites/weeks/data/mono.html)

## Measurement

Use one cage per tagged center within each movie. Sort candidate seeds by frame, central particle ID, and the sorted tuple of twelve shell IDs. Choose the first seed for which the twelve particles support the original twenty faces at the seed frame. A seed with only one intact observed frame is eligible. Keep the contiguous sequence from that frame up to the first missing particle observation or change of the labelled convex hull. Later recovery of the shape does not extend this sequence. Seed choice never uses the number of future frames or maxima.

At each retained frame, subtract the mean position of the same twelve shell particles from the central tracer. Retain an interior frame if the length of that displacement strictly exceeds both neighboring lengths. Endpoints and flat peaks are excluded. For each maximum, select the shell particle whose contemporaneous direction from the mean has the largest cosine with the tracer displacement. Record the shortest path between consecutive selected shell vertices on the seed graph, in edges. Every vertex has one vertex at distance zero, five at distance one, five at distance two and one antipode at distance three. No cosine ties occurred. There is no temporal smoothing or excursion-size cutoff.

## Counts

Each histogram lists repeat, neighbor, distance two and antipode, in that order. A particle ID identifies a tracer within its own movie. A tracer or its neighbors can experience correlated motions. Frequencies weight longer trajectories more heavily in the all-pair column. Imaging cadence, cage distortion and localization error also affect peak directions.

| Archive | All-pair histogram | First-pair histogram |
| --- | --- | --- |
| t19508i | 3,845 / 1,352 / 100 / 8 | 84 / 27 / 3 / 0 |
| t19603q | 4,728 / 2,309 / 203 / 29 | 71 / 40 / 2 / 0 |
| t19607i | 4,146 / 1,667 / 88 / 9 | 70 / 38 / 3 / 0 |
| t19615i | 4,285 / 1,320 / 48 / 13 | 94 / 27 / 1 / 0 |
| t19813q | 3,025 / 2,087 / 162 / 22 | 84 / 51 / 8 / 1 |
| t19823q | 1,724 / 1,385 / 106 / 13 | 82 / 81 / 3 / 0 |
| t20156q | 667 / 884 / 200 / 13 | 92 / 147 / 33 / 1 |
| **Total** | **22,420 / 11,004 / 907 / 107** | **577 / 411 / 53 / 2** |

All seeds comprise 1,613 distinct tracers across 112,598 frame/tracer observations, with 35,644 maxima. Restricting these same seeds to those passing the field-of-view boundary certificate at their first frame leaves 719 tracers and 20,649 pairs, with counts of 13,100 / 6,856 / 608 / 85. Taking one pair per qualifying tracer gives 281 / 232 / 21 / 0 (534 tracers). As a sensitivity check, independently choosing each tracer's earliest certified intact seed gives 13,111 / 6,867 / 609 / 85 across 20,672 pairs and 286 / 233 / 22 / 0 across 541 first pairs. The certificate tests the initial Delaunay tetrahedra against omitted sites outside the sample hull.

## Reproduction

Run the main Weeks trajectory replay to generate the coordinate and seed files. From this folder, use the Python environment for the main replay and run `python check_turning.py /path/to/weeks-replay /path/to/turning-results`. The script calls the same position loader and supporting-plane test in the parent directory's `mobile.py`. The regenerated `summary.json` gives all per-dataset, per-cohort histograms. Each `*.turning.json` contains the seed frame, center, shell IDs, peak frames, selected shell particle IDs and both distance summaries for each tracer. [Aggregate results](summary.json) · [Analysis code](check_turning.py)
