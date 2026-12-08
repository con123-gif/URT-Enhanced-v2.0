# Testing the Cathedral current on measured successive exits

Cornelius Lytollis’s Newton’s Cathedral / Pure URT programme, 8 December 2026.

**Both fixed models fail on the measured exits of a semiconductor double quantum dot.** Neither quoted curvature can be assigned to this device. The experiments considered here do not measure the curvature on a twelve-port icosahedral shell.

## Data and predictions

Wadhia and colleagues recorded the empty, left-occupied and right-occupied charge states. We counted every transition out of the empty state, with left positive and right negative, following the authors’ tick labelling. We used the first acquisition by numeric ID at each of nine nominal dot voltages and the same 0.345 mV DC detector bias throughout. There are 76,626 recorded exits and 76,617 adjacent pairs, with no pair joining different acquisitions. The authors calibrated their detector to classify charge states. We used their published labels and fitted no detection threshold, field scale, baseline or model coefficient. [Research paper](https://doi.org/10.1103/5rtj-djfk) · [Pinned experimental data](https://github.com/aspects-quantum/equilibrium-clock-public/tree/3738ca280fff50a8e3a1d02cea26d3e143f234a7).

The observable $b$ is the fraction of repeated signs minus the fraction of switched signs. At each voltage we computed the pair field $h=\tfrac14\log(n_{++}n_{--}/(n_{+-}n_{-+}))$ and evaluated both fixed laws on their branches through zero. The current model's transformation into this field coordinate follows from its exact transition probabilities.

| Nominal voltage | Exits | Measured pair field | Observed $b$ | Current law | Stored-sign law |
|---:|---:|---:|---:|---:|---:|
| 0 mV | 7,536 | +0.00656 | 0.04127 | 0.11714 | 0.11758 |
| +0.455 mV | 6,837 | +0.00184 | 0.03716 | 0.11289 | 0.11293 |
| +0.955 mV | 11,549 | −0.04874 | 0.59474 | 0.02833 | 0.06275 |

At zero nominal voltage the four pair counts $(++, +-, -+, --)$ were $(1255,1806,1806,2668)$. Left accounted for 40.62% of exits. The first and second halves gave 40.48% and 40.76%. The simultaneous RF readout of the same acquisition gave 40.84% and $b=0.04223$. A 30-block time jackknife propagates sampling uncertainty jointly in $h$ and $b$. The observed-minus-current difference was −0.07586 (standard error 0.00466), and observed-minus-stored was −0.07631 (standard error 0.00477). Detector systematic errors lie outside that diagnostic. [All nine comparisons](verification.txt) · [Counts](clock_counts.csv).

## A test independent of the applied field

The exponential return-current law places the probability of choosing positive after either preceding sign strictly between **1/6 and 5/6**. At +0.955 mV, **88.59%** of exits after left went left, as did **90.42%** after right. Both exceed its 83.33% upper bound. The stored-sign rule requires at least one probability to be at most 66.67% at any fixed field. Both tests concern the actual two recorded exits. The current inequality also excludes rescuing the proportions by swapping the two signs.

**Proof.** In the [specified shell](../2026-12-08_spoke_return_current/README.md) the probability $r$ of returning at a positive-current port, conditional on the previous positive or negative departure, equals $617/868$ or $251/434$, respectively. Multiplying by the exact return kernel $(6I-A)^{-1}$ verifies this on all 30 centre-relative ground layouts. In either case $1/2<r<3/4$. The positive currents are 5 and 7, the negative currents −9 and −11. The positive-exit probability at current $f$ is $2e^{2uf}/(1+2e^{2uf})$.

For $u\ge0$ let $a,c$ be the maximum positive-exit probabilities for positive and negative ports, respectively. Then $a\ge c$ and $a+c\le4/3$. This uses $2y/(1+2y)+2/(2+y)\le4/3$ for $y\ge1$ and the larger absolute magnitude of the negative currents. Hence $ra+(1-r)c\le(2r-1)+(1-r)4/3<5/6$. The positive ports alone contribute at least $(2/3)r>1/3$. For $u<0$ the combined probability lies between $(2/3)(1-r)>1/6$ and $1-r/3<5/6$. For stored signs the two positive-exit odds are $2e^{2u}$ and $2e^{-2u}$, so one probability is always at most 2/3.

**Sampling uncertainty.** Given an upper bound $q$ for every next positive-sign probability, average the Bernoulli likelihood ratio $(p/q)^k[(1-p)/(1-q)]^{n-k}$ uniformly over $q\le p\le1$. This is a nonnegative test supermartingale starting at one. Each factor has conditional expectation at most one under the bound. Its reciprocal gives a tail-probability bound while allowing overlapping pairs. For current steering use all destinations after the first exit, with $q=5/6$. For stored signs apply $q=2/3$ separately to each preceding-sign row and take the smaller evidence value. One row must obey the bound. Even allowing a factor of 36 for choosing among nine voltage settings, two labels and two models, the bounds are below $3\times10^{-57}$ and $2\times10^{-85}$ respectively, conditional on these model assumptions and the published detector outputs.

## What can be inferred about curvature?

The predictions −21.8914 and −0.21948 concern the specified eight-positive/four-negative icosahedral shell and two perturbations of its routing. In the double dot, the single-exit preference itself changes with voltage. Replacing the predicted baseline with the measured fraction or rescaling voltage would introduce an additional calibration. The data already exclude both unchanged routing models for this physical assignment. A zero-field curvature on an icosahedral material remains unmeasured in the sources examined.

- **Four-state charge experiment.** We counted another 13,933 complete excursions from Fiusa et al.’s deposited measurements using their published, previously fitted detector levels and widths. A departure through the designated right barrier was positive. Within-run random-order tests for the sign word gave $p=0.720$, $0.153$ and $0.587$ at −0.955, +0.705 and +0.855 V. We kept the studies separate. [Preprint](https://doi.org/10.48550/arXiv.2611.37763) · [Source data](https://github.com/gfiusa/thermodynamic-inference-excursions/tree/39a22b1388c360d2cf6feec6b9981464b06bb9f4) · [Counts](four_state_check.txt).
- **Magnetic field sweep.** Sanz-Hernández et al. measured successive left/right turns of magnetic domain walls at Y-junctions. We digitized the mean statistics at all seven field angles in Supplementary Fig. 4. From −3° to +3°, the probability of going right after right changed from about 0.619 to 0.206. The pair fields from the mean conditional probabilities were nearly identical, −0.118 and −0.120. All seven estimates were negative. Transforming node averages does not give pooled event odds. This sweep cannot establish which curvature applies to a twelve-port centre. [Paper and supplementary figures](https://arxiv.org/pdf/2010.10389) · [Digitized results](magnetic_figure.csv).

## Reproduction

Run `python verify.py` in this folder with NumPy, SciPy and SymPy. It reconstructs the primary pair counts from the experimental time series, checks the finite-field model values and the all-field inequalities, and evaluates the evidence bounds. All nine arrays in `clock_states.npz` were checked element by element against the original authors’ labels, compressed losslessly as unsigned bytes. Measurements by Vivek Wadhia and collaborators. [Original Git blob identifiers](source_files.json) · [Original licence](CLOCK_DATA_LICENSE.txt).

The [source replay scripts](source_replays.zip) include the checkout reader, the zero-voltage uncertainty calculation, the four-state case and the magnetic-figure digitization. Extract them and pass the respective experimental source checkout to `read_clock_exits.py`, `clock_curves.py` or `read_four_state_exits.py`. For `read_magnetic_figure.py`, pass the original arXiv PDF and install PyMuPDF and Pillow.
