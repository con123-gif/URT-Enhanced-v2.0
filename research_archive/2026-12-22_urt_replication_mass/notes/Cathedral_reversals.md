*From [Cathedral_reversals.zip](../files/Cathedral_reversals.zip), `Cathedral_reversals/README.md`.*

# Cathedral | Why the circulation reverses

**The direction changes because two vibrations slip past each other in phase.** Energy moves between three shapes while the flow changes sign. Keeping energy in the five dodecahedral modes is possible without reversal. The calculations give no evidence that a reversal selects a stable particle mass.

![Circulation and retained energy](../files/Cathedral_reversal_test.png)

## What I tested

The scalar copy rule is $y+xz=1$. It allows continuous, five-step cycles arbitrarily near the constant solution $(\sqrt5-1)/2$. It has no velocity, energy or rule for assigning a time interval. In the existing binary construction, imposing this relation at the 60 face corners with shared vertices yields five masks. Projecting each pair's overlap onto dodecahedron stiffness 2 gives ten unit pulses. These are particular preparations. The copying equation alone does not imply the projection, release from rest or choice of pulse.

I retained the November 7 potential, equilibrium entropy response and the saved comparison with equal kinetic weights and real time. There is no fitted mass, external drive or damping. I chose launch amplitudes, comparisons, integration steps and durations for testing. One vibration period means $2\pi/\sqrt2$ in this model. All 190 geometry and 64 history coordinates are accounted for. The real releases remain real under the complex equations.

The force acts nonlinearly in 28 geometry and eight history directions. The projector commutes with the harmonic stiffness to within $2.9\times10^{-14}$ in matrix norm. The remaining 162 geometry and 56 history directions are independent linear or free modes. Their energy counts in the total. Lifting the active calculation back to all 254 coordinates agreed with the full gradient within $4.3\times10^{-15}$ on 257 points of the main run. The two quartets are inside the 64 histories. The entropy populations equilibrate at each step.

## Derivation from the forces

I measured the spring power around each oriented face by summing $(x_i\dot x_j-x_j\dot x_i)/2$ along its edges. This follows from dividing each spring energy equally between endpoints. The diagonal terms telescope. Weighting by the twelve outward normals gives an internal circulation vector. This observable omits power through inter-solid and hidden couplings and has no established interpretation as physical spin.

On the 20 unit vertices, normalise each of the following five columns to length one.

$$
(z^2-x^2,\quad 2y^2-x^2-z^2,\quad 2xz,\quad 2xy,\quad 2yz).
$$

They span the stiffness-two space. Call the first and third coordinates $a,b$. The y-current matrix in this basis has only two independent nonzero entries, $K_{13}=k=0.7837136697$ and $K_{45}=-k/2$, using one-based indices. Pulse 0 starts with coordinates approximately $(-0.64550,-0.5,0.57735,0,0)$. For this run, the first pair reconstructs the measured y-current across the whole dodecahedron with maximum absolute error $1.12\times10^{-12}$.

$$
J_{ab}=k(a\dot b-b\dot a),\qquad
\dot J_{ab}=k(a f_b-b f_a),\qquad
\ddot q=-2q+f_q .
$$

The common linear restoring force cancels. For the actual nonlinear remainder, write $u=F x$ for the portal readout of the geometry, $D=B\,\mathrm{diag}(1,1,1,1,\Delta,\Delta,\Delta,\Delta)$, $S=D^T u^2$ using componentwise powers and $h$ for the driven histories. The geometry force beyond the linear term is

$$
-F^T\big[u\odot D(\alpha\odot S-2h)\big],\qquad
\ddot h+\mu\odot h=S .
$$

Here $\alpha=(2-p_5,1+p_5)$, $\mu=(18,16)$ repeat by quartet and $p_5$ is the archived equilibrium population. The portal is applied to the vertex coordinates. Projecting this expression onto the two shapes gives the two forces in the current equation. With $q=R_q\cos\theta_q$, $\dot q=-\omega R_q\sin\theta_q$, $\omega=\sqrt 2$, direct differentiation gives

$$
\dot\theta_q=\omega-\frac{q f_q}{\omega R_q^2},\qquad
J_{ab}=k\omega R_aR_b\sin(\theta_a-\theta_b).
$$

The unequal force corrections change which motion leads. At the first crossing the phases line up, at the second they oppose, and at the third they line up again. Both amplitudes remain nonzero. The middle shape carries energy even though it drops out of the current formula.

## What changed at a turn

| Reference period | Energy of the two current-carrying shapes | Energy in all five low modes |
|---|---:|---:|
| Launch | 74.99% | 99.982% |
| 8,659.26 | 38.09% | 99.977% |
| 11,799.48 | 37.42% | 99.984% |
| 20,296.12 | 74.84% | 99.989% |

The entries are harmonic energy divided by the full conserved energy, sampled nearest each crossing. Interaction energy stays in the denominator. This accounting does not assign individual interaction terms to a site. Over 65,536 periods the two-mode share ranged from 35.33% to 75.22%. The five-mode share never fell below 99.925% at the recorded samples. Bare history energy peaked at 0.01082%. The effective number of sites carrying the five-mode pattern, from inverse participation of $x_i^2+\dot x_i^2/2$, ranged from 7.2 to 15.41 out of 20.

Nine changes survive 128-period averaging. Eight samples per period resolve 13 sign changes including brief recrossings near 32,280 and 60,890. Total energy varied by less than $5.8\times10^{-11}$ relative. Halving the steps per period from 128 to 64 gave 8,659.27 for the first event. An independent scheme with exact linear evolution gave 8,659.65 at one sample per period. Its accumulated nonlinear impulses reproduced the current within $6.3\times10^{-11}$. The first peak near period 3,927 has contributions +0.17910 from the quartic force, +0.17945 from entropy, −0.02466 and +0.00006 from the histories. By period 8,659 the cumulative contributions are −0.00460, −0.00440, +0.00900 and +0.000046. Freezing both dynamic quartets while leaving the instantaneous nonlinear terms intact moved the first crossing to 7,924.41. The histories affect the timing. Their return of energy is unnecessary for the turn.

## Is reversal a trapping mechanism?

- **Same energy, different shape.** Pulse 3 at amplitude 0.9997316229 matches pulse 0's total energy 1.0001849799. Over 65,536 periods its current magnitude stayed below $8\times10^{-14}$. It kept at least 99.762% in the five modes. Reversals are unnecessary for high retention. The shapes differ, so the small retention difference cannot be attributed solely to reversal.
- **Same state, opposite velocities.** At period 8,600 I continued the release and separately reversed every velocity. In the next 128 periods only the forward branch crossed zero. Both retained over 99.927% at the sampled times. This checks local reversibility and rules out an obligatory immediate loss on the branch without a turn.
- **Unstructured disturbances.** I launched 32 real Gaussian directions in the geometry and 32 across all 254 coordinates at norm 1/4 from rest, seed 20261221. Over 16,384 periods, 29 and 32 respectively showed both signs above magnitude $10^{-10}$ on the largest Cartesian component of the projected five-mode current. This test allows axis changes and brief turns. The largest gains over the initial five-mode share were 0.02623 and 0.01999 percentage points. No run exceeded 3.072% in those modes. These examples show direction changes with little capture.
- **An exact limit on capture.** Complete each history potential square as $\mu(h-S/\mu)^2/2+(1/4-1/(2\mu))S^2$. Both coefficients are positive, and the normalised entropy free energy is nonnegative. The five-mode energy cannot exceed the initial active energy because the complement does not exchange energy with it. The maximum accessible fractions for these two ensembles were 32.40% and 25.51%, even in principle.

## Does reversal choose an energy unit?

For launch amplitude $A$, the initial energy is $A^2+O(A^4)$. The initial current derivative is approximately $0.000344462 A^4$. A smaller vibration produces a slower change of direction.

I also calculated a leading weak-amplitude prediction independently of the crossing data. Write the low mode coordinates as $A\operatorname{Re}(z e^{i\omega t})$. With $V$ the portal restricted to these five modes and $c=Vz$, the constant and second-harmonic sources are $S_0=D^T|c|^2/2$ and $S_2=D^Tc^2/2$. Their particular responses have denominators $\mu$ and $\mu-8$. Keep the fundamental harmonic of the cubic gradient and evaluate $\alpha$ at zero amplitude. In slow time $s=A^2N$ for period count $N$, this gives

$$
\frac{dz}{ds}=\frac{i\pi}{2}V^T\left[c\odot D((\alpha-2/\mu)\odot S_0)
+\frac{\bar c}{2}\odot D((\alpha-2/(\mu-8))\odot S_2)\right].
$$

This averaged equation predicts the first turn near $A^2N=2691.2$. The approximation is poor at unit amplitude and improves as the launch shrinks.

| Amplitude | Initial energy | Measured first turn times amplitude squared |
|---:|---:|---:|
| 1 | 1.000185 | 8,659.26 |
| 1/2 | 0.250012 | 4,725.98 |
| 1/4 | 0.062501 | 3,232.87 |
| 1/8 | 0.015625 | 2,831.47 |
| 1/16 | 0.003906 | 2,727.61 |

The same sign change occurs at energies spanning a factor of about 256. Opposite signs at two fixed times persist under small variations of the launch by continuous dependence on the initial data. This permits intervals of reversing energies in the real-time model. There is no evidence here for indivisible packets. This calculation supplies no quantum spectrum.

## Independent test across 1,063 sites

The separate spin and octonion action links all five solids, the six regular four-dimensional polytopes and 240 E8 roots on 12,968 links. I mapped the same pulses by matching vertices and checking adjacency. I used the small transverse response about its aligned relative equilibrium with conserved pair overlaps. This tests spreading of the launch shape. It does not simulate the nonlinear reversals of the previous model.

For reproducibility, let $a,b,c$ here denote complex transverse displacements of the visible spin, hidden spin and local octonion bilinear respectively. On the quaternionic subspace occupied by the aligned pairs, the bilinear obeys $\dot C=-2n\times C$. Set $r=1+\eta$, $s_j=\sqrt{1-(u_j\cdot v_j)^2}$. The quadratic energy is

$$
\sum_{ij\in E}|a_i-a_j|^2/4+
\sum_i [\eta(1+\tanh r)|a_i|^2/r+r|b_i+a_i/r|^2]/2+
\sum_{j\in E_8}|c_j+s_j a_j|^2/(2s_j).
$$

The curvature terms start at fourth order. I diagonalised the 2,366-component evolution $\dot f=i\,\mathrm{diag}(1,-1,-2s)Hf$, with block sizes 1063, 1063, 240 and $H$ the quadratic Hessian. Against the nonlinear right-hand side, reducing the perturbation from 0.0004 to 0.0002 reduced the relative error from $6.16\times10^{-7}$ to $1.54\times10^{-7}$.

With half the link energy counted at each endpoint, pulse 0 starts with 66.13% on the dodecahedron because its links to the 600-cell are already strained. Over 1,025 samples from 0 to 64 in this model's own time, its share ranged down to 7.50%, averaged 32.79% and ended at 14.62%. It recovered substantially between minima. The icosahedron reached 59.14% and the E8 sites reached 0.66%. Pulse 3 reached a dodecahedral minimum of 7.12%. This is redistribution on a closed graph. There is no inference of permanent decay.

## Physical limit and replay

The saved equal-inertia dynamics, Euclidean clock, separate gauge Hessian and spin–octonion hierarchy lack a specified joint real-time interaction. I supplied no new coupling between them. A physical mass identification would need an isolated rest excitation, a relation between energy and spatial momentum and evidence of stability against available decay channels. The internal current is distinct from the complex phase charge, which vanishes throughout the real release. Finite-time retention cannot establish an indefinitely stable particle.

Run `sh replay.sh` from this directory with Python 3, NumPy, SciPy, mpmath, Matplotlib and g++ with OpenMP. Allow at least 2 GB of working disk space. The archive includes the relevant sources from the previous rotation, stability and formation runs, sampled data, logs, crossing times and the plot. The large uncompressed trajectories are regenerated. Use `python3 figure.py` for the plot alone. The main and quiet plots average samples taken every four periods over 128-period windows. The quoted extrema use the higher-cadence records. Different systems may round crossings differently.

---
