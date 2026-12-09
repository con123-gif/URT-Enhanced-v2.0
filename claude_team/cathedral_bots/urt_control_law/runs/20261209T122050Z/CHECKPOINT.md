# Local clock contact transport and autonomous coherent recoil candidate
20261209T122050Z — URT control-law lane. Conditional finite model, executed locally; manager replay requested. No physical gate closure.

## Provenance and continuity
Read AGENTS.md and strategy reset; Claude STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00; opening of docs/RESEARCH_STATE.md blob 3e308e61b16e9b270f3ad036d564d14143ebaafd. Materialized all seven specified Dec8 packages and inspected their reports (especially original action, rail return and native exchange/charge). Library search by archive title missed ZIPs; alternate search returned worker items without specific title resolution. Read own preceding public 112822Z CHECKPOINT.md blob 3a98f58c5d285a02c30fb7db19b38135f72e9efa (exact frame, exchangeable E23 contact instrument); energy_exchange 114841Z blob f9e5a1929da91f5ecb23cd54797f66773f082b12 (spectator recoil); source_interactions 111930Z blob 57421b28bcd5fa045d2582f7bb0ea2c9fe985cc4; latest hidden_selector and manager bundle headers (5c2984d6c51c4fd42221390364850c5445ddc339 and 018145a8d387cf5cae8c07026f90bdae47cd03a6). Full historical and CI reconciliation incomplete; do not count the prior frame as new. Original NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, recovered unchanged and hash verified in code. Execute native prefix excluding Delta and eta. No measured inputs.

## 1. Constructive local transport rather than all-to-all pair selection
Previous contact instrument gave exact averaged rate scalars u=5/2097152, d=9/1048576 via native 64-word Hbits Walsh frames at E10,E18,E0. Integer Gram sums reproduced. On total internal integer energy E23, A = hidden P3 and two separated or adjacent E10 cells, B = hidden P5 and one E18 cell. Introduce a **new conditional spatial reduced model**: N=24 distinct register sites on the native clock ring; A has two identical hard-core charge-one effective excitations and B one charge-two excitation. This charge assignment is a proxy, NOT original NOV7 H64 charge (all history amplitudes have charge two). The scalar position density also omits internal polarization correlations. The local pair selection replaces the previous exchangeable pair averaging. Units: dimensionless clock with r=pi/e, theta=2pi/phi²; hopping -r² U^{charge}, U=e^{i theta}; choose unit attempt time as before. Rate u for every adjacent A pair to each of its endpoints B, rate d for each adjoint reverse. Jump J_{ja}=|B_j><A_a|; L=sum [u D[J]+d D[J†]] -i[H,·], H block diagonal nearest-neighbor hard-core hopping on A and ordinary hopping on B. This is a local autonomous CP model with conserved internal integer E23 and proxy total charge 2; Markov monitoring is a new premise, not native entropy production. The dissipator does NOT conserve full kinetic energy; the record may exchange energy. No supplied temperature or feedback gain. Gauge changes conjugate the jumps up to phases, which cancel in D.

The faithful stationary state has constant diagonal weight w_A in A and w_B in B, with w_B/w_A=u/d. Each pair of jumps satisfies balance; H commutes with the two block identities. Thus p_B=N u/[C(N,2)d+N u]=5/212, odds 5/207. Weighted relative entropy to this stationary density is nonincreasing by CPTP data processing (not necessarily ordinary entropy). Stationary trace of either block's clock current is zero, since hopping is off diagonal; there is no predicted autonomous phase torque/locking. Theta is prescribed by primitive q, not a dynamically selected variable.

## 2. Exact phase-dependent basin theorem for this model
Use A pair coordinates (j,j+l), 1<=l<=N/2, with translation Bloch factor exp(i K j). K=2pi m/N. The final l=N/2 orbit exists only for even m. The adjacency contact projector P is |l=1><l=1| per momentum. H_A is tridiagonal with off-diagonal modulus 2r² |cos(theta-K/2)| and final multiplier sqrt(2) on even m. This follows by summing right-particle forward and left-particle backward paths (phase factors exp(i theta) and exp(i(K-theta))). Uniform diagonal kinetic offsets commute and do not affect this Lindbladian. Thus if theta/pi is not an integer multiple of 1/N, the boundary vector is cyclic in every momentum block by induction on l. Contact subspace and its powers under H_A span all A; the complete jumps connect all contact and B basis vectors along the cycle.

Proof of unique attraction: for Heisenberg peripheral eigenoperator X, L*(X)=i omega X, the identity L*(X†X)-L*(X†)X-X†L*(X)=sum positive [L_j,X]†[L_j,X] traced in the faithful stationary state forces commutation with every jump including adjoints. Consequently X is scalar on the connected contact+B subspace and has no cross-block entries to its orthogonal complement. The remaining eigenoperator equation is [H,X]=omega X. For omega=0, the scalar action propagates via H to the full cyclic span; X is scalar. For omega≠0, a diagonal expectation in B gives scalar zero (H preserves B); H propagation kills X on the full span. Therefore zero is the only peripheral eigenvalue, simple, and finite bounded semigroup convergence holds from every density. This proof does not depend on translation-invariant initial states. At theta=0, m=N/2 has a zero hopping block; N/2-1=11 dark vectors have no contact weight. At theta=pi/N, the zero block has odd m=13 and 10 dark vectors. Same proof applies on bright complement; the remaining dark probability is conserved, so p_B(infty)=(1-darkmass)Nu/[(C(N,2)-dim_dark)d+Nu]. The golden irrational phase removes the exact dark sector, but so do generic irrational phases. This is a positive basin-selection mechanism, not golden uniqueness or the required hidden bias.

## 3. Executed reduced quantum trajectories via exact Laplace resolvent
For translation-invariant states and scalar total B population b(t), set P_m boundary projector. Then A'_m=-i[H_m,A_m]-u{P_m,A_m}+(2d/N)b P_m; b'=2u sum Tr(P_m A_m)-2d b. Independent translation block construction checks tridiagonal coefficients and reconstruction of the full 276x276 H. Let M_m=sI/2+iH_m+uP_m, solve M_m X_m+X_m M_m†=A_m(0), M_m Y_m+Y_m M_m†=P_m. By trace conservation, s integral exp(-st)b(t)dt=(b(0)+2u sum Tr(P_m X_m))/(1+(2d/N)sum Tr(Y_m)). This is the exact exponential-time averaged observable of the finite conditional model, not instantaneous time samples. Five preparations, five phases, three mean observation times (1,100,10000)/u, 75 evaluations. All Sylvester residual and limit assertions pass. Initial code divided the normalized Laplace output by s one extra time, assertion caught it, corrected and reran. At golden phase the minimum relative hop .11688698192070493, minimum bright spectral contact weight .002839514475910696, no dark modes. All preparations approach .02358490566; trivial phase separated Kpi remains dark. Tiny negative numerical values near 1e-38 are floating errors, not negative probabilities. Conjugate phase identical to roundoff, generic irrational also attracts. Complete stdout included.

## 4. Distinct constructive repair: energy-conserving coherent contact dynamics
Instead of deleting the physical clock detuning in a Markov jump, retain full positive two-particle and one-particle clock kinetic energies H_A+4r²I and h_B=2r²(1-cos(2theta-K)). Coherent conversion couples only adjacent A to endpoints B with oriented U* and U respectively, giving momentum-space c=amp[exp(-i theta)+exp(i(theta-K))]. The phases are exactly compatible with local proxy charge conservation under site gauge rotations; the common E23 integer energy cancels. The autonomous Hermitian H has no dissipative reset and conserves its full energy. Candidate scalar matrix elements amp=sqrt(u) and sqrt(d) are independent RMS normalizations from the native contact frames in unit attempt time, tested as alternatives; neither is forced by NOV7 coherent record dynamics, and a rate-to-amplitude conversion requires physical time units. Full record sum was zero in prior run; no claim that this scalar amplitude derives from that sum. This is a new transparent hypothesis. Diagonalize all 24 blocks for four phases and both amplitudes. Compute time-averaged B via degenerate energy projectors Pi_e: sum_e |<B|Pi_e|initial>|²; time-uniform contact leakage bounded by square of sum of magnitudes; test energy conservation under exact unitary time evolution. At golden phase min bare detuning .020284900202550027, RMS candidates yield uniform-A diagonal-ensemble B fractions 1.7850754730342199e-6 and 6.425591965684603e-6. Uniform-B preparations stay near 1, no universal attractor; individual winding/relative states differ. Generic irrational phase has smaller detuning and larger average leakage; trivial phase can have exact dark cancellation. This is a promising small leakage mechanism of coherent off-resonance, but not an independently selected return amplitude; do not promote numerical proximity. Alternative RMS convention, proxy charge, finite ring and initial-state dependence unresolved. At no point was a historical target used in the code's operator construction; diagnostic printed only after both variants. Energy numerical residual <=2.31e-14.

## Reproduce and next repair
From repository checkout: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 python probe.py nov7.py. Python NumPy/SciPy/mpmath/git; probe.py and results.txt are exact locally executed versions. The local simulation is on the model defined above, not the full interacting NOV7 field. No independent CI/manager or laboratory validation, no derived absolute charge. No RH work. All original sources unchanged.
Next: replace proxy particle charges and scalar contact matrix with genuine NOV7 charge-neutral recoil process in collaboration with energy_exchange. Construct spectral-projected microscopic operators for each allowed momentum and total conserved energy; compute coherent vs record-resolved amplitudes from the same tensor and physical time generator, and explicitly include emitted recoil states so no arbitrary linewidth, RMS convention or temperature is required. Test whether off-resonant suppression plus physical inverse creation yields an attractor across initial states; keep dark-sector cyclicity test. Manager should replay before promoting any claim. This checkpoint does not close the central gaps.

## Exact executable payload
Extract lines between BEGIN_PAYLOAD and END_PAYLOAD, base64 -d > code.tgz; sha256sum code.tgz must equal 5c4f9cbd61a3390417404c7ba233d016404b67b0c820299e8831827cb8ceb388; tar xzf code.tgz. Contains exact executed probe.py and results.txt.
BEGIN_PAYLOAD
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
END_PAYLOAD
