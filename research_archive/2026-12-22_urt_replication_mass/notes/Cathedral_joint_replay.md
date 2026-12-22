*From [Cathedral_joint_replay.zip](../files/Cathedral_joint_replay.zip), `Cathedral_joint_replay/README.md`.*

# Can an entire Cathedral bind a moving disturbance?

**The copy rule does not determine a unique energy or inertia.** I built a reciprocal coupling of the two saved engines, then let energy travel between whole copies of that system. Under the tested couplings both the copied displacement and the prepared rotation spread. The resulting waves have calculable inertia in model units. No particle rest mass follows.

![Energy across linked copies](../files/Cathedral_transport.png)

## 1. What follows from replication

In the interior of $0<x,y,z<1$, put $q_i=\log y$ with $x,z$ the adjacent shares. The equation $y+xz=1$ becomes

$$q_{i-1}+q_{i+1}-\log(1-e^{q_i})=0.$$

An exact scalar action on a line or periodic cycle is

$$S[q]=\sum_i\left[q_i q_{i+1}+\operatorname{Li}_2(e^{q_i})\right].$$

Differentiating gives the equation above since the derivative of the dilogarithm term is $-\log(1-e^{q_i})$. The endpoints with zero shares must be treated in the original variables. This is a variational representation. The expression need not be a positive energy. Multiplying it by a positive constant leaves the exact equation unchanged, so the equation cannot by itself normalise physical energy.

There is a second, stronger ambiguity. If two copies share the same outer values, subtracting their exact equations gives identical middle values. For a discrepancy $d$ between middle values, both $|d|^2/4$ and $|d|^4/4$ vanish exactly at agreement. The former gives a linear restoring force. The latter has zero linear stiffness at agreement. Exact replication cannot distinguish the two responses to failure. Even their wave spectra can differ without fitting any measurements.

### The literal graph test

I imposed the same scalar relation on **every unordered pair of neighbours** of each vertex. This is one possible interpretation of a branching graph. It is stricter than using only chosen face corners. If a centre is interior and has at least three neighbours, all neighbour products are equal and positive. Its neighbours are equal and interior, so this propagates. Values two steps apart agree. An odd cycle then forces the uniform solution $(\sqrt5-1)/2$.

Otherwise all shares are binary. A zero requires all neighbours to be one. A one allows at most one neighbour equal to one. In a complete four-vertex subgraph there can be at most one zero, leaving at least three mutually adjacent ones. That contradicts the second condition.

I checked the connected 1,063-site graph, with 594,700 neighbour-pair constraints, and both 32-state components of the 64-history graph. All have minimum degree at least three and a complete four-vertex subgraph. A combined 1,317-node support graph using incidence, history links, potential source paths and the 50 matches has the same obstruction. The simple adjacency of the separate 48-site gauge graph does too. The only exact assignment for this interpretation is uniform. This conclusion does not cover rules that single out some neighbours or allow errors.

## 2. One coupled equation to test

Let $Z$ contain all real phase-space variables. The following is the **candidate** I ran, using no fitted coefficient.

$$
\dot Z=\mathcal J(Z)\nabla_Z\left[
\sum_c\left(H_{254,c}+H_{1063,c}+\tfrac14\sum_{i=1}^{50}|z_{ci}-s_{ci}|^p\right)
+\tfrac12\sum_{e:c\to d}\|z_{d,V}-e^{iA_e} z_{c,V}\|^2
+H_A\right].
$$

Here $c$ labels a whole cell. For the main comparison $p=2$. The $p=4$ test changes the internal penalty only. The shared quantities are the 50 complex Hodge vertex values $z_V$ and the transverse spin components $s=n_x+i n_y$ at the same vertices. Matching these different physical variables is a hypothesis. Their coordinates agree within $6\times10^{-11}$ after relabelling. The kinetic law, archive constants, link costs, graph, sector identification and test launches are assumptions beyond the scalar equation. The complex fields need not be scalar shares in the interval $[0,1]$.

- $H_{254}$ uses the saved November 7 potential with the 190 complex vertices, edges and faces of the five solids, all 64 complex histories, equilibrium entropy feedback and equal kinetic weights. Both quartets sit inside the 64. The code evolves all coordinates, without truncating to the earlier 28+8 subspace.
- $H_{1063}$ includes the five solids, six regular four-dimensional polytopes, all 240 E8 roots with octonion pairs, visible and hidden spins on every site, all 12,968 links, 61,850 triangles and 762 polygons. It uses the archived instantaneous Gibbs term and curvature proxy. Its aligned relative equilibrium defines zero excess energy.
- $\mathcal J$ uses canonical position–momentum blocks for the Hodge fields and gauge variables, the archived cross products for the spin fields and canonical octonion pairs. Each internal link exerts reciprocal forces. One complete cell has 11,234 real state entries before accounting for fixed-length constraints. The link energy gradient on $z$ is $d/2$ for the quadratic test and $|d|^2d$ for the quartic test, with the opposite transverse gradient on the spin.
- For a single cell there is no external link. For the periodic line $A=0$ and $H_A=0$. In the separate gauge run I used all 528 directed links between 48 cells. I set $A=Na$ using the saved construction of the transverse basis and $H_A=(|p_a|^2+a^T H_{153}a)/2$. The 481-dimensional stiffness is an archived vacuum Hessian, with positive eigenvalues 1.0776 through 2291.89. Its canonical kinetic term and the link interaction are choices. This is a transverse response model, without an independently derived gauge field evolution or Gauss law. The state has 540,194 real entries.
- The 24-slot Euclidean clock enters one launch through its solved histories. Its slots do not supply an additional real time. The density free energy was checked against the full trace-one eight-state Gibbs minimum, including the 63 tangent curvatures. This preserves the archived equilibrium response. There is no independent law here for arbitrary moving eight-state coherences. The spin Gibbs term admits a fourfold-degenerate doublet representation. The model does not establish a unique dynamical completion of every proposed hidden field.

### Checks and initial data

For a general perturbed state, centred directional energy differences agreed with the joint gradient within $2.7\times10^{-10}$. The energy derivative from the equations was below $8\times10^{-15}$ in both tests. The conserved common rotation charge combines the Hodge phase charge with the negative change of $\sum(n_z+h_z)+\tfrac12\sum u^T L_x L_y v$. Its derivative was below $2.1\times10^{-15}$. I also checked the gauge link gradient to $1.3\times10^{-11}$. These are numerical checks.

The copied displacement is the actual middle row relative to the constant $\alpha=(\sqrt5-1)/2$. The two outer rows are $\alpha+d$ with $d=(Z_0+Z_1-Z_2-Z_3)/8$ using the prior cube indicators. Then $y-\alpha=-2\alpha d-d^2$. I kept the entire displacement and started from rest. The prepared rotation uses unit displacement in the first protected shape and perpendicular velocity $\sqrt2$ in the second. The clock case uses the first slice of the 012 cycle with histories from all 24 slots and zero velocity. The reverse check starts in the spin hierarchy. These are separate preparations. No cost-free real-time copying operation was assumed.

## 3. Energy exchange and transport

With a single cell, the quadratic link transferred up to 2.47% of the prepared rotation's total starting energy into the spin hierarchy by time 32. The quartic link gave 0.190%. The reverse launch transferred energy back to the Hodge system. A closed cell must conserve total energy. To distinguish that from a localised object I coupled whole cells along a line and measured excess energy in each one, assigning half of each external link to each endpoint.

| Nonlinear release | Internal cost | Start cell at launch | Start cell at time 12 | Largest share in any one cell at time 12 |
|---|---|---:|---:|---:|
| Copied row | Quadratic | 86.55% | 11.78% | 15.90% |
| Prepared rotation | Quadratic | 84.62% | 2.82% | 12.19% |
| Copied row | Quartic | 85.67% | 8.25% | 17.99% |
| Prepared rotation | Quartic | 83.51% | 4.95% | 11.69% |

A packet could simply move. Even the best five consecutive cells at time 12 held only 51.9% for the copied row and 42.3% for the prepared rotation in the quadratic case. The symmetric launch permits exact reflection reduction of the periodic 25-cell line. Repeating the copied run on 29 cells with tighter tolerance changed the central fractions by less than $1.5\times10^{-9}$. The furthest cell had under $3\times10^{-9}$ in that run. The nonlinear calculation is finite in time and does not rule out other nonlinear bound states.

On the 48-cell gauge graph at time 3 the starting cell held 28.26% for the copied row and 29.34% for the clock release. The gauge response was small but nonzero. The clock run's peak gauge energy fraction was $2.56\times10^{-10}$. Its relative total energy range was below $10^{-11}$ at tighter tolerance. The two clock resolutions agreed in the starting share to $1.1\times10^{-10}$. This graph is a different transport experiment with no continuum distance calibration.

## 4. What can be proved for weak signals

In the quadratic comparison on a line, linearisation about the aligned background separates the 50 vertex amplitudes from the unforced edge, face and history directions. The latter are initially zero for the copied and circular probes. The spin response includes the visible spins, hidden spins and the three-component octonion bilinear on the invariant quaternionic subspace of the aligned pairs. All octonion components were retained in the nonlinear runs.

For wavenumber $k$, put $\lambda=2-2\cos k$. The harmonic matrix is $G(k)=G(0)+\lambda P_V$ where $P_V$ selects the 50 shared amplitudes. It is positive definite on this response space. The relaxed spin term is positive and the mismatch removes the uniform vertex zero mode. In complex transverse variables $X=(z,n_+,h_+,C_+,-i\dot z)$ the equation is $\dot X=iJG(k)X$. The symmetric invertible $J$ exchanges the first and last blocks, and its middle blocks are $I,-I,-2\operatorname{diag}(s)$ with $s_j=\sqrt{1-(u_j\cdot v_j)^2}$. The dimension here is 2,466 complex components per wave number.

For a local analytic eigenbranch $Gx=\omega J^{-1}x$ normalised to $x^*Gx=1$, differentiation gives

$$\frac{d\omega}{d\lambda}=\omega\|P_Vx\|^2.$$

A flat branch must therefore vanish on the shared vertices and, by the first-order equations, on their velocities. Its energy inner product with a vertex-only launch is zero because $Gx=\omega J^{-1}x$. Thus the two launches cannot excite a flat branch. On an infinite line each fixed cell receives only oscillatory Fourier integrals over nonconstant bands. The matrices are analytic and the problem is similar to the Hermitian matrix $G^{1/2}JG^{1/2}$. Split each analytic branch at its stationary points, exclude arbitrarily short intervals around those points, and change integration variable to frequency on the remaining pieces. The integrals vanish at long times. **No fixed finite region retains a nonzero fraction of these linearised launches on the infinite line.** This argument concerns the chosen harmonic coupling. A freely moving narrow packet is a distinct question.

On 128 cells at time 32, the initial cell held 1.15% for the copied row and 2.06% for the prepared rotation. Their largest single-cell fractions were 8.47% and 6.97%. The two numerical calculations with 96 and 128 cells and different polynomial expansion widths agreed on the reported summary metrics to $4\times10^{-12}$. This test uses the weak-signal equations.

## 5. Inertia and mass

There are two distinct response measurements.

1. Eliminating spin variations at low frequency adds a positive correction $B^TH^{-1}T H^{-1}T H^{-1}B$ to the vertex acceleration coefficient. Here $H$ is the spin-side Hessian including the link, $T$ the inverse spin block of $J$, and $B$ the cross block. The correction is a Gram matrix. Its eigenvalues range from 0.000191 to 0.003570 above the assumed unit inertia. This is an internal induced response, measured even about the vacuum.
2. On a simple wave branch the inverse curvature $1/|\omega''(0)|$ measures how slowly group velocity changes with wavenumber. The lowest positive branch has frequency 0.669690 and inverse curvature 0.677550 in lattice units. Two spectral methods agreed on the branch frequencies to $10^{-13}$. Only 0.00969% of the copied row's zero-wavenumber energy occupies this branch. The prepared rotation's overlap is smaller still. Their dominant individual branches have inverse curvatures about 2.3406 and 1.5726, respectively. Several nearby branches contribute. These numbers describe waves.

Changing the internal quadratic link cost from $|d|^2/4$ to $|d|^2/2$ leaves exact agreement unchanged and shifts the lowest inverse curvature to 0.927794. The quartic internal link has no linear stiffness at all. These controls demonstrate why an uncalibrated choice of penalty cannot yield a unique prediction. There is no identified rest particle, physical momentum calibration or relation equating these coefficients to an invariant mass. No experimental number was used as a target.

## Replay and provenance

Run `sh replay.sh` in the unpacked directory on Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib, threadpoolctl and a C++17 compiler. The simulations use forked workers and may take several minutes. The source inputs are copied from the prior Cathedral copying and energy-bound bundles, including the pinned November 7 action and the Q153 Hessian. The copied launch follows the URT copy-bridge calculation. The gauge input hash and transverse basis check are in gauge.py. Logs, arrays and CSV tables are included. Run `python3 checks.py` and `python3 figure.py` for the saved results alone. The candidate equation is implemented in model.py, finite.py and gauge_run.py. The two spectral calculations are in transport.py and independent.py. No network access is required.

---
