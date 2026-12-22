*From [Cathedral_energy_bound.zip](../files/Cathedral_energy_bound.zip), `Cathedral_energy_bound/README.md`.*

# A lower bound on retained energy in the Cathedral

**Two dodecahedral shapes can carry a real rotation that the hidden sector cannot distinguish by angle.** The saved five-solid real-time equations then bound how much energy can ever leave those shapes. This statement is conditional on an exact symmetry and a prepared launch.

## Which two shapes?

Take the sum of each opposite pair of projected copy errors, numbered (0,7), (1,5), (2,4) in the existing calculation. The three sums span a plane. An orthonormal basis comes from evaluating the two columns $z^2-x^2$ and $2y^2-x^2-z^2$ at the unit vertices and normalising each column. A circle in this plane describes a changing pattern of amplitudes. The twelve oriented face currents of this pair vanish identically. This motion differs from both the earlier reversing current and the complex phase rotation. Its complex phase charge is zero.

## Why angle disappears

On the dodecahedron, octahedron and icosahedron let $q_D,q_O,q_I$ be real two-component vectors in the same normalised basis. The tetrahedron and cube have identically zero diagonal trace-free columns since all three squared coordinates agree. No interaction has been switched off. The three responding solids have stiffnesses 2, 6 and 6. These harmonics are orthogonal to constant and dipole bridges.

In the unnormalised moment convention of the archived code, with column divisors $\sqrt2,\sqrt6$, the Gram factors are $8/3,2,8/5$, summing to $94/15$. Hence the portal reads the combination

$$R=q_D+\frac{\sqrt3}{2}q_O+\sqrt{3/5}\,q_I.$$

Write $V$ for the dodecahedron's two portal columns on the twenty icosahedral faces and $P_3,P_5$ for the hidden projectors. The exact identities checked in exact.py use componentwise products.

$$
P_3[(VR)^2]=0,\qquad P_5[(VR)^2]=w_0|R|^2.
$$

The 20 entries of $w_0$ are twelve copies of $2/47$ and eight of $-3/47$. The same vector appears for both squared columns, and the projected mixed product vanishes. To verify this with exact arithmetic, form the incidence matrix $C$ and the raw icosahedral diagonal moments $H$. The columns are $V=5CH/\sqrt{94}$. Subtract $w_0$ from each squared column. Both remainders and the mixed product lie in the image of $C$. Meanwhile $C^Tw_0=0$ and $L_{face}w_0=5w_0$. The twelve nonzero rows of $V$ all have weight $2/47$ in $w_0$, so the returning force stays in the same planes. All other vertex harmonics have zero overlap with these columns by sign symmetry or orthogonality. The full numerical force projection agrees within $2\times10^{-16}$ in the return identity.

With histories starting at zero, only the direction $w=\Delta w_0$ in the stiffness-16 quartet is driven, expressed in the matching orthonormal history coordinates. This is an invariant subspace inside the five-solid model with 190 geometry and 64 history coordinates. Arbitrary additional hidden excitations need not preserve it.

## The bound

Every term in the restricted potential is invariant under turning all three two-component vectors through the same angle. The coupling depends on them through $|R|^2$. The equal-inertia dynamics therefore conserves

$$L=\sum_{j=D,O,I}(q_{j1}\dot q_{j2}-q_{j2}\dot q_{j1}).$$

This is angular momentum in the space of shapes. For a harmonic pair of frequency $\omega$, the elementary inequality $E_j=(|\dot q_j|^2+\omega^2|q_j|^2)/2\ge\omega |L_j|$ follows by completing the square. All other energy is nonnegative after combining the driven histories $h$ and their source $S=w|R|^2$ as $8|h-S/16|^2+7|S|^2/32$, plus history kinetic energy and the normalised entropy response. It follows that

$$
|L|\le\frac{E_D}{\sqrt2}+\frac{E-E_D}{\sqrt6},\qquad
\frac{E_D}{E}\ge 1-\frac{E-\sqrt2|L|}{E(1-1/\sqrt3)}.
$$

Here $E_D$ counts only the two dodecahedral harmonic energies. The other solids require more energy per unit of this angular momentum. That limits how much the dodecahedron can give up.

Set $q_D=(1,0)$, $\dot q_D=(0,\sqrt2)$ and set every other coordinate and velocity to zero. Then $L=\sqrt2$ and $E=2+8.41480912536\times10^{-8}$ including the entropy. Substitution yields **at least 99.999990045% for all times** in the exact real-time model. The inequality is analytic. The decimal is a numerical evaluation. The unit radius is a chosen initial condition. With zero velocities the same inequality is uninformative.

## Checks and limits

- The 65,536-period real evolution of the simple launch retained at least 99.9999956% at the samples with 64 steps per reference period. The relative energy range was below $10^{-9}$. A 32-step comparison is included. The inequality does not depend on the integration.
- A nearby exactly circular solution can also be constructed. At dodecahedral radius $A$, take rotating amplitudes $(A,\sqrt{3}b/2,\sqrt{3/5}b)$, $R_0=A+1.35b$ and constant $h=wR_0^2/16$. Set $k=|w|^2(1+p_5-1/8)R_0^3$ with equilibrium population evaluated on that source. Solve $(4-k/A)b+k=0$ and $\omega^2=2+k/A$. At $A=1$, $b=-7.36296\times10^{-8}$ and $\omega=1.4142136665$. The full force residual was below $4\times10^{-15}$. This solution requires small companion fields. The simple launch used for the bound requires none.
- For this exact circle, test.py evolves the one-period linear perturbation matrices in the 28+8 coupled directions, separately for real and imaginary perturbations. No multiplier exceeded unit magnitude by more than $1.2\times10^{-10}$ at radii 1/4, 1, 2 and 4. This numerical check cannot exclude slow growth, neutral drift or nonlinear instability. The independent complement includes free directions.
- Off the symmetry plane, the angular momentum above can change. Four perturbations of norm 1/64 in the active real positions and velocities gave minimum pair fractions from 99.869% to 99.962% at 64 steps per period. At 32 steps the worst case reached 97.779%. Long-time perturbed trajectories are resolution sensitive. The all-time claim applies only inside the invariant subspace. Four weaker perturbations of norm 1/4096 are included.
- For the earlier single-pulse release from rest, the two-shape fraction ranged from 65.23% to 66.66% at period samples. The restricted angular momentum started at zero and changed sign. It is not protected there. The derivation does not explain the earlier high retention in all five modes.
- The scalar copy relation supplies neither the initial velocity nor the equal-inertia time law. No fitted physical constant was added. The model admits a continuum of radii. The proof covers no joint coupling to the separate E8, clock or gauge actions, and gives no spatial dispersion law, quantisation or rest mass.

## Reproduction

Run `sh replay.sh` in this directory on Linux with Python 3, NumPy, SciPy, SymPy, mpmath and g++ with OpenMP. The source dependencies are from the earlier Cathedral reversal calculation. exact.py tests the source identities and bound. test.py checks the nearby rotation. stress.py integrates the nonlinear releases. compare.py recreates the earlier reversing case. Saved trial arrays contain total energy, two-mode share, five-mode share and restricted angular momentum every 16 periods. Cases 0 and 1 are the empty-history launch and the circular solution. Cases 2–5 and 6–9 are the two perturbation sizes. Logs use one sample per period.

---
