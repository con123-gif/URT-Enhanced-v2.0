# Trough-to-peak motion inside an icosahedral colloidal cage

On the same 33,787 pairs of turning points, 65.28% of consecutive peak **positions** pointed toward the same outer particle. Only 24.84% of consecutive **displacements from trough to peak** did so. Taking one pair per tracer gives 551/976 (56.46%) for position and 222/976 (22.75%) for displacement. The matched comparison holds the movie, tracer, cage, frames and shell fixed. [Matched counts](matched_endpoints.json) · [Source coordinates](https://faculty.college.emory.edu/sites/weeks/data/mono.html)

### Measurement

Each movie uses the same first intact shell and contiguous, gap-free observations as the [radial maxima analysis](../weeks/turning/README.md). At each frame, subtract the instantaneous mean position of the same twelve outer particles from the tracer position. A peak requires a radius strictly larger than its two neighbors. A trough requires a radius strictly smaller. At a peak, retrieve the last strict trough since the preceding peak, or since the segment began for the first peak. If none exists, omit the stroke and break the pair sequence there. Of 35,644 peaks in 112,598 frame/tracer observations, 34,880 had such a trough.

For the displacement reading, subtract the tracer's relative position at that trough from its relative position at the peak. Assign the vector to the shell site whose direction at the peak has the largest cosine with it. This uses laboratory axes and the original frame cadence throughout. Measure the graph distance between the selected vertices on consecutive eligible strokes. The endpoints of each matched pair can also be scored using their relative positions alone. Neither reading observes an exit from the central region.

| Recording | Eligible pairs | Same vertex, peak position | Same vertex, stroke | Same vertex, first stroke pair per tracer |
| --- | ---: | ---: | ---: | ---: |
| t19508i | 5,237 | 72.48% | 28.68% | 29.20% |
| t19603q | 7,206 | 65.02% | 27.50% | 27.78% |
| t19607i | 5,852 | 70.27% | 20.25% | 23.15% |
| t19615i | 5,591 | 75.59% | 28.42% | 28.69% |
| t19813q | 5,205 | 57.04% | 22.82% | 17.99% |
| t19823q | 3,122 | 53.49% | 21.14% | 23.72% |
| t20156q | 1,574 | 38.06% | 18.30% | 16.09% |

For all eligible stroke pairs the distance counts are 8,394 repeats, 17,958 neighbors, 6,667 at distance two and 768 antipodes. First pairs alone give 222 / 530 / 206 / 18. Restricting the same first seeds to those certified against field-of-view boundary effects gives 5,031 repeats among 20,310 stroke pairs (24.77%) and 122/504 first pairs (24.21%). Independently choosing the earliest qualifying certified seed per tracer gives 5,033/20,327 and 122/510, respectively. [Full counts](summary.json)

Tracer 3670 in t19603q illustrates the distinction. All 157 peak positions were closest in angle to particle 3741. Of 156 observed trough-to-peak displacements, 59 pointed toward that particle, while 43 of the 155 consecutive stroke pairs pointed toward the same site as each other. A persistent off-center position can coexist with movement in several directions.

### Control for local directional preference

To quantify the repeat rate attributable to unequal use of the twelve directions, hold each tracer's observed direction counts fixed and permute its stroke directions in time. For a tracer with $N$ strokes and counts $n_j$, the exact repeat probability for any pair of distinct retained time slots is $\sum_j n_j(n_j-1)/[N(N-1)]$. Multiplying by the eligible pair count and summing over tracers gives 7,981.04 expected repeats (23.62%) against 8,394 observed (24.84%). For the first pair per tracer, the same calculation gives 226.39 expected against 222 observed. These are conditional expectations, with no fitted correlation times or emission probabilities. The sampling cadence and measurement noise can also affect short displacements. [Shuffle expectations](shuffle_summary.json)

### Reproduction

Generate inputs with the Weeks replay. From this folder run the following commands with its Python environment.

```sh
python check_strokes.py /path/to/weeks-replay /path/to/results
python verify_strokes.py /path/to/weeks-replay /path/to/results
python shuffle_expectation.py /path/to/results
```

The calculation imports the Weeks loader, shell selection, shape test and graph from `../weeks/turning/check_turning.py`. Set `--weeks /path/to/weeks` in the first two commands for another package location. The independent verifier scans frames chronologically, checks every stored trough, peak, chosen shell site and distance from raw positions, and recomputes the peak-position reading on precisely the retained pairs. The event rows contain each trough frame, peak frame, selected shell-particle ID and distance from the previous eligible stroke. A null distance marks the first valid stroke or a break. [Per-center counts](per_center.csv)
