*From [URT_hidden_D4.zip](../files/URT_hidden_D4.zip), `URT_hidden_D4/README.md`.*

# Can returning routes generate a light mode?

**Verdict.** In a conservative wave representation of the URT shares, the order of five transfers can turn perfect return into a residual rotation. A specific model of nearest-neighbour coupling converts that rotation into two equal positive rest energies while a third mode remains massless. The scalar rule alone does not fix any small positive scale. No particle masses were used.

Run `python3 URT_return_modes.py` with NumPy and mpmath. It writes three CSVs in a fresh temporary directory. The included tables and results.txt come from an executed run. The script includes the proofs and D4 construction.

## The exact part

Use a row of three real amplitudes and write $s=\sqrt{x}$, $c=\sqrt{1-x}$. Choose

$$U(x)=\begin{pmatrix}0&c&s\\1&0&0\\0&s&-c\end{pmatrix}.$$

The first channel is the common vertex. An input there splits into the second and third channels. The second returns directly. Orthogonality and positive orientation determine the last row once the first two are chosen. This conserves the sum of squared amplitudes for arbitrary inputs. It is an added wave representation of the split. The variables are internal channels, not three assumed directions of physical space.

For a fixed share, the first-return amplitudes at lengths 2 and 3 are $c$ and $s^2$. At lengths $n\ge3$ they are $s^2(-c)^{n-3}$. The third channel can retain amplitude, so longer paths are present. At $x=0$ the first return is purely two-step. At $x=1$ it is purely three-step. A single coherent input and output with only two nonzero delays cannot be lossless at every frequency. The squared magnitude of $p z^2+q z^3$ on the unit circle has a varying cross term whenever both amplitudes are nonzero.

Number the five shares 1 through 5. The following is an equivalence, including zero shares.

$$U(x_1)U(x_3)U(x_5)U(x_2)U(x_4)=I
\quad\Longleftrightarrow\quad
x_i+x_{i-1}x_{i+1}=1\quad\text{for each cyclic }i.$$

Why? When the five transfers close, going two steps forward is the same as undoing the other three. The first diagonal entries give $\sqrt{1-x_i}=\sqrt{x_{i-1}}\sqrt{x_{i+1}}$. Conversely these five equalities match the first two rows of the forward and inverse transformations. Orientation fixes the last row. The full calculation is in the script.

This geometry has classical precedents. See V. Schechtman, [Pentagramma mirificum and elliptic functions](https://www.numdam.org/article/AFST_2013_6_22_2_353_0.pdf), section 2, on the right-angled spherical pentagon. No priority claim is made.

## Two ways round the five shares

In ordinary order 1, 2, 3, 4, 5 the same matrices leave a rotation $W$ of angle $\theta$. On a URT loop this rotation is the identity only at equal shares $r=1/\varphi$. Equal shares are the only point at which both orderings agree. Choosing ordinary order for the coupling is an additional assumption. In star order the light pair stays exactly at zero.

There is a separate consequence at zero. Join $(a,1-a,1,0,1)$ to $(b,1-b,1,0,1)$. All joins obey the local scalar equation. Requiring star closure on every sliding five-entry window adds a boundary condition. For the window $(1-a,1,0,1,b)$ its first cyclic equation is $1-a+b=1$, forcing $b=a$. Conversely repeating the block closes every window. The test accepted precisely 50 of 2,500 scalar joins under this added condition. It preserves the old share without forcing a reversal.

## What produces the energy in the extension?

Use the [previous D4 link model](https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-12-20_urt_d4_cancellation) with three internal components at each of five phases. Give each D4 link the same background history. For each phase sum two squared errors, the triangle circulation and the mismatch between the next phase and the transported current phase.

$$\mathcal Q=\sum_i\left(\|D A_i\|^2+\|A_{i+1}-A_iU(x_i)\|^2\right).$$

The two incidences receive equal weights by choice. Multiplying the second term by a common positive factor would multiply its eigenvalues by that factor. There is no independent bare mass term. The internal difference gives a diagonal coefficient of two because each phase occurs twice. Its off-diagonal terms allow cancellation. The spatial curl still annihilates gradients.

All internal transports except the final one can be removed by orthogonal changes of basis. The remaining twist has angles $0,\pm\theta$. The three lowest branches have internal coefficients $0,m,m$ where

$$m=4\sin^2(\theta/10),\qquad E_0a=\sqrt8\,\mathrm{asinh}\sqrt{m(m+12)/32}.$$

Here $a$ in $E_0a$ is the D4 relation length. The energy is a pole in the coordinate-time D4 spatial-vector response. The surviving zero sector requires gauge handling. Only the positive sectors were inverted. Four full 180-component matrix tests gave a maximum six-vector pole residual below $3\times10^{-14}$. This is a free model with extended modes. It does not establish particle trapping, exact Lorentz invariance or a stable interacting particle.

## Where the hierarchy test lands

At the zero-remainder boundary $(a,1-a,1,0,1)$ the trace of $W$ is $2\sqrt{a(1-a)}$. The split energy is between 0.540809 and 0.717672. No arbitrarily small positive energy comes from that boundary in this model.

Near equal shares the split energy is $0.41907405\,\|x-r\mathbf 1\|$ to first order. The script tests three directions at 100 decimal digits. At a deliberately imposed offset of $10^{-19}$ in the first starting share the energy is about $1.1273\times10^{-19}$. This is a sensitivity test. It shows how much asymmetry must be supplied. The recurrence returns that input after five steps and does not pick the offset.

The strict two-delay comparison in two_paths.csv uses two independent incoming channels at the shared vertex and no storage there. At the equal-share background the 16 real orthogonal sign and probability assignments have smallest nonzero one-step eigenangle 0.27113 radians. These eigenangles are not D4 energies. More general phase choices were not assumed or ruled out.

---

*From [URT_hidden_D4.zip](../files/URT_hidden_D4.zip), `URT_hidden_D4/Hidden.md`.*

# From five faces to the D4 response

**Main result.** Averaging over the faces that meet at each icosahedral vertex erases all eight hidden components. Taking the ordered five-face pattern picked out by the linearised URT rule preserves all eight across the 12 vertices. These are statements about linear maps. They do not predict masses.

## Reproduce

Use Python 3.11+, NumPy, SciPy, SymPy and mpmath. Run the first two files without a repository. The last two commands require a trusted checkout of [the pinned version](https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b) of the user's repository. Replace PATH with its root. The repository itself is unchanged.

```sh
python3 URT_return_modes.py
python3 URT_hidden_rings.py
python3 URT_hidden_rings.py --repo PATH
python3 URT_ring_to_D4.py --repo PATH
```

The two original sources used in the last two commands are [native_urt.py](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/cathedral_core/native_urt.py) and [the November 7 joint construction](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py). The latter runs its own tests on import. Its prepared clock state uses a seeded field. Neither file is redistributed here. See native_output.txt and combined_output.txt for the executed results. README.md concerns the separate transfer construction.

## What the five faces reveal

Let C be the 20 by 12 face-to-vertex incidence matrix. The two hidden projectors P3 and P5 select four dimensions each. Their sum projects onto the kernel of the transpose of C. Thus summing or averaging the five incident values gives zero at every vertex.

Around each vertex, record the five faces in cyclic order. Beyond the mean there are two independent patterns, each with a sine and a cosine. Denote the stacks of projections onto these patterns by R1 and R2. For a perturbation of equal shares, URT requires the sum of the two neighbouring changes to equal minus the golden ratio times the middle change. This selects the second pattern. Reversing a ring or changing the starting face leaves its projected norm invariant.

| Native input | Gain in first pattern | Gain in URT pattern | Second divided by first |
|---|---:|---:|---:|
| P3 | 1.47337042 | 0.91059300 | 1/φ |
| P5 | 0.61803399 | 1.61803399 | φ² |

The gains compare norms over all 12 vertices with the input face norm. Each face occurs three times. Absolute gains depend on the stacking convention. The ratios cancel this common normalisation.

The certificate in URT_hidden_rings.py proves these identities by counting shared edges and vertices and reducing the resulting polynomial matrices modulo the golden-ratio equation. The squared gains sum to three within either quartet. In particular, the P5 amplitude ratio is φ² and its squared-norm ratio is φ⁴. This is a comparison between two patterns of the same input. It does not show that there are particles separated by a factor φ². The repository's Q116 work also used ordered vertex rings, for a different antisymmetric bilinear current.

## What was tested in combination

The native run loads all five solids, 190 cochain components, the original 64-history operator, the 24-position clock and both four-dimensional hidden sectors. The 24 clock positions are separate from the 24 D4 directions. The history minimiser is pulled back via the original Uh transpose. The ordered pattern has rank eight on the hidden space and after that pullback. All 50 vertex probes together also span eight output directions.

The new step treats that pattern as a direction of variation in the five shares in the D4 return model, separately for each real quadrature. This is a proposed coupling. It is a one-way sensitivity test with no backreaction. It does not show that the icosahedron is the 24-cell, or derive a physical conversion factor for the fields. Across 576 nonzero directional tests the largest error in the normalised response slope was below 3.2e-11. Representative directions from each hidden quartet passed the full 180-component D4 pole test. No claim of energy trapping follows.

Starting at zero, the native unforced update stayed at zero through 24 algorithmic steps. The hidden source is a square of a linear projection, so halving the prepared input reduces its response and this first-order sensitivity to one quarter. The archive includes its own Delta and clock conventions. They are inherited inputs. The calculation establishes a channel for an imbalance, without a spontaneous nonzero scale.

---
