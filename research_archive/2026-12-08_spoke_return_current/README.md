# How a returning particle can reproduce the angular response

Cornelius Lytollis’s Newton’s Cathedral / Pure URT programme, 8 December 2026.

The centred icosahedron fixes a current at each of its twelve outer sites. Reading that current when a particle returns to the centre can reproduce the proposed angular susceptibility without storing the previous departure during the excursion. Two mechanisms that agree on the initial angle give widely separated predictions for the curvature of the response. The identification of the physical scatterer and the physical observable remains conditional.

## Deriving the signal from the shell

Fix one ground-state spin pattern and write its twelve centre-relative signs as a column $s$. Eight signs are positive and four negative. The particle jumps at unit rate along each shell edge and each spoke. Let $K_{iv}$ be the chance that a particle departing by port $i$ next returns by port $v$. Write $A$ for the shell adjacency matrix. The first jump either goes directly to the centre or to one of five neighbours, giving

$$
6K=I+AK,\qquad K=(6I-A)^{-1}.
$$

The requirement that the arriving signal have mean $s_i$ for **every** departing vertex is $K f=s$. It has one solution,

$$
f=(6I-A)s.
$$

This is also the net current leaving each outer node of the unit-conductance network with shell voltages $s$ and centre voltage zero. Each ground layout has two currents of −11, two of −9, six of +5 and two of +7 in these units. The signed currents are physically implementable in an analogue network. Using them to route a particle is a separate coupling assumption. A position-only Markov walk with a single centre loses the history at each return and cannot generate any field-dependent adjacent cross-odds from static rates alone.

## Two mechanisms with the same first derivative

Keep the total exit rate at the centre fixed at 12 and all direct return rates at 1. When the particle arrives at vertex port $v$, weight each possible outgoing sign $j$ by its unforced probability times $\exp(u f_v j)$ and normalize over the outgoing signs. Choose uniformly among ports with the selected sign. The scatterer senses the direction of arrival. Compare this with applying the same rule to the previous departing sign, retained in a register. In both cases calibrate the field from consecutive departure signs by $h=\tfrac14\log[w_{++}w_{--}/(w_{+-}w_{-+})]$.

Let $b$ be the mean product of consecutive departing signs and $m$ the mean of a single departing sign. The conditional zero-field derivative of the next mean at departing vertex $i$ is $(1-m^2)(K f)_i$. Thus the current and the stored sign give exactly the same first-order transition at each vertex. The results below use the measured cross-odds calibration for both derivatives, including its second derivative. The different conditional second moments of the current supply the curvature test.

| What the scatterer reads | $m'(0)$ | $b'(0)$ | $b''(0)$ |
|---|---:|---:|---:|
| Current at the returning port | 8/27 | 80/81 | −111712/5103 |
| Stored sign of the previous departure | 8/27 | 80/81 | −160/729 |

The earlier readout multiplies $b'$ by the centre occupation $1/13$ and by the independent shell half-cycle angle $\pi/\varphi$. This gives $80\pi/(1053\varphi)$ for either rule. Taking small positive and negative fields and measuring the curvature of $b$ distinguishes them. No angular value sets the current or enters the rates.

Two controls matter physically. A symmetric stochastic scatterer fed by equal flux at all twelve ports keeps the sign mean fixed. Whenever its perturbation changes the cross-odds to first order it gives $b'(0)=64/81$. The code constructs one explicit such scatterer. In a separate control, independent exponential exit clocks with raw rates $\exp(hij)$ give the same entire sequence law as stored-sign steering but allow the residence time to respond. The angular susceptibility sampled at random physical times changes to **0.1310576813**. The centre occupation has derivative **−4/507** instead of zero. Both statements have been checked on the 52-state marked spatial generator.

## Exact reconstruction over a finite field range

One can also demand reproduction of the entire stored-sign routing law at each departing vertex. This is a stronger design requirement than reproducing its first derivative. Put $t=\tanh h$. The desired positive-exit probability after sign $i$ is $2(1+it)/(3+it)$. It is affine in $i$. Applying $K^{-1}$ to that two-valued column gives the unique positive-exit probability conditioned only on the actual return port,

$$
q_v=\frac{6-2t^2+4t f_v}{9-t^2}.
$$

Reconstruction is exact precisely on the following range, including the endpoints,

$$
-22+\sqrt{481}\ \leq t\leq\ 14-\sqrt{193}.
$$

Indeed, $K\mathbf1=\mathbf1$ and $Kf=s$ give the desired transition for every departing vertex. The extreme currents −11 and +7 fix the exact interval on which all twelve probabilities lie in $[0,1]$. Beyond it the unique inverse requires an inadmissible probability. Within it this designed scatterer reproduces the entire departure sequence, so arrival direction or the microscopic routing law would be needed to distinguish it from stored-sign steering. The curvature test above concerns the two exponential steering laws.

## Direct comparisons independent of angular steering

For every one of the 60 physical spin ground states, the mean sign products on shell pairs at graph distances one, two and three are **−1/5, +1/3 and −1/3**. In particular, exactly four of the six opposite pairs disagree in every single ground state. This statement needs neither a perturbation nor a probability distribution on ground states. The four minority sites contain exactly one shell edge. If they contained opposite vertices, each of the other two sites would be adjacent to one of those vertices and there would already be two minority edges. There are therefore four unlike antipodal pairs. The total shell pair sum is $(4^2-12)/2=2$. Subtracting the nearest-edge sum −6 and opposite-pair sum −2 gives the distance-two sum 10.

Denoel and colleagues measured a Tb–Au–Si material with a Tb ion at each of twelve shell positions and at the centre. Their 5 K neutron refinement gives a threefold whirling ordered structure (Fig. 2, reported magnetic group $R\bar3$). This permits a specific test of the assignment $s_v=\mathrm{sign}(\mathbf M_c\cdot\mathbf M_v)$ for the **refined ordered moments**. The threefold operation fixes the centre and partitions the twelve shell sites into four triples. The number of positive projections must be a multiple of three. Eight is excluded. This rules out an individual model ground texture as that mean structure. Neutron Bragg refinement averages magnetic moments and did not measure instantaneous sign patterns or the temporal angular susceptibility. [Physical Review B 114, 084404 (2026), pp. 2–3](https://doi.org/10.1103/n3yq-b937).

The archived Q101 dynamics supply an additional prediction for a time series of labelled spins. With $C_k$ the autocorrelation at one spoke after $k$ minimal moves, the exact relation $2C_3+C_2=3/2$ holds independently of the chiral field. An oriented three-spoke observation supplies a second test and the sign of the field. [Definitions, source and exact identities](Q101.md).

## Reproduction and scope

From this folder in a checkout of the repository, run `python verify.py` and `python chiral_spoke_response.py`. The first command checks all ground patterns, exact excursion probabilities, the field window and both clock conventions. The second checks the archived Q101 source blob before running the native geometry and computing the time correlations. Dependencies are Python 3.11, SymPy, NumPy, SciPy and NetworkX. [Finite-check output](verification.txt) · [Native Q101 output](q101_results.txt) · [Prior angular proof](../2026-12-08_angular_response_identifiability/README.md).

**Status** — Exact results for the finite models and stated observations. The physical comparison excludes one static assignment to one material. No time-resolved physical measurement of the current-scattering mechanism or its susceptibility is established here.
