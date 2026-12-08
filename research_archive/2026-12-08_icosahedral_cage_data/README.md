# Does the Cathedral current govern motion in a measured icosahedral cage?

**The seven recordings resolve 33,787 consecutive pairs of outward movements inside real icosahedral cages. The direction repeated in 8,394 pairs (24.84%). The Cathedral return-current law gives a sharp maximum of 129/868 (14.86%) for successive departures at any drive and after any previous port.** The movement direction is measured by the change in the tracer's position relative to the shell centroid, from one radial minimum to the next maximum. Assigning those recorded movements to Cathedral departures fails this comparison. [Trajectory source](https://faculty.college.emory.edu/sites/weeks/data/mono.html) · [Bound from all 30 spin layouts](model/CONDITIONAL_REPEAT.md)

The current bound is exceeded in all seven movies (18.30% to 28.68%). The first eligible pair from each tracer gives 222/976 (22.75%). The same first-seed cohort with the initial imaging-boundary certificate gives 5,031/20,310 (24.77%). Both the current rule and its stored-sign competitor also cap the conditional chance of aiming a departure at any specified port at 25%. In one boundary-certified cage 97 of 138 recorded strokes aimed at the same site. That site pointed almost exactly along the microscope's depth axis. A separate lateral-port scan did not establish a discrepancy after the same search correction. The results test the mapping of the **recorded** directions. They cannot distinguish true cage anisotropy from anisotropy in the measurement. [Stroke analysis](stroke_control/README.md) · [Uncertainty and instrumental sensitivity](DEPENDENCE.md)

**The recordings do not determine the curvature for full port exits.** The centre tracer remained closer to the moving shell centroid than to any shell particle in all 180,441 intact cage/frame observations. Sampling intervals were 10–120 seconds. Sub-frame motion is unresolved. None of the seven conditions imposed the model's signed field. A zero event count does not give a zero derivative.

## Where the two ceilings come from

At each departure the two specified exponential rules choose a sign and then choose uniformly among the ports of that sign. There are eight ports of one sign and four of the other. Whatever the previous port, the microscopic field, or the probability of choosing that sign, the chance of picking that particular port again is at most one quarter. This conditional bound holds before averaging and does not require equilibrium or knowledge of the sign layout. It applies to these two rules and the stated event mapping. It does not apply to arbitrary currents that can favor individual ports within a sign group.

The centred-icosahedral return kernel further limits the exponential current rule. After a positive departure the repeat chance cannot exceed 1/8. For a negative departure, exact enumeration gives the probabilities of returning to the positive class as 122/217 or 129/217. Combining these with the four fixed route currents gives the sharp repeat ceiling of 129/868. The stored-sign rule can approach 1/4 after a negative departure. [Proof and limiting cases](model/CONDITIONAL_REPEAT.md)

## What was measured

| Measurement in the seven movies | Observed |
| --- | ---: |
| Particle positions / recorded frames | 8,145,879 / 2,172 |
| Distinct 13-particle sets initially exhibiting the icosahedral graph | 2,986 |
| Tracer/cage frames with the original shell hull intact | 180,441 |
| Sampled crossings into a port region with this hull intact | 0 |
| Successive trough-to-peak movements aimed at the same shell particle | 8,394 / 33,787 |
| Repeat movement direction, first pair per tracer | 222 / 976 |
| Successive turning points aimed at the same physical shell particle | 22,420 / 34,438 |
| Same direction, first pair of each qualifying tracer in each recording | 577 / 1,043 |
| Same direction, first pair in the subset whose initial shell also passes the imaging boundary check | 281 / 534 |

Port-region assignment uses Euclidean distance to the instantaneous shell centroid and the twelve shell sites. For the turning-point diagnostic, each tagged centre is followed in its earliest intact labelled shell until any member disappears or a face changes. Identify strict local maxima of distance from the moving centroid. At each maximum select the shell direction with largest cosine to the tracer displacement. This analysis uses no fitted threshold, field, rate or smoothing parameter. The central and outer sites need not lie on an exactly regular icosahedron. Counts can be correlated within a movie. The absolute ceiling is a probability prediction. We report the observed proportions and all seven recording-level checks without assuming independent repeats.

As a further control, discarding the shape requirement yielded 36 successive complete region-excursion pairs from nine tracers, all in the least concentrated recording. Their distances on the original shell graph were 0, 1, 2 and 3 edges in 24, 9, 3 and 0 cases. The original hull was absent at the port-region sightings. The old-port labels also repeat frequently under this relaxed definition. [Raw-data replay and controls](weeks/README.md) · [Turning point extraction](weeks/turning/README.md) · [Per-tracer counts](weeks/turning/per_centre.csv)

Comparing the exact same 33,787 pairs shows why measuring movement matters. The sector containing the peak position repeated in 65.28%, while the actual trough-to-peak displacement repeated in 24.84%. Shuffling the observed directions within each tracer preserves its directional preferences and predicts 23.62% repeats on average. This descriptive control is separate from the field-free model test. One tracked centre had 157 radial maxima that all pointed towards the same shell particle. A persistent displacement from the shell centroid explains how an angular sector can repeat throughout a movie without a tracer ever reaching that neighbour. An exact, time-uniform calculation accounts for searching all track IDs and does not require different tracers or consecutive peaks to be independent. [Dependence calculation and interpretation](DEPENDENCE.md)

## What would distinguish the two currents

Let X be the probability that successive full departures repeat a port and Y the probability they use antipodal ports. At zero drive both mechanisms give X = Y = 1/12 and dY/dX = −1/2. The Cathedral exponential return-current rule gives d²Y/dX² = 54/7 there. The stored-sign rule gives zero and obeys 8Y + 4X = 1 at every field. This is a curvature of port frequencies. It differs from the curvature of adjacent signs as a function of their calibrated field in the preceding study.

A one-condition test is also available. Partition consecutive full departures by their graph distance (0, 1, 2 or 3), and normalize the four frequencies by their zero-field values. Two explicit linear combinations vanish for the stored-sign law. The current violates at least one at every finite nonzero field. Exact arithmetic checks all 30 admissible ground layouts. Neither unknown physical sign labels nor an estimate of the field are needed for this mechanism comparison. Resolving the two predictions experimentally still requires a carrier that can actually depart through the ports and a readout that resolves those events. [Distance and flux derivations](model/PROOF.md) · [Curvature calculation](model/sign_blind_check.py) · [Preceding signed-curvature study](../2026-12-08_spoke_return_current/README.md)

## Other physical checks

- A different colloidal droplet experiment provides ten time-indexed snapshots per growth condition without particle IDs. A mutual-nearest-neighbour reconstruction of the icosahedral growth condition gives 480 repeated twelve-neighbour cages with the same inferred centre. Spatial matching can miss exchanges between exposures. [Data and reconstruction](chen/README.md)
- Time-resolved spectroscopy of a gold dopant entering an icosahedral silver core identified a stable centre-doped product. Both simple models cap the centre probability of an unselected rim-entry cohort at 1/13. The spectra distinguish chemical sites, but the paper supplies no calibrated centre-occupancy fraction or outgoing port history. [Experiment and radial calculation](gold/README.md)
- A physical twelve-sided die gave 126 repeats and 150 antipodes in 1,523 photographed consecutive rolls. An exact conditional comparison across all 30 sign layouts gives a largest two-sided p-value of 0.05558 for the stored-sign distance constraint. A die settles on a face after rolling and has no central excursion. This orientation control uses one rolling condition and supplies no measured curvature. [Source and replay](orientation_control/README.md)

Run `python verify.py` for the offline empirical ledger and structural checks. For a complete coordinate-level reconstruction, follow the Weeks replay instructions and then the turning-point instructions. Only derived results are included. Source archives are fetched by the replay and verified by hash.
